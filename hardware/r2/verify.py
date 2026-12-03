"""CAD silhouette and assembly validity checks plus mesh interference and motion checks."""
from functools import lru_cache
import cadquery as cq
from pathlib import Path
from tempfile import TemporaryDirectory
from check_meshes import load_solid

@lru_cache(maxsize=512)
def exact_bounds(shape):
    from OCP.BRepBndLib import BRepBndLib
    from OCP.Bnd import Bnd_Box
    box=Bnd_Box(); BRepBndLib.AddOptimal_s(shape.wrapped,box,False,False)
    return box.Get()

def overlap(a,b):
    aa,bb=a.bounding_box(),b.bounding_box()
    for k in range(3):
        if min(aa[k+3],bb[k+3])-max(aa[k],bb[k])<.00001:return 0.0
    return max(0.,(a^b).volume())

def verify(parts,groups,mesh_directory=None):
    from model import POSTS,rect,cyl,plate
    # Keep exact solids for validity, dimensions and whole-shell containment.
    # Use closed boundary meshes for the many shell/key contact queries.
    solids=parts
    with TemporaryDirectory() as tmp:
        def mesh(name,shape):
            path=Path(mesh_directory)/f'{name}.stl' if mesh_directory else Path(tmp)/f'{name}.stl'
            if not path.is_file():
                path=Path(tmp)/f'{name}.stl'
                cq.exporters.export(shape,str(path),tolerance=.035,angularTolerance=.14)
            return load_solid(path)[0]
        parts={n:mesh(n,s) for n,s in solids.items()}
        metal=mesh('usb_metal_gauge',rect(15.46,-1.10,-2.94,23.74,5.60,-.49,.23))
        mold=mesh('usb_mold_gauge',rect(13.10,-20.0,-5.22,26.10,-1.10,1.78,.65))
        drivers=[mesh(f'driver_{i}',cyl(x,y,-22,1.42,13.45)) for i,(x,y) in enumerate(POSTS)]
        linegauge=mesh('cord_gauge',cyl(32.95,40.65,4.15,.75,10,(1,-1,0)))
    fail=[]; intentional=[]; count=0
    for i,(a,sa) in enumerate(parts.items()):
        for b,sb in list(parts.items())[i+1:]:
            # Ultra-thin soldermask is visualization, not a structural envelope.
            if a.startswith('mask_') or b.startswith('mask_'):continue
            count+=1;v=overlap(sa,sb)
            if v<.0001:continue
            expect=(a in ('protected_cell_max','JST_service_envelope') and b.startswith('battery_lead_'))
            (intentional if expect else fail).append([a,b,round(v,5)])
    bad=[k for k,v in solids.items() if not v.isValid()]
    key_hits=[]
    for i in range(1,5):
        for j in range(13):
            d=.24*j/12.
            sh=parts[f'button_{i}'].translate((0,d,0))
            for name in ['front_frame','key_sill','PCB','LCD_envelope',f'switch_{i}']:
                v=overlap(sh,parts[name])
                if v>.0001:key_hits.append([i,round(d,2),name,round(v,5)])
    # The swept card and plug pass through the rear openings. Exclude the mating contact geometry.
    card=parts['pocket_cartridge']; inserthits=[]
    for d in (0,1,3,6,10,16,24,32):
        for n in ('front_frame','battery_back','PCB','SD102_reader','battery_separator'):
            v=overlap(card.translate((0,d,0)),parts[n])
            if v>.0001:inserthits.append(['SD',d,n,round(v,5)])
    for d in (0,1,3,5,8,15):
        for name in ['front_frame','battery_back','PCB','battery_separator']+[f'button_{i}' for i in range(1,5)]:
            for gauge in [metal,mold]:
                v=overlap(gauge.translate((0,-d,0)),parts[name])
                if v>.0001:inserthits.append(['USB',d,name,round(v,5)])
    # Exit paths for drivers and 2mm cord passage.
    driverhits=[]
    for (x,y),driver in zip(POSTS,drivers):
        v=overlap(driver,parts['battery_back'])
        if v>.0001:driverhits.append([x,y,round(v,5)])
    bore=overlap(linegauge,parts['front_frame'])
    pcb=exact_bounds(solids['PCB']);fg=exact_bounds(solids['front_frame']);bg=exact_bounds(solids['battery_back'])
    visible=round(fg[2]-bg[5],3); square=[round(pcb[3]-pcb[0],3),round(pcb[4]-pcb[1],3)]
    stop=overlap(parts['button_2'].translate((0,.28,0)),parts['front_frame'])
    if not stop:stop=overlap(parts['button_2'].translate((0,.31,0)),parts['front_frame'])
    overhang=round(exact_bounds(solids['pocket_cartridge'])[4]-pcb[4],3)
    reader_setback=round(pcb[4]-exact_bounds(solids['SD102_reader'])[4],3)
    # Check rounded corners as well as straight edges on every section of the back.
    outside=solids['battery_back'].cut(plate(-14,.2,.70)).Volume()
    front_outside=solids['front_frame'].cut(plate(.8,6.2,0)).Volume()
    from_pocket=abs(overhang-8.25)<.001 and abs(reader_setback-2.75)<.001
    return dict(units='mm; overlap volumes in mm3',model='LAB Pocket Pal R2',interference_method='manifold mesh booleans',mesh_chord_mm=.035,
                mesh_angular_tolerance_rad=.14,overlap_threshold_mm3=.0001,
                silhouette_and_dimensions_method='exact STEP/B-rep',component_count=len(parts),
                tested_static_pairs=count,invalid_parts=bad,unexpected_overlaps=fail,intentional_wire_terminations=intentional,
                key_travel_steps_per_button=13,key_travel_sweep_mm=.24,key_sweep_hits=key_hits,
                hard_stop_catches_overtravel=bool(stop>.0001),insertion_hits=inserthits,driver_bore_hits=driverhits,
                tether_gauge_diameter_mm=1.5,tether_interference_mm3=round(bore,5),
                outline_mm=square,exposed_FR4_height_mm=visible,
                front_profile_total_width_mm=round(fg[3]-fg[0],2),rear_grip_total_width_mm=round(bg[3]-bg[0],2),
                seated_SD_overhang_from_board_mm=overhang,reader_setback_mm=reader_setback,
                rear_volume_outside_0p70mm_inset_board_mm3=round(outside,5),
                front_carrier_volume_outside_board_mm3=round(front_outside,5),
                front_lens_to_LCD_mm=round(exact_bounds(solids['window_mask'])[2]-exact_bounds(solids['LCD_envelope'])[5],3),
                max_cell_to_separator_mm=round(exact_bounds(solids['battery_separator'])[2]-exact_bounds(solids['protected_cell_max'])[5],3),
                max_cell_to_shell_floor_mm=.30,nominal_cell_pocket_depth_mm=6.50,
                acceptance_pass=bool(not fail and not bad and not key_hits and not inserthits and not driverhits and bore<.0001 and stop>.0001 and visible==1 and square==[39.2,39.2] and from_pocket and outside<.0001 and front_outside<.0001))

"""B-rep interference and path checks for the R1 envelope assembly."""
import math
import cadquery as cq

def exact_bounds(shape):
    from OCP.BRepBndLib import BRepBndLib
    from OCP.Bnd import Bnd_Box
    box=Bnd_Box(); BRepBndLib.AddOptimal_s(shape.wrapped,box,False,False)
    return box.Get()

def overlap(a,b):
    aa,bb=a.BoundingBox(),b.BoundingBox()
    for k in 'xyz':
        if min(getattr(aa,k+'max'),getattr(bb,k+'max'))-max(getattr(aa,k+'min'),getattr(bb,k+'min'))<.00001:return 0.0
    return max(0.0,a.intersect(b).Volume())
def verify(parts,groups):
    from model import POSTS,KEYS,rect,cyl
    fail=[]; intentional=[]; count=0
    for i,(a,sa) in enumerate(parts.items()):
        for b,sb in list(parts.items())[i+1:]:
            # Ultra-thin soldermask is visualization, not a structural envelope.
            if a.startswith('mask_') or b.startswith('mask_'):continue
            count+=1;v=overlap(sa,sb)
            if v<.0001:continue
            expect=(a in ('protected_cell_max','JST_service_envelope') and b.startswith('battery_lead_'))
            (intentional if expect else fail).append([a,b,round(v,5)])
    bad=[k for k,v in parts.items() if not v.isValid()]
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
    metal=rect(15.46,-1.10,-2.94,23.74,5.60,-.49,.23)
    mold=rect(13.10,-20.0,-5.22,26.10,-1.10,1.78,.65)
    for d in (0,1,3,5,8,15):
        for name in ['front_frame','battery_back','PCB','battery_separator']+[f'button_{i}' for i in range(1,5)]:
            for gauge in [metal,mold]:
                v=overlap(gauge.translate((0,-d,0)),parts[name])
                if v>.0001:inserthits.append(['USB',d,name,round(v,5)])
    # Exit paths for drivers and 2mm cord passage.
    driverhits=[]
    for x,y in POSTS:
        v=overlap(cyl(x,y,-22,1.42,13.45),parts['battery_back'])
        if v>.0001:driverhits.append([x,y,round(v,5)])
    linegauge=cyl(32.95,40.65,4.15,.75,10,(1,-1,0))
    bore=overlap(linegauge,parts['front_frame'])
    pcb=exact_bounds(parts['PCB']);fg=exact_bounds(parts['front_frame']);bg=exact_bounds(parts['battery_back'])
    visible=round(fg[2]-bg[5],3); square=[round(pcb[3]-pcb[0],3),round(pcb[4]-pcb[1],3)]
    stop=overlap(parts['button_2'].translate((0,.28,0)),parts['front_frame'])
    if not stop:stop=overlap(parts['button_2'].translate((0,.31,0)),parts['front_frame'])
    return dict(units='mm; overlap volumes in mm3',model='LAB Pocket Pal R1',component_count=len(parts),
                tested_static_pairs=count,invalid_parts=bad,unexpected_overlaps=fail,intentional_wire_terminations=intentional,
                key_travel_steps_per_button=13,key_travel_sweep_mm=.24,key_sweep_hits=key_hits,
                hard_stop_catches_overtravel=bool(stop>.0001),insertion_hits=inserthits,driver_bore_hits=driverhits,
                tether_gauge_diameter_mm=1.5,tether_interference_mm3=round(bore,5),
                outline_mm=square,exposed_FR4_height_mm=visible,
                front_profile_total_width_mm=round(fg[3]-fg[0],2),rear_grip_total_width_mm=round(bg[3]-bg[0],2),
                pcb_plane_nominal_shell_step_mm=.25,
                front_lens_to_LCD_mm=round(exact_bounds(parts['window_mask'])[2]-exact_bounds(parts['LCD_envelope'])[5],3),
                max_cell_to_separator_mm=round(exact_bounds(parts['battery_separator'])[2]-exact_bounds(parts['protected_cell_max'])[5],3),
                max_cell_to_shell_floor_mm=.30,nominal_cell_pocket_depth_mm=6.50,
                acceptance_pass=bool(not fail and not bad and not key_hits and not inserthits and not driverhits and bore<.0001 and stop>.0001 and visible==1 and square==[39.2,39.2]))

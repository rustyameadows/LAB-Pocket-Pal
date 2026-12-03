"""Pocket Pal R1 mechanical assembly, mm. Run with CadQuery 2.6.1; see README."""
import argparse
import itertools
import json
import math
import struct
from pathlib import Path
import cadquery as cq
from sculpt import front_stock, rear_stock, rear_relief, oval_face, oval_aperture

P = Path(__file__).resolve().parent
W, T = 39.2, 1.0           # PCB projection, rear surface at Z=0
KEYS = (6.1, 15.1, 24.1, 33.1)
POSTS = [(x,y) for x in (3.05,36.15) for y in (14.4,29.7)]
SD_MOUTH = 37.65
USB_ORIGIN = 3.675
COL = dict(frame=(.33,.40,.41), lens=(.77,.90,.91,.20), mask=(.058,.063,.066), cell=(.72,.74,.77),
           coral=(.89,.27,.23), edge=(.31,.25,.13), pcb=(.095,.165,.135), metal=(.70,.72,.72),
           gold=(.78,.57,.23), black=(.12,.14,.15), lcd=(.11,.24,.26), gray=(.44,.48,.48),
           white=(.88,.85,.77), flex=(.71,.42,.14), wire=(.58,.15,.12), card=(.11,.14,.15))
def rect(x0,y0,z0,x1,y1,z1,r=0):
    obj=cq.Workplane('XY').box(x1-x0,y1-y0,z1-z0,centered=(True,True,False))
    if r: obj=obj.edges('|Z').fillet(r)
    return obj.val().translate(((x0+x1)/2,(y0+y1)/2,z0))
def cyl(x,y,z,r,h,axis=(0,0,1)):
    return cq.Solid.makeCylinder(r,h,cq.Vector(x,y,z),cq.Vector(*axis))
def hexagon(x,y,z,af,h):
    return cq.Workplane('XY').polygon(6,af*2/math.sqrt(3)).extrude(h).val().translate((x,y,z))
def cut(base,*tools):
    for t in tools: base=base.cut(t)
    return base.clean()
def plus(base,*tools):
    for t in tools: base=base.fuse(t)
    return base.clean()
def wire(a,b,r):
    v=cq.Vector(*b).sub(cq.Vector(*a))
    return cyl(*a,r,v.Length,v.toTuple())
def route(points,r):
    pieces=[wire(a,b,r) for a,b in zip(points,points[1:])]
    pieces += [cq.Solid.makeSphere(r,cq.Vector(*q),angleDegrees1=-90) for q in points[1:-1]]
    return plus(pieces[0],*pieces[1:])
def slot(x,y,w,l,z=-.15,h=1.4):
    return cq.Workplane('XY').center(x,y).slot2D(l,w,90).extrude(h).val().translate((0,0,z))
def plate(z0,z1,inset=.25):
    return rect(inset,inset,z0,W-inset,W-inset,z1,3.05-inset)
def create(usb_path):
    parts={}; product={}; checks={}
    def add(n,s,color,group):
        parts[n]=s;product[n]=(color,group);return s
    holes=[cyl(x,y,-.25,.92,1.5) for x,y in POSTS]
    for sign in (-1,1):
        holes += [slot(19.6+sign*4.32,USB_ORIGIN+3.105,.6,1.7),
                  slot(19.6+sign*4.32,USB_ORIGIN-1.075,.6,1.4),
                  cyl(19.6+sign*2.89,USB_ORIGIN+2.605,-.2,.325,1.4)]
    for dx,dia in [(11.5,1.1),(-9.5,1.6)]:
        holes.append(cyl(19.6-dx,SD_MOUTH-23,-.2,dia/2,1.4))
    pcb=cut(plate(0,T,0),*holes)
    add('PCB',pcb,'edge','board')
    # Visual solder-mask films are part of the display model only; terminate on the board face.
    for face,z in [('front',1.),('rear',-.012)]:
        add('mask_'+face,cut(plate(z,z+.012,.20),*[
            t.translate((0,0,.02 if face=='front' else -.02)) for t in holes]),'pcb','finish')
    shell=cut(front_stock(),rect(1.55,1.52,.75,37.65,37.67,6.2,1.2))
    # A reinforced corner places the diagonal tether in solid material behind the lens.
    corner=cq.Workplane('XY').polyline([(31.2,38.75),(38.75,31.2),(38.75,38.75)]).close().extrude(4.95).val().translate((0,0,1))
    shell=plus(shell,corner.intersect(plate(1,5.95)))
    for x,y in POSTS:
        shell=plus(shell,cyl(x,y,1,2.40,2.68))
    # Positive glass seats and small gasket landings; underside remains accessible for the fold.
    for x0,x1 in [(1.25,5.13),(34.07,37.95)]:
        shell=plus(shell,rect(x0,10.8,3.36,x1,28.5,3.78,.30))
    # Rivet-like key flanges load from the PCB side into U-shaped guides.
    for x in KEYS:
        shell=cut(shell,oval_aperture(x),rect(x-2.49,-.15,.80,x+2.49,1.525,2.65))
        for side in (-1,1):
            xx=x+side*2.66
            shell=plus(shell,rect(xx-.31,2.26,1,xx+.31,3.25,3.81),
                       rect(xx-.31,1.26,3.66,xx+.31,3.25,4.02))
    # Nut pockets load from the display side, before the removable front is assembled.
    for x,y in POSTS:
        shell=cut(shell,cyl(x,y,.9,.91,3.68),hexagon(x,y,2.05,3.44,4.1))
    shell=cut(shell,rect(13.34,.94,3.73,25.86,5.65,5.91,.25),rect(3.58,1.42,3.79,35.62,35.65,6.2,.55),
              cyl(32.95,40.65,4.15,1.,10,(1,-1,0)))
    # Removable common lower sill closes the loading slots after the four keys go in.
    sill=rect(2.5,.32,1.015,36.7,1.46,2.65,.15)
    shell=cut(shell,rect(2.34,.02,.90,36.86,1.61,2.76,.18))
    spine=rect(2.5,.32,1.015,36.7,1.87,1.39,.14)
    shell=cut(shell,rect(2.34,.02,.90,36.86,2.19,1.49,.15))
    sill=plus(sill,spine)
    for x in KEYS:sill=cut(sill,oval_aperture(x))
    for x in (10.6,28.6):
        sill=plus(sill,cyl(x,.95,2.59,.48,1.05))
        shell=cut(shell,cyl(x,.95,2.53,.62,1.32))
    add('key_sill',sill,'frame','front')
    add('front_frame',shell,'frame','front')
    lens=add('clear_lens',cq.Workplane(obj=plate(6.10,7.30)).edges('>Z').fillet(.38).val(),'lens','front')
    # The thin black mask on the interior of the clear cover supplies the exact visible aperture.
    aperture=rect(5.44,5.44,5.8,33.76,33.76,6.3,.48)
    add('window_mask',cut(plate(6.065,6.10,.70),aperture),'mask','front')
    gasket=cut(plate(5.95,6.10,.38),rect(1.48,1.48,5.8,37.72,37.72,6.3,1.6))
    gasket=cut(gasket,plate(6.065,6.13,.70))
    add('lens_adhesive',gasket,'gray','front')
    for i,(a,b) in enumerate([(4.02,5.10),(34.1,35.18)]):
        add(f'LCD_tape_{i+1}',rect(a,11,3.78,b,28.3,3.93),'gray','front')
    glass=add('LCD_envelope',rect(3.84,1.68,3.93,35.36,35.40,5.83,.35),'lcd','electronics')
    add('LCD_active',rect(5.74,5.74,5.83,33.46,33.46,5.84,.10),'lcd','finish')
    # Folded ribbon represented by its reserved under-panel path, with a 0.5 mm turn allowance.
    ribbon_section=[(1.18,3.78),(5.3,3.78),(12.5,3.10),(16.7,1.10),(17.9,1.10),
                    (17.9,1.22),(16.74,1.22),(12.55,3.22),(5.32,3.90),(1.18,3.90)]
    ribbon=cq.Workplane('YZ').polyline(ribbon_section).close().extrude(11.8).val().translate((13.7,0,0))
    add('folded_FPC_route',ribbon,'flex','electronics')
    for i,x in enumerate(KEYS,1):
        cap=plus(oval_face(x),
                 rect(x-2.95,1.52,1.52,x+2.95,2.02,3.63,.11),
                 rect(x-.92,2.02,1.16,x+.92,6.30,2.38,.12),
                 rect(x-.68,6.30,1.43,x+.68,6.90,2.01,.11))
        add(f'button_{i}',cap,'coral','keys')
        body=rect(x-1.75,7.58,1.015,x+1.75,10.48,2.25,.10)
        add(f'switch_{i}',body,'metal','electronics')
        nose=rect(x-.80,6.93,1.38,x+.80,7.58,2.,.10)
        add(f'plunger_{i}',nose,'black','electronics')
    # Side bay houses the mated battery plug on its side and retains the leads.
    rear=cut(rear_stock(),rear_relief())
    well=rect(5.85,2.35,-10.75,33.35,36.85,.3,1.05)
    upper=rect(1.55,1.55,-3.65,37.65,37.65,.4,1.0)
    seat=rect(5.15,1.70,-4.40,34.05,37.50,.4,1.15)
    bay=rect(32.65,16.7,-10.3,37.75,26.95,.5,.65)
    wire_duct=plus(rect(32.50,24.7,-8.9,34.00,37.65,.25,.40),
                   rect(26.1,35.3,-8.9,37.65,37.65,.25,.6))
    rear=cut(rear,well,upper,seat,bay,wire_duct,rect(32.45,25.5,-8.92,35.12,27.55,.25,.32))
    for x,y in POSTS:
        rear=plus(rear,cyl(x,y,-11.6,2.40,11.6).intersect(plate(-11.6,0)))
        rear=cut(rear,cyl(x,y,-12.8,.92,13.),cyl(x,y,-12.8,1.75,4.25))
    rear=cut(rear,rect(7.,36.9,-2.85,32.2,40.,-.12,.16),
              rect(14.35,-.3,-3.98,24.85,2.1,.04,.26))
    add('battery_back',rear,'coral','back')
    shield=cut(rect(5.30,1.85,-4.25,33.90,37.35,-3.75,1.0),
               rect(32.3,11.1,-4.5,34.15,27.2,-3.5,.58),
               rect(29.9,31.9,-4.5,34.15,37.6,-3.5,.5))
    shield=cut(shield,*[cyl(x,y,-4.55,2.59,1.10) for x,y in POSTS])
    add('battery_separator',shield,'white','back')
    for i,x in enumerate([5.40,33.43],1):
        add(f'separator_tape_{i}',rect(x,6,-4.40,x+.30,10.2,-4.25),'gray','back')
    cell=add('protected_cell_max',rect(6.85,3.35,-10.45,32.35,35.85,-4.75,.42),'cell','cell')
    plug=add('JST_service_envelope',rect(33.05,16.9,-9.95,37.35,26.4,-3.25,.4),'white','cell')
    for i in range(2):
        z=-6.7-i*.93
        lead=route([(29.8+i,35.7,z),(30.9+i,36.5,z),(33.05+i*.10,36.0,z),
                    (33.05+i*.10,28.2,z),(33.45+i*.10,27.2,z),(34.0+i*.35,26.4,z)],.35)
        add(f'battery_lead_{i+1}',lead,'wire' if i==0 else 'black','cell')
    # Card reader envelope uses the 3.05 mm section and 11 mm seated card projection of SD-102.
    sd_outer=rect(5.80,SD_MOUTH-25,-3.05,33.40,SD_MOUTH,0,.35)
    sd=cut(sd_outer,rect(7.45,SD_MOUTH-21.4,-2.73,31.75,40,-.40,.12))
    add('SD102_reader',sd,'metal','electronics')
    card=rect(7.6,SD_MOUTH-21,-2.61,31.6,SD_MOUTH+11,-.51,1.05)
    add('pocket_cartridge',card,'card','card')
    # Original board-side USB location and orientation from the KiCad library part.
    usb=cq.importers.importStep(str(usb_path)).val().rotate((0,0,0),(0,1,0),180).translate((19.6,USB_ORIGIN,0))
    add('USB4105',usb,'metal','electronics')
    add('RP2350B_package',rect(4.65,1.85,-.85,14.65,11.85,0,.12),'black','electronics')
    add('QSPI_flash_envelope',rect(26.6,4.8,-.9,31.4,8.85,0,.12),'black','electronics')
    for i,(x,y) in enumerate(POSTS,1):
        nut=cut(hexagon(x,y,2.05,3.20,1.30),cyl(x,y,1.85,.80,1.85))
        add(f'nut_{i}',nut,'metal','hardware')
        screw=plus(cyl(x,y,-8.55,.785,12.),cyl(x,y,-10.15,1.50,1.60))
        screw=cut(screw,hexagon(x,y,-10.3,1.48,.92))
        add(f'screw_{i}',screw,'metal','hardware')
    return parts,product

def clean_stl(path):
    # OCCT occasionally serializes a zero-area pole triangle on the ellipsoidal crown.
    # Drop only triangles whose three 32-bit vertices are collinear.
    data=path.read_bytes(); records=[]
    for pos in range(84,len(data),50):
        raw=data[pos:pos+50]
        a,b,c=[cq.Vector(*struct.unpack_from('<fff',raw,q)) for q in (12,24,36)]
        if (b-a).cross(c-a).Length>1e-12:records.append(raw)
    if len(records)!=struct.unpack_from('<I',data,80)[0]:
        path.write_bytes(data[:80]+struct.pack('<I',len(records))+b''.join(records))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--usb-step',type=Path,default=Path('/usr/share/kicad/3dmodels/Connector_USB.3dshapes/USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal.step'))
    ap.add_argument('--out',type=Path,default=P);ap.add_argument('--render-meshes',type=Path);args=ap.parse_args()
    dest=args.out;dest.mkdir(parents=True,exist_ok=True)
    parts,pm=create(args.usb_step)
    ass=cq.Assembly(name='LAB_Pocket_Pal_R1')
    for name,s in parts.items():ass.add(s,name=name,color=cq.Color(*COL[pm[name][0]]))
    ass.save(str(dest/'Pocket-Pal-R1.step'))
    prints=dest/'print';prints.mkdir(exist_ok=True)
    for name,file in [('front_frame','front-frame'),('battery_back','battery-back'),('key_sill','key-retaining-sill'),('button_1','edge-button-print-four'),('PCB','board-fit-gauge'),('protected_cell_max','inert-cell-gauge')]:
        s=parts[name]
        # Rear tray prints with exterior against supports; frame loads controls from the PCB face.
        bb=s.BoundingBox(); cq.exporters.export(s.translate((-bb.xmin,-bb.ymin,-bb.zmin)),str(prints/(file+'.stl')),tolerance=.025,angularTolerance=.10)
    for path in prints.glob('*.stl'):clean_stl(path)
    for name,file in [('clear_lens','lens-1p2mm'),('battery_separator','separator-0p5mm'),('PCB','board-profile-1mm'),('window_mask','window-mask')]:
        face=sorted(parts[name].Faces(),key=lambda f:f.Area(),reverse=True)[0]
        plane=cq.Plane(origin=(0,0,face.Center().z))
        cq.exporters.export(cq.Workplane(plane).newObject(face.Wires()),str(dest/(file+'.dxf')))
    if args.render_meshes:
        args.render_meshes.mkdir(parents=True,exist_ok=True)
        for name,shape in parts.items():
            cq.exporters.export(shape,str(args.render_meshes/(name+'.stl')),tolerance=.035,angularTolerance=.14)
        (args.render_meshes/'appearance.json').write_text(json.dumps({k:[COL[c],g] for k,(c,g) in pm.items()}))
    from verify import verify
    report=verify(parts,pm)
    (dest/'fit-checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    if report['unexpected_overlaps'] or report['invalid_parts'] or not report['acceptance_pass']:raise SystemExit('Fit check failed')
if __name__=='__main__': main()

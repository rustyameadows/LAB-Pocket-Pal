"""Build the two-layer mechanical / four dry-contact test PCB in KiCad 10, mm."""
import math
from pathlib import Path
import pcbnew as k

OUT=Path(__file__).resolve().parent; LIB=Path('/usr/share/kicad/footprints')
b=k.BOARD();b.GetDesignSettings().SetBoardThickness(k.FromMM(1))
W=39.2
def vec(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
def at(x,y):return vec(100+x,100+W-y)
def add_outline(start,end,mid=None):
    s=k.PCB_SHAPE(b);s.SetShape(k.SHAPE_T_ARC if mid else k.SHAPE_T_SEGMENT)
    if mid:s.SetArcGeometry(at(*start),at(*mid),at(*end))
    else:s.SetStart(at(*start));s.SetEnd(at(*end))
    s.SetWidth(k.FromMM(.05));s.SetLayer(k.Edge_Cuts);b.Add(s)
r=3.05;q=r*(1-math.sqrt(.5))
for a,z,m in [((r,0),(W-r,0),None),((W-r,0),(W,r),(W-q,q)),((W,r),(W,W-r),None),((W,W-r),(W-r,W),(W-q,W-q)),((W-r,W),(r,W),None),((r,W),(0,W-r),(q,W-q)),((0,W-r),(0,r),None),((0,r),(r,0),(q,q))]:add_outline(a,z,m)
def make_fp(ref,val):
    fp=k.FOOTPRINT(b);fp.SetFPID(k.LIB_ID('PocketPal',val));fp.SetReference(ref);fp.SetValue(val)
    fp.Reference().SetVisible(False);fp.Value().SetVisible(False);fp.SetPosition(at(0,0));b.Add(fp)
    return fp
def net(name):
    n=k.NETINFO_ITEM(b,name);b.Add(n);return n
nets={n:net(n) for n in ['COM','PREV','NEXT','BACK','SELECT']}
def pad(fp,x,y,w,h,num='',n=None,drill=None):
    p=k.PAD(fp);p.SetNumber(num)
    p.SetAttribute(k.PAD_ATTRIB_NPTH if drill else k.PAD_ATTRIB_SMD)
    p.SetShape(k.PAD_SHAPE_CIRCLE if drill else k.PAD_SHAPE_RECT);p.SetSize(vec(w,h))
    p.SetLayerSet(k.PAD.UnplatedHoleMask() if drill else k.PAD.SMDMask())
    if drill:p.SetDrillSize(vec(drill,drill))
    if n:p.SetNet(nets[n])
    p.SetPosition(at(x,y));fp.Add(p)
def track(n,coords):
    for a,z in zip(coords,coords[1:]):
        tr=k.PCB_TRACK(b);tr.SetStart(at(*a));tr.SetEnd(at(*z));tr.SetLayer(k.F_Cu);tr.SetWidth(k.FromMM(.25));tr.SetNet(nets[n]);b.Add(tr)
def graphics(fp,x,y,w,h):
    s=k.PCB_SHAPE(fp);s.SetShape(k.SHAPE_T_RECT);s.SetStart(at(x-w/2,y+h/2));s.SetEnd(at(x+w/2,y-h/2));s.SetWidth(k.FromMM(.12));s.SetLayer(k.F_Fab);fp.Add(s)
keys=(6.1,15.1,24.1,33.1);testx=(6.35,15.1,24.1,32.2)
for i,(x,n,tx) in enumerate(zip(keys,['PREV','NEXT','BACK','SELECT'],testx),1):
    fp=make_fp('SW'+str(i),'SKSCLCE010');fp.SetPosition(at(x,9.03))
    graphics(fp,x,8.705,3.5,3.55)
    for number,dx,y,signal in [('1',-1.8,8.38,'COM'),('2',1.8,8.38,'COM'),('3',-1.8,9.68,n),('4',1.8,9.68,n)]:
        pad(fp,x+dx,y,1.40,.90,number,signal)
    track(n,[(x-1.8,9.68),(x,9.68),(x+1.8,9.68)])
    chain=[(x,9.68)]
    if x!=tx:chain.append((tx,9.68+abs(x-tx)))
    track(n,chain+[(tx,13.)])
    probe=make_fp('TP'+str(i),'TestPad');probe.SetPosition(at(tx,13));pad(probe,tx,13,1.5,1.9,'1',n)
p=make_fp('TP5','TestPad');p.SetPosition(at(10.60,13));pad(p,10.60,13,1.5,1.9,'1','COM')
common=sorted([x+d for x in keys for d in (-1.8,1.8)]+[10.60])
track('COM',[(x,8.38) for x in common]);track('COM',[(10.60,8.38),(10.60,13.)])
for i,(x,y) in enumerate([(x,y) for x in (4.30,34.90) for y in (15.45,25.10)],1):
    h=make_fp('H'+str(i),'M1.6_clearance');h.SetPosition(at(x,y));pad(h,x,y,1.84,1.84,drill=1.84)
def ref_part(path,name,ref,x,y):
    fp=k.FootprintLoad(str(path),name);fp.SetReference(ref);fp.SetPosition(at(x,y));b.Add(fp)
    fp.Flip(fp.GetPosition(),k.FLIP_DIRECTION_LEFT_RIGHT);fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
    return fp
usb=ref_part(LIB/'Connector_USB.pretty','USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal','J1',19.6,3.675)
for pp in list(usb.Pads()):
    if pp.GetAttribute()==k.PAD_ATTRIB_SMD:usb.Remove(pp)
usb.SetFPID(k.LIB_ID('PocketPal','USB4105_shell_fixture'))
sd=ref_part(OUT,'Xunpu_SD-102-study-r1','J2',19.6,36.45)
sd.SetFPID(k.LIB_ID('PocketPal','Xunpu_SD-102-study-r1'))
pretty=OUT/'PocketPal.pretty';pretty.mkdir(exist_ok=True)
saved=set()
for fp in b.GetFootprints():
    title=str(fp.GetFPID().GetLibItemName())
    if title in saved:continue
    clone=k.Cast_to_FOOTPRINT(fp.Duplicate(False));clone.SetParent(b)
    if clone.GetLayer()==k.B_Cu:clone.Flip(clone.GetPosition(),k.FLIP_DIRECTION_LEFT_RIGHT)
    clone.SetPosition(vec(0,0));clone.SetReference('REF**');clone.SetValue(title)
    k.PCB_IO_KICAD_SEXPR().FootprintSave(str(pretty),clone);saved.add(title)
(OUT/'fp-lib-table').write_text('(fp_lib_table (version 7) (lib (name "PocketPal")(type "KiCad")(uri "${KIPRJMOD}/PocketPal.pretty")(options "")(descr "Pocket Pal R2 fixture")))\n')
for txt,x,y in [('PAL R2  /  KEY FIXTURE',19.6,27),('P',6.35,16.9),('C',10.6,16.9),('N',15.1,16.9),('B',24.1,16.9),('S',32.2,16.9)]:
    s=k.PCB_TEXT(b);s.SetLayer(k.F_SilkS);s.SetText(txt);s.SetTextSize(vec(.82,.82));s.SetTextThickness(k.FromMM(.13));s.SetPosition(at(x,y));b.Add(s)
# Verify flips by board coordinates against the 3-D model before saving.
for fp,expected in [(usb,[(19.6-2.89,3.675+2.605),(19.6+2.89,3.675+2.605)]),
                    (sd,[(19.6-11.5,36.45-23),(19.6+9.5,36.45-23)])]:
    found={tuple(z.GetPosition()) for z in fp.Pads() if z.GetAttribute()==k.PAD_ATTRIB_NPTH}
    assert found=={tuple(at(*xy)) for xy in expected},(fp.GetReference(),found,expected)
b.BuildConnectivity();k.SaveBoard(str(OUT/'Pocket-Pal-R2-key-fixture.kicad_pcb'),b)

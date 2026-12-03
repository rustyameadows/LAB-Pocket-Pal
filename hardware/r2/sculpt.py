"""B-spline sidewalls from 96 radial samples of the released Dunes R14 lid."""
import json, math
from pathlib import Path
import cadquery as cq
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism
from OCP.gp import gp_Vec

SAMPLES=json.loads(Path(__file__).with_name('dunes-profile.json').read_text())['normalized_radii']
def square_r(a):
    # Exact radial intersection with the 38.7 mm rounded-square mating band.
    u,v=sorted((abs(math.cos(a)),abs(math.sin(a))),reverse=True)
    half,corner=19.35,2.80
    if half*v/u<=half-corner:return half/u
    b=(half-corner)*(u+v)
    return b+math.sqrt(max(0,b*b-2*(half-corner)**2+corner*corner))
def ring(z,weight,roll=0):
    vs=[]
    for i,row in enumerate(SAMPLES):
        a=2*math.pi*i/len(SAMPLES);ux,uy=math.cos(a),math.sin(a)
        base=square_r(a)
        # Preserve exact source side lobe phasing, transferred to this square aspect.
        swell=19.35*(row[2]-row[0])*weight
        y=19.6+base*uy
        guard=1.
        if abs(ux)>.8:
            dist=min(abs(y-14.4),abs(y-29.7))
            guard=.39+.61*(1-math.exp(-(dist/3.3)**2))
        radius=base+swell-roll*guard
        vs.append(cq.Vector(19.6+radius*ux,19.6+radius*uy,z))
    return cq.Wire.assembleEdges([cq.Edge.makeSpline(vs,periodic=True)])
def skin(sections):
    return cq.Solid.makeLoft([ring(*row) for row in sections],ruled=False)
def front_stock():
    return skin([(1,0,.10),(1.35,0,.035),(2.55,0,.018),
                 (3.85,0,.018),(5.0,0,.028),(5.95,0,.06)])
def rear_ring(z, inset, roll):
    """Carry the grip scallops into the mating land and roll only inward."""
    pts=[]
    for i,row in enumerate(SAMPLES):
        a=2*math.pi*i/len(SAMPLES)
        ux,uy=math.cos(a),math.sin(a)
        r=square_r(a)
        x,y=r*ux,r*uy
        # The sampled left/right lobes at the source grip's widest section
        # define the seam. Use the spaces between the lobes to take material away.
        side=max(0.,min(1.,(abs(x)-14.)/4.0))
        side=side*side*(3-2*side)
        amplitude=19.35*(row[2]-row[0])*abs(ux)
        hollow=max(0.,min(1.,(1.26-amplitude)/1.05))
        setback=1.15 + 1.55*side*hollow
        # Confine the long-side roundover near the screw seats. Its crest still
        # rolls inward as it approaches the rear face.
        py=19.6+y
        boss_distance=min(abs(py-15.45),abs(py-25.10))
        roll_at_side=.14+.86*(1-math.exp(-(boss_distance/4.4)**4))
        x=x*(19.60-setback-inset-roll*roll_at_side)/19.35
        y=y*(19.60-.80-.60*inset-.83*roll)/19.35
        pts.append(cq.Vector(19.60+x,19.60+y,z))
    return cq.Wire.assembleEdges([cq.Edge.makeSpline(pts,periodic=True,parameters=list(range(len(pts)+1)))])

def rear_stock():
    # Widest and longest at the board. Every lower ring recedes toward the back.
    sections=[(0,0,0),(-.55,.035,0),(-2.2,.10,0),(-5.6,.17,0),
              (-8.9,.22,.02),(-10.05,.24,.12),(-10.95,.25,.32),
              (-11.65,.26,.68),(-12.18,.27,1.16),(-12.43,.27,1.70),
              (-12.50,.27,2.16)]
    from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
    loft=BRepOffsetAPI_ThruSections(True,False)
    loft.CheckCompatibility(False)
    loft.SetMaxDegree(3)
    for row in sections:
        loft.AddWire(rear_ring(*row).wrapped)
    loft.Build()
    return cq.Solid(loft.Shape())
def rear_relief():
    # R1 Dunes wave field in the parent pack's installed coordinates. Fade it before
    # the perimeter roll so the back and the grip share a continuous shoulder.
    def surface(u,v):
        x=-2+43.2*u;y=-2+43.2*v
        xx=(x-19.6)*1.60;yy=(y-19.6)*2.50
        phase=2*math.pi*(yy+.42*xx+4.8*math.sin((xx+4)/12.5+yy/49)+1.6*math.sin(xx/7.5-yy/21))/25.8
        ridge=(.5+.5*math.cos(phase))**1.52
        depth=min(x,39.2-x,y,39.2-y);t=max(0.,min(1.,(depth-2.8)/4.0));fade=t*t*(3-2*t)
        amplitude=(1.94+.56*math.cos(xx/14.2-yy/16.8)+.35*math.sin(xx/15.5+yy/17.5))/2.8
        return x,y,-12.58+.45*fade*amplitude*(1-ridge)
    face=cq.Workplane('XY').parametricSurface(surface,N=35,tol=.025,minDeg=3,maxDeg=5).val()
    return cq.Shape.cast(BRepPrimAPI_MakePrism(face.wrapped,gp_Vec(0,0,-5)).Shape())
def oval_face(x):
    # Elliptical sections give the finger a soft, continuously crowned oval with
    # neither a rectangular flat nor square ends. Positive Y is inward travel.
    rim=cq.Wire.makeEllipse(2.30,1.0,cq.Vector(x,.60,2.65),cq.Vector(0,1,0),cq.Vector(1,0,0))
    barrel=cq.Solid.extrudeLinear(rim,[],cq.Vector(0,.92,0))
    # An affine image of a hemisphere supplies an actual convex ellipsoidal crown.
    hemi=cq.Solid.makeSphere(1,cq.Vector(0,0,0),cq.Vector(0,-1,0),0,90)
    scale=cq.Matrix([[2.30,0,0,x],[0,.28,0,.60],[0,0,1.,2.65],[0,0,0,1]])
    return barrel.fuse(hemi.transformGeometry(scale)).clean()
def oval_aperture(x):
    # PCB-side assembly channel terminates above the exposed board in a thin
    # detachable sill; the outside aperture presents as a complete oval.
    e=cq.Wire.makeEllipse(2.51,1.20,cq.Vector(x,.05,2.65),cq.Vector(0,1,0),cq.Vector(1,0,0))
    return cq.Solid.extrudeLinear(e,[],cq.Vector(0,1.50,0))

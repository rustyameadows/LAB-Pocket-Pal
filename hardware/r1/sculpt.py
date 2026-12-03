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
    return skin([(1,0,.10),(1.35,.05,0),(2.55,.33,0),(3.85,.45,0),(5.0,.28,0),(5.95,0,.06)])
def rear_stock():
    return skin([(0,0,.09),(-.55,.035,0),(-2.25,.43,0),(-4.8,.92,0),(-7.4,1.06,.015),
                 (-9.35,1.04,.035),(-10.2,.99,.10),(-11.05,.93,.33),(-11.79,.84,.82),
                 (-12.23,.76,1.46),(-12.43,.69,2.02),(-12.50,.65,2.58)])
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
        return x,y,-12.58+.86*fade*amplitude*(1-ridge)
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

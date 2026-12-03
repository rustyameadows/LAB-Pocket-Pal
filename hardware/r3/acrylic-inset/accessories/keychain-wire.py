"""Seven-strand red cable following the real diagonal bore, with a two-part threaded closure."""
from pathlib import Path
import numpy as np, trimesh, math
p=Path(__file__).resolve().parent/'wire-meshes'
p.mkdir(exist_ok=True)
t=np.array([1,-1,0.])/np.sqrt(2)
q=np.array([1,1,0.])/np.sqrt(2)*np.cos(np.deg2rad(48)) + np.array([0,0,-np.sin(np.deg2rad(48))])
normal=np.cross(t,q)
origin=np.array([36.80,36.80,4.15])
width=11.4;radius=16.4;length=2*width+2*np.pi*radius
mid=1.5*width+np.pi*radius
def trajectory(s):
 s=s%length
 if s<=width:return (s-width/2,0,1,0)
 s-=width
 if s<=np.pi*radius:
  a=-np.pi/2+s/radius;return (width/2+radius*np.cos(a),radius+radius*np.sin(a),-np.sin(a),np.cos(a))
 s-=np.pi*radius
 if s<=width:return (width/2-s,2*radius,-1,0)
 s-=width;a=np.pi/2+s/radius;return (-width/2+radius*np.cos(a),radius+radius*np.sin(a),-np.sin(a),np.cos(a))
def sweep(curve,rad,base):
 seg=8;direc=np.gradient(curve,axis=0);direc/=np.linalg.norm(direc,axis=1)[:,None]
 side=np.cross(direc,base);side/=np.linalg.norm(side,axis=1)[:,None];up=np.cross(direc,side)
 phi=np.arange(seg)*2*np.pi/seg
 rings=curve[:,None,:]+rad*(side[:,None,:]*np.cos(phi)[None,:,None]+up[:,None,:]*np.sin(phi)[None,:,None])
 return shell(rings)
def shell(rings):
 n,k=rings.shape[:2];idx=np.arange(k*(n-1)).reshape((-1,k))
 nidx=np.roll(idx,-1,axis=1)
 faces=np.concatenate([np.stack((idx,nidx,idx+k),-1).reshape((-1,3)),np.stack((nidx,nidx+k,idx+k),-1).reshape((-1,3))])
 ends=np.array([[0,j+1,j] for j in range(1,k-1)]+[[(n-1)*k,(n-1)*k+j,(n-1)*k+j+1] for j in range(1,k-1)])
 mesh=trimesh.Trimesh(vertices=rings.reshape((-1,3)),faces=np.vstack((faces,ends)),process=True)
 if mesh.volume<0:mesh.invert()
 return mesh
ss=np.linspace(mid+4.30,mid+length-4.30,1750)
v=np.array([trajectory(s) for s in ss])
curve=origin+v[:,0,None]*t+v[:,1,None]*q;d=v[:,2,None]*t+v[:,3,None]*q
side=np.cross(d,normal)
cables=[sweep(curve,.28,normal)]
for i in range(6):
 phi=2*np.pi*ss/3.8+i*np.pi/3
 axis=curve+.444*(np.cos(phi)[:,None]*normal+np.sin(phi)[:,None]*side)
 cables.append(sweep(axis,.256,normal))
cable=trimesh.util.concatenate(cables)
cable.export(p/'strand.stl')
center=origin+q*2*radius
def lathe(points,knurl=False):
 xs=np.array([a for a,b in points]);rs=np.array([b for a,b in points]);theta=np.arange(96)*2*np.pi/96
 rad=rs[:,None]+np.zeros((len(rs),len(theta)))
 if knurl:
  window=np.clip((xs+3.7)/.35,0,1)*np.clip((.55-xs)/.35,0,1)
  h=.5*(np.cos(24*theta[None,:]+xs[:,None]*7.6)+np.cos(24*theta[None,:]-xs[:,None]*7.6))
  rad+=.10*window[:,None]*h
 rings=center+xs[:,None,None]*t+rad[:,:,None]*(np.cos(theta)[None,:,None]*q+np.sin(theta)[None,:,None]*normal)
 return shell(rings)
raw=[(-5.2,.79),(-4.95,.97),(-4.55,.99),(-4.15,1.22),(-3.85,1.48),(-3.6,1.52),(.65,1.52),(.83,1.43),(.90,1.41)]
xs=np.sort(np.unique(np.r_[[x for x,y in raw],np.linspace(-3.8,.7,85)]));rr=np.interp(xs,*np.array(raw).T)
female=lathe(list(zip(xs,rr)),True)
male=lathe([(1.04,.89),(1.22,.89),(1.30,.86),(2.50,.86),(2.56,.79),(2.67,.79),(2.75,.86),(3.61,.86),(4.22,.83),(4.82,.82),(5.12,.73)])
# A short exposed neck joins the two collars; the closed sleeve conceals the male thread.
neck=lathe([(-1.35,.68),(1.16,.68)])
th=np.linspace(0,2*np.pi*5,230);xs=np.linspace(-1.3,1.1,len(th))
helix=center+xs[:,None]*t+.785*(np.cos(th)[:,None]*q+np.sin(th)[:,None]*normal)
thread=sweep(helix,.105,t)
female.export(p/'barrel-female.stl');male.export(p/'barrel-male.stl');trimesh.util.concatenate([neck,thread]).export(p/'thread.stl')
print('Loop od',width+2*radius+1.40,2*radius+1.4,'OD cable 1.40 mm, nominal male major 1.78 mm')
print(cable.bounds.tolist())

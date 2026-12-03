"""Transfer the Pocket battery lid's measured face onto two inset Pocket Pal fit tests."""
import argparse
import hashlib
import json
import tempfile
from pathlib import Path

import cadquery as cq
import manifold3d as mf
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
R2 = HERE.parent
LID_SHA256 = "7b331fdf7ebf4190bbcdef66fbf680816df44a8eb5fbecae5b99c802a0c5634e"
# Source face patch half-width / half-length (mm) and vertical relief scale.
# The longer crop on Deep Dunes puts an additional crest under the thumb.
STYLES = {"soft-dunes": (20.8, 27.6, 1.00), "deep-dunes": (26.0, 37.5, 1.65)}
PCB_WIDTH = 39.2
LENS_Z = 7.3
# The R2 pouch-pocket floor is at 18.55 in the lens-down print coordinates.
BLEND_START = 18.62


def read_solid(path):
    mesh = trimesh.load_mesh(path)
    solid = mf.Manifold(mf.Mesh(np.float32(mesh.vertices), np.uint32(mesh.faces)))
    if solid.status() != mf.Error.NoError:
        raise ValueError(f"Invalid boundary mesh in {path}")
    return solid, mesh


def sample_lid(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != LID_SHA256:
        raise ValueError("Expected the released standard Dunes R14 lid")
    lid, _ = read_solid(path)
    # The central patch leaves out the donor fasteners, openings and perimeter roll.
    xs = np.linspace(-27, 27, 145)
    ys = np.linspace(-39, 39, 209)
    z = np.array([[lid.ray_cast((x, y, 17), (x, y, 5))[0].position[2]
                   for x in xs] for y in ys])
    return xs, ys, z


def interpolate(grid, x, y):
    xs, ys, heights = grid
    ix = np.clip((x-xs[0])/(xs[1]-xs[0]), 0, len(xs)-1.000001)
    iy = np.clip((y-ys[0])/(ys[1]-ys[0]), 0, len(ys)-1.000001)
    col, row = ix.astype(int), iy.astype(int)
    fx, fy = ix-col, iy-row
    return ((1-fy)*((1-fx)*heights[row,col] + fx*heights[row,col+1])
            + fy*((1-fx)*heights[row+1,col] + fx*heights[row+1,col+1]))


def ease(x):
    t = np.clip(x, 0., 1.)
    return t*t*t*(t*(6*t-15)+10)


def reshape(base, grid, style):
    sx, sy, height = STYLES[style]

    def deform(points):
        p = np.array(points, copy=True)
        x, y, z = p.T
        u, v = (x-19.6)/18.7, (y-19.6)/18.8
        donor = interpolate(grid, sx*u, sy*v)
        crest = np.clip((donor-11.45)/2.15, 0., 1.)
        # A broad crown transitions into the existing palm-side roundover.
        # Keep a trace of each wave across the shoulder to avoid a rectangular rim.
        radius = (u**4 + v**4)**.25
        crown = 1-ease((radius-.12)/1.08)
        wave = height*(.49+.51*crown)*crest
        p[:,2] = z + ease((z-BLEND_START)/1.08)*(-.12+.38*crown+wave)
        return p

    # Deform a continuous surface so the shoulder has no cut-and-rejoin seam.
    # Discard redundant triangles in the unchanged body before STL export.
    return base.refine_to_length(.48).warp_batch(deform).simplify(.0001)


def export_checked(solid, path):
    if solid.status()!=mf.Error.NoError or len(solid.decompose())!=1:
        raise ValueError(f"Disconnected solid for {path.name}")
    m = solid.to_mesh()
    mesh = trimesh.Trimesh(vertices=m.vert_properties[:,:3], faces=m.tri_verts, process=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(path)
    final, disk = read_solid(path)
    if not (disk.is_watertight and disk.is_winding_consistent and disk.is_volume
            and len(final.decompose())==1 and np.all(np.bincount(disk.edges_unique_inverse)==2)):
        raise ValueError(f"STL round-trip failed for {path.name}")
    # Also rule out an enclosed void or disconnected internal triangle skin.
    parents = list(range(len(disk.faces)))

    def root(i):
        while i!=parents[i]:
            parents[i] = parents[parents[i]]
            i = parents[i]
        return i

    for i,j in disk.face_adjacency:
        parents[root(i)]=root(j)
    if len({root(i) for i in range(len(parents))})!=1:
        raise ValueError(f"Multiple surface components in {path.name}")
    return final


def surface_z(solid,x,y):
    return solid.ray_cast((x,y,25.), (x,y,14.))[0].position[2]


def proof(fit, shell, original):
    bounds = fit.bounding_box()
    if not np.allclose(bounds[:5], original.bounding_box()[:5], atol=.002):
        raise ValueError("Lateral envelope or build-plate height changed")
    # The source is flat on its lens. Sample the unchanged board/cartridge and
    # the mate and finger scallops (below the sculpted face) in that frame.
    for z in [2.4, 6.8, 7.30+.015, 11.4, 15.75, 18.4]:
        a,b = fit.slice(z), original.slice(z)
        if (a-b).area()+(b-a).area()>.003:
            raise ValueError(f"Section changed below the palm face at Z={z}")
    centers = np.linspace(5.25,33.95,161)
    line = np.array([surface_z(fit,19.6,y) for y in centers])
    # Thickness above the flat battery-pocket floor in the hollow working shell.
    floor = []
    face_difference = []
    for x in np.linspace(7,32.2,46):
        for y in np.linspace(3.5,35.7,56):
            height = surface_z(shell,x,y)
            floor.append(height-18.55)
            face_difference.append(abs(height-surface_z(fit,x,y)))
    if max(face_difference)>.08:
        raise ValueError("Exterior of one-piece print differs from hollow rear")
    # At each screw post, probe the surrounding material and verify the bore
    # remains clear to the same seat from the back.
    annulus = []
    for x in [4.30,34.90]:
        for y in [15.45,25.10]:
            if shell.ray_cast((x,y,24.),(x,y,12.)):
                raise ValueError("Obstructed screw bore")
            for a in np.linspace(0,2*np.pi,72,endpoint=False):
                annulus.append(surface_z(shell,x+2.15*np.cos(a),y+2.15*np.sin(a)))
    if min(floor)<.85 or min(annulus)<19.12:
        raise ValueError("Rear floor or screw-head support is too thin")
    return dict(stl_watertight=True, connected_surface_count=1,
                whole_fit_dimensions_mm=[round(bounds[i+3]-bounds[i],3) for i in range(3)],
                rear_width_at_seam_mm=round(shell.bounding_box()[3]-shell.bounding_box()[0],3),
                seated_card_projection_mm=round(bounds[4]-PCB_WIDTH,3),
                centerline_crest_to_trough_mm=round(float(np.ptp(line)),3),
                sampled_minimum_pocket_floor_mm=round(float(min(floor)),3),
                maximum_sampled_fit_to_shell_face_difference_mm=round(float(max(face_difference)),3),
                floor_samples=len(floor),clear_screw_bores=4)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference_lid',type=Path)
    parser.add_argument('--out',type=Path,default=HERE)
    args=parser.parse_args()
    grid = sample_lid(args.reference_lid)
    fit, _ = read_solid(R2/'print/one-piece-fit-test.stl')
    assembly = cq.Assembly.load(str(R2/'Pocket-Pal-R2.step'))
    node = assembly.objects['battery_back']
    with tempfile.TemporaryDirectory() as tmp:
        local=Path(tmp)/'back.stl'
        cq.exporters.export(node.obj.moved(node.loc),str(local),tolerance=.025,angularTolerance=.10)
        shell, _ = read_solid(local)
    shell = shell.rotate((0,180,0)).translate((PCB_WIDTH,0,LENS_Z))
    results = {}
    for style in STYLES:
        stem=f'Pocket-Pal-R2-inset-{style}'
        sample=export_checked(reshape(fit, grid, style), args.out/'fit-tests'/f'{stem}-fit.stl')
        # The separate shell uses the same face, with its board mating rim on Z=0.
        back=reshape(shell,grid,style)
        rear=export_checked(back.translate((0,0,-LENS_Z)),args.out/'rear-shells'/f'{stem}-back.stl')
        results[style]=proof(sample,rear.translate((0,0,LENS_Z)),fit)
        print(style,results[style],flush=True)
    (args.out/'geometry-checks.json').write_text(json.dumps(results, indent=2)+'\n')


if __name__=='__main__':
    main()

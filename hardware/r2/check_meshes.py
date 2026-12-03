"""Validate print solids and sample the Dunes tray walls. Run after model.py --render-meshes."""
import argparse
import json
from pathlib import Path

import manifold3d as mf
import numpy as np
import trimesh


def load_solid(path):
    mesh = trimesh.load_mesh(path)
    solid = mf.Manifold(mf.Mesh(np.float32(mesh.vertices), np.uint32(mesh.faces)))
    if solid.status() != mf.Error.NoError:
        raise ValueError(f"Invalid manifold in {path}: {solid.status()}")
    return solid, mesh


def first_coordinate(solid, start, end, axis):
    intersections = solid.ray_cast(start, end)
    if not intersections:
        raise ValueError(f"No surface on ray from {start} to {end}")
    return intersections[0].position[axis]


def check(directory):
    prints = {}
    for path in sorted((directory / "print").glob("*.stl")):
        solid, mesh = load_solid(path)
        prints[path.name] = {
            "watertight": bool(mesh.is_watertight),
            "consistent_winding": bool(mesh.is_winding_consistent),
            "positive_volume": bool(mesh.volume > 0),
            "connected_solids": len(solid.decompose()),
        }

    rear, _ = load_solid(directory / "meshes" / "battery_back.stl")
    floor = [
        -11.25 - first_coordinate(rear, (x, y, -18), (x, y, -8), 2)
        for x in np.linspace(6.9, 32.3, 13)
        for y in np.linspace(3.4, 35.8, 27)
    ]
    bay = [
        first_coordinate(rear, (45, y, z), (33, y, z), 0) - 35.02
        for z in np.linspace(-4.75, -.25, 7)
        for y in np.linspace(3.05, 9.50, 18)
    ]
    wire_wall = [
        1.84 - first_coordinate(rear, (x, -3, z), (x, 3, z), 1)
        for z in np.linspace(-8.65, -5.05, 7)
        for x in np.linspace(26.70, 33.45, 14)
    ]
    def ledge(y, z, right):
        x = first_coordinate(rear, (45 if right else -4, y, z),
                             (34 if right else 5, y, z), 0)
        return 39.2 - x if right else x

    side_y = np.linspace(4.1, 35.1, 125)
    seam = [ledge(y,-.015,right) for right in (False,True) for y in side_y]
    side = [ledge(y,-7.2,True) for y in side_y]
    # Positive drift indicates a lower section getting wider than the seam.
    outward_drift=max(ledge(y,-.015,right)-ledge(y,z,right)
                      for right in (False,True) for y in side_y
                      for z in np.linspace(-.30,-11.8,15))
    # A 0.40 mm annulus around the head recess must survive both the scallops
    # and the cell pocket. Count vertical material spans along the annulus.
    annulus_ok=True
    for x in (4.30,34.90):
        for y in (15.45,25.10):
            for angle in np.linspace(0,2*np.pi,72,endpoint=False):
                px=x+2.15*np.cos(angle); py=y+2.15*np.sin(angle)
                hits=rear.ray_cast((px,py,-14),(px,py,-8.61))
                if len(hits)!=1 or hits[0].position[2]>-11.98:
                    annulus_ok=False
    passed = len(prints) == 6 and all(
        item["watertight"] and item["consistent_winding"] and item["positive_volume"]
        and item["connected_solids"] == 1 for item in prints.values()
    )
    return {
        "printed_STLs": prints,
        "sampled_rear_floor_min_wall_mm": round(min(floor), 3),
        "rear_floor_samples": len(floor),
        "sampled_outer_connector_bay_min_wall_mm": round(min(bay), 3),
        "sampled_wire_channel_front_wall_mm":round(min(wire_wall),3),
        "lateral_setback_at_seam_mm":[round(min(seam),3),round(max(seam),3)],
        "sampled_max_outward_drift_below_seam_mm":round(max(0,outward_drift),3),
        "screw_head_annulus_0p40mm_pass":bool(annulus_ok),
        "connector_bay_samples": len(bay),
        "grip_right_side_peak_to_valley_mm": round(max(side) - min(side), 3),
        "checks_pass": bool(passed and min(floor) > .8 and min(bay) > .75 and min(wire_wall) > .75 and min(seam)>1.0 and max(seam)-min(seam)>1.3 and outward_drift<.04 and annulus_ok),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Build directory with print/ and meshes/")
    args = parser.parse_args()
    result = check(args.directory)
    (args.directory / "mesh-checks.json").write_text(json.dumps(result, indent=2) + "\n")
    if not result["checks_pass"]:
        raise SystemExit("One or more mesh checks failed")

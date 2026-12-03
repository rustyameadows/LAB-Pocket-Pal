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
        -10.75 - first_coordinate(rear, (x, y, -18), (x, y, -8), 2)
        for x in np.linspace(6.9, 32.3, 13)
        for y in np.linspace(3.4, 35.8, 27)
    ]
    bay = [
        first_coordinate(rear, (45, y, z), (33, y, z), 0) - 37.75
        for z in np.linspace(-10.1, -4.4, 6)
        for y in np.linspace(17.3, 26.3, 12)
    ]
    side = [
        first_coordinate(rear, (45, y, -7.2), (36, y, -7.2), 0)
        for y in np.linspace(4.5, 34.7, 61)
    ]
    passed = len(prints) == 6 and all(
        item["watertight"] and item["consistent_winding"] and item["positive_volume"]
        and item["connected_solids"] == 1 for item in prints.values()
    )
    return {
        "printed_STLs": prints,
        "sampled_rear_floor_min_wall_mm": round(min(floor), 3),
        "rear_floor_samples": len(floor),
        "sampled_outer_connector_bay_min_wall_mm": round(min(bay), 3),
        "connector_bay_samples": len(bay),
        "grip_right_side_peak_to_valley_mm": round(max(side) - min(side), 3),
        "checks_pass": bool(passed and min(floor) > .8 and min(bay) > .75),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Build directory with print/ and meshes/")
    args = parser.parse_args()
    result = check(args.directory)
    (args.directory / "mesh-checks.json").write_text(json.dumps(result, indent=2) + "\n")
    if not result["checks_pass"]:
        raise SystemExit("One or more mesh checks failed")

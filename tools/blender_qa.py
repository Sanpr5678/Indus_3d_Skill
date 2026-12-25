"""Read-only Blender scene audit. Run with:
blender --background scene.blend --python blender_qa.py -- --output qa-report.json
"""
import bpy
import bmesh
import json
import argparse
import sys
from pathlib import Path

def args_after_separator():
    argv = sys.argv
    return argv[argv.index("--") + 1:] if "--" in argv else []

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="blender-qa-report.json")
    opts = parser.parse_args(args_after_separator())
    report = {
        "blender_version": bpy.app.version_string,
        "blend_file": bpy.data.filepath,
        "scene": bpy.context.scene.name if bpy.context.scene else None,
        "objects": [],
        "images": [],
        "summary": {"mesh_objects": 0, "vertices": 0, "edges": 0, "polygons": 0,
                    "non_manifold_edges": 0, "objects_without_uv": [],
                    "objects_without_materials": [], "warnings": []}
    }
    for obj in bpy.data.objects:
        item = {"name": obj.name, "type": obj.type}
        if obj.type == "MESH":
            report["summary"]["mesh_objects"] += 1
            mesh = obj.data
            item.update({"vertices": len(mesh.vertices), "edges": len(mesh.edges),
                         "polygons": len(mesh.polygons),
                         "uv_layers": [uv.name for uv in mesh.uv_layers],
                         "materials": [m.name if m else None for m in mesh.materials]})
            report["summary"]["vertices"] += len(mesh.vertices)
            report["summary"]["edges"] += len(mesh.edges)
            report["summary"]["polygons"] += len(mesh.polygons)
            if not mesh.uv_layers:
                report["summary"]["objects_without_uv"].append(obj.name)
            if not any(mesh.materials):
                report["summary"]["objects_without_materials"].append(obj.name)
            bm = bmesh.new()
            bm.from_mesh(mesh)
            nonmanifold = sum(1 for e in bm.edges if not e.is_manifold)
            bm.free()
            item["non_manifold_edges"] = nonmanifold
            report["summary"]["non_manifold_edges"] += nonmanifold
            arm_mods = [m for m in obj.modifiers if m.type == "ARMATURE"]
            item["armature_modifiers"] = [m.object.name if m.object else None for m in arm_mods]
            if arm_mods and not any(g.name for g in obj.vertex_groups):
                report["summary"]["warnings"].append(f"{obj.name}: armature modifier but no vertex groups")
        report["objects"].append(item)
    for img in bpy.data.images:
        packed = bool(img.packed_file)
        path = bpy.path.abspath(img.filepath) if img.filepath else ""
        exists = bool(path and Path(path).is_file())
        report["images"].append({"name": img.name, "filepath": img.filepath,
                                 "resolved_path": path, "packed": packed,
                                 "file_exists": exists})
        if img.source == "FILE" and not packed and not exists:
            report["summary"]["warnings"].append(f"Missing external image: {img.name} ({path})")
    out = Path(opts.output).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"QA report written: {out}")
    print(json.dumps(report["summary"], indent=2))

if __name__ == "__main__":
    main()

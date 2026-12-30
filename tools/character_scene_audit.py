"""Read-only Blender scene audit for Indus character/modeling work.

Run inside Blender:
  blender --background project.blend --python tools/character_scene_audit.py
Optional output path:
  blender --background project.blend --python tools/character_scene_audit.py -- /path/report.json

This script does not modify the scene. It reports structural checks only; it does
not certify anatomy, visual quality, animation quality, or engine compatibility.
"""
import bpy
import bmesh
import json
import os
import sys
from datetime import datetime, timezone


def output_path():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    return os.path.abspath(args[0]) if args else os.path.abspath("/tmp/indus_character_scene_audit.json")


def mesh_report(obj):
    mesh = obj.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    non_manifold = sum(1 for edge in bm.edges if not edge.is_manifold)
    boundary = sum(1 for edge in bm.edges if edge.is_boundary)
    loose_vertices = sum(1 for vert in bm.verts if not vert.link_edges)
    loose_edges = sum(1 for edge in bm.edges if not edge.link_faces)
    bm.free()

    deform_groups = [group.name for group in obj.vertex_groups]
    weighted_vertices = 0
    if deform_groups:
        deform_indices = {group.index for group in obj.vertex_groups}
        for vertex in mesh.vertices:
            if any(item.group in deform_indices and item.weight > 0.00001 for item in vertex.groups):
                weighted_vertices += 1

    return {
        "object": obj.name,
        "vertices": len(mesh.vertices),
        "edges": len(mesh.edges),
        "polygons": len(mesh.polygons),
        "triangles": sum(max(0, len(poly.vertices) - 2) for poly in mesh.polygons),
        "uv_layers": [layer.name for layer in mesh.uv_layers],
        "material_slots": [slot.material.name if slot.material else None for slot in obj.material_slots],
        "vertex_groups": deform_groups,
        "weighted_vertices": weighted_vertices,
        "non_manifold_edges": non_manifold,
        "boundary_edges": boundary,
        "loose_vertices": loose_vertices,
        "loose_edges": loose_edges,
        "has_custom_normals": bool(getattr(mesh, "has_custom_normals", False)),
    }


def main():
    meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    armatures = [obj for obj in bpy.context.scene.objects if obj.type == "ARMATURE"]
    mesh_rows = [mesh_report(obj) for obj in meshes]
    skinned = [row for row in mesh_rows if row["weighted_vertices"] > 0]
    issues = []

    if not meshes:
        issues.append("No mesh objects found in the active scene.")
    if not armatures:
        issues.append("No armature found; this may be valid for a static prop, but not a rigged character.")
    if armatures and not skinned:
        issues.append("Armature exists but no mesh has detected weighted vertices.")
    for row in mesh_rows:
        if not row["uv_layers"]:
            issues.append(f'{row["object"]}: no UV layer detected.')
        if row["non_manifold_edges"]:
            issues.append(f'{row["object"]}: {row["non_manifold_edges"]} non-manifold edges detected.')
        if row["loose_vertices"] or row["loose_edges"]:
            issues.append(f'{row["object"]}: loose geometry detected.')
        if not row["material_slots"]:
            issues.append(f'{row["object"]}: no material slots detected.')

    report = {
        "tool": "Indus Character Scene Audit",
        "schema_version": 1,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "blend_file": bpy.data.filepath or None,
        "blender_version": bpy.app.version_string,
        "scene": bpy.context.scene.name,
        "counts": {
            "mesh_objects": len(meshes),
            "armatures": len(armatures),
            "materials": len(bpy.data.materials),
            "actions": len(bpy.data.actions),
            "cameras": sum(1 for obj in bpy.context.scene.objects if obj.type == "CAMERA"),
        },
        "armatures": [{
            "object": obj.name,
            "bones": len(obj.data.bones),
            "deform_bones": sum(1 for bone in obj.data.bones if bone.use_deform),
            "actions": [action.name for action in bpy.data.actions],
        } for obj in armatures],
        "meshes": mesh_rows,
        "issues": issues,
        "status": "STRUCTURE_REVIEW_REQUIRED" if issues else "STRUCTURE_CHECKS_CLEAR",
        "limitations": [
            "Read-only structural checks only; no geometry or file changes are made.",
            "Does not judge anatomy, silhouette, topology suitability, facial quality, skinning deformation, animation, materials, or visual realism.",
            "Does not prove successful FBX export, Unreal Engine import, runtime performance, or platform compatibility.",
            "A clear report is not an AAA/production acceptance certificate."
        ],
    }
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, ensure_ascii=False)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    print(f"\nIndus audit report written to: {path}")


if __name__ == "__main__":
    main()

"""Read-only Blender scene audit.

Run with:
  blender --background scene.blend --python tools/blender_qa.py -- --output qa-report.json

Reports geometry, UVs, material/image-texture assignments, missing image files,
armatures, mesh bindings, actions/keyframes, drivers, constraints and cameras.
This is structural QA only: it cannot prove visual quality, correct anatomy,
good deformation, realistic suspension, or successful gameplay behaviour.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import bpy
import bmesh


def args_after_separator():
    argv = sys.argv
    return argv[argv.index("--") + 1:] if "--" in argv else []


def action_keyframe_count(action):
    """Best-effort support for legacy and newer Blender action layouts."""
    count = 0
    fcurves = getattr(action, "fcurves", None)
    if fcurves is not None:
        for curve in fcurves:
            count += len(getattr(curve, "keyframe_points", []))
        return count
    # Blender versions with layered/slotted actions may not expose action.fcurves.
    for layer in getattr(action, "layers", []):
        for strip in getattr(layer, "strips", []):
            for channelbag in getattr(strip, "channelbags", []):
                for curve in getattr(channelbag, "fcurves", []):
                    count += len(getattr(curve, "keyframe_points", []))
    return count


def image_info(image):
    packed = bool(getattr(image, "packed_file", None))
    path = bpy.path.abspath(image.filepath) if image.filepath else ""
    exists = bool(path and Path(path).is_file())
    return {
        "name": image.name,
        "filepath": image.filepath,
        "resolved_path": path,
        "packed": packed,
        "file_exists": exists,
        "size": list(image.size) if image.size else None,
        "source": image.source,
    }


def material_info(material):
    if material is None:
        return None
    image_nodes = []
    if material.use_nodes and material.node_tree:
        for node in material.node_tree.nodes:
            if node.type == "TEX_IMAGE" and node.image:
                image_nodes.append(node.image.name)
    return {
        "name": material.name,
        "uses_nodes": bool(material.use_nodes),
        "image_texture_nodes": image_nodes,
        "image_texture_count": len(image_nodes),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="blender-qa-report.json")
    opts = parser.parse_args(args_after_separator())

    report = {
        "blender_version": bpy.app.version_string,
        "blend_file": bpy.data.filepath,
        "scene": bpy.context.scene.name if bpy.context.scene else None,
        "render_engine": bpy.context.scene.render.engine if bpy.context.scene else None,
        "active_camera": bpy.context.scene.camera.name if bpy.context.scene and bpy.context.scene.camera else None,
        "objects": [],
        "images": [],
        "actions": [],
        "armatures": [],
        "summary": {
            "mesh_objects": 0,
            "vertices": 0,
            "edges": 0,
            "polygons": 0,
            "triangles": 0,
            "non_manifold_edges": 0,
            "objects_without_uv": [],
            "objects_without_materials": [],
            "materials": 0,
            "materials_with_image_textures": 0,
            "image_texture_nodes": 0,
            "armatures": 0,
            "armature_bones": 0,
            "meshes_bound_to_armatures": 0,
            "actions": 0,
            "keyframes": 0,
            "objects_with_constraints": 0,
            "drivers": 0,
            "objects_with_animation": 0,
            "warnings": [],
        },
    }

    for obj in bpy.data.objects:
        item = {
            "name": obj.name,
            "type": obj.type,
            "parent": obj.parent.name if obj.parent else None,
            "constraints": [
                {"name": c.name, "type": c.type,
                 "target": c.target.name if getattr(c, "target", None) else None}
                for c in obj.constraints
            ],
            "has_animation_data": bool(obj.animation_data),
            "active_action": (
                obj.animation_data.action.name
                if obj.animation_data and obj.animation_data.action else None
            ),
            "vertex_groups": [g.name for g in obj.vertex_groups] if obj.type == "MESH" else [],
        }

        if obj.constraints:
            report["summary"]["objects_with_constraints"] += 1

        if obj.animation_data:
            report["summary"]["objects_with_animation"] += 1
            if obj.animation_data.action:
                item["active_action"] = obj.animation_data.action.name

        if obj.type == "MESH":
            report["summary"]["mesh_objects"] += 1
            mesh = obj.data
            mesh.calc_loop_triangles()
            mats = [material_info(m) for m in mesh.materials]
            item.update({
                "vertices": len(mesh.vertices),
                "edges": len(mesh.edges),
                "polygons": len(mesh.polygons),
                "triangles": len(mesh.loop_triangles),
                "uv_layers": [uv.name for uv in mesh.uv_layers],
                "materials": mats,
                "armature_modifiers": [
                    m.object.name if m.object else None
                    for m in obj.modifiers if m.type == "ARMATURE"
                ],
            })
            report["summary"]["vertices"] += len(mesh.vertices)
            report["summary"]["edges"] += len(mesh.edges)
            report["summary"]["polygons"] += len(mesh.polygons)
            report["summary"]["triangles"] += len(mesh.loop_triangles)

            if not mesh.uv_layers:
                report["summary"]["objects_without_uv"].append(obj.name)
            if not any(mesh.materials):
                report["summary"]["objects_without_materials"].append(obj.name)

            bm = bmesh.new()
            bm.from_mesh(mesh)
            nonmanifold = sum(1 for edge in bm.edges if not edge.is_manifold)
            bm.free()
            item["non_manifold_edges"] = nonmanifold
            report["summary"]["non_manifold_edges"] += nonmanifold

            bound = any(m.type == "ARMATURE" and m.object for m in obj.modifiers)
            if bound:
                report["summary"]["meshes_bound_to_armatures"] += 1
                if not any(group.name for group in obj.vertex_groups):
                    report["summary"]["warnings"].append(
                        f"{obj.name}: armature modifier exists but no vertex groups were found"
                    )

            for mat in mats:
                if mat:
                    report["summary"]["materials"] += 1
                    report["summary"]["image_texture_nodes"] += mat["image_texture_count"]
                    if mat["image_texture_count"]:
                        report["summary"]["materials_with_image_textures"] += 1

        elif obj.type == "ARMATURE":
            bones = list(obj.data.bones)
            report["armatures"].append({
                "name": obj.name,
                "bone_count": len(bones),
                "bones": [bone.name for bone in bones],
                "pose_bone_count": len(obj.pose.bones),
                "action": item["active_action"],
            })
            report["summary"]["armatures"] += 1
            report["summary"]["armature_bones"] += len(bones)

        report["objects"].append(item)

    for action in bpy.data.actions:
        keyframes = action_keyframe_count(action)
        report["actions"].append({
            "name": action.name,
            "keyframe_count": keyframes,
            "frame_range": list(action.frame_range) if hasattr(action, "frame_range") else None,
        })
        report["summary"]["actions"] += 1
        report["summary"]["keyframes"] += keyframes

    for image in bpy.data.images:
        info = image_info(image)
        report["images"].append(info)
        if image.source == "FILE" and not info["packed"] and not info["file_exists"]:
            report["summary"]["warnings"].append(
                f"Missing external image: {image.name} ({info['resolved_path']})"
            )

    for obj in bpy.data.objects:
        anim = obj.animation_data
        if anim:
            report["summary"]["drivers"] += len(getattr(anim, "drivers", []))

    if not report["active_camera"]:
        report["summary"]["warnings"].append("Scene has no active camera")
    if report["summary"]["mesh_objects"] == 0:
        report["summary"]["warnings"].append("Scene contains no mesh objects")
    if report["summary"]["materials_with_image_textures"] == 0:
        report["summary"]["warnings"].append("No materials with image texture nodes were detected")
    if report["summary"]["armatures"] == 0:
        report["summary"]["warnings"].append("No armature objects detected; expected for many character/creature assets")
    if report["summary"]["actions"] == 0:
        report["summary"]["warnings"].append("No animation actions detected; expected for animated assets")

    out = Path(opts.output).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"QA report written: {out}")
    print(json.dumps(report["summary"], indent=2))


if __name__ == "__main__":
    main()

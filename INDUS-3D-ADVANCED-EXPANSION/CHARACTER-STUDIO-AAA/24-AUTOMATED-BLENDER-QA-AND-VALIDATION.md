# Manual 24 — Automated Blender QA and Production Validation

## Purpose
Provide repeatable, non-destructive checks for Blender scenes and assets. This manual adds measurable evidence to the existing QA workflows; it does not replace visual review, art direction or target-engine testing.

## 1. Validation layers
Run checks at four levels:
1. **File integrity:** project opens, expected files exist, textures resolve.
2. **Asset structure:** object types, mesh statistics, UV maps, materials, image paths, modifiers and armature links.
3. **Visual review:** silhouette, normals, shading, intersections, deformation, material response and camera framing.
4. **Delivery validation:** export opens in the receiving application and units, axes, skeleton, materials and animation survive interchange.

A passing static report does not prove the asset is beautiful, correctly rigged or engine-ready.

## 2. Blender audit script
Run `tools/blender_qa.py` with Blender's bundled Python:
```bash
blender --background project.blend --python tools/blender_qa.py -- --output qa-report.json
```
The script is read-only with respect to the scene. It reports mesh counts, non-manifold edge counts, UV/material presence, unresolved image paths, armature modifiers and basic scene inventory. It writes a JSON report to the chosen output path.

## 3. Interpreting results
- **Errors:** missing required external images or structurally invalid conditions detected by the script. Investigate before delivery.
- **Warnings:** potential issues such as missing UVs/materials, non-manifold edges or unbound armature modifiers. Some assets intentionally contain these; explain exceptions.
- **Informational:** counts and object inventory. These are not quality scores.

Do not automatically delete geometry, apply modifiers, rename objects, repack images, change color spaces or alter weights during an audit. Fixes must be separate, reviewable operations.

## 4. Asset-specific tests still required
### Characters
- Neutral, extreme and intermediate joint poses.
- Shoulder, elbow, wrist, hip, knee, ankle, neck and facial deformation.
- Weight normalization and influence limits for target engine.
- Eye, teeth, tongue, clothing and accessory intersections.
- LOD silhouette and normal consistency.

### Environments
- Scale and walkable clearances.
- Lightmap/UV requirements where applicable.
- Collision coverage and navigation.
- Foliage overdraw, shadow cost, draw calls and LOD transitions.
- Water boundaries, reflections, transparency sorting and shoreline transitions.

### Mechanical assets
- Pivot locations and hierarchy.
- Constraint ranges and collision clearances.
- Wheel/track/rotor articulation and animation limits.
- Exported axes, units and moving-part hierarchy.

## 5. Performance validation
Record the actual target hardware, resolution, engine version, quality settings and camera distance. Measure frame time, memory, draw calls, triangle count, texture memory and shader cost in the target application. Do not claim a performance target based only on polygon count or a Blender viewport preview.

## 6. Delivery report
Include source project path, exports, texture files, software versions, audit report, visual review images, target-engine test, known limitations and exact files changed. Preserve a clean source checkpoint before destructive optimization or export preparation.


## Extended structural QA output
The repository tool at tools/blender_qa.py now also reports triangle counts, material image-texture nodes, image resolution/path/packing state, armature bones, mesh-to-armature bindings, actions/keyframe counts, object animation data, constraints, drivers and active camera. Run it on every saved source project and retain the JSON report beside the asset QA. This is structural inspection only: it does not prove correct rigging, anatomy, wheel mechanics, suspension physics, visual quality or animation quality. Those require the manual's actual pose/motion tests and visual review.

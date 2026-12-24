# 05 — Retopology, UVs and Baking

## 1. Retopology goals
Create a clean production mesh that preserves silhouette and supports deformation. Sculpt remeshing is useful for exploration, but automatic remesh topology is not automatically suitable for animation. Build or refine purposeful edge flow for the intended rig.

## 2. Topology priorities
- Even polygon distribution where deformation occurs.
- Edge loops around eyes, mouth, shoulders, elbows, wrists, hips, knees and ankles.
- Support loops where a form must hold shape.
- Avoid long thin triangles and poles at high-deformation areas where possible.
- Keep hidden or rigid regions efficient.
- Separate rigid accessories from deforming body surfaces where that improves control.

## 3. High-to-low workflow
1. Preserve a clean high-poly source.
2. Create the low-poly mesh over the sculpt.
3. Confirm silhouette and surface coverage.
4. Set smoothing and hard-edge strategy.
5. Create UVs.
6. Bake normal and required auxiliary maps.
7. Inspect the result under neutral lighting and at target camera distance.

## 4. UV design
- Choose UV layout based on asset and engine requirements.
- Maintain consistent texel density within comparable material groups.
- Allocate more resolution to visible face/hands when justified by camera.
- Provide padding for mipmaps and texture filtering.
- Avoid accidental overlaps and distortion.
- Use mirrored or stacked UVs only when symmetry and material design permit.
- Keep a secondary UV set only when the target workflow needs it.

## 5. Baking
Common maps include tangent-space normal, ambient occlusion, curvature, world-space normal, position, thickness and ID masks. Use only maps required by the shader or texturing workflow.
- Match high-poly and low-poly naming.
- Check projection distance and cage.
- Inspect skewing and ray misses.
- Look for cage intersections.
- Verify tangent basis and normal-map convention in the target renderer.
- Re-bake after topology or UV changes.

## 6. Texture set planning
Plan material IDs and texture sets before painting. Excessive texture sets increase material management cost. Combine compatible surfaces when useful, but do not force unrelated surfaces into one shader just to reduce count.

## 7. Inspection checklist
View UV checker, wireframe, normal map, AO, curvature and final material separately. Inspect seams at grazing angles, elbows/knees under motion, and face/hands in close-up.

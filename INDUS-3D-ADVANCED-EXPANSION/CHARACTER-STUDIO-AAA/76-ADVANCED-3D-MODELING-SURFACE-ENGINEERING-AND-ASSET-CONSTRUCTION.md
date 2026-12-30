# Manual 76 — Advanced 3D Modeling Systems, Surface Engineering and Asset Construction

## Mission

This additive modeling manual expands Manuals 12, 17, 23, 31, 36, 38, 43, 49, 51, 58 and 59. It covers organic, hard-surface, modular, procedural and hybrid asset construction. It is not a replacement for the existing vehicle, architecture, character, vegetation, prop or environment manuals; use the subject-specific manual as well.

The goal is a clean, editable, visually convincing asset that survives shading, deformation, export and target-engine use. More polygons, more modifiers or more software do not automatically mean better modeling.

## 1. Modeling brief and reference breakdown

Before creating geometry, record:
- Intended use: hero close-up, gameplay, background, cinematic, simulation or 3D print.
- Scale, camera distance, target engine, platform and expected interaction/deformation.
- Required silhouette, functional visual relationships, material zones and separate moving parts.
- Reference source, licence/provenance and which features are observed versus inferred.

Break references into primary silhouette, secondary construction, tertiary detail, surface/material cues and assembly hierarchy. Use front/side/top or orthographic references where available. Do not infer unseen construction as fact.

## 2. Choose the right construction method

Select a method by shape and deliverable:
- Box/blockout modeling for proportion, spatial layout and early silhouette.
- Subdivision surface modeling for smooth continuous designed surfaces with support loops.
- Bevel/hard-surface workflows for controlled edge highlights and manufactured forms.
- Boolean workflows for complex cutouts, followed by topology and shading cleanup.
- Curve/sweep modeling for cables, pipes, trim, seams and repeated profiles.
- Sculpting for organic forms and freeform surface development.
- Retopology for animation, deformation, clean UVs or predictable runtime geometry.
- CAD/NURBS-style tools when dimensional accuracy and manufacturing-like surfaces are central.
- Procedural Geometry Nodes or equivalent systems for repeatable patterns, variants and large-scale distribution.
- Modular kit construction for buildings, interiors and reusable environment systems.

A mixed workflow is often best. Keep each stage reversible where practical.

## 3. Blockout to final form

Build in explicit stages:
1. Primary volumes and silhouette.
2. Secondary structure, panel breaks, joints and transitions.
3. Tertiary bevels, seams, fasteners, grooves and surface details.
4. Material boundaries and UV planning.
5. Shading and lighting review.
6. Optimization, LOD and export.

Use simple proxy geometry only during blockout or for approved distant proxies. Hero assets require designed geometry and material depth appropriate to their camera.

## 4. Hard-surface surface engineering

For hard-surface assets:
- Establish consistent real-world scale and bevel width.
- Use support loops or controlled bevels to shape highlights, not random dense edge loops.
- Keep Boolean cutters and operands organized and non-destructive until validated.
- Check face orientation, smoothing, weighted normals and bevel-normal interactions.
- Avoid coplanar overlaps, accidental internal faces, pinching, shading waves and inconsistent edge radii.
- Separate moving components and define pivots/parent hierarchy intentionally.
- Use high-poly detail to support baking only when it improves the result; do not model every micro-detail as runtime geometry.

Inspect the asset under a neutral HDRI and a grazing light. Highlight flow often exposes defects that a flat viewport hides.

## 5. Organic and deformable modeling

For organic assets:
- Build primary anatomy and silhouette before surface texture.
- Keep density concentrated where curvature, silhouette or deformation requires it.
- Use a clean retopology mesh for animation and simulation.
- Plan edge flow around joints, facial features and other deformation zones.
- Avoid poles, stretched polygons and abrupt density changes in high-strain regions.
- Separate sculpt detail from runtime geometry through tested normal/displacement baking where appropriate.

For soft/deformable objects, identify which regions stretch, compress, bend or remain rigid. Test actual poses and simulation states rather than relying on a neutral render.

## 6. Procedural and parametric modeling

Use procedural systems for repeatable structure, controlled variation and large asset families. Expose meaningful parameters such as dimensions, spacing, curvature, segment count, random seed, material assignment and detail density. Keep seeds stable for reproducible output. Add constraints so randomized variants remain structurally plausible.

For Geometry Nodes or similar systems:
- Define inputs, outputs, units and defaults.
- Keep node groups modular and named.
- Separate generation from finalization.
- Add validation for empty geometry, invalid dimensions and extreme parameter combinations.
- Save representative variants and a test scene.
- Bake or convert only when the target workflow requires it; preserve the editable procedural source.

Do not use procedural randomness as a substitute for design. Review variants for repetition, intersections, silhouette quality and material logic.

## 7. Mesh integrity and shading diagnostics

Before UVs and export, inspect:
- Non-manifold edges, holes, duplicate/internal faces and loose geometry.
- Face normals, winding, self-intersections and overlapping surfaces.
- Degenerate or extremely thin polygons.
- Ngons and poles in critical curved/deforming regions.
- Bevel consistency, smoothing boundaries and weighted-normal artifacts.
- Object scale, origin, pivot, transforms and hierarchy.
- Triangle count by asset and by LOD.

Triangulate deliberately for final engine export and inspect the triangulated result; do not rely on a different triangulation being generated at import. Preserve a clean editable source before destructive conversion.

## 8. UVs, baking and material-ready geometry

Plan seams around hidden or low-visibility areas when possible. Maintain consistent texel density for assets sharing a scene, while allowing justified hero-asset exceptions. Avoid stretched islands, accidental overlaps, poor padding and mirrored UV issues that break unique details.

For high-to-low baking:
- Match high/low object names where the baker supports name matching.
- Inspect the projection cage and frontal/rear distances.
- Check ray misses, intersections, skewing, seams and hard-edge splits.
- Validate normal-map tangent basis and channel convention in the receiving renderer.
- Inspect normal, AO, curvature, position and ID outputs separately.
- Re-bake after topology, UV, triangulation or smoothing changes.

Do not treat a successful bake dialog as proof of a clean result; inspect the texture on the model under useful lighting.

## 9. Modular assets, instances and scene assembly

Use separate objects for logical parts, moving components, materials, collision, LODs and reusable modules. Use linked duplicates/instances for repeated components where appropriate, but vary silhouette, orientation, scale or materials to avoid obvious repetition. Define pivots and attachment sockets before assembly. Preserve a source master and create task-specific derivatives.

## 10. Detail hierarchy and camera-aware optimization

Place detail where it changes silhouette, catches light, affects interaction or is visible at the intended camera distance. Use geometry for silhouette-critical features; use normal/height/roughness maps for smaller surface features where appropriate. Use decals or trim sheets only when they preserve material coherence and do not conceal missing hero geometry.

Create LODs based on measured screen-space contribution and target performance. Verify transitions in motion and under the actual lighting. Keep collision meshes separate from render meshes when the engine requires it.

## 11. Blender and Unreal Engine 5 pipeline

Blender is a strong editable authoring base for modeling, UVs, modifiers, Geometry Nodes and asset preparation. UE5 is the receiving environment for real-time material, lighting, collision, animation, Nanite/LOD and performance validation as supported by the installed version and asset type.

For each handoff:
- Record scale, axis, units, naming and export selection.
- Export only intended objects and required data.
- Re-import into a clean test project or target project copy.
- Verify normals, tangents, material slots, UV channels, pivots, hierarchy, collision and animation.
- Compare the engine result against the source render.
- Record any unsupported modifier, node feature or shading difference.

Do not assume Nanite is suitable for every asset, especially deforming skeletal content. Confirm platform and version constraints.

## 12. Modeling QA and acceptance

- [ ] Brief, intended use, references and asset provenance are recorded.
- [ ] Silhouette and scale pass multi-view review.
- [ ] Modeling method matches the shape and deliverable.
- [ ] Primary, secondary and tertiary forms are complete for the target camera.
- [ ] Non-destructive source and logical hierarchy are preserved.
- [ ] Mesh integrity and normals are clean.
- [ ] Bevels, highlights and shading are stable under neutral/grazing light.
- [ ] UVs, texel density and bakes pass visual inspection.
- [ ] Triangulation and export are deterministic.
- [ ] LODs/collision/pivots/materials work in the receiving engine.
- [ ] Performance is measured on the intended target.
- [ ] Native source, exports and QA evidence are present.

## Research references

- Blender retopology/remeshing: https://docs.blender.org/manual/en/5.4/modeling/meshes/retopology.html
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Blender Studio asset creation guide: https://studio.blender.org/tools/artist-guide/asset-creation/modeling
- Adobe Substance Painter baking and mesh maps: https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/baking/how-to-bake-mesh-maps
- Adobe mesh-map cage settings: https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/baking/mesh-map-settings
- Epic Unreal FBX skeletal mesh pipeline: https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-skeletal-mesh-pipeline-in-unreal-engine

## Completion honesty

This manual describes a production workflow; it is not a claim that any specific model or scene has been built. Record actual edits, source files, exports, imports, renders and test evidence separately.

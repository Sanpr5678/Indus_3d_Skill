# 38 — Multi-Mesh Construction, Triangle Topology and Non-Destructive Mesh Editing

## Mission
Do not default to one primitive, one mesh or one undivided object. Read the brief, identify the separate physical parts and build an appropriate object hierarchy with clean topology. Use multiple meshes when they improve editing, materials, animation, collision, reuse or performance. Use triangles deliberately where the target pipeline requires them, and remove geometry only after checking dependencies.

This manual is an additive workflow specification. It does not claim that a mesh has been created or edited until the target 3D application has actually executed and verified the operation.

## 1. Mandatory geometry planning pass
Before modeling:
1. Identify the asset's functional and visual parts.
2. Decide which parts should be separate objects, joined mesh islands, linked duplicates, instances or one continuous surface.
3. Identify deformation zones, material boundaries, moving parts, detachable parts, collision needs and level-of-detail requirements.
4. Choose the target topology: quads for editable/deforming surfaces where useful; triangles for final real-time meshes, triangulated export, or intentionally triangular designs; n-gons only where safe and supported.
5. Make a mesh/object plan before creating geometry. Do not create a single mesh merely because it is the quickest first action.

## 2. Multiple mesh and object workflow
Use multiple objects/meshes when parts need independent transforms, materials, animation, visibility, collision, reuse or editing. Examples include a character's body/clothing/hair/accessories, a vehicle's body/glass/wheels/interior, a house's walls/roof/windows/doors, and a scene's terrain/rocks/trees/props.

For every asset:
- Create logical named objects and collections; avoid names such as Cube.001 in final delivery.
- Keep pivots/origins intentional and document parent-child relationships.
- Use linked duplicates or instances for repeated identical elements when appropriate; use unique meshes only when variation is required.
- Join objects only when a unified mesh materially helps the target workflow. Joining is not automatically an optimization.
- Separate disconnected parts by loose parts or selected geometry when independent editing is required.
- Preserve source objects before destructive joining, applying, remeshing or decimation.
- Check transforms, scale, normals, material slots, UVs and object hierarchy after every major operation.

## 3. Triangle topology and triangulation
Understand the difference between a triangle face, a triangulated mesh and a triangle-count budget.

- A triangle is the basic renderable polygon in common real-time graphics pipelines.
- Model with quads when they support clean edge flow, subdivision or deformation; triangulate deliberately for export/runtime when required.
- Use a triangulate modifier or controlled triangulation step so the result is repeatable and can remain reversible during authoring.
- Inspect diagonal direction on large planar surfaces, thin features and deformation areas; avoid unexpected shading changes.
- Check face winding, normals, non-manifold edges, degenerate triangles, overlapping faces and UV seams.
- Do not triangulate blindly before sculpting, subdivision or topology-sensitive deformation.
- For final game assets, inspect the triangulated result in the target engine, not only in the DCC viewport.
- Track triangle counts by asset and LOD; reduce geometry only where silhouette, shading and deformation remain acceptable.

## 4. Safe mesh deletion and cleanup
Mesh deletion is a deliberate edit, not an automatic first step.
1. Identify the exact selected object, mesh component or loose island.
2. Check whether it is referenced by modifiers, constraints, shape keys, rigging, materials, linked duplicates, collections, instances or downstream scene elements.
3. Save a recoverable version or create a duplicate before destructive cleanup.
4. Remove only the intended vertices, edges, faces, loose geometry or whole object.
5. Recalculate/inspect normals, fill intended openings, check boundaries and verify no accidental holes or missing parts.
6. Re-run topology, UV, material, silhouette and scene checks.
7. Keep a short change note for significant deletions.

Use cleanup tools for loose vertices, duplicate vertices, degenerate geometry, internal faces and non-manifold regions only after inspection. Do not delete geometry just because it is hidden; it may support shadows, deformation, collision, reflections or later editing.

## 5. Blender operation checklist
When Blender is actually available, use the appropriate operation for the task:
- Object Mode: add, duplicate, link-duplicate, join, separate, parent, hide, isolate and organize objects.
- Edit Mode: select vertices/edges/faces, extrude, inset, bevel, bridge, merge, dissolve, split, separate, fill and delete selected components.
- Modifiers: mirror, bevel, solidify, subdivision, remesh, decimate, weighted normal and triangulate where appropriate.
- Geometry Nodes: use procedural instancing, controlled repetition, attribute-driven variation and non-destructive generation where suitable.
- Mesh inspection: overlays, face orientation, wireframe, statistics, non-manifold selection and normal display.
- Apply modifiers only when the delivery/export requirement demands it; preserve an editable source where possible.

Do not report a Blender operation as complete unless the relevant file was saved and reopened or otherwise validated.

## 6. Unreal Engine 5 handoff
For UE5, determine whether the asset should be one Static Mesh, multiple Static Mesh components, a Skeletal Mesh, instanced meshes or a Blueprint assembly. Validate pivot placement, collision, material slots, lightmap/UV requirements, Nanite suitability, LOD strategy and triangle counts. Check import warnings and inspect the asset in-engine. Do not merge meshes by default: preserve independently moving or independently managed parts.

## 7. Topology and visual QA gate
Every final asset must pass:
- No unintended missing faces, holes, duplicate/internal surfaces or disconnected fragments.
- No accidental non-manifold boundaries on surfaces intended to be closed.
- Correct face orientation and stable normals.
- No severe shading artifacts after triangulation or modifier application.
- UVs and material assignments remain intact.
- Silhouette and deformation remain acceptable at intended camera distances.
- Object names, collections, pivots and parent relationships are understandable.
- Triangle count and LODs are appropriate for the target platform.
- Scene opens without missing linked assets or broken references.

## 8. Automatic technique selection
The assistant must infer the required operations from the requested result:
- Many independently moving parts → multiple objects/components and a clear hierarchy.
- Repeated identical geometry → linked duplicates, instancing or Geometry Nodes.
- Organic deforming surface → edge-flow-aware quad topology during authoring, then validate final triangulation.
- Real-time export → inspect and control triangulation, normals, UVs and triangle budget.
- Cleanup request → inspect first, preserve a recoverable source, delete only the specified geometry, then run QA.
- Procedural asset family → reusable base meshes, parameters and non-destructive modifiers/nodes.
- Complex assembly → split into logical meshes and validate pivots, naming and dependencies.

## 9. Completion report
Report separately: object count, mesh datablock count where available, triangle count, topology operations actually performed, objects joined/separated, geometry deleted, modifiers/nodes used, QA checks passed/failed and any unverified stages. Never claim multi-mesh modeling, triangulation or deletion occurred based only on a written plan.

## 10. Safety and preservation rule
Preserve original project files and source meshes. Work on copies or versioned outputs when destructive changes are involved. Do not remove unrelated scene geometry. If the requested deletion target is ambiguous, ask which object or component should be removed before editing.

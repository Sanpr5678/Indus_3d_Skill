# Manual 78 — Geometry Glitch Diagnosis, Repair and Regression Testing

## Mission

Use this manual whenever a model looks visually realistic but contains mesh, shading, procedural-generation, deformation, intersection, export or animation glitches. A visually attractive render does not pass if the underlying asset is broken. Diagnose the actual defect class, isolate its cause, repair the source non-destructively, and rerun the same tests.

This manual is additive to Manual 76 and the relevant subject manual. It is not a substitute for inspecting the actual native project.

## 1. Capture and classify the defect

Before editing:
- Preserve an untouched source copy and record the project/version, application version, asset name and reproduction steps.
- Capture the defect in solid/unlit, wireframe, material preview and final lighting where available.
- Inspect front, side, top, perspective and close-up views.
- Determine whether the issue is geometry, topology, normals/tangents, modifiers, procedural nodes, UV/baking, rig/deformation, simulation, export/import, renderer or camera-only.
- Record expected versus observed behavior and a reproducible test case.
- Never apply a random modifier stack or global remesh as the first response.

## 2. Geometry and topology defect checks

Inspect for:
- Non-manifold boundaries, open holes and missing faces.
- Duplicate vertices/faces, loose edges/vertices and internal faces.
- Self-intersections, coplanar overlaps, z-fighting and coincident surfaces.
- Degenerate, zero-area, needle-thin or inverted polygons.
- Broken edge flow, pinching, poles in high-curvature areas and abrupt density changes.
- Incorrect face winding, inconsistent normals and flipped islands.
- Unintended disconnected components, gaps between assembled parts and floating geometry.
- Boolean remnants, sliver faces, broken bevels and modifier-generated spikes.
- Excessive subdivision, unstable smoothing and bad triangulation.

Use application-native mesh analysis and scripted audits when available. Report counts and object names, not vague “mesh cleaned” claims. Auto-repair only defects with a deterministic, understood correction. Ambiguous intersections and design-critical geometry require visual review.

## 3. Shading and normal/tangent defects

For black patches, faceting, waviness, seams or strange highlights:
- Compare flat shading, smooth shading, Auto Smooth/smoothing groups as supported, weighted normals and custom split normals.
- Check object scale and unapplied transforms where the modifier or bake depends on them.
- Check bevel width/segments, hardened normals, modifier order and overlapping bevel regions.
- Check face orientation and tangent basis.
- Check triangulation before and after export; a changed diagonal can alter shading.
- Check UV seams, mirrored UVs, tangent-space normal convention, green-channel orientation, data/non-colour import and compression.
- Re-bake after any topology, UV, smoothing or triangulation change.
- Test under a neutral material and rotating grazing light, then in the target engine.

Do not “fix” a real topology defect by hiding it with roughness, bloom, texture noise or a camera angle.

## 4. Modifier and procedural-node stability

For Blender modifiers, Geometry Nodes or equivalent procedural systems:
- Inspect modifier order, object/collection references, node sockets, attribute domains, missing inputs, field types, instance realization and geometry component types.
- Validate all exposed parameters for zero, negative, extreme and non-finite values.
- Use stable random seeds and bounded distributions.
- Prevent overlapping generated parts, invalid dimensions, zero-length curves, flipped normals and abrupt scale changes.
- Check whether generated instances are compatible with downstream modifiers, UV generation, export and collision.
- Save a small reproducible test scene and a known-good parameter preset.
- Compare viewport/evaluated geometry with the exported or baked result.

For scripts, log invalid inputs and fail clearly rather than silently outputting broken geometry. Do not swallow exceptions or silently substitute primitive geometry.

## 5. Organic, character and vegetation deformation

For characters, animals, trees and flexible objects:
- Check armature hierarchy, bone roll/orientation, parent relationships, rest pose and scale.
- Check vertex-group names, empty groups, unintended overlaps, weight normalization and weight gradients.
- Inspect corrective shape keys and their interaction with the base pose.
- Test representative extreme poses, joint bends, facial expressions and animation transitions.
- Look for collapsing volume, candy-wrapper twisting, detached surfaces, mesh penetration and unstable skinning.
- For trees, verify branch attachment, taper continuity, foliage attachment and wind hierarchy; branches must not detach or intersect unpredictably.
- For cloth/hair, inspect collision thickness, pinning, constraints, self-collision settings and simulation stability.

Do not accept a neutral-pose render as proof that a deforming asset is correct.

## 6. Hard-surface, vehicle and environment intersections

For manufactured objects and assembled scenes:
- Verify part dimensions, mating surfaces, clearances, pivot positions and hierarchy.
- Check for floating wheels, embedded body panels, intersecting doors, detached trim, gaps and inconsistent bevels.
- Verify road/building/terrain intersections, curb continuity, sidewalk alignment, road markings and prop contact.
- Check object origins and transforms before procedural placement or animation.
- Use collision proxies separate from visual meshes where appropriate.
- Inspect at both close range and intended gameplay/cinematic camera distance.

## 7. UV, bake and texture artefacts

- Detect zero-area UV islands, unintended overlap, stretched islands, insufficient padding and inconsistent texel density.
- Check bake cage, ray distances, object matching, high/low alignment, hard edges and projection skew.
- Inspect normal, AO, curvature, position and ID maps independently.
- Check image resolution, bit depth, compression, colour space and texture filtering.
- Test seams on the actual mesh under moving light.
- Do not use AO or normal maps to disguise missing geometry or incorrect material separation.

## 8. Export and receiving-engine regression

For Blender-to-UE5 or other handoff:
- Record export axis, scale, units, object selection, smoothing, triangulation, UV channels, material slots and collision setup.
- Import into a clean test project or isolated copy.
- Compare source and imported silhouette, shading, pivots, normals/tangents, materials, animation and collision.
- Verify LOD transitions, Nanite/standard mesh choice, skeletal compatibility and platform constraints as relevant.
- Check logs for import warnings and missing assets.
- Test on the actual target engine/version; a successful file export alone is not acceptance.

## 9. Repair protocol

1. Reproduce and record the original defect.
2. Identify the smallest likely root cause.
3. Duplicate/version the source; preserve the original.
4. Change one cause at a time, keeping a short change log.
5. Re-run the exact reproduction case.
6. Run adjacent regression tests to ensure the fix did not break other parts.
7. Inspect the result from multiple views and under neutral/grazing lighting.
8. Re-export/re-import when pipeline defects are possible.
9. Keep before/after evidence and the final source file.
10. If the cause cannot be established, report diagnosis status and the missing evidence; do not apply speculative destructive repairs.

## 10. Required automated and visual QA report

For each model, record:
- Project file and asset/object identifiers.
- Defect category and severity.
- Reproduction steps and before evidence.
- Diagnostic checks and measured findings.
- Root cause (confirmed, probable or unknown).
- Exact edits and affected objects.
- After evidence.
- Regression tests and outcomes.
- Export/engine validation status.
- Remaining risks and NOT TESTED items.

Use statuses: PASS, FAIL, PARTIAL, BLOCKED, NOT TESTED and N/A. A defect is PASS only after the original failure is reproduced, corrected and the same test passes.

## 11. Never pass off these as fixes

- Adding more polygons without identifying the defect.
- Voxel remesh or decimation that destroys silhouette, UVs, rigging or hard-surface detail.
- Applying every modifier without preserving the editable source.
- Smoothing away sharp design edges.
- Hiding intersections inside the camera view.
- Adding noise, bevels, bloom or reflections to conceal shading defects.
- Replacing failed procedural output with a generic primitive without reporting failure.
- Claiming automated validation from a render alone.
- Claiming a fix without opening and inspecting the native project.

## Completion honesty

This manual defines a repair and QA process. It does not mean any specific model has been repaired. Implementation requires the native project or an editable asset and evidence from the actual toolchain.

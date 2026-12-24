# 3D Asset Quality Assurance

## Geometry
Check non-manifold edges, flipped normals, duplicate vertices, self-intersections, accidental holes, thin surfaces, shading artifacts and silhouette at target camera distance.

## UV and textures
Check UV coverage, texel density, padding, overlaps, texture dimensions, color-space assignments, missing files, channel packing and mipmap seams.

## Rig and animation
Check hierarchy, naming, joint axes, influence limits, normalized weights, deformation extremes, foot/hand contacts, looping, root motion and retargeting assumptions.

## Game performance
Measure triangle count, material slots, texture memory, draw calls, shader complexity and LOD transitions in the target engine. Budgets depend on platform and camera distance; never invent a universal AAA polygon budget.

## Export validation
Export, re-import and compare against the source. Verify scale, axes, normals, tangents, skeleton, materials, texture paths, animation frame ranges and collision setup.

## Final report template
- Asset name and intended use:
- Target engine/platform:
- Source project:
- Export files:
- Texture files and dimensions:
- Rig and animation clips:
- Tests performed:
- Passed checks:
- Known issues:
- Work still required:

A checklist marked complete must correspond to an actual inspection or test, not an assumption.

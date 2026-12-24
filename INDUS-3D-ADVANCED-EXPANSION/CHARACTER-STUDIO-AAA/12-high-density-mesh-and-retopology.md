# High-Density Mesh and Film/Game Geometry Workflow

This is an additive geometry standard. Preserve all existing manuals and assets.

## First principle: detail density must serve the final use
A triangle is a polygon face. More triangles can preserve finer silhouettes and sculpt detail, but raw polygon count does not guarantee quality. Dense geometry with poor topology can create shading problems, slow scenes and terrible deformation.

Use separate geometry stages:
1. Sculpt/high-resolution source: maximum practical detail for anatomy, pores, folds, cloth and surface forms.
2. Animation/deformation mesh: clean edge flow around joints and facial features, usually quad-dominant.
3. Render subdivision or displacement: add render-time detail without destroying the controllable base mesh.
4. Game/export mesh: optimized, triangulated at export or engine import, with LODs and baked detail maps.

## Density policy
- For film/close-up assets, use high-resolution sculpting and Multiresolution levels as needed; keep a recoverable base mesh.
- For game characters, set a triangle budget based on platform, camera distance, materials and animation performance. Create LODs instead of shipping the highest-resolution source everywhere.
- Never set an arbitrary maximum polygon count. Use the highest density that survives viewport, render, memory and target-engine performance tests.
- Keep deformation loops around shoulders, elbows, wrists, hips, knees, ankles, mouth, eyes and fingers.
- Use triangles deliberately for final triangulation, not as a substitute for clean edge flow.

## Blender workflow
1. Block out the silhouette with simple geometry.
2. Sculpt primary and secondary forms.
3. Use Voxel Remesh for sculpt cleanup or density changes where appropriate.
4. Do not use raw voxel remesh as final animated topology; it does not create deformation-aware edge flow.
5. Retopologize manually or with a suitable quad-remesh starting point, then correct loops around joints and face.
6. Add Multiresolution or Subdivision Surface for controlled sculpt/render detail.
7. Bake normal, displacement, ambient occlusion and other needed maps from high-resolution source to the animation/game mesh.
8. UV unwrap with consistent texel density and adequate padding.
9. Triangulate a copy/export version and validate shading after triangulation.
10. Build LODs and test actual performance in the target engine.

## Detail hierarchy
- Primary: silhouette, body proportions, head shape, hands, feet, clothing silhouette.
- Secondary: muscle groups, facial planes, cloth construction, seams, folds, hair masses.
- Tertiary: pores, fine wrinkles, stitching, micro-surface and small accessories.
Do not add tertiary detail before primary forms are correct.

## Mesh QA
- Check normals, non-manifold edges, duplicate/internal faces and self-intersections.
- Check UV overlaps and texture padding.
- Inspect deformation at all required test poses.
- Inspect wireframe and silhouette at intended camera distances.
- Compare high-resolution sculpt to final mesh using baked maps.
- Check triangulated export for shading changes.
- Record vertices, edges, faces and triangles for every delivered LOD.
- Keep source sculpt and final optimized mesh as separate named objects/files.

## Blender references
- Remeshing and its limitations for animated topology: https://docs.blender.org/manual/en/5.4/modeling/meshes/retopology.html
- Multiresolution modifier: https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/multiresolution.html
- Retopology workflow: https://docs.blender.org/manual/en/3.0/modeling/meshes/retopology.html

## Reference image board
![Human skeleton front view](https://commons.wikimedia.org/wiki/Special:FilePath/Human_skeleton_front_en.svg)
![Human skeleton back view](https://commons.wikimedia.org/wiki/Special:FilePath/Human_skeleton_back_en.svg)
Use front/back diagrams for broad bone landmarks only. For muscle forms and joint behavior, use the original Indus anatomy references and dedicated anatomy manuals. Confirm image license/attribution before repackaging external references as local assets.

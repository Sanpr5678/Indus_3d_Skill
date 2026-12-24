# AAA Game Character Production Pipeline

## 1. Brief and reference
Record character role, age range, body type, visual style, camera distance, target platform, animation needs, outfit layers, texture budget and engine. Build an original reference board with front/side/back views, face details, hands, footwear, material swatches and expression/pose references.

## 2. Blockout
Use simple volumes to validate silhouette, proportions, costume readability and scale. Review front, side, back and three-quarter views. Do not detail a weak blockout.

## 3. High-resolution sculpt
Develop primary forms, secondary anatomy and tertiary surface details in that order. Keep separate meshes for clothing, hard-surface accessories and body regions where useful.

## 4. Retopology
Build predictable edge flow around eyes, mouth, shoulders, elbows, wrists, hips and knees. Use deformation-aware loops. Keep shading and silhouette clean; avoid unnecessary density.

## 5. UV and baking
Set consistent texel density per asset class. Avoid accidental overlaps unless intentionally mirrored/stacked. Provide sufficient padding for mipmaps. Bake normal, ambient occlusion and other required maps from high to low resolution; inspect skewing, projection errors and cage intersections.

## 6. Materials
Create physically plausible material separation for skin, eyes, hair, cloth, leather, rubber, painted metal and bare metal. Avoid using metallic values as a generic brightness control.

## 7. Rig and animation
Use a game skeleton compatible with the target engine. Test deformation, root motion policy, retargeting assumptions, hand/foot contacts and animation states.

## 8. Optimization
Create LODs based on screen-space silhouette and gameplay distance. Reduce material slots and draw calls where practical. Use texture atlases or trim sheets where appropriate. Set collision and physics proxies separately from render mesh.

## 9. Export
Apply transforms, confirm scale and forward/up axes, verify skeleton hierarchy, triangulation policy, material assignments, texture paths and animation clips. Export a test file and re-import it into a clean scene or target engine.

## 10. Game-ready delivery checklist
- Source project saved.
- High-poly and game mesh organized.
- UVs and baked maps checked.
- Materials assigned and textures packed or linked.
- Skeleton and skin weights validated.
- Animation clips named and tested.
- LODs and collision proxies included if required.
- Export re-imported and verified.
- Known limitations documented.

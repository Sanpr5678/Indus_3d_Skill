# 09 — Game-Ready Optimization and Export

## 1. Define the target first
Ask which engine and platform are required. PC/console, mobile, VR and cinematic assets have different performance constraints. Use project-specific budgets; do not invent a single "AAA polygon count".

## 2. Geometry and LOD
- Preserve the silhouette at expected screen size.
- Reduce hidden and low-impact geometry first.
- Keep deformation topology where joints need it.
- Create LODs with consistent bind pose and compatible skeleton requirements.
- Test transitions at multiple camera distances.
- Avoid popping, silhouette collapse and texture changes at LOD boundaries.

## 3. Materials and textures
- Reduce material slots where possible without harming material quality.
- Pack channels only when supported by the shader.
- Choose texture sizes based on visible screen coverage and memory budget.
- Use mipmaps and suitable compression.
- Verify texture streaming and memory in target engine.
- Keep material instances organized and named.

## 4. Hair and cloth for real-time
Choose cards, strands, skinned cloth, bone-driven cloth or simulation according to engine support and platform budget. Test sorting, transparency, shadows, collision and motion. Do not assume cinematic groom assets will run efficiently on mobile.

## 5. Collision and physics
Create simple collision proxies separate from render geometry where required. Set pivots and attachment sockets deliberately. Use physics bodies only where interaction needs them; verify stable constraints and collision behavior.

## 6. Export checklist
- Apply or document transforms.
- Confirm units and scale.
- Confirm forward/up axis.
- Check object names and hierarchy.
- Confirm triangulation policy.
- Confirm normals and tangents.
- Confirm UV sets and material assignments.
- Confirm skeleton, bind pose and bone naming.
- Confirm animation clips and frame ranges.
- Pack or correctly link textures.
- Export to the required interchange format.

## 7. Re-import validation
Import the export into a clean test scene or target engine. Verify scale, orientation, materials, texture paths, skeleton, skinning, animation, LODs and collision. Compare screenshots against the source scene. A successful export command alone is not a successful delivery.

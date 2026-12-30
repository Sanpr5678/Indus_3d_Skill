# Manual 75 — Advanced Human Character Anatomy, Facial Systems and Deformation Production

## Mission and boundaries

This manual is an additive specialist layer for Manuals 02–15, 27, 37, 40, 48, 50 and 61. It deepens the character pipeline rather than replacing those manuals. Use it when a human character needs stronger anatomical construction, facial identity, skin/hair/clothing integration, reliable deformation or a higher-fidelity Blender-to-Unreal handoff.

The target is a believable, original character suited to its brief—not one universal body type or a promise of "AAA" without evidence. Keep designs age-appropriate for the project rating. Do not use a real person's likeness without permission. Record references and licences; distinguish observation, inference and original design decisions.

## 1. Pre-production and reference research

Create a character requirements sheet with:
- Character role, fictional age range, environment, story function and intended audience.
- Realistic/stylized balance, camera distance, lighting conditions and target platform.
- Required wardrobe layers, hairstyle, accessories, facial range and animation actions.
- Source references for anatomy, clothing construction, hair, skin, footwear and cultural/period details where relevant.
- A variation ledger so separate characters do not collapse into the same face, silhouette, hairstyle or clothing kit.

Build front, side, rear and three-quarter reference views when possible. Add focused sheets for face, hands, feet, garment construction and hair. Use neutral, consistent camera framing for comparison. Never infer hidden anatomy from a single image without marking it as an approximation.

## 2. Anatomy as connected form

Construct primary masses before detail: skull, rib cage, pelvis, shoulder girdle, limbs, hands and feet. Treat the clavicle, scapula, sternum, pelvis, elbows, knees, wrists and ankles as structural landmarks. Understand how major muscle groups overlap and change silhouette through pose.

Check the character in neutral stance and functional poses. Inspect front, side, rear and three-quarter views. Verify joint placement, limb volume transitions, believable balance and foot contact. Avoid isolated muscle engraving that ignores the underlying volumes. Use anatomy references appropriate to the character's design and do not force a single idealized proportion template onto every character.

## 3. Sculpting and surface hierarchy

Use a staged sculpt:
1. Primary silhouette and proportion.
2. Secondary anatomical planes and transitions.
3. Tertiary folds, creases, nails, pores and small surface breakup only where visible.

Choose voxel remesh or dynamic topology for exploratory sculpting when appropriate, but preserve a clean base and checkpoint. Multiresolution is useful when a clean base topology must retain sculpt levels. High density is not a substitute for form accuracy. Keep high-poly sculpt, deformation mesh and final runtime mesh as separate named assets.

For facial sculpting, work from skull and facial planes to eyelids, nose, lips, ears and jaw. Check eye placement, eyelid contact, tear-line region, mouth corners and silhouette from multiple views. Avoid tiny details before facial proportions and expression readability are stable.

## 4. Facial identity and expression system

Create a neutral facial baseline first. Define a controlled set of expression shapes or controls for the actual project: blink, eye direction, brow raise/lower, squint, cheek raise, smile/frown, lip seal, jaw open, lip funnel/pucker and phoneme-related mouth shapes as required. Combine shapes in pairs and extremes to expose collisions.

Use consistent naming and a facial-control map. Check symmetry as a starting point, then introduce intentional asymmetry where the design requires it. Verify that eyelids follow eyeballs, lips maintain contact, cheeks do not collapse, and jaw motion does not create gaps. Do not build an unnecessarily huge blendshape library without an animation requirement.

## 5. Deformation-first topology

Retopologize the high-poly sculpt with animation in mind. Place edge loops around shoulders, armpits, elbows, wrists, hips, knees, ankles, neck, eyes and mouth. Keep loops flowing across muscle and joint transitions. Avoid long thin sliver polygons, poles at high-deformation zones and random density changes around joints.

Separate topology purposes:
- High-poly sculpt: surface fidelity.
- Deformation mesh: stable loops, skinning and facial shapes.
- Runtime mesh: target-platform geometry, material slots and LODs.

Automatic remesh can help create sculpting topology, but it does not guarantee deformation-ready edge flow. Inspect the actual mesh and perform manual retopology where needed. Preserve vertex order when exporting morph targets; any topology-changing operation after shape creation can invalidate correspondence.

## 6. Skin weights, corrective shapes and motion tests

Fit the skeleton to the actual character, not the other way around. Normalize weights, inspect influence counts and remove unintended cross-body influences. Test shoulders, elbows, wrists, hips, knees, neck, fingers and torso twists at representative ranges.

Use corrective shape keys/morph targets or supported deformer systems only where a repeatable pose exposes a real volume-loss or intersection defect. Keep the base skinning clean first. Test combined poses, not just one joint at a time. Record problem pose, correction name, before/after view and whether the correction survives export.

Mandatory pose review includes:
- Arms overhead and across the chest.
- Elbow and knee bends at several angles.
- Shoulder rotation and torso twist.
- Hip flexion, crouch and seated pose.
- Wrist/finger contact and hand-to-face contact.
- Neck turns and facial expression combinations.

For animation, inspect contact, foot sliding, joint popping, cloth intersections and facial continuity over the full clip. A skeleton existing in the file is not proof that the character deforms correctly.

## 7. Skin, eyes, hair and clothing integration

Skin shading must be calibrated under neutral lighting before cinematic lighting. Separate base colour, roughness, normal, micro-normal and subsurface response; keep pore scale appropriate to camera distance. Avoid waxy highlights and over-sharpened pore noise. Eye materials need readable cornea/iris/pupil layering, plausible reflections and correct gaze alignment.

Choose hair representation by shot and platform:
- Curves/groom for close cinematic strands where supported.
- Hair cards or strips for controlled real-time budgets.
- Layered clumps and a deliberate hairline for mid-distance characters.
- LOD transitions that preserve silhouette and avoid sudden volume loss.

For clothing, establish pattern logic, thickness, seams, hems, folds and material-specific response. Simulate only where it adds value; clean intersections and validate attachment points. Keep cloth, hair and accessories independently manageable for iteration.

## 8. Blender to Unreal Engine 5 handoff

In Blender, preserve the editable sculpt, retopology mesh, UVs, materials, armature, facial shapes and export collection. Apply transforms intentionally and document scale, axes, naming and skeleton conventions.

In Unreal Engine, validate:
- Skeletal mesh import, skeleton hierarchy and reference pose.
- Skin weights and required bone influences.
- Morph target import and expression combinations.
- Control Rig/Animation Blueprint setup where needed.
- Groom attachment, binding and LOD behavior if using strand hair.
- Material response, normal-map orientation and texture streaming.
- Runtime deformation, animation playback and target-platform performance.

Treat experimental or beta engine features as version-dependent. Confirm the installed UE version and plugin status before relying on Deformer Graph or other evolving features.

## 9. Performance and LOD strategy

Set budgets from target platform, camera distance, simultaneous character count and animation complexity. Do not copy one polygon or texture budget to every project. Use LODs, material consolidation, texture atlases, groom/card fallback, animation update policies and culling where appropriate. Keep a high-quality source asset and generate controlled runtime derivatives. Validate transitions in motion and under the intended lighting.

## 10. Character acceptance checklist

- [ ] Original brief, references, provenance and design-variation notes exist.
- [ ] Silhouette, anatomy and proportions pass multi-view review.
- [ ] Face reads clearly in neutral and required expressions.
- [ ] Hands, feet, joints and clothing construction are complete for the camera.
- [ ] High-poly, deformation and runtime meshes are separated and named.
- [ ] Retopology supports the required deformation.
- [ ] UVs and high-to-low bakes have been inspected for skew, seams and projection errors.
- [ ] Skin weights and corrective shapes pass combined pose tests.
- [ ] Hair, eyes, skin and clothing remain coherent at target distance.
- [ ] UE5 import and animation/morph/groom behavior are verified where required.
- [ ] LODs, memory, draw calls and runtime performance are measured on the target.
- [ ] Source files, exports, test poses and QA evidence are present.

## Research references

- Blender retopology and remeshing: https://docs.blender.org/manual/en/5.4/modeling/meshes/retopology.html
- Blender sculpting and multiresolution concepts: https://docs.blender.org/manual/en/3.0/sculpt_paint/sculpting/adaptive.html
- Epic skeletal mesh skin weights: https://dev.epicgames.com/documentation/unreal-engine/skeleton-editing-in-unreal-engine
- Epic Control Rig: https://dev.epicgames.com/documentation/unreal-engine/rigging-with-control-rig-in-unreal-engine
- Epic FBX Morph Target pipeline: https://dev.epicgames.com/documentation/unreal-engine/fbx-morph-target-pipeline-in-unreal-engine
- Epic Deformer Graph (version/feature status must be checked): https://dev.epicgames.com/documentation/en-us/unreal-engine/deformer-graph-in-unreal-engine
- Epic Groom attachment and rendering: https://dev.epicgames.com/documentation/unreal-engine/hair-simulation-and-rendering-quick-start-guide-in-unreal-engine
- Adobe mesh-map baking and cage settings: https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/baking/how-to-bake-mesh-maps

## Completion honesty

This manual is a production method, not a finished character asset. Report actual project edits, renders, exports and engine tests separately. If only documentation was updated, say so. Use PASS, PARTIAL, BLOCKED, NOT TESTED or N/A for each deliverable.

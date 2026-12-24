# 15 — Blender + Unreal Engine 5 Combined AAA Production Pipeline

## Purpose
Use Blender and Unreal Engine 5 together as one production pipeline. Neither replaces the other:
- **Blender** is the primary DCC for concept blockout, modeling, sculpting, retopology, UVs, baking, materials, grooming preparation, rig construction and offline previews.
- **Unreal Engine 5 (UE5)** is the real-time destination for asset validation, scene assembly, materials, lighting, physics, gameplay integration, animation systems, cinematics and final real-time presentation.

Choose the right application for each task. Do not force all work into one tool.

## A. End-to-end pipeline
1. **Brief and technical target:** define art direction, camera distance, target platform, performance budget, asset scale, animation needs and delivery formats.
2. **Reference and blockout in Blender:** establish silhouette, proportions, scale and readable forms. Approve the blockout before detail work.
3. **High-resolution creation in Blender:** sculpt details on a source mesh; keep this separate from the clean deforming mesh.
4. **Production mesh in Blender:** retopologize for deformation and intended camera distance. Build clean edge loops around shoulders, elbows, wrists, hips, knees, ankles, face and other moving regions.
5. **UV and texture preparation:** create non-overlapping UVs where required, bake high-resolution detail to the production mesh, and verify normal-map tangent settings.
6. **Materials:** author physically based texture sets and maintain consistent color-space handling. Keep texture naming and material slots organized for predictable import.
7. **Skeleton and rig in Blender:** establish the reference pose, skeleton hierarchy, bone naming, roll/orientation, weights and controls. Test extreme poses and corrective shapes. Keep the export skeleton clean and separate from non-deforming controls where needed.
8. **Export from Blender:** apply/verify object transforms, units, forward/up axis, smoothing/normals, material slots, armature and animation actions. Export a small test asset first; record the exact FBX/export settings that worked.
9. **Import into UE5:** import the skeletal mesh and skeleton deliberately. Inspect scale, facing direction, root/pelvis placement, reference pose, normals, material assignments, sockets and animation clips.
10. **UE5 rig and animation integration:** create or configure IK Rig chains and goals; use IK Retargeter for compatible skeleton transfers; use Control Rig for procedural controls; build Animation Blueprints for runtime state and blending; use Sequencer for cinematic tracks.
11. **Environment and rendering in UE5:** assemble the level, lighting, camera, post-process and supported rendering features. Profile on the actual target hardware.
12. **QA and delivery:** test deformation, animation transitions, root motion, collision, materials, LODs, performance and packaged output. Deliver the editable Blender source and UE project/content assets when requested.

## B. Division of responsibility
| Work | Preferred tool | Notes |
|---|---|---|
| Sculpting and retopology | Blender | Keep high-res source and clean game mesh separate |
| UVs and texture baking | Blender | Validate bake cage, seams and tangent basis |
| Base skeleton and skin weights | Blender | Rigify or custom armature; validate deformation |
| Rig controls and procedural animation | Blender or UE5 Control Rig | Pick based on whether the control belongs in authoring or runtime |
| Character import and asset validation | UE5 | Check scale, axes, skeleton and materials |
| Retargeting | UE5 IK Rig + IK Retargeter | Confirm chain mapping and retarget pose |
| Runtime locomotion | UE5 Animation Blueprint | State machines, blend spaces, montages and transitions |
| Cinematic animation | UE5 Sequencer | Camera, animation and scene tracks |
| Environment assembly and real-time lighting | UE5 | Profile quality/performance on target platform |
| Final asset source | Blender + UE5 project | Preserve both editable source and integrated result |

## C. Blender-to-UE5 export checklist
- Set and document scene units and asset scale.
- Use a deliberate, consistent forward/up axis convention.
- Apply object transforms where appropriate; do not apply transforms blindly to a live rig.
- Confirm mesh and armature share the intended reference pose.
- Remove unintended deform bones, duplicate bones and helper objects from the export selection.
- Confirm vertex groups and weights match deform-bone names.
- Check normals, smoothing, triangulation policy and material slot order.
- Export only the intended mesh, armature and animation actions.
- Import a test asset before batch export.
- After import, compare dimensions and orientation against a known scale reference.
- Re-import after changes and check that the skeleton has not been unintentionally replaced or altered.

Exact exporter labels and options can change across Blender and UE5 versions. Use the documentation matching the installed versions and record the settings used by the project.

## D. UE5 integration checklist
- Confirm skeletal mesh is assigned to the expected Skeleton asset.
- Inspect reference pose and root orientation.
- Confirm material instances and texture color spaces.
- Verify IK Rig chains, goals and solver settings.
- Verify IK Retargeter source/target assignments and retarget poses.
- Check foot sliding, root motion, hand placement and joint deformation.
- Confirm Animation Blueprint state transitions and blend behavior.
- Check collision, physics assets, sockets and attachments.
- Set up LODs and test scalability settings.
- Profile frame time, memory and shader cost on the target platform.

## E. Quality gates
**Gate 1 — Shape:** silhouette, proportions and approved reference match.

**Gate 2 — Mesh:** clean topology, UVs, baked detail, normals and material slots.

**Gate 3 — Rig:** correct hierarchy, joint placement, weights and no obvious collapse in required poses.

**Gate 4 — Transfer:** Blender and UE5 asset scale, axes, reference pose and skeleton mapping agree.

**Gate 5 — Animation:** locomotion, transitions, IK contacts, root motion and retargeting are checked in motion, not only in a still frame.

**Gate 6 — Runtime:** lighting, materials, collision, LODs and performance are tested in the target build.

Do not pass a gate based only on a screenshot if the underlying editable asset or animation has not been tested.

## F. Common failure diagnosis
- **Character faces the wrong direction:** inspect export axis convention and UE import orientation; fix the pipeline consistently rather than rotating random bones.
- **Wrong size:** compare scene units and import scale against a known measurement.
- **Bent or twisted joints:** inspect bone roll/orientation, hierarchy, weights and reference pose in Blender before changing UE retarget settings.
- **Foot sliding:** inspect root motion, retarget pose, chain mapping, stride and IK contact setup.
- **Broken materials:** inspect material slots, texture paths, packed resources and color-space assignments.
- **Unexpected animation:** verify action selection, frame range, root bone and export animation settings.
- **Poor performance:** profile first; then review mesh complexity, texture sizes, material cost, lighting, effects and LODs. Do not blindly increase polygon counts or enable every rendering feature.

## G. Required handoff
When the user asks for a complete Blender + UE5 deliverable, provide as applicable:
- Blender project (.blend) with organized collections and editable source meshes.
- High-resolution sculpt source and production/deformation mesh.
- Texture and bake files with clear names.
- Rigged character and documented reference pose.
- FBX interchange files and export-settings note.
- UE5 project or organized Content assets.
- Skeleton, IK Rig, IK Retargeter and Control Rig assets where used.
- Animation Blueprint and Sequencer assets where requested.
- Screenshots or short capture of tested poses and runtime behavior.
- QA report listing passed checks, known issues and uncompleted work.

Never claim a UE5 project, Control Rig, animation or packaged build exists unless it was actually created and checked.

## H. Official documentation
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Blender FBX export: https://docs.blender.org/manual/en/latest/addons/import_export/scene_fbx.html
- Unreal Engine documentation: https://dev.epicgames.com/documentation/en-us/unreal-engine/
- Control Rig: https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-unreal-engine
- IK Rig: https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-in-unreal-engine
- IK Rig retargeting: https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine
- Animation Blueprints: https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprints-in-unreal-engine
- Sequencer: https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematics-and-movie-making-in-unreal-engine

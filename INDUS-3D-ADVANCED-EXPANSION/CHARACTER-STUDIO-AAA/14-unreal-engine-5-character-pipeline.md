# Unreal Engine 5 Character Production and Animation Toolkit

This is an additive Unreal Engine 5 (UE5) workflow for Indus 3D Studio. It does not replace Blender or any original Indus manual. Blender remains the preferred sculpting/modeling and source-rig environment; UE5 is the real-time rigging, retargeting, animation, gameplay and cinematic environment.

## Version and documentation rule
UE5 interfaces and features change between minor versions. Before using a feature, check the documentation matching the installed engine version. The links below point to Epic's official documentation and may redirect to the current version. Do not assume a plugin, menu item or feature exists in every UE5 release.

## UE5 toolset — use these built-in systems

### 1. Skeletal Mesh Editor
Use it to inspect imported skeletal meshes, skeleton hierarchy, materials, bounds, LODs and animation preview. Verify the imported reference pose and bone hierarchy before building controls or retargeting.

### 2. Control Rig
Use Control Rig to create and animate character controls directly in Unreal Engine.
- Create a Control Rig from a Skeletal Mesh or create a Control Rig asset and import its hierarchy.
- Build a clean control hierarchy separate from the deform skeleton.
- Add FK controls for expressive posing and arcs.
- Add IK controls for hands and feet, with pole/vector controls for elbows and knees.
- Add foot roll, toe pivot, hand/finger controls and torso controls where required.
- Use Full Body IK, spline rigging, modular rigs and pose caching only when appropriate to the character and engine version.
- Compile and test the rig in the Control Rig viewport before animating in Sequencer.
Official guide: https://dev.epicgames.com/documentation/en-us/unreal-engine/rigging-with-control-rig-in-unreal-engine

### 3. IK Rig
Use IK Rig for procedural pose adjustment and defining chains/goals on a Skeletal Mesh.
- Create an IK Rig asset for each compatible character skeleton.
- Define chains such as spine, arm_L, arm_R, leg_L and leg_R using that skeleton's actual bone names.
- Create hand/foot goals and appropriate solvers.
- Check solver order and root bones; preview goals from front, side and three-quarter views.
- Use it for procedural foot placement, limb adjustment and other pose corrections.
Official guide: https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-in-unreal-engine

### 4. IK Retargeter
Use IK Retargeter to transfer animation between different proportions or skeletons.
- Create source and target IK Rig assets.
- Match chain definitions and retarget root settings deliberately.
- Align retarget poses before transferring animation.
- Preview feet, hands, hips, shoulders and root motion.
- Fix chain mapping, retarget pose and root settings if the result twists, floats or slides.
- Do not assume different skeletons are compatible merely because they are humanoid.
Official overview: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-ik-rig

### 5. Animation Blueprints
Use Animation Blueprints to drive runtime character motion.
- Create an Animation Blueprint for the correct Skeleton.
- Build state machines for locomotion and other animation states.
- Blend idle, walk, run, jump and landing animations using appropriate parameters.
- Use blend spaces, sync groups, slots, layered blends and linked animation instances where needed.
- Keep gameplay state logic separate from the source animation assets.
- Validate transitions, blend times, root motion policy and network/gameplay behavior in a test map.
Official guide: https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprints-in-unreal-engine

### 6. Sequencer
Use Sequencer for cinematic and keyframed animation.
- Add the character and Control Rig tracks to a Level Sequence.
- Key control transforms and channels with deliberate timing.
- Use camera cuts, animation sections and constraints as needed.
- Review arcs, spacing, contact, foot locking and silhouette at final camera distance.
Official guide: https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematics-and-movie-making-in-unreal-engine

### 7. Animation Editor and Montage
Use Animation Sequences and Montages for reusable clips, layered actions and gameplay-triggered animation. Confirm skeleton compatibility and root-motion settings before use.

## Blender to Unreal Engine 5 handoff
1. Finish source sculpt, retopology, UVs, materials and rig in Blender.
2. Keep the source sculpt separate from the animation/deformation mesh.
3. Use a clean export skeleton with stable bone names and a documented rest pose.
4. Apply/verify transforms, scale, forward axis and unit conventions before export.
5. Export the skeletal mesh and required animation clips using FBX settings appropriate to the installed Blender/UE versions.
6. In UE5, import the Skeletal Mesh and choose the intended Skeleton or create one for the asset.
7. Inspect bone orientation, reference pose, materials, normals, tangents, weights and animation before building IK Rigs.
8. Create Control Rig and/or IK Rig assets only after the imported skeleton is validated.
9. Run retargeting and animation tests, then package the project with source assets and notes.

## Animation and deformation QA
Every character must pass:
- Neutral reference pose and matching source/target retarget poses.
- Shoulder lift and arm cross-body poses.
- Elbow and knee bend tests, including pole-vector stability.
- Forearm twist and wrist orientation tests.
- Hip flexion, crouch, ankle and toe tests.
- Torso twist, side bend and head/neck tests.
- Walk/run foot contact and root-motion tests.
- IK/FK switching and retarget preview without sudden pops.
- Runtime Animation Blueprint test in a simple level.
- Sequencer preview for cinematic work.

Reject results with flipped joints, unexpected limb bending, severe pinching, sliding feet, unstable IK poles, broken root motion or mismatched retarget poses. Fix the skeleton mapping, retarget pose, solver setup, weights or corrective deformation. Do not attempt to solve rig problems by simply increasing polygon count.

## High-detail geometry and Nanite note
UE5 rendering features vary by engine version and asset type. Do not automatically enable Nanite for a skeletal character. Verify current official support and limitations for the exact UE5 release and target platform. For character detail, use a suitable deformation mesh, LODs, normal/displacement baking and material detail where appropriate. Treat Nanite as a version- and asset-specific option, not a universal character-mesh solution.

## Required deliverables
For a UE5 character task, deliver or explicitly report which of these were actually created:
- UE project or clearly identified project folder.
- Imported Skeletal Mesh and Skeleton assets.
- Control Rig asset, if requested.
- IK Rig and IK Retargeter assets, if retargeting is requested.
- Animation Blueprint, Blend Space, Montage or Sequence as applicable.
- Test Level / Level Sequence when useful.
- Source FBX, texture maps and Blender source project when available.
- QA notes: engine version, skeleton used, retarget source/target, test poses and known issues.

## Official Epic documentation
- Control Rig: https://dev.epicgames.com/documentation/en-us/unreal-engine/rigging-with-control-rig-in-unreal-engine
- Control Rig quick start: https://dev.epicgames.com/documentation/en-us/unreal-engine/how-to-create-control-rigs-in-unreal-engine
- IK Rig: https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-in-unreal-engine
- IK Rig and retargeting overview: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-ik-rig
- Animation Blueprints: https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprints-in-unreal-engine
- Animation systems overview: https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-in-unreal-engine

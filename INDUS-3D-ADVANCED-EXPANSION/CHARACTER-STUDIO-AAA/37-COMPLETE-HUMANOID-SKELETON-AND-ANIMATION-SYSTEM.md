# Manual 37 — Complete Humanoid Skeleton, Full-Body Rigging and Animation System

## Mission

Fix incomplete character animation by requiring a complete, proportion-fitted humanoid skeleton, animator controls, reliable skinning, facial setup, and a tested animation library. A character must not be treated as animation-ready merely because it has a pelvis, spine, arms and legs.

This is a comprehensive production checklist, not a command to create every possible anatomical bone. Add deform bones where they improve visible deformation or required motion; use facial shape keys for fine expression where they are more suitable than dense facial joints.

## 1. Mandatory character inspection before rigging

1. Inspect the complete mesh from front, side, back and three-quarter views.
2. Confirm scale, forward axis, ground contact, symmetry, topology and separate mesh parts.
3. Identify the intended body type, proportions, clothing, footwear, hair, accessories and target engine.
4. Choose a rest pose (normally A-pose or T-pose) and document it.
5. Choose the target skeleton contract before naming bones: Blender source rig, UE5 target skeleton, or a deliberately custom skeleton.
6. Never generate a default rig without fitting its joint centers to the actual mesh.
7. Keep the high-resolution sculpt, animation mesh, control rig and export skeleton as separate logical stages.

## 2. Full humanoid deformation skeleton checklist

Use consistent side suffixes such as .L and .R. Names below are a suggested source convention; map them deliberately when exporting to another skeleton.

### A. Root, pelvis and torso
- root — world/root-motion reference.
- pelvis — primary body mass and hip pivot.
- spine.01, spine.02, spine.03 — distribute torso bending as needed.
- spine/chest upper segment — optional extra segment for long torsos or cinematic deformation.
- chest — upper torso reference/control.
- neck.01 and optional neck.02.
- head.
- clavicle.L / clavicle.R.
- scapula.L / scapula.R — optional helper/deform bones when shoulder-blade motion is visible.
- sternum/chest helper — optional, only if the mesh and motion benefit.
- breast/pectoral helpers — optional, only when required by character design and animation.

### B. Arms, elbows, wrists and hands — both sides
- upper_arm.L / upper_arm.R.
- upper_arm_twist.01 and optional .02 on each side.
- forearm.L / forearm.R.
- forearm_twist.01 and optional .02 on each side.
- hand.L / hand.R.
- Each hand must have separate digit chains:
  - thumb.01, thumb.02, thumb.03.
  - index.01, index.02, index.03.
  - middle.01, middle.02, middle.03.
  - ring.01, ring.02, ring.03.
  - pinky.01, pinky.02, pinky.03.
- Optional metacarpal/base bones for broad hand shapes or stylized proportions.
- Optional palm helper and wrist helper when deformation tests show a need.

### C. Legs, knees, ankles and feet — both sides
- thigh.L / thigh.R.
- thigh_twist.01 and optional .02 on each side.
- shin.L / shin.R.
- calf_twist.01 and optional .02 on each side.
- foot.L / foot.R.
- ball.L / ball.R.
- toe.L / toe.R.
- Optional individual toe chains when close-up foot articulation, barefoot motion or stylized posing requires them.
- Heel, toe pivot, bank and roll controls normally belong to the animator control rig rather than the deform skeleton.

### D. Face and head
Use a hybrid facial rig: a small number of well-placed joints for broad motion plus shape keys/blendshapes for detailed expressions.
- jaw.
- eye.L / eye.R or eye aim controls.
- optional eye.LidUpper / eye.LidLower controls if a joint-based eyelid rig is used.
- brow.L / brow.R controls if required.
- cheek.L / cheek.R helpers if required.
- lip corner.L / lip corner.R controls if required.
- tongue.01–03 if visible tongue articulation is needed.
- teeth and eyeball meshes should be attached/parented appropriately; they are not automatically deform bones.
- Shape keys/blendshapes should cover blink, squint, brow up/down, cheek raise, smile, frown, lip funnel/pucker, mouth open, jaw variants and phoneme/viseme shapes when dialogue lip-sync is required.

### E. Optional secondary-motion chains
Add only when present on the design:
- ear.L / ear.R chains.
- ponytail/hair chains or groom simulation.
- loose clothing/coat/skirt chains or cloth simulation.
- tail chain for characters that have tails.
- accessory chains for dangling ornaments.
- Do not add these to a character that does not have the corresponding geometry.

## 3. Animator control rig — required controls

Separate animator controls from deform bones wherever the rigging system supports it.

- Global/master control.
- Root-motion control.
- Pelvis control.
- FK spine and chest controls.
- Neck and head controls.
- Shoulder/clavicle controls.
- FK upper-arm, forearm and hand controls.
- IK hand targets with elbow pole controls.
- IK foot targets with knee pole controls.
- FK/IK blending or switching for arms and legs.
- Foot roll, heel pivot, toe pivot and foot banking.
- Individual finger curl, spread and thumb opposition controls.
- Eye aim and jaw controls.
- Facial expression controls or a shape-key interface.
- Optional space switching for hands/head where the animation requires it.
- Clear control shapes, naming, color groups and selectable collections.

## 4. Blender implementation

### Rigify preferred path
Blender Rigify is the default starting point for a standard humanoid when the installed Blender version supports it.

1. Enable Rigify through Blender Preferences > Get Extensions/Add-ons (wording varies by version).
2. Add the Human metarig, not Basic Human, when fingers and facial features are required.
3. Fit every joint to the character in front, side and three-quarter views.
4. Inspect elbow and knee bend directions, shoulder/clavicle placement, wrist, hip, ankle, fingers and facial landmarks.
5. Generate the control rig only after the metarig is fitted.
6. Bind the mesh, inspect automatic weights and manually correct problem areas.
7. Preserve the metarig and source project so the rig can be regenerated.
8. Export a clean deform skeleton and required animation clips after testing.

Rigify documentation: https://docs.blender.org/manual/en/5.3/addons/rigging/rigify/basics.html
Meta-rig construction: https://docs.blender.org/manual/en/dev/addons/rigify/metarigs.html

If Rigify is not available or does not fit the design, use Blender's native Armature, constraints, drivers and custom controls. Do not silently skip fingers, feet or face requirements.

## 5. Skinning and deformation

- Use automatic weights only as a first pass.
- Normalize weights and remove accidental influences.
- Inspect shoulder, armpit, clavicle, elbow, forearm twist, wrist, fingers, hip, groin, knee, calf and ankle.
- Use twist bones to distribute long-axis limb rotation.
- Use corrective shape keys or helper bones for shoulder lift, elbow bend, wrist twist, hip flexion, knee bend and facial combinations when needed.
- Check clothing and hair separately; do not assume body weights are suitable for every garment or accessory.
- Ensure all deforming mesh vertices have valid weights and no unintended bone influences.
- Test both mild and extreme poses under the final material and camera.

## 6. Animation quality — mandatory clip set

A full-body character should have a reusable clip library appropriate to the brief:

### Locomotion
- idle/relaxed breathing.
- walk start, walk loop, walk stop.
- run start, run loop, run stop.
- sprint where required.
- turn-in-place left/right.
- start/stop transitions and directional changes.
- crouch idle, crouch walk and crouch transition where required.

### Body mechanics
- stand-to-sit and sit-to-stand.
- bend/reach/pick-up.
- overhead reach and cross-body reach.
- push/pull.
- look around and head tracking.
- torso twist and side bend.
- balance recovery and stumble recovery where appropriate.

### Dynamic movement
- jump anticipation, takeoff, airborne, landing and recovery.
- step-up/step-down.
- fall/recovery only when required by the project.
- turn, pivot and direction-change tests.

### Hands and face
- relaxed hand, fist, open palm, point, grip and release.
- individual finger curl/spread and thumb opposition.
- blink, eye aim, jaw open/close and expression transitions.
- viseme/lip-sync tests when dialogue exists.

Do not create every clip for every project automatically. Select the clips required by the game/film brief, but run the deformation test poses even when a clip is not part of the final deliverable.

## 7. Animation principles and validation

For each clip inspect:
- silhouette and readable posing.
- timing, spacing, arcs and overlap.
- anticipation, follow-through and settling.
- center of mass and balance.
- planted foot contacts and foot sliding.
- hand contacts and object interaction.
- shoulder/clavicle contribution rather than rotating only the upper arm.
- pelvis/spine counter-rotation and head stabilization.
- finger contact and grip closure.
- facial expression continuity.
- IK pole stability and no sudden flips.
- root motion policy and in-place motion consistency.

Create front, side and three-quarter previews. Review at normal speed and frame-by-frame. Reject clips with floating feet, broken contacts, joint pops, severe mesh collapse, frozen fingers when interaction requires them, or facial motion that does not match the performance.

## 8. Unreal Engine 5 hand-off

1. Export a clean, documented deform skeleton from Blender.
2. Import the skeletal mesh and inspect the reference pose and bone hierarchy in UE5.
3. Use an existing UE5 skeleton only when the bone mapping and proportions are compatible.
4. Create IK Rig chains for spine, arms, legs and any additional required chains.
5. Use IK Retargeter with deliberately aligned retarget poses.
6. Use Control Rig for procedural or cinematic controls where needed.
7. Use Animation Blueprints, Blend Spaces and state machines for runtime locomotion.
8. Use Sequencer for cinematic keyframing and review.
9. Test root motion, foot locking, hand contacts, facial curves and retargeted animation in a test level.
10. Keep Blender source, exported FBX, UE5 assets and mapping notes together.

Epic documentation:
- Control Rig: https://dev.epicgames.com/documentation/en-us/unreal-engine/rigging-with-control-rig-in-unreal-engine
- IK Rig: https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-in-unreal-engine
- IK Retargeter: https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine
- Animation Blueprints: https://dev.epicgames.com/documentation/en-us/unreal-engine/animation-blueprints-in-unreal-engine

## 9. Species and proportion rule

This manual defines the humanoid pipeline. Horses, dogs, birds, reptiles, insects, fish and fantasy creatures require their own body-plan skeletons and locomotion logic. Do not force a human bone hierarchy onto a quadruped or other species. Use explicit retarget mapping only when the motion structure is compatible.

## 10. Delivery checklist

A character animation delivery must identify:
- source mesh and source rig.
- full bone hierarchy and naming convention.
- control rig and deform skeleton distinction.
- skin-weight and corrective-deformation status.
- rest pose and axis/scale conventions.
- animation clips created and frame ranges.
- facial/viseme setup status.
- Blender and UE5 versions used.
- export and retarget mapping.
- QA poses/clips tested and remaining defects.

Never report a rig as complete unless the required bone groups exist, are connected correctly, deform the intended mesh, and pass the animation QA suite.


## 11. Mandatory 60 FPS production and export standard

**Default delivery target: 60 frames per second (60/1).** A 12 FPS animation is not an acceptable default for this pipeline. This requirement applies to character, creature, vehicle, camera, cloth, hair, facial, water and environmental animation whenever the deliverable is an animation sequence or video.

### Project configuration
- Set the real scene/timeline rate and final output rate to 60 FPS. In Blender, verify scene.render.fps = 60 and scene.render.fps_base = 1.0 in the saved project. Do not trust a UI label without inspecting the saved values.
- In Unreal Engine 5, verify Sequencer display rate, sequence settings, Movie Render Queue/export settings and the resulting file metadata all use 60/1. Use version-appropriate settings.
- Inspect every conversion/transcode stage for a 12 FPS override, frame dropping, incorrect timebase or unintended frame-rate conversion.

### Motion sampling and continuity
- Animate for 60 FPS playback with appropriate keyframe spacing, interpolation, arcs, anticipation, follow-through, contact poses and transitions. Sparse 12 FPS keys must not be passed off as smooth motion by changing the output metadata.
- Evaluate simulations at suitable temporal substeps and cache/sample settings for the subject and solver. Validate determinism and stable contacts.
- Never use duplicated frames as a substitute for animation. Optional optical-flow/frame interpolation must be clearly identified and must not replace the original animation QA.

### Export acceptance test
- Render/export the complete frame sequence at 60 FPS. Expected frames = duration in seconds × 60; a five-second clip must contain 300 frames.
- Verify start/end frames, actual frame count, output metadata, duration, timecode and audio synchronization with ffprobe or an equivalent available inspector.
- Inspect the clip at normal speed and frame-by-frame for judder, repeated/missing frames, pops, foot sliding, broken contacts, unstable physics and sudden transitions.
- Report configured FPS, exported FPS, frame count, duration, total render time, average render time per frame, software versions and QA evidence.

### Output FPS versus real-time playback
A complete 60 FPS render can take longer than five seconds to produce five seconds of footage. Do not confuse render throughput with playback frame rate. Report real-time playback performance only after benchmarking on the actual target hardware. If the target cannot play at 60 FPS in real time, retain the 60 FPS master by default and document the measured limitation; only change delivery FPS with the user's explicit approval.

### Acceptance gate
PASS requires verified 60 FPS exported output, correct frame count and duration, and motion-quality review. A project setting of 60 with a 12 FPS export is FAIL. Metadata changed to 60 without sufficient motion samples or with duplicated frames is FAIL. If export inspection or target playback testing is unavailable, report PARTIAL or NOT TESTED rather than claiming success.

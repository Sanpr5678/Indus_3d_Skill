# Advanced Character Skeleton, IK/FK and Deformation Standard

This is an additive specialist standard. Keep all existing Indus files unchanged.

## Non-negotiable rule
Never fix bad animation by adding random bones or increasing mesh density. A reliable rig comes from correct joint placement, bone axes/roll, hierarchy, control design, skin weights, joint limits, pole-vector placement and pose testing. More polygons do not repair a broken skeleton.

## Reference board
Use these visual references to align skeleton landmarks. Fit the rig to the actual character.

![Human skeleton front view](https://commons.wikimedia.org/wiki/Special:FilePath/Human_skeleton_front_en.svg)
![Human skeleton back view](https://commons.wikimedia.org/wiki/Special:FilePath/Human_skeleton_back_en.svg)

- Front skeleton source and public-domain status: https://commons.wikimedia.org/wiki/File:Human_skeleton_front_en.svg
- Back skeleton source and public-domain status: https://commons.wikimedia.org/wiki/File:Human_skeleton_back_en.svg
- Rigify human meta-rig setup: https://docs.blender.org/manual/en/5.3/addons/rigging/rigify/basics.html
- IK concepts: https://docs.blender.org/manual/en/5.3/animation/armatures/posing/bone_constraints/inverse_kinematics/introduction.html
- IK constraint options: https://docs.blender.org/manual/en/5.0/animation/constraints/tracking/ik_solver.html

## Recommended humanoid deformation skeleton

Create a clean, named deform hierarchy fitted to the mesh. Keep animator controls separate when using a generated control rig.

### Core and torso
- root (world/root motion)
- pelvis
- spine.01, spine.02, spine.03 (add segments only where the torso needs controlled bending)
- chest
- neck.01, head
- jaw and eye controls as separate facial controls where required
- clavicle.L / clavicle.R

### Arms — each side
- upper_arm
- upper_arm_twist.01 and optional .02
- forearm
- forearm_twist.01 and optional .02
- hand
- thumb.01-.03
- index, middle, ring and pinky .01-.03
Use consistent side suffixes such as .L and .R. Verify local axes on both sides.

### Legs — each side
- thigh
- thigh_twist.01 (optional)
- shin
- calf_twist.01 (optional)
- foot
- ball
- toe
- heel/foot-roll controls belong in the control rig, not necessarily the deform skeleton.

### Optional anatomy helpers
Use only when they improve visible deformation: shoulder/scapula helpers, pectoral helpers, glute helpers, elbow/knee volume helpers, facial joints, ear/tail/wing chains. Keep helper influences controlled and documented.

## Placement and axis rules
1. Fit joint centers to the character, not generic coordinates. Shoulder, elbow, wrist, hip, knee and ankle pivots must match the model's actual anatomy.
2. Establish a consistent rest pose (usually A-pose or T-pose) and apply object transforms before binding.
3. Set bone roll/local axes deliberately. Elbow and knee bend planes must be stable and predictable.
4. Ensure connected bones meet at intended joints. Avoid accidental gaps, offsets, mirrored roll errors and unintended scale inheritance.
5. Keep deform bones oriented along the limb; avoid arbitrary local-axis changes.
6. Use twist bones to distribute forearm and upper-arm rotation gradually; do not make the wrist absorb all forearm twist.
7. Set rotation limits based on intended motion. Limits are guardrails, not a replacement for good animation.

## IK/FK control design
Use both FK and IK:
- FK is best for arcs, overlapping motion, expressive posing and shoulder-driven movement.
- IK is best for planted hands/feet, contact animation and stable hand/foot targets.
- Provide a visible IK/FK switch with predictable blending when supported.
- Add pole targets for elbows and knees. Place them in the natural bend direction and test from front, side and three-quarter views.
- Add foot roll, heel pivot, toe pivot and foot banking controls.
- Add hand target, wrist orientation and finger curl/spread controls.
- Keep animator controls distinct from deform bones.

## Two core rigging tools

### Tool 1 — Blender Rigify (built-in add-on)
Use Rigify as the default control-rig generator where its metarig fits the character.
1. Enable Rigify in Blender Preferences > Get Extensions/Add-ons (menu wording varies by version).
2. Add the Human metarig. Choose Basic Human only when fingers/face are not needed.
3. Fit every metarig joint to the model in front, side and three-quarter views.
4. Check bone positions and roll; do not generate from an unadjusted template.
5. Generate the rig, bind the mesh, then inspect weights and extreme poses.
6. Animate with generated controls; preserve the deform hierarchy for export.
Rigify includes other metarigs such as quadruped, cat, wolf, horse and shark in supported versions. Select a species-appropriate base and customize it.

Official guide: https://docs.blender.org/manual/en/5.3/addons/rigging/rigify/basics.html

### Tool 2 — Blender native Armature + IK/FK constraints
Use Blender's built-in armature tools when a custom rig is required or Rigify is not suitable.
- Create explicit IK target and pole target controls for arms and legs.
- Use IK constraints with deliberate chain length and pole angle.
- Add FK controls/constraints and blend between FK and IK.
- Lock or limit axes where joints should not rotate freely.
- Use Child Of / Copy Rotation / Copy Transforms only when their space behavior is understood.
- Test constraint order and dependency cycles.

Official guides:
- https://docs.blender.org/manual/en/5.3/animation/armatures/posing/bone_constraints/inverse_kinematics/introduction.html
- https://docs.blender.org/manual/en/5.0/animation/constraints/tracking/ik_solver.html

## Skinning and weights
- Use automatic weights only as a starting point; never treat them as final.
- Normalize weights and remove accidental influences.
- Inspect weight heatmaps at shoulder, armpit, elbow, wrist, hip, groin, knee and ankle.
- Use smooth transitions across muscle masses; preserve joint volume.
- Keep influence counts appropriate to the target engine.
- Verify every deform vertex has valid weights and no unexpected bone influence.
- Use corrective shape keys or helper bones for shoulder, elbow, wrist, hip and knee when weights alone cannot preserve form.

## Required deformation test poses
Create a test action/pose library and inspect front, side and three-quarter views:
1. Neutral A-pose and T-pose.
2. Shoulder raised overhead; arm crossed over chest.
3. Elbow at 90 degrees and near full bend.
4. Forearm pronation/supination and wrist flexion.
5. Hip flexion, leg raised forward and leg moved sideways.
6. Knee at 90 degrees and deep crouch.
7. Ankle flexion, toe point and foot roll.
8. Torso twist and side bend.
9. Neck turn and head tilt.
10. Full walk/run contact poses.

Reject the rig if joints flip, elbows/knees bend backward unexpectedly, limbs detach, torso collapses, volume vanishes, mesh pinches badly, or IK poles pop. Fix axes, pole positions, constraints, weights or corrective shapes; do not hide defects by adding polygons.

## Animation quality gate
- Test planted foot contact and sliding.
- Check IK/FK switching without visible pops.
- Check root motion and pelvis motion separately.
- Inspect arcs, spacing, overlap and foot locking.
- Validate retargeting only after rest-pose and bone mapping are correct.
- Export a clean deform skeleton and test exported animation in the target engine.

## Species rule
Humans, birds, quadrupeds, reptiles, fish, insects, robots and fantasy creatures require different anatomical hierarchies. Use the existing species skeleton guide and build a dedicated rig per body plan. Shared animation can be retargeted through explicit mapping; never reuse an incompatible skeleton unchanged.

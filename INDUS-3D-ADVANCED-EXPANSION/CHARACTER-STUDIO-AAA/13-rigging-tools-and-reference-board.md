# Indus Character Rigging Tool Notes

## Included Blender tools
1. Rigify — built-in Blender add-on for generating animator-friendly rigs from fitted metarigs. Default starting point for standard humanoids and supported quadruped/species templates.
2. Native Armature + IK/FK constraints — Blender's built-in system for custom skeletons, IK targets, pole controls, joint-axis limits, FK posing and corrective setups.

## Required workflow
- Start from the correct species/body-plan metarig.
- Fit the joints to the character; do not fit the character to a generic skeleton.
- Generate or construct the control rig.
- Weight-paint and normalize.
- Run the complete deformation pose test suite.
- Fix bad joint axes, bone roll, poles, weights and corrective shapes before animation.
- Export a clean deform rig and validate exported motion.

## Official technical references
- Rigify: https://docs.blender.org/manual/en/5.3/addons/rigging/rigify/basics.html
- IK overview: https://docs.blender.org/manual/en/5.3/animation/armatures/posing/bone_constraints/inverse_kinematics/introduction.html
- IK constraint: https://docs.blender.org/manual/en/5.0/animation/constraints/tracking/ik_solver.html
- Shape keys/correctives: https://docs.blender.org/manual/en/5.3/animation/shape_keys/introduction.html

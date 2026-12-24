# 07 — Skinning, Rigging and Deformation

## 1. Skeleton design
Build a hierarchy that matches the character's anatomy and animation needs. A typical biped may include root, pelvis, spine chain, chest, neck, head, clavicles, upper arms, lower arms, hands, fingers, thighs, calves, feet and toes. Add twist, helper or facial bones only when they solve a real deformation or animation need.

Do not reuse one skeleton blindly for every species or body plan. Different proportions may share animation through a deliberate retargeting rig, but incompatible anatomical structures require different hierarchies and mapping.

## 2. Control rig
Separate animator controls from deformation bones where the software supports it. Provide:
- Root and global controls.
- Pelvis and torso controls.
- FK controls for arcs and posing.
- IK controls for hands and feet.
- Pole/vector controls for elbows and knees.
- Foot roll and toe controls.
- Hand/finger controls.
- Space switching only where needed.
Keep controls clearly named and organized.

## 3. Skin weights
- Normalize weights according to the target deformation system.
- Avoid abrupt influence changes.
- Check shoulder, armpit, elbow, wrist, hip, knee and ankle.
- Use twist bones or corrective deformation where needed.
- Inspect both smooth and extreme poses.
- Avoid adding influences indiscriminately; more bones do not automatically improve deformation.

## 4. Corrective deformation
Use corrective shape keys, pose-space deformation, helper bones or other supported methods for difficult poses. Common problem areas include shoulder lift, elbow bend, wrist twist, hip flexion, knee bend and facial combinations.

## 5. Animation test suite
At minimum test:
- Neutral pose and relaxed stance.
- Walk and run cycles.
- Crouch and deep crouch.
- Jump, landing and recovery.
- Reach overhead and across body.
- Turn torso and head.
- Hand grip and release.
- Facial blink, jaw open and expression transitions.

## 6. Retargeting
Retarget only after defining source/target bone mapping, reference pose, root policy and chain orientation. Validate proportions and contacts after transfer. A shared animation system can support different character proportions when hierarchy and retarget rules are deliberate; it is not proof that every creature should use the same skeleton.

## 7. Rig delivery
Include control/deformation hierarchy documentation, naming conventions, bind pose, required constraints, supported animation clips, known limitations and a clean export skeleton if the target engine requires one.

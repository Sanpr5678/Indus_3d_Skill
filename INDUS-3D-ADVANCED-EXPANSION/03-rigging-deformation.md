# Rigging, Skinning and Deformation

## Rig design sequence
1. Confirm mesh scale, orientation, topology and neutral pose.
2. Place joints at functional centers, not merely visible bends.
3. Define hierarchy and local bone axes.
4. Decide deform bones versus controls/helpers.
5. Bind with automatic weights only as an initial estimate.
6. Normalize weights and remove unintended influences.
7. Paint weights while testing extreme poses.
8. Add twist, volume-preserving or corrective systems only where tests show a need.
9. Build animator controls and constraints.
10. Run the deformation test suite before export.

## Skinning principles
- Weights should be normalized where the skinning system expects normalized influences.
- Keep influence counts within the target engine's budget.
- Avoid abrupt weight gradients across broad muscle groups.
- Use twist distribution for forearms, upper arms and other twisting volumes when needed.
- Use corrective shape keys or pose-space deformation for shoulders, hips, elbows, knees and facial regions that cannot be solved cleanly with simple weights.
- Separate rigid accessories from deforming body mesh when appropriate.

## Control rig
Animator controls should be intuitive and distinct from deform skeleton. Provide global/root, body, hand/foot IK, pole targets, FK chains, space switching where useful, facial controls and visibility toggles. Avoid control clutter.

## Constraints
Document IK chain length, pole direction, preferred angles, rotation limits, foot roll behavior, ground contact, parent spaces and scale inheritance. Validate constraints under mirrored poses and root motion.

## Deformation tests
Shoulder raise and cross-body reach; elbow full bend; forearm twist; wrist bend; hip raise and lateral leg lift; deep knee bend; ankle flex; spine twist and bend; jaw open; blink and phonemes. Inspect mesh intersections, candy-wrapper twisting, collapsing volume and silhouette breaks.

## Delivery
Include a clean deform skeleton, control rig, naming convention, neutral pose, tested actions, and notes about unsupported features. Remove unused bones and hidden test controls from game export skeleton.

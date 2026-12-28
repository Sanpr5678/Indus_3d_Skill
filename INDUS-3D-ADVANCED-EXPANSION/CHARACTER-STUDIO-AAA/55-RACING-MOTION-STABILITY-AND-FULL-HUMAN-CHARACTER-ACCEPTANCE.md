# 55 — Racing Vehicle Motion Stability and Full Human Character Acceptance

## Purpose

Use this manual when a racing animation shows a car snapping, resetting, teleporting, spinning unexpectedly, sliding without steering, floating, sinking, or when a human character is represented by only a few primitive shapes. This is a corrective production gate, not permission to replace approved assets or delete prior work.

Read alongside Manuals 07, 11, 12, 25–27, 47, 48, 50, 53 and 54 as relevant. Reuse their workflows; do not duplicate their general material.

## A. Diagnose before changing

1. Open the actual native project and identify the vehicle root, body, wheel objects, steering pivots, suspension controls, path/curve, constraints, drivers, animation actions and scene frame range.
2. Save a versioned backup before edits. Preserve the source car and existing successful animation.
3. Inspect the full timeline, not just one frame. Record the first frame where the defect occurs.
4. Check object parenting, origin placement, transform scale, local axes, rotation modes, constraint spaces, drivers, keyframe interpolation, path evaluation, frame offsets and duplicated animation actions.
5. Determine whether the apparent reset is caused by a frame-range loop, action/NLA transition, path endpoint, cyclic curve, constraint conflict, parent transform, origin jump, driver discontinuity or an actual collision/physics event. Fix the identified cause; do not hide it by cutting away the bad frames.

## B. Vehicle transform and animation rules

- Establish one stable vehicle root at the chassis reference origin. Keep body, wheel assemblies, steering pivots and suspension controls in a documented hierarchy.
- Apply or explicitly account for object scale and rotation before rigging. Keep wheel spin, steering yaw and suspension travel on separate pivots/controls; do not key all motion onto the chassis root.
- Choose and document forward, up and wheel-spin axes for the imported model. Verify the actual mesh orientation rather than assuming it.
- Use a continuous evaluated path or a continuous sequence of root transforms. Avoid competing path constraints and manually keyed root transforms.
- Ensure the path parameter and animation time advance monotonically. Handle start/end behavior explicitly: hold, decelerate, or make a deliberately authored seamless loop. Never allow an unintended wrap to frame zero.
- Use smooth, intentional interpolation for chassis travel. Avoid accidental Bezier overshoot, sudden Euler flips, quaternion sign discontinuities, duplicate keys and abrupt constraint influence changes.
- Wheel rotation must be driven consistently by travelled distance and effective tyre radius, with steering applied around the correct steering pivot. Rear wheels should not steer unless the vehicle design requires it.
- Add believable suspension compression/rebound and chassis response as the road changes. Keep tyre contact aligned with the road surface; prevent visible floating, sinking and wheel clipping.
- For a turn, orient the chassis tangentially to the path and animate steering consistently with curvature. Any drift/skid must be authored deliberately and remain visually controlled; do not make the car randomly spin.
- If physics is used, verify stable fixed-step settings, collision shapes, mass scale, friction and solver settings. If physics is unavailable or unstable, use deterministic keyframed/path-driven animation instead of pretending a simulation passed.

## C. Mandatory vehicle motion tests

Create a short diagnostic animation and render contact sheets for:
1. straight acceleration;
2. steady constant-speed travel;
3. left turn;
4. right turn;
5. braking and controlled stop;
6. uneven-road suspension response;
7. full timeline start, middle, end and any loop transition.

Inspect every frame or a sufficiently dense frame sample for position/orientation jumps. Compare root displacement and rotation between adjacent frames; flag unexplained discontinuities. Check wheel spin direction and rate, steering direction, tyre-ground contact and body stability.

PASS only when the entire requested timeline plays without unexplained reset, teleport, snap, unintended spin, wheel detachment or obvious ground-contact failure. A still image or a few attractive frames cannot pass motion QA.

## D. Full human character — no primitive shortcut

A pair of spheres, capsules, cubes or cylinders may be used only for an early proportion blockout. They must never be presented as the finished human character, hero driver or final render.

A finished human must have a coherent, anatomically proportioned full-body mesh or a verified, licensed production-ready base mesh. It must include:
- distinct head and neck, ribcage/chest, pelvis/hip mass and connected torso;
- shoulder girdle, upper arms, elbows, forearms, wrists and articulated hands with fingers and thumbs;
- connected upper legs, knees, lower legs, ankles and shaped feet;
- coherent silhouette and anatomical transitions; no disconnected floating primitive parts;
- face structure with jaw, nose, ears, eyelids, eyes and mouth; use the face detail appropriate to shot distance;
- believable clothing layers, seams, folds, footwear, hair/groom and accessories where required by the brief;
- proper topology, clean deformations, UVs, PBR materials and texture maps where required.

Do not inflate triangle counts as a substitute for anatomy. Use a quality sculpt/retopology workflow or acquire a suitable licensed human base mesh, inspect it, then customize it. Keep the asset's source and licence manifest. Do not claim a downloaded asset is included until the file is actually present and inspected.

## E. Human rig and driver-seat validation

- Build a connected skeleton with pelvis/root, spine chain, neck/head, clavicles, arms, hands/fingers, legs, feet and appropriate deform bones.
- Bind the actual full-body mesh with normalized weights. Avoid one-bone rigid weighting for the whole body.
- Test shoulder raise, elbow bend, wrist rotation, finger curl, torso twist, hip bend, knee bend, ankle/foot roll and head turn.
- For a seated driver, verify pelvis and back contact with the seat, hands reach the steering wheel, feet reach pedals, head clears roof/windscreen and limbs do not intersect the car.
- Add facial expression and eye direction only when the shot needs them. Keep the character's design consistent across views and shots.
- Render front, side, back, three-quarter and close-up inspection views plus a simple rig-pose sheet.

PASS only when the character reads as a complete human from multiple views and the rig produces acceptable deformation in required poses. Two spheres, a mannequin blockout or a still-only unrigged placeholder remains BLOCKOUT/WIP.

## F. Deliverables and truthful status

Save versioned native project files, source asset references, licence records, animation tests, rendered diagnostic frames, contact sheets and QA notes. Keep the previous car and character files untouched; save corrected versions alongside them.

Report separate states for:
- model geometry and materials;
- rig and deformation;
- vehicle motion continuity;
- wheel/steering/suspension;
- driver seating and interaction;
- full-timeline render and playback.

Use PASS, FAIL, WIP or NOT TESTED with evidence paths. Never claim a fix from documentation alone. If the environment cannot render the full sequence, render a low-cost diagnostic preview and clearly label its resolution and limitations.

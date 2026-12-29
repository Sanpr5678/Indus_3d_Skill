# Manual 72 — Vehicle Wheel-Rolling Kinematics and Motion Synchronization

## Purpose

Fix the reported defect where wheels visibly spin but do not match the car's actual travel, direction, speed, steering or contact with the road. A wheel animation is not correct merely because it rotates. Its rolling distance must agree with the vehicle's traveled distance.

This manual is additive. Preserve all existing vehicle meshes, rigs, animation, materials, audio and source files. Diagnose the native project before editing; make a versioned copy and retain a reversible change log.

## Mandatory routing

Read this manual with Manuals 26, 53–56, 60, 68 and 71 as relevant. Assign the vehicle specialist and technical-animation/rigging specialist; use an independent visual-QA pass when the runtime supports it. Inspect the actual Blender/Unreal project, hierarchy, transforms, wheel pivots, local axes, constraints, drivers, physics state and animation curves before changing anything.

## Core physical relationship

For a wheel rolling without slip:

- traveled distance along that wheel's ground path: `s`
- effective rolling radius: `r`
- wheel spin angle in radians: `theta = s / r`
- wheel spin angle in degrees: `theta_deg = (s / r) * 180 / pi`
- for a constant straight-line speed `v`, angular speed is `omega = v / r`

Use the effective loaded tire radius where available, not an arbitrary mesh bounding-box estimate. Calibrate the sign and local spin axis on the actual rig; different imported assets have different forward axes and handedness. Do not blindly apply a global X/Y/Z rotation.

Prefer distance accumulated along the wheel's actual travel path over a guessed RPM curve. For a physics vehicle, read the wheel's angular state or contact/vehicle simulation data when reliable. For a kinematic or hand-animated car, accumulate signed displacement projected onto the vehicle's forward travel direction, or compute each wheel's path length through a turn. Avoid using world-space displacement magnitude alone: that loses reverse direction and can produce incorrect spin while the vehicle moves sideways.

## Separate wheel degrees of freedom

Each wheel must have independently correct controls:

1. **Rolling spin:** rotation about the wheel's calibrated axle axis, driven by signed traveled distance divided by effective radius.
2. **Steering:** front-wheel yaw about the steering pivot, driven by the steering system. Do not mix steering yaw into the rolling-spin channel.
3. **Suspension:** wheel carrier/knuckle travel along the suspension's designed motion path. Do not fake suspension by moving the tire mesh independently of its hub.
4. **Camber/toe (if modeled):** separate alignment channels; do not corrupt the rolling axis.
5. **Contact:** tire-ground contact and compression must be consistent with road height and suspension state.

Keep the tire mesh, rim, hub, brake assembly and suspension hierarchy correctly parented. The wheel origin must sit at the axle center. Apply or account for object transforms and parent inverse transforms before writing drivers.

## Straight, reverse, braking and stop behavior

- Forward travel produces the calibrated forward rolling direction.
- Reverse travel produces the opposite rolling direction.
- At zero travel, wheel spin stops; do not leave a constant idle spin.
- Braking reduces vehicle speed and wheel rotation consistently. If deliberate ABS/skid effects are represented, treat them as a separate, visibly justified slip state.
- Do not infer wheel speed from engine RPM alone. Gear ratio, differential, clutch, wheel slip and vehicle speed mean engine RPM is not a direct substitute for ground travel.
- Avoid rotation discontinuities at loop boundaries. Accumulate angle continuously or use a stable unwrapped phase; do not reset the wheel to zero each frame.

## Turns and per-wheel path distance

During a turn, inside and outside wheels travel different distances. Do not assign identical spin curves to every wheel when the vehicle is turning.

- Use the actual per-wheel contact-point velocity/path length when physics data is available.
- For a kinematic vehicle, derive each wheel's path from its position relative to the turn center or use its world-space path arc length with a signed rolling direction.
- The steering angles must be coherent with the turning geometry. Do not rotate both front wheels by the same arbitrary amount if the rig/vehicle model expects an inner/outer steering difference.
- Rear wheels must follow their own traveled paths; do not copy front-wheel spin curves.
- If the car is sliding or drifting, distinguish chassis velocity from wheel rolling velocity and represent tire slip deliberately. Do not force a no-slip visual result when the scene explicitly shows a skid.

## Animation and frame-rate requirements

- Evaluate wheel motion from the same time step/state as the vehicle chassis and suspension.
- Preserve the project-wide 60 FPS output requirement from the Skill. Do not fix a 12 FPS source by merely relabeling it 60 FPS or duplicating frames.
- Use continuous interpolation for the chassis path and derive rolling from distance traveled over time. Avoid manually keyed constant spin that drifts out of sync with the car.
- At motion blur/shutter settings, inspect wheel spokes/rim appearance at speed and ensure the rendered blur follows actual angular motion.
- In Unreal, prefer the vehicle movement/physics wheel state where available; otherwise derive wheel rotation from signed per-wheel travel and radius. In Blender, use a driver or scripted evaluation tied to path distance/time, not an unrelated looping action.

## Tire audio synchronization

Feed the same per-wheel speed/contact/surface state into Manual 71's tire-roll event system. Tire rolling volume/pitch/variation must not imply movement when the vehicle is stationary. Surface changes must follow actual wheel contact material, and braking/skid cues must be tied to the slip/brake state. Do not use assistant voice, TTS or generic system audio as tire sounds.

## Required regression test matrix

Run and record each test in the actual project. Capture a side view and a three-quarter view; include wheel close-ups and a frame-by-frame check.

| Test | Expected result |
|---|---|
| Stationary car | All wheels remain still; suspension settles without wheel drift |
| Slow forward roll | Spin direction and amount match measured travel |
| Fast forward roll | Spin speed scales with actual speed; no phase jumps |
| Reverse | Spin direction reverses |
| Acceleration then coast | Wheel spin follows changing travel speed, not a fixed loop |
| Brake to full stop | Spin decelerates to zero with the vehicle |
| Left turn | Per-wheel travel differs appropriately; steering and spin remain separate |
| Right turn | Mirrored per-wheel path behavior |
| Uneven road | Suspension follows terrain while tire contact remains plausible |
| Surface transition | Tire sound/material state changes with the wheel's actual contact |
| Loop start/end | No visible phase snap or sudden wheel teleport |
| 60 FPS export | Full frame count and smooth wheel/chassis synchronization verified |

Measure vehicle displacement and wheel angular displacement over the same interval. For a no-slip straight test, compare `s` with `r * abs(delta_theta)`; record the error and the radius used. Set a project-appropriate tolerance and explain any deliberate slip.

## Root-cause checklist

Inspect, in this order:

1. Is the wheel pivot at the axle center?
2. Is the local axle/spin axis correct for this asset?
3. Is the tire radius measured in the correct applied/world scale?
4. Are unapplied scale, parent transforms or negative scale changing the effective radius/axis?
5. Is wheel spin driven by traveled distance or an unrelated time loop?
6. Is signed reverse travel preserved?
7. Are all four wheels incorrectly sharing one spin value during turns?
8. Are steering, spin, suspension and camber mixed into one transform channel?
9. Are physics state and visual wheel transforms being applied twice or overwritten by animation?
10. Does the exported sequence preserve the evaluated motion at 60 FPS?

Change only the proven cause. Do not rebuild the car or replace its wheels as a first response.

## Deliverables and truthful status

For an actual project fix, retain the original and provide a separately versioned native project, a short regression render, a test report with measured distance/radius/angular displacement, and the updated execution ledger. Verify the project opens and the animation evaluates correctly.

This manual is a specification, not proof that a user's car has already been repaired. If the native `.blend` or `.uproject` is not available in the active workspace, mark **PROJECT FIX: NOT STARTED** and request the file when the user can provide it. Never claim a runtime fix based on documentation alone.

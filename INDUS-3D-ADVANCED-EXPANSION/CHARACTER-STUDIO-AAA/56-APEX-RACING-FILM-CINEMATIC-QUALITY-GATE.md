# 56 — APEX Racing Film: Cinematic Environment, Vehicle Dynamics and Final Quality Gate

## Mission
Recover and substantially improve the existing APEX — LAST LAP production. Keep the existing car recognizable. City, road, racing motion, driver and cinematography must reach a coherent standard. Do not deliver another low-detail game-like city around a detailed car.
This is an execution specification, not a promise that limited hardware can produce photorealism. Never fake evidence, tests, agents, assets, software availability or render quality.

## 1. Preserve and audit
- Locate the build scripts, car_v8.blend, trailer project, source car, assets, frames, audio and final MP4.
- Back up before edits. Never overwrite car_v8.blend or delete previous trailer outputs.
- Inspect representative frames from all 13 shots, plus the actual Blender scene and render settings.
- Record each defect with frame/time, shot, symptom, likely cause and evidence path.
- Use Blender/bpy for 3D, Python/NumPy for deterministic calculations, Pillow/ImageMagick for image work, FFmpeg for editing/encoding/audio. Use other tools only after verifying they run and improve quality.
- Do not claim independent agents unless real subagents exist and performed assigned work. Otherwise perform specialist passes sequentially and report honestly.

## 2. Environment must match the car
The city is the largest visual failure. Rebuild the low-detail environment in a separate version; preserve the old scene.
- Create a coherent designed urban location with consistent architectural language, believable scale and street layout.
- Buildings need varied silhouettes, believable facade depth, windows/frames, balconies, entrances, rooflines, signage, service details and non-repeating material variation.
- Add art-directed street dressing: sidewalks, curbs, lane markings, barriers, poles, streetlights, signals, drains, road joints, signs, storefronts and distant skyline.
- Road needs convincing asphalt micro-roughness, aggregate variation, subtle wear, plausible puddles, drainage, painted markings and wet/dry transitions. Avoid a flat glossy plane.
- Practical lights and reflections must correspond to actual geometry and light sources. Do not make the entire wet road a mirror.
- Use correct scale, camera perspective, atmospheric depth and exposure. Avoid toy proportions, oversaturated neon, repeated procedural patterns, floating props, tiled facades and empty streets.
- Build foreground, midground and background detail appropriate to camera distance. Use licensed assets only after checking source/licence; otherwise create detailed modular assets with real variation. Do not label simple boxes as detailed buildings.
- Build a closed circuit or designed urban route with visible corners, apexes, braking zones, barriers and runoff. A straight road with kerbs is not a racing circuit.
- Match car scale, wheel contact, road width, buildings and street furniture. The car must belong in the world, not look pasted onto a backdrop.

## 3. Vehicle dynamics and wheel correctness
- Inspect wheel pivots, local axes, effective tyre radius, origins, hierarchy, root motion and constraints from the actual car file.
- Keep chassis travel, steering yaw, wheel spin and suspension on separate controls.
- Compute wheel angular rotation from travelled distance divided by effective rolling radius. Use correct sign and axle for each wheel; no arbitrary continuous spin.
- Derive vehicle speed from root displacement over frame time. Wheel speed must match; when stopped, wheels stop; braking and acceleration must correspond.
- Front steering responds to path curvature and turn direction. Rear steering only if designed.
- Align chassis to road tangent/surface. Keep tyres in plausible contact; prevent floating, sinking, clipping and sideways skating.
- Add controlled suspension compression/rebound and subtle chassis pitch/roll from acceleration, braking and cornering. Avoid exaggerated bouncing.
- Drifts must coordinate yaw, lateral movement, wheel direction and tyre effects. No random spinning/sliding.
- Remove frame-wrap resets, discontinuous paths, competing constraints, Euler flips, interpolation overshoot and root-transform jumps.
- Preserve source car and work in a corrected copy.

## 4. Human driver
A static helmet figure is BLOCKOUT/WIP, not a finished driver. Use a verified licensed full human base mesh or build a coherent full-body character.
- Full body: connected torso, pelvis, neck, head, shoulders, arms, hands/fingers, legs and feet.
- Detailed helmet with visor/padding, believable clothing, gloves and footwear.
- Connected skeleton, skin weights and pose/deformation tests.
- Fit cockpit: pelvis/back on seat, hands aligned with wheel, feet at pedals, head clearance, no intersections.
- Animate driving posture: hands hold/adjust steering, arms/shoulders respond to turns, head/gaze follows road, torso responds subtly to acceleration/cornering.
- If a complete driver cannot be made, remove tight interior shots and mark driver WIP. Never disguise a primitive/static figure as finished.

## 5. Cinematography
Build a visual story, not repetitive generic angles:
- Establishing wide shot proving city and circuit quality.
- Low front three-quarter hero reveal; side tracking with parallax; rear chase with readable road.
- Wheel close-up proving correct spin and tyre contact.
- Corner entry, apex and exit showing steering/suspension.
- Controlled competitor interaction with consistent scale/motion.
- Cockpit shot only if driver and interior pass quality checks.
- Final hero shot and readable title.
Use intentional lens, camera height, motion, focus, exposure and composition. Avoid excessive blur, interpolation smearing and ghosting. Do not upscale tiny low-FPS renders and call them high quality.

## 6. Rendering and hardware strategy
- Benchmark one representative environment frame, moving-car frame and close-up before full rendering.
- Select supported engine/features based on measured time and memory.
- Raise native resolution/samples only if benchmarks show feasibility. 576x324 at 4 samples is a draft, not a high-quality final.
- Prefer stable native frames at a sensible frame rate over severe interpolation. Inspect interpolation for ghosting and reject damaged frames.
- Render shots separately; keep resumable frames and logs.
- Use denoising, LODs, texture/geometry optimization and sensible lighting without destroying detail.
- FFmpeg can assemble footage; it cannot repair poor geometry or animation.
- If 65 seconds is beyond the hardware, deliver a shorter polished proof-of-quality sequence first and report the constraint. Do not pad with weak shots.

## 7. Audio and final edit
- Listen to the complete soundtrack/effects on playback; level measurement alone does not pass.
- Synchronize engine character/intensity with acceleration, gear changes, braking and distance. Mix road, tyre, ambience and cinematic sound with coherent perspective.
- Check clipping, silence, sync, transitions and final encode by listening and technical inspection.
- Verify credits/licences. Remove Khronos logos/trademarks from commercial version unless authorized; retain required CC BY attribution for the car asset.

## 8. Mandatory acceptance gates
A. Environment: wide/medium/close shots; no primitive low-poly placeholders.
B. Vehicle: full sequence, wheel speed vs distance, steering, suspension, tyre contact, turns and no resets.
C. Driver: complete mesh, rig, cockpit fit and driving pose, or explicitly WIP with misleading close-ups removed.
D. Cinematography: purposeful shots, stable composition, no interpolation artifacts.
E. Audio: listen to full mix and verify sync.
F. Final: inspect MP4 beginning to end; confirm frame rate, resolution, duration, audio and no missing/corrupt frames.
Create contact sheets and QA report with PASS/FAIL/WIP/NOT TESTED per gate, evidence filenames and test method. A completed render is not a visual-quality pass.

## 9. Deliverables
Create APEX-LAST-LAP-V2/ containing native project files (never overwrite source car), rebuilt environment assets and licence manifest, vehicle animation/driver rig, native rendered frames by shot, final MP4/audio, contact sheets and comparisons, render logs/tool inventory/hardware benchmark, and production QA report.

## Final rule
Prioritize coherent world quality, believable vehicle motion and a convincing driver over trailer length or flashy effects. Do not call it AAA, photorealistic or complete unless rendered evidence supports the claim. Fix weak elements or label WIP and keep them out of the final cut.
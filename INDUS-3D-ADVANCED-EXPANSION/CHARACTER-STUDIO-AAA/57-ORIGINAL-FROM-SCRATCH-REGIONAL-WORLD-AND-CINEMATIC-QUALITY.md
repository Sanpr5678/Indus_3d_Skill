# Manual 57 — Original From-Scratch Design, Regional Worldbuilding and Cinematic Quality Enforcement

## Purpose
This manual is mandatory whenever the user asks for original assets/scenes made by the assistant, explicitly says not to download/copy, or rejects copied, generic, low-quality output. It strengthens the existing vehicle, environment, lighting, camera, animation, audio and agent workflows. It does not replace specialist manuals.

## 1. Original-design rule: quality reference, never a source to clone
- Treat user-provided images, screenshots, games, films and real-world photos as **quality, mood, engineering-plausibility or regional-research references only**, unless the user explicitly asks to reproduce a public-domain or user-owned design.
- Do not download, import, trace, extract, rip, recreate by tracing, or use another game's/movie's/artist's finished vehicle, building, map, character, texture set, scene or model as the deliverable.
- Do not use a recognisable franchise silhouette, proprietary livery, signature body layout, named fictional city or scene composition as a shortcut. Create a distinct design identity and record the design decisions.
- For a from-scratch task, do not download finished models, asset packs, textures, HDRIs, sound libraries or scene kits. Construct geometry, materials, procedural textures, lighting rigs, environments, animation and designed audio in the project using available tools. Use only user-supplied files or already-present project files when explicitly approved. A reference image may inform broad qualities but must not become a traced texture or model.
- Search existing project files only to understand and preserve the user's work; do not silently reuse an old hero design as the new original design.
- If a technical requirement cannot be achieved from scratch with available tools/resources, state the exact limitation and provide the best original WIP rather than secretly importing a substitute or pretending it is finished.

## 2. Design-first vehicle creation
For an original car, create a design brief and silhouette sheet before modeling: intended class/use, proportions, wheelbase, track width, cabin volume, roofline, greenhouse, front/rear identity, lighting signature, aero language, wheel design, interior layout and material palette. Produce front/side/rear/three-quarter views and a distinctive design ledger.
Build the car from purpose-designed connected and separate logical meshes: body shell, hood, fenders, bumpers, doors, glass, lights, grille/intakes, mirrors, underbody, wheels, tyres, brakes, suspension-visible details, cockpit, seats, dashboard and controls. Avoid a single smooth blob with decals. Use panel gaps, seams, bevel control, edge transitions, layered lamps, glazing thickness, rubber, metal, carbon-like surfaces and realistic material response. Keep the design original and mechanically plausible; do not clone a known game car.
Before animation, validate wheelbase, wheel alignment, tyre width, ground clearance, pivots, local axes, origins, steering geometry and contact patches.

## 3. Wheel, steering and suspension hard gate
- Establish one vehicle root and independent controls for chassis, each wheel spin, steering knuckles, suspension travel and optional brake/caliper details.
- All wheels must remain attached to their hubs and wheel assemblies. No wheel may detach, drift, wobble around an arbitrary origin, rotate on the wrong axis or point in unrelated directions.
- Derive wheel spin from travelled distance divided by effective tyre radius; derive steering from the path tangent/curvature and use physically coherent Ackermann-like inner/outer steering where appropriate.
- Suspension travel must follow contact/road variation; chassis pitch/roll must be restrained and coupled to acceleration, braking and cornering rather than random oscillation.
- Validate at straight travel, left/right steering lock, braking, acceleration, bumps, kerbs, full stop, reverse if requested, and the complete timeline. Inspect all four wheels in front, side and close-up views.
- Run numeric checks for wheel-center positions, axle alignment, rotation axes, ground penetration, hub attachment and animation continuity. Any failed wheel test blocks cinematic approval.

## 4. Original Indian and international environments
Never default to Japan, generic East Asia, fantasy villages or a generic skyline. Read Manuals 20, 30, 35 and 39, then select the actual requested region. Build at least one Indian scene as a first-class target whenever the task asks for India or a broad multi-region showcase.
For an Indian scene, select a coherent state/region and setting before modeling (for example Bengal river-edge settlement, Kolkata neighbourhood, Rajasthan town, Himalayan foothill village, Kerala backwater settlement, Punjab agricultural edge, Deccan plateau town, or another specified region). Do not mix unrelated architectural motifs into one generic “India” set. Research visible regional cues, climate, vegetation, road surfaces, building proportions, signage language, utilities, street furniture, transport, clothing silhouettes and daily-life props; distinguish researched facts from artistic invention.
A believable Indian city/village needs layered street blocks, varied building heights and facades, balconies/verandahs, doors/windows, roofs/parapets, shopfronts, compound walls, lanes, drainage, curbs, utility poles/wires, streetlights, trees, local transport, signs, road markings, foreground activity and distant skyline. A rural scene needs region-appropriate fields, water/irrigation, paths, boundaries, vegetation, outbuildings and terrain. Avoid repeating the same building with colour swaps.
For Japan and other international settings, use their own region-specific architecture, vegetation, terrain, road language, props and lighting. A Japanese garden is not a substitute for Indian coverage.
Create a scene bible and regional asset checklist; compare multiple camera views and human-scale references. The environment must share the same realism level, material response, scale and lighting discipline as the hero car. No photoreal car against a toy-like city.

## 5. PBR, lighting and camera gate
Read and reuse Manuals 08, 29, 30, 31, 33, 41 and 43. Lighting must be designed, not merely enabled:
- Define key/fill/rim or motivated practical sources, sky/environment contribution, bounce, exposure, white balance, contrast and shadow softness for each shot.
- Street lights, windows, signs, headlights, brake lights and wet-surface reflections must have plausible source positions, intensity falloff and color spill.
- Ensure the car and city share the same light direction, shadow softness, reflections, exposure, color pipeline and atmospheric depth.
- Inspect highlight clipping, black crush, flicker, shadow acne, detached reflections, noisy volumetrics and inconsistent exposure. Add real light sources before adding glow.
- Plan camera focal length, subject distance, horizon, composition, camera height, focus target and depth of field. Use stable, intentional camera paths with acceleration/easing; avoid random shake, abrupt cuts and focus hunting.
- Motion blur must be physically and temporally coherent. Diagnose shutter/exposure, sample count, render resolution, object velocity vectors, camera motion, denoising and compositor settings. Do not use aggressive frame interpolation/upscaling to hide low-quality renders. Keep the hero car and important focal details readable. Inspect every frame in fast-motion sections and compare sharpness across the full frame; center-frame blur or smeared wheels is a FAIL.
- Render representative frame tests before full output; preserve native-resolution source frames and settings.

## 6. Audio and final playback gate
Read Manuals 32, 33, 34 and 46. Create original designed audio when the brief says from scratch; do not download copied game/movie audio or use a famous soundtrack. Build separate ambience, vehicle movement, tyre/road, wind, environmental, transition and music layers as relevant. Synchronize cues to visible events, vary repetitions, use spatial placement and mix buses. A waveform/peak or loudness check is not listening QA: listen to the complete final export on playback, inspect sync, clipping, gaps, abrupt loops, masking and balance. If listening/playback is unavailable in the runtime, mark audio listening QA NOT TESTED.

## 7. Real agent accountability and independent review
Read Manuals 36, 42 and 49. Inspect native agent/team support and available tools before work. If real independent agents are available, allocate bounded parallel deliverables such as original vehicle design, regional environment design, rig/motion engineering, look-development/camera, audio, and independent QA. The lead owns integration and acceptance. Do not make every agent approve the same output.
The QA reviewer must receive the brief, design constraints and evidence, but should independently inspect the actual files/renders and return a defect list with severity, frame/time or object references, and reproducible tests. The reviewer must be allowed to FAIL the work. Require fixes and a second review. Do not treat an agent's “looks good” as evidence.
If no native agents are exposed, explicitly state single-agent execution and perform distinct review passes with saved handoff notes; never invent agent IDs, parallelism or capability. Agent count is determined by available runtime capacity and independent work, not an arbitrary high number.

## 8. Mandatory stage gates and delivery
1. Brief and original design ledger approved.
2. Greybox/layout only; not presented as final.
3. Hero geometry and regional environment constructed from scratch.
4. Materials, lighting and camera look-development approved through contact sheets.
5. Rig and motion tests pass, including wheel attachment and all-wheel orientation.
6. Full sequence render reviewed frame-by-frame; no center smear, interpolation ghosts or unstable camera.
7. Audio complete and listened to, or clearly marked NOT TESTED.
8. Independent QA defect list resolved; re-review passes.
9. Deliver editable project, scripts, original generated textures/material graphs, design ledger, renders, contact sheets, motion test videos, audio stems/mix, toolchain audit, agent execution report and QA evidence.

Use PASS / FAIL / WIP / NOT TESTED for every subsystem. A high-quality reference is not proof that the output matches it. If the environment, car, lighting, motion, camera or audio fails, do not call the whole project AAA or complete. Preserve all source projects and previous versions; create a new version for fixes.
## Visual inspection and multi-tool production dependency — Manual 58
Manual 57's original car/environment/audio work is not complete until it also passes Manual 58. The lead must discover suitable installed tools for each domain, inspect actual rendered images through real vision capability, and iterate from visible defects. A successful Blender script or numeric QA report alone cannot pass visual QA. If no vision-capable inspection route exists, preserve render evidence and mark visual QA NOT TESTED.

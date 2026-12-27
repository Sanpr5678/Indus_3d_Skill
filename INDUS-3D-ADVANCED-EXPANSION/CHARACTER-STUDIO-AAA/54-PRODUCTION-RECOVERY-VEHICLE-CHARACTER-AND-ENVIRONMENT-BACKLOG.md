# Manual 54 — Production Recovery Sprint: Vehicle, Human, Horse and Environments

## Mission
This manual converts the reported WIP and NOT DONE items into executable production tasks. It is not another status report. Claude must use the current runtime, search for suitable licensed base assets itself, build the missing systems in Blender when that is the only controllable 3D application, create editable project files, render evidence, run QA, and update each task's status honestly.

The supplied run report said that its runtime detected Blender's Python module and FFmpeg, but did not detect Unreal, Houdini, ZBrush, Maya, Substance, SpeedTree or native agent tools. Treat that as a prior-run observation only. Re-run the audit in the current environment. If Blender and FFmpeg are still the only usable tools, complete the work in Blender and use FFmpeg only for video assembly. Do not block on unavailable applications or invent agents.

## Execution rule: do the work, do not only describe it
For every task below:
1. Inspect the existing project and preserve the imported/source assets.
2. Search the local project and accessible asset sources before creating a replacement from scratch.
3. Verify the exact asset's format, topology, textures, rig, animation, licence and redistribution permissions.
4. Download/import only after verification; preserve the untouched original.
5. Build missing details and systems in a separate working copy.
6. Save the editable Blender project and required exports.
7. Render front, rear, side, three-quarter and relevant close-up views.
8. Test the actual animation/deformation/mechanical behaviour, not just the still render.
9. Run the relevant QA checklist and record evidence paths.
10. Update the task board with PASS, WIP, FAIL, BLOCKED or NOT TESTED. Never mark a task PASS merely because a render exists.

Do not ask the user to upload a model until a documented search of accessible sources has been completed and no suitable, redistributable candidate has been found. If a suitable model is found but its licence forbids redistribution, it may be used only within the permitted scope; do not include it in the Skill ZIP.

## Work package A — Finish the imported vehicle

The report says the vehicle is an imported Khronos CC BY 4.0 model, not an original model made by Claude. Preserve its source attribution and describe Claude's contribution accurately.

### A1. Wheel rig and animation
- Identify each wheel mesh and axle centre from the imported hierarchy.
- Separate wheel/tire from static brake, hub and body parts only where required.
- Set wheel origins precisely at axle centres and align local rotation axes.
- Create named wheel controls and a vehicle root.
- Create a distance-driven wheel rotation using measured wheel radius and travel distance; do not use arbitrary keyframes that drift from vehicle movement.
- Add front-wheel steering controls with sensible steering limits and correct left/right orientation.
- Ensure left/right wheels rotate consistently and opposite-side axis conventions are handled correctly.
- Add a simple test path and animate forward, reverse, acceleration and stop.
- Check tyre-ground contact, wheel clipping, pivot wobble and rotation direction.

### A2. Suspension
- Identify wheel carrier/knuckle, spring/damper visual elements and suspension travel direction.
- Create per-wheel suspension pivots or constraints in Blender.
- Use a controllable suspension travel test over a simple bump/uneven test surface.
- Keep visual spring compression distinct from actual wheel carrier movement.
- Check that wheels remain attached, do not pass through the body, and return without snapping.
- If no real physics simulation is implemented, label it as a constraint/animation approximation, not a physical simulation.

### A3. Vehicle completion gate
Required deliverables: editable .blend, preserved original imported model, wheel controls, steering, suspension test, front/rear/interior renders, animation preview, asset manifest and QA report. If the imported geometry or source licence prevents a specific modification, document the limitation and provide a compatible working copy. Static renders alone leave animation/suspension WIP.

## Work package B — Human character base and finish

### B1. Source search before user upload
Search existing project assets and approved libraries for a suitable adult human base in GLB/FBX with a useful topology, textures and either a compatible rig or a clean mesh suitable for rigging. Candidate starting points discovered for investigation include:
- MakeHuman asset licence FAQ: https://download.makehumancommunity.org/makehuman/faq/are_makehuman_files_free.html
- Mint realistic person model: https://mint.gg/free-3d-models/realistic-person
- Mint realistic people collection: https://mint.gg/free-3d-models/collection/people/realistic

These are candidate sources, not pre-approved final assets. The MakeHuman FAQ describes its core assets as CC0; the MakeHuman application/code has a separate licence, so do not confuse software licensing with asset licensing. For Mint, verify the individual model page, download terms and current licence before use. Inspect whether the candidate is static, rigged or animated; do not infer rig quality from a preview.

### B2. Build and validate
- Choose an adult base model with suitable proportions and a distinct project design.
- Preserve the original model and create a working copy.
- Inspect face, hands, feet, ears, clothing, hair, topology, UVs and all texture maps.
- Repair materials and add missing detail without destroying source topology.
- Use a compatible humanoid skeleton; inspect bone hierarchy, naming, rest pose, scale and axes.
- Weight-paint and test shoulders, elbows, wrists, fingers, hips, knees, ankles, neck and spine.
- Create neutral, walk, run, turn, crouch and reach test poses as appropriate to the brief.
- Check facial expression controls only if they are actually built and tested.
- Deliver editable .blend, rigged export, texture set, turntable, wireframe views and deformation-test renders.

### B3. Human acceptance gate
A static model with no tested skeleton is not a rigged character. A skeleton without deformation tests is not a finished character. PASS requires a complete full-body asset, resolved materials, usable UVs, working skin weights and evidence from multiple deformation poses.

## Work package C — Horse base and quadruped completion

### C1. Source search before user upload
Search existing project assets and accessible libraries for a horse with suitable anatomy, topology, coat/mane/tail materials and a compatible quadruped rig. Candidate starting points for inspection:
- Mint horse collection: https://mint.gg/free-3d-models/collection/horses
- Rigged and textured horse candidate: https://models.codelove.in/models/horse-brown-01/
- Quaternius CC0 horse reference/download information: https://graysoft.dev/3d/h/horse-qvTrSG9pZF.html

These are candidates, not automatic approvals. The small 690-triangle CC0 horse listed by one library is explicitly a low-poly game asset and is not suitable as a realistic hero horse. The 3,272-triangle MIT horse candidate reports 39 bones and two 1024px textures, but its visual quality and rig must still be inspected. Do not mistake a low-poly placeholder for the final hero asset. Verify the exact licence and redistribution terms before packaging.

### C2. Build and validate
- Inspect skull, muzzle, neck, barrel, shoulder, hindquarters, joints, legs, fetlocks and hooves from multiple views.
- Check species-appropriate proportions and a believable silhouette before adding detail.
- Inspect mane, forelock, tail, coat texture and hoof material.
- Confirm a quadruped skeleton with correctly placed shoulder, hip, knee/stifle, hock, fetlock and hoof controls.
- Inspect weight distribution and deformation at every joint.
- Test walk and trot cycles; add canter/gallop only if the source rig and task scope support them.
- Check hoof contact, foot sliding, limb crossing, body bounce and transitions.
- Preserve original source and record all rig/material changes.

### C3. Horse acceptance gate
PASS requires a suitable detailed base, complete materials, quadruped rig, deformation tests, at least walk and trot evidence, correct hoof contact and a multi-view review. A static horse, a primitive horse or a low-poly placeholder cannot pass as a realistic hero animal.

## Work package D — Indian village and city

### D1. Source search
Search for modular Indian architecture and props, then combine them into a coherent regional scene rather than using one diorama as a complete city. Candidate starting points:
- Indian Village House (CC0 candidate): https://mint.gg/free-3d-models/indian-village-house
- Indian Village Scene (CC0 candidate): https://mint.gg/free-3d-models/indian-village-scene
- Indian architecture and props collection: https://mint.gg/free-3d-indian-models
- Indian village house on Sketchfab: https://sketchfab.com/3d-models/indian-village-house-traditional-architecture-eac2dbbf8f5248bc95a7879ffe83a97a

The Sketchfab listing identifies a Free Standard licence, which is not automatically equivalent to CC0 and may restrict redistribution. Inspect its exact terms. The Mint candidate scene is described as a compact stylized diorama; use it as a study/reference or scene component only if its style matches, not as proof of a realistic large village.

### D2. Build a regionally coherent environment
- Select and name a specific region and settlement type before modelling.
- Build a modular kit: several distinct house types, roofs, verandas, doors, windows, courtyards, boundary walls, wells/hand pumps, market stalls, street props and local vegetation.
- Create separate village and city studies; do not turn one village kit into a city by scaling it.
- Add road/footpath widths, drainage, utility poles/wires, signs and street furniture where appropriate.
- Use regional material palettes, construction methods and weathering supported by references.
- Populate with varied trees, ground cover and props using controlled instancing; avoid obvious repeated clones.
- Build a day and an evening lighting setup.
- Include street-level, wide establishing and detail cameras.

### D3. Indian environment acceptance gate
PASS requires a named regional identity, reference board, multiple distinct buildings, coherent roads/ground/vegetation, detailed PBR materials, lighting, varied set dressing and multi-view renders. A single hut or generic city block is only a blockout.

## Work package E — Japanese garden and tree library

### E1. Candidate source library
- Poly Haven licence and asset library: https://polyhaven.com/license
- Japanese Zen Garden candidate: https://mint.gg/free-3d-models/japanese-zen-garden
- Japanese Maple Tree candidate: https://mint.gg/free-3d-models/japanese-maple-tree
- Japanese Bridge candidate: https://grab3d.com/models/buildings/japanese-bridge/
- Stone Lantern candidate: https://grab3d.com/models/props/stone-lantern/
- Cozy Japanese Garden Kit: https://grab3d.com/kits/cozy-japanese-garden/

Poly Haven states that its assets are CC0. The listed Japanese garden candidates describe a small stylized garden kit; inspect whether this matches the intended realism. Treat each source's individual licence and included files as authoritative. Do not assume a whole pack includes every asset shown in promotional images.

### E2. Build a complete garden
- Establish a reference-led layout with paths, pond/stream, bridge, stone lanterns, stepping stones, planting zones, boundary treatment and focal composition.
- Use regionally appropriate plants and a believable species mix: Japanese maple, pine, bamboo, moss, shrubs and ground cover only where supported by references and climate context.
- Create multiple tree silhouettes and age/season variants; avoid repeating one tree mesh.
- Inspect trunk taper, root flare, branch hierarchy, crown silhouette, leaf scale, leaf orientation, bark detail and translucency.
- Use instancing for repeated vegetation but maintain variation in rotation, scale, branch silhouette and colour within realistic bounds.
- Build layered ground materials: soil, gravel, stone, moss and leaf litter.
- Add water with shoreline transition, depth cues, reflections and subtle ripples.
- Create a soft daylight setup and a warm evening setup with physically motivated lights.
- Include wide composition, eye-level path, bridge/pond, tree canopy and close-up material cameras.

### E3. Tree and garden acceptance gate
PASS requires multiple distinct tree assets, detailed trunks and foliage, believable planting composition, coherent ground layers, complete props, working water presentation, lighting and multi-view renders. A sphere canopy or a single repeated tree fails the hero-vegetation gate.

## Work package F — Tool limitations and honest execution
- Run the toolchain audit in the actual current runtime.
- If Blender is the only 3D application, use Blender Python, modifiers, geometry nodes, constraints, drivers, rigging, material nodes, cameras and rendering. Use FFmpeg only to assemble genuine animation previews or review videos.
- Do not claim Unreal, Houdini, ZBrush, Maya, Substance, SpeedTree or other software was used unless it is installed and controllable.
- Do not fabricate agent teams. If the runtime has no native delegation, execute the work in one session and report that honestly.
- Do not stop after writing a plan. Complete the highest-priority deliverables that the current machine can actually produce, save source files and renders, then continue through the queue.

## Required output folders and task board
Create this structure in the user's project workspace, not inside the public Skill repository unless explicitly requested:
production-recovery/
  vehicle/
    source/
    renders/
    animation-tests/
    qa/
  human/
    source/
    textures/
    renders/
    rig-tests/
    qa/
  horse/
    source/
    textures/
    renders/
    animation-tests/
    qa/
  indian-village-city/
    source/
    references/
    renders/
    qa/
  japanese-garden-trees/
    source/
    references/
    renders/
    qa/
  ASSET-MANIFEST.csv
  PRODUCTION-TASK-BOARD.md
  RUNTIME-TOOL-AUDIT.json

Task board rows must show: task, source asset, licence status, native project, actual output evidence, QA result, remaining work and status. Keep all originals and previous successful work intact.

## Priority and completion
1. Finish vehicle wheel rotation, steering and suspension tests.
2. Acquire and inspect a suitable human base; rig, texture and deformation-test it.
3. Acquire and inspect a suitable horse base; rig, texture and walk/trot-test it.
4. Build a regionally coherent Indian village and separate city study.
5. Build the Japanese garden and a varied tree/vegetation set.
6. Re-run final QA on all five packages and update the task board.

Do not mark the overall V8 complete until all five work packages have real source files, renders and required tests. If the current runtime or available storage prevents completion, deliver the finished packages and report the exact remaining blockers—do not ask the user to upload assets before performing the documented asset search.

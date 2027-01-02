## Repository map and mandatory runtime preflight
MANDATORY FIRST ACTION: read the complete root `INSTRUCTIONS.md` before using any other project file. It is the authoritative repository map: it identifies every major file/folder, each folder's responsibility, correct file placement, task-to-manual routing, agent routing and the real multi-tool discovery procedure. Then read this `SKILL.md`; in Claude Code also read `CLAUDE.md`. Do not skip the map or guess filenames/paths. For every substantial task, inspect the actual tools exposed by the current runtime and follow the capability-matrix and execution-ledger process in `INSTRUCTIONS.md` and Manual 49. Do not default to Blender or a single familiar tool. Select and actually invoke every relevant tool that is genuinely accessible; a tool mentioned in documentation is not automatically available. Record exact blockers for unavailable tools.

# Indus 3D Studio — Skill Entry Point

This repository is the complete additive distribution for Indus 3D Studio.

## Mandatory loading order
1. Read the original archive: `Indus-3D-Studio-ALL-IN-ONE-High-Graphics.zip`. Extract it and read its original `SKILL.md` and all included manuals, references, schemas, examples and assets.
2. Read `INDUS-3D-ADVANCED-EXPANSION/MASTER-ADDENDUM.md`.
3. Read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/00-START-HERE.md` and every numbered manual in that folder.
4. Read the other manuals in `INDUS-3D-ADVANCED-EXPANSION` when the task involves their subjects.

## Integration rule
The Character Studio AAA module is part of the Indus 3D Studio skill, not a separate competing skill. Use the original package as the foundation and the new manuals as additional specialized knowledge. Preserve all original files and assets. Do not delete, rename, replace, shorten or silently rewrite any original material.

## Character task routing
For any human or humanoid character request, automatically use the Character Studio AAA workflow: brief and reference planning, orthographic model sheet, blockout, anatomy and sculpt, face and expressions, hands and feet, retopology, UVs and baking, clothing and hair, rigging and deformation, PBR look development, studio presentation, game optimization, export and QA.

For creatures and non-human species, use the species-specific skeleton and anatomy guidance in the existing skill/expansion, adapting the character workflow rather than forcing a human skeleton onto a different body plan.

## Creation requirement
When a compatible 3D application and tools are available, create the actual editable 3D project and requested deliverables. Do not stop at a prompt, description or concept image when the user requested a 3D asset. If the tools are unavailable, say exactly what is missing and provide the most useful executable script or production instructions instead.

## Honest completion
Never claim a model, rig, texture, render, animation or export exists until it has been created and verified. Report real filenames, formats, checks performed and remaining work. AAA is a production target validated through quality gates, not a label to apply to a single attractive image.


## Latest character rigging and mesh standards
For every character rigging or animation task, also read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/11-advanced-skeleton-ik-fk-and-deformation.md`
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/12-high-density-mesh-and-retopology.md`
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/13-rigging-tools-and-reference-board.md`

Use Rigify or a deliberately constructed Blender Armature with IK/FK controls. Fit joints and bone axes to the character, validate weights, and run the required deformation test poses before animating. Use high-density sculpt geometry for fine detail while keeping a clean deformation mesh and an optimized export mesh. Never add polygons as a substitute for fixing rig defects.


## Unreal Engine 5 workflow
When the user requests Unreal Engine delivery, real-time character animation, retargeting or cinematics, also read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/14-unreal-engine-5-character-pipeline.md`

Treat Unreal Engine 5 as an additional production tool alongside Blender, not a replacement. Use Control Rig, IK Rig, IK Retargeter, Animation Blueprints and Sequencer as appropriate. Check documentation for the installed UE5 minor version. Validate imported skeletons, reference poses, retarget poses, root motion and deformation before claiming success. Do not assume Nanite is suitable for every skeletal mesh.


## Blender + Unreal Engine 5 combined pipeline
For any AAA asset or character intended for a real-time UE5 project, read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/15-blender-unreal-5-combined-pipeline.md`

Use Blender and UE5 together as complementary tools: author and prepare meshes, UVs, bakes and base rigs in Blender; import and validate assets in UE5; use UE5 IK Rig/IK Retargeter, Control Rig, Animation Blueprints and Sequencer where appropriate; build real-time environments, materials, lighting, physics and final presentation in UE5. Preserve editable Blender source alongside UE5 project assets. Follow the manual's export checklist and quality gates; never claim untested deliverables.


## Trains, aircraft, horses and two-wheeled vehicles
When a request involves a train, locomotive, rail car, aircraft, helicopter, horse, motorcycle or bicycle, also read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/16-vehicles-trains-aircraft-horses-and-bikes.md`

Use the subject-specific modeling, pivot, rigging, animation and QA workflows. Trains require bogie/wheelset articulation and track alignment; aircraft require correctly hinged control surfaces and a clearly identified flight-model fidelity; motorcycles and bicycles require steering, wheel, suspension and drivetrain systems; horses require equine anatomy, a quadruped skeleton and reference-based gait cycles. Use Blender for editable asset authoring and UE5 for real-time integration/simulation as appropriate. Do not treat a visual rig as proof of physically accurate simulation.


## Specialist AAA 3D software routing
For tasks involving specialist DCC, sculpting, texturing, cloth, procedural tools, terrain, vegetation, scanning or post-production, also read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/17-AAA-3D-TOOLS-ECOSYSTEM.md`

Select only the tools needed for the task. The specialist ecosystem includes ZBrush, 3ds Max, Maya, Substance 3D Painter, Substance 3D Designer, Marvelous Designer, Houdini, Marmoset Toolbag, SpeedTree, Gaea, World Creator, RealityCapture/RealityScan, Cinema 4D, DaVinci Resolve and Nuke. Blender + Unreal Engine 5 remain the core foundation. Preserve native editable files, verify interchange in the receiving application, and check current software versions, feature support and licensing before committing to a pipeline.


## Natural environments and atmosphere
For requests involving forests, jungles, mountains, rivers, lakes, waterfalls, vegetation, warm environments, weather, natural lighting or cinematic landscapes, also read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/18-NATURAL-ENVIRONMENTS-AND-ATMOSPHERE.md`

Use the dedicated workflows for noise displacement, procedural modeling, fractal branching, instancing, PBR materials, weathering, ambient occlusion, water refraction, caustics, subsurface scattering, wind simulation, volumetric light, global illumination, depth of field and color grading. Combine Blender procedural authoring with UE5 environment, foliage/PCG, water, atmosphere, lighting and post-process systems as supported by the installed versions. Preserve scene readability and profile performance; do not stack effects indiscriminately.


## Tree biology, procedural tree generation and tree textures
For any request involving an individual tree, tree species, forests, orchards, jungle vegetation, bark, leaves, roots, tree growth, procedural branching, foliage wind or tree textures, also read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/19-TREE-BIOLOGY-PROCEDURAL-MODELING-AND-TEXTURES.md`

Identify the tree's species or clearly state when it is only a visual approximation. Use species-specific crown silhouette, trunk taper, root architecture, branch hierarchy, leaf/needle/frond arrangement, bark, season and habitat. Apply the manual's L-system/fractal guidance, Geometry Nodes/SpeedTree/Houdini options, instancing, PBR bark and foliage maps, weathering, wind hierarchy, biome placement, LOD and UE5 validation. Do not use generic repeated green spheres as tree foliage, and do not claim texture files are included when the manual only links reference sources.


## World environments, architecture, interiors and lighting
For any request involving a complete game scene, house, building, room, interior, street, city, village, Japanese environment, global architecture, biome, scenery, landscape or cinematic background, also read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/20-WORLD-ENVIRONMENTS-ARCHITECTURE-INTERIORS-AND-LIGHTING.md`

Do not treat scene creation as simply placing a car or character on a flat ground plane. Plan terrain/site layout, floor plans and elevations, architecture, circulation, set dressing, material variation, camera composition and motivated lighting. For Japanese environments, distinguish regional architecture, gardens, shrines, temples, streets and seasons using dedicated references; do not rely on generic torii/cherry-blossom clichés. For all other scenery, select a coherent biome, region and architectural tradition. Use Blender for editable modeling and UE5 for real-time environment assembly, lighting and world systems where available. Read Manual 18 for atmosphere and Manual 19 for tree/vegetation species. Validate actual scale, lighting, composition, playability and performance before claiming completion.


## Five AI specialists for reference-driven production
For any task where the user supplies reference images and a written explanation, also read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/21-FIVE-AI-REFERENCE-DRIVEN-3D-SPECIALISTS.md`. Use its five coordinated roles: (1) brief/reference analyst, (2) 3D form and geometry analyst, (3) Blender asset builder, (4) materials/lighting specialist, and (5) rigging/animation/UE5/QA specialist. The orchestrator must turn the user's description and images into an editable 3D deliverable through staged analysis, geometry planning, building, visual review, integration and QA. These are role-based work modes, not five separate AI models unless the platform actually provides independent agents. Distinguish visible evidence from inferred hidden details, preserve the user's corrections, and never claim uncreated or untested files.


## 17-tool installation, detection and setup
Before claiming any ecosystem tool is available, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/22-17-TOOL-INSTALLER-AND-SETUP.md`. Audit the actual OS, hardware, GPU/driver, RAM, disk, GUI/terminal capability, permissions, network, installed versions and licence requirements. Use the manual's official publisher links and install only tools relevant to the current task. Ask before administrator-level changes, licence acceptance, sign-in, purchases or paid usage. Verify every installation and distinguish an installed application from an AI-controllable integration. Never claim all 17 tools are installed merely because they are documented. Preserve existing projects and installations.


## Reference analysis and visual comparison
For any reference-driven asset or scene, also read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/23-REFERENCE-ANALYSIS-AND-COMPARISON.md`. Record observed, inferred and designed features separately; match camera/framing before judging geometry; preserve untouched references; and produce a repeatable comparison board. Use `tools/compare_reference.py` when Pillow is available. Pixel difference is a review aid, not a geometry-quality score.

## Automated Blender QA and validation
Before substantial Blender delivery, also read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/24-AUTOMATED-BLENDER-QA-AND-VALIDATION.md`. When Blender is available, run `tools/blender_qa.py` against the saved project and include its JSON report. The audit is read-only and does not replace visual deformation, lighting, performance or receiving-engine tests. Never silently repair or modify source assets during QA.


## Horse, vehicle, character and game-prop specialist manuals
For horse creation, read Manual 25: `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/25-AAA-HORSE-CREATION-SYSTEM.md`. It covers equine types, anatomy, coat/groom, quadruped rigging, gaits and UE5 validation.
For cars and other vehicles, read Manual 26: `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/26-AAA-VEHICLE-AND-CAR-ENGINEERING-SYSTEM.md`. Classify the vehicle first and use vehicle-specific body, wheel, interior, material, pivot, LOD and engine workflows.
For human characters and creatures, read Manual 27: `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/27-AAA-HUMAN-CHARACTER-AND-CREATURE-FACTORY.md`. Select the correct anatomy, topology, clothing, rig and animation workflow for the species and style.
For fictional firearms-like props and katana-inspired props, read Manual 28: `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/28-GAME-WEAPON-AND-KATANA-PROP-ART.md`. This is strictly nonfunctional game/animation prop art: no real-world construction, internals, operation or performance guidance.
Preserve editable Blender sources, validate UE5 imports, and report only deliverables actually created and tested.


## AAA VFX and simulation routing
For every visual-effects, particle, weather, fluid, smoke, fire-like, magical, trail, environmental or cinematic-compositing task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/29-AAA-VFX-AND-SIMULATION-STUDIO.md`. Use Blender Geometry Nodes/fluids/compositor and Unreal Engine 5 Niagara according to the effect and installed versions. Build layered, camera-aware effects; expose useful controls; create scalability tiers; profile target hardware; and validate playback, bounds, caches, packaging and performance. Do not claim a VFX system or simulation exists until its project files are created and tested. The manual covers fictional visual effects, not real-world hazardous procedures.

## AAA scene direction and environment polish routing
For every complete scene, environment, cinematic set, game level, Japanese garden or environment-polish task, also read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/30-AAA-SCENE-DIRECTION-AND-ENVIRONMENT-POLISH.md`. Use it with Manual 20 for world/architecture, Manual 18 for atmosphere, Manual 19 for vegetation, Manual 23 for reference comparison and Manual 29 for VFX. Require a scene brief, greybox, camera tests, visual hierarchy, layered set dressing, material breakup, motivated lighting, gameplay/camera validation and target-platform profiling. Preserve source assets and report only verified deliverables.

## Automatic requirement detection and render-technique orchestration — Manual 31
For every 3D task, automatically read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/31-AUTOMATIC-REQUIREMENT-DETECTION-AND-RENDER-TECHNIQUE-ORCHESTRATION.md`. Do not wait for the user to name shaders, render features, simulations or specialist tools. Infer requirements from the subject, materials, lighting, motion, camera and target platform; inspect available applications/features; build a requirement map; select only useful supported techniques; prototype, implement, validate and profile them. Apply this across all asset and scene categories, not only vehicles. Report implemented, approximated, skipped and unavailable features honestly. Preserve all source files and work additively.


## Voice casting and audio production — Manual 32
For every film, game, cinematic or animation task, automatically inspect dialogue, narration, character voices, sound effects, ambience, music, localization and lip-sync requirements. Read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/32-VOICE-CASTING-AND-AUDIO-PRODUCTION.md` and use `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/voice-catalog/indus-voice-profiles.json` for internal casting profiles. The catalogue contains 100 Indian and 115 international profiles. These are internal casting IDs, not provider API voice IDs; discover and verify real provider IDs before generation. Never fabricate IDs or imitate a real person without consent. Preserve existing project files and add audio workflow assets non-destructively.


## Texture fidelity, water physics, detailed assets, soundscapes and interaction logic — Manual 33
For every asset, scene, character or game task where texture quality, water, close-up modeling, hair/headwear, environmental sound or interactive behavior matters, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/33-TEXTURE-FIDELITY-PHYSICS-MODELING-AUDIO-AND-INTERACTION-LOGIC.md`. Preserve all original texture-pack images and source assets; create derivatives separately and diagnose blur through source resolution, UV/texel density, mipmaps, filtering, compression and streaming. Automatically select appropriate Blender/UE5/specialist workflows for water physics, object detail, hair, caps, ambience, footsteps, Foley and event-driven logic. Validate real behavior and report simulations versus visual approximations honestly.


## Comprehensive game and film sound-effects library — Manual 34
For every game, film, animation, cinematic or interactive scene, automatically read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/34-COMPREHENSIVE-GAME-AND-FILM-SOUND-EFFECTS-LIBRARY.md`. Perform a full sound discovery pass covering vehicles (cars, bikes, trucks, trains, aircraft and boats), horses and animals, character Foley, surface-specific footsteps, doors/props/machines, nature/weather/water, dialogue/crowds, UI, impacts and fictional non-operational game/film prop effects. Build state-driven sound events, cue sheets, variations, spatialization and separate mix buses. Count actual files separately from event definitions; never claim placeholder cues are recordings.


## Map intelligence and procedural world-building — Manual 35
For every map, open-world, terrain, level, landscape, forest, city, village, road-network, satellite-reference or large vegetation task, also read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/35-MAP-INTELLIGENCE-REAL-WORLD-REFERENCE-AND-PROCEDURAL-WORLD-BUILDING.md`. Analyze map references in geographic, spatial, gameplay and composition passes; distinguish observed facts from inference; verify data provenance and licensing; convert GIS/elevation/road/water data into a consistent 3D coordinate system; and build terrain, roads, water, buildings, biomes and navigation landmarks. Use a 100+ distinct tree-entry library with species-aware variants and biome-constrained procedural placement when the project requires it. Use Blender for editable authoring and UE5 for real-time assembly/PCG/streaming as available. Preserve original assets, never scrape or redistribute map imagery outside its terms, and report actual unique assets and verified performance rather than planned counts.


## Mandatory multi-tool orchestration — Manual 36
For every substantial 3D request, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/36-MULTI-TOOL-ORCHESTRATION-AND-SCENE-AWARE-PIPELINE-SELECTION.md`. Inspect the whole scene, split it into production domains, detect every relevant application, plugin, integration and technique, then select the full useful toolchain rather than defaulting to one or two tools. A single scene may combine GIS/terrain, Blender, Houdini/Gaea, SpeedTree, Substance Painter/Designer, Marvelous Designer, ZBrush, UE5, Niagara, audio, Nuke or Resolve when those stages are genuinely needed and available. Detect PBR/material, lighting, geometry, VFX, simulation, animation and optimization requirements automatically. No arbitrary tool-count limit; no irrelevant tool stuffing. Check availability, dependencies, licensing and target hardware; coordinate parallel/sequential stages; preserve sources; verify and report only tools/features actually used.

## Mandatory full-body animation gate
For humanoid character creation or animation, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/37-COMPLETE-HUMANOID-SKELETON-AND-ANIMATION-SYSTEM.md` alongside Manuals 07, 11, 13 and 14. Verify the complete required bone groups, finger chains, feet, facial setup, control rig, skin weights and animation QA before claiming completion.



## Mandatory multi-mesh modeling and topology gate — Manual 38
For modeling and scene assembly, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/38-MULTI-MESH-TRIANGLE-TOPOLOGY-AND-MESH-EDITING.md`. Do not default to a single mesh. Detect logical parts and choose multiple objects, mesh islands, linked duplicates, instances or one continuous surface deliberately. Use quad topology for editable/deforming work where useful and controlled triangulation for real-time output. Perform requested mesh deletion only on the identified target, preserve recoverable source geometry, and validate normals, holes, non-manifold edges, UVs, materials, pivots, hierarchy and triangle budgets. Report only operations actually executed and verified.


## Indian and international scene intelligence — Manual 39
For every scene, environment, map or level request, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/39-INDIAN-AND-INTERNATIONAL-ENVIRONMENT-SCENE-LIBRARY.md`. Detect whether the brief calls for an Indian regional environment, a named international region or a hybrid. Choose geographically and culturally coherent architecture, terrain, vegetation, materials, weather, sound and lighting; do not default to a Japanese garden or generic fantasy environment. Use multiple logical meshes and Blender/UE5 workflows as available. Record references and distinguish researched facts from fictional design.


## Mandatory realism-first horse and human character quality gate — Manual 40
For every horse or human character creation task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/40-REALISM-FIRST-HORSE-AND-HUMAN-CHARACTER-QUALITY-GATE.md` in addition to the specialist manuals. This is a hard production gate, not optional advice. Do not deliver primitive-only mannequins, stick figures, generic toy-like horses or unfinished blockouts as completed work. Build in stages from real references and silhouette through primary/secondary anatomy, face/head, surface detail, materials, groom/clothing, topology, fitted rig, deformation tests and multi-view review. Use separate horse and human acceptance checklists. Compare against references, fix the highest-impact defects and repeat the review loop. If major gates fail, label the asset WIP/PROTOTYPE and continue; never call it realistic or AAA without verified evidence. Preserve all existing source files and use versioned checkpoints.


## Mandatory AAA water, vehicle, lighting, asset and audio realism gate — Manual 41
For every vehicle-on-water, rain, puddle, wet-road, water simulation, cinematic lighting/god-rays, environment realism, downloaded-asset or vehicle-audio task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/41-AAA-WATER-VEHICLE-INTERACTION-LIGHTING-ASSET-AND-AUDIO-REALISM.md` together with Manuals 26, 29, 30, 31, 33, 34, 35 and 36 as applicable. Do not fake physical water with repeated white rings, floating spray, flat decals or shader-only water while claiming full physics. Trigger tire splashes from actual contact and vary them by depth/speed; validate ripples, spray direction, wake, grounding and collision. Use legitimate downloadable assets when requested, inspect licensing and imported files, and never claim an asset was downloaded if it was not. Use authentic, licensed, distinct sound sources and event-driven synchronization; reject unrelated or cooking-like noises. Build coherent environments rather than inserting generic city backgrounds. For warm cinematic scenes, use atmospheric scattering, occlusion and correctly placed lights to create visible god rays. Render and test at target quality; label failed work WIP rather than AAA. Preserve originals and create versioned derivatives.


## Multi-agent 3D studio workflow — Manual 42
For every substantial scene, environment, cinematic or multi-asset task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/42-MULTI-AGENT-3D-STUDIO-ORCHESTRATION-RENDER-AND-QA.md`. Operate as one lead producer coordinating bounded specialists for reference/research, environment/vegetation, modeling, PBR/textures, lighting/camera, simulation/VFX, audio, rendering and independent QA. Delegate independent work in parallel only when the runtime actually supports independent sub-agents; otherwise execute explicit specialist passes with written handoffs and never pretend they are separate models. Keep one lead responsible for integration, preview renders, defect assignment, final render and delivery. Do not let multiple workers write to the same project file. Require evidence, versioned outputs, a render-review-correction loop and PASS/FAIL/WIP/NOT TESTED quality gates. Preserve all originals.


## Dynamic specialist team and automatic tool selection — Manual 42
The example agent roster is not a fixed limit or complete list. Dynamically assign specialists based on the task, including map/GIS, open-world design, terrain, architecture, biome/ecology, tree biology, characters, rigging, vehicles, props, PBR, water/weather, VFX, audio, optimization, integration, rendering and independent QA as required. Assign a Toolchain Planner to inspect the actual available ecosystem and automatically choose the best relevant tools and techniques using Manuals 17, 22 and 36. For maps and large worlds, include map/GIS analysis, scale/coordinates/elevation, roads/water/landmarks, biome-aware assets, world streaming and profiling; read Manuals 35 and 39. Team size and toolchain must adapt to complexity. Never force all tools into every job or claim unsupported agents/tools ran.


## AAA PBR, shading, lighting and visual fidelity — Manual 43
For every material, look-development, cinematic lighting, god-ray, volumetric, foliage-shading, wet-surface or visual-fidelity task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/43-AAA-PBR-SHADING-LIGHTING-AND-VISUAL-FIDELITY-SYSTEM.md`. Automatically route specialists for PBR materials, shader engineering, surface detail, motivated lighting, volumetrics, foliage response, camera/color pipeline, rendering and independent QA. Detect the required PBR channels and layered material behavior; validate color spaces, normal conventions, UVs, texel density, scale and material response. Create convincing god rays through visible occlusion and participating media, not a spotlight-only fake. Validate foliage translucency/wind, post-rain wetness, camera effects, color management, close/mid/far views and target performance. Use current Blender/UE5 capabilities only when installed and verified. Preserve all originals and label results PASS/FAIL/WIP/NOT TESTED.


## Real water dynamics, vehicle splash, wake and interaction — Manual 44
For every vehicle-water, puddle, flooded road, pool, river interaction or realistic water-physics task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/44-REAL-WATER-DYNAMICS-VEHICLE-SPLASH-WAKE-AND-INTERACTION.md` alongside Manual 41. Do not settle for circular rings attached to a moving vehicle. Classify wet film/shallow puddle/deep water/pool; use verified wheel contact, immersion and water depth; implement coherent front displacement, side flow, asymmetric tire spray, ballistic droplets, secondary impacts, trailing wake, ripple propagation and gradual surface recovery. Select Water Bodies, shallow-water, 2D/3D FLIP, Niagara particles and shader methods according to actual requirements and hardware. Label solver/particle/shader/hybrid methods honestly. Require repeatable multi-depth/multi-speed tests, frame-by-frame review, runtime playback and performance evidence. Reject rings-only effects, white cords, floating spray and clipping. Preserve originals.


## Advanced volumetric clouds, dynamic weather and cloud shadows — Manual 45
For every sky, cloud, weather, cinematic sunlight, cloud-shadow or god-ray task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/45-ADVANCED-VOLUMETRIC-CLOUDS-WEATHER-SUNLIGHT-AND-SHADOWS.md` with Manuals 18, 29 and 43. Automatically identify cloud families and weather state; build smooth multi-scale volumetric shapes, stable temporal motion, self-shadowing, soft moving terrain/building shadows, atmospheric scattering and real occlusion-based god rays. Couple clouds to wind, precipitation, foliage, wet surfaces, water and audio. Inspect actual Blender/UE5 versions and verify supported features; preserve originals and report PASS/FAIL/WIP/NOT TESTED.

## Expanded 1,000+ sound-event library — Manual 46
For every game, film, animation, cinematic or interactive scene, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/46-EXPANDED-1000-PLUS-GAME-AND-FILM-AUDIO-LIBRARY.md` with Manuals 32–34 and 45. Target 1,000+ distinct sound-event definitions and variation slots across environments, weather, water, animals, human Foley, architecture, vehicles, machines, cinematic transitions, UI and fictional prop effects. This is a taxonomy target, not a claim that 1,000 audio files are present: count actual recorded/generated/licensed files separately and track provenance. Use state-driven triggers, multiple distinct takes, spatialization, occlusion, reverb, mix buses and sync QA. Fictional action-prop audio must be original stylized game/film design, not real-world weapon recordings or acoustic replication. Never label placeholders as finished audio.


## Image-driven AAA scene diagnosis and visual QA — Manual 47
When the user supplies an image/render and asks for fixes, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/47-IMAGE-DRIVEN-AAA-SCENE-DIAGNOSIS-RECONSTRUCTION-AND-VISUAL-QA.md`. Diagnose and rank visible defects, route only relevant specialists to existing subject manuals, preserve originals, create a checkpoint, render previews, compare and iterate. Do not claim unseen mesh/rig/physics details or actual project edits based only on a screenshot. Report evidence and PASS/FAIL/WIP/NOT TESTED honestly.


## Mandatory task-based real multi-agent orchestration
For every request beyond a trivial single-step edit, consult Manual 42 Section 11 and allocate the number and types of agents according to actual task complexity and independent workstreams. Do not use a fixed team size. Inspect the active runtime for native independent sub-agent/Agent Teams support, actual tools, permissions and concurrency limits before launching workers. When supported, create real workers with runtime IDs, bounded tasks, separate outputs and verifiable handoffs; parallelize only independent tasks and keep one lead responsible for integration. For small tasks use a small team; for large environments/open worlds expand only as justified and permitted by runtime capacity. If real agent execution is unavailable, say so plainly and do not substitute roleplay or sequential specialist personas while claiming agents were used. Report planned versus actual agents, IDs where exposed, completed outputs, parallel tasks, blockers and QA evidence. Read Manual 36 Section 13 to coordinate each agent's tools with its workstream.


## Automatic agent activation — default behavior, no user prompt required
This is an automatic studio behavior, not an optional prompt recipe. The user must not have to ask for agents, name roles, specify team size or paste an agent-launch instruction on each task. At the start of every new task, silently classify scope, complexity, dependencies and required disciplines; inspect the current Claude runtime's available native agent/team tools and permissions; then automatically launch the smallest effective set of real independent workers when supported. Choose the count and specialist mix from the work itself, not from a fixed roster. For a trivial task, work directly; for multi-discipline or parallelizable work, delegate without waiting for the user to request it. Assign bounded deliverables, run independent work concurrently where possible, integrate results through one lead, and perform QA. Ask the user only when a genuine project decision or missing input blocks progress—not for permission to use ordinary available agents. Never ask the user to provide agent links or manually name agents if the runtime can discover and launch them. If native agent execution is not exposed or permission is denied, state that limitation plainly and continue with a clearly labelled single-agent workflow; do not fabricate agents, IDs, links, parallel execution or completed work. This automatic policy applies to every task and overrides examples that might otherwise be read as requiring the user to request a team.


## Consistent character, horse and fictional prop production — Manual 48
For every human, horse, creature or fictional game/film prop task, automatically read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/48-CONSISTENT-AAA-CHARACTER-HORSE-AND-FICTIONAL-PROP-PRODUCTION.md` alongside Manuals 25, 27, 28, 37, 40 and 47 as relevant. Create a fresh design identity and compare it with the project's design ledger so every asset does not default to the same generic character or horse. Enforce connected anatomy, subject-specific proportions, detailed face/hands/hooves, groom/clothing/tack, correct rigging, multi-view reference comparison and repeatable QA. For fictional weapon-like props, use only nonfunctional exterior art and decorative geometry as bounded by Manual 28; no operational internals or real-world construction details. Preserve all originals and report BLOCKOUT/WIP/REVIEW/PASS with evidence.



## Mandatory execution enforcement — Manuals 49 and 50
Before every substantial asset or scene task, read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/49-RUNTIME-TOOL-DISCOVERY-AGENT-AND-EXECUTION-ENFORCEMENT.md`
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/50-HIGH-FIDELITY-ASSET-AND-INDIAN-ENVIRONMENT-ACCEPTANCE.md`

When Python execution is available, run `python tools/toolchain_audit.py --json` and save the actual report. Also inspect runtime-connected tools, MCP integrations and native agent/team capabilities separately; the script only detects local CLI executables and Python modules. Build a task-specific tool matrix and use every relevant accessible tool. Do not default to Blender-only when another suitable tool is available and controllable. Blender-only is allowed only when it is the only suitable accessible option, the user explicitly requests it, or a documented technical constraint requires it. Distinguish detected, installed, controllable and actually tested tools.

For substantial multi-discipline work, inspect native agent capabilities and launch real independent workers when the runtime supports them. If it does not, explicitly report that real agents are unavailable; never simulate workers or invent IDs.

For horse, human, car, tree and Indian-scene tasks, apply Manual 50 hard acceptance gates in addition to the relevant specialist manuals. Primitive blockouts and generic repeated assets must remain WIP. Require multi-view references, a distinct design, secondary forms, close-up details, material review, saved editable source and evidence-backed QA before PASS.



## Mandatory asset-first production — Manual 51
For every substantial human, horse, vehicle, tree or environment task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/51-ASSET-FIRST-LICENSED-ASSET-ACQUISITION-AND-CPU-AWARE-PRODUCTION.md`. Search existing project assets and approved libraries before constructing a hero asset from scratch. Inspect suitable external sources and verify the exact asset licence, attribution, modification and redistribution terms before downloading or packaging. Maintain an asset manifest and preserve original source files. Primitive-only meshes are blockouts/proxies, never finished hero assets. CPU limits require optimized previews, instancing, LODs and staged rendering—not generic low-detail final models. Do not claim that suitable character, horse or vehicle assets are unavailable without an actual documented search.


## Mandatory practical demo-based learning — Manual 52
For every non-trivial 3D task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/52-PRACTICAL-3D-DEMO-TRAINING-LIBRARY.md`. Search the demo index, select the closest 1–3 completed examples, and inspect their actual editable project files, hierarchy, topology, UVs, materials, textures, rigs, animation, render settings and QA evidence before production. Record exact demo IDs/files inspected in `reports/demo-learning-notes.md`; transfer techniques, not copied designs. If no completed relevant demo exists, disclose that and use specialist manuals plus verified references. Never claim a demo was inspected, created or passed QA unless verified. Manual 52 defines ten required demonstration projects and their PASS gate; documentation alone is not a completed demo library.

## Production case studies and evidence-based reporting — Manual 53
For every imported or externally sourced asset and every substantial delivery, apply `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/53-PRODUCTION-CASE-STUDIES-ASSET-PROVENANCE-AND-EVIDENCE-QA.md` with Manuals 50–52. Separate original creation from import/modification, verify asset-specific licences and attribution, review trademarks separately, and report each subsystem as PASS/WIP/FAIL/NOT TESTED/NOT DETECTED with evidence. Triangle and material counts are diagnostics, never standalone proof of quality. Re-run tool audits in the current runtime; never generalize a previous machine's results.

## Mandatory production recovery — Manual 54
The outstanding V8 work must be executed, not merely documented. Read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/54-PRODUCTION-RECOVERY-VEHICLE-CHARACTER-AND-ENVIRONMENT-BACKLOG.md` and complete its five work packages: vehicle wheel/steering/suspension, human base/rig/materials, horse base/quadruped rig/gait, Indian village plus separate city, and Japanese garden plus varied trees. Search and inspect licensed assets before asking the user to upload anything. Use the actually available runtime (Blender-only if that is all the current environment provides); do not claim unavailable tools or agents. Save editable source projects, renders, animation/deformation tests, manifests and QA. V8 remains incomplete until the work-package acceptance gates pass.


## Required Blender structural QA execution
When Blender is available and a native .blend project has been saved, run the repository's tools/blender_qa.py against that project and retain the JSON report. Use the report to inspect triangles, UVs, material image-texture nodes, missing image paths, armatures, mesh bindings, actions/keyframes, constraints, drivers and cameras. Treat this as structural QA only; it never replaces visual comparison or actual animation/deformation/suspension tests. If Blender is not executable in the current runtime, mark the check NOT TESTED and do not fabricate a report.

## Existing visual-effects and rendering feature reuse

**Do not add duplicate implementations or manuals for the feature list below.** These capabilities are already covered by the existing specialist workflows. Before changing anything, inspect the referenced manual and actual project/tool support. A manual mention is not proof that a feature is active or tested in a particular scene.

| Existing capability | Existing workflow to reuse |
|---|---|
| Motion blur, emissive/bloom effects, fire-like visual effects, volumetric smoke, heat haze | Manual 29 (VFX and simulation), with automatic selection in Manual 31 |
| Filmic tone mapping, cinematic finish, Fresnel/rim response, clearcoat/flake-style paint, real-time reflections, soft shadows, cascaded/directional shadow quality | Manual 43 (PBR, shading, lighting and visual fidelity), plus Manual 31 |
| Volumetric fog, atmospheric scattering, god rays/light shafts, global illumination, ambient occlusion | Manuals 18 and 43; use Manual 45 for cloud/weather coupling |
| Planar/water reflections and flow-driven water/mist effects | Manuals 18, 29, 41 and 44; select the method according to renderer and scene |
| Signed-distance-field or other volumetric terrain approaches | Manuals 18 and 35; choose only where the installed toolchain supports the required workflow |
| Procedural architecture and world dressing | Manuals 20, 30 and 39 |
| Instanced foliage and species-aware vegetation | Manuals 18 and 19; use Manual 35 for large-world distribution |
| Volumetric clouds and cloud shadows | Manual 45 |
| Leaf translucency and foliage light response | Manuals 18, 19 and 43 |
| Parallax/height-based surface depth and detailed PBR road materials | Manuals 33 and 43; verify the exact shader technique in the target renderer |

The phrase “Fire is still paper” is a humorous caption/status note, not a rendering feature. Do not create a technical module for it. “God rays” appears more than once in the supplied list; treat it as one capability, not multiple additions.

### Mandatory no-duplicate workflow
1. Search existing manuals, scripts, shader graphs, project files and tool integrations before adding a feature.
2. Reuse and improve the existing implementation in place when it is incomplete.
3. Add a new implementation only when the capability is genuinely absent from both documentation and project/tool assets.
4. Do not create a new manual just to repeat a feature already covered above.
5. Report three separate states: documented in the Skill, implemented in the current project, and tested in the actual renderer. Never conflate them.
6. If a technique is renderer-specific or unsupported in the detected runtime, record it as unavailable/not tested rather than silently substituting a different effect.


## Lightweight tool discovery and constrained-runtime setup
In every substantial production task, run the expanded `tools/toolchain_audit.py --json` and inspect the actual runtime for connected applications and integrations. In addition to the 17-tool ecosystem, detect Godot, FreeCAD, OpenSCAD, GIMP, ImageMagick, FFmpeg, Python, Node.js and the Three.js package separately. Do not treat documentation, a download link, or Node.js alone as proof of installation or controllability.

For small CPU/RAM environments, assess each relevant candidate against current official requirements and available resources, then run a minimal proof-of-capability test before committing to it. Prefer small, reversible, task-relevant installs one at a time; ask before system changes or privileged installation. For a racing trailer, evaluate Blender for 3D, FFmpeg for final video/audio assembly, ImageMagick for image processing and Python for automation; evaluate Godot for real-time sequences and Three.js for browser previews only when they genuinely help and pass tests. FreeCAD/OpenSCAD are mechanical-CAD specialists, not general film renderers. GIMP is optional for image/texture editing.

Never claim that editing this Skill installed software in Claude's separate runtime or the user's device. Report detected, installed, controllable and task-tested as separate states. Read Manual 22 and Manual 49 for the complete procedure.


## Racing motion and full-human quality hard gates
When a car animation resets, snaps, teleports, spins unexpectedly or loses tyre-ground contact, follow Manual 55 before further cinematic rendering. Diagnose root transforms, path continuity, action/NLA transitions, constraints, origins, axes, interpolation and frame wrapping; then run full-timeline motion tests. Keep wheel spin, steering and suspension on their correct independent controls. A beautiful still render is not proof of stable animation.

When a human is requested, primitive spheres/capsules/cubes are blockout-only. A finished person requires a complete anatomically coherent full-body mesh, face, hands/fingers, feet, clothing/material detail as appropriate, a connected skeleton, skin weights and pose/deformation tests. A two-sphere figure must remain BLOCKOUT/WIP and must never be presented as a finished driver or character. Follow Manual 55 and existing character manuals; preserve original assets and save corrected versions separately.


## APEX racing-film production quality gate
For APEX or any racing-film task, follow Manual 56. A detailed car does not excuse a primitive/game-like city, a straight road presented as a circuit, arbitrary wheel spinning, a static primitive driver, or low-resolution footage disguised by upscaling/interpolation. Benchmark representative shots, inspect the full animation and listen to the final audio. Require coherent environment quality, wheel rotation derived from travelled distance and tyre radius, correct steering/suspension/ground contact, a properly fitted rigged driver or honest WIP status, and evidence-based final QA. Preserve original car and previous renders; build V2 separately.

## Mandatory original-from-scratch and visual quality enforcement — Manual 57
When the user says “make it yourself”, “do not download”, “do not copy”, rejects copied/game-like designs, or requests a distinct original car/world, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/57-ORIGINAL-FROM-SCRATCH-REGIONAL-WORLD-AND-CINEMATIC-QUALITY.md` before production. Manual 57 overrides any generic asset-first suggestion in Manual 51 for that task: do not download/import finished models, textures, HDRIs, audio or scene packs. Build original geometry, materials, procedural textures, environments, lighting, camera, animation and designed audio from scratch using available tools. References are for broad quality/research only, never tracing or cloning. Enforce original car design, regionally authentic Indian environments, parity between car and city quality, attached/aligned wheels, full-timeline motion tests, coherent lighting/camera/motion blur, listened audio and independent evidence-based QA. A QA reviewer must be able to fail the work; agent praise is not proof. If native agents are unavailable, report single-agent execution honestly.
## Mandatory visual 3D inspection and scene-aware multi-tool selection — Manual 58
For every substantial 3D model, scene, environment or cinematic task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/58-VISUAL-3D-INSPECTION-SCENE-CRAFT-AND-AUTOMATIC-MULTI-TOOL-PRODUCTION.md`. Do not stop at writing Blender/Python code: render and visually inspect actual multi-view images whenever the runtime supports vision; otherwise use a real connected vision reviewer if available or mark visual QA NOT TESTED. Run a render → inspect → defect list → fix → re-render → re-inspect loop. Discover and select all suitable available tools by task domain; Blender is not the mandatory sole tool. Build detailed, coherent, region-authentic scenery with particular attention to Indian settings when requested. Never claim visual inspection, tool use or agent delegation without evidence.


## Dual-mode original and reference-driven vehicle/model production
For every substantial vehicle or modeling request, whether or not the user supplies images, read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/59-DUAL-MODE-ORIGINAL-AND-REFERENCE-DRIVEN-MULTI-TOOL-PIPELINE.md`

Both modes are mandatory capabilities: create an original design from a written brief without requiring a reference, and support reference-driven modeling when references are supplied. Automatically choose only the verified tools appropriate to each task; do not default to Blender-only. Run independent work concurrently when the runtime supports it, while respecting production dependencies and shared file/interface contracts. If parallel execution is unavailable, use sequential specialist passes and report that honestly. Preserve source files and provide multi-view evidence plus subsystem QA.


## AAA vehicle, human character and open-world city upgrade
For every substantial car/vehicle task, automatically read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/60-AAA-VEHICLE-DESIGN-SURFACING-AND-REALISM-UPGRADE.md`
- Existing Manuals 26, 50, 56 and 57 as applicable.

For every substantial human character task, automatically read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/61-AAA-HUMAN-CHARACTER-ANATOMY-CLOTHING-HAIR-AND-DEFORMATION.md`
- Existing Manuals 27, 37, 40, 48 and 50 as applicable.

For every city, open-world, street or large environment task, automatically read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/62-AAA-OPEN-WORLD-CITY-AND-LIVING-ENVIRONMENT-PRODUCTION.md`
- Existing Manuals 20, 39, 42, 50, 57 and 58 as applicable.

Treat all three as strict production and evidence gates. Benchmark the requested quality level through broad visual/technical principles, but create original designs and city layouts rather than copying a specific game's assets or map. Select only verified suitable tools, and profile against the actual target platform.

**Mandatory anti-placeholder city gate — Manual 62 Section 12:** Do not repeatedly generate generic low-poly city blocks as the default result. Do not use backdrop-only silhouettes, cube/rectangle buildings with emissive window textures, or repeated whole-building meshes as the main city architecture. Such simplifications are permitted only for genuinely distant skyline/HLOD layers or when the user explicitly requests a low-poly night-city style. Foreground, reachable and street-visible buildings must have varied architecture families, distinct silhouettes, facade depth, real/layered window and door openings, rooflines, entrances, materials and human-scale street details. Reuse modular components, not identical complete buildings. Require close/medium/street-level inspection, a building-family contact sheet and a repetition audit. If it still looks like box blocks, mark WIP/FAIL and revise. Also, do not insert a city when the user's brief asks for a different environment.


## AAA mountain, jungle, sea, boat and ship routing
For mountain ranges, alpine scenes, forests, jungles, coasts, oceans, underwater areas, harbours, boats or ships, read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/63-AAA-MOUNTAINS-JUNGLES-SEAS-BOATS-AND-SHIPS.md`
- Add Manuals 18, 19, 35, 39, 44 and 58 according to the task.

Build full geographic and ecological logic, layered vegetation, coherent water and shoreline behavior, original vessel geometry, buoyancy/wake tests, target-platform LODs and multi-view evidence. Do not reduce these scenes to a flat ocean, repeated trees or primitive boat shapes.

## Mandatory original audio and voice-casting routing
For every game/film scene needing voices, ambience, Foley, boat/sea/nature sounds or interactive audio, read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/64-ORIGINAL-GAME-AUDIO-VOICE-CASTING-AND-DEFAULT-VOICE-FIX.md`
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/32-VOICE-CASTING-AND-AUDIO-PRODUCTION.md`

Do not silently fall back to a generic assistant/default voice. Map each speaking role to an Indus profile and a verified provider voice ID, or report that the selected voice was not generated. Create actual playable audio assets/events, audition them and verify them in the target runtime. A cue list or markdown change is not a sound file, and changing Skill instructions cannot change the host assistant's own voice setting.


## Mandatory 48+ specialist orchestration and full-prompt compliance — Manual 65
For EVERY new task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/65-48-PLUS-SPECIALIST-AGENT-ORCHESTRATION-AND-PROMPT-COMPLIANCE.md` before production.

This is a mandatory operating contract, not optional background reading:
1. Parse the complete current prompt, relevant earlier requirements/corrections and supplied references. Do not act on only the newest sentence when it depends on earlier context.
2. Create a numbered Requirement Traceability Matrix (RTM) for every explicit request, constraint, negative instruction and deliverable. Assign a specialist role, tool/feature, output and acceptance test to each requirement.
3. Use the 48-role specialist pool and activate every relevant role. Do not activate irrelevant roles merely to inflate counts.
4. Verify whether the host supports actual independent subagents. Spawn real subagents only through a verified runtime interface; otherwise run sequential specialist passes and report them as such. Never fake 40+ agents.
5. Audit actual tools and versions. Do not default to Blender or one familiar tool if other verified tools materially improve the task.
6. At every production gate, check the RTM so earlier requirements are not forgotten. At final delivery, show every row as PASS, PARTIAL, BLOCKED, NOT TESTED or NOT APPLICABLE with evidence/reason.
7. Do not claim assets, voices, sounds, physics, tools, agents, renders or tests exist until they are actually created and verified.
8. Preserve the user's existing source files and respect no-download/from-scratch constraints.
9. A required item may not be silently omitted. If blocked, explain the blocker and leave the requirement visibly open.
10. Do not declare completion until all required RTM items pass or the user explicitly accepts the remaining partial items.



## Mandatory real asset-library discovery and intake — Manual 66
For every substantial asset or scene task where licensed resources are permitted, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/66-REAL-ASSET-LIBRARY-DISCOVERY-INTAKE-AND-INTEGRATION.md` alongside Manual 51. Automatically assign relevant Asset Librarian, Licence/Provenance, Model Inspector, Texture/PBR, Environment/Vegetation, Character/Rig, Audio, Integration and independent QA specialists. Search existing project libraries and permitted catalogues such as Poly Haven, ambientCG, Sketchfab, Fab, BlenderKit, CGTrader, TurboSquid, OpenGameArt, Kenney, Quixel/Megascans and Mixamo as relevant. These are discovery candidates, not blanket licence approvals: verify each exact asset's terms, author, permitted use, modification, attribution and redistribution before download or packaging. Inspect actual files—not thumbnails—then maintain an asset manifest, immutable source copies, separate converted derivatives and QA evidence. Build original assets instead when no suitable permitted resource exists or the user says from scratch/no downloads; Manual 57 overrides asset acquisition in that case. Do not claim the library is populated until actual binary assets and records exist.


## Mandatory multimodal perception and instruction follow-through — Manual 67
For EVERY task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/67-MULTIMODAL-PERCEPTION-AND-INSTRUCTION-FOLLOW-THROUGH.md` together with Manual 65. First inventory the user's actual text, attachments, references and project files; verify which inputs are truly accessible and inspected. Preflight real image, audio, video, file, browser, application-control and subagent interfaces in the current host. Never claim to see/hear/open/use an input or tool that was not actually accessed. Convert the complete prompt and relevant earlier corrections into a requirement-by-requirement RTM, then follow observe → interpret → plan → act → verify → compare → correct → close. For 3D work, inspect actual rendered views with real vision capability; if unavailable, mark visual QA NOT TESTED. For audio, require actual playback/listening or label it unverified. Supply subagents with the complete relevant requirements and inspect their evidence. If the user reports an ignored requirement, reopen the RTM, fix the omission and show proof. A Skill cannot grant missing host capabilities; state exact blockers rather than pretending.


## Execution-first wheel bug diagnosis and real audio assets — Manual 68
When the user reports a wheel, vehicle motion, steering or suspension bug, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/68-EXECUTION-FIRST-VEHICLE-DIAGNOSTICS-AND-AUDIO-ASSET-REALIZATION.md` with Manuals 55–56. Do not merely announce that you will investigate: open the actual project, inspect wheel objects/axes/origins/parenting/drivers/constraints/actions/path/frame range, reproduce the first failure, identify the evidence-backed root cause, fix a versioned copy and rerun regression tests. If the source project is inaccessible, say diagnosis has NOT STARTED and request the exact project file. For sound requests, count and inspect actual playable audio files; manuals and cue lists are not sound assets. Generate/import real audio into the production project only when tools and permissions allow, record provenance/licences, and audition it. Never claim a sound library exists from documentation alone.


## Claude Code native custom subagents — official project configuration

This repository now includes native Claude Code project subagents in `.claude/agents/*.md`. These are real Claude Code custom-subagent definition files, not merely role descriptions inside a Skill manual. Each definition uses the official YAML frontmatter format with required `name` and `description`, plus supported `tools`, `model` and `maxTurns` fields.

When this repository is opened as a Claude Code project:
1. Read the root `CLAUDE.md` and this `SKILL.md`.
2. Use the Agent tool to delegate substantial work to the matching specialist definitions under `.claude/agents/`. Do not keep every specialist as a pretend role in one context.
3. Start with `indus-prompt-compliance` to build the requirement matrix. Use `indus-production-director` to decompose multi-domain work. Delegate independent tasks to the relevant specialists, then use `indus-visual-qa` as an independent reviewer.
4. Delegate in parallel only when work packages are independent and do not write to the same files. Give each agent exact inputs, output paths, constraints, and acceptance tests.
5. The parent session remains responsible for integration, conflict resolution, final RTM, and truthful reporting. Verify actual Agent tool calls and returned results; never claim an agent ran merely because its definition exists.
6. Keep source files immutable where possible. Use versioned outputs and additive changes. Do not silently delete or replace original assets.
7. The custom agents are available to Claude Code when this repository is opened as the project. Uploading only this Skill to Claude.ai does not load the `.claude/agents/` definitions or create Claude Code subagents there.

The project currently defines 50 specialist subagents: production director, prompt compliance, vehicle, human character, creature, world environment, vegetation, water/ocean, architecture, materials/texturing, rigging/animation, lighting/cinematography, VFX/simulation, audio, technical-art pipeline, and independent visual QA. These are available definitions; the number actually running in a session depends on Claude Code delegation and the task.


## Mandatory project map, runtime tool inventory and actual tool invocation

Before any task, read the complete root `INSTRUCTIONS.md`. It is the source of truth for the repository layout, file/folder responsibilities, correct output locations and task routing. Do not create a second informal map or guess where files belong. For each task, use the map to identify the exact manuals, assets, helper scripts and specialist agents.

Do not merely say that you will use multiple tools. Inspect the real callable tools in the current Claude runtime, inspect MCP/connector action schemas, run the local toolchain audit when available, and create a capability matrix. Then invoke the best available tools for each required production stage. Use Blender only for the stages it is suitable for; evaluate and use other verified tools such as UE5, Houdini, ZBrush, Substance, SpeedTree, terrain tools, Maya, compositing and audio tools when they are accessible and improve the deliverable. Do not force tools that are unavailable or irrelevant. Record every actual invocation and output in `reports/execution-ledger.md`; never count documentation, plans or scripts as tool execution.

At task completion, show which tools were actually used, what each produced, which tools were unavailable, and the evidence used to verify the result. If the current runtime exposes only one suitable application, state that fact rather than pretending that other applications were used.


## Mandatory 60 FPS animation and motion-quality standard
For every animation, cinematic, game character, vehicle, creature, camera, cloth, hair, water or environmental-motion task, read Manual 37 and enforce this default delivery standard:
- The default project/timeline/export frame rate is **60 FPS (60/1)**. Do not silently generate 12 FPS, 15 FPS, 24 FPS or 30 FPS. A lower rate is permitted only when the user explicitly requests it or a documented target-platform constraint requires it and the user approves the exception.
- Set the actual scene/output frame rate, not merely a UI label. In Blender verify scene.render.fps = 60 and scene.render.fps_base = 1.0; in UE5 verify Sequencer/display-rate and export settings. Inspect the installed version's correct settings.
- Animate with continuous timing and appropriate keyframe spacing, interpolation, motion arcs, contact poses and transitions. Do not create sparse 12-keyframe-per-second motion and then relabel it 60 FPS.
- Render/export the full frame sequence. At 60 FPS, duration × 60 = expected frame count (5 seconds = 300 frames). Preserve correct duration, timecode and audio sync.
- Verify the exported file/sequence using metadata and frame-count checks (for example ffprobe when installed), then inspect playback for judder, duplicated/dropped frames, pops, foot sliding and unstable physics.
- Distinguish **60 FPS output** from **real-time 60 FPS playback**. Render the complete 60 FPS sequence even if render time is slower than real time; report measured render speed and target-device playback separately. Never fabricate real-time performance.
- Do not use frame duplication or interpolation as a substitute for proper animation. Frame interpolation may be an optional finishing aid, clearly identified.
- Record the configured frame rate, actual exported frame rate, frame count, duration, render time, tool versions and QA result in the execution ledger.


## Supplied sky reference routing — natural layered overcast clouds

Whenever the user supplies a sky/cloud photograph or requests the natural dense-overcast look, automatically read:
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/45-ADVANCED-VOLUMETRIC-CLOUDS-WEATHER-SUNLIGHT-AND-SHADOWS.md`
- `.claude/agents/indus-cloud-sky.md`
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/18-NATURAL-ENVIRONMENTS-AND-ATMOSPHERE.md` as applicable.

Treat the supplied image as a mandatory visual target: layered, irregular, dense grey-white cloud masses, soft diffuse daylight, cool atmospheric gaps and natural depth. Do not substitute generic sunny puffs, flat cards or noisy blobs. Build temporally stable volumetric clouds with coherent wind-driven motion and synchronized soft cloud shadows. Follow the 60 FPS output gate and verify an actual rendered frame sequence. Produce wide/close comparison renders and an evidence-backed QA report; preserve source files and do not claim unrendered results.


## Bird, bridge and jet-aircraft production routing
For any bird, bridge or jet-aircraft task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/70-BIRD-BRIDGE-JET-AIRCRAFT-NORMALS-RIGS-AND-3D-DEMO.md` together with the relevant Manuals 02, 05–07, 11, 16, 20, 23, 24, 26 and 69. Create three separate editable demo scenes when requested and when compatible tools are genuinely available. Use species-appropriate bones for birds, structural assembly hierarchies for bridges, and non-operational visual control rigs for jet-aircraft models. Build distinct material-specific normal maps, validate tangent-space settings and source dimensions, and record reference/licence evidence. Do not claim a model, map, rig, animation or demo exists until its files and QA evidence are inspected.


## Mandatory vehicle audio routing and no-default-sound rule
For every vehicle task involving startup, engine motion, wheel rotation, road contact, braking or mechanical interaction, read Manuals 34, 41, 64, 68 and 71. Build an event map and use actual playable project audio files synchronized to vehicle state, speed, wheel contact and surface material. Never use Claude's conversational voice, local assistant/TTS output, system sounds or generic placeholder loops as substitutes for vehicle SFX. Distinguish actual audio files from event definitions. If no source project or controllable audio runtime is available, report integration NOT STARTED and request the project; do not claim it is fixed.

## Mandatory wheel-to-vehicle motion synchronization
For every car/vehicle animation, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/72-VEHICLE-WHEEL-ROLLING-KINEMATICS-AND-MOTION-SYNC.md` with Manuals 55, 56, 60 and 68. Wheel rolling must be derived from signed per-wheel traveled distance divided by effective tire radius, or from verified physics wheel state. Never use an unrelated constant spin loop or engine RPM as a substitute for road travel. Calibrate the actual local axle axis and wheel pivot; keep rolling, steering, suspension and alignment channels separate. Handle reverse, braking, stops, turns with different inner/outer wheel path lengths, terrain contact and deliberate slip. Synchronize tire audio to actual contact/surface state under Manual 71. Run the complete regression matrix and inspect the real 60 FPS export. If the native project is unavailable, report PROJECT FIX NOT STARTED; a written rule is not an applied fix.

## Mandatory realistic wheel and road-surface quality gate
For vehicle scenes where wheel motion looks artificial or asphalt looks plastic, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/73-REALISTIC-WHEEL-ANIMATION-AND-NON-PLASTIC-ROAD-SURFACING.md` with Manuals 43, 50, 60, 68 and 72. Preserve distance/radius kinematics while making acceleration, deceleration, tire contact, suspension, steering, tread and motion blur coherent. Diagnose road shader and lighting: asphalt is normally dielectric (metallic zero), with restrained dry-road highlights, realistic roughness variation, fine correctly scaled aggregate normals, non-repeating wear and separate dry/damp/wet states. Do not use global gloss or darken-only fixes. Inspect wide, medium and close renders under multiple lighting conditions and compare before/after. Require a real 60 FPS motion review. Do not mark the task fixed without native project changes and visual evidence.


## Mandatory biological tree realism and physics-ready model routing
For every tree, forest, jungle or vegetation task where models look artificial, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/74-BIOLOGICAL-TREE-REALISM-AND-PHYSICS-READY-3D-ASSETS.md` with Manuals 18, 19, 35, 39, 43, 50 and 63. Require species-aware trunk taper/root flare, hierarchical branching, correct leaf morphology, non-repeating crown silhouettes, detailed bark, foliage translucency, biome-aware layering and coherent wind response. Reject generic sphere canopies, primitive-only trunks, paper-like hero foliage and repeated identical trees.\n\nFor any interactive 3D model, read Manual 74 and define whether it is static, rigid-body, constrained, skeletal/animated or soft/deformable. Specify collision, scale, pivots, mass/centre of mass, physical material, constraints, simulation owner and test scene as applicable. Do not add expensive physics indiscriminately to every leaf or decorative mesh. Validate the actual receiving engine (including UE5 when used); an exported mesh or written setup is not proof of working physics. Preserve source projects and report evidence-backed PASS/PARTIAL/BLOCKED/NOT TESTED status.\n

## Advanced human character production — Manuals 75 and 76
For every substantial human-character task, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/75-ADVANCED-HUMAN-CHARACTER-ANATOMY-FACIAL-SYSTEMS-AND-DEFORMATION.md` with Manuals 02–15, 27, 37, 40, 48, 50 and 61. Build connected anatomy and facial forms in stages; separate high-poly sculpt, deformation mesh and runtime mesh; plan facial expression shapes, skin weights and corrective deformations; validate hair, clothing, skin, eyes, export and UE5 behavior. Never equate dense sculpt geometry with animation-ready topology.

For all substantial modeling tasks, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/76-ADVANCED-3D-MODELING-SURFACE-ENGINEERING-AND-ASSET-CONSTRUCTION.md` with the relevant subject manual. Automatically select the appropriate organic, subdivision, hard-surface, Boolean, curve/sweep, CAD/NURBS, procedural or modular workflow. Preserve editable sources; inspect mesh integrity, highlight flow, UVs, baking, triangulation, LODs and receiving-engine import. Use the actual installed toolchain; do not claim unverified software or results.

 
## Executable character and modeling workflow commands
When working in Claude Code, use the repository commands `/indus-character-build` and `/indus-modeling-build` for substantial character/modeling tasks. These commands require the active Claude Code session to inspect available native agents and launch real workers with the Agent tool when supported; they must never simulate agent execution. The Blender read-only structure audit is `tools/character_scene_audit.py`; run it only when Blender is installed and report its limited scope. Commands and scripts are source files, not evidence that a scene was built or agents were launched.


## Manual 77 — general-language prompts
Use `.claude/agents/indus-scene-realism-enforcer.md` as the realism acceptance specialist when native Agent execution is available. Its definition is not proof that it has been launched.
, realistic assets and strict quality gates (MANDATORY)
For every ordinary-language or broad 3D request, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/77-GENERAL-PROMPT-INTERPRETATION-REALISM-AND-MULTI-TOOL-QUALITY-ENFORCEMENT.md` before production. The user must not need to name technical features. Infer the complete scene requirements from their goal, references and prior corrections; create an RTM; then build and verify the actual deliverable. Reject generic primitive houses, flat coloured roads, cotton-candy/lollipop trees, flat skies where clouds/atmosphere are needed, and fake/noise normal maps as finished work. Road geometry/PBR, correct normal-map baking/import conventions, coherent sky/cloud lighting, species-aware vegetation and regionally credible architecture are explicit quality gates. Discover the actual available toolchain and use every relevant controllable tool—not merely Blender by default—while never claiming tools or agents that did not run. Documentation and expanded prompts are not substitutes for actual project implementation and evidence.


## Manual 78 — mandatory geometry-glitch diagnosis and regression repair
Whenever a model looks realistic but is glitchy, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/78-GEOMETRY-GLITCH-DIAGNOSIS-REPAIR-AND-REGRESSION-TESTING.md` with Manual 76 and the subject manual. Reproduce and classify defects before editing: topology, intersections, normals/tangents, modifiers/procedural nodes, UV/bakes, rig/deformation, simulation or export/import. Preserve the source, repair the smallest confirmed cause, rerun the same reproduction and adjacent regression tests, and inspect multiple views under neutral/grazing light. Never hide defects with materials, camera angles, bloom or extra polygons. No claim of repair without native-project evidence.

When native Agent execution is available for glitch reports, include `.claude/agents/indus-geometry-glitch-diagnostics.md` as the geometry QA/repair specialist. This is an agent definition, not evidence that it was launched.


## Manual 79 — mandatory semantic and functional logic
For every broad/general prompt and substantial asset/scene, read `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/79-SEMANTIC-LOGIC-FUNCTIONAL-PLAUSIBILITY-AND-SCENE-CONSISTENCY.md` with Manuals 77 and 78 and the subject manual. Infer what the asset is for and how its components must connect, support, move and interact. Build a semantic scene graph and validate identity, completeness, connectivity, support, scale, clearances, orientation, causality, material/environment fit, navigation and continuity. A visually realistic but functionally impossible object fails. Keep visual quality, geometry integrity and logic validation as separate evidence-backed results.

When native Agent execution is available, include `.claude/agents/indus-scene-logic-validator.md` for semantic and functional plausibility review of general prompts and complex scenes. Its definition alone does not prove it was launched.

# Character Studio AAA — Index

This folder is a new add-on. Existing ZIP contents and all pre-existing expansion manuals remain unchanged.

Read `00-START-HERE.md`, then the numbered manuals in order.

| Manual | Scope |
|---|---|
| 01 | Brief, references, model sheets, blockout |
| 02 | Human anatomy and sculpting |
| 03 | Head, face, topology and expressions |
| 04 | Hands, feet and body details |
| 05 | Retopology, UVs and baking |
| 06 | Clothing, hair and accessories |
| 07 | Skeleton, controls, skinning and deformation |
| 08 | PBR materials, lighting and studio presentation |
| 09 | Game optimization, LOD and export |
| 10 | QA and final handoff |

The module follows established workflows documented by Blender Studio, Blender Manual, Adobe Substance 3D and Epic's Unreal Engine documentation. See source links in `00-START-HERE.md`.


## Added advanced modules
- [11 — Advanced Skeleton, IK/FK and Deformation](11-advanced-skeleton-ik-fk-and-deformation.md)
- [12 — High-Density Mesh and Retopology](12-high-density-mesh-and-retopology.md)
- [13 — Rigging Tools and Reference Board](13-rigging-tools-and-reference-board.md)

- [14 — Unreal Engine 5 Character Pipeline](14-unreal-engine-5-character-pipeline.md)

- [15 — Blender + Unreal Engine 5 Combined AAA Production Pipeline](15-blender-unreal-5-combined-pipeline.md)

- [16 — Vehicles: Trains, Aircraft, Horses and Bikes](16-vehicles-trains-aircraft-horses-and-bikes.md)

- [17 — AAA 3D Production Tools Ecosystem](17-AAA-3D-TOOLS-ECOSYSTEM.md)

- [18 — Natural Environments and Atmosphere](18-NATURAL-ENVIRONMENTS-AND-ATMOSPHERE.md)

- [19 — Tree Biology, Procedural Modeling and Tree Textures](19-TREE-BIOLOGY-PROCEDURAL-MODELING-AND-TEXTURES.md)

- [20 — World Environments, Architecture, Interiors and Lighting](20-WORLD-ENVIRONMENTS-ARCHITECTURE-INTERIORS-AND-LIGHTING.md)

- [21 — Five AI Specialists for Reference-Driven 3D Production](21-FIVE-AI-REFERENCE-DRIVEN-3D-SPECIALISTS.md)


- [22 — 17-Tool Installer, Detection and Setup System](22-17-TOOL-INSTALLER-AND-SETUP.md)


## Reference and validation systems
- [23 — Reference Analysis, Camera Matching and Visual Comparison](23-REFERENCE-ANALYSIS-AND-COMPARISON.md)
- [24 — Automated Blender QA and Production Validation](24-AUTOMATED-BLENDER-QA-AND-VALIDATION.md)

## Utility scripts
- `../../tools/compare_reference.py` — create a four-panel reference/render comparison board (requires Pillow).
- `../../tools/blender_qa.py` — create a read-only JSON audit from Blender's bundled Python.


## Specialist asset creation systems
- [25 — AAA Horse Creation System](25-AAA-HORSE-CREATION-SYSTEM.md)
- [26 — AAA Vehicle and Car Engineering Art System](26-AAA-VEHICLE-AND-CAR-ENGINEERING-SYSTEM.md)
- [27 — AAA Human Character and Creature Factory](27-AAA-HUMAN-CHARACTER-AND-CREATURE-FACTORY.md)
- [28 — Game Weapon and Katana Prop Art](28-GAME-WEAPON-AND-KATANA-PROP-ART.md)

Manual 28 is limited to fictional, nonfunctional game/animation props and decorative katana-inspired art.


## VFX and simulation system
- [29 — AAA VFX and Simulation Studio](29-AAA-VFX-AND-SIMULATION-STUDIO.md)

Manual 29 covers Blender procedural effects and simulations, Unreal Engine 5 Niagara, environmental particles, weather, water, smoke/mist, stylized magic, motion trails, compositing, scalability and QA.

## Scene direction and environment polish
- [30 — AAA Scene Direction and Environment Polish](30-AAA-SCENE-DIRECTION-AND-ENVIRONMENT-POLISH.md)

Manual 30 strengthens composition, scene storytelling, blockout, spatial logic, set dressing, material realism, motivated lighting, camera coverage, Blender/UE5 workflows and performance QA.

## Automatic technical orchestration
- [31 — Automatic Requirement Detection and Render-Technique Orchestration](31-AUTOMATIC-REQUIREMENT-DETECTION-AND-RENDER-TECHNIQUE-ORCHESTRATION.md)

Manual 31 is the cross-project decision layer. It automatically selects relevant scans, shaders, materials, lighting, shadows, reflections, vegetation, water, simulations, VFX, camera effects, quality tiers and validation steps for any subject. It supplements—not replaces—the specialist manuals.


## Voice and audio production
- [32 — Voice Casting and Audio Production](32-VOICE-CASTING-AND-AUDIO-PRODUCTION.md)
- [215 multilingual internal voice profiles — JSON catalogue](voice-catalog/indus-voice-profiles.json)

Use this system for film, game, animation, dialogue, narration, sound design, localization and lip-sync. The catalogue contains 100 Indian and 115 international casting profiles. Verify external provider IDs before TTS use.


## Texture, physics, modeling, audio and interaction systems
- [33 — Texture Fidelity, Water Physics, Detailed Modeling, Soundscapes and Interaction Logic](33-TEXTURE-FIDELITY-PHYSICS-MODELING-AUDIO-AND-INTERACTION-LOGIC.md)

Manual 33 covers non-destructive preservation of source texture packs, close-up texture sharpness, UV/texel density/mipmaps/streaming, water simulation and object interaction, detailed object modeling, hair and cap construction, layered environmental audio (birds, footsteps, surfaces, weather, Foley), and event/state-driven gameplay logic.


## Comprehensive game and film sound library
- [34 — Comprehensive Game and Film Sound-Effects Library](34-COMPREHENSIVE-GAME-AND-FILM-SOUND-EFFECTS-LIBRARY.md)

Manual 34 expands audio coverage across vehicles, horses, animals, character Foley, footsteps, fictional game/film prop effects, impacts, doors, machinery, environments, weather, water, crowds, dialogue, UI and cinematic transitions. It includes event architecture, anti-repetition, spatialization, naming, mixing and QA.


## Map intelligence and procedural world building
- [35 — Map Intelligence, Real-World Reference Analysis and Procedural World Building](35-MAP-INTELLIGENCE-REAL-WORLD-REFERENCE-AND-PROCEDURAL-WORLD-BUILDING.md)

Manual 35 teaches reference-led map understanding, GIS/elevation preparation, terrain, roads, water, buildings, biome design, a 100+ tree-entry asset library, species-aware foliage placement, PBR textures, Blender/UE5 integration, navigation, optimization, licensing and QA.


## Multi-tool orchestration and scene-aware pipeline
- [36 — Multi-Tool Orchestration and Scene-Aware Pipeline Selection](36-MULTI-TOOL-ORCHESTRATION-AND-SCENE-AWARE-PIPELINE-SELECTION.md)

Manual 36 makes the assistant analyze the entire scene and select all relevant tools/techniques across terrain, architecture, modeling, sculpting, PBR, procedural materials, vegetation, lighting, water, VFX, animation, audio, compositing and optimization. It supports multiple coordinated tools in one scene without an arbitrary maximum, while excluding irrelevant or unavailable tools.

## Complete humanoid animation system
- [37 — Complete Humanoid Skeleton, Full-Body Rigging and Animation System](37-COMPLETE-HUMANOID-SKELETON-AND-ANIMATION-SYSTEM.md)

Manual 37 adds a full humanoid bone checklist for torso, clavicles/scapula helpers, arms, twist bones, all finger chains, legs, feet, facial controls and optional secondary motion; it also specifies Rigify setup, skinning, IK/FK controls, animation clip coverage, UE5 retargeting and mandatory QA.



## Multi-mesh construction and topology
- [38 — Multi-Mesh Construction, Triangle Topology and Non-Destructive Mesh Editing](38-MULTI-MESH-TRIANGLE-TOPOLOGY-AND-MESH-EDITING.md)

Manual 38 teaches Claude to plan and build assets from multiple logical meshes, use linked duplicates/instances, separate or join objects intentionally, triangulate deliberately, safely delete selected geometry, preserve source meshes and validate topology before delivery.


## Indian and international environment scene library
- [39 — Indian and International Environment Scene Library](39-INDIAN-AND-INTERNATIONAL-ENVIRONMENT-SCENE-LIBRARY.md)

Manual 39 adds region-aware scene families for Indian villages, heritage architecture, natural biomes and modern cities, plus international environments across East Asia, Europe, the Middle East/North Africa, Africa, the Americas and Oceania. It includes multi-mesh breakdowns, regional materials/vegetation/audio, reference authenticity and Blender/UE5 workflows.


## Realism-first character quality gate
- [40 — Realism-First Horse and Human Character Quality Gate](40-REALISM-FIRST-HORSE-AND-HUMAN-CHARACTER-QUALITY-GATE.md)

Manual 40 adds staged construction, anti-shortcut rules, separate horse and human realism checks, reference comparison, iteration and hard acceptance gates. It supplements Manuals 25, 27 and 37; it does not replace them.


## AAA water, vehicle interaction, lighting, assets and audio realism
- [41 — AAA Water, Vehicle Interaction, Lighting, Asset and Audio Realism](41-AAA-WATER-VEHICLE-INTERACTION-LIGHTING-ASSET-AND-AUDIO-REALISM.md)

Manual 41 adds a hard realism gate for tire-driven puddle displacement, splash/ripple/wake behavior, vehicle grounding, wet-road materials, warm volumetric lighting and god rays, coherent environment design, legitimate downloadable assets, authentic licensed vehicle/rain/water audio, event synchronization and repeatable visual/physics/audio QA. It supplements Manuals 26, 29–36 and does not replace them.


## Multi-agent 3D studio, rendering and independent QA
- [42 — Multi-Agent 3D Studio Orchestration, Rendering and QA](42-MULTI-AGENT-3D-STUDIO-ORCHESTRATION-RENDER-AND-QA.md)

Manual 42 defines a lead producer plus specialist roles for reference research, environment/vegetation, modeling, PBR materials, lighting/camera, simulation/VFX, audio, rendering and independent QA. It specifies real sub-agent use only when the runtime supports it; otherwise Claude must run clearly labelled specialist passes, coordinate handoffs, integrate outputs, render previews/finals, iterate on defects and preserve source files.


## Dynamic specialist teams and automatic toolchain selection
Manual 42 is not limited to nine fixed roles. It dynamically adds map/GIS, world/level design, terrain, architecture, ecology/biomes, trees, character, rigging, vehicle, props, materials, water/weather, VFX, audio, optimization, integration, render and QA specialists according to task complexity. It also defines a dedicated tool-discovery/planning stage and first-class map/open-world routing, using Manuals 17, 22, 35, 36 and 39.


## PBR, shading, lighting and visual fidelity system
- [43 — AAA PBR, Shading, Lighting and Visual Fidelity System](43-AAA-PBR-SHADING-LIGHTING-AND-VISUAL-FIDELITY-SYSTEM.md)

Manual 43 expands material/look-development roles, PBR channel discipline, layered shaders, geometry-to-material agreement, motivated lighting, physically grounded god rays and volumetrics, foliage translucency/wind, post-rain wetness, camera/color pipeline, automatic technique selection and evidence-based QA. It supplements Manuals 08, 18–20, 29–31, 33, 36 and 41; it does not replace them.


## Real water dynamics and vehicle interaction
- [44 — Real Water Dynamics, Vehicle Splash, Wake and Interaction](44-REAL-WATER-DYNAMICS-VEHICLE-SPLASH-WAKE-AND-INTERACTION.md)

Manual 44 addresses rings-only water effects by defining contact-driven displacement, front/side/rear flow, wheel spray, droplet trajectories, wakes, surface recovery, water-regime classification, solver selection, repeatable test scenes and quality gates. It supplements Manuals 29, 33, 36, 41 and 43.


## 45 — Advanced Volumetric Clouds, Weather, Sunlight and Shadows
`45-ADVANCED-VOLUMETRIC-CLOUDS-WEATHER-SUNLIGHT-AND-SHADOWS.md`
Use for smooth volumetric cloud types, layered density, cloud self-shadowing, soft moving ground shadows, sun/sky scattering, god rays, weather transitions, wind and synchronized weather audio. Read with Manuals 18, 29, 43 and 46.

## 46 — Expanded 1,000+ Game and Film Audio Library
`46-EXPANDED-1000-PLUS-GAME-AND-FILM-AUDIO-LIBRARY.md`
Use for a 1,000+ event-definition/variation target spanning environment, weather, water, animals, Foley, vehicles, machines, props, UI and cinematic audio. Definitions are not audio files; track actual recordings/generated assets separately. Fictional prop sounds remain original and non-operational. Read with Manuals 32–34 and 45.


## 47 — Image-Driven AAA Scene Diagnosis, Reconstruction and Visual QA
`47-IMAGE-DRIVEN-AAA-SCENE-DIAGNOSIS-RECONSTRUCTION-AND-VISUAL-QA.md`
Use when a user provides a screenshot, render or reference image and wants visible quality defects fixed. Covers defect ranking, dynamic specialist routing, horse/human anatomy checks, environment and PBR review, image comparison, preview-correction iterations, non-destructive checkpoints and evidence-based PASS/FAIL/WIP reporting. Read with Manuals 25–27, 37, 39–44 as relevant.


## Dynamic real-agent allocation
Manual 42 Section 11 defines task-based team sizing, agent selection by job type, runtime capability checks, real worker lifecycle, parallelism rules and evidence-based reporting. Team size is dynamic; do not force a fixed roster or simulate agents when the runtime lacks independent delegation.


## Consistent AAA character, horse and fictional prop production
- [48 — Consistent AAA Character, Horse and Fictional Prop Production](48-CONSISTENT-AAA-CHARACTER-HORSE-AND-FICTIONAL-PROP-PRODUCTION.md)

Manual 48 prevents repetitive generic outputs through a design-variation ledger, stronger human/horse construction gates, reference-led iteration, and a nonfunctional fictional-prop art workflow. Read with Manuals 25, 27, 28, 37, 40 and 47.



## 49. `49-RUNTIME-TOOL-DISCOVERY-AGENT-AND-EXECUTION-ENFORCEMENT.md`
Mandatory preflight for actual tool discovery, connected integrations, real agent-runtime detection, multi-tool selection, handoffs and honest execution reporting. Run `tools/toolchain_audit.py --json` when Python is available.

## 50. `50-HIGH-FIDELITY-ASSET-AND-INDIAN-ENVIRONMENT-ACCEPTANCE.md`
Hard visual acceptance gates for human characters, horses, cars, trees/vegetation and regionally coherent Indian environments. Generic blockouts and repeated assets cannot pass as finished work.

## New executable utility
- `tools/toolchain_audit.py` — read-only local CLI and Python-module discovery. It does not prove GUI control or remote integration access.



## 51. `51-ASSET-FIRST-LICENSED-ASSET-ACQUISITION-AND-CPU-AWARE-PRODUCTION.md`
Mandatory asset-first workflow for searching existing project libraries, evaluating licensed external assets, verifying asset-specific licence/attribution/redistribution terms, inspecting imported models, maintaining an asset manifest, and using CPU-aware previews without degrading hero assets into primitives. Read alongside Manuals 19, 25–27, 35, 39, 49 and 50.


## 52 — Practical 3D Demo Training Library
- [52 — Practical 3D Demo Training Library and Example-Based Skill Acquisition](52-PRACTICAL-3D-DEMO-TRAINING-LIBRARY.md)

Defines ten complete, inspectable demonstration projects, a demo manifest/index, mandatory example retrieval and inspection, transfer-to-new-task workflow, licence tracking, and evidence-based completion gates. It distinguishes Skill-level example-based learning from foundation-model fine-tuning.

## 53. `53-PRODUCTION-CASE-STUDIES-ASSET-PROVENANCE-AND-EVIDENCE-QA.md`
Production case-study interpretation and evidence-based QA. Covers imported-vs-original work, asset-specific CC BY attribution and trademark separation, geometry/material diagnostics, vehicle animation/suspension gates, human/horse/environment acceptance, runtime tool/agent audit reporting and PASS/WIP/FAIL/NOT TESTED/NOT DETECTED status discipline. Read with Manuals 49–52.

## 54. `54-PRODUCTION-RECOVERY-VEHICLE-CHARACTER-AND-ENVIRONMENT-BACKLOG.md`
Mandatory executable recovery backlog for the reported V8 WIP/NOT DONE items: imported vehicle wheel/steering/suspension, licensed human base and rig, licensed horse base and quadruped gait, Indian village and city, Japanese garden and varied trees. Includes candidate source leads, licence checks, Blender-only fallback workflow, required project outputs and evidence-based acceptance gates. This is the production task manual; Manuals 49–53 provide supporting discovery, asset, demo and QA rules.

## Existing feature reuse policy

The visual-effects/rendering capabilities listed in the root `SKILL.md` are already routed to existing manuals. Do not add duplicate feature manuals. Check the existing implementation first, fix it in place where possible, and add only genuinely missing capabilities. Documentation does not equal a tested effect in a scene.


## 55. Racing motion stability and full human character acceptance
`55-RACING-MOTION-STABILITY-AND-FULL-HUMAN-CHARACTER-ACCEPTANCE.md`
Corrects vehicle reset/snap/spin/path discontinuity and tyre-ground issues with a diagnosis-first animation workflow and full-timeline motion tests. Enforces a complete anatomically coherent, rigged human character; primitive spheres/capsules are blockout-only and cannot pass as finished assets. Read with Manuals 07, 11, 12, 25–27, 47, 48, 50, 53 and 54.


## 56. APEX racing-film cinematic quality gate
`56-APEX-RACING-FILM-CINEMATIC-QUALITY-GATE.md`
Production recovery for low-detail city environments, vehicle wheel/steering/suspension errors, incomplete drivers, cinematic shot design, hardware-aware rendering, audio and evidence-based final acceptance. Preserve source assets and previous trailer; build a separate V2.

## 57. Original from-scratch design and cinematic quality enforcement
- [57 — Original From-Scratch Design, Regional Worldbuilding and Cinematic Quality Enforcement](57-ORIGINAL-FROM-SCRATCH-REGIONAL-WORLD-AND-CINEMATIC-QUALITY.md)

Mandatory when the user prohibits downloads/copying or requests original assets. Enforces distinct vehicle design, Indian and international regional environments, attached/aligned wheels, coherent PBR lighting/camera/motion blur, original audio, real-agent accountability and evidence-based independent QA. Overrides Manual 51's asset-first/download route when from-scratch creation is explicitly required.
## 58. Visual 3D inspection, scene craft and automatic multi-tool production
- [58 — Visual 3D Inspection, Scene Craft and Automatic Multi-Tool Production](58-VISUAL-3D-INSPECTION-SCENE-CRAFT-AND-AUTOMATIC-MULTI-TOOL-PRODUCTION.md)

Mandatory visual render-inspection loop, multi-view QA, detailed region-authentic scenery, automatic task-to-tool selection beyond Blender, dynamic specialist roles and evidence-based agent/reviewer accountability.


## 59. Dual-mode original and reference-driven multi-tool pipeline
- [59 — Dual-Mode Original and Reference-Driven Multi-Tool Pipeline](59-DUAL-MODE-ORIGINAL-AND-REFERENCE-DRIVEN-MULTI-TOOL-PIPELINE.md)

Mandatory for substantial vehicle/modeling tasks in BOTH cases: original creation from a written brief without references, and reference-driven creation when references are supplied. Defines automatic task-to-tool selection beyond Blender, parallel execution for independent tasks, dependency-aware sequencing, vehicle-specific design/rig gates, visual evidence and honest QA.


## 60. AAA vehicle design, surfacing and realism upgrade
- [60 — AAA Vehicle Design, Surfacing and Realism Upgrade](60-AAA-VEHICLE-DESIGN-SURFACING-AND-REALISM-UPGRADE.md)

Adds original vehicle design development, mechanical packaging, clean highlight-flow topology, layered PBR materials, detailed interior, wheel/steering/suspension validation, presentation and target-engine performance gates. Read with Manuals 26, 50, 56 and 57.

## 61. AAA human character anatomy, clothing, hair and deformation
- [61 — AAA Human Character Anatomy, Clothing, Hair and Deformation](61-AAA-HUMAN-CHARACTER-ANATOMY-CLOTHING-HAIR-AND-DEFORMATION.md)

Adds distinct character identity, layered anatomy, face/hands/feet, tailored clothing, groom/card hair, deformation topology, rig pose tests, animation contacts and target-platform validation. Read with Manuals 27, 37, 40, 48 and 50.

## 62. AAA open-world city and living environment production
- [62 — AAA Open-World City and Living Environment Production](62-AAA-OPEN-WORLD-CITY-AND-LIVING-ENVIRONMENT-PRODUCTION.md)

Adds city planning hierarchy, road network engineering, district-specific architecture, non-repeating modular buildings, urban wear, ecology-aware vegetation, environmental storytelling, traffic/crowd/audio, weather, streaming and performance profiling. Read with Manuals 20, 39, 42, 50, 57 and 58.


## 63. AAA mountains, jungles, seas, boats and ships
- [63 — AAA Mountains, Jungles, Seas, Boats and Ships](63-AAA-MOUNTAINS-JUNGLES-SEAS-BOATS-AND-SHIPS.md)

Adds complete mountain/alpine terrain, layered forest and jungle ecology, realistic coast/ocean/underwater environments, original boat/ship modeling, buoyancy/wake presentation, soundscape planning, streaming and performance QA. Read with Manuals 18, 19, 35, 39, 44 and 58.

## 64. Original game audio, voice casting and default-voice fix
- [64 — Original Game Audio, Voice Casting and Default-Voice Fix](64-ORIGINAL-GAME-AUDIO-VOICE-CASTING-AND-DEFAULT-VOICE-FIX.md)

Adds explicit voice identity mapping, prevents silent generic/default voice fallback, separates assistant voice from project dialogue, and requires real environment/boat/water/forest sound assets, playable events, audition, spatialization, mixing and target-runtime QA. Read with Manual 32.


## 65. 48+ specialist agent orchestration and prompt compliance
- [65 — 48+ Specialist Agent Orchestration and Prompt-Compliance System](65-48-PLUS-SPECIALIST-AGENT-ORCHESTRATION-AND-PROMPT-COMPLIANCE.md)

Defines 48 specialist role specifications across direction, prompt compliance, production planning, modeling, topology, PBR, characters, rigging, animation, world design, GIS, architecture, vegetation, jungle ecology, mountains, oceans, boats, water interaction, weather, VFX, simulations, voice, sound, engine integration, performance, visual/technical QA, packaging and independent acceptance. Requires complete-prompt parsing, requirement traceability, verified runtime agent support, honest sequential fallback and final omission audit.



## 66. Real asset library discovery, intake and integration
- [66 — Real Asset Library, Discovery, Intake and Specialist Asset Pipeline](66-REAL-ASSET-LIBRARY-DISCOVERY-INTAKE-AND-INTEGRATION.md)

Defines asset-specialist delegation, real asset catalogue discovery, item-level licence/provenance checks, required categories, a project asset-library folder structure, CSV/JSON manifest, safe intake and inspection, DCC/engine integration, task-to-asset routing, original-asset fallback and evidence-based QA. It is a workflow specification; actual binary assets must be acquired/created and verified in the production project.


## Manual 67 — Multimodal Perception, Tool Awareness and Instruction Follow-Through
`67-MULTIMODAL-PERCEPTION-AND-INSTRUCTION-FOLLOW-THROUGH.md` — Mandatory for every task. Verifies actual access to images, audio, video, files, tools and subagents; captures the complete user brief in a granular requirement matrix; and enforces observe/act/verify/correct loops with honest evidence and blocker reporting.


## Manual 68 — Execution-first vehicle diagnostics and audio asset realization
`68-EXECUTION-FIRST-VEHICLE-DIAGNOSTICS-AND-AUDIO-ASSET-REALIZATION.md` — Mandatory for wheel/vehicle bugs and audio-library claims. Requires actual project inspection, root-cause reproduction, versioned fixes and regression tests; distinguishes written audio manuals/cues from real playable, licensed and auditioned audio files.


## Manual 70 — Bird, Bridge and Jet Aircraft Production
`70-BIRD-BRIDGE-JET-AIRCRAFT-NORMALS-RIGS-AND-3D-DEMO.md` — Reference-led production for bird anatomy and bone rigs, bridge structural assemblies, and nonfunctional jet-aircraft visual models. Covers separate material/normal-map workflows, editable 3D demo deliverables, animation/control rigs, source/licence tracking and evidence-based QA.


## Manual 71 — Vehicle engine, tire rolling and mechanical audio
`71-VEHICLE-ENGINE-START-TIRE-ROLLING-AND-MECHANICAL-AUDIO.md` — Event-driven vehicle startup, idle, rev, shutdown, surface-specific tire rolling, brakes, suspension, doors, interior/exterior perspective, real-file provenance and runtime integration QA. Explicitly prohibits substituting Claude/local assistant voice or system TTS for diegetic vehicle sound effects.

## Manual 72 — Vehicle wheel-rolling kinematics and motion synchronization
`72-VEHICLE-WHEEL-ROLLING-KINEMATICS-AND-MOTION-SYNC.md` — Corrects wheel spin that does not match car travel. Defines distance/radius rolling math, signed forward/reverse rotation, independent steering and suspension channels, per-wheel path distance through turns, tire-contact/audio synchronization and a regression matrix for stop, acceleration, braking, reverse, turns, uneven roads and 60 FPS export. Actual project repair still requires the native project and verified tests.

## Manual 73 — Realistic wheel animation and non-plastic road surfacing
`73-REALISTIC-WHEEL-ANIMATION-AND-NON-PLASTIC-ROAD-SURFACING.md` — Adds natural wheel acceleration/deceleration, tire deformation/contact, suspension/steering separation, tread stability, asphalt PBR roughness/aggregate/normal detail, dry-versus-wet road states, lighting checks and integrated car-road QA. Requires wide/medium/close render evidence; documentation alone is not a scene fix.


## Tree realism and physics-ready interactive assets
- [74 — Biological Tree Realism and Physics-Ready 3D Assets](74-BIOLOGICAL-TREE-REALISM-AND-PHYSICS-READY-3D-ASSETS.md)

Manual 74 strengthens species-specific tree structure, foliage, bark, wind response, biome-aware forest composition, collision setup, rigid-body/constraint/skeletal/soft-body decisions, Blender-to-UE5 handoff and evidence-based QA. It supplements Manuals 18, 19, 20, 29, 33, 35, 36, 39, 41, 42, 43, 47, 50 and 63.


## 75 — Advanced human character anatomy, facial systems and deformation
- [75 — Advanced Human Character Anatomy, Facial Systems and Deformation Production](75-ADVANCED-HUMAN-CHARACTER-ANATOMY-FACIAL-SYSTEMS-AND-DEFORMATION.md)

Adds a research-backed character workflow for connected anatomy, sculpt hierarchy, facial identity and expression systems, deformation-first topology, corrective shapes, skin weights, groom/clothing integration, Blender-to-UE5 validation and evidence-based acceptance. Read with Manuals 02–15, 27, 37, 40, 48, 50 and 61.

## 76 — Advanced 3D modeling and surface engineering
- [76 — Advanced 3D Modeling Systems, Surface Engineering and Asset Construction](76-ADVANCED-3D-MODELING-SURFACE-ENGINEERING-AND-ASSET-CONSTRUCTION.md)

Adds organic, hard-surface, modular, procedural and hybrid modeling workflows; surface/highlight control, Boolean cleanup, topology diagnostics, UV/bake validation, deterministic triangulation, LOD and Blender-to-UE5 handoff. Use alongside the subject-specific manuals; it does not replace them.

 
## Executable production utilities
- `tools/character_scene_audit.py` — read-only Blender scene structure audit; usage in `tools/CHARACTER_SCENE_AUDIT.md`.
- Claude Code commands: `.claude/commands/indus-character-build.md` and `.claude/commands/indus-modeling-build.md`.


## 77. General-prompt interpretation, realism and multi-tool quality enforcement
- [77 — General-Prompt Interpretation, Realism and Multi-Tool Quality Enforcement](77-GENERAL-PROMPT-INTERPRETATION-REALISM-AND-MULTI-TOOL-QUALITY-ENFORCEMENT.md)

Makes ordinary-language prompts executable without requiring the user to name technical features. Adds explicit anti-generic rejection gates for primitive buildings, flat roads, cotton-candy trees, weak skies and fake normal maps; defines road geometry/PBR, normal-map bake/import QA, sky/cloud coherence, species-aware vegetation, architecture realism, multi-tool discovery and evidence-based completion.


## 78. Geometry glitch diagnosis, repair and regression testing
- [78 — Geometry Glitch Diagnosis, Repair and Regression Testing](78-GEOMETRY-GLITCH-DIAGNOSIS-REPAIR-AND-REGRESSION-TESTING.md)

Adds a reproducible defect workflow for topology, intersections, shading/normals, modifiers, procedural geometry, UV/bakes, rig deformation, simulations and export/import. Requires source preservation, root-cause repair, before/after evidence and regression tests.


## 79. Semantic logic, functional plausibility and scene consistency
- [79 — Semantic Logic, Functional Plausibility and Scene Consistency](79-SEMANTIC-LOGIC-FUNCTIONAL-PLAUSIBILITY-AND-SCENE-CONSISTENCY.md)

Checks whether generated assets and scenes make functional, spatial, structural, physical and environmental sense—not merely whether they look realistic.

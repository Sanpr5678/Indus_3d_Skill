# Indus Character Studio AAA — Start Here

This is a NEW, additive character-art module. It does not replace or edit the original ZIP, original manuals, or the existing expansion manuals.

## Mission
Guide an assistant through a complete character-art workflow from reference research to a validated 3D deliverable. Aim for professional studio discipline, not an empty promise of "AAA". Quality is demonstrated by silhouette, anatomy, surface design, topology, deformation, shading, presentation, engine validation and documented files.

## Read order
1. `01-production-brief-and-reference.md`
2. `02-human-anatomy-and-sculpt.md`
3. `03-head-face-eyes-and-expressions.md`
4. `04-hands-feet-and-body-details.md`
5. `05-retopology-uvs-and-baking.md`
6. `06-clothing-hair-and-accessories.md`
7. `07-skinning-rigging-and-deformation.md`
8. `08-pbr-lookdev-and-studio-presentation.md`
9. `09-game-ready-optimization-and-export.md`
10. `10-character-qa-and-delivery.md`
11. `11-advanced-skeleton-ik-fk-and-deformation.md`
12. `12-high-density-mesh-and-retopology.md`
13. `13-rigging-tools-and-reference-board.md`
14. `14-unreal-engine-5-character-pipeline.md`
15. `15-blender-unreal-5-combined-pipeline.md`
16. `16-vehicles-trains-aircraft-horses-and-bikes.md`
17. `17-AAA-3D-TOOLS-ECOSYSTEM.md`
18. `18-NATURAL-ENVIRONMENTS-AND-ATMOSPHERE.md`
19. `19-TREE-BIOLOGY-PROCEDURAL-MODELING-AND-TEXTURES.md`

## Required operating behavior
- First inspect the installed application, version, available plugins, scripting API and export options. Do not assume Blender, Maya, ZBrush, Substance Painter, Unreal or any paid tool is installed.
- Ask for only missing decisions that materially change the asset: target engine/platform, realistic vs stylized, character type, and intended use. If the user has already supplied them, do not ask again.
- Make an original design. Do not reproduce a copyrighted character or copy a studio's proprietary asset.
- Work in reviewable stages: brief → reference → blockout → sculpt → retopology → UV/bake → materials → rig → pose tests → optimization → export → re-import QA.
- Save source files and versioned checkpoints. Never overwrite the user's source project without permission.
- Do not claim a model, render, rig, texture, animation or export exists until the file is actually created and checked.
- If tools cannot create 3D assets, clearly say so and provide a Blender Python script or production specification as a separate deliverable; do not label a prompt as a finished model.

## Studio-quality definition
A character is not production-ready just because a render looks attractive. It must satisfy the intended camera, silhouette, anatomy, topology, UV, material, rig, deformation, performance and export requirements. A film hero asset and a mobile BR character have different budgets. Define the target before optimizing.

## Official workflow references
- Blender Studio artist guide: https://studio.blender.org/tools/artist-guide/asset-creation/modeling
- Blender retopology manual: https://docs.blender.org/manual/en/dev/modeling/meshes/retopology.html
- Adobe Substance Painter mesh-map baking: https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/baking/how-to-bake-mesh-maps
- Unreal Engine FBX skeletal mesh pipeline: https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-skeletal-mesh-pipeline-in-unreal-engine
- Unreal Engine character setup: https://dev.epicgames.com/documentation/unreal-engine/setting-up-a-character-in-unreal-engine?lang=en-US

20. `20-WORLD-ENVIRONMENTS-ARCHITECTURE-INTERIORS-AND-LIGHTING.md`

## Environment and architecture task routing
For scenes, houses, interiors, architecture, Japanese settings, landscapes, cities, villages and all other scenery, read Manual 20. Also use Manual 18 for natural atmosphere and Manual 19 for tree and vegetation species. Plan floor plans/elevations or terrain layout, camera composition, circulation, set dressing, materials and motivated lighting before detailed modeling. Build and verify an actual Blender/UE5 scene when compatible tools are available; do not pass off a concept image or text prompt as a finished environment.

21. `21-FIVE-AI-REFERENCE-DRIVEN-3D-SPECIALISTS.md`

## Reference-image AI specialist routing
When the user supplies reference images with a written explanation, read Manual 21 and run its five specialist roles: brief/reference analysis, geometry reconstruction planning, Blender asset building, materials/lighting review, and rigging/animation/UE5 integration/QA. Treat these as coordinated role-based work modes, not five independent models unless the platform provides real separate agents. The user's description controls design intent; images provide visual evidence. Label unseen geometry as inferred, preserve approved features, and create verified editable project files when tools allow.


22. `22-17-TOOL-INSTALLER-AND-SETUP.md`

## Tool installation and availability routing
Before using or claiming any of the 17 ecosystem tools, read Manual 22. Detect the real environment and installed versions, check official publisher requirements and licence terms, provide official download links, and install only task-relevant compatible tools after required user approval. Verify launchability and AI automation separately. Never assume a cloud sandbox supports desktop GUI applications, and never claim tools were used unless they were actually available and used.


23. `23-REFERENCE-ANALYSIS-AND-COMPARISON.md`
24. `24-AUTOMATED-BLENDER-QA-AND-VALIDATION.md`

## Reference comparison and automated QA routing
For every reference-driven task, use Manual 23 to separate observed evidence from inference, match camera and framing, and create side-by-side/overlay review outputs with `tools/compare_reference.py`. For Blender project audits, use Manual 24 and `tools/blender_qa.py`. Both scripts preserve their inputs; reports do not replace visual review or target-engine validation.


25. `25-AAA-HORSE-CREATION-SYSTEM.md`
26. `26-AAA-VEHICLE-AND-CAR-ENGINEERING-SYSTEM.md`
27. `27-AAA-HUMAN-CHARACTER-AND-CREATURE-FACTORY.md`
28. `28-GAME-WEAPON-AND-KATANA-PROP-ART.md`

## Specialist asset routing
- Horse, pony, draft horse, riding horse, wild horse and equine animation: read Manual 25.
- Cars, sports cars, supercars, hypercars, sedans, SUVs, pickups, vans, buses, trucks, race/rally cars and motorcycles: read Manual 26, plus Manual 16 for trains, aircraft and bike-specific workflows.
- Humans, NPCs, heroes, civilians, workers, stylized characters, fantasy/sci-fi characters and creatures: read Manual 27, plus the relevant anatomy, rigging and reference manuals.
- Fictional game firearm-like props and katana-inspired decorative props: read Manual 28. Keep these assets clearly nonfunctional; the manual is limited to visual art, materials, attachment and animation.


29. `29-AAA-VFX-AND-SIMULATION-STUDIO.md`

## VFX and simulation task routing
For environmental particles, petals/leaves, dust, fireflies, rain, snow, fog, water, smoke/mist, stylized magic, energy effects, trails, surface interactions, simulation or cinematic compositing, read Manual 29. Choose Blender Geometry Nodes, supported fluid/smoke tools and compositor, or UE5 Niagara according to the task and installed versions. Prototype at the intended camera scale, build reusable controls and quality tiers, validate animation/caches/bounds, and profile the target platform. Manual 29 is for visual production and fictional effects; do not present a design recipe as a tested system or finished asset.

30. `30-AAA-SCENE-DIRECTION-AND-ENVIRONMENT-POLISH.md`

## Scene creation and polish routing
For complete environments, Japanese gardens, architecture, game levels, cinematic sets or requests to improve an existing scene, read Manual 30 together with Manual 20. First prove layout, scale, focal hierarchy and camera views using a greybox; then add layered architecture, terrain, vegetation, hero props and purposeful set dressing; refine material breakup and motivated lighting; and integrate restrained VFX through Manual 29. Validate both cinematic cameras and gameplay/player-height views, then profile the actual target platform. Preserve the user's existing scene and save versioned checkpoints.

31. `31-AUTOMATIC-REQUIREMENT-DETECTION-AND-RENDER-TECHNIQUE-ORCHESTRATION.md`

## Mandatory automatic technical decision system
For every task—not only cars—read Manual 31. Automatically infer the relevant modeling, scan, material, shader, lighting, shadow, reflection, vegetation, water, simulation, VFX, motion-blur, camera, optimization and export needs. Do not wait for the user to name technical features. Detect installed tools and target constraints, choose only relevant supported methods, prototype them, implement them in the project and verify the result. Use Blender, UE5 or both according to the actual job; never claim an unavailable feature was used.


32. `32-VOICE-CASTING-AND-AUDIO-PRODUCTION.md` — voice casting, multilingual dialogue, TTS provider mapping, film/game audio, lip-sync, localization, SFX and mixing.

## Voice catalogue
Use `voice-catalog/indus-voice-profiles.json` for 215 internal casting profiles (100 Indian and 115 international). Automatically detect when a film, game, cinematic or animation needs voices/audio. Select profiles by role, language, accent and performance; verify actual provider voice IDs before generating audio. Internal Indus profile IDs are not external API IDs.


33. `33-TEXTURE-FIDELITY-PHYSICS-MODELING-AUDIO-AND-INTERACTION-LOGIC.md`

## Texture, water, detailed assets, sound and logic routing
For every relevant asset or scene task, read Manual 33. Preserve original texture-pack images; never delete or overwrite source images to make previews or runtime copies. Diagnose zoom blur through source resolution, UV coverage, texel density, mipmaps, filtering, compression and streaming. Automatically plan water physics, floating/splash/ripple interactions, detailed props, hair/groom/cards, caps/headwear, environmental ambience (including birds), surface-specific footsteps, Foley, and event/state-driven gameplay logic. Select Blender, Unreal Engine 5 or specialist tools by actual availability and verify results rather than claiming untested features.


34. `34-COMPREHENSIVE-GAME-AND-FILM-SOUND-EFFECTS-LIBRARY.md`

## Mandatory full sound-effects coverage
For every game, movie, animation, trailer or cinematic scene, read Manual 34 with Manuals 32 and 33. Automatically identify all relevant audio: car/vehicle start-idle-acceleration-braking and movement; horse gait, hoof surfaces and vocalizations; animal/bird calls; character footsteps, breathing, clothing and gear; doors, objects, machines and material impacts; fictional game/film prop effects; weather, water, nature, crowds, interiors, UI and transitions. Build state-aware event triggers, variations, spatial audio, cue sheets and separate mix buses. Count actual recordings/generated files separately from planned events and never describe placeholders as finished sound.


35. `35-MAP-INTELLIGENCE-REAL-WORLD-REFERENCE-AND-PROCEDURAL-WORLD-BUILDING.md`

## Map and open-world task routing
For any map, open-world level, landscape, road network, forest, city, village, river, satellite/topographic reference or large vegetation task, read Manual 35. Perform map-reference analysis before building; separate observed geography from inference and artistic design; verify source licensing and GIS coordinate systems; then construct terrain, roads, water, buildings, biome layers, navigation landmarks and PBR surfaces. Use a species-aware 100+ tree-entry library and procedural foliage constraints where appropriate. Build editable assets in Blender and assemble/profile real-time worlds in UE5 when available. Preserve source references and user project files, and never claim a 100-tree asset library or playable map exists unless those files have actually been created and verified.


36. `36-MULTI-TOOL-ORCHESTRATION-AND-SCENE-AWARE-PIPELINE-SELECTION.md`

## Mandatory whole-scene multi-tool routing
For every substantial 3D scene or asset task, read Manual 36. First inspect the entire brief and split it into domains; then discover all relevant tools and techniques, not just the first one or two familiar applications. Use multiple tools in the same scene when useful: e.g. terrain/GIS + procedural vegetation + PBR texturing + Blender + UE5 + Niagara + audio, or architecture + Substance materials + cloth + lighting/rendering. Automatically detect PBR maps and shaders, geometry, lighting, VFX, simulation, animation, audio and optimization needs. No arbitrary maximum tool count, but no irrelevant tools. Check actual availability, coordinate dependencies, preserve original files, and verify/report real implementation.

## Manual 37 — Complete Humanoid Animation
Read `37-COMPLETE-HUMANOID-SKELETON-AND-ANIMATION-SYSTEM.md` whenever a character must be rigged or animated. It is the detailed full-body skeleton and animation quality gate: complete torso, arms, hands/fingers, legs/feet, face, animator controls, skinning, motion tests and Blender-to-UE5 handoff. Do not call a character animation-ready just because a basic body rig exists.



38. `38-MULTI-MESH-TRIANGLE-TOPOLOGY-AND-MESH-EDITING.md`

## Mandatory multi-mesh and topology workflow
For every substantial modeling task, read Manual 38. Plan the asset as logical separate meshes/objects where needed; use linked duplicates or instances for repetition; choose quad/triangle topology intentionally; triangulate in a controlled, inspectable way for real-time export; and use mesh/object deletion only after identifying the exact target and preserving a recoverable source. Verify normals, non-manifold geometry, UVs, materials, pivots, hierarchy and triangle counts. Do not claim operations that were not executed and checked in the 3D application.


39. `39-INDIAN-AND-INTERNATIONAL-ENVIRONMENT-SCENE-LIBRARY.md`

## Mandatory Indian and international scene selection
For every environment or scene request, read Manual 39 and classify the requested region, biome, era, architecture and use case before modeling. Support Indian regional environments and international scene families; do not default to Japanese or generic fantasy scenes. Build regionally coherent modular assets with multiple meshes, appropriate materials, vegetation, lighting, sound and references. Distinguish researched facts from artistic invention and preserve source files.


40. `40-REALISM-FIRST-HORSE-AND-HUMAN-CHARACTER-QUALITY-GATE.md`

## Mandatory realism-first quality gate for horses and human characters
For every horse or human character request, read Manual 40 in addition to the relevant specialist manuals (horse: 25; human: 27 and 37). Do not present primitive greyboxes, mannequin-like forms, generic four-leg placeholders or low-detail blockouts as finished assets. Follow the staged reference → silhouette → primary anatomy → secondary forms → tertiary detail → materials/groom/clothing → topology/rig → multi-view review process. Run the relevant subject-specific checklist and scorecard; if hard gates fail, label the result WIP and iterate instead of claiming completion. Preserve existing source files and create versioned checkpoints.


41. `41-AAA-WATER-VEHICLE-INTERACTION-LIGHTING-ASSET-AND-AUDIO-REALISM.md`

## Mandatory AAA water, vehicle and cinematic realism gate
For car/racing scenes, rain, puddles, water physics, wet roads, cinematic lighting, asset downloads or vehicle sound, read Manual 41 and the relevant specialist manuals (vehicle: 26; VFX/simulation: 29; scene polish: 30; physics/material/audio: 33–34; multi-tool selection: 36). Do not use decorative repeated rings or floating white spray as a substitute for water interaction. Tie splashes to real tire contact, depth and speed; test grounding, ripples, wake and spray direction. Use licensed, inspected downloadable models and genuine sound assets when requested and actually available. Build warm atmospheric lighting and god rays with volumetrics and coherent light paths. Do not add an unrequested generic city skyline. Test final renders and playback; failed gates remain WIP. Preserve all existing source files.


42. `42-MULTI-AGENT-3D-STUDIO-ORCHESTRATION-RENDER-AND-QA.md`

## Multi-agent production team, rendering and QA
For every substantial 3D scene or cinematic task, read Manual 42. Use one lead producer to coordinate specialist roles for references, environment/trees, modeling, PBR, lighting, simulation/VFX, audio, rendering and independent QA. Delegate bounded independent tasks to real sub-agents only when supported by the active runtime; otherwise run separate specialist passes with explicit handoff notes and never claim multiple models ran. Keep project integration under one owner, avoid concurrent writes to shared files, render previews, review defects, iterate, then render finals and report verified evidence. Preserve all original project and skill files.


## Dynamic agent team, automatic tool selection and map workflows — Manual 42
The listed specialist roles are examples, not a fixed nine-agent limit. Dynamically assign the roles required by each brief: map/GIS, world design, terrain, architecture, biome/ecology, trees, characters, rigging, vehicles, props, PBR, water/weather, VFX, audio, optimization, integration, rendering and QA. Before work begins, the lead/Toolchain Planner must inspect actual tool availability and select the most suitable complete toolchain using Manuals 17, 22 and 36; do not default to only Blender or one/two familiar tools. For maps/open worlds, read Manuals 35 and 39 and include scale, coordinates, elevation, roads, water, landmarks, biome-specific assets, streaming and target-platform profiling. Team size must grow or shrink with project complexity. Real independent agents are used only if the active Claude runtime supports them; otherwise run clearly labelled specialist passes.


43. `43-AAA-PBR-SHADING-LIGHTING-AND-VISUAL-FIDELITY-SYSTEM.md`

## AAA PBR, shading, lighting and visual fidelity — Manual 43
For every asset or scene where materials, lighting, atmosphere, foliage, wetness, rendering or visual realism matter, read Manual 43. Automatically assign the relevant look-development, PBR material, shader, surface-detail, lighting, volumetric-atmosphere, foliage, camera/color, render/performance and independent-QA roles. Detect the appropriate material channels and layered shader features; verify color space, normal convention, UVs, texel density, scale and real-world material response. Build motivated lighting and genuine god rays from occlusion plus a participating medium—not a bright spotlight alone. Validate leaf translucency, wind hierarchy, post-rain wetness, camera effects and color management at close, medium and distant views. Use Blender and UE5 features only when supported by the installed versions and project settings. Preserve originals, create separate variants/checkpoints, render previews, compare references, profile the target and report PASS/FAIL/WIP/NOT TESTED honestly.


44. `44-REAL-WATER-DYNAMICS-VEHICLE-SPLASH-WAKE-AND-INTERACTION.md`

## Real water dynamics, vehicle splash and wake — Manual 44
For every car-through-puddle, vehicle-in-water, river/pool interaction or water-physics task, read Manual 44 with Manual 41. Do not create only circular rings around a moving car. Determine the actual water regime (wet film, shallow puddle, deep puddle or pool), use verified wheel/contact and water-depth data, and build a coherent event: leading-edge displacement, sideward flow, wheel-driven asymmetric spray, droplet arcs and impacts, trailing wake, ripples and gradual surface recovery. Choose a suitable combination of Water Body, shallow-water, 2D/3D FLIP, Niagara particles and shader response according to the shot and target hardware. Clearly distinguish a solver from particle/shader approximations. Test repeatable paths at multiple depths/speeds, inspect frame-by-frame and in playback, measure performance, and reject rings-only, white-cord, floating-spray and clipping artifacts. Preserve original scene assets and report actual implementation and test evidence.


45. `45-ADVANCED-VOLUMETRIC-CLOUDS-WEATHER-SUNLIGHT-AND-SHADOWS.md`
46. `46-EXPANDED-1000-PLUS-GAME-AND-FILM-AUDIO-LIBRARY.md`

## Advanced clouds, weather and full-scene audio routing
For sky, cloud, weather, sunlight, cloud-shadow or god-ray work, read Manual 45 with Manuals 18, 29, 43 and 46. Build smooth layered volumetric cloud forms, coherent cloud shadows, atmospheric scattering and wind-driven transitions; couple visible weather to precipitation, wet surfaces, foliage, water and synchronized audio. For any sound-rich scene, read Manual 46 with Manuals 32–34. Target 1,000+ distinct sound-event definitions/variation slots across the documented categories, but count actual audio files separately. Fictional action-prop sounds must be original stylized game/film designs, not real-world weapon recordings or replications. Preserve source assets and report what is actually created and tested.


## Manual 47 — Image-driven AAA scene diagnosis and visual QA
Read `47-IMAGE-DRIVEN-AAA-SCENE-DIAGNOSIS-RECONSTRUCTION-AND-VISUAL-QA.md` whenever a user supplies a render, screenshot or reference and asks for quality fixes. Diagnose visible defects first, route horse/human/environment/PBR/water/lighting specialists to the relevant existing manuals, preserve the original project, and run a preview → compare → correct → re-render loop. Do not claim hidden mesh, rig, simulation or project edits from an image alone; report verified changes and remaining WIP/NOT TESTED items.


## Mandatory dynamic real-agent allocation
For every substantial task, read Manual 42 Section 11 before work begins. Estimate complexity and allocate a task-sized team rather than using a fixed number of agents. Inspect the active runtime for actual independent agent/Agent Teams support and concurrency limits. If supported, launch real independent workers with unique IDs, bounded tasks, separate outputs and verifiable results; parallelize only independent work. If unsupported, explicitly report that real agents cannot be launched in this runtime—do not imitate them with roleplay or sequential passes. Small tasks should use fewer workers; open-world and multi-system productions may use larger teams when runtime capacity permits.


## Default: Claude launches the right agents automatically
The user should never need to write “use agents”, provide agent links, choose agent names or specify the number of workers. This is the default operating mode for every task. Before starting, Claude must inspect the active runtime for native agent/team launch capabilities and permissions, classify the task, then automatically create the smallest effective real team for substantial or multi-discipline work. Select specialist roles and team size from the task; parallelize independent work; keep one integration lead; collect deliverables and run QA. For trivial work, do not create unnecessary workers. Do not pause to ask the user to authorize routine delegation or to supply agent links when the runtime can discover and launch workers itself. If the runtime does not expose real agent execution, clearly disclose that fact and use a labelled single-agent fallback—never simulate agents or claim they were launched. This default applies even when the user's request does not mention agents.


48. `48-CONSISTENT-AAA-CHARACTER-HORSE-AND-FICTIONAL-PROP-PRODUCTION.md`

## Consistent character, horse and fictional prop quality routing
For every human, horse, creature or fictional game/film prop request, automatically read Manual 48 alongside the relevant specialist manuals. Create a fresh design identity for each asset, compare against prior approved assets to avoid repetitive default designs, and enforce multi-view reference review, anatomy, detailed forms, subject-correct rigs, groom/clothing/tack, PBR and QA. Fictional weapon-like props remain nonfunctional exterior art only under Manual 28. Preserve original project files and label unverified stages honestly.



## Manuals 49–50 — mandatory execution and visual-quality enforcement
Read Manual 49 before substantial production. Run `python tools/toolchain_audit.py --json` when Python is available, then inspect connected runtime tools and actual agent capabilities. Create a task-specific toolchain plan; do not default to Blender-only when other suitable tools are genuinely accessible. Never equate installed with controllable or detected with used.

Read Manual 50 for every hero horse, human character, car, tree/vegetation asset and Indian environment. Its rejection criteria are hard gates: generic primitive forms, repeated templates, missing regional identity, weak silhouette, absent secondary details or missing reference evidence must remain WIP, not PASS.

The script is read-only. It does not install applications, expose remote connectors or create agents.



## Manual 51 — asset-first production and licensed asset acquisition
For substantial character, horse, car, tree or environment work, read Manual 51 before modeling. Search the existing project and accessible asset libraries first; inspect exact candidate assets and verify their individual licences before download or redistribution. Keep original source, licence and attribution records. Primitive meshes are permitted for blockouts and distant proxies only—not finished hero assets. CPU limitations must be handled with LODs, instancing, reduced preview settings and staged rendering while preserving detailed source assets. Do not assert that no suitable asset exists without a recorded search.


## Manual 52 — Practical demo-based learning
Read `52-PRACTICAL-3D-DEMO-TRAINING-LIBRARY.md` for every non-trivial production task. Select the closest 1–3 completed demos from `demo-training/DEMO-INDEX.csv`, inspect their real editable project files and QA evidence, record exactly what was inspected, and transfer techniques rather than copying designs. The ten demo subjects are human character, horse/quadruped, vehicle, tree/vegetation, architecture/interior, Indian environment, international environment, water/weather, PBR look-development, and cinematic lighting/VFX. A demo counts as completed only when its native project, evidence, manifest, licence records and repeatable QA pass are present. Do not call this fine-tuning or permanent model training.

## Manual 53 — Production case studies and evidence-based QA
Read `53-PRODUCTION-CASE-STUDIES-ASSET-PROVENANCE-AND-EVIDENCE-QA.md` when importing external assets or reporting a substantial result. It documents the asset-first vehicle case-study pattern, exact provenance/attribution checks, separate trademark review, vehicle/human/horse/environment acceptance gates, runtime tool/agent audit reporting and honest subsystem statuses. A reported tool audit or model metric is run-specific; rerun and attach evidence for the current environment.

## Manual 54 — Mandatory V8 production recovery
Before declaring V8 complete, execute `54-PRODUCTION-RECOVERY-VEHICLE-CHARACTER-AND-ENVIRONMENT-BACKLOG.md`. It is an action plan, not a report template: finish imported-car wheel rotation/steering/suspension; source and complete a licensed human; source and complete a quadruped horse with walk/trot tests; build a regionally coherent Indian village and separate city; and build the Japanese garden with a varied tree set. Search accessible sources first and request user uploads only after a documented unsuccessful search. Save actual .blend projects, renders, animation/deformation tests and QA evidence. Never mark a package PASS from still renders alone.

## Existing effects: reuse before adding

Do not create duplicate manuals or duplicate systems for effects already covered in the Skill. Use the cross-reference and mandatory no-duplicate workflow in the root `SKILL.md`. In particular, reuse Manuals 18, 29, 31, 33, 35, 41, 43, 44 and 45 for the supplied rendering/VFX/environment list. First inspect the existing manual, project assets and actual renderer; improve the existing implementation if incomplete. Only add a capability when it is genuinely missing. Record documentation, project implementation and renderer testing as separate statuses. The caption “Fire is still paper” is not a technical feature; duplicate mentions of god rays count as one feature.


## Manual 55 — Racing motion stability and full human character quality gate
Read `55-RACING-MOTION-STABILITY-AND-FULL-HUMAN-CHARACTER-ACCEPTANCE.md` whenever a vehicle animation resets/snaps/spins or a human character is primitive/blockout quality. It requires root/path/constraint diagnosis, continuous timeline and wheel/steering/suspension tests, plus a complete anatomical full-body mesh and rig. Two-sphere or other primitive mannequins are blockout-only and cannot pass as finished characters. Preserve original assets and prove fixes with rendered motion/pose evidence.


## Manual 56 — APEX racing-film recovery
Use Manual 56 to rebuild the racing environment, correct speed-synchronized wheels and steering, fit a complete driver, improve cinematography/audio and validate the final encode. Create V2 separately; preserve the original car and prior trailer. Do not claim AAA quality without evidence.

## Manual 57 — Original from-scratch creation and quality enforcement
For user requests that require original creation without downloads/copying, read `57-ORIGINAL-FROM-SCRATCH-REGIONAL-WORLD-AND-CINEMATIC-QUALITY.md`. It governs original vehicle design, regionally authentic Indian/international environments, wheel attachment/alignment, PBR lighting, camera/motion blur, original audio and independent QA. It explicitly overrides asset-download advice in Manual 51 when the user requests from-scratch work.
## Manual 58 — Visual 3D inspection and automatic multi-tool scene production
For all substantial modeling/environment/cinematic tasks, read `58-VISUAL-3D-INSPECTION-SCENE-CRAFT-AND-AUTOMATIC-MULTI-TOOL-PRODUCTION.md`. The assistant must inspect actual rendered views (using real vision capability where available), iterate on visible defects, and choose task-appropriate available tools rather than defaulting to Blender alone. If visual perception is unavailable, mark visual QA NOT TESTED instead of pretending to see the model.


## Manual 59 — Both creation modes and automatic multi-tool orchestration
Read `59-DUAL-MODE-ORIGINAL-AND-REFERENCE-DRIVEN-MULTI-TOOL-PIPELINE.md` for every substantial car or modeling request, even when the user supplies no reference image. The Skill must support original design from a written brief AND reference-driven modeling when images are provided. Select tools by task and verified availability rather than forcing Blender for every stage. Run independent tasks in parallel only when the runtime supports real concurrency; keep dependent stages ordered and report sequential passes honestly when concurrency is unavailable.


## Manuals 60–62 — mandatory AAA quality upgrades
- For every substantial car/vehicle, read Manual 60. Do not stop at a recognizable body shell: validate design identity, mechanical packaging, clean reflections/topology, layered materials, interior, wheel systems, motion and target-engine performance.
- For every substantial human character, read Manual 61. Validate anatomy, face, hands/feet, clothing construction, hair, topology, skinning, deformation poses and animation contacts.
- For every city/open-world scene, read Manual 62. Build a connected urban plan, believable road network, varied district architecture, detailed street-level assets, regional vegetation, environmental storytelling, coherent weather/lighting and measured performance. A few buildings beside a road do not pass as a game-ready city.
- These manuals are additive. Preserve existing source content and use relevant earlier specialist manuals; do not replace a detailed workflow with a checklist-only report.


## Manuals 63–64 — mountains, jungles, seas, boats and real audio
- For mountain, alpine, forest, jungle, coast, ocean, underwater, harbour, boat and ship production, read Manual 63 with Manuals 18, 19, 35, 39, 44 and 58. Build geographic structure, layered ecology, believable shore/water, original vessel models, buoyancy/wake tests and performance evidence.
- For game/film voices and soundscapes, read Manual 64 with Manual 32. Do not silently use a generic assistant/default voice as the character voice. Verify profile-to-provider mapping, generate actual audio files, audition them and test playable events in the target runtime.
- A Skill document cannot change the host Claude/chat voice setting. It can define the voice/audio assets used by a separate project when a compatible provider/runtime is configured.


## Manual 65 — mandatory 48+ specialist and prompt-compliance system
For every task, read Manual 65 before production. First parse the entire user brief and relevant earlier corrections into a Requirement Traceability Matrix. Assign all relevant specialist roles, verify real subagent and tool support, and execute the dependency-aware workflow. Do not silently skip any required item. If independent agents are unsupported, use sequential specialist passes and report that honestly. Finish with a row-by-row status/evidence audit. Do not claim work that has not actually been created or tested.



## Manual 66 — real asset-library discovery and intake
For every substantial 3D asset or environment task where external resources are allowed, read `66-REAL-ASSET-LIBRARY-DISCOVERY-INTAKE-AND-INTEGRATION.md` with Manual 51. Automatically delegate asset research, licence/provenance review, model inspection, texture/PBR inspection, environment/vegetation curation, character/rig review, audio curation, integration and independent QA to supported subagents. Search existing project assets and suitable catalogues, inspect actual downloadable files, verify each asset's individual licence, keep immutable originals, create an asset manifest and test the integrated result. Never treat a catalogue's name or a free download as blanket permission. If the user requests original-from-scratch/no-download work, Manual 57 overrides this acquisition route and original assets must be created instead. The manual does not mean binary assets have already been added; report actual downloaded/created files and evidence only.


## Manual 67 — multimodal perception and instruction follow-through
For EVERY task, read `67-MULTIMODAL-PERCEPTION-AND-INSTRUCTION-FOLLOW-THROUGH.md` together with Manual 65. Inventory and inspect the actual text, images, audio, video, documents and project files; verify real host capabilities before claiming perception or control. Capture every requirement and correction in a granular RTM. Follow observe → interpret → plan → act → verify → compare → correct → close. Render and visually inspect actual 3D views when vision is available; listen to actual audio when playback is available; otherwise mark the relevant QA NOT TESTED. Give real subagents complete self-contained work packages and verify their outputs. Never hallucinate unseen inputs, silently skip requirements or claim untested results. A Skill cannot add missing host capabilities.


## Manual 68 — execute real vehicle diagnostics and audio asset checks
When the user reports a wheel/vehicle bug, read `68-EXECUTION-FIRST-VEHICLE-DIAGNOSTICS-AND-AUDIO-ASSET-REALIZATION.md` with Manuals 55–56. Inspect the actual native project and reproduce the first defect before changing anything. Trace wheel axes, pivots, origins, hierarchy, transforms, drivers, constraints, path, animation/NLA, frame range and physics. Correct a versioned copy and rerun the same tests. If the project is inaccessible, mark FIX NOT STARTED and ask for the actual project file. For audio, distinguish manuals/cues from real playable files; count, inspect, licence-check and audition actual files. Never report planned audio as included audio.


## Manual 70 — bird, bridge and jet aircraft task routing
For birds, bridges or jet aircraft, read `70-BIRD-BRIDGE-JET-AIRCRAFT-NORMALS-RIGS-AND-3D-DEMO.md` with the relevant species-skeleton, vehicle, architecture, PBR, normal-mapping and QA manuals. Build separate editable demo scenes when tools are available. Bird rigs use species-appropriate bones; bridges use structural assembly hierarchies (not biological bones); jet aircraft use non-operational visual control rigs. Verify actual project files, maps, renders and tests before reporting completion.


## Manual 71 — mandatory vehicle sound integration
Whenever a vehicle is shown starting, idling, revving, moving, braking, rolling over a surface or interacting with the world, read Manual 71 with Manuals 34, 41, 64 and 68. Create actual project audio assets/events and sync them to vehicle state and wheel contact. Never substitute Claude's conversational voice, local assistant/TTS output or generic system sounds for engine/tire/mechanical SFX. If the source project or audio tools are unavailable, mark runtime integration NOT STARTED; do not claim a documentation-only fix is complete.

## Manual 72 — mandatory wheel-motion synchronization
Whenever a car's wheels spin too fast, too slowly, in the wrong direction, at the wrong rate, or independently of the car's movement, read `72-VEHICLE-WHEEL-ROLLING-KINEMATICS-AND-MOTION-SYNC.md` with Manuals 55, 56, 60 and 68. Diagnose wheel pivots, local axle axes, effective tire radius, transforms, drivers and physics state. Derive rolling from signed traveled distance divided by radius; keep steering and suspension separate; calculate per-wheel path distance in turns. Test stationary, forward, reverse, acceleration, braking, left/right turns, uneven terrain, tire audio contact and the actual 60 FPS export. If the native project is absent, mark PROJECT FIX NOT STARTED rather than claiming a documentation change fixed the car.

## Manual 73 — mandatory wheel and road visual realism
When wheel animation looks artificial or the road looks like plastic, read `73-REALISTIC-WHEEL-ANIMATION-AND-NON-PLASTIC-ROAD-SURFACING.md` with Manuals 43, 50, 60, 68 and 72. Inspect actual wheel pivots, spin timing, tire contact, suspension, steering, tread stability and render motion blur. Diagnose road roughness, dielectric/metallic setup, aggregate-scale normal detail, UV repetition, wetness masks, road geometry and lighting/reflections. Keep dry, damp and wet asphalt distinct. Validate real vehicle/road renders at wide, medium and close range, plus full 60 FPS playback. Do not claim a fix until the native scene and before/after evidence are inspected.


## New advanced character and modeling manuals — 75 and 76
For advanced human-character tasks, read Manual 75 with Manuals 02–15, 27, 37, 40, 48, 50 and 61. Use it for connected anatomy, facial identity/expression systems, sculpt-to-retopology separation, deformation-first edge flow, skin weights, corrective shapes, groom/clothing integration and Blender-to-UE5 validation.

For general modeling tasks, read Manual 76 with the relevant subject manual. Select organic sculpting, subdivision, bevel/hard-surface, Boolean, curve/sweep, CAD/NURBS, procedural Geometry Nodes or modular construction by deliverable. Require clean topology, shading, UV/bake checks, deterministic export and receiving-engine validation.

 
## Run the new production commands
In Claude Code, use `/indus-character-build` for character creation or `/indus-modeling-build` for modeling. These command files require real native Agent-tool calls when the runtime supports them; they explicitly prohibit simulated delegation. For an existing Blender scene, run the read-only structure check described in `tools/CHARACTER_SCENE_AUDIT.md`. A structural audit is not visual or animation acceptance.


## Manual 77 — mandatory general-prompt and realism enforcement
For every broad or ordinary-language 3D prompt, and whenever the user reports generic assets, weak roads, sky, trees, normal maps or too few tools, read `77-GENERAL-PROMPT-INTERPRETATION-REALISM-AND-MULTI-TOOL-QUALITY-ENFORCEMENT.md`. Infer the technical brief automatically, preserve all prior corrections, build an RTM, enforce the anti-generic gates and use every relevant tool actually available. Validate roads, normal maps, sky/clouds, vegetation and architecture with real project evidence; do not call a blockout finished.


## Manual 78 — mandatory glitch repair workflow
Whenever a model is visually realistic but glitchy, read `78-GEOMETRY-GLITCH-DIAGNOSIS-REPAIR-AND-REGRESSION-TESTING.md` with Manual 76 and the relevant subject manual. Reproduce the defect, classify its root cause, preserve the original project, make a minimal versioned fix and rerun the same test plus regression checks. Inspect topology, intersections, shading, modifiers, procedural nodes, UV/bakes, deformation and export/import. Do not hide defects with materials or camera tricks. Report actual evidence and leave untested items clearly marked.


## Manual 79 — mandatory logic and plausibility pass
For every general prompt, complete scene, procedural generation task or model that looks realistic but feels nonsensical, read `79-SEMANTIC-LOGIC-FUNCTIONAL-PLAUSIBILITY-AND-SCENE-CONSISTENCY.md`. Build a semantic scene graph and validate functional parts, structural support, scale, clearances, connectivity, material/environment fit, motion causality, navigation and scene continuity. Report visual, geometry and logic results separately.

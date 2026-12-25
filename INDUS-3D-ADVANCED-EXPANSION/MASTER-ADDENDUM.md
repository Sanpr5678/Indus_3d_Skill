# Indus 3D Studio — Master Addendum

## Priority
This addendum extends the existing Indus 3D Studio Skill. Do not delete, rewrite, rename, shrink or silently replace any original manual, workflow, schema, prompt, texture or reference asset. When instructions overlap, preserve the original material and apply the more specific technical procedure in this expansion.

## Production modes
Classify every request before acting:
- **Concept**: visual exploration; not a production asset.
- **Model**: geometry creation and topology.
- **Rig**: skeleton, controls, skinning and deformation.
- **Animation**: timed motion and state transitions.
- **Game asset**: optimized real-time mesh, materials, LODs, collision and engine export.
- **Film asset**: higher-detail geometry, shading, deformation and render pipeline.
- **Engineering visualization**: dimensionally controlled parts and assemblies.

## Universal production gates
1. Reference and requirements: define subject, scale, style, target platform, camera and deliverables.
2. Blockout: validate silhouette, proportions and scale before detail.
3. Structure: choose topology and deformation strategy appropriate to the subject.
4. Surface: UVs, texel density, texture sets and material response.
5. Motion: choose a suitable skeleton or mechanical hierarchy; never force a humanoid rig onto a different anatomy.
6. Validation: test silhouette, joints, intersections, normals, UVs, materials, performance and export.
7. Delivery: list actual files, formats, dimensions, units, limitations and tests performed.

## Tool honesty
Before claiming actual creation, inspect available tools and confirm they can create or modify the requested asset. A prompt, written plan, generated concept image or code snippet is not a finished 3D model. Report exactly what exists: for example `.blend`, `.fbx`, `.glb`, textures, animation clips or renders. If no 3D tool is connected, produce specifications or scripts only and label them accurately.

## Asset profiles
Use different requirements for:
- Deforming organic characters.
- Rigid or semi-rigid creatures.
- Mechanical props and vehicles.
- Architecture and static environments.
- Procedural or simulation-driven assets.

## Required response format
For substantial jobs report: target, assumptions, tools available, planned stages, files actually created, validation performed, unresolved issues and next action.


## Reference comparison gate
For reference-led work, read Character Studio AAA Manual 23. Record observed/inferred/designed features separately, align camera and framing before changing geometry, preserve original reference files, and save comparison boards and review notes. Use the repository `tools/compare_reference.py` utility when Pillow is available.

## Automated validation gate
For Blender projects, read Character Studio AAA Manual 24 and run `tools/blender_qa.py` on the saved project when Blender is available. Treat its JSON output as a structural audit only. Visual deformation tests, target-engine import tests, lighting review and performance profiling remain separate required checks. Audits must not mutate source scenes.


## Specialist asset routing — Manuals 25–28
- Equine assets: read Manual 25 for breed/type references, anatomy, quadruped rig, coat/groom, gait and hoof-contact validation.
- Cars and vehicles: read Manual 26 for vehicle classification, proportion blockout, body panels, wheels, interiors, pivots, PBR, LOD and engine integration.
- Humans and creatures: read Manual 27 for character taxonomy, anatomy, clothing, topology, rigging, animation and platform budgets.
- Fictional firearm-like props and katana-inspired decorative props: read Manual 28. Keep them nonfunctional visual assets; do not add real-world construction or operation details.

The universal production gates still apply: reference → blockout → structure → surface → motion → validation → verified delivery. Preserve every existing source file and checkpoint.


## VFX and simulation routing — Manual 29
For scene atmosphere, particles, weather, water, smoke/mist, fictional fire-like visuals, magical effects, trails, simulation or cinematic compositing, read Character Studio AAA Manual 29. Select Blender Geometry Nodes, supported Blender simulations and compositor, or UE5 Niagara based on the actual shot and target platform. Prototype at camera scale, layer effects intentionally, expose artist controls, validate caches/bounds/loops, profile overdraw and simulation cost, and test quality tiers on target hardware. Keep source files and dependencies; never report an uncreated or untested effect as complete.

## AAA scene direction and environment polish — Manual 30
For any scene-building or scene-polish task, read Manual 30 alongside Manual 20. Establish the art direction and reference board, prove the greybox and camera composition before detail, build macro/meso/micro layers, use purposeful set dressing and material breakup, light with motivated sources, and validate camera routes, gameplay scale and target performance. Use Manuals 18/19 for atmosphere and vegetation, Manual 23 for reference comparisons and Manual 29 for VFX. Preserve original project files and distinguish a concept from a verified scene deliverable.

## Automatic feature and technique orchestration — Manual 31
Read Character Studio AAA Manual 31 for every task, regardless of subject. Automatically detect geometry/scan, material, lighting/shadow/reflection, vegetation, water/weather, VFX, motion/camera, optimization and export requirements. Choose Blender, UE5 or a combined pipeline based on actual availability and the deliverable. The user describes the result; the assistant owns the technical feature selection. Do not blindly enable every effect: select contextually, prototype, profile and verify. Clearly report what was implemented, approximated, skipped or unavailable.


## Voice casting and audio production — Manual 32
For film, game and animation work, automatically detect dialogue, narration, SFX, ambience, music, localization and lip-sync needs. Use Character Studio AAA Manual 32 and the `voice-catalog/indus-voice-profiles.json` catalogue (100 Indian + 115 international internal casting profiles). Select by character, language, accent and performance. Internal profile IDs are not TTS provider API IDs; verify real IDs from the connected provider before audio generation. Keep character voice continuity, audition before bulk generation, and validate sync/mix/export.


## Texture fidelity, physics, audio and interaction logic — Manual 33
For texture packs, close-up assets, water, detailed props/characters, hair/headwear, environmental audio or gameplay interactions, read Character Studio AAA Manual 33. Keep supplied source images and project assets immutable; put generated derivatives in separate folders. Diagnose blur through the complete texture pipeline rather than upscaling blindly. Distinguish true fluid/physics simulation from shader-only visual effects. Build layered, surface-aware audio and explicit event/state-driven interactions; validate each system and the combined target-engine project.


## Comprehensive game and film sound-effects library — Manual 34
For every film, game, animation and cinematic task, read Character Studio AAA Manual 34 alongside Manual 32 (voice/audio production) and Manual 33 (soundscape/interaction logic). Detect all relevant sound sources rather than stopping at generic ambience. Include vehicle states, animal/horse movement, character Foley, material interactions, fictional game/film prop effects, world ambience, UI, crowds and cinematic transitions. Use event-driven triggers and variation, preserve source recordings, track licenses, and report actual audio files separately from cue/event definitions.


## Map intelligence and procedural world building — Manual 35
For every map, open-world, game-level, terrain, city, village, forest, road, river, satellite-reference or vegetation-heavy task, read Character Studio AAA Manual 35. Analyze reference geography and spatial structure before modeling; label measured, estimated and artist-designed information; verify GIS data coordinate systems and licenses; and build terrain, transport networks, water, architecture, biomes, navigation landmarks and surface materials as coherent systems. Use the 100+ tree-entry library and species-aware biome placement when required. Combine Blender authoring with UE5 Landscape/Foliage/PCG/World Partition where actually supported. Preserve original files and source imagery, profile the target device, and report verified unique assets separately from planned library entries.


## Multi-tool orchestration and scene-aware tool selection — Manual 36
For every substantial scene, read Character Studio AAA Manual 36. Analyze the complete scene and build a requirement-to-tool matrix before production. Discover actual tool availability and controllability; select every relevant tool/technique without an arbitrary maximum; combine multiple tools in one scene when needed; and coordinate parallel tasks and dependency order. Automatically detect PBR/material, geometry, terrain, foliage, lighting, water, VFX, physics, animation, audio, compositing, optimization and QA needs. Do not force irrelevant tools or claim uninstalled/unavailable features. Preserve original files, validate tool handoffs and report actual usage.

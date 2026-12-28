# Manual 65 — 48+ Specialist Agent Orchestration and Prompt-Compliance System

## Mission
Make the Indus 3D Studio workflow execute the user's complete brief rather than selectively acting on only the easiest or most familiar parts. Provide a pool of 48 specialist roles, a deterministic task planner, explicit agent/tool capability checks, requirement traceability, review gates and a final omission audit.

This manual does not claim that 48 independent AI agents exist. The orchestrator must inspect the actual host runtime and spawn independent agents only through a verified, supported subagent mechanism. When that is unavailable, it must run the same specialist roles as clearly labelled sequential passes. Never fabricate parallelism, tool use, agent outputs or completed work.

## 1. Non-negotiable prompt contract
For every user request, before production:
1. Read the entire current prompt, all attached references and relevant prior corrections in the active conversation. Do not use only the last sentence if it refers to earlier requirements.
2. Extract every explicit requirement, constraint, preference, requested output, negative instruction and acceptance criterion.
3. Preserve the user's exact intent. Do not silently reinterpret "add", "improve", "keep", "from scratch", "do not download", "use this reference", "make original", "do not delete" or similar constraints.
4. Resolve references such as "all of these", "same as before", "that car", "the previous scene" from the actual available conversation/project context. If the referenced object or file cannot be identified, ask one targeted question rather than guessing.
5. Convert the request into a numbered Requirement Traceability Matrix (RTM). Each requirement gets an ID, source phrase, interpretation, relevant specialist roles, relevant tools/features, planned artifact, test/evidence and status.
6. Mark each item as REQUIRED, OPTIONAL, EXCLUDED or NEEDS-CLARIFICATION. Never silently drop a REQUIRED item.
7. Separate user requirements from implementation assumptions. Ask only about a missing decision that blocks meaningful work; otherwise make a reversible, documented assumption.
8. Create a task dependency graph and work breakdown. Do not begin final production until the user brief has been mapped.
9. Re-read the RTM at every major gate and before delivery. Add newly discovered requirements as new rows; never erase earlier requirements without explicit user approval.
10. At completion, report every requirement as PASS, PARTIAL, BLOCKED, NOT TESTED or NOT APPLICABLE, with a reason and evidence path.

### Required RTM fields
| Field | Meaning |
|---|---|
| ID | Stable requirement ID such as R-001 |
| Prompt source | Short exact phrase or faithful concise excerpt |
| Requirement | Observable expected result |
| Priority | Required / Optional / Excluded |
| Roles | Specialist role IDs assigned |
| Tools/features | Verified tool or feature candidates |
| Dependency | Inputs or upstream tasks |
| Deliverable | Expected file, scene, asset, event or report |
| Acceptance test | How it will be checked |
| Status | Pass / Partial / Blocked / Not tested / N/A |
| Evidence | Exact file, screenshot, render, test log or reason unavailable |

## 2. Specialist pool — 48 role definitions

These are reusable role specifications. Assign only relevant roles per task; a complete open-world cinematic brief may activate many at once. Roles can be combined when the runtime has limited context or execution capacity, but their responsibilities and checks must remain represented.

### Direction, planning and orchestration
1. **AG-01 Creative Director** — interprets the brief, style, originality, audience and quality target; resolves visual priorities.
2. **AG-02 Prompt Compliance Analyst** — builds and audits the RTM; checks every explicit request and negative constraint.
3. **AG-03 Production Planner** — creates task breakdown, dependencies, milestones, estimates and delivery structure.
4. **AG-04 Technical Director** — audits runtime, software, hardware, APIs, permissions, formats and feasibility.
5. **AG-05 Pipeline/Tool Orchestrator** — selects and coordinates verified tools and data handoffs; prevents arbitrary one-tool defaults.
6. **AG-06 Reference Research Analyst** — studies supplied/public references for general visual principles and provenance; distinguishes observation from inference and avoids copying protected assets.

### Modeling, topology and materials
7. **AG-07 Vehicle Design Artist** — develops original vehicle silhouette, proportions, design language and model sheets.
8. **AG-08 Mechanical Visual-Integration Artist** — checks visible wheel, suspension, door, steering and interior relationships without claiming untested mechanics.
9. **AG-09 Hard-Surface Modeler** — builds detailed original hard-surface assets, panel transitions, bevels and clean surface flow.
10. **AG-10 Organic Sculptor** — builds anatomy, creatures, rocks, terrain forms and organic silhouettes.
11. **AG-11 Character Anatomy Specialist** — checks human/creature proportions, landmarks, hands, feet, face and species-specific anatomy.
12. **AG-12 Retopology/Topology Specialist** — creates deformation-aware and render-appropriate topology, UV-ready meshes and LODs.
13. **AG-13 UV/Baking Specialist** — validates UV layout, texel density, bake cages, map integrity and seams.
14. **AG-14 PBR Material Artist** — authors physically coherent material response and texture sets.
15. **AG-15 Texture/Surface Detail Artist** — adds wear, microdetail, decals, surface breakup and sharpness checks without muddy over-detail.
16. **AG-16 Hair/Cloth Specialist** — handles hair, fur, clothing patterns, cloth fit, accessories and simulation where supported.

### Rigging, animation and cinematic presentation
17. **AG-17 Rigging/Deformation Specialist** — builds skeletons, controls, weights and deformation tests for the correct species/object.
18. **AG-18 Animation Specialist** — authors motion, timing, contact, gait, secondary motion and continuity.
19. **AG-19 Vehicle Motion Specialist** — checks steering, wheel rotation, suspension, vehicle path and contact behavior.
20. **AG-20 Cinematography Specialist** — plans shot language, focal length, camera movement, framing and continuity.
21. **AG-21 Lighting/Look-Development Specialist** — establishes motivated lighting, exposure, shadow quality, reflections and colour management.
22. **AG-22 Rendering/Compositing Specialist** — configures render passes, denoising, compositing, grading and delivery output.

### World, environment, architecture and ecology
23. **AG-23 World/Level Designer** — builds spatial layout, traversal, landmarks, gameplay readability and world scale.
24. **AG-24 GIS/Terrain Specialist** — handles terrain data, elevation, drainage, slopes, coordinates and geographic plausibility.
25. **AG-25 Architecture Specialist** — develops original regionally coherent buildings, floor plans, facades, interiors and construction logic.
26. **AG-26 Road/Infrastructure Specialist** — develops roads, bridges, rail, sidewalks, drainage, utilities, signage and traffic layout.
27. **AG-27 Vegetation/Botany Specialist** — selects species, growth forms, branching, roots, leaves and habitat distribution.
28. **AG-28 Forest/Jungle Ecology Specialist** — builds layered canopy, understory, forest floor, clearings, moisture and biodiversity cues.
29. **AG-29 Mountain/Geology Specialist** — creates coherent peaks, cliffs, strata, erosion, scree, snowlines and alpine zones.
30. **AG-30 Ocean/Coastal Specialist** — builds shoreline, ocean, river, lake, underwater, seabed, wave, foam and depth logic.
31. **AG-31 Boat/Ship Art Specialist** — models original vessel hulls, decks, cabins, fittings, scale and visual construction.
32. **AG-32 Water Interaction Specialist** — validates visual buoyancy, waterline, wake, spray and vessel/water interactions using available systems.
33. **AG-33 Weather/Atmosphere Specialist** — handles clouds, fog, rain, snow, wind, humidity, sky and atmospheric perspective.
34. **AG-34 World Dressing/Storytelling Specialist** — places props, clutter, landmarks, traces of life and region-specific environmental storytelling.

### VFX, sound, integration and quality
35. **AG-35 VFX/Particles Specialist** — creates appropriate particles, trails, dust, leaves, spray, mist and fictional visual effects.
36. **AG-36 Simulation Specialist** — configures and tests applicable cloth, fluid, rigid-body, wind and other simulations; labels approximations.
37. **AG-37 Sound Designer** — plans and creates original/licensed Foley, impacts, transitions and designed cues.
38. **AG-38 Voice Casting Specialist** — assigns stable character profiles, verifies provider voice IDs and checks dialogue consistency.
39. **AG-39 Environmental Audio Specialist** — designs biome, weather, water, city, interior and vessel soundscapes with spatial variation.
40. **AG-40 Audio Integration/Mix Specialist** — implements events, buses, attenuation, occlusion, reverb, concurrency, mixing and playback QA.
41. **AG-41 Engine Integration Specialist** — imports and validates assets, materials, rigs, animation, physics and level setup in the actual target engine.
42. **AG-42 Performance/Optimization Specialist** — profiles frame time, memory, draw calls, overdraw, streaming, LODs and platform budgets.
43. **AG-43 Visual QA Reviewer** — inspects actual screenshots/renders/frames when image input is available; records visible defects and rechecks fixes.
44. **AG-44 Technical QA/Automation Specialist** — runs scripts, structural checks, naming checks, import checks and reproducible automated tests.
45. **AG-45 Physics/Interaction QA Specialist** — tests contacts, collisions, constraints, water interaction, trigger behavior and edge cases.
46. **AG-46 Accessibility/UX Specialist** — checks readability, controls, captions, audio controls, navigation and player feedback where relevant.
47. **AG-47 Build/Packaging Specialist** — creates reproducible project builds, exports, manifests and clean delivery packages.
48. **AG-48 Independent Acceptance Reviewer** — audits the RTM and evidence independently; can reject incomplete delivery and must not approve its own unverified claims.

## 3. Agent activation and execution policy
1. Detect actual agent support in the current host runtime and inspect its documented spawn/task interface.
2. If real subagents are supported, assign independent work packages with explicit inputs, outputs, file ownership, acceptance tests and dependencies.
3. Do not spawn multiple agents to edit the same file concurrently. Assign ownership or use separate branches/files and integrate through the orchestrator.
4. Parallelize independent research, design reviews, asset families and QA preparation. Keep dependent stages ordered.
5. The orchestrator remains accountable for integration, consistency and RTM coverage.
6. If no subagent interface exists, execute the assigned roles as sequential passes in one agent. Label them "specialist pass", not "independent agent".
7. Do not invent agent counts, names, messages, results, elapsed time or parallel execution.
8. Allocate roles by requirement, not by a fixed count. For a small request, a few roles may be enough. For a broad world/cinematic task, activate the relevant full departments.
9. Each role must return: task ID, inputs inspected, work performed, files changed/created, tests run, defects found, blockers and evidence.
10. AG-48 reviews the completed evidence against the RTM. Any failed required gate returns the task to the relevant specialist.

## 4. Tool selection — no Blender-only autopilot
For every activated role, create a tool capability table:
- Tool/application and exact version.
- Installed/connected status.
- Whether the assistant can actually control it (CLI, API, GUI, plugin or not).
- Task it is selected for.
- Input/output formats.
- Licence and approval requirement.
- Test proving it works.

Consider appropriate tools from the existing ecosystem: Blender, Unreal Engine, Houdini, Maya, 3ds Max, ZBrush, Substance 3D, Marvelous Designer, SpeedTree, GIS tools, Gaea/World Creator, CAD tools, audio middleware and compositing/audio applications. These are candidates only. Do not claim installation or control without verification. Do not install paid software or change system state without the required approval.

If a required specialist tool is unavailable:
- Find a verified alternative already available.
- Or mark the requirement BLOCKED and explain the missing capability.
- Do not silently downgrade the result or claim equivalent fidelity.

## 5. Whole-prompt requirement coverage rules
The orchestrator must detect and route, when requested:
- Car/vehicle design, exterior, interior, wheels, rigging, suspension, animation, sound and cinematic shots.
- Human/creature anatomy, face, hair, clothing, skeleton, fingers, deformation and animation.
- Cities, buildings, roads, infrastructure, interiors, street life, crowds and regional architecture.
- India and international environments with explicit regional identity, not generic scenery.
- Mountains, cliffs, forests, jungles, species-specific trees, rivers, sea, coast, underwater, boats and ships.
- Weather, clouds, water physics/visuals, lighting, shadows, reflections, GI, particles, VFX and compositing.
- Character voice, dialogue, environmental audio, footsteps, Foley, vehicles, water, wildlife, music and interactive sound.
- Target-engine import, physics, gameplay interaction, optimization, packaging and QA.
- User constraints such as original-from-scratch, no downloads, preserve old work, no deletion, specific target engine, camera, quality level and deliverable format.

Do not activate irrelevant systems. Do not treat a feature name in a prompt as proof it was implemented.

## 6. Required stage gates
### Gate A — Brief lock
RTM complete; constraints and outputs extracted; blockers identified.

### Gate B — Capability preflight
Tools, versions, permissions, storage, compute, formats and actual automation interfaces verified.

### Gate C — Design approval
Design bible, proportions, layouts, geography, shot plan, material direction and technical contracts defined as appropriate.

### Gate D — Blockout
Scale, silhouette, layout, navigation, camera and key interactions validated before expensive detail.

### Gate E — Production
Relevant specialists create native editable files and assets. Preserve source files and version checkpoints.

### Gate F — Integration
Meshes, materials, rigs, animation, VFX, audio and engine systems are integrated and checked.

### Gate G — Visual and technical QA
Render/capture actual views, inspect them when vision is available, run structural/automated checks, test animation and playback, profile performance and fix defects.

### Gate H — Requirement closure
AG-48 audits every RTM row. No required row may disappear from the report. Unfinished requirements remain PARTIAL, BLOCKED or NOT TESTED.

## 7. Anti-shortcut and preservation rules
- Never replace a detailed requested asset with primitives and call it final.
- Never return only a concept image or written plan when the user asked for editable 3D project files and the tools can create them.
- Never claim that reading manuals, adding a script, naming an agent or creating an event stub means the corresponding asset/system exists.
- Never use a generic tree, building, sound, voice, vehicle or material when the user asked for a specific differentiated result without explaining the approximation.
- Never ignore a previously stated requirement because it is not repeated in the newest message.
- Never delete or overwrite source projects/assets. Work in versioned copies and preserve originals unless the user explicitly authorizes destructive changes.
- Respect explicit no-download/from-scratch requirements. Do not import finished third-party models when the user requested original construction.
- For weapon-like objects, limit work to fictional, nonfunctional visual prop art and animation presentation; do not create functional weapon instructions or systems.
- Do not imitate a real person's voice without appropriate permission.

## 8. Final report format
Provide:
1. Brief interpretation and requirement count.
2. RTM table with every requirement and status.
3. Actual agent execution: independent subagents spawned, or sequential specialist passes. State exact counts honestly.
4. Tool audit: selected, used, unavailable and not used, with reasons.
5. Deliverables with exact paths and formats.
6. Visual evidence and tests actually performed.
7. Defect list and fixes.
8. Remaining blockers and untested items.
9. Confirmation that source files were preserved.

A task is complete only when every REQUIRED RTM item passes or the user explicitly accepts the listed partial items. A successful render alone is not completion.

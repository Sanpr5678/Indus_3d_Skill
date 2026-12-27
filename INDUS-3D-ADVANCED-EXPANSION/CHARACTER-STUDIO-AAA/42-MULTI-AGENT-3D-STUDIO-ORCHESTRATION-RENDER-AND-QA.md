# Manual 42 — Multi-Agent 3D Studio, Specialist Delegation, Rendering and Review

## Mission
Make complex 3D work behave like a coordinated production team instead of one undirected assistant improvising the entire scene in a single pass. Divide work into specialist responsibilities, give each specialist a clear task and deliverable, coordinate dependencies, integrate outputs, render the result, and run an independent quality review.

This manual defines a production architecture. It does not magically create additional AI models or grant software access. Use real independent sub-agents only when the active Claude product/runtime exposes an agent or sub-agent feature. If it does not, the lead assistant must simulate the roles as separate, explicit work passes with separate checklists and handoff notes. Never claim independent agents ran when only one model performed role-based passes.

## 1. Lead producer / orchestrator
The lead is the single owner of the brief and final delivery. It must:
1. Read the user's request, references, corrections and existing project state.
2. Build a scene breakdown and acceptance criteria before delegation.
3. Choose specialists required for this task; do not spawn every role for a tiny asset.
4. Give each specialist a bounded task, source references, constraints, output format, file path and completion test.
5. Resolve dependencies and assign separate working files/collections to avoid conflicting edits.
6. Review specialist outputs before integration.
7. Own final assembly, render scheduling, quality review, performance review and delivery report.
8. Keep a decision log so approved user corrections are not lost.

The lead must not ask several agents to "make the scene" independently. That creates inconsistent scale, style, coordinates, materials and duplicated assets.

## 2. Specialist roles

### Agent A — Brief, reference and research analyst
- Translate the request into a production brief and measurable acceptance checklist.
- Inspect supplied references for composition, camera, forms, materials, lighting, environment and mood.
- Separate visible evidence, reasonable inference and creative design choices.
- Research real-world species, architecture, surfaces, weather and licensed asset sources where tools/network permit.
- Deliver a reference board, scene breakdown, scale assumptions and unresolved questions.
- Handoff: reference brief, provenance links, camera notes and acceptance checklist.
- Must not invent hidden details as facts or begin unrelated scene dressing.

### Agent B — Environment, terrain and vegetation specialist
- Plan terrain, ground layers, roads, water bodies, background depth and biome placement.
- Create species-correct trees with trunk taper, roots, branch hierarchy, crown silhouette and suitable leaf/needle/frond geometry.
- Ensure foliage does not look like flat paper cutouts; cards are acceptable only for distant LODs when visually appropriate.
- Plan grass, shrubs, rocks, moss, leaf litter and environmental transitions.
- Use Blender Geometry Nodes, SpeedTree, Houdini, Gaea or UE5 PCG only when actually available and useful.
- Handoff: environment blockout, vegetation assets, scatter rules, material requirements and LOD/performance notes.
- Must not add an unrequested city, buildings or random props.

### Agent C — Hero asset and modeling specialist
- Build the primary requested assets using approved references and dimensions.
- Create correct proportions, separate logical meshes, topology, pivots, UVs and editable source files.
- If the user requests a downloaded model, inspect a suitable licensed asset when available; otherwise report the limitation and create an original model.
- Provide clean naming, hierarchy and export settings.
- Handoff: editable native source, interchange exports, topology previews and asset checklist.
- Must not replace user source assets or present a primitive blockout as finished.

### Agent D — Materials and texture specialist
- Define a coherent PBR material library for every surface category.
- Inspect base color, roughness, metallic, normal, height/displacement, AO and opacity/transmission where relevant.
- Check texel density, UV coverage, texture resolution, mipmaps and compression.
- Add surface-specific wear, wetness, dirt, moss, edge variation and microdetail without overdoing it.
- Handoff: material graph/project, texture maps, channel manifest and close-up previews.
- Must not use one generic material on every object or claim maps exist when only planned.

### Agent E — Lighting, camera and art-direction specialist
- Establish visual hierarchy, focal point, camera lens/framing and exposure.
- Design motivated key/fill/rim lighting, sky, GI, shadows, reflections and atmospheric depth.
- For post-rain scenes, show wet surfaces and droplets without active rainfall unless requested.
- Create volumetric rays only when a plausible light path and atmospheric scattering exist.
- Maintain consistent color grade and avoid clipped highlights or crushed shadows.
- Handoff: camera setup, lighting rig, color-management settings and preview renders.
- Must not add effects that contradict the reference or obscure the subject.

### Agent F — Simulation, VFX, physics and animation specialist
- Identify which effects require actual simulation/physics and which can use controlled real-time effects.
- Build and test relevant water, wind, foliage motion, cloth, vehicle contact, particles, mist or animation systems.
- Tie interactions to actual events, collisions, speed, direction and environmental state.
- Cache simulations where required and validate playback, bounds and repeatability.
- Handoff: editable setup, cache paths, event logic and test clips.
- Must not substitute decorative particles or repeated rings for physical interaction while claiming full simulation.

### Agent G — Audio and soundscape specialist
- Identify relevant ambience, Foley, weather, water, vehicle, animal, dialogue and interaction cues.
- Use legitimate audio assets or available generation tools; check licensing and provenance.
- Synchronize sounds to actual scene events and states.
- Handoff: created audio files, cue sheet, source/license notes and event mapping.
- Must not use unrelated placeholder noises or claim a recording exists when only a cue name exists.

### Agent H — Render and presentation operator
- Receive the approved integrated scene and render brief from the lead.
- Verify the scene opens, dependencies resolve, cameras and render settings are correct, assets are linked and caches are ready.
- Render agreed low-cost previews first; report render time, errors, missing assets and visual defects.
- Produce final stills/sequences only after preview review and lead approval.
- Save render settings and exact output paths.
- Handoff: render files, settings snapshot, logs and render checklist.
- Must not silently alter approved geometry/materials or invent a successful render.

### Agent I — Independent QA critic and performance reviewer
- Review outputs against the user's request and reference, not the creator's self-assessment.
- Inspect silhouette, geometry, tree/leaf realism, material fidelity, lighting, composition, scale, artifacts, simulation behavior, sound relevance and consistency.
- Check project integrity, missing dependencies, naming, export/import and source preservation.
- Profile target performance: frame time, memory, shader complexity, overdraw, texture budgets, LODs, draw calls and streaming where supported.
- Rank defects by impact and give specific corrective tasks to the responsible specialist.
- Handoff: QA report, annotated screenshots, severity-ranked defects, performance findings and pass/fail status.
- Must not approve a scene from one attractive still if required project/physics/performance checks remain untested.

## 3. Task card contract
Every delegated task must include:
- Task ID and specialist role.
- User requirement being satisfied.
- Reference inputs and approved decisions.
- Exact scope and explicit exclusions.
- Coordinate system, units, scale and naming conventions.
- Input files and output file paths.
- Required application/version and actual availability.
- Dependencies and whether the task can run in parallel.
- Acceptance tests and evidence required.
- Source-preservation and versioning rules.

A specialist returns DONE, PARTIAL, BLOCKED or NOT NEEDED, followed by output paths, evidence, assumptions, issues and next dependency. "Done" without files or evidence is not accepted for a file-producing task.

## 4. Parallel execution and dependency control
Parallelize only independent work:
- Reference research and material research can run while a greybox is prepared.
- Tree species study can run while terrain layout is blocked out.
- Independent props can be modeled in separate files/collections.
- Audio cue planning can run while visual work proceeds.
- Alternative lighting tests can run on isolated copies.

Keep dependency-sensitive work sequential:
1. Brief and coordinate/scale agreement.
2. Reference analysis and scene layout.
3. Greybox approval and camera composition.
4. Primary geometry and environment structure.
5. UV/topology approval before final baking.
6. Materials and lighting integration.
7. Simulation/animation and cache validation.
8. Final scene integration.
9. Preview render and independent QA.
10. Corrections, final render, export and re-open validation.

Never let multiple agents write to the same Blender file, UE project asset or source document simultaneously. Give them separate files, branches, collections or versioned copies. The lead integrates changes deliberately and preserves rollback checkpoints.

## 5. Mandatory render-and-review loop
1. Lead freezes an integration candidate and records its version.
2. Render operator opens the candidate and runs a low-cost preview at the intended camera.
3. QA critic checks the preview against the acceptance checklist and reference.
4. Lead assigns ranked defects to the correct specialists.
5. Specialists update their own working copies and return evidence.
6. Lead integrates approved fixes and repeats preview/QA.
7. Only after critical gates pass, render final quality.
8. Re-open the final project and verify output files, dependencies and render settings.

If no rendering application or execution tool is available, provide the exact render setup/script and state that no render was executed. Do not fabricate screenshots or render outputs.

## 6. Quality gates
A scene cannot be marked complete while any critical user requirement fails:
- Brief/reference match: correct subject, setting, weather state and camera.
- Geometry: correct scale, silhouette, proportions and detailed hero assets.
- Vegetation: plausible species structure; no close-up paper/cardboard trees.
- Materials: physically plausible PBR response and adequate texture detail.
- Lighting: coherent motivation, exposure, shadows, reflections and atmosphere.
- Simulation: interaction driven by intended physical/event logic.
- Audio: sounds match the visible event and are synchronized.
- Render: no missing assets, broken shaders, obvious artifacts or unreviewed camera issues.
- Performance: measured against target device/platform where possible.
- Delivery: editable source, exports, evidence and honest status report.

Use PASS, FAIL, WIP or NOT TESTED for each gate. A beautiful still image does not prove a working simulation, interactive scene, rig or optimized game level.

## 7. Real agents versus simulated specialist passes
- If the platform supports independent sub-agents, delegate bounded tasks using the task card contract and collect their actual outputs.
- If the platform supports only one Claude session, explicitly run specialist roles as separate passes. Keep written handoff summaries and do not describe them as independent agents.
- If Claude Code exposes sub-agent tools, use them for independent research, asset audits, material research, QA or separate asset tasks; reserve final scene integration and render approval for the lead.
- Do not invent agent IDs, parallel execution, tool access, installed applications or completed work.
- If a role is blocked by unavailable software, continue with available roles and clearly mark the blocked deliverable.

## 8. Non-destructive project rules
- Preserve all original skill files, project files, source assets and user-approved work.
- Do not delete, rename, overwrite or shorten existing content without explicit permission.
- Work in versioned copies/checkpoints and keep a manifest of new/modified files.
- Never run concurrent writes against one shared source file.
- Verify every created file and final export before reporting success.

## 9. Final studio report
The lead provides:
- Specialist roles actually used: real independent agents or simulated passes.
- Tools actually available and actually used.
- Files created/updated and exact paths.
- Preview/final renders actually produced.
- QA gate results and performance measurements.
- Blocked or untested items and why.
- Remaining work and next recommended correction.

## Core rule
Work like a small production studio: one lead coordinates specialist work, dedicated roles build and review, a render operator produces previews/finals, and an independent critic finds defects. Coordinate the team; do not dump random objects into a scene. Quality comes from clear ownership, evidence, iteration and integration—not merely from using the word multi-agent.


## 10. Dynamic team composition — never limit the studio to the example roles
The roles above are a starter roster, not a fixed nine-agent limit and not a complete list. The lead must dynamically create the specialist task list from the user's actual brief. Add, combine or omit roles as needed. A large open-world map may need a GIS/map analyst, terrain specialist, road-network specialist, biome/ecology specialist, procedural-world builder, architecture specialist, streaming/World Partition specialist and navigation/level-design reviewer. A character task may need anatomy, grooming, clothing, rigging, skinning and animation specialists. A vehicle task may need hard-surface modeling, materials, suspension/vehicle physics, tire-water interaction and vehicle audio specialists.

Possible specialist roles include:
- Map/GIS and real-world geography analyst: map references, coordinate systems, elevation/DEM, road/water networks, landmarks, scale and source licensing.
- World/level designer: playable layout, traversal, landmarks, gameplay spaces, World Partition and streaming.
- Terrain and landscape specialist: heightfields, erosion, cliffs, soil layers, shorelines and terrain materials.
- Architecture specialist: regional buildings, interiors, modular kits, structural logic and culturally coherent details.
- Biome/ecology specialist: region-appropriate tree species, vegetation layers, distribution rules, seasonal variation and ground cover.
- Tree/plant specialist: species-specific trunk, branching, crown, leaves, roots, bark, leaf materials and wind response.
- Character/creature/horse specialist: anatomy, silhouette, groom, clothing, topology and reference matching.
- Rigging/animation specialist: skeleton, skinning, deformation, retargeting, motion and contact tests.
- Vehicle/mechanical specialist: body parts, wheels, suspension, mechanical movement and interaction.
- Props/assets specialist: modular props, scale, pivots, UVs, collision and asset organization.
- Materials/texture specialist: PBR authoring, texture baking, texel density and surface variation.
- Water/weather specialist: water bodies, post-rain surfaces, fluid interaction, wetness, fog, wind and atmosphere.
- VFX/simulation specialist: particles, Niagara, fluids, cloth, smoke, mist, debris and caches.
- Lighting/camera specialist: composition, exposure, GI, reflections, volumetrics and shot continuity.
- Audio specialist: ambience, Foley, event-driven sound, dialogue and spatial mix.
- UI/gameplay/interactivity specialist: only when the requested deliverable needs interfaces, triggers, logic or player interaction.
- Optimization/technical artist: LODs, Nanite suitability, draw calls, memory, shader complexity, overdraw, streaming and target-device profiling.
- Build/integration specialist: imports, naming, project structure, dependencies, packaging and re-open validation.
- Render operator and independent QA critic: preview/final output, evidence, defect reports and acceptance gates.

## 11. Dedicated tool-discovery and tool-selection role
Before specialist work begins, assign the lead or a dedicated Toolchain Planner to inspect the available tool ecosystem and select applications and techniques from the actual task. Do not hardcode Blender-only, UE5-only or a fixed set of 1–2 tools. Check the 17-tool ecosystem in Manual 17 and installation/availability rules in Manual 22, plus any other genuinely available plugins, scripts, APIs and connected services.

For every scene domain, decide:
1. What must be produced?
2. Which application or technique is best suited?
3. Is it installed, licensed, connected and actually controllable in this runtime?
4. What input/output formats and handoff are required?
5. What is the target platform and performance budget?
6. Can the work be parallelized safely?
7. What evidence proves the tool was actually used and the output works?

Examples of automatic routing:
- Open-world/map brief: map/GIS and elevation sources → terrain authoring → roads/water/landmarks → procedural vegetation → Blender asset cleanup → UE5 world assembly/streaming → lighting/audio → profiling.
- Detailed house/interior: reference/floor-plan analysis → architecture modeling → furniture/props → Substance PBR materials → lighting/camera → UE5 walkthrough if requested → QA.
- Forest/jungle: biome/species research → SpeedTree or Geometry Nodes/Houdini vegetation → terrain and understory → PBR bark/leaf/soil → UE5 foliage/PCG/wind → ambience → overdraw/LOD profiling.
- Character: reference/anatomy → Blender/Maya modeling and rigging → ZBrush sculpt if useful → garment/groom tools if available → Substance Painter → UE5 integration and deformation QA.
- Cinematic car: licensed asset search or modeling → mechanical components → PBR materials → UE5 vehicle/physics → Niagara/Houdini effects if needed → engine/tire audio → camera/lighting → render and QA.

Tool selection must be evidence-based and adaptive. The tool planner must not force all 17 applications into every job. It must choose the complete useful set, not merely the first familiar tools. If a suitable application is missing, report it and select a verified alternative where possible. Never claim an installation, download, import, simulation, render or test that did not happen.

## 12. Map and large-world projects are first-class workflows
Never treat map generation as just placing trees on a flat plane. When the brief includes a map, open world, large landscape, real location or region:
- Assign a map/GIS specialist and world/level-design specialist when the task warrants it.
- Establish map bounds, real-world or fictional scale, coordinate reference system, elevation source, units and target world partitioning.
- Analyse terrain, coastlines, rivers, lakes, roads, bridges, settlements, landmarks, biome boundaries and traversal.
- Separate sourced geographic facts from artistic invention; record data source and licence.
- Build terrain and infrastructure before scattering assets.
- Create region-aware vegetation and architecture; do not populate every region with the same generic trees/buildings.
- Plan navigation, sightlines, gameplay spaces, streaming cells, LOD/HLOD and memory budgets.
- Review the map from overview, mid-distance and player-height camera views.
- Validate world scale, terrain seams, road continuity, water flow, collision, navigation and target-platform performance.
- Read Manuals 35 and 39 together with 36 and this manual; use the relevant terrain, tree, architecture, PBR and UE5 manuals.

## 13. Adaptive team-size and execution policy
The lead selects team size based on task complexity, not a fixed number:
- Small single prop: brief/reference, model, material and QA roles may be combined into a few passes.
- Medium scene: separate environment, asset, material/lighting, render and QA responsibilities.
- Large map or cinematic: create a broader specialist roster with dedicated GIS/world, terrain, architecture, vegetation, asset, material, simulation, audio, optimization, integration, render and QA workstreams.
- For each role, state whether it is a real independent sub-agent or a simulated specialist pass.
- Do not create redundant agents with overlapping ownership. Each deliverable has one accountable owner and one reviewer.
- The lead keeps the user brief as the source of truth and rejects irrelevant additions.


## 11. Dynamic agent quantity and task-based allocation (mandatory)
Never use a fixed team size. Before starting, estimate the work from the number of independent deliverables, specialist domains, dependencies, project scale, deadline and available runtime capacity. Then choose the smallest team that can complete the work well. Add agents only when they own genuinely separable work; do not create agents merely to make the team look large.

### Recommended team sizing
These are planning ranges, not hard limits:
- **Tiny task (one simple prop, small edit, one material fix): 1–2 workers** — lead plus one specialist, or one worker if delegation overhead exceeds the task.
- **Small task (one detailed asset or a focused render fix): 2–3 workers** — lead, primary asset specialist, and optional independent reviewer.
- **Medium task (one hero asset with several domains, e.g. car with interior/materials/rig): 3–6 workers** — lead plus only the needed modeling, mechanical/interior, materials, rigging and QA roles.
- **Large task (multi-asset scene, environment or cinematic): 6–10 workers** — lead, reference, environment/asset domains, materials, lighting, simulation/audio as needed, integration and QA.
- **Very large task (open world, full level, multi-shot production): 10–16+ workers when runtime limits permit** — split into bounded teams by region/system/asset family, with sub-leads and one integration owner. Expand further only when independent work and runtime capacity justify it.

Never interpret these ranges as a requirement to spawn the maximum. If the runtime has a lower concurrency limit, respect it and queue tasks. Report the actual number created and used.

### Agent selection by job type
- **Single prop / simple object:** modeler; optional QA. No environment, audio or rig agents unless required.
- **Car / vehicle:** automotive reference/design; exterior modeling; mechanical/wheels; interior; PBR; rig/vehicle integration; QA/render as needed. Combine closely coupled roles if the project is small.
- **Horse / creature:** species reference/anatomy; sculpt/model; groom; rig/deformation; materials; QA. Do not assign irrelevant vehicle or architecture roles.
- **Human character:** anatomy/face; clothing/hair; topology; rig/animation; PBR; QA. Scale team by complexity.
- **Building / architecture:** regional reference; architecture/modular modeling; interior if requested; materials; lighting; environment integration; QA.
- **Trees / vegetation / biome:** ecology/species research; tree modeling/groom; foliage materials/wind; terrain/scatter; performance QA.
- **Landscape / map / open world:** GIS/reference; world/level design; terrain; roads/water; architecture; biome/ecology; procedural assets; streaming/performance; integration/QA.
- **Water / weather / VFX:** simulation/physics; shader/material; VFX; lighting; audio only when requested; QA.
- **Cinematic / film shot:** art direction/reference; asset specialists actually present; animation; lighting/camera; simulation/VFX; audio; render; independent QA.
- **Screenshot-based fix:** image/reference analyst; relevant subject specialist(s); materials/lighting only if defects require them; independent QA. Do not spawn a full studio for a handful of visible corrections.

### Runtime capability gate — check before delegation
1. Inspect the active Claude product/runtime and discover its actual agent/sub-agent/Agent Teams tools and permissions.
2. Confirm whether workers can execute independently, return messages/results, and produce separate files or artifacts.
3. Confirm concurrency limits and whether agents can access the required project files and applications.
4. If real delegation exists, create actual workers with unique task IDs and bounded outputs. Use parallel execution only for independent tasks.
5. If no delegation API/feature is exposed, do not pretend to create agents. State clearly: "Real independent agents are unavailable in this runtime." Ask the user to enable/use a supported agent runtime or proceed only if the user accepts a single-agent workflow.
6. Never silently replace the requested real-agent workflow with roleplay or sequential personas.

### Required agent lifecycle and evidence
Every real worker must have: a unique runtime-provided ID, task brief, inputs, output location, acceptance criteria and dependency list. Track states as QUEUED, RUNNING, BLOCKED, DONE, PARTIAL or FAILED. The lead must collect actual worker results, inspect deliverables, resolve conflicts and run integration QA. Do not invent IDs, status, parallelism, files or outputs. A role name alone is not an agent.

### Coordination and safe integration
- Give each worker a separate file, collection, branch or isolated asset package.
- Do not allow concurrent writes to the same project file.
- Assign one integration owner (the lead).
- Reserve an independent reviewer for medium/large jobs; tiny jobs may use a final self-check if no independent worker is justified.
- Keep a live task board with owner, status, dependency, output path and evidence.
- If a worker fails or a tool is unavailable, reallocate only the blocked task and record the change.

### User-facing report
At completion, report planned team size versus actual agents launched, actual agent IDs (if exposed), which tasks ran in parallel, deliverables received, tools used, blocked work and QA results. Clearly distinguish real agents from a single assistant's internal specialist analysis.



## 14. Enforced runtime agent check — Manual 49
Before production, inspect the active Claude runtime for native Agent Teams/subagent execution and its actual concurrency limits. Launch independent workers only through a real runtime capability. Each worker must return an actual runtime identity, bounded task, separate deliverable and evidence. If no such capability is exposed, report `REAL AGENTS: UNAVAILABLE IN THIS RUNTIME`; do not substitute role-play, invented IDs or sequential personas and call them agents.

Read Manual 49 for toolchain preflight and the required execution ledger. Tool detection and agent availability are separate checks. A Skill repository cannot grant capabilities that the active Claude runtime does not expose.

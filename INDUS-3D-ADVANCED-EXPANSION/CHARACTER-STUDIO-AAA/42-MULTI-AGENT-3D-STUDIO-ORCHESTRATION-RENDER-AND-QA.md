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

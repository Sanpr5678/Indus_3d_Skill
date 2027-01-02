# Indus 3D Studio — Repository Instructions and File/Folder Map

## Read this first
This is the repository navigation and runtime instruction index. At the start of every task, read this file, then read `SKILL.md` and `CLAUDE.md` (Claude Code project instructions). Use the task routing below to open only the relevant manuals and assets, but never skip a mandatory manual named by the skill.

## Critical runtime truth
Documentation does not install applications, connect services, grant permissions, or make an application controllable. A tool can be:
- **DOCUMENTED** — described in manuals only.
- **DETECTED** — executable/application or integration found.
- **INSTALLED** — installation/version verified.
- **CONTROLLABLE** — this runtime can operate it via CLI, API, scripting, GUI or connector.
- **TESTED** — a task-specific operation ran and its output was inspected.
- **BLOCKED / UNAVAILABLE** — missing permission, hardware, licence, network, GUI, connector or compatible runtime.

Never promote a status without evidence. Never say a tool was used just because it is documented or installed. Never silently default to Blender-only: discover the available toolchain first, then select all relevant controllable tools for the task. If a specialist tool is documented but unavailable, record it as unavailable and select a verified alternative or report the blocker. Do not install, sign in, accept licences, purchase or make privileged system changes without approval.

## Repository map

| Path | Purpose | Use it when |
|---|---|---|
| `SKILL.md` | Main skill entry point, loading order, creation rules and task routing | Every task |
| `CLAUDE.md` | Claude Code project rules, native agent delegation, evidence and preservation policy | Every Claude Code session |
| `INSTRUCTIONS.md` | This navigation map and runtime/tool rules | First file to read |
| `README.md` | User-facing project overview and package entry | Setup, handoff, project overview |
| `Indus-3D-Studio-ALL-IN-ONE-High-Graphics.zip` | Original source archive/package | Compare or recover original source material; preserve it |
| `.claude/agents/` | Native Claude Code custom subagent definitions (50 specialist files) | Delegate bounded work to relevant agents using the actual Agent tool |
| `INDUS-3D-ADVANCED-EXPANSION/README.md` | Expansion module overview | Understand expansion contents |
| `INDUS-3D-ADVANCED-EXPANSION/MASTER-ADDENDUM.md` | Cross-module rules and integration guidance | Read during initial setup and broad tasks |
| `INDUS-3D-ADVANCED-EXPANSION/01-human-anatomy.md`–`08-quality-assurance.md` | Core topic manuals: anatomy, skeletons, rigging, character pipeline, animation, materials, mechanical rigs and QA | Relevant foundational topics |
| `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/` | Main detailed production manual library, Manuals 00–76 plus index | Main production reference folder |
| `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/00-START-HERE.md` | Detailed start/read-order guide | Character Studio onboarding and manual navigation |
| `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/INDEX.md` | Manual index | Find the right numbered manual |
| `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/voice-catalog/` | Voice profile/catalog data, currently JSON | Voice casting and profile selection |
| `tools/` | Executable project helper scripts; not a general tool installer | Run only after checking dependencies and script help |
| `tools/toolchain_audit.py` | Local read-only environment/tool detection report | Before substantial production |
| `tools/blender_qa.py` | Blender project structural QA | After saving a Blender project; run with documented arguments |
| `tools/compare_reference.py` | Reference/render comparison helper | Reference-driven visual review; check Pillow/dependencies |
| `production-evidence/` | Existing sample evidence and evidence instructions | Review examples; do not mistake examples for current task proof |
| `production-evidence/README.md` | Evidence folder rules and interpretation | Before writing evidence reports |

## Manual routing by task

| Task | Read these manuals / folders | Main agents to delegate |
|---|---|---|
| Any substantial task / tool discovery | Manuals 17, 22, 36, 42, 49; `tools/toolchain_audit.py` | production-director, technical-art-pipeline, prompt-compliance |
| Cars / vehicles | 16, 26, 41, 43, 60, 68 | vehicle-specialist, hard-surface-modeling, materials-texturing, visual-qa |
| Humans / characters | 01–15 as relevant, 27, 37, 40, 48, 61, 75 | character-specialist, organic-modeling-specialist, cloth-tailoring, hair-grooming, rigging-animation, facial-expression, visual-qa |
| Horses / creatures | 02, 16, 25, 27, 37, 40, 48 | creature-specialist, reference-researcher, rigging-animation, visual-qa |
| Trees / forests / jungle | 18, 19, 35, 39, 43, 63, 74 | vegetation-specialist, terrain-geology, world-builder, materials-texturing, visual-qa |
| Indian / international environments | 20, 30, 35, 39, 47, 50, 57, 62, 63 | reference-researcher, world-environment, world-builder, architecture-specialist, visual-qa |
| Ocean / water / boats / ships | 29, 33, 41, 44, 45, 63 | water-ocean-specialist, water-physics, weather-atmosphere, vfx-simulation |
| Clouds / weather / atmosphere | 18, 29, 43, 45 | cloud-sky, weather-atmosphere, lighting-cinematography, vfx-simulation |
| VFX / particles / simulation | 29, 41, 44, 45, 58 | vfx-simulation, particle-effects, compositing, render-optimization |
| Audio / voices / sound design | 32, 34, 46, 64, 68; voice-catalog | audio-specialist, documentation-manifest, visual-qa as needed |
| Reference image reconstruction | 21, 23, 47, 58, 59, 67 | reference-researcher, concept-artist, prompt-compliance, visual-qa |
| Map / open world / city | 20, 35, 39, 50, 57, 62, 63 | world-builder, level-designer, terrain-geology, architecture-specialist, procedural-generation |
| Interactive model physics / collision / constraints | 29, 33, 36, 41, 42, 74 plus the relevant asset manual | technical-art-pipeline, vegetation-specialist or asset specialist, rigging-animation, visual-qa |
| General organic / hard-surface / procedural modeling | 12, 17, 23, 31, 36, 38, 43, 49, 58, 59, 76 plus the subject-specific manual | organic-modeling-specialist, hard-surface-modeling, technical-art-pipeline, materials-texturing, visual-qa |\n| Blender QA / regression / release | 24, 49, 53, 65, 68, 74; tools and production-evidence | visual-qa, regression-test, build-release, documentation-manifest |

Manual numbers above refer to the numbered files in `CHARACTER-STUDIO-AAA/`. Use `INDEX.md` to resolve exact filenames. Do not invent a missing filename or assume a manual exists if the index/tree does not show it.

## Tool discovery and multi-tool execution — mandatory

1. Read the full user request, references and corrections. Inspect the current project and preserve source files.
2. Run `python tools/toolchain_audit.py --json` if Python is available; inspect the script and its CLI first if uncertain. Save the actual output to `reports/toolchain-audit.json` only if the reports folder/output path can be created safely.
3. Separately inspect the active Claude runtime's available tools, MCP servers, connectors, plugins, application bridges, Agent/subagent features and permissions. The local script cannot see remote Claude integrations.
4. Build a task-specific capability matrix: requirement/domain, candidate tool, status, version, controllability, selected/not selected, reason, input/output format and proof.
5. Evaluate more than Blender when relevant: Unreal Engine 5, Houdini, ZBrush, Maya, 3ds Max, Substance Painter/Designer, SpeedTree, Gaea, World Creator, RealityCapture/RealityScan, Marvelous Designer, Marmoset Toolbag, Cinema 4D, Resolve, Nuke, GIS/QGIS and available audio tools. This is a candidate list, not an assertion that they are installed.
6. Use every relevant tool that is genuinely accessible and improves the requested result. Do not use irrelevant tools to inflate a count. Blender-only is acceptable only when requested, when it is the only suitable controllable tool, or when a documented technical constraint rules out others.
7. For each tool, distinguish: installed, launchable, script/API controllable, GUI controllable, able to read/write project files, and output visually inspectable.
8. For multi-tool tasks, define real handoff files and validate them in the receiving application. Example: Blender source → FBX/glTF/Alembic/texture exports → UE5 import → material/rig/scene validation. Do not claim a handoff passed until checked.
9. Create `reports/production-plan.md` and `reports/execution-ledger.md` for substantial work. The ledger records actual invocations and outputs only, not intentions.
10. If an app or connector is unavailable, state the exact missing capability. Do not invent MCP servers, tools, plugins, agent calls or results.

## Agent usage
- Use native agents from `.claude/agents/` only when Claude Code actually exposes the Agent tool and loads the project definitions.
- Select a small relevant team per task; do not launch all 50 by default.
- Give each agent a bounded scope, exact inputs, unique output ownership, acceptance criteria and handoff format.
- Parallelize only independent tasks; do not allow concurrent edits to the same file.
- Parent/orchestrator integrates work, checks prompt compliance and asks an independent QA agent to inspect substantial deliverables.
- If the runtime has no independent agent facility, report `REAL AGENTS: UNAVAILABLE IN THIS RUNTIME`; use sequential specialist passes only as a clearly labelled fallback.

## Preservation and truthful reporting
- Add files and version outputs; do not delete, rename, or overwrite original files or user assets without explicit approval.
- Never claim a render, asset, audio file, software install, tool invocation, subagent execution or test exists without inspecting the evidence.
- Report PASS / PARTIAL / BLOCKED / NOT TESTED / N/A per requirement.
- Keep logs, manifests, source project files, exports and evidence in clearly named task-specific folders. Do not place generated files into the manuals or agent-definition folders.
- The manual library is guidance, not a substitute for actual software, assets, plugins, licenses or runtime access.


## Exact folder responsibilities and file placement

- `.claude/agents/`: only Claude Code agent definition files. Do not save models, renders, source projects, reports or downloaded assets here.
- `INDUS-3D-ADVANCED-EXPANSION/`: cross-discipline technical manuals and addenda. Root-level numbered manuals 01–08 are foundational references; `MASTER-ADDENDUM.md` is the cross-module policy.
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/`: detailed production manuals 00–68 and `INDEX.md`. Manuals are reference instructions, not generated project outputs. Read `00-START-HERE.md` for the module's detailed sequence and `INDEX.md` for exact manual filenames.
- `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/voice-catalog/`: structured voice-profile catalogue data. It is not a folder of recorded voice/audio files.
- `tools/`: repository-owned helper scripts only. Inspect each script, dependencies and `--help` before execution. These scripts do not install or replace external DCC applications.
- `production-evidence/`: existing sample evidence and evidence guidance. Never reuse old sample screenshots as proof for a new task.
- `reports/`: create this folder only in a task workspace when needed. Put that task's plan, toolchain audit, execution ledger, RTM, asset manifest and QA report here. Do not commit generated reports to the manuals folder unless requested.
- Task output folders (for example `output/`, `assets/`, `renders/`, `exports/`, `audio/`): create them inside a separate task/project directory, not inside `.claude/agents/` or the manual library. Preserve source files and keep generated versions separate.

## Runtime tool discovery must be real, not assumed

The local `tools/toolchain_audit.py` is only one input. It does not enumerate all tools exposed by Claude, MCP, plugins or remote services. Before substantial work, do all of the following:

1. Inspect the actual tool list exposed in the current session. Enumerate the real callable tool names and descriptions available to this runtime (including file, shell, browser, image, audio, video, 3D, engine, connector and agent tools where present). Do not write a candidate tool into the "available" column unless it appears in the runtime or is independently detected.
2. For every relevant MCP server or connector, inspect its available actions and schemas. A server name alone is not proof that a specific action is callable.
3. Inspect local executables and packages with the audit script. Record exact version/path and whether the current runtime can launch or script them.
4. Match each user requirement to the best available tool(s). Use multiple tools when they contribute distinct stages—for example reference research + asset acquisition + Blender authoring + Substance texturing + UE5 integration + FFmpeg/audio + visual QA—only if each is actually accessible and useful.
5. Invoke the selected tools in the real workflow. Merely listing a tool, mentioning it in a plan, reading its manual, or writing a script for it does not count as using it.
6. When a tool is relevant but not exposed, test whether a documented local executable or connector is available. If it is not, mark it `UNAVAILABLE`; do not fabricate a tool, endpoint, MCP server, plugin or access.
7. Record the exact tool/action, purpose, input, output path, result and verification in `reports/execution-ledger.md`. If no execution was possible, record the blocker and do not describe the task as completed.
8. Before final delivery, compare the ledger against the requirement matrix. Every requested discipline must have a real execution, a justified not-needed decision, or an explicit blocker.

### Tool-choice rules

- Do not use Blender automatically for every stage. Use Blender for suitable mesh/scene authoring; UE5 for real-time integration, world assembly, engine materials, physics, Niagara and profiling; Houdini for suitable procedural systems; ZBrush for organic sculpting; Substance for material authoring; SpeedTree for suitable vegetation; Gaea/World Creator/QGIS for terrain/GIS; Maya for suitable rig/animation pipelines; Resolve/Nuke for film finishing; and actual audio tools for audio production—only when verified available.
- Do not force every named application into every task. Choose by deliverable, quality benefit, compatibility, hardware and availability.
- If only Blender is controllable, state that exact finding and use other verified tools such as Python, FFmpeg, ImageMagick, Node/Three.js or OpenSCAD for relevant supporting stages when available and useful.
- A file format export is not proof of receiving-application validation. Open/import it in the target application and inspect the result.
- A tool can be `DOCUMENTED`, `DETECTED`, `INSTALLED`, `CONTROLLABLE` or `TESTED`; never treat these statuses as interchangeable.

## Required startup sequence

1. Read `INSTRUCTIONS.md` (this file) completely.
2. Read `SKILL.md` completely enough to identify all mandatory task routes.
3. In Claude Code, read `CLAUDE.md` and inspect which native agents are actually loaded.
4. Inspect the user's complete prompt, prior corrections relevant to this task, attachments and project files.
5. Run the local toolchain audit when Python is available and separately inspect the actual runtime tools.
6. Build the RTM and capability matrix, then delegate to relevant real agents and execute the appropriate tools.
7. Create and verify the actual requested deliverables. Run independent QA and report evidence.

If this startup sequence cannot be completed because a file, tool, agent feature or permission is missing, state the exact missing item. Never silently skip the check.


## Mandatory animation frame-rate, continuity and export gate

The default animation production and delivery target is **60 FPS (60/1)**. This is a real output requirement, not a label or a timeline-only setting.

1. For every animation task, inspect source scene settings, timeline, render/export configuration and any conversion/transcode stage to identify where a low rate (including 12 FPS) is introduced.
2. Set the actual project/timeline and output rate to 60 FPS. For Blender, verify scene.render.fps == 60 and scene.render.fps_base == 1.0. For Unreal Engine, verify Sequencer display rate and movie/render/export settings are 60/1. Check the installed version and actual project values.
3. Ensure animation data has adequate temporal samples and smooth interpolation. Do not merely multiply the FPS metadata, stretch sparse keyframes, or duplicate frames to disguise 12 FPS motion.
4. Render/export every frame. Expected frame count = duration in seconds × 60; e.g. 5 seconds = 300 frames. Check start/end frame, duration, timecode and audio synchronization.
5. Validate exported metadata and frame count with available tools (e.g. ffprobe), then visually inspect normal-speed and frame-by-frame playback for judder, repeated/missing frames, pops, foot sliding, contact errors and unstable simulations.
6. Separate output rate from real-time playback performance. A 60 FPS export may take longer than real time to render. Measure playback on the stated target hardware; do not promise 60 FPS real-time playback without a benchmark.
7. If a target engine/platform cannot sustain 60 FPS, retain a 60 FPS master/export by default and report the measured playback limitation. Only lower the final delivery rate after explicit user approval or an explicit user-specified target.
8. Log configured rate, exported rate, frame count, duration, render time, playback benchmark, tool versions and QA evidence in reports/execution-ledger.md.

Relevant specialists: indus-rigging-animation, indus-technical-animation, indus-render-optimization, and independent indus-visual-qa. For humanoid animation, read Manual 37; for vehicle motion, also route to vehicle/technical-animation specialists. A task is not PASS until the exported output—not just the project setting—has been verified.


## Supplied sky-reference production gate

When a user supplies a sky/cloud reference or requests dense natural overcast clouds, route to Manual 45, the `indus-cloud-sky` specialist and Manual 18 as applicable. The reference target is a broad, irregular, layered grey-white overcast cloud field with soft diffuse daylight, cooler atmospheric gaps and convincing distance—not generic sunny puff clouds, flat cards or procedural noise blobs. Require volumetric macro/meso/fine structure, restrained tonal range, temporal stability, coherent wind-driven movement and synchronized soft cloud shadows. Use the 60 FPS animation gate for the actual output sequence, and require wide/close reference-comparison renders plus evidence-based QA. Preserve all original source files and report untested stages honestly.


## Bird, bridge and jet-aircraft task routing
Route bird requests to Manual 70 plus species-skeleton/creature, rigging, materials and environment specialists. Route bridge requests to Manual 70 plus architecture, civil-structure, world-building and materials specialists. Route jet-aircraft visual asset requests to Manual 70 plus vehicle, hard-surface, materials, rigging/animation and QA specialists. Require reference boards, licence/source records, material-specific normal-map validation and separate editable demo scenes where requested. A bird uses biological bones; a bridge uses a structural assembly hierarchy; a jet-aircraft demo uses non-operational visual controls only. Verify actual project files and evidence before marking any deliverable complete.


## Vehicle sound integration — mandatory, no local voice fallback
For vehicle scenes, route to Manual 71 plus Manuals 34, 41, 64 and 68 and the vehicle/audio specialists. Engine start, idle, rev, shutdown, tire rolling per surface, braking, suspension, gear changes, doors, horn, cabin and exterior perspective must be represented by actual playable audio assets and event triggers. Never substitute assistant/chat voice, local TTS or operating-system sounds for game/film SFX. Check source files, licences, event-to-animation/physics synchronization and audition results. A sound cue list is not an audio library. If the actual project/runtime is unavailable, mark integration NOT STARTED and ask for the source project.

## Vehicle wheel motion — mandatory kinematic synchronization
For every vehicle wheel-animation defect or new car animation, read Manual 72 with Manuals 55, 56, 60, 68 and 71. Inspect the native project before editing. Derive each wheel's rolling angle from signed traveled distance divided by effective tire radius, or verified physics wheel state; calibrate local axle axes and pivots; separate spin from steering, suspension and alignment; account for distinct per-wheel paths in turns, reverse, braking, stops and deliberate slip. Synchronize tire audio with actual wheel contact and surface. Run the full Manual 72 regression matrix and verify the exported 60 FPS sequence. Preserve originals and provide measured test evidence. If the native project is not available, state PROJECT FIX NOT STARTED and request the project file; never describe a documentation-only change as a project repair.

## Vehicle wheel and asphalt visual realism — mandatory
When a user reports artificial wheel animation or plastic-looking road surfaces, route to Manual 73 with Manuals 43, 50, 60, 68 and 72. Inspect the native scene and capture baseline views first. Refine wheel motion without breaking distance/radius linkage: believable acceleration/deceleration, tire contact, subtle deformation, coherent suspension/steering, stable tread and correctly matched motion blur. Diagnose road material and lighting separately: dielectric asphalt, restrained dry highlights, spatial roughness, fine aggregate normal/bump at correct scale, believable wear/patches, non-repeating UVs, and distinct dry/damp/wet states. Render wide/medium/close comparisons under multiple lighting conditions and verify the full 60 FPS sequence. Preserve originals. A manual update is not a scene repair; if the project is absent, report SCENE FIX NOT STARTED.


## Advanced character and modeling routing — Manuals 75–76
For human characters, read Manual 75 with Manuals 02–15, 27, 37, 40, 48, 50 and 61. Route work to `indus-character-specialist`, `indus-organic-modeling-specialist`, `indus-rigging-animation`/the available rigging specialist, and independent visual QA as appropriate. Focus on connected anatomy, facial expression systems, sculpt-to-retopology separation, deformation-first topology, skin weights, corrective shapes, hair/clothing integration and verified Blender-to-UE5 handoff.

For general 3D modeling, read Manual 76 alongside the subject-specific manual. Select the construction method from the actual shape and deliverable: organic sculpt, subdivision, bevel/hard-surface, Boolean, curve/sweep, CAD/NURBS, procedural Geometry Nodes or modular kit. Route hard-surface tasks to `indus-hard-surface-modeling` and organic/topology tasks to `indus-organic-modeling-specialist`. Validate mesh integrity, highlight flow, UVs, bake cages, normals, triangulation, pivots, LODs and target-engine import.

Manuals 75 and 76 are documentation additions only. They do not mean a character/model has been created, a DCC application was launched, agents were spawned, or a project was tested. Record actual operations and evidence separately.

 
## Executable build commands and scene audit
In Claude Code, invoke `/indus-character-build` for a character task or `/indus-modeling-build` for a general modeling task. The command files are in `.claude/commands/` and define actual native Agent-tool delegation when available, versioned project outputs, render inspection and independent QA. This ChatGPT session does not itself launch Claude Code agents.

When Blender is installed, run `blender --background project.blend --python tools/character_scene_audit.py`. The read-only audit writes a JSON report and checks scene structure (mesh counts, UV layers, materials, vertex groups, armatures, weights, non-manifold/loose geometry). It does not assess visual realism, deformation quality or Unreal compatibility. Never mark a scene production-ready from this report alone.


## Manual 77 — general prompts
Add `.claude/agents/indus-scene-realism-enforcer.md` to the selected team for scene-realism regressions when native Agent execution is available. The file is an agent definition only; verify a real launch and returned work before claiming delegation.
, realism and multi-tool quality enforcement
Read `CHARACTER-STUDIO-AAA/77-GENERAL-PROMPT-INTERPRETATION-REALISM-AND-MULTI-TOOL-QUALITY-ENFORCEMENT.md` for every broad/general-language 3D request and whenever the user reports generic-looking assets, weak roads/sky/vegetation, incorrect normal maps or insufficient tool usage. The user should describe the outcome in ordinary language; the assistant must infer the technical brief, create an RTM and proceed without asking them to name shaders, map types or applications. Apply the anti-generic gates for buildings, roads, trees, sky and materials. Verify tangent/object-space and OpenGL/DirectX normal conventions, correct data colour space and bake/import pipeline. Build coherent road geometry/PBR and sky/cloud/atmosphere systems. Inspect actual available tools and use all relevant controllable applications; do not default to one tool or claim unavailable tools. Record real invocations and output evidence. This manual is additive and does not replace Manuals 31, 36, 43, 45, 47, 50, 58, 59, 62, 65 or 67.


## Manual 78 — mandatory glitch diagnosis and repair
When the user reports glitchy, broken, distorted, intersecting, flickering, pinched or unstable models, read `CHARACTER-STUDIO-AAA/78-GEOMETRY-GLITCH-DIAGNOSIS-REPAIR-AND-REGRESSION-TESTING.md` with Manual 76 and the relevant subject manual. First reproduce and classify the issue, preserve an untouched source, identify the smallest confirmed root cause, make a versioned correction, and rerun the exact failure case plus regression checks. Inspect topology, non-manifold edges, holes, duplicate/internal faces, self-intersections, z-fighting, normals, tangents, modifier order, procedural inputs, UV/bakes, rig weights/deformation and export/import. Require multi-view, neutral/grazing-light and receiving-engine evidence where relevant. Never claim the model is fixed from documentation or a beauty render alone. If the native project is unavailable, diagnosis from screenshots is limited and implementation remains NOT STARTED.

When native Agent execution is available for glitch reports, include `.claude/agents/indus-geometry-glitch-diagnostics.md` as the geometry QA/repair specialist. This is an agent definition, not evidence that it was launched.


## Manual 79 — mandatory logic and functional plausibility
For every broad/general-language prompt, procedural scene or complex asset, read `CHARACTER-STUDIO-AAA/79-SEMANTIC-LOGIC-FUNCTIONAL-PLAUSIBILITY-AND-SCENE-CONSISTENCY.md` with Manuals 77 and 78. Build a semantic scene graph and validate purpose, component relationships, structural support, scale, clearances, connections, material suitability, motion causality, environmental fit and scene continuity. Reject visually attractive but impossible constructions. Report logic tests separately from geometry and visual tests, and do not claim validation without evidence.

When native Agent execution is available, include `.claude/agents/indus-scene-logic-validator.md` for semantic and functional plausibility review of general prompts and complex scenes. Its definition alone does not prove it was launched.

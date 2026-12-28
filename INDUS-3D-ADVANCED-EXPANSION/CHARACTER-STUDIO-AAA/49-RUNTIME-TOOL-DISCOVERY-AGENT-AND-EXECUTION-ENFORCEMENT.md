# Manual 49 — Runtime Tool Discovery, Real Agent Delegation and Execution Enforcement

## Purpose
This manual turns the tool and agent instructions in Manuals 36 and 42 into a mandatory pre-production gate. Its purpose is to stop a workflow from silently choosing Blender by habit, claiming tools that were not used, or describing role-play as independent agents.

A Skill file cannot install applications, grant API access, or create agent-runtime capabilities by itself. The active Claude environment must expose the relevant application, command, connector or native agent capability. This manual requires the assistant to discover that reality, use the relevant accessible tools, and disclose unavailable stages.

## 1. Mandatory preflight before substantial work
Before modeling a substantial asset or scene:

1. Inspect the project, target application, output format, hardware constraints and user references.
2. Run `python tools/toolchain_audit.py --json` when Python execution is available. Save the report beside the project as `reports/toolchain-audit.json`.
3. Independently inspect the active runtime's connected tools, MCP integrations, plugins, application bridges, native agent/team features and permissions. The local audit script cannot discover remote connectors or prove that a GUI application is controllable.
4. Build a task-specific capability matrix with columns: domain, candidate tool, detected status, controllability, version, selected/not selected, reason, input/output handoff and verification evidence.
5. Classify each stage as REQUIRED, BENEFICIAL, NOT NEEDED, UNAVAILABLE or BLOCKED.
6. Do not begin final-quality production until every REQUIRED stage has either a verified tool route or an explicitly documented blocker.

## 2. No automatic Blender-only fallback
Blender is a core authoring tool, not the universal answer.

- If Unreal Engine 5 is accessible and the deliverable requires real-time world assembly, foliage/PCG, Lumen, Niagara, gameplay, engine materials, physics or engine validation, include UE5 in the plan and actually use it for those stages.
- If Houdini is accessible and procedural terrain, complex vegetation, procedural architecture or simulation materially benefits from it, evaluate and use it where justified.
- If SpeedTree is accessible and hero vegetation or a species library is required, evaluate it for tree authoring.
- If ZBrush is accessible and a high-detail organic sculpt is required, evaluate it for sculpting.
- If Substance Painter/Designer is accessible and hero PBR texturing or procedural material authoring is required, evaluate it.
- If Maya is accessible and the project's rigging/animation pipeline benefits from it, evaluate it.
- If Gaea/World Creator/QGIS or equivalent is accessible and terrain/GIS is required, evaluate it.
- Evaluate cloth, scan, compositing, audio and QA tools only when the task needs them.

Use every relevant tool that is actually accessible and improves the deliverable. Do not use tools merely to inflate a count. A Blender-only pipeline is acceptable only when Blender is the only suitable accessible tool, the user explicitly requests Blender-only, or a documented technical reason makes other tools unsuitable. State which condition applies.

## 3. Installed is not the same as controllable
Record separate states:
- NOT DETECTED: no reliable evidence of installation or connection.
- INSTALLED: application/CLI exists, but automation is not verified.
- CONTROLLABLE: the current runtime can actually launch or operate it.
- TESTED: a task-specific operation completed and its output was inspected.
- BLOCKED: access, licence, hardware, authentication or compatibility prevents use.

Never infer controllability from an executable name, a manual, a download link or a user's subscription. Never claim a tool was used when it was only detected.

## 4. Actual multi-agent delegation
At task start, inspect the active Claude runtime for native Agent Teams, subagent creation or another independent-worker facility.

When real independent workers are available:
- Allocate a variable team based on task complexity and runtime limits.
- Give each worker a bounded task, inputs, output path, acceptance criteria and deadline/turn boundary.
- Parallelize only independent work.
- Use one integration lead; prevent concurrent edits to the same project files.
- Require worker outputs and evidence to be collected and reviewed.
- Use a separate QA worker for substantial multi-discipline work when capacity permits.

When real independent workers are not available:
- State: `REAL AGENTS: UNAVAILABLE IN THIS RUNTIME`.
- Use labelled specialist passes only as a fallback.
- Never invent worker IDs, claim parallel execution, or describe role-based reasoning as multiple agents.

A Skill instruction cannot force a Claude runtime to expose agents. It can enforce detection, honest disclosure and correct use whenever that capability exists.

## 5. Required tool handoffs
For multi-application work, define real intermediate deliverables:
- Terrain/GIS: source data, coordinate system, heightfield/mesh, masks and provenance.
- Procedural tools: native project, graph/network, caches and exported assets.
- Sculpting: native sculpt source, decimation/retopo handoff and bake maps.
- Texturing: source project, texture sets, channel packing, color-space notes and resolution.
- Vegetation: species/variant source, wind setup, LODs, collision and engine-ready exports.
- Character/vehicle: editable source, naming, pivots, skeleton/rig, animation clips, UVs and material slots.
- Engine: imported assets, material instances, scene/level, lighting/VFX setup, validation and profiling.
- Film finishing: render passes, composite project, edit/color project and final exports.

Do not claim a handoff succeeded until the receiving application imports or opens it and the result is checked.

## 6. Production plan and execution ledger
Before production, create `reports/production-plan.md` with:
- User requirements and approved references.
- Asset/scene breakdown.
- Required and beneficial domains.
- Detected tools and versions.
- Real agent availability and planned assignments.
- Dependencies and handoff formats.
- Preview checkpoints and acceptance gates.
- Target hardware/performance constraints.

During production, maintain `reports/execution-ledger.md` with each actual tool invocation, task, output path, status and evidence. Do not fill it with intended actions.

## 7. Mandatory quality gates
The asset-specific manuals remain authoritative:
- Horse: Manuals 25, 40 and 48.
- Human/creature: Manuals 27, 37, 40 and 48.
- Vehicle: Manuals 26, 41 and 43.
- Trees/vegetation: Manuals 19, 35, 39 and 43.
- Indian/international scenes: Manuals 20, 30, 35, 39 and 47.
- Reference-driven correction: Manuals 23 and 47.
- Tool and team planning: Manuals 36, 42 and 49.

Do not approve a primitive blockout as a finished hero asset. Require reference-led proportions, secondary forms, close-up detail, correct materials, camera-distance review, a saved editable source and an evidence-backed QA report. If a hard gate fails, mark WIP and iterate.

## 8. Completion report
Report separately:
- Tools detected.
- Tools actually controllable.
- Tools actually used, with the stage each performed.
- Tools unavailable or not selected, with reasons.
- Real agents launched and their verified outputs, or the exact runtime limitation.
- Files created and saved.
- Tests executed and results.
- PASS / FAIL / WIP / NOT TESTED.

The goal is a better verified deliverable, not a longer tool list. Never claim AAA quality from a manual, plan, tool inventory or single beauty render alone.


## 9. Lightweight runtime discovery and proof-of-capability

The standard audit must include more than the large commercial DCC list. Run the expanded `tools/toolchain_audit.py --json` and inspect Godot, FreeCAD, OpenSCAD, GIMP, ImageMagick, FFmpeg, Python, Node.js and the separately resolved Three.js package. A detected Node executable is not evidence that Three.js is installed.

For a low-resource runtime, test candidates individually with the smallest useful task before deciding they are unusable:
- FFmpeg: encode a tiny test clip or inspect required codec support.
- ImageMagick: convert a small test image.
- OpenSCAD: export a minimal parametric test part in CLI mode.
- Godot: launch a minimal project using the available renderer and GUI/headless mode.
- Three.js: resolve the installed package and run a minimal local preview.
- FreeCAD: open/create a minimal document and export a neutral format if supported.
- GIMP: verify launch or a documented batch operation.

Check current official requirements and actual free RAM/storage before each attempt. A package being available in a package manager is not proof that it can run in the current container. Do not install several applications in parallel on constrained hardware. Ask before system/package changes, administrator access or large downloads.

For every candidate, record one of: `DETECTED`, `INSTALLED_NOT_TESTED`, `TEST_PASSED`, `TEST_FAILED`, `NOT_INSTALLABLE_FROM_THIS_SESSION`, or `NOT_NEEDED`. Include the exact test and evidence. Do not silently downgrade the whole production to Blender-only: use the other verified tools for their distinct stages when they materially improve the result. Conversely, do not force Godot/FreeCAD/GIMP into a workflow where they add no value.

**Environment boundary:** repository edits change the Skill package only. They do not install software in Claude's active runtime, a separate remote computer, or the user's phone. Installation must be performed by the agent inside the actual target runtime, then re-audited there.

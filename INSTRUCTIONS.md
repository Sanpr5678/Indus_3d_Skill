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
| `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/` | Main detailed production manual library, Manuals 00–68 plus index | Main production reference folder |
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
| Humans / characters | 01–15 as relevant, 27, 37, 40, 48, 61 | character-specialist, cloth-tailoring, hair-grooming, rigging-animation, facial-expression, visual-qa |
| Horses / creatures | 02, 16, 25, 27, 37, 40, 48 | creature-specialist, reference-researcher, rigging-animation, visual-qa |
| Trees / forests / jungle | 18, 19, 35, 39, 43, 63 | vegetation-specialist, terrain-geology, world-builder, materials-texturing |
| Indian / international environments | 20, 30, 35, 39, 47, 50, 57, 62, 63 | reference-researcher, world-environment, world-builder, architecture-specialist, visual-qa |
| Ocean / water / boats / ships | 29, 33, 41, 44, 45, 63 | water-ocean-specialist, water-physics, weather-atmosphere, vfx-simulation |
| Clouds / weather / atmosphere | 18, 29, 43, 45 | cloud-sky, weather-atmosphere, lighting-cinematography, vfx-simulation |
| VFX / particles / simulation | 29, 41, 44, 45, 58 | vfx-simulation, particle-effects, compositing, render-optimization |
| Audio / voices / sound design | 32, 34, 46, 64, 68; voice-catalog | audio-specialist, documentation-manifest, visual-qa as needed |
| Reference image reconstruction | 21, 23, 47, 58, 59, 67 | reference-researcher, concept-artist, prompt-compliance, visual-qa |
| Map / open world / city | 20, 35, 39, 50, 57, 62, 63 | world-builder, level-designer, terrain-geology, architecture-specialist, procedural-generation |
| Blender QA / regression / release | 24, 49, 53, 65, 68; tools and production-evidence | visual-qa, regression-test, build-release, documentation-manifest |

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

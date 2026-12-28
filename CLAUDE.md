# Indus 3D Studio — Claude Code project instructions

This repository includes native Claude Code custom subagents in `.claude/agents/`.

## Mandatory startup
- Read `SKILL.md` and the relevant manuals under `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/`.
- Treat the user's complete current request, relevant corrections, references, and source files as the production brief.
- Preserve original files and assets. Make additive changes and versioned outputs; do not delete, rename, or overwrite source material unless the user explicitly authorizes it.

## Native subagent delegation
Use Claude Code's Agent tool and the project subagents when the task matches:
- `indus-prompt-compliance`: first-pass requirement traceability matrix.
- `indus-production-director`: multi-domain task breakdown and dependency plan.
- `indus-vehicle-specialist`: cars and other vehicles.
- `indus-character-specialist`: human characters.
- `indus-creature-specialist`: animals and non-human creatures.
- `indus-world-environment`: landscapes and open worlds.
- `indus-vegetation-specialist`: trees, plants, forests and foliage.
- `indus-water-ocean-specialist`: water, coastlines, boats and ships as visual assets.
- `indus-architecture-specialist`: buildings, interiors, streets and cities.
- `indus-materials-texturing`: PBR materials, UVs and texture diagnostics.
- `indus-rigging-animation`: skeletons, deformation and animation.
- `indus-lighting-cinematography`: cameras, composition and lighting.
- `indus-vfx-simulation`: visual effects and simulation.
- `indus-audio-specialist`: original game/film audio and voice integration.
- `indus-technical-art-pipeline`: application/tool audit, export and integration.
- `indus-visual-qa`: independent final inspection.

For substantial work, delegate independent packages to the matching agents instead of simulating all roles in one assistant context. Parallelize only independent tasks. Give each agent its exact scope, inputs, output path, constraints and acceptance criteria. Avoid concurrent edits to the same file. The parent session integrates results and runs the final requirement audit.

## Evidence and completion
- Confirm that Claude Code actually invoked each subagent and received its result; definitions alone are not proof of execution.
- Require real project files, renders, logs, playback, or tests as evidence appropriate to the task.
- Mark each requirement PASS, PARTIAL, BLOCKED, NOT TESTED, or N/A. Never invent tool availability, agent activity, assets, sounds, renders, or test results.
- If the environment lacks a required application or capability, state the exact blocker and provide the best verified alternative.

## Runtime boundary
These files are for Claude Code. A Claude.ai Skill upload does not automatically load project-level `.claude/agents/` definitions. Open this repository as a Claude Code project to use them.

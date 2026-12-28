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

## Additional specialist agents (34 added)

Use these agents for the corresponding focused work packages:
- `indus-reference-researcher`: visual, regional, and technical reference gathering.
- `indus-concept-artist`: original concept exploration and visual direction.
- `indus-world-builder`: large-world regions, biomes, landmarks, and traversal layout.
- `indus-level-designer`: playable spaces, routes, pacing, and navigation.
- `indus-gameplay-systems`: non-weapon interactions, traversal, and player feedback systems.
- `indus-procedural-generation`: procedural geometry, placement, and variation tools.
- `indus-terrain-geology`: terrain, erosion, rock formations, cliffs, and caves.
- `indus-road-transport`: road networks, rail corridors, intersections, and transport layouts.
- `indus-bridge-civil-structures`: bridges, tunnels, dams, and civil structures.
- `indus-interior-design`: room layouts, furniture, interior materials, and lighting.
- `indus-props-set-dressing`: everyday props, signage, clutter, and scene dressing.
- `indus-hard-surface-modeling`: non-weapon hard-surface assets and industrial visual props.
- `indus-product-industrial-design`: consumer products, devices, furniture, and appliances.
- `indus-cloth-tailoring`: garments, seams, folds, fabric behavior, and clothing detail.
- `indus-hair-grooming`: hair, fur grooming, eyebrows, and eyelashes.
- `indus-facial-expression`: facial controls, expressions, and lip-sync shapes.
- `indus-motion-capture`: motion-capture cleanup, retargeting, and validation.
- `indus-crowd-population`: background crowds, pedestrians, and population systems.
- `indus-vehicle-traffic`: non-combat vehicle traffic, parking, and road pathing.
- `indus-weather-atmosphere`: weather states, fog, wind, rain, and atmosphere.
- `indus-cloud-sky`: clouds, cloud shadows, sky lighting, and time-of-day transitions.
- `indus-water-physics`: visual water simulation, splashes, wakes, and fluid caches.
- `indus-destruction-debris`: fictional environmental breakage and debris visuals.
- `indus-particle-effects`: dust, leaves, rain, snow, sparks, and other visual particles.
- `indus-compositing`: render passes, mattes, atmosphere, and finishing.
- `indus-color-grading`: shot matching, exposure, and final color pipeline.
- `indus-render-optimization`: render time, sampling, denoising, and memory tuning.
- `indus-game-engine-integration`: engine import, materials, LOD, and scene integration.
- `indus-technical-animation`: control rigs, procedural animation helpers, and secondary motion.
- `indus-uv-topology`: mesh topology, UVs, texel density, and normals.
- `indus-accessibility-ux`: readability, interface feedback, subtitles, and accessibility checks.
- `indus-build-release`: packaging, dependency checks, exports, and release builds.
- `indus-documentation-manifest`: asset manifests, naming, provenance, and handoff docs.
- `indus-regression-test`: repeatable regression checks after project changes.

Use the smallest set of agents that covers the task. Do not invoke all 50 for every request. Assign non-overlapping file ownership for parallel work, and let the parent session integrate results and run independent QA.

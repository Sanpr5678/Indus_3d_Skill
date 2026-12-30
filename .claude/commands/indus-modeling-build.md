# Indus Modeling Build

Use this command for an actual 3D modeling or asset-construction task.

## Required execution

1. Read `CLAUDE.md`, `SKILL.md`, `INSTRUCTIONS.md`, Manual 76 and the relevant subject manual (character, vehicle, architecture, vegetation, environment, prop or hard-surface).
2. Parse the complete brief and create a requirement ledger: dimensions/scale, silhouette, camera distance, material zones, moving parts, interaction, topology, UVs, LODs, target engine and delivery format.
3. Inspect the real project, source files, references, installed DCC tools and available asset libraries. Verify provenance/licences for external assets. Respect any original-from-scratch requirement.
4. Inspect `.claude/agents/` and use the native Agent tool for independent specialists when available: modeling, organic topology, hard-surface, materials, technical art and independent QA. Parallelize independent research/inspection. Do not simulate agent execution.
5. Select construction methods by shape: sculpt/retopology, subdivision, bevel/hard-surface, Boolean, curve/sweep, CAD/NURBS, procedural nodes or modular kit. Use more than one method where the asset benefits.
6. Preserve the original project. Create a versioned working copy or additive collection. Keep procedural/non-destructive sources where practical.
7. Build primary silhouette, secondary structure, tertiary detail, UVs, bakes and materials in that order. Validate mesh integrity, normals, highlight flow, intersections, pivots and hierarchy.
8. Save native editable files, create camera-appropriate preview renders, inspect defects and iterate. Export/import into the target engine only when that toolchain is available.
9. Run applicable audit scripts and record their limitations. Independent QA must inspect the result, not merely read the plan.
10. Deliver native source, exports, render evidence, asset manifest, QA report and exact paths.

## Hard reporting rules

- Blockout geometry is not a finished hero asset.
- Polygon count alone is not quality.
- Never claim an application, plugin, agent, asset or engine test was used unless verified.
- Report PASS/PARTIAL/BLOCKED/NOT TESTED with evidence.

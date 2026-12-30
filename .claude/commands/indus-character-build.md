# Indus Character Build

Use this command for an actual human/creature character task in this repository.

## Required execution

1. Read `CLAUDE.md`, `SKILL.md`, `INSTRUCTIONS.md`, Manuals 75, 76, 61, 50, 48, 40, 37 and 27. Add any task-specific manuals.
2. Inspect the actual supplied project, references, existing assets, installed applications, available integrations and target platform. Do not invent an input project or claim a tool is installed without checking.
3. Create a requirement ledger from the user's entire brief. Include design identity, anatomy, face, hands/feet, clothing, hair, materials, topology, rig, facial controls, animation, LOD, export, render and delivery.
4. Inspect `.claude/agents/` and use the native Agent tool to launch real independent workers when that tool is available. Assign bounded tasks to the character artist, organic modeling/topology, rigging/animation, hair/clothing, materials and independent QA specialists as applicable. Launch independent research/inspection tasks in parallel. Do not fake agents with roleplay or claim they ran unless tool calls actually succeeded.
5. If native Agent execution is unavailable, state that plainly and proceed as one lead with labelled specialist passes.
6. Preserve all original project files. Work in a versioned copy or additive collection. Never silently delete, rename or overwrite user assets.
7. Build the character in stages: references and silhouette; primary anatomy; secondary forms; face/hands/feet; clothing and hair; high-poly sculpt; deformation retopology; UV/bakes; materials; skeleton/weights; facial shapes; pose tests; LOD/export.
8. Use the installed appropriate DCC tools. If Blender is available, run `tools/character_scene_audit.py` against the saved output. Create preview renders and inspect front/side/rear/three-quarter views plus deformation poses. Import into UE5 only when available and verify there.
9. Independent QA must compare the result against the brief and reference set, record defects and require correction/re-render cycles.
10. Deliver native editable source, exports, reference/provenance manifest, renders, audit report and a concise test log.

## Hard reporting rules

- Distinguish BLOCKOUT, WIP, PROTOTYPE and production-ready work.
- Never describe primitive-only geometry as a finished realistic character.
- Never equate a high-poly sculpt with animation-ready topology.
- A structural audit does not prove visual quality or engine compatibility.
- Report PASS/PARTIAL/BLOCKED/NOT TESTED per deliverable, with exact paths and evidence.
- If required input files are absent, create a clearly labelled original test asset only if the user's brief permits it; otherwise report the blocker instead of inventing their character.

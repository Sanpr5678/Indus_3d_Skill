# Indus 3D Studio

Use the repository-level `SKILL.md` as the entry point. It connects the original 46 MB skill archive with the added Advanced Expansion and Character Studio AAA module.

**Important:** The original archive is retained byte-for-byte; new material is additive. Download the repository ZIP to receive the original archive plus all new manuals.

- Original skill archive: `Indus-3D-Studio-ALL-IN-ONE-High-Graphics.zip`
- Skill entry point: `SKILL.md`
- Character production module: `INDUS-3D-ADVANCED-EXPANSION/CHARACTER-STUDIO-AAA/`


## Production execution and quality gates
The Skill entry point now requires Manuals 49–50 for runtime tool discovery, real agent capability checks and strict visual acceptance of horses, human characters, vehicles, trees and Indian environments.

When Python is available, run:
`python tools/toolchain_audit.py --json`

This read-only report discovers local CLI applications and selected Python modules. It does not install software or prove that an application, remote connector or agent runtime is controllable. See `SKILL.md` for the mandatory execution workflow.


## Manual 51 — Asset-first production
Manual 51 requires searching existing and licensed asset libraries before building hero assets from scratch, verifying exact asset-specific licences and attribution, maintaining an asset manifest, inspecting imported assets, and using CPU-aware optimization without presenting primitive blockouts as finished work. See the Character Studio index and root `SKILL.md`.


## Manual 52 — Practical demo-based learning
Manual 52 adds a practical example-based learning system: ten required demo project categories, editable native source files, references, wireframes, textures, renders, manifests, licences and repeatable QA. Claude must inspect relevant completed demos before substantial 3D work and record which examples were actually used. The manual establishes the library structure and completion criteria; it does not falsely claim that the ten binary demo projects already exist.

## Manual 53 — Production case studies and evidence-based QA
Manual 53 turns real production reports into repeatable learning cases. It requires clear imported-versus-original attribution, exact asset licence verification, separate trademark review, subsystem-level QA for vehicles/humans/horses/environments, current-runtime tool audits and evidence-backed PASS/WIP/FAIL/NOT TESTED/NOT DETECTED reporting. It treats triangle and material counts as diagnostics rather than standalone quality proof.

## Manual 54 — V8 production recovery work
Manual 54 turns the reported remaining work into mandatory executable tasks: complete the imported car's wheel/steering/suspension systems; source, rig and validate a human; source, rig and gait-test a horse; build separate regionally coherent Indian village and city scenes; and build a Japanese garden with multiple detailed tree assets. It requires local/online asset search before asking the user for uploads, current-runtime tool checks, editable project files, renders and animation/deformation QA. V8 must not be marked complete until these work packages pass.


## Blender QA utility update
The read-only tools/blender_qa.py audit now includes triangle counts, image-texture nodes and missing image paths, armature/bone and mesh-binding data, actions/keyframes, constraints, drivers and camera presence. It is a structural audit, not a visual-quality or behaviour test; use the relevant Manual 54 motion/deformation tests as well.

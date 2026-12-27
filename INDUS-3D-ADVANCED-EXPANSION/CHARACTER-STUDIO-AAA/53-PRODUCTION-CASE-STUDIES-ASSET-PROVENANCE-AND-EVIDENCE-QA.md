# Manual 53 — Production Case Studies, Asset Provenance and Evidence-Based QA

## Purpose
Convert real production outcomes into inspectable teaching cases. Claude must learn to distinguish a strong result from a completed result, imported work from original modelling, measured metrics from visual quality, and verified capabilities from assumptions.

This manual records the vehicle improvement report supplied by the project owner as a case-study pattern. It is not a claim that this repository itself contains or has independently tested that vehicle project.

## Case study: asset-first vehicle improvement

### Reported outcome
The supplied production report described:
- A tool audit that found Blender's Python module and FFmpeg in that specific runtime.
- A licence-aware asset acquisition script.
- A quality gate that rejected an earlier vehicle reporting 25,000 triangles and zero textured materials.
- A later imported vehicle reporting approximately 213,000 triangles and 19 textured materials, with front, rear and interior renders.
- The improved vehicle was an imported Khronos CC BY 4.0 model, not an original model created by Claude.
- Wheel animation and suspension remained unfinished.
- The imported model reportedly contained Khronos logos; logo/trademark treatment must be reviewed separately from the model's copyright licence.
- Human, horse, Indian village/city, Japanese garden and tree improvements remained outstanding.
- Unreal, Houdini, ZBrush, Maya, Substance, SpeedTree and native agent tools were not detected in that particular runtime.

Treat all of these as a user-supplied run report, not independently verified repository facts. When repeating a runtime audit, rerun it and record the actual environment, date and output. Do not generalize one machine's tool availability to all Claude environments.

### What this case teaches
1. Asset-first sourcing can produce a better base than procedural primitives when a suitable, compatible, licensed asset exists.
2. Importing and rendering an existing asset is not the same as creating it. Clearly identify the source creator and the work Claude actually performed.
3. Triangle count and textured-material count are useful diagnostics, not a complete quality score. Inspect silhouette, proportions, topology distribution, UVs, texture resolution, material correctness, normals, shading, scale, pivots, interior completeness and target-engine compatibility.
4. A beautiful render does not prove animation, suspension, physics, rigging, or game-engine readiness.
5. A PASS in one gate does not mean the whole asset or project is complete. Report each subsystem separately.
6. Trademarked logos and brand marks need a separate review. A model's CC BY licence does not automatically grant trademark endorsement or remove brand-mark restrictions.
7. Never invent a model download, licence check, tool detection, render, test, or agent execution. Cite the exact evidence file or mark it NOT VERIFIED.

## Asset provenance and attribution workflow

For every externally sourced model:
- Record exact asset title, creator, source page and direct download/source URL.
- Record the licence applying to that exact asset and preserve the licence text or a stable source record.
- Record required attribution verbatim, plus modifications made.
- Verify whether commercial use, modification, redistribution and inclusion in a downloadable Skill ZIP are permitted.
- Keep the original downloaded file unchanged in source/original and do edits in source/working.
- Record download date, file hash, file format, scale, units, texture dependencies and import settings.
- Check logos, trademarks, recognizable brands, likenesses and other separately governed elements.
- If redistribution permission is unclear, keep the asset out of the distributable ZIP and provide a source link/reference only.
- Never treat a repository-wide licence as proof that every file in that repository has the same licence.

### Example attribution record
The supplied report states this attribution for the imported car:
Car Concept © 2024 Darmstadt Graphics Group GmbH, Eric Chadwick.

The report identifies the model as CC BY 4.0. Before redistributing or reusing it, verify the original Khronos asset page and exact licence terms, retain the required attribution and identify modifications. The reported presence of Khronos logos must be separately assessed; do not imply that CC BY model licensing grants trademark rights.

## Evidence-based quality gates

### Vehicle gate
Check and report each item independently:
- Exterior: front, rear, side and three-quarter views.
- Interior: cockpit, seats, dashboard, steering wheel and visible cabin details.
- Geometry: silhouette, panel transitions, wheel arches, glass, lights, mirrors, underbody where visible.
- Mesh: topology distribution, normals, non-manifold issues, UVs and scale.
- Materials: actual image textures, map assignments, resolution, color-space settings and material separation.
- Mechanical setup: wheel pivots, steering, rolling rotation, suspension travel and contact/grounding.
- Export: hierarchy, transforms, pivots, texture paths and target-engine import test.

A high triangle count or many material slots alone cannot pass the vehicle gate. If wheel animation or suspension is absent, report those as WIP even if static renders pass.

### Human-character gate
Do not accept a face-only or mannequin-like character as a complete hero character. Inspect:
- Full-body proportions and multi-view silhouette.
- Face, ears, hands, feet and clothing construction.
- Hair/groom and material layering.
- Retopology, deformation-friendly edge flow, UVs and texture sets.
- Skeleton hierarchy, skin weights and deformation tests at shoulders, elbows, wrists, hips, knees, ankles and neck.
- Neutral pose plus several representative movement poses.
- Export and re-import in the actual target runtime where available.

### Horse/quadruped gate
Do not accept a horse-shaped primitive assembly as a finished animal. Inspect:
- Species-appropriate head, muzzle, neck, torso, shoulder, barrel, hindquarters and leg proportions.
- Joint placement, hooves, mane and tail.
- Coat, mane and hoof materials.
- A quadruped skeleton and deformation-aware skin weights.
- Walk/trot animation review, hoof contact, foot sliding and limb deformation.
- Multi-view silhouette and close-up evidence.

### Environment and vegetation gate
For Indian and international scenes, record the selected region and reference basis. Check architectural identity, vegetation suitability, ground materials, prop scale, lighting, weather, scene composition and repetition. For trees, inspect trunk taper, root flare, branch hierarchy, crown silhouette, leaf scale, material response and wind behaviour. A single attractive camera view cannot establish a complete environment pass.

## Runtime tool and agent audit reporting
- Record detected tools, versions, detection method and whether each tool is actually controllable.
- Separate installed, discoverable, executable, GUI-controllable and used states.
- Record the exact audit output and date in the project report.
- A Python import does not prove a full desktop application or GUI is available.
- FFmpeg availability does not make it a 3D modelling application.
- Report unavailable tools as NOT DETECTED IN THIS RUNTIME, not universally unavailable.
- Use native subagents only when the current runtime exposes actual delegation. Otherwise report that work was performed by one agent/session; never fabricate agent roles or IDs.

## Required project report format
Every substantial delivery must contain a report with:
- Task and environment/runtime details.
- Tools detected, tools actually used and tool versions.
- Asset source, creator, licence, attribution, modifications and redistribution status.
- Original vs imported vs modified work breakdown.
- Measured metrics with the measurement method.
- Evidence file paths for renders, wireframes, textures, animation tests and exports.
- Per-subsystem status: PASS, WIP, FAIL, NOT TESTED or NOT DETECTED.
- Remaining work and exact next verification step.

Use these status meanings consistently:
- PASS: the stated check was performed and passed with evidence.
- WIP: some work exists but a required part remains incomplete.
- FAIL: the check was performed and did not meet its acceptance criteria.
- NOT TESTED: no valid test was performed.
- NOT DETECTED: the required tool or capability was not found in this runtime.

Never label an entire vehicle, character, environment or Skill complete merely because one render or one metric passed.

## Human and horse asset acquisition next steps
When suitable human or horse base models are requested:
1. Search the existing project, installed asset libraries and accessible approved sources.
2. Search for compatible FBX or GLB candidates with clear asset-specific licensing.
3. Inspect anatomy, topology, UVs, texture maps, rig compatibility and source quality before selection.
4. Confirm redistribution permissions before including files in a Skill ZIP.
5. Import a working copy; preserve the original.
6. Adapt the rig, materials and proportions to the intended project.
7. Test deformation and animation; do not claim a model is rigged merely because a skeleton exists.
8. Record the exact source and remaining work.

Do not ask the user to upload a base model before completing a reasonable documented search of sources available to the current runtime. If no suitable licensed and accessible model is found, explain the search scope and request an upload only as the next practical route.

## Link to Manual 52
Manual 52 defines the ten practical demonstration projects and the example-based learning workflow. Manual 53 adds real production case-study interpretation, provenance, subsystem-level status reporting and stronger evidence-based acceptance gates. Read both together.

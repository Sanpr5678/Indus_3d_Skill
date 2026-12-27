# Manual 52 — Practical 3D Demo Training Library and Example-Based Skill Acquisition

## Purpose

Indus 3D Studio must learn from inspectable production examples, not only prose instructions. This manual establishes a practical, versioned library of complete 3D demonstration projects. Claude must inspect each relevant example's editable source, scene hierarchy, topology, UVs, materials, textures, rigs, animation, lighting, render settings and QA evidence, then transfer the demonstrated principles to a new task.

This is Skill-level example-based learning and retrieval. It does not fine-tune Claude's underlying model or create permanent model training. Never describe it as model training.

## Non-negotiable rules

1. A reference image alone is not a complete demo. A useful demo includes an editable native project (for example .blend or a verified receiving-engine project), supporting textures/assets, concise README, and evidence.
2. Never fabricate demo files, renders, screenshots, topology, rigging or QA reports. Mark missing items as PLANNED, INCOMPLETE or NOT TESTED.
3. Do not substitute primitive blockouts for finished examples. Blockouts may be included only as a clearly labelled stage alongside the finished target.
4. Preserve original project files. Work on copies or versioned branches; never overwrite a source demo during experiments.
5. Respect each asset's licence. Keep creator/source, licence text or URL, attribution, modification and redistribution terms in the demo manifest. Do not package assets whose redistribution terms are unknown.
6. The demo library is a teaching reference, not a universal template. Extract principles and adapt proportions, design, topology, materials and composition to the current brief.
7. Do not claim Claude has learned from an example unless the relevant files were actually opened and inspected during this task. Record which demo IDs were consulted.

## Required library structure

Create this additive structure in the Skill workspace. If the repository has no demo assets yet, create the folders and documentation, then populate them through actual production tasks—do not invent binary projects.

```text
demo-training/
  README.md
  DEMO-INDEX.csv
  schemas/
    demo-manifest.schema.json
    qa-checklist.md
  01-human-character/
  02-horse-creature/
  03-vehicle/
  04-tree-vegetation/
  05-architecture-interior/
  06-indian-environment/
  07-international-environment/
  08-natural-water-weather/
  09-pbr-material-lookdev/
  10-cinematic-lighting-vfx/
  templates/
    demo-readme-template.md
    review-report-template.md
```

Every completed demo folder must contain:
- `README.md`: brief, intended skill level, software/version, learning objectives and exact contents.
- `project/`: editable native source files and linked project dependencies where redistribution is allowed.
- `references/`: reference images or source links with attribution and observed-vs-inferred notes.
- `textures/`: actual texture files and a map/channel description; do not include empty placeholder maps.
- `renders/`: genuine preview/final renders, with camera and render settings recorded.
- `wireframes/`: genuine screenshots or exports showing topology and important construction.
- `qa/`: completed checklist, test evidence, known defects and status.
- `licenses/`: source and licence records for every third-party asset.

## Ten required demonstration projects

Build these as ten separate, small but complete, inspectable projects. Choose a manageable scope that can be finished and validated; quality and completeness matter more than scene size.

### DEMO-01 — Human character
Show front/side/three-quarter views, proportion blockout, anatomy pass, face and hands, clothing layers, hair construction, high-poly/low-poly relationship, retopology, UVs, texture maps, rig hierarchy, skin weights and deformation poses. Include neutral pose and a small expression/pose set. QA face silhouette, hands, joints, shoulders, elbows, hips, knees and feet. Use an original or properly licensed design; do not copy a living person's likeness without authorization.

### DEMO-02 — Horse or quadruped
Show species-appropriate proportions, skull/muzzle, neck, torso, shoulder/hip masses, legs, joints, hooves, mane/tail groom, coat materials, quadruped skeleton, skinning and a short walk/trot test. Include side/front/three-quarter views and close-ups. QA limb alignment, hoof contact, foot sliding, joint deformation and silhouette. Do not use a human rig as a substitute.

### DEMO-03 — Vehicle
Use a clearly identified vehicle class and a coherent design. Show body panels, wheel/tire geometry, glass, lights, mirrors, interior details, underbody where visible, material separation, UVs, pivots and steering/wheel animation. Include close-ups and wireframe. QA wheel grounding, symmetry where intended, panel gaps, shading, scale and export. Avoid generic box-on-wheels results.

### DEMO-04 — Tree and vegetation
Choose a named species or explicitly label a visual approximation. Show trunk taper, root flare, branch hierarchy, crown silhouette, leaf/frond arrangement, bark and leaf materials, translucency where supported, wind response and LODs. Include close-up bark/foliage views and a canopy silhouette. QA botanical plausibility, repetition, shading, leaf scale and performance.

### DEMO-05 — Architecture and interior
Build one small, complete building/interior with floor plan, elevations, wall thickness, openings, roof logic, structural rhythm, doors/windows, furniture/set dressing, trim and material variation. Include orthographic views, cutaway or plan view, detail views and a lit final camera. QA scale, circulation, intersections, UVs, lighting and scene organization.

### DEMO-06 — Indian environment
Select a specific region and scene type (for example Himalayan settlement, Bengal courtyard, Rajasthan street, Kerala waterside or Northeast hillside). Record the regional reference basis. Build a small coherent environment with locally appropriate architecture, vegetation, ground, props, materials and atmosphere. Avoid mixing unrelated regional motifs. Include a location/asset breakdown and reference comparison.

### DEMO-07 — International environment
Select one distinct region and scene type (for example Japanese garden, Mediterranean street, Alpine village or North African courtyard). Establish architectural and ecological identity from references. Build a compact, coherent environment with detailed set dressing, vegetation, PBR and motivated lighting. Do not rely on generic cultural clichés.

### DEMO-08 — Water and weather
Create a contained test scene with water surface, shoreline/container, contact objects, rain or wind response, ripples/splashes and a weather transition where supported. State whether each effect is a physical simulation, a particle/shader approximation or a hand-authored animation. Include playback evidence, caches and performance notes. Do not mislabel visual approximations as physical simulation.

### DEMO-09 — PBR material look-development
Create a material study with several distinct real-world material families (for example painted metal, bare metal, wood, stone/concrete, fabric and rubber). Include source textures or procedural node graphs, UV/texel-density notes, base color, roughness, metallic and normal discipline, close-up renders under consistent lighting and a material QA sheet. Do not use one generic shader for every surface.

### DEMO-10 — Cinematic lighting and VFX
Create a compact scene with a clear subject, camera, motivated key/fill/rim or environment lighting, atmosphere and a small set of layered visual effects. Include render passes or node graph evidence where available, effect controls, preview/final settings and performance notes. Clearly distinguish real simulation from shader/particle cheats.

## Example-based task workflow (mandatory)

At the start of every non-trivial 3D task:

1. Parse the user's brief into subject, style, target use, camera, fidelity, software and delivery requirements.
2. Search `DEMO-INDEX.csv` and select the closest 1–3 relevant demos. Cross-domain examples may be used for materials, lighting, rigging or composition, but explain why.
3. Open and inspect the actual native project and supporting evidence. Do not rely on demo titles or README alone.
4. Record the consulted demo IDs, exact files inspected, useful techniques, and limitations in the task's `reports/demo-learning-notes.md`.
5. Create a fresh task-specific design/technical plan. Do not copy the demo's identity or blindly duplicate its geometry.
6. Build a first pass, render a comparable camera, and compare against both the user's references and the selected demo's relevant quality criteria.
7. Identify concrete gaps, fix them, re-render and re-test. Preserve checkpoints and source files.
8. Record which techniques transferred successfully and which did not. Add a new demo only after it meets the completion gate below.

If no relevant completed demo exists, say so in the report and use specialist manuals plus verified external references. Do not pretend an incomplete demo is a finished training example.

## Demo manifest

Each demo must have a `demo-manifest.json` with:
- `demo_id`, `title`, `status` (PLANNED/IN_PROGRESS/REVIEW/PASS), `subject`, `region_or_species` where relevant.
- `software`, exact versions, operating system and hardware constraints.
- `native_project_files`, `textures`, `renders`, `wireframes`, `qa_reports`.
- `references` with creator/source URL and observed/inferred notes.
- `third_party_assets` with asset name, creator, source, licence, attribution, modification and redistribution status.
- `learning_objectives`, `techniques_demonstrated`, `known_limitations`.
- `verification` listing who/what inspected each deliverable and the date.

## Review and completion gate

A demo is PASS only when:
- The native project opens in the stated software/version.
- Dependencies and textures resolve, or missing dependencies are clearly documented.
- The subject is complete enough to demonstrate its stated learning objectives.
- Genuine renders and construction evidence exist.
- Topology/UV/material/rig/animation/physics checks are included when relevant.
- A second review pass records defects and confirms fixes or labels unresolved defects.
- Licence and attribution records are complete for packaged third-party assets.
- A fresh reviewer can reproduce the main inspection steps from the README.

Use REVIEW for incomplete QA, IN_PROGRESS for unfinished work, and PLANNED when no actual project exists. Never promote a demo to PASS based on a beauty render alone.

## Retrieval and continuous improvement

- Maintain `DEMO-INDEX.csv` with one row per demo: ID, subject, region/species, status, native project, software, key skills, last verified.
- Prefer demos that match the target subject and output type; do not retrieve every demo for every task.
- When a user corrects an output, record the correction as a new acceptance criterion and update the relevant demo only after reproducing and verifying the fix.
- Keep before/after renders and review notes; never erase failed attempts that explain a useful correction.
- Re-check project compatibility when software versions change.
- Keep demo library updates additive and versioned. Never silently replace a known-good demo.

## Final reporting

For every task using this system, report:
- Demo IDs actually inspected (or “none available”).
- Native project files actually opened.
- Techniques transferred.
- Render/QA comparisons performed.
- Result: PASS, WIP, BLOCKED or NOT TESTED.
- Any new demo created and its current verification status.

A training library is only useful when it contains real, inspectable projects. Documentation can establish the system, but it cannot stand in for the ten completed demo assets.

# 10 — Character QA and Delivery

## 1. Visual QA
- Silhouette reads in all required views.
- Proportions match the approved brief.
- Face, hands and feet have intentional forms.
- Clothing construction is coherent.
- Hair and accessories do not float or intersect.
- Materials read correctly under neutral lighting.
- No obvious shading, normal or baking artifacts.

## 2. Technical QA
- No accidental non-manifold geometry or open holes.
- No unintended duplicate/intersecting surfaces.
- UVs have valid coverage and padding.
- Required textures exist and use correct color spaces.
- Rig hierarchy and names are valid.
- Skin weights behave in test poses.
- Animation clips have correct range and root behavior.
- LODs preserve silhouette and transition cleanly.
- Export re-imports with correct scale, axes, materials and skeleton.

## 3. Performance QA
Measure in the target engine:
- Triangle and vertex counts.
- Material slots and draw calls.
- Texture memory.
- Shader complexity.
- Skinning and animation cost.
- Hair/cloth cost.
- LOD switching behavior.
Record platform, engine version, test scene and measurement method.

## 4. Required handoff
Deliver only files that actually exist:
- Editable source project.
- High-poly source where appropriate.
- Game-ready mesh.
- Texture maps and material setup.
- Rig and skeleton documentation.
- Animation clips.
- LOD and collision assets if required.
- Reference/model sheets and review renders.
- Exported FBX/GLB or other requested formats.
- QA report and known limitations.

## 5. Honest status labels
Use one of:
- **Concept only** — image or design, no 3D mesh.
- **Blockout** — proportions and silhouette in 3D, not final.
- **Sculpt complete** — high-resolution sculpt, not game-ready.
- **Retopology complete** — production topology, not necessarily rigged.
- **Rigged** — skeleton and skinning created; animation tests may remain.
- **Game-ready candidate** — optimized and exported; target-engine QA remains.
- **Validated delivery** — export re-imported and required tests passed.

Never claim "AAA complete" from a single render. List what was tested and what remains.

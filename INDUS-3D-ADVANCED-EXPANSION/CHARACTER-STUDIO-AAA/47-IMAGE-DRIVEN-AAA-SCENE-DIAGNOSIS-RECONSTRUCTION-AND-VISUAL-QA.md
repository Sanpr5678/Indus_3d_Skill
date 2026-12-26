# 47 — Image-Driven AAA Scene Diagnosis, Reconstruction and Visual QA

## Purpose
Use this manual whenever the user supplies a screenshot, render, reference image or preview and asks to fix weak visual quality. Treat the supplied image as evidence of visible defects, not as proof of the underlying scene graph, mesh topology, rig, simulation or software setup.

## 1. Inspect before editing
- Identify the intended subject, style, camera framing, composition and elements that must remain.
- Separate observed defects from assumptions. Do not claim to know hidden topology, rigging, physics settings or source assets from a single image.
- Build a defect register ranked by visual impact: silhouette/proportions, anatomy, geometry, materials, lighting, environment, composition, rendering artifacts and performance.
- Ask for the project/source file only when needed to make actual edits; otherwise provide a clearly labelled diagnosis or prompt.

## 2. Reference-led specialist passes
Assign only the roles required by the image:
- Art director/reference analyst: composition, style, silhouette and visual targets.
- Subject specialists: horse/creature, human/character, vehicle, architecture, props or vegetation as applicable.
- Technical artists: topology, UVs, PBR, shaders, groom, rigging, animation, physics and optimization.
- Environment/lighting artists: terrain, foliage, water, atmosphere, camera and lighting.
- Integration and independent QA: consistency, render inspection and defect closure.

Use actual independent sub-agents only if the runtime supports them. Otherwise perform labelled specialist passes and do not claim agents ran.

## 3. Modeling and anatomy
- For horses, use Manual 25 and 40; evaluate equine proportions, head/muzzle, neck, shoulder, chest, barrel, hindquarters, joints, legs, hooves, mane, tail, saddle fit, topology, rig and deformation.
- For humans, use Manuals 27, 37 and 40; evaluate head/face, hands, fingers, torso, pelvis, limb proportions, clothing construction, skinning, facial controls and pose.
- For buildings, trees, rocks, grass and props, use correct scale, structural logic, species/material-specific forms and layered detail.
- Do not substitute primitive blockouts or smooth toy-like shapes for finished assets. Mark unfinished work WIP.

## 4. Materials and environment
- Use Manual 43 for PBR, shader, lighting, foliage, wetness, atmosphere and color management.
- Check base color, roughness, metallic, normal, ambient occlusion, UV scale, texel density, texture resolution and mip behavior where applicable.
- Avoid plastic-looking surfaces, repeated texture patterns, blurry detail, over-sharpening and excessive gloss.
- For water, use Manuals 41 and 44; distinguish a true simulation from a shader or particle approximation.
- For regional scenes, use Manual 39; preserve the requested location/style rather than replacing it with a generic environment.

## 5. Image comparison and correction loop
1. Preserve the original project and create a versioned checkpoint or duplicate.
2. Match camera framing and approximate lighting before judging differences.
3. Compare silhouette, proportions, material response, detail density, grounding, shadows, reflections and composition.
4. Fix the highest-impact defects first; avoid polishing tiny details while major forms remain wrong.
5. Render a preview at a useful inspection resolution.
6. Inspect full frame and close-ups; check more than one view for 3D assets.
7. Record each defect as OPEN, FIXED, BLOCKED or NOT TESTED with evidence.
8. Repeat until all critical defects are fixed or clearly documented as blocked.

## 6. Toolchain and truthful reporting
- Inspect the actual runtime, installed applications, versions, plugins, hardware and project format before choosing tools.
- Use Blender and Unreal Engine 5 together when both are available and useful; select other tools only when installed/licensed/accessible and appropriate.
- Never claim a mesh, rig, material, simulation, render or export was changed unless the relevant application actually performed and verified it.
- A text prompt is not a project edit. A single screenshot cannot verify hidden geometry, rigging or physical simulation.
- Report deliverables, changed files, preview/final render paths, test evidence, remaining defects and PASS/FAIL/WIP/NOT TESTED status.

## 7. Preservation rules
- Do not delete, overwrite or simplify original assets or skill content without explicit authorization.
- Make additive or narrowly scoped changes, retain source files, and keep recoverable checkpoints.
- Preserve the reference composition unless the user explicitly asks for a redesign.

## Acceptance gate
A result is not AAA merely because it is attractive at thumbnail size. It must pass subject-specific anatomy/silhouette checks, material and lighting checks, multi-view or multi-frame inspection where relevant, and a documented defect review. If critical checks cannot be performed, state the limitation and label the result WIP or NOT TESTED.

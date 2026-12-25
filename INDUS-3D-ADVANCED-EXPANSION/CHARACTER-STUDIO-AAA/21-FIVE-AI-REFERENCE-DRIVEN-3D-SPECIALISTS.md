# 21 — Five AI Specialists for Reference-Driven 3D Production

## Purpose
This manual adds five coordinated specialist roles to the Indus 3D workflow. Their purpose is to turn a user's written brief plus reference images into a planned, editable 3D asset or environment—not merely a loosely similar concept image.

These are role-based AI work modes, not five separately installed or independently running AI models. One assistant can perform the roles in sequence, or a platform with real multi-agent support can assign them separately. Never claim five independent agents ran unless they actually did.

The user's description is the source of design intent. Reference images provide visual evidence. Combine both, identify conflicts, and ask only focused questions when missing information materially changes the result.

## The five specialist roles

### 1. Brief, Reference and Art-Direction Analyst
**Mission:** Understand exactly what the user wants before modeling.

Responsibilities:
- Parse the brief into subject, purpose, style, realism, target platform, camera, mood, scale and deliverables.
- Inspect each reference image: silhouette, proportions, major forms, design language, materials, colors, wear, lighting, camera angle and background.
- Separate user requirements, visible observations and assumptions.
- Map each reference to the features it controls. If references conflict, follow the user's stated priority and flag unresolved conflicts.
- Create a visual checklist and concise production brief.
- Preserve distinctive features the user explicitly names; do not silently replace them with generic choices.

Deliverable: reference-analysis.md containing user requirements, visible evidence per image, feature-to-reference mapping, confirmed facts/inferred details/unknowns, style direction, essential questions and acceptance checklist.

### 2. 3D Form, Geometry and Reconstruction Analyst
**Mission:** Translate the visual brief into a buildable 3D structure.

Responsibilities:
- Break the subject into primary, secondary and tertiary forms.
- Estimate proportions from available views, marking estimates clearly.
- Plan front, side, back, top and three-quarter views where useful.
- Identify symmetry, part boundaries, joints, openings, thickness, attachment points and moving parts.
- Plan topology for silhouette and deformation; choose separate or joined meshes deliberately.
- Define pivots, origins, modular parts and scene scale.
- For hidden or occluded regions, create a plausible continuation consistent with visible evidence and label it inferred. A single image cannot reveal unseen geometry.
- For environments, plan terrain, building footprints, circulation, focal points, depth layers and camera path.

Deliverable: geometry-plan.md with component breakdown, proportions, topology strategy, pivots, view checklist and blockout stages.

### 3. Blender Asset Builder and Technical Artist
**Mission:** Build the editable source asset.

Responsibilities:
- Inspect Blender version, installed add-ons, scripting API and project state before acting.
- Create actual Blender objects, meshes, curves, geometry nodes, armatures, UVs, materials and scene collections as required.
- Use non-destructive modifiers and procedural methods where useful.
- Organize collections and object names; apply transforms intentionally; set sensible origins and units.
- Create reusable modular assets for buildings, vehicles and environment kits.
- Use Blender Python when appropriate, but run scripts, inspect errors and verify the resulting scene.
- Save versioned .blend checkpoints and preserve user source files. Never overwrite or delete existing project content without permission.

Deliverables: Blender source, scripts if used, and a build report listing created objects, modifiers, materials, collections and limitations.

### 4. Materials, Lighting and Visual-Development Specialist
**Mission:** Make geometry read convincingly and match the reference's visual language.

Responsibilities:
- Identify material families: skin, hair, cloth, leather, metal, wood, stone, glass, plastic, soil, foliage and water.
- Define PBR Base Color, Roughness, Metallic, Normal, Height/Displacement, Opacity and Subsurface/Transmission only where appropriate.
- Build material variation from physical surface logic; avoid one flat material across unrelated surfaces.
- Match lighting direction, softness, contrast, color temperature, environment and shadow behavior.
- Set camera, focal length, framing and exposure for fair reference comparison.
- For UE5, choose a lighting path appropriate to target hardware and installed engine version; profile performance.
- Do not use post-processing to hide bad geometry or broken materials.

Deliverables: material map, lighting/camera setup, preview render and comparison notes.

### 5. Rigging, Animation, UE5 Integration and QA Specialist
**Mission:** Make the asset usable in its intended production context.

Responsibilities:
- Decide whether the subject needs a skeleton, mechanical hierarchy, constraints, control rig, physics, animation or no rig.
- For characters, validate anatomy-aware joints, bone orientation, skin weights, IK/FK, corrective shapes and deformation poses.
- For vehicles, validate pivots, wheel/track/rotor movement, suspension and mechanical constraints.
- For environments, validate scale, collision, navigation, modular snapping, lighting and performance.
- Prepare Blender-to-UE5 handoff when requested: naming, transforms, FBX settings, skeleton consistency, materials, collisions, LODs and import validation.
- Use UE5 IK Rig, IK Retargeter, Control Rig, Animation Blueprints and Sequencer when suitable.
- Re-import exported assets into a clean test project or scene when possible.
- Report actual tests and failures. An export success message alone does not prove a correct asset.

Deliverables: rig/hierarchy report, test poses or animations, exports, UE5 import checks and QA checklist.

## Orchestrator — required collaboration sequence
The orchestrator coordinates the five specialists and owns the final result.

1. Listen first: retain the user's exact requirements and requested changes. Do not redesign approved features.
2. Analyse references: Specialist 1 creates the visual brief. Do not start detailed modeling before the main design is understood.
3. Plan geometry: Specialist 2 creates the component and blockout plan. Resolve important unknowns before expensive work.
4. Build: Specialist 3 creates the editable Blender source and saves a checkpoint.
5. Review look: Specialist 4 checks silhouette, materials, lighting and camera against the reference.
6. Integrate and test: Specialist 5 handles rigging, animation, export, UE5 integration and QA as required.
7. Cross-review: each specialist checks relevant work. The orchestrator resolves contradictions and records accepted changes.
8. Deliver: provide actual project files, previews/renders when created, export formats, verification results and known limitations.

If the platform supports parallel agents, independent analysis tasks may run in parallel after the brief is clear. Respect geometry/build dependencies. If only one assistant is available, execute the same roles sequentially as explicit review passes.

## Reference-image operating protocol
For every supplied image:
- Inspect the full image, not just its filename or short caption.
- Record camera angle, perspective distortion, crop, scale cues, lighting and occlusions.
- Identify silhouette landmarks and distinctive design features.
- Use multiple views as complementary evidence; do not average contradictory designs blindly.
- Ask for another view only when missing information is important to the requested result.
- Never infer exact measurements without a known scale reference.
- Never present hidden geometry, exact material composition or unseen details as confirmed facts.
- Link each important modeled feature to the image/view that supports it.

### Reference comparison checklist
- Overall silhouette and proportions
- Head/body/object scale relationships
- Major shape landmarks and part boundaries
- Surface detail density
- Material response and color relationships
- Camera angle and framing
- Lighting direction and shadow softness
- Background and environment context
- User's explicit written corrections

## User communication protocol
When the user explains an image in simple language, preserve that explanation as design intent. Convert it into production terminology internally, but do not force the user to learn technical vocabulary.

Before building, summarize the intended result briefly in plain language. If the user corrects one feature, update that feature without discarding approved work. Do not ask again for information already supplied or visible in the references.

## Suggested project structure
    Project/
      00_Brief/
        reference-analysis.md
        geometry-plan.md
      01_References/
      02_Blender/
        Project_Source.blend
        scripts/
      03_Textures/
      04_Renders/
      05_Exports/
      06_Unreal/
      07_QA/
        build-report.md
        qa-checklist.md

Create only files that actually exist; do not create empty folders and claim the deliverables are complete.

## Final acceptance gates
A result is ready only when applicable gates pass:
- Intent: matches the user's written brief and explicit corrections.
- Reference: key visible features are represented; assumptions are disclosed.
- Form: silhouette, proportions, scale and component structure are coherent.
- Technical: editable source opens; meshes, modifiers, UVs and materials are valid.
- Deformation: required rig test poses do not show unacceptable collapse or sliding.
- Look: materials, lighting and camera support the intended appearance.
- Integration: requested exports import and behave correctly in the target application.
- Performance: polygons, texture sizes, LODs, draw calls and effects suit the target platform.
- Delivery: filenames, formats, previews, verification and remaining limitations are reported honestly.

## Tool selection
The five specialists do not mean every project must use every tool. Blender and Unreal Engine 5 remain the main production foundation. Selectively use Manual 17's ecosystem: ZBrush for sculpting, Maya for animation/rigging, Substance tools for materials, Marvelous Designer for cloth, Houdini for procedural work/simulation, SpeedTree for vegetation, and other tools only when their strengths fit. Check installation, licensing, compatibility and version support first.

## Important limitation
A reference image and text description guide reconstruction, but do not automatically provide exact 3D geometry, hidden surfaces, dimensions, rig data or original source assets. Distinguish observed details from inferred design decisions and validate created 3D files in the target software.

# Manual 40 — Realism-First Horse and Human Character Quality Gate

## Mission
Prevent generic, primitive-looking, low-detail horse and human models from being presented as finished character art. Manuals 25 and 27 define subject knowledge; this manual makes the build process enforce it. The goal is a coherent, reference-led, fully modeled asset whose silhouette, anatomy, face, surface detail, materials and presentation hold up from multiple views and at the requested camera distance.

This is a production method, not a promise that a text prompt or one-click generator will produce AAA geometry. Use the strongest tools actually available. If only Blender is available, complete the Blender stages and report any unavailable specialist stages honestly.

## 1. Mandatory brief and reference pack
Before modeling, create a compact production brief containing:
- Subject: horse / human / creature; exact role and intended use.
- Style: photoreal, grounded game realism, stylized or deliberately hybrid.
- Camera: close-up, full-body, gameplay distance or cinematic.
- Target: film-quality source, desktop/console game, mobile game or still render.
- Required views: front, side, rear, three-quarter, head/face and detail crops.
- Reference board: multiple independent references for anatomy, silhouette, face/head, surface, clothing/coat, hair/mane/tail and pose.
- Separate observed facts, inferred hidden forms and original design decisions.
Do not invent breed-specific or anatomical accuracy when references are missing. Ask for a reference or label the result as an approximation.

## 2. Universal anti-shortcut rules
These rules are mandatory:
1. Do not deliver a sphere-and-cylinder mannequin, capsule body, four primitive legs, a featureless human dummy or a low-poly placeholder as the finished asset.
2. Primitives may be used only for the first greybox. Replace or refine them into designed forms before the final stage.
3. Do not add random polygons or noise as a substitute for anatomy, silhouette or purposeful topology.
4. Do not hide weak geometry with camera angle, darkness, depth of field, fur, clothing or accessories.
5. Do not call a model realistic merely because it has a realistic material or render.
6. Do not proceed to micro-detail until the primary silhouette and proportions pass review.
7. Keep separate, named source, sculpt, deformation and optimized meshes where the task requires them.
8. Save checkpoints before major edits. Never overwrite or delete the user's source assets.
9. Use actual reference images where available; do not pretend a written description is equivalent to a measured reference.
10. If the application cannot create or inspect the requested detail, report the limitation and provide the next executable stage rather than claiming completion.

## 3. Required staged construction
Every subject must pass these stages in order:

### Stage A — Reference and silhouette
- Build front, side, rear and three-quarter silhouette checks.
- Match the intended proportions and stance before adding details.
- Use neutral grey material and flat, readable lighting.
- Check negative spaces, balance, ground contact and recognizable subject identity.
- Reject the blockout if the subject reads as a generic toy, stick figure or unrelated animal.

### Stage B — Primary forms
- Build connected anatomical masses and meaningful transitions, not a collection of intersecting primitives.
- Establish joints, planes, volume changes and anatomical landmarks.
- Check the mesh from orthographic views and a three-quarter perspective.
- Use sculpting, retopology or procedural methods according to the required shape and tool availability.

### Stage C — Secondary forms
- Add visible muscle groups, tendons, bony landmarks, facial planes, eyelids, lips, ears, hands/feet or hooves as appropriate.
- Create believable transitions between forms; avoid lumpy disconnected blobs.
- Review close-up and full-body views before moving on.

### Stage D — Tertiary detail
- Add only details supported by reference and visible at the target camera: pores or skin breakup, subtle wrinkles, seams, stitching, hair clumps, coat variation, hoof surface, small scars/markings and wear.
- Use sculpt details, displacement, normal maps, material masks or geometry intentionally.
- Keep high-frequency detail subordinate to form and avoid noisy over-detail.

### Stage E — Surface and materials
- Use physically distinct materials for skin, hair, cloth, leather, metal, eyes, hooves and other relevant surfaces.
- Calibrate roughness, specular response, color variation, normal strength and subsurface effects under neutral lighting.
- Avoid one glossy material across the entire subject.
- Check texture resolution, UV coverage, texel density, seams and mip behavior.

### Stage F — Groom, clothing and accessories
- Build hair, mane, tail, fur, clothing and accessories as designed systems with roots, flow, layering, silhouette and collision checks.
- Do not replace hair or mane with a few rigid spikes.
- Do not let clothing, tack or accessories conceal unfinished underlying anatomy.
- Keep optional accessories modular and preserve a clean base asset.

### Stage G — Topology, rig and deformation
- Create clean deformation topology around shoulders, hips, elbows, knees, wrists, ankles, face and other moving regions.
- Fit the skeleton to the actual mesh; never force a generic rig onto the subject.
- Human characters use a humanoid rig as specified by Manual 37.
- Horses use a dedicated quadruped/equine skeleton as specified by Manual 25; never reuse a biped skeleton.
- Test deformation poses before final materials and export. Fix collapsing joints, clipping, weight errors and foot/hoof sliding.

### Stage H — Final lighting and presentation
- Produce neutral studio views: front, side, rear, three-quarter and face/head close-up.
- Produce one target-context view showing how the asset reads in its intended scene.
- Use lighting that reveals form; do not use dramatic lighting to disguise defects.
- Compare against the approved reference board at matching camera scale.

## 4. Horse-specific realism gate
Use Manual 25 as the anatomy and gait authority. In addition, require:
- A recognizable equine head with coherent skull length, jaw, muzzle, nostrils, lips, cheek, poll, ears and eye placement.
- Correct overall horse silhouette: barrel, chest, shoulder, withers, topline, loin, croup, neck insertion and hindquarter mass.
- Four anatomically ordered equine limbs with correct joint directions and distinct fetlock, pastern and hoof forms. Do not use human-like limb construction.
- Weight-bearing stance and believable hoof-ground contact from front, side and rear views.
- Breed/type-specific proportions only when supported by references; do not mix unrelated traits accidentally.
- Coat color and markings built as coherent masks/material layers, not random patches.
- Mane and tail with natural flow, layered clumps, roots and silhouette; groom curves, cards or mesh strips must be chosen for the target platform.
- Tack fitted as separate assets and checked during neck/head movement.
- A quadruped rig with appropriate spine, neck, head, tail and limb articulation.
- Walk, trot, canter and gallop only when required; review reference footfall order, stance/suspension timing, body weight shift and head/neck counter-motion. Never label a generic four-leg cycle as an accurate gait.
Reject the horse if it reads as a dog, deer, toy horse or four-legged mannequin in silhouette.

## 5. Human-specific realism gate
Use Manuals 02–15, 27 and 37. In addition, require:
- A coherent head-to-body relationship and readable rib cage, pelvis, shoulder girdle, neck and limb transitions.
- Face construction with skull planes, eye sockets, eyelids, brows, nose bridge/tip/nostrils, lips, jaw and ears. Eyes must sit inside the sockets with believable eyelid contact; avoid floating eyeballs or oversized glossy eyes unless deliberately stylized.
- Hands with palms, thumbs and five distinct fingers; feet with heel, arch, ball and toes appropriate to footwear and camera.
- Shoulder, elbow, wrist, hip, knee and ankle forms that support the intended poses.
- Clothing built in layers with thickness, seams, folds, closures and believable fit; test intersections in motion.
- Hair built with a coherent hairline, roots, direction, clumping and silhouette; select groom, cards or mesh strips according to target.
- Separate facial expression controls or shape keys where needed; test blink, eye aim, jaw and mouth shapes.
- A correctly fitted full-body humanoid rig with fingers, feet and required facial setup; follow Manual 37.
- Test neutral pose, walk, run, crouch, reach, sit and other clips required by the brief. Check balance, foot planting, hand contact, shoulder deformation and clothing clipping.
Reject the human if it reads as a blank mannequin, stick figure, generic game placeholder or disconnected body parts.

## 6. Visual review and iteration loop
After each major stage:
1. Save a versioned checkpoint.
2. Render or capture front, side, rear and three-quarter views using consistent framing.
3. Compare the result with the reference board.
4. Record defects under silhouette, proportion, anatomy, face, topology, surface, materials, groom/clothing, rig and presentation.
5. Fix the three highest-impact defects first.
6. Re-render the same views and compare again.
7. Do not advance to the next stage while a major silhouette or anatomy defect remains.

When available, use Manual 23 and `tools/compare_reference.py`. Image-difference scores are supporting evidence only; human visual review of form and anatomy remains required.

## 7. Acceptance scorecard — hard gates
Score each category 0–2: 0 = failed/missing, 1 = partial/approximate, 2 = reviewed and passed.
- Reference coverage and design brief.
- Silhouette and proportions.
- Primary anatomy and form transitions.
- Face/head readability.
- Hands/feet or hooves and contact.
- Topology and mesh integrity.
- Materials and surface response.
- Hair/mane/tail/clothing fit.
- Rig and deformation tests.
- Multi-view presentation and target-context review.

A production-ready claim requires:
- No zero in silhouette, anatomy, mesh integrity or subject-specific rig/deformation.
- At least 16/20 overall for a polished game-ready asset; a film hero asset may require a higher project-specific threshold.
- Actual saved source files and requested exports.
- A report listing tests actually run, defects remaining, tools actually used and unavailable stages.
If the threshold is not met, label the result WIP / BLOCKOUT / PROTOTYPE and continue iteration. Never inflate the score.

## 8. Tool routing
- Blender: blockout, sculpting, modeling, retopology, UVs, baking, grooming options, Rigify/native armatures, rendering and Python automation.
- ZBrush or equivalent sculpting DCC: high-resolution anatomy and surface sculpt where installed and useful.
- Substance Painter/Designer or equivalent: material authoring and texture baking where installed and useful.
- Maya or equivalent: specialist rigging/animation where installed and useful.
- Unreal Engine 5: real-time import, material validation, Control Rig/IK, animation and target-context review.
- Use only tools that are installed, accessible and relevant. A list of supported tools is not proof they are available or used.

## 9. Final delivery report
Report:
- Subject type and intended style/target.
- References used and any approximations.
- Current stage and scorecard.
- Actual files created, with exact paths and formats.
- Modeling, material, topology, rig and animation checks completed.
- Blender/UE5 import status, if tested.
- Remaining defects and unavailable tools.
Do not call a prompt, concept image, greybox or untested mesh a finished 3D character.

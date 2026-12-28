# Manual 61 — AAA Human Character Anatomy, Clothing, Hair and Deformation

## Mission
Create distinctive, believable, production-ready human characters rather than generic mannequins. Every character needs a coherent identity, strong silhouette, connected anatomy, expressive face, properly constructed clothing/hair, deformation-ready topology, tested rig and platform-appropriate materials.

## 1. Character identity and design
- Define age range, role, personality, physical activity, cultural/period context, costume function, target camera distance and platform. Avoid stereotype-based design shortcuts.
- Create a design bible: front/side/back silhouette, proportion notes, face shape, hair silhouette, clothing layers, footwear, accessories, material palette and colour hierarchy.
- Build distinct characters through proportion, posture, facial structure, hair, clothing cut, material and accessory language; do not merely recolour one base model.
- Support both modes: invent from a written brief without references, or analyze supplied references. Keep observed details separate from uncertain inference.

## 2. Anatomy and primary forms
- Block the body using coherent skull, rib cage, pelvis, shoulder girdle, spine, limb masses and joints. Establish believable weight distribution, balance and gesture.
- Refine anatomy in layers: primary silhouette and masses first; secondary muscle/fat transitions and landmarks next; tertiary pores, wrinkles and fine surface detail last.
- Check head-to-body proportions, neck insertion, clavicles, scapula movement, shoulder/hip articulation, elbow/knee landmarks, wrist/ankle transitions and hand/foot scale.
- Build hands with palm structure, knuckles, thumb saddle and individually articulated fingers. Build feet with heel, arch, ball and toe structure.
- Face needs skull planes, brow/eye socket, eyelids, nose bridge/tip/alar structure, cheek volume, lips, jaw, chin, ears and believable eye direction. Expressions must deform naturally.
- Reject smooth featureless masks, disconnected limb cylinders, mitten hands, flat feet, hollow-looking joints and detail that hides weak anatomy.

## 3. Clothing, tailoring and accessories
- Design clothing from function, climate, material and movement. Establish layers and garment construction before decorative details.
- Use cloth simulation or garment-pattern workflows when available; otherwise build deliberate panels, thickness, seams, hems, closures, pockets, collars, cuffs and layered overlaps manually.
- Model tension/compression folds from pose and contact, not random wrinkle noise. Keep cloth thickness and collision believable.
- Validate clothing in neutral pose and extreme required poses: sitting, walking, reaching, crouching or driving as appropriate.
- Accessories need correct attachment, scale, gravity and collision. Nothing should float or intersect body/clothing.

## 4. Hair, eyebrows and facial details
- Choose groom, curves, cards or hybrid based on camera distance and target platform. Do not use a few spikes as finished hair.
- Establish hairline, scalp coverage, root direction, clump hierarchy, silhouette breakup, flyaways and natural variation.
- Build brows, lashes and facial hair with density and flow appropriate to the character. Check hair intersections and shadow artifacts.
- Eyes require globe, iris/pupil, cornea/highlights, eyelids, tear line and correct gaze alignment. Avoid dead forward-staring eyes unless intended.

## 5. Topology, UV and texture
- Maintain high-resolution sculpt/source and clean deformation topology as separate stages where needed.
- Put edge flow around eyes, mouth, shoulders, elbows, wrists, hips, knees and other deformation zones. Avoid stretched or chaotic topology.
- Check UV seams, texel density, distortion, packing and map padding. Bake normal/AO/curvature and other maps with cage and ray-distance tests.
- Build layered skin response with colour variation, roughness variation, subtle subsurface response and non-uniform detail. Do not overdo pores or waxy subsurface.
- Fabric, leather, metal, rubber and footwear must have distinct physically plausible material response.
- Test texture detail at actual gameplay and cinematic distances; high-resolution maps are not a substitute for good forms.

## 6. Rigging and deformation
- Fit skeleton proportions to the actual mesh. Validate bone axes, joint centres, hierarchy, twist distribution, IK/FK controls and root motion.
- Skin weights must preserve volume at shoulders, elbows, wrists, hips, knees, ankles and fingers. Use corrective shapes where needed.
- Test neutral, extreme, asymmetric and contact poses. Inspect shoulders raised/rotated, elbows bent, wrists twisted, hands gripping, hips flexed, knees bent, ankles planted and facial expressions.
- Test cloth/hair secondary motion separately and verify stable collision/attachment.
- Retarget only after reference pose and bone mapping are validated in the receiving engine.

## 7. Animation and character presentation
- Check weight, balance, foot plants, contact, anticipation, follow-through and pose readability. Avoid foot sliding, limb popping, floating hands and stiff torso.
- For driving characters, verify seat fit, hand-to-wheel contact, foot-to-pedal placement, head clearance, gaze and subtle torso response.
- Save front/side/back/three-quarter views, face close-up, hands/feet close-ups, wireframe, UVs, material sheet, rig controls and deformation test contact sheets.

## 8. Target platform and optimization
- Keep a detailed source master. Create game-ready LODs, hair variants, material/texture budgets, skeleton/animation budgets and collision appropriate to the target.
- Validate on the actual target engine/device. Check shader support, skin/hair rendering, shadow cost, transparency overdraw, memory and frame time.
- Never claim game-ready or AAA from a beauty render alone.

## 9. Acceptance gates
PASS requires identity and silhouette review; coherent anatomy; face/hands/feet quality; constructed clothing; finished hair; clean topology/UV/bakes; material review; rig and deformation tests; animation/contact tests when requested; target-engine validation when requested. Otherwise report WIP/FAIL/NOT TESTED with evidence.

# Manual 27 — AAA Human Character and Creature Factory

## Mission
Create a wide range of original characters: realistic humans, stylized humans, children/teens/adults as fictional art subjects, heroes, civilians, workers, athletes, fantasy characters, historical-inspired designs, sci-fi characters, NPC crowds, humanoids and non-human creatures. Respect the target rating and project brief. This manual extends Manuals 01–15 and 21–24.

## 1. Character taxonomy and brief
Identify species, age range, role, personality conveyed through design, body type, clothing era, environment, animation needs, camera distance, target platform and style. Create a visual identity sheet with front/side/back/three-quarter views, expression sheet, material callouts and accessory list. Use original designs; do not silently copy a recognizable protected character.

## 2. Silhouette and proportion
Block out head, rib cage, pelvis, limbs and major clothing volumes. Check front, side and back views, neutral pose and intended gameplay camera. Proportions must serve the chosen style and role rather than defaulting every character to the same body. Establish believable balance, stance and center of mass.

## 3. Anatomy and sculpt
Build primary, secondary and tertiary forms in that order. Study skeletal landmarks and muscle groups appropriate to the character's body type. Sculpt facial planes, ears, nose, mouth, eyelids, hands, feet and joints with the intended camera in mind. Avoid adding pores or micro-detail before silhouette and anatomy work. Use Manual 02 and Manual 03 for anatomy and face workflows.

## 4. Face, expression and identity
Create facial proportions, eye sockets, eyelids, brows, nose, lips, ears and jaw. Build a neutral expression first, then expression shapes or facial controls for the project's needs. Keep eye direction, eyelid contact and mouth deformation believable. Test expressions at target camera distance and in motion.

## 5. Clothing, hair and accessories
Design garments as layered systems: base layer, mid layer, outer layer, footwear, gloves, belts, armor-like decorative pieces and accessories. Use cloth simulation or tailored mesh methods as appropriate, then clean intersections and thickness. Hair may use curves, cards, shells or groom systems based on platform budget. Add seams, stitching, folds and wear where visible. Accessories should be separate modular assets with stable attachment points.

## 6. Character archetypes
- Civilian: everyday garments, practical footwear and restrained accessories.
- Professional/work role: role-appropriate uniform shapes, pockets, tools as visual props and clear silhouette.
- Sports/action: movement-friendly garments and deformation checks.
- Fantasy: coherent material language, silhouette and world-building logic.
- Sci-fi: original panels, layered materials and readable functional design language.
- Historical-inspired: reference-led period silhouette; label speculative details rather than claiming historical accuracy.
- Stylized/cartoon: controlled proportions, simplified anatomy and expressive shapes.
- Creature/humanoid: species-specific skull, limbs, joints, skin/fur/feathers/scales and rig. Use Manual 02 and 16; never force human anatomy onto another species.

## 7. Topology, UVs and baking
Separate sculpt, deformation and game meshes. Place loops around shoulders, elbows, wrists, hips, knees, ankles, eyes and mouth. Maintain clean deformation zones and consistent UV texel density. Bake normals, AO, curvature and other maps with tested cages and fix skewing before material polish.

## 8. Rigging and animation
Choose a biped, quadruped or custom rig based on anatomy. Fit joints to the actual mesh. Use IK/FK where helpful, maintain clean controls and test skinning at extreme poses. Required tests may include walk, run, crouch, jump, turn, reach, sit and idle. Check foot sliding, hand contact, cloth intersections and facial deformation. Use Manual 11–15 for advanced rig and UE5 integration.

## 9. PBR and presentation
Use skin, hair, cloth, leather, metal, rubber and hard-surface materials with distinct roughness and response. Avoid one universal glossy material. Use neutral studio lighting for review, then test the character in its intended environment. Provide front, side, rear, close-up and action-pose renders when presentation is requested.

## 10. Game-ready delivery
Create sensible texture sets, LODs, material instances, collision only where required, named skeletons and animation clips. Optimize hair, cloth and accessories for the target platform. Preserve source .blend and deliver FBX/GLB or engine-native assets as requested. Re-import and test in the receiving application.

## 11. Character QA checklist
- [ ] Brief, taxonomy, references and style recorded.
- [ ] Silhouette and proportions reviewed from multiple views.
- [ ] Anatomy, face, hands and feet reviewed.
- [ ] Clothing layers and accessories do not intersect.
- [ ] Topology and UVs support deformation and target detail.
- [ ] Materials read correctly under neutral and target lighting.
- [ ] Rig fits the species and body plan.
- [ ] Animation and deformation tests pass.
- [ ] LODs, texture budgets and engine import validated.
- [ ] Source and final deliverables are present and named accurately.


## 12. Mandatory human-character rejection gate — Manual 50
Apply Manual 50 before marking a human character complete. Reject generic repeated identities, blank smooth faces, mitten-like hands where visible, featureless single-shell clothing, spike-like hair and untested rigs. Require a distinct identity/proportion sheet, primary-to-tertiary form progression, face/hand/foot review, garment thickness and seams, hair-root/clump structure, clean deformation topology and pose/deformation evidence.


## 13. Required licensed human base acquisition and rig completion — Manual 54
Execute Manual 54 Work Package B before asking the user to upload a human model. Search for an adult human GLB/FBX base with useful topology, textures and a compatible rig, then inspect the downloaded file itself. Candidate leads include the MakeHuman asset licence FAQ (https://download.makehumancommunity.org/makehuman/faq/are_makehuman_files_free.html) and Mint's realistic person model (https://mint.gg/free-3d-models/realistic-person). Verify the exact asset licence independently of the software licence; inspect whether the actual model is static, rigged or animated. Finish materials, UVs, hair/clothing detail, skin weights and multi-pose deformation tests. A model preview or skeleton presence alone is not a finished character.

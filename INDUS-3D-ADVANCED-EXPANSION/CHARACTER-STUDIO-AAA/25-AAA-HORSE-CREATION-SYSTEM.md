# Manual 25 — AAA Horse Creation System

## Mission
Create original, believable horses for games, cinematics and visualization. This manual covers varied breeds and body types, anatomy, coat appearance, grooming, quadruped rigging, gait animation and Blender-to-Unreal delivery. It supplements Manuals 02, 05–10, 16, 21, 23 and 24; it does not replace them.

## 1. Classify the horse before modeling
Record the intended role and visual family: riding horse, racehorse, draft/work horse, pony, wild horse, cavalry/fantasy mount or stylized creature. Choose a reference-supported breed/type where possible. Do not mix unrelated breed traits without recording the design choice. Capture front, side, rear, three-quarter, head, legs/hooves and coat references.

## 2. Equine proportions and silhouette
Block out the barrel, chest, shoulder, withers, back, loin, croup, neck, poll, muzzle and jaw as connected masses. Establish a coherent topline and weight-bearing stance. Check head-to-body relationship, neck insertion, shoulder and hindquarter mass, leg length, hoof size and ground contact from front, side and rear orthographic views. Use a real measurement reference or declare a consistent project scale; do not guess dimensions and call them breed-accurate.

## 3. Anatomy-first modeling
Build primary masses before muscle detail. Respect the horse's long skull, muzzle, jaw, neck, scapular region, rib cage, pelvis and large muscle groups. Legs must read as equine limbs with correct joint order and direction; do not model them as four human-style arms. Model fetlock, pastern and hoof as distinct forms. Check limb alignment and hoof contact in neutral standing pose. Keep anatomy references separate from decorative tack.

## 4. Head, ears and expression
Create skull planes, cheek/jaw transition, muzzle, nostrils, lips, eyelids, ears and poll. Eye placement must fit the skull and support the intended expression. Build ears as deformable forms with separate controls if expressive animation is required. Avoid oversized glossy eyes unless the style is deliberately stylized.

## 5. Coat, mane, tail and markings
Choose a coat palette and document markings: solid, bay, chestnut, black, grey, dun, roan, pinto or other reference-led pattern. Use layered material masks for coat base, roughness, subtle color variation and markings. Mane and tail may use groom curves, cards or optimized mesh strips depending on platform. Control strand clumping, silhouette, roots, flow direction and wind response. Never substitute a few rigid spikes for a groom. Keep eye, muzzle and hoof materials distinct.

## 6. Tack and accessories
Saddle, bridle, reins, blanket, bags and decorative armor are separate modular assets. Fit them to the approved horse body, avoid intersections, create attachment points and test them during neck/head motion. Keep tack optional so the base horse remains reusable.

## 7. Quadruped skeleton and skinning
Use a dedicated equine hierarchy for pelvis, spine, rib cage, neck, head, tail, scapular/shoulder region and four limbs. Establish joint locations from anatomical references. Add hoof/foot controls, pole-vector or equivalent knee/hock direction controls, body/root control and optional mane/tail controls. Weight-paint by deformation region; inspect shoulder, elbow, carpus, hock, fetlock, neck and jaw. Test extreme but plausible poses and avoid collapsing joints. Never reuse a biped skeleton.

## 8. Gait and motion library
Create and review walk, trot, canter, gallop, idle, turn, stop, back-up and transition clips as required. Study timing, footfall order, suspension, head/neck counter-motion and body weight shift from licensed or public reference footage. Keep hooves planted during stance phases; check sliding, floating, limb crossing and clipping. Do not label a generic four-leg cycle as a correct horse gait without review.

## 9. Topology, UVs and LOD
Use clean edge flow around shoulders, hips, joints, muzzle and eyelids. Separate high-resolution sculpt, deformation mesh and optimized game mesh. Allocate UV space according to camera importance; use consistent texel density and bake tested normal/AO maps. Build LODs that preserve silhouette, face readability, mane outline and hoof shape. Profile groom cost on the actual target device.

## 10. Blender + Unreal Engine 5
Author and rig in Blender; export a documented skeletal mesh and animation clips. In UE5 validate scale, skeleton hierarchy, reference pose, materials, animation retargeting where relevant, root motion, collision and LODs. Preserve the editable .blend source and export settings. Test in the target scene, not only in a modeling viewport.

## 11. Acceptance checklist
- [ ] Breed/type and visual references recorded.
- [ ] Silhouette and proportions reviewed in front/side/rear views.
- [ ] Equine limb anatomy and hoof contact checked.
- [ ] Coat, mane, tail and markings reviewed at target camera distance.
- [ ] Tack has no visible intersections.
- [ ] Quadruped rig and skin weights pass deformation poses.
- [ ] Required gait clips pass foot-contact and motion review.
- [ ] UVs, bakes, materials and LODs validated.
- [ ] UE5 import and target-platform performance checked.
- [ ] Source, exports and QA report saved.

A horse is complete only when the required files exist and these checks have actually been performed.


## 12. Mandatory horse rejection gate — Manual 50
Apply Manual 50 before marking a horse complete. Reject generic four-legged toy silhouettes, incorrect equine joint order, cylinder legs, disconnected neck/shoulder transitions, floating hooves, rigid spike manes and unreviewed coat repetition. Require front/side/rear and three-quarter reference comparisons, connected primary anatomy, distinct head/limb/hoof forms, groom flow, quadruped deformation tests and gait foot-contact review. Any failed hard gate remains WIP.


## 13. Required real-base acquisition and gait completion — Manual 54
Execute Manual 54 Work Package C before requesting an upload from the user. Search accessible project assets and licensed GLB/FBX sources first. Candidate leads for inspection include the Mint horse collection (https://mint.gg/free-3d-models/collection/horses) and the rigged/textured horse listing at https://models.codelove.in/models/horse-brown-01/. These are not automatic hero-asset approvals: inspect actual anatomy, topology, texture resolution, rig hierarchy and gait quality. Reject low-poly placeholder horses for realistic hero use even if their licence is permissive. Complete quadruped skinning, hoof contact, walk and trot tests, then save native source, exports and evidence. User upload is a fallback only after a documented unsuccessful source search.

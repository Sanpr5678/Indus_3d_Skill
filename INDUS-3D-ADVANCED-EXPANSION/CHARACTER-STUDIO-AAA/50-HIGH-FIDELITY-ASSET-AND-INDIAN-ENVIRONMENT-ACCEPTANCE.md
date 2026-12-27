# Manual 50 — High-Fidelity Asset and Environment Acceptance Gates

## Purpose
This manual addresses a recurring failure mode: assets technically resemble the requested subject but remain generic, repetitive, low-detail or unfinished. It establishes evidence-based acceptance gates for horses, human characters, cars, trees and Indian environments. It supplements, and does not replace, Manuals 19, 25–27, 39, 40, 43, 47 and 48.

## 1. Universal reference-first rule
For every hero asset and every scene-defining asset:
- Collect a reference set appropriate to the exact subject, species/class, region, era and camera distance.
- Prefer multiple views: front, side, rear, three-quarter and detail crops where applicable.
- Record observed facts, uncertain inferences and deliberate design choices separately.
- Create a proportion/design sheet before detailed modeling.
- Compare the blockout silhouette before adding micro-detail.
- Preserve references and project sources; never replace the user's approved design without permission.

A generic search result, one small image or an unverified AI image is not enough to establish exact anatomy, breed, vehicle model or regional authenticity.

## 2. Human character acceptance
Required review stages:
1. Distinct identity brief and proportion sheet; avoid reusing the same face, hair, clothing silhouette and accessory set across unrelated characters.
2. Primary anatomy and connected masses: skull, rib cage, pelvis, shoulder girdle, limbs and joints.
3. Face: skull planes, eye sockets, eyelids, brows, nose, lips, jaw, ears and believable eye direction.
4. Hands and feet: readable palm/sole volumes, separated digits, joint placement and pose tests.
5. Clothing: layered garment construction, thickness, seams, closures, folds, tension zones and clean intersections.
6. Hair: plausible hairline/root placement, clump hierarchy, silhouette breakup and groom/card strategy appropriate to camera and platform.
7. Topology, UVs, material response, rigging, deformation and target-engine import.

Reject as unfinished if the face is a blank smooth mask, hands are mitten-like when visible, clothing is a single featureless shell, hair is a few spikes, limbs are disconnected-looking, or the rig has not been deformation-tested. Match detail to intended shot distance; do not add noisy pores to hide weak forms.

## 3. Horse acceptance
Required review stages:
1. Identify the intended equine type/breed family and document references.
2. Compare head, neck insertion, shoulder, withers, barrel, topline, loin, croup and hindquarter silhouette.
3. Verify equine limb order and joint directions, fetlock/pastern transitions and hoof shape/contact.
4. Build a connected body with plausible muscle groups and transitions; avoid four cylinders attached to a barrel.
5. Build species-appropriate eyes, nostrils, muzzle, ears and jaw.
6. Use coat markings and color variation supported by the design; groom mane and tail with roots, flow, clumping and silhouette.
7. Fit optional tack to the body and test intersections during motion.
8. Fit a quadruped rig and test weight deformation and gait foot contacts.

Reject as unfinished if it reads as a generic four-legged toy, has incorrect limb joints, floating hooves, disconnected neck/shoulder, rigid spike mane, repeated identical coat patterns or no front/side/rear review.

## 4. Car and vehicle acceptance
Required review stages:
1. Identify vehicle class, era and design language; create a unique design sheet.
2. Establish wheel centers, wheelbase, track, cabin volume, overhangs, stance and ground clearance before surface detail.
3. Check front/side/rear/top silhouettes and three-quarter highlights.
4. Build coherent body surfacing, fender transitions, panel seams, glass openings, lamps, grille, mirrors, handles and trim.
5. Treat wheels/tires/rims, glass, lights, rubber, painted body, interior and underbody as distinct forms/material regions.
6. Add a camera-appropriate interior with seats, dashboard, steering wheel, door cards and visible controls.
7. Validate automotive paint/clearcoat, rubber, glass and metal under neutral and scene lighting.
8. Validate pivots, wheel rotation, steering, doors, suspension visuals, collision and receiving-engine import.

Reject as unfinished if it is a generic box with wheels, has incorrect wheel placement, melted body highlights, paper-thin panels, missing lamps/glass, blank windows where interior is required, or no orthographic review.

## 5. Tree and vegetation acceptance
Required review stages:
1. Identify species or clearly label a visual approximation; collect whole-tree, bark, leaf/twig, branching and root references.
2. Match species-specific crown silhouette, trunk taper, root flare, branch hierarchy and growth form.
3. Use plausible parent-child branch connections and taper; avoid evenly spaced radial tubes.
4. Use correct foliage class: broadleaf, compound leaf, needle, scale, frond, mangrove root, aerial root or bamboo culm as applicable.
5. Build leaf shape/cluster variation, translucency where supported, roughness variation and natural canopy gaps.
6. Add age, habitat, pruning, wind exposure and seasonal variation where relevant.
7. Create distinct species and growth-stage variants; avoid obvious repeated copies in hero views.
8. Validate wind hierarchy, LOD silhouette, overdraw, shadowing and target-engine performance.

Reject as unfinished if the tree is a cylinder with spheres, a generic green cloud, repeated identical branch forks, uniform leaf cards, incorrect palm/bamboo structure or a species name with no supporting evidence.

## 6. Indian environment acceptance
Do not use one generic "Indian street" preset. Identify state/region, climate, settlement type, era and intended use. Build coherent combinations, not random cultural props.

Regional reference tracks:
- Bengal: courtyard/verandah house types, ponds and water edges, lane widths, brick/plaster/weathering, bamboo/banana/palm/paddy/wetland vegetation as locally appropriate, monsoon drainage and regionally suitable street details.
- Rajasthan: arid light and ground, locally researched stone/mud construction, courtyards, jharokha/balcony forms where appropriate, fort/haveli details, drought-adapted planting and dust/weathering.
- Himalayan regions: slope/terrace logic, locally appropriate stone/wood construction, roof forms for climate, retaining walls, mountain paths and altitude-specific vegetation.
- Kerala/coastal southwest: laterite/wood/plaster construction as researched, tiled roof forms, backwater/canal edges, coconut and humid tropical planting, boats and drainage.
- Tamil Nadu/Karnataka/Andhra/Telangana: regionally researched temple-town or urban forms, climate-appropriate streets, materials, rooflines and vegetation; do not use one pan-South-Indian stereotype.
- Punjab/Haryana: agricultural compounds, irrigation and field edges, locally appropriate village streets, shade trees and contemporary rural infrastructure.
- Central India/Deccan: basalt/geology where regionally appropriate, dry-deciduous vegetation, settlement materials and seasonal water.
- Indian metropolitan scenes: layered mixed-use blocks, street-level commerce, transit, overhead infrastructure, sidewalks, signage, service lanes and realistic density.

Every Indian environment needs:
- A location/region brief and reference board.
- A terrain/site layout and street/building circulation plan.
- Multiple building archetypes and non-identical facade modules.
- Ground/road/sidewalk materials with believable scale and wear.
- Region-appropriate vegetation species and density.
- Street furniture, utility infrastructure and set dressing chosen from references.
- Daylight/weather/lighting pass and camera-height review.
- Background depth and skyline/horizon treatment appropriate to the location.
- A saved scene graph and reference-comparison renders.

Reject as unfinished if the scene is only a flat plane, a few generic cubes, repeated identical houses, random signs, unrelated props, generic trees or one attractive foreground object with an empty background.

## 7. Camera and evidence gates
For each hero asset, save:
- Orthographic front/side/rear or equivalent design views.
- Three-quarter beauty view.
- At least one close-up of the most failure-prone detail.
- Wireframe/topology or rig/structure evidence where relevant.
- Material/texture evidence.
- A reference comparison board.
- A QA report with PASS/FAIL/WIP/NOT TESTED.

A single beauty render cannot prove anatomy, topology, rigging, physics, engine import or performance. Do not call an asset complete when required evidence is missing.

## 8. Iteration policy
Use this loop: reference analysis → design sheet → blockout → silhouette review → primary forms → secondary forms → detail → materials → rig/simulation → preview render → defect list → correction → final review.

Prioritize defects in this order:
1. Wrong subject identity or regional style.
2. Incorrect silhouette and proportions.
3. Broken anatomy, structure or assembly.
4. Missing major forms and details.
5. Incorrect materials and lighting.
6. Fine surface detail and presentation.

Do not spend time on micro-detail while the silhouette or major construction is wrong. Keep a versioned checkpoint before major corrections.

## 9. Final acceptance
A deliverable is PASS only when all task-required gates have evidence. Otherwise mark WIP and state the failed gate. Report actual source files, exports, tools used, renders, tests and limitations. This manual defines review criteria; it does not itself create assets or guarantee a particular visual quality.

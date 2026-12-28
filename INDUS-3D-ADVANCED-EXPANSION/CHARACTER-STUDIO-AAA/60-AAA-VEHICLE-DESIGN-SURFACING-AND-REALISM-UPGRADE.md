# Manual 60 — AAA Vehicle Design, Surfacing and Realism Upgrade

## Mission
Raise the vehicle workflow beyond a recognizable basic car. A finished hero car must have a distinctive authored design, coherent mechanical packaging, controlled surfacing, convincing materials, a detailed camera-appropriate interior, functional rig hierarchy and evidence-backed presentation. This manual defines production gates, not a guarantee that any runtime can achieve AAA output.

## 1. Design before mesh
- Define vehicle class, intended era, use case, performance character, design language, target platform, camera distance and originality constraints.
- Create a design brief and dimension sheet: overall length/width/height, wheelbase, track, ride height, overhangs, cabin volume, wheel/tyre diameter and ground clearance. Use plausible proportions for the chosen class.
- Establish a recognizable design identity across front, side, rear, top and three-quarter silhouettes. Front/rear graphics, greenhouse, shoulder line, wheel design and surfacing must feel related.
- If there is no image reference, invent the design from the brief and document decisions. If references are supplied, extract proportions and visual cues without tracing or copying protected designs.
- Review silhouette and stance at thumbnail size before adding details. Reject generic interchangeable bodies.

## 2. Mechanical packaging and assembly
- Establish wheel centres, axle locations, steering axis, tyre envelope, suspension travel, brake volume, cabin/firewall, seating, engine/battery volume and luggage space before finalizing body surfaces.
- Check wheel/tyre clearance through steering and suspension travel; wheels must not float, clip through fenders or sit at inconsistent angles.
- Build clear part hierarchy: chassis/root, body, glass, doors/hood/trunk, lights, mirrors, wheels, tyres, hubs, steering pivots, suspension controls and interior.
- Model believable thickness and interfaces: panel lips, shut lines, seals, glass thickness, lamp housings, vents, grille depth, wheel arches and underbody.
- Doors and panels need consistent gaps, hinges/pivots and opening arcs if animated. Avoid paper-thin single surfaces presented as manufactured panels.

## 3. Surface quality and topology
- Use subdivision/support loops or controlled hard-surface topology appropriate to the surface. Keep curvature continuous across hood, fenders, doors, roof and bumpers.
- Inspect specular highlight sweeps with large area lights and neutral studio HDRI/lighting. A smooth grey clay render often reveals waviness better than a textured beauty render.
- Inspect dense wireframe around wheel arches, A-pillars, roof transitions, grille openings, lamps and panel intersections. Remove pinching, poles in highlight-critical areas, stretched polygons and accidental shading seams.
- Use weighted normals/normal management only where appropriate; do not use them to conceal broken topology.
- Keep separate editable high-detail source and optimized target meshes when platform budgets require it.

## 4. Materials and micro-detail
- Build a coherent material library: automotive paint with layered base/clearcoat response, glass with correct thickness/reflection/transmission, rubber with tread/sidewall response, coated and bare metals, plastics, fabrics, leather and display materials.
- Use physically plausible roughness and reflectance; validate under neutral studio, overcast daylight, hard sun and the final scene lighting.
- Add designed secondary details: badges/markings only when original, panel seams, fasteners, vents, wipers, seals, handles, lamps, sensors, mirrors, brake hardware, tyre sidewall lettering designed from scratch, tread and interior controls.
- Add wear only where use and material justify it. Avoid random grunge, excessive scratches, uniform dirt masks and noisy bump that destroys clean reflections.
- Use real texture resolution/texel-density checks at intended camera distance. Inspect close-ups for blur, UV stretching, seams and map-channel errors.

## 5. Interior and human-scale logic
- Create a complete visible interior: dashboard volume, instrument cluster, steering wheel, seats with seams and bolsters, centre console, door cards, pedals, belts, headrests, vents, glazing seals and floor.
- Match steering wheel, pedals, seat, mirror and driver proportions. Check visibility through windows at camera distance.
- Avoid a dark empty cabin or flat dashboard texture when the shot can see inside.

## 6. Rig, movement and simulation
- Keep chassis/root translation, steering yaw, wheel spin and suspension travel as distinct controls.
- Derive wheel rotation from travelled distance/effective rolling radius. Steering follows path curvature and turn direction; wheels stop when the vehicle stops.
- Validate all four wheel pivots, axes, hubs, tyre contact, toe/camber consistency, suspension range and body clearance.
- Test static turntable, steering lock, suspension compression/rebound, braking/acceleration pitch and cornering roll. For a cinematic vehicle, label visual-only simulation honestly.
- Run the full animation timeline and inspect for snapping, axis flips, constraint conflicts, discontinuity, sliding and frame-wrap resets.

## 7. Lighting, camera and presentation
- Create neutral studio turntable plus in-context daylight/night/rain looks when required. Use motivated lights, controlled reflections, readable silhouette and accurate exposure.
- Save orthographic front/side/rear/top, three-quarter beauty, wheel close-up, body-surface highlight sweep, interior, wireframe and material breakdown.
- Use lens and camera height intentionally; do not use extreme wide-angle perspective to disguise poor proportions.
- Keep the vehicle's visual fidelity consistent with the environment. A detailed car against a primitive city is an overall scene FAIL.

## 8. Performance and target-engine validation
- Choose mesh density, LODs, material slots, texture sets, collision and shader complexity for the target platform. Do not assume high polygon count equals high quality.
- Benchmark draw calls, memory, texture residency, shader cost, frame time and shadow cost in the actual target engine/device where available.
- Preserve a high-quality source master and generate optimized variants from it. Never destroy the source to meet a preview budget.
- Validate import scale, pivots, normals, tangents, materials, animation and collision in the receiving application.

## 9. Acceptance gates
PASS only with evidence for: original design identity; coherent proportions; clean highlight flow; complete major exterior forms; camera-visible interior; correct material response; wheel/steering/suspension assembly; full-timeline motion; multi-view visual review; target-engine import/performance where requested. Missing evidence is WIP or NOT TESTED, not PASS.

# Manual 26 — AAA Vehicle and Car Engineering Art System

## Mission
Build a broad range of original vehicles as believable, editable 3D assets. Covers passenger cars, sports/supercars, hypercars, SUVs, pickups, vans, buses, trucks, race cars, rally/off-road vehicles, emergency/service vehicles, classic cars, concept cars, motorcycles and utility vehicles. Also supports trains and aircraft through Manual 16. This is a visual asset and game-production workflow, not a substitute for certified mechanical engineering.

## 1. Vehicle brief and classification
Record vehicle class, era, design language, intended use, target engine/platform, camera distance, damage state, interior requirement, animation and realism level. Select references for front, side, rear, top, three-quarter, wheels, cockpit and distinctive details. Keep real-world reference observations separate from invented design elements.

## 2. Proportion blockout
Start with wheelbase, track width, overall length/width/height, cabin volume, hood, roofline, greenhouse, overhangs and ground clearance. Set a consistent unit scale. Place wheel centers first and align body masses around them. Check front/side/rear/top silhouettes before adding trim. Use symmetry for initial modeling, then introduce intentional asymmetry only where references support it.

## 3. Exterior body modeling
Create body panels with controlled curvature and clean highlights. Establish fender arches, hood, doors, quarter panels, bumpers, roof, pillars, glass openings, grille, lamps and underbody. Use subdivision-friendly topology or a deliberate hard-surface workflow; avoid pinching, shading waves, paper-thin surfaces and accidental gaps. Panel seams should be consistent and not become deep trenches. Keep glass, rubber, lights and painted metal as separate material regions.

## 4. Vehicle categories and design differences
- Sports/super/hypercars: low stance, aerodynamic surfacing, careful wheel fitment and strong silhouette.
- Sedan/hatchback/wagon: cabin proportions, door cut lines, trunk/hatch and practical glass layout.
- SUV/pickup/off-road: ride height, wheel arches, protective trim, cargo bed or rear volume.
- Truck/bus/van: chassis proportions, axle layout, cabin, cargo/passenger volume and large glazing.
- Classic/vintage: era-specific forms, trim language and wheel design.
- Race/rally: functional-looking aero, livery and safety-themed interior visuals without pretending the mesh is a certified vehicle.
- Emergency/service: clear role-specific markings and modular equipment.
- Motorcycle: frame silhouette, tank, seat, fork, swingarm, wheels and fairings; use Manual 16 for bike-specific articulation.
Do not force one generic body template onto every class.

## 5. Wheels, tires and suspension visuals
Model tire sidewall, tread pattern, rim, spokes, hub and brake visual components as separate parts. Check circularity, tire profile, wheel offset and ground contact. Create a clean pivot at each wheel center. Suspension components should be visually coherent and correctly parented for animation; do not claim physical simulation from a decorative rig. Use simplified, stable collision shapes for gameplay.

## 6. Interior and cockpit
Build dashboard, seats, steering wheel, pedals, displays, door cards, center console, mirrors, glass and controls to the camera/use budget. Use modular materials and reusable components. Check visibility through glass, reflections, seat intersections, steering-wheel placement and player camera clipping. For distant vehicles, use a simplified interior only when the project needs it.

## 7. Materials and finish
Create separate PBR materials for paint, clear coat, glass, rubber, metal, chrome, plastic, fabric, leather and emissive lamps. Control roughness variation, edge wear, dirt and decals. Avoid mirror-like paint everywhere. Test reflections under neutral studio HDRI and the actual game lighting. Use texture masks for livery and damage variants.

## 8. Vehicle rig and animation hierarchy
Set the vehicle root at a documented origin. Add separate pivots for wheels, steering, doors, hood, trunk, mirrors and other animated parts. Animate steering angle, wheel rotation, suspension travel, door opening and lights as required. Keep axes and pivot orientation documented. For driving games, the runtime physics/vehicle controller must be implemented and tested in the engine; a Blender animation rig alone is not a driving simulation.

## 9. Topology, UVs, LOD and collision
Use clean hard-surface topology, weighted normals or bevel workflows where appropriate. Split high-detail source geometry from optimized runtime mesh. Pack UVs with consistent texel density; bake normals and AO with cage tests. Build LODs for silhouette retention and reduce small bolts/interior detail at distance. Create simple collision primitives/convex hulls and test them in the target engine.

## 10. Blender + Unreal Engine 5 pipeline
Model and prepare source assets in Blender. Export by logical part groups with named materials and pivots. Import into UE5 and validate scale, normals, tangents, material slots, collision, LODs, animation pivots and lighting. For a drivable game vehicle, integrate the project's supported vehicle/physics system and test input, traction, braking, steering, suspension and camera behavior inside the project. Keep source .blend, interchange file, textures and engine project organized.

## 11. QA checklist
- [ ] Vehicle category and reference set documented.
- [ ] Dimensions, wheelbase, track and pivots consistent.
- [ ] Silhouette checked in orthographic views.
- [ ] Body highlights are smooth; panel gaps are intentional.
- [ ] Wheels touch ground and rotate around correct pivots.
- [ ] Interior visibility and glass checked.
- [ ] PBR materials tested in neutral and target lighting.
- [ ] UVs, bakes, LODs and collision validated.
- [ ] Animated parts pass intersection checks.
- [ ] UE5 import and any driving physics are tested separately.
- [ ] Editable source and QA evidence delivered.
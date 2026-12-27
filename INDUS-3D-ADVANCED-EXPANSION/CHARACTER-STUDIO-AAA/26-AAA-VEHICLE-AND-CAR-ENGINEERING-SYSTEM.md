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

## 12. Automotive clearcoat and metallic-flake paint
Build automotive paint as a layered material rather than one generic glossy surface:
- Base coat: body color with controlled hue/value variation and a clean painted-metal response.
- Metallic-flake layer: use a fine, scale-correct procedural or authored flake mask with restrained density and size variation. Keep flakes subtle at normal viewing distance; they should sparkle selectively as the view/light angle changes, not look like large glitter.
- Clearcoat: a separate clear glossy response with its own roughness and normal strength. Keep clearcoat roughness distinct from the base layer where the renderer supports it.
- Add optional fine orange-peel, micro-scratches and edge dirt only at appropriate scale and only when the shot needs them.
- Provide clean, metallic, pearl, matte and worn paint variants as separate controlled presets.

In Blender, use Principled BSDF coat/clearcoat controls supported by the installed Blender version; create a restrained microflake pattern with procedural nodes or a texture mask and test it under a moving area light/HDRI. In UE5, use the material's clear-coat shading model where supported by the project/engine version, or a documented layered-material approximation. Expose base color, flake scale/density, flake intensity and coat roughness as parameters. Avoid excessive high-frequency noise, which produces aliasing and unstable shimmer.

## 13. Dynamic reflections, windows and mirrors
The vehicle must reflect its actual scene, not only a studio HDRI:
- Test body paint against the final environment, including nearby architecture, trees, sky and ground.
- Choose the reflection method according to engine version and target: Lumen reflections, hardware ray tracing where available, reflection captures, screen-space methods or planar reflection for a mirror that needs a stable reflected view.
- A side/rear-view mirror is a special case: validate its reflected direction, clipping, update behavior and performance from the player's camera. A normal material reflection is not automatically a correct mirror view.
- Tune glass separately from paint. Validate windshield tint, transparency, roughness, interior visibility and reflection balance.
- Inspect reflections while moving the camera and vehicle; look for missing off-screen objects, ghosting, noisy highlights, abrupt transitions and excessive cost.
- Provide a fallback quality tier for platforms that cannot afford the highest reflection method.

Blender validation: use a representative environment and rotate the vehicle/camera through several angles; do not approve paint from a single static HDRI view. UE5 validation: test the selected reflection path in the actual project and packaged target, because feature support and quality depend on engine version, project settings and hardware.

## 14. Vehicle surface detail with parallax occlusion mapping
Use parallax occlusion mapping (POM) selectively for shallow surface relief that benefits from a close camera, such as asphalt aggregate, shallow road cracks, painted road wear or fine tread-like surface detail:
- POM requires a suitable height map and a material/shader implementation; a normal map alone does not create parallax depth.
- Keep the height range physically restrained. POM is a view-dependent shading effect, not real geometry, collision or a substitute for deep potholes, curbs and large broken road sections.
- Use consistent texel scale and test grazing angles, UV seams, silhouettes and intersections. Reduce or disable POM at distance and on mobile/low tiers.
- For roads, combine a broad material/normal breakup with decals or actual geometry for large cracks, potholes, road edges and debris. Do not make every road imperfection equally deep or repetitive.
- In Blender, build and inspect the height/normal source textures and use an appropriate node/shader setup or render-time material implementation; verify the exact renderer's support rather than assuming a stock node provides true POM.
- In UE5, use a supported material function/custom shader implementation appropriate to the engine version and platform. Profile shader cost and test packaged output. If POM is unavailable or too expensive, use normal mapping, decals, mesh decals or geometry as the fallback.

## 15. Vehicle asset QA additions
- [ ] Paint has separate base, metallic-flake and clearcoat controls; flakes remain subtle and stable.
- [ ] Reflections match the real environment and are checked while camera/vehicle move.
- [ ] Mirrors show a valid reflected view or are explicitly labeled as non-functional visual props.
- [ ] POM uses a real height source, sensible depth and a distance/platform fallback.
- [ ] Large road damage uses geometry/decals where a shading illusion is insufficient.
- [ ] Reflection and shader costs are profiled on the intended target.



## 13. Mandatory vehicle rejection gate — Manual 50
Apply Manual 50 before marking a car or vehicle complete. Reject box-like generic bodies, incorrect wheel centers, melted highlights, paper-thin panels, missing lamp/glass forms, blank interiors when visible, and absent orthographic review. Require a distinct design sheet, front/side/rear/top silhouette checks, coherent panel surfacing, separate wheel/tire/glass/light/material regions, camera-appropriate interior and verified pivots/import.


## 14. Imported vehicle mechanical completion — Manual 54
The reported Khronos vehicle is an imported base, not an original model authored by Claude. Preserve its source attribution and work on a copy. Execute Manual 54 Work Package A: set wheel origins at axle centres, create a vehicle root, implement distance-driven wheel rotation, front steering controls, per-wheel suspension travel and a bump-test animation. Validate forward/reverse motion, wheel direction, tyre-ground contact, clipping, pivot wobble and suspension return. Distinguish a constraint/animation approximation from a true physics simulation. Front/rear/interior beauty renders do not pass the animation gate; wheel animation and suspension remain WIP until the actual tests and preview are saved.

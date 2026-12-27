# 16 — Vehicles, Trains, Aircraft, Horses and Bikes: AAA Modeling & Simulation Knowledge

## Purpose and scope
This manual expands the existing vehicle knowledge with four dedicated subject families: rail vehicles, aircraft, horses and two-wheeled vehicles (motorcycles and bicycles). Treat them as distinct mechanical or anatomical systems. Do not model every subject as a generic car or humanoid. Use Blender for editable asset creation and Unreal Engine 5 (UE5) for real-time assembly, animation, physics and presentation where appropriate.

For every project, establish the intended style (realistic, stylized or hybrid), scale, reference set, target platform, camera distance, animation needs and performance budget before detailing.

## A. Shared production workflow
1. Collect orthographic, three-quarter, detail and scale references from reliable sources. Record uncertain dimensions instead of inventing precision.
2. Build a proportionally correct blockout in Blender. Separate moving, deforming, transparent and material-distinct parts into logical objects.
3. Create a high-detail source and a clean production mesh where needed. Use bevels, weighted normals, support loops and physically plausible thickness on hard-surface parts.
4. Set pivots and origins intentionally: wheels at axle centers, propellers at shaft centers, control surfaces at hinge lines, train bogies at their rotation centers, and articulated animal joints at anatomical centers.
5. Create UVs, texture sets and material IDs. Use consistent real-world scale and physically based material response.
6. Rig mechanical assemblies with parent hierarchies, constraints or bones. Rig living subjects with anatomy-aware deform skeletons and carefully painted weights.
7. Test motion in Blender with neutral, extreme and transitional poses. Export a small test asset to UE5 before batch delivery.
8. In UE5, validate scale, pivots, collision, physics, animation, materials, LODs and runtime performance.
9. Deliver editable .blend sources, interchange files, UE5 assets/project files when requested, and a QA note. Never claim a system is simulated or tested unless it actually is.

## B. Trains and rail vehicles

### Main vehicle families
Understand the visual and structural differences between:
- Steam locomotives: boiler, smokebox, chimney, cab, tender (where present), driving wheels, coupling rods and valve gear.
- Diesel locomotives: locomotive body, cab, bogies/trucks, wheelsets, underframe and ventilation details.
- Electric locomotives: body, bogies, pantograph or other current-collection equipment, insulators and roof equipment.
- Passenger coaches: carriage body, doors, windows, bogies, couplers, underframe equipment and interior.
- Freight wagons: wagon body type, chassis, bogies, brake equipment and couplers.
- Metro, tram and high-speed train sets: articulated cars, gangways, doors, roof equipment and streamlined bodywork.

### Modeling breakdown
Create separate logical components for body shell, bogies, wheelsets, axles, suspension details, couplers, buffers where applicable, doors, windows, interior, roof equipment and underframe. Keep wheel geometry circular and axle alignment consistent. Use repeated components or linked duplicates for repeated windows, seats, fasteners and bogie details. Avoid excessive unseen geometry.

### Rigging and motion
- Use a vehicle root and separate bogie pivots; each bogie should rotate relative to the car body to follow track curvature.
- Wheelsets rotate around their axle pivots. Coupling rods and visible valve gear require linked mechanical motion, not independent random rotation.
- Multi-car sets need articulated connections and controlled spacing.
- Doors, steps, pantographs and other movable equipment need named pivots and animation limits appropriate to the asset.
- For a track-following UE5 setup, use a spline/rail path with a defined forward direction, distance-along-track parameter, car spacing and bogie alignment. Keep the track-following system separate from wheel-spin visuals.
- Test straight track, curves, transitions, slopes and reverse direction. Check wheel contact, car spacing, coupler articulation and body clearance.

### UE5 integration
Use spline-based path logic or a project-specific rail system for movement; use physics only when the project truly requires physical interaction. Build reusable train-car blueprints and data-driven consist definitions where appropriate. Use collision meshes suited to gameplay, not the detailed render mesh by default. Profile long consists and distant trains with LODs and instancing.

## C. Aircraft

### Aircraft families and anatomy
Recognize the design differences among:
- Fixed-wing aircraft: fuselage, wings, airfoils, empennage, cockpit, landing gear, engines and control surfaces.
- Propeller aircraft: propeller hub/blades, engine cowling and spinner.
- Jet aircraft: intake, engine nacelles, exhaust/nozzle, wings, tail surfaces and landing gear.
- Gliders: long wings, slender fuselage and control surfaces.
- Helicopters: fuselage, main rotor system, tail rotor or alternative anti-torque system, landing gear and stabilizing surfaces.
- General aviation, commercial, cargo and military aircraft: distinct proportions, equipment layouts and external details.

### Modeling and pivot placement
Keep fuselage, wings, tail, control surfaces, landing gear, doors, canopy/windows, engine/propeller and rotor components organized. Ailerons, elevators, rudders, flaps, slats and spoilers must have pivots along their actual hinge lines. Landing gear needs articulated struts, wheels and doors. Propeller and rotor pivots must align to their shafts. Model airfoil cross-sections with believable thickness and leading/trailing edges; do not use paper-thin wing surfaces for close views.

### Rigging and animation
- Establish a clean aircraft root and local axes before animation.
- Animate control surfaces around their hinge axes with coordinated left/right behavior appropriate to the design.
- Use separate animation controls for landing gear, gear doors, flaps, canopy, propeller and rotor assemblies.
- For cinematic animation, plan banking, pitch, yaw, takeoff/landing poses and camera-relative readability.
- Do not equate a visual animation rig with a physically validated flight model.

### UE5 flight and physics architecture
For a game or simulation, define a documented flight model appropriate to the required fidelity. A simplified arcade model may use tuned forces and input curves; a higher-fidelity model needs mass properties, center of mass, aerodynamic surfaces, lift/drag approximations, control response, propulsion and environmental effects. Keep model assumptions explicit and validate against reference behavior. Separate visual animation from physics state to avoid double-transforming the aircraft. Test stable level flight, turns, climb/descent, stall-like edge cases if in scope, landing gear contact and network replication if multiplayer is required.

For helicopters, treat rotor lift, rotor orientation, anti-torque and cyclic/collective visual controls as a distinct system; do not reuse fixed-wing assumptions.

## D. Motorcycles and bicycles

### Main assemblies
Motorcycles: frame, steering head, fork, handlebars, front/rear wheels, swingarm, suspension, engine or motor, drivetrain, chain/belt/shaft, brakes, seat, tank/body panels, exhaust and lights.

Bicycles: frame triangles, head tube, fork, handlebar, stem, headset, crankset, pedals, chain, cassette/freewheel, derailleurs where present, brakes, seatpost, saddle, hubs, spokes and rims.

Model frame tubes with correct junctions and plausible wall thickness. Keep spokes, cables, chains and small hardware optimized for the expected camera distance. Make wheel radius, axle centers and steering pivot consistent.

### Mechanical rig
- Use a root frame/chassis control.
- Front fork and steering assembly rotate about the steering axis; the front wheel spins around its axle.
- Rear wheel spins around its axle; motorcycle swingarm and suspension articulate around their pivots.
- Bicycle crank, pedals, chain and sprockets need a coherent drivetrain animation. Chain motion can be represented with a curve/path or a simplified visual loop when detailed simulation is unnecessary.
- Motorcycle chain, belt or shaft drive must match the modeled design.
- Brake discs/calipers, suspension compression, kickstand and other visible parts should have appropriate pivots.
- Keep wheel spin independent from steering rotation so combined motion behaves correctly.

### UE5 vehicle behavior
Choose a vehicle physics architecture based on project requirements and current engine version. Configure mass, center of mass, wheel radius, suspension travel, steering response, friction and braking as tunable parameters. Two-wheel vehicles require balance/lean behavior; a static four-wheel vehicle template is not automatically suitable. For bicycles, pedal cadence, crank rotation and wheel speed should remain coherent. For motorcycles, include lean into turns and suspension response when the gameplay style requires it. Test low-speed steering, braking, bumps, slopes, landing/contact and animation transitions. Keep arcade tuning distinct from claims of realistic simulation.

## E. Horses and equine characters

### Anatomy and reference study
A horse is a four-legged animal, not a human-shaped character. Study the species-specific skeleton, proportions and muscle groups from veterinary/anatomical references. Key visible regions include skull and muzzle, neck, withers, shoulder, barrel/ribcage, back, loin, croup, pelvis, upper and lower forelimb and hindlimb segments, joints, hooves, mane and tail. Confirm breed and body type from references rather than mixing incompatible proportions.

### Modeling
Build a clear silhouette first: head profile, neck arch, shoulder, barrel, topline, hindquarters and leg proportions. Model hooves as distinct anatomical forms with believable shape; do not make them human feet. Use separate objects or material regions for eyes, hooves, tack, mane and tail when useful. Hair cards, curves or groom systems should match the target renderer and platform.

### Skeleton and deformation
Create a horse-specific hierarchy with a root, pelvis/body, spine, neck, head, tail and four limb chains. Each limb needs anatomically appropriate upper/lower segments and joints; hoof orientation and fetlock/pastern articulation should be considered at the required fidelity. Avoid copying a human biped rig or a generic quadruped without adapting joint placement. Add controls for head/neck, body, tail, individual limbs and hoof placement. Validate shoulder and hip deformation, knee/hock/fetlock bends, neck turns and hoof contact.

### Gaits and animation
Build distinct walk, trot, canter and gallop cycles from reliable equine motion references. Treat gait as coordinated footfall timing and weight transfer, not four legs swinging randomly. Include stance, swing, hoof lift, body bounce, head/neck response and tail secondary motion. Add starts, stops, turns, backing and transitions between gaits. Check foot sliding, hoof penetration, leg crossing, body popping and implausible joint bending. Use hoof-contact IK where appropriate and ensure it complements, rather than fights, the authored gait.

### UE5 use
Import the skeletal mesh and animation clips; validate retargeting only when the target skeleton and motion are compatible. Use Control Rig for procedural hoof placement or adjustments when useful. For crowds, use scalable animation/LOD strategies and reduce expensive mane/tail detail at distance. Horse tack and rider attachment points should use documented sockets; rider and horse animation must be checked together.

## F. Shared realism, performance and QA standards
- Reference accuracy: verify silhouette, proportions, component placement and articulation against multiple views.
- Mechanical plausibility: every visible moving part has a pivot, parent relationship and intended range of motion.
- Anatomical plausibility: living subjects use species-appropriate proportions, skeletons and gait references.
- Materials: distinguish painted metal, bare metal, rubber, glass, fabric, leather, wood, feathers and hair through physically plausible roughness, reflectance and surface detail.
- Scale: use consistent units and known measurements; never guess critical dimensions while presenting them as exact.
- Topology: add geometry where silhouette, deformation or close-up shading needs it; use normal maps and LODs for smaller details.
- Collision: create simplified collision suited to interaction and simulation.
- Animation: test motion in context, including transitions and contact with ground/track/aircraft state.
- Performance: profile on target hardware; use instancing, LODs, texture budgets and simplified distant animation.
- Handoff: preserve Blender source, textures, rigs, export settings, UE5 assets and a concise QA report.

## G. Required subject-specific checklists
**Train:** car body, bogie pivots, wheelsets, couplers, track alignment, curves, spacing, wheel contact and consist test.

**Aircraft:** aircraft family, airfoil silhouette, hinge-line pivots, control surfaces, landing gear, propulsion visuals, root axes and flight-model fidelity label.

**Motorcycle/bicycle:** frame geometry, steering axis, wheel pivots, suspension, drivetrain, brake details, balance/lean behavior and contact tests.

**Horse:** species/breed reference, quadruped skeleton, hoof geometry, joint placement, walk/trot/canter/gallop, hoof contact and deformation QA.

## H. Documentation and reference discipline
Use current documentation matching the installed Blender and UE5 versions. For real-world proportions and anatomy, prefer manufacturer/rail operator technical references, aviation maintenance or educational references, and veterinary/equine anatomy resources. Record source links and distinguish verified dimensions from artistic estimates.

Official tool documentation:
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Blender FBX export: https://docs.blender.org/manual/en/latest/addons/import_export/scene_fbx.html
- Unreal Engine documentation: https://dev.epicgames.com/documentation/en-us/unreal-engine/
- Unreal Engine physics: https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-in-unreal-engine
- Unreal Engine splines: https://dev.epicgames.com/documentation/en-us/unreal-engine/spline-components-in-unreal-engine
- Unreal Engine Control Rig: https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-unreal-engine


## Required close-out for the reported car and horse WIP — Manual 54
For the imported car's wheel rotation, steering and suspension tests, follow Manual 54 Work Package A. For the horse base search, quadruped rig, hoof contact and walk/trot validation, follow Work Package C. Do not treat static renders as proof of mechanical or gait completion.

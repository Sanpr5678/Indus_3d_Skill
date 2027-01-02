# Manual 79 — Semantic Logic, Functional Plausibility and Scene Consistency

## Mission

A 3D result must not only look realistic; it must make sense. Every asset, component, material, connection, movement, scale relationship and scene interaction should have a coherent reason to exist and behave as shown. This manual adds semantic and functional reasoning to the production pipeline. It is mandatory for general prompts, complex scenes, procedural generation and any output that looks attractive but feels illogical.

## 1. Convert prompts into a world model

Before creating geometry, infer:
- What the subject is, what it is used for and how it is normally constructed.
- Where it exists, its environment, climate, culture, era and intended use.
- Its scale, parts, dependencies, access points, support, contact surfaces and expected interactions.
- What must move, what must remain fixed and what causes each movement.
- What objects must connect, align, support, contain, cover, illuminate or avoid intersecting.
- What is explicitly requested, what is strongly implied and what is optional.

Build a semantic scene graph: entities, components, parent/child relations, spatial relations, materials, states, actions and dependencies. A vehicle has wheels connected to axles and suspension, a cabin, body panels, lights and controls; a building has foundations, floors, circulation, openings, roof/drainage and services. Do not generate disconnected visual details with no functional relationship.

## 2. Functional plausibility checks

For each asset, ask:
- Can a person, vehicle, animal, fluid, light or mechanism plausibly use or interact with it?
- Does it have a plausible support path, attachment, clearance and access?
- Do openings lead somewhere? Do doors/windows have room to operate? Do stairs connect usable levels?
- Are wheels, axles, doors, hinges, handles, lamps, pipes, cables, rails and controls attached to the correct parts?
- Are surfaces suitable for their stated purpose (grip, drainage, load, visibility, weather exposure)?
- Are moving parts given pivots, constraints, ranges and collision clearances?
- Do materials match the object's real construction and environment?

Flag impossible or contradictory constructions before detail work. If the prompt intentionally requests fantasy/surreal design, follow that direction but keep the internal logic consistent with the chosen fictional rules.

## 3. Spatial and scale logic

Establish a consistent unit system and reference dimensions before procedural generation. Validate:
- Human scale, door/window height, stairs, furniture and reach/access clearances.
- Road width, lane count, curb height, sidewalk continuity, turning radius and vehicle clearance.
- Building floor heights, structural spans, facade modules, entrances and rooftop access.
- Tree height, branch clearance, root space and proximity to structures/roads.
- Vehicle wheelbase, track width, tire-to-body clearance and ground contact.
- Camera scale, perspective, horizon, focal length and depth relationships.

Use collision/clearance checks and bounding volumes where possible. Detect floating objects, buried assets, impossible penetrations, blocked entrances, disconnected paths and objects placed through walls or roads.

## 4. Structural and assembly logic

Model objects as assemblies, not unrelated shells:
- Identify primary structure, secondary components, fasteners/joints and surface layers.
- Ensure components meet at plausible interfaces and have correct hierarchy and pivots.
- Avoid floating trim, panels without attachment, unsupported overhangs, impossible wall/floor intersections and hidden internal geometry that causes z-fighting.
- Use thickness where an edge or opening reveals it; do not make all surfaces infinitely thin.
- Ensure repeated modular pieces share compatible dimensions and snapping conventions.
- Keep separate functional components separate when they need independent movement, material, collision or LOD behavior.

## 5. Material and environmental logic

Assign materials according to physical role and exposure:
- Asphalt, concrete, soil, glass, metal, wood, leaves, fabric and water must not share arbitrary identical responses.
- Wetness, dust, rust, wear, snow, mud and fading should occur where exposure and use explain them.
- Water should follow gravity and containment, meet banks/shorelines, and interact consistently with rain, drainage and surfaces.
- Light sources must explain illumination, shadows, reflections and colour spill.
- Sky, sun, clouds, fog, weather and ground lighting must agree.
- Vegetation species and density should suit the biome, climate, soil, water availability and urban context.
- Building styles, street furniture, signage and materials should fit the requested region and era.

## 6. Motion, physics and causal logic

For animation and simulation:
- Every motion needs a cause, driver, pivot/constraint and valid range.
- Wheel rotation must follow travelled distance and effective radius; steering and suspension are separate degrees of freedom.
- Doors rotate around hinges; wheels rotate around axles; articulated limbs follow joint limits and anatomy.
- Objects should not teleport, slide without cause, penetrate collision surfaces or continue moving after their driver stops unless inertia/simulation explains it.
- Cloth, hair, foliage, water and particles must respond to forces, collisions and environmental conditions consistently.
- Use stable time steps and deterministic test cases where possible.
- Distinguish visual animation from actual physics simulation; do not claim physical correctness from a keyframed appearance alone.

## 7. Scene and narrative consistency

For multi-asset environments:
- Keep a coherent time, weather, lighting direction, scale, architectural language and material age.
- Ensure roads connect to intersections and destinations; paths connect entrances; bridges meet banks; rails meet platforms; signs face their intended audience.
- Place props with a reason and avoid blocking navigation, sightlines, doors or traffic.
- Keep traffic lanes, sidewalks, crossings, street lights, drainage and building entrances spatially coherent.
- Avoid duplicate assets in conspicuous positions, impossible shadows, mismatched reflections and contradictory weather states.
- Use a hierarchy: hero assets receive detail; midground supports composition; distant assets preserve silhouette and context without unnecessary cost.

## 8. Procedural and AI generation constraints

Do not let procedural systems invent unconstrained geometry:
- Define valid parameter ranges, dimensions, attachment rules, orientation, density and collision rules.
- Use semantic categories and templates tied to the asset type, not one universal generator for every prompt.
- Validate generated outputs against bounding boxes, scale, topology, clearance, connection and material rules.
- Use stable seeds for reproducibility and controlled variation for diversity.
- Detect failed generations and retry with targeted corrections; do not silently substitute generic primitives.
- Keep provenance linking prompt requirements to generated objects and validation results.

## 9. Logic test suite

Run applicable tests:
- **Identity:** does each object match the requested subject/category?
- **Completeness:** are essential components present?
- **Connectivity:** do required parts physically meet and connect?
- **Support:** are objects grounded, supported or suspended plausibly?
- **Clearance:** can moving parts and users pass without collision?
- **Scale:** are dimensions mutually consistent?
- **Orientation:** do doors, signs, roads, lights and components face/align correctly?
- **Causality:** does motion or a state change have a valid driver?
- **Environment:** do materials and assets fit the biome/weather/region?
- **Continuity:** are scene, lighting, weather and animation states consistent?
- **Navigation:** are entrances, roads and paths usable and connected?
- **Performance:** are detail, collision and simulation complexity appropriate for target platform?

Mark each test PASS, FAIL, PARTIAL, BLOCKED, NOT TESTED or N/A. Attach object names, measurements, screenshots or logs as evidence.

## 10. Repair loop

When a logic test fails:
1. Identify the exact violated relation or constraint.
2. Trace it to the responsible object, generator, transform, material, rig or rule.
3. Preserve the source and change the smallest responsible element.
4. Re-run the failed test and related tests.
5. Inspect from multiple views and intended user/camera scale.
6. Record whether the issue is fixed, intentionally stylized or still unresolved.

Do not repair a logical failure by adding decorative detail. A beautiful render cannot make a disconnected bridge, unusable doorway, floating wheel, road with no connection, tree with impossible branching or light with no source logically correct.

## 11. Integration with other manuals

Use Manual 79 alongside:
- Manual 31 for requirement detection and orchestration.
- Manual 36 for multi-tool pipeline selection.
- Manual 50 for asset/environment quality gates.
- Manual 72–73 for vehicle motion and road surfacing.
- Manual 74 for biological tree realism.
- Manual 75–76 for character anatomy and modeling.
- Manual 77 for general prompts, realism and multi-tool enforcement.
- Manual 78 for geometry glitch diagnosis and regression testing.
- The exact subject manuals listed in INDEX.md.

## Completion contract

A model passes only when it is visually credible, geometrically sound and semantically/physically plausible for its intended style and use. Report visual quality, geometry integrity and logic validation as separate results. Do not claim any test was run unless the actual tool produced evidence.

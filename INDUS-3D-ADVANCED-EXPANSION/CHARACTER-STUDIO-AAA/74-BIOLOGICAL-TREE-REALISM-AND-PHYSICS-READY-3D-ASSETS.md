# 74 — Biological Tree Realism and Physics-Ready 3D Assets

## Purpose
Use this manual when trees look artificial, vegetation reads as repeated low-detail shapes, or 3D assets are delivered as static meshes without appropriate physical behavior. The goal is a believable, editable asset with a clearly defined simulation contract—not a decorative render that cannot interact with its scene.

This manual supplements Manuals 18, 19, 20, 29, 33, 35, 36, 39, 41, 42, 43, 47, 50, 63 and 73. Preserve all source assets and create versioned outputs.

## 1. Tree realism: identify the species before modeling
- Select a real species or explicitly label the design as a hybrid/fictional species. Use multiple references for trunk, branch architecture, crown silhouette, leaf shape, bark, roots and seasonal state.
- Match habitat and growth conditions: climate, soil, moisture, exposure, age, pruning, competition and season.
- Avoid one generic tree generator for every biome. Keep species-specific parameter presets and visible differences between individuals.
- Record observed reference features separately from inferred or designed features.

## 2. Biological structure and silhouette
- Build trunk taper from root flare to leader; avoid a uniform cylinder.
- Add believable root flare, buttress roots where species-appropriate, exposed roots only where soil erosion or habitat justifies them.
- Use hierarchical branching with plausible attachment angles, branch taper, forks, dead branches and irregular growth. Avoid identical radial spokes and evenly spaced branches.
- Design crown shape from species and age: broad, columnar, conical, spreading, weeping, layered, open or irregular as appropriate.
- Break symmetry at branch, twig and crown levels. Use controlled variation, not random noise.
- Keep branch thickness, leaf scale and crown density coherent across close, medium and distant views.

## 3. Leaves, needles, fronds and canopy
- Choose leaf geometry appropriate to species: broadleaf, compound, needle, scale, palm frond or other correct morphology.
- Give hero trees individually readable leaf clusters and varied orientations. Do not use a few oversized flat cards as close-up foliage.
- Use cards/impostors only at justified distance/LOD ranges, with cross-card arrangement, silhouette checks and transitions that avoid sudden popping.
- Avoid repeated identical leaf clusters, visible tiling, uniform green, identical rotations and spherical canopy blobs.
- Build natural density gradients: denser outer growth where appropriate, gaps, branch visibility and light penetration.
- Include leaf underside/upper-side material response, translucency/backlighting and subtle roughness variation. Use correct two-sided shading only when required by the target renderer.
- Validate foliage at sunrise, midday, overcast, backlit and shadowed conditions.

## 4. Bark, wood and root materials
- Use species-appropriate bark scale, fissure direction, plates, ridges, scars, knots, moss/lichen only where habitat supports it.
- Separate macro colour breakup, medium bark relief and fine surface normal detail. Do not rely on one blurry bark texture stretched over the trunk.
- Correct UV scale and texel density across trunk, branches and roots. Prevent obvious texture repetition.
- Keep bark and leaves physically plausible under PBR lighting; avoid excessive gloss, uniformly saturated green or strong bump that resembles rubber.
- Use actual high-resolution source textures or procedural detail with verified close-up results. Record provenance/licence for external assets.

## 5. Tree motion and environmental response
- Wind must act through branch hierarchy: trunk sway is subtle, major branches respond less than fine twigs, and leaf clusters have small secondary motion.
- Use coherent wind direction, gust envelopes and phase variation; avoid every tree moving in sync.
- Tune stiffness by species, age, branch thickness and weather. Large trunks should not flap like grass.
- Add rain response, snow load or seasonal changes only when relevant; do not add effects that contradict the species or climate.
- Test calm, breeze and gust states at the actual target frame rate. Check for jitter, abrupt rotations, clipping and detached foliage.

## 6. Forest and jungle composition
- Build layers: canopy trees, mid-storey trees, shrubs, saplings, grasses, vines, roots, leaf litter, fallen logs and deadwood where appropriate.
- Use species mixtures and age distributions that fit the biome. Avoid uniform spacing and identical tree heights.
- Respect terrain slope, drainage, water proximity, sunlight, clearings, paths and human disturbance.
- Use procedural scattering with exclusion zones and art direction. Scatter rules must not place trees through roads, buildings, rocks, water surfaces or playable paths.
- Create a small set of hero trees with bespoke geometry/materials; use validated variants and LODs for background populations.
- Run a repetition audit using overhead, eye-level and silhouette views.

## 7. Physics-ready asset contract — every 3D model
A mesh is not automatically a physics asset. For each interactive model, define intended behavior before export:
- **Static:** fixed environment geometry; use a simple, stable collision representation.
- **Rigid body:** movable object with a sensible mass range, centre of mass, inertia and collision shape.
- **Constrained assembly:** connected parts with explicit pivots/axes, limits and damping; verify the hierarchy does not fight the solver.
- **Skeletal/animated:** bone hierarchy, skin weights, animation ownership and optional physics-driven secondary motion are separate and documented.
- **Soft/deformable:** cloth, rope, foliage or soft-body simulation only when the target engine and performance budget support it.
- **Vehicle/character:** use the engine's appropriate vehicle or character movement system rather than treating the complete asset as one generic rigid body.

For every model, specify:
1. collision type and simplified collision meshes;
2. intended mass/scale units and centre of mass where relevant;
3. pivot/origin and local axis conventions;
4. friction/restitution or physical material assignment where relevant;
5. constraints, limits and damping where relevant;
6. simulation owner (Blender, Unreal Chaos, or another verified runtime);
7. whether simulation is baked, runtime-driven or purely visual;
8. test scene, expected behavior and failure conditions.

Do not add simulation to every mesh indiscriminately. Decorative assets may be static; interactive assets must have a deliberate collision and behavior setup.

## 8. Tree-specific physical interaction
- Static trees: stable trunk/root collision, with simplified capsules or carefully shaped convex collision rather than dense render-mesh collision by default.
- Small movable props/branches: only simulate if gameplay requires it; keep mass and collision scale consistent.
- Wind-bending foliage: prefer a controlled vertex animation, shader wind or skeletal/physics branch system selected for the engine and target platform. Do not enable expensive full rigid-body simulation for every leaf.
- Falling/breakable trees: use an explicitly designed, fictional game interaction with staged geometry, safe separation, collision and animation; test transition from standing to fallen state and prevent interpenetration. Do not imply real-world forestry instructions.
- Roots, trunk and branches must not create invisible oversized collision volumes that block the player or vehicles.

## 9. Blender and Unreal Engine 5 handoff
- Preserve the editable Blender source and a clean export copy. Apply transforms intentionally; preserve scale, pivots, naming and hierarchy.
- Export render geometry, collision meshes and physics/rig metadata in a documented convention.
- In UE5, verify import scale, collision complexity, physical materials, mass overrides, centre of mass, constraints, skeletal/Chaos setup and LOD transitions.
- Test the asset in an actual receiving-engine scene. A successful FBX export alone is not a physics validation.
- Use engine-specific foliage systems and wind materials when they provide the right result; document any feature unavailable in the installed version.

## 10. Required QA and acceptance gates
**Tree visual QA**
- reference board with species identification and multiple angles;
- silhouette at close, medium and far distances;
- trunk/root/branch close-ups and leaf close-ups;
- no obvious primitive-only trunk, sphere canopy, paper-like hero foliage or repeated identical trees;
- correct bark/leaf scale, UVs, normals, translucency and lighting;
- wind response with natural hierarchy and no synchronized crowd motion;
- LOD transition and performance review.

**Physics QA**
- collision visualization and penetration test;
- scale, pivot, mass and centre-of-mass inspection;
- drop/settle or movement test where appropriate;
- constraint stability and expected limits where applicable;
- interaction test with character/vehicle/environment;
- receiving-engine test and recorded result.

**Evidence**
- Save source project, exports, material/texture manifest, collision/physics settings, wide/medium/close renders, short motion capture and QA report.
- Report each requirement as PASS, PARTIAL, BLOCKED, NOT TESTED or N/A.
- Do not claim physics is implemented because a manual or prompt mentions it. Do not claim a tree is realistic without inspected renders and reference comparison.

## 11. Automatic routing
For tree/forest/jungle tasks, combine this manual with 18, 19, 35, 39, 43, 50 and 63. For physics or interactive-model tasks, combine it with 29, 33, 36, 41, 42 and the relevant vehicle/character/prop manual. Delegate to vegetation, world-builder, materials, technical-art, physics/rigging and independent QA specialists only when the active runtime exposes real agent execution.

## 12. Definition of done
A tree passes only when its species, structure, silhouette, surface, foliage, wind and LODs are validated. An interactive model passes only when its collision and intended physical behavior are tested in the target runtime. If the native project or runtime is unavailable, mark the asset correction NOT STARTED/BLOCKED and request the relevant .blend or .uproject rather than claiming a completed fix.

# Manual 77 — General-Prompt Interpretation, Realism and Multi-Tool Quality Enforcement

## Mission

A user must be able to describe an outcome in ordinary language. They should not need to know 3D vocabulary, shader names, map types, render settings, DCC applications or pipeline design. The production system translates a short or broad prompt into a complete, proportionate, testable production brief. It must not respond to every prompt with the same generic house, road, tree, sky or material preset.

This manual is an enforcement layer for Manuals 31, 36, 47, 50, 58, 59, 62, 65 and 67. It does not replace them. It adds explicit acceptance gates for normal maps, roads, skies, vegetation, architecture, multi-tool selection and ordinary-language prompts.

## 1. General-prompt mode: infer, plan, then build

For a prompt such as “make a beautiful city”, “make a car”, “make a Japanese garden” or “make it realistic”:

1. Identify the primary deliverable and likely use: game-ready real-time scene, cinematic render, editable asset, animation or concept.
2. Infer a sensible visual direction from the user's references and the existing project. Do not impose an unrelated default style.
3. Define a concise internal brief: subject, region/style, scale, camera, time/weather, materials, detail distance, motion, target platform and output format.
4. Create a requirement traceability matrix (RTM) that converts every explicit request and prior correction into an acceptance criterion.
5. Separate mandatory requirements from optional enhancements. Automatically infer obvious supporting elements; do not ask the user to specify road markings, sky lighting, foliage structure, material maps or camera basics when the scene clearly needs them.
6. Ask at most one concise question only if a missing choice would fundamentally change the result or block production. Otherwise state a reasonable assumption and proceed.
7. Produce a representative blockout/prototype, inspect it, then refine. A generic prompt is not permission to deliver a generic asset.
8. Re-read the RTM before finishing. Every requested item must be PASS, PARTIAL, BLOCKED, NOT TESTED or N/A with a reason and evidence.

Do not merely rewrite the user's prompt into a longer prompt and stop. The expanded brief is an execution plan, not the deliverable.

## 2. Anti-generic rejection gate

The following are BLOCKOUT-ONLY and must never be presented as finished hero or close/mid-ground assets:

- Plain cubes or repeated boxes as finished houses/buildings.
- A flat plane with a colour as a finished road.
- A single flat colour or simple gradient as a finished sky when clouds/atmosphere are visible or requested.
- Repeated green spheres, cotton-candy clumps or identical lollipop crowns as finished trees.
- One generic material copied to asphalt, concrete, bark, leaves, glass and painted metal.
- A normal map that is only noise, a colour image, a height image renamed as normal, or a map with an unverified channel convention.
- A scene made from a few primitive placeholders with a cinematic camera and bloom but no actual asset detail.

For each asset, use silhouette, structural hierarchy, material response, scale-correct detail, variation and contact with its surroundings. Repeated procedural assets need controlled variation and a coherent design grammar, not random noise.

## 3. Road production acceptance

A road must be modeled and shaded as a road system, not as a coloured plane.

### Geometry and layout
- Establish road width, lane count, shoulder/curb/sidewalk relationship, crossfall/crown, junctions, intersections, transitions and believable connection to surrounding terrain.
- Add thickness or a suitable layered construction where the camera, collision or edge visibility requires it.
- Keep lane markings, stop lines, arrows, crossings, curbs, drains, manholes, patch repairs and expansion joints as separate geometry/decal layers where appropriate.
- Build potholes, cracks, broken edges and deep ruts with geometry or decals; do not expect a normal map to change the silhouette.
- Prevent floating sidewalks, intersecting curbs, disconnected road pieces, visible terrain gaps and abrupt texture seams.

### Asphalt PBR
- Use a physically plausible non-metallic asphalt response: metallic near zero; roughness varied by dry/damp/wet state and aggregate scale.
- Supply a coherent set of Base Color, Roughness, Normal and optional Height/AO maps. Do not use AO as a substitute for lighting.
- Use multi-scale aggregate detail: broad colour variation, medium aggregate and fine grain. Keep texture scale tied to real-world dimensions.
- Break repetition with controlled tile offsets, vertex/material masks, decals and unique local patches.
- Wet roads need puddle masks, variable roughness, water-film response and reflection breakup; do not make the entire road a uniform mirror.
- Test under daylight, overcast and night practical lighting. A glossy road is not automatically realistic.

### Road QA
Inspect wide, medium and close views, grazing-angle highlights, moving camera, wheel contact, junctions and texture tiling. Confirm no plastic shine, giant grain, stretched UVs, floating markings or obvious repeated tiles. If a road is only a blockout, label it BLOCKOUT.

## 4. Normal-map creation and validation gate

Normal maps are data textures, not decorative blue pictures.

### Source and bake
- Decide whether the map is tangent-space or object-space. For typical game assets use tangent-space unless the receiving pipeline requires otherwise.
- Create a real high-to-low bake when sculpted or modeled high-frequency detail must transfer to a low-poly mesh. Align cage, ray distance, normals, triangulation and UVs; inspect skew and projection misses.
- For tileable materials, generate normal detail from a coherent height/relief source or a procedural material graph, preserving physically plausible feature scale.
- Do not generate a random RGB noise image and call it a normal map. Do not simply recolour a height map blue.
- Keep source height and generated normal as separate files. Record whether the normal was baked, procedurally derived or hand-authored.
- Use 16-bit or higher intermediate data where the tool supports it and where gradients/baking require it; export to the target format with suitable compression and no unintended colour transform.

### Convention and import
- Verify OpenGL (+Y) versus DirectX (-Y) green-channel convention in the receiving renderer. Flip the green channel only when the target requires it; do not assume.
- Set normal textures to Non-Color/Data, not sRGB. Set the shader node/texture sample to the correct normal interpretation.
- Confirm UV orientation, tangent basis and triangulation match between bake and runtime mesh. MikkTSpace is common but must match the receiving pipeline.
- Inspect seams, mirrored UVs, hard edges, smoothing splits, cage misses, skewing, gradients and compression artefacts.
- A normal map does not create actual depth, silhouette, cavities or cast shadows. Use geometry, displacement or decals when the feature requires them.

### Material-specific map sets
- Asphalt: aggregate-scale normal and optional shallow height.
- Concrete: fine pores, formwork/joint detail and restrained roughness breakup.
- Brick/stone: mortar and block relief aligned with the actual pattern.
- Bark: species-appropriate longitudinal/fissured relief; do not use generic crumpled noise.
- Leaves: vein detail only at a scale that survives the target camera and texture resolution.
- Painted metal/car paint: subtle orange-peel/micro-normal only where physically appropriate; do not apply concrete-like bumps.
- Fabric/leather: weave/grain direction follows the material construction.

### Normal-map QA
Use a neutral material test sphere/plane and the actual target mesh under a rotating key light, plus close grazing views. Check channel convention, intensity, seams, UV scale, texture compression and engine import. Validate the map in the receiving engine before marking PASS. If no bake/engine is available, state the exact stage NOT TESTED.

## 5. Sky, clouds and atmosphere acceptance

A sky is a lighting and depth system, not just a background colour.

- Choose a coherent time of day, sun direction/elevation, sky luminance, horizon and exposure. Avoid a bright sky with dark unmotivated ground or contradictory shadow directions.
- Use the renderer's physically based sky/atmosphere system where available. In UE5, evaluate Sky Atmosphere, Directional Light, Sky Light, Volumetric Clouds, fog and cloud shadows according to the installed version and target platform. In Blender, use an appropriate world/HDRI or procedural sky plus volumetric/cloud geometry as the shot requires.
- Clouds need layered scale and shape variation, coherent lighting, soft/hard transitions, depth and believable horizon integration. Avoid cotton-wool balls, evenly spaced puffs and flat repeated billboards for hero skies.
- Cloud shadows, sun position, fog, atmospheric perspective and ground lighting must agree.
- Weather must affect the whole scene: wetness, puddles, foliage motion, water, visibility, light colour and ambience should respond consistently.
- Provide scalable alternatives: cinematic volumetrics, high real-time clouds, and a cheaper baked/procedural sky for lower-end/mobile targets.
- Inspect horizon seams, cloud intersections, temporal flicker, banding, overexposure, shadow mismatch and camera movement. Do not mark a static sky as validated for a moving sequence.

## 6. Trees and vegetation anti-candy-crown gate

Every visible tree must have a species or clearly labelled designed approximation.

- Define trunk taper, root flare, branch hierarchy, crown silhouette, branch spacing, leaf/needle/frond form, seasonal state and growth habit.
- Branches must emerge and taper plausibly; avoid identical radial spokes and perfectly spherical crowns.
- Foliage clusters must follow branch structure and species-specific leaf distribution. Use varied cluster sizes, gaps, translucency and silhouette breakup.
- Bark colour, roughness and normal detail must follow species and scale. Do not place a generic noise material on every tree.
- Use distinct species/age/health variants, controlled randomness and biome-aware placement. Avoid obvious copy-paste repetition.
- Test wind by hierarchy: trunk sway, major branches, secondary twigs and leaf response should not all move identically.
- Hero trees require close-up branch/leaf review; background trees may use optimized cards/impostors only when distance and silhouette permit.
- Cotton-candy/lollipop tree shapes are blockout or stylized-only, never silently substituted for requested realistic vegetation.

## 7. Architecture and city acceptance

A city must read as a designed place, not a row of generic boxes.

- Establish districts, street hierarchy, building heights, setbacks, plot widths, skyline rhythm and believable street connectivity.
- Give buildings structural logic: ground-floor use, entrances, windows, floors, rooflines, balconies, service zones, facade depth and believable proportions.
- Use region-appropriate architecture and materials. Avoid copying one facade across every building.
- Add street-level details: sidewalks, curbs, crossings, signs, poles, lights, drains, street furniture, parked vehicles, vegetation and environmental storytelling.
- Use modular kits and trim sheets for production efficiency, but create variation through facade modules, roof silhouettes, materials, wear and placement.
- Background buildings can be cheaper, but their silhouettes, window rhythm, lighting and district language must remain credible.
- Ensure road/building scale, window height, door size, lane width, camera perspective and lighting are consistent.

## 8. Mandatory multi-tool selection and actual use

Do not stop after choosing Blender by habit. First inspect the tools genuinely available in the current runtime and project environment. For each task domain, mark REQUIRED / BENEFICIAL / NOT NEEDED / UNAVAILABLE / BLOCKED.

Candidate routing:
- Blender: editable modeling, sculpting, UVs, baking, Geometry Nodes, rigging and offline rendering.
- Unreal Engine 5: real-time scene assembly, Landscape, PCG/Foliage, materials, sky/atmosphere, Lumen/reflections, Niagara, physics, Sequencer and profiling.
- Substance 3D Designer: procedural tileable PBR material authoring and consistent map sets.
- Substance 3D Painter: mesh-specific texture painting, masks and baking workflows.
- Houdini: procedural road/terrain/city generation, complex geometry and simulation when available.
- SpeedTree: species-aware tree creation and wind/LOD workflows when available.
- Gaea/World Creator: terrain generation and erosion when available.
- ZBrush: high-detail organic sculpting when available.
- Maya/3ds Max: specialist modeling, rigging or pipeline stages when available.
- Marmoset Toolbag: bake and material preview when available.
- QGIS/GIS: real-world spatial data and map analysis when requested.
- DaVinci Resolve/Nuke: edit, grade and compositing when required.
- Audio tools: real sound asset creation and audition when sound is requested.

Use every relevant tool that is actually controllable and materially useful; do not inflate the count with irrelevant applications. A manual mention, installed application or agent definition is not proof of use. Record exact tool invocation, version, input, output and receiving-stage verification. If unavailable, use a verified alternative or mark the stage BLOCKED/UNAVAILABLE. Do not claim a multi-tool pipeline if only one tool ran.

## 9. Native agents and specialist passes

Inspect actual runtime support for native agents/teams. When supported, allocate bounded independent work packages to reference analyst, environment/architecture, road/terrain, vegetation, PBR/normal-map, sky/lighting, toolchain/integration and independent QA specialists as appropriate. Use only the team size the task needs. If native agents are unavailable, run clearly labelled sequential specialist passes; never invent agent execution.

## 10. Deliverable and evidence contract

For a substantial scene, preserve source projects and create versioned outputs. Include as appropriate:
- editable native project and source assets;
- texture files with map type, colour-space, convention, resolution and provenance manifest;
- scene renders from wide, medium and close camera distances;
- material/normal-map test board;
- road close-up and night/day lighting tests;
- sky/cloud test under camera movement;
- vegetation close-up and silhouette views;
- toolchain capability matrix and execution ledger;
- QA report with PASS/PARTIAL/BLOCKED/NOT TESTED per requirement.

Do not claim an output exists until the file is present and inspected. Do not mark a road, sky, normal map, tree, building or full scene PASS based only on a prompt, written manual, thumbnail or single beauty render. If the user has not supplied the native project and the runtime cannot create one, report that implementation is not started and request the smallest necessary project input.

## 11. Final omission audit

Before responding:
1. Compare the complete user brief and conversation corrections against the RTM.
2. Check that no requirement was dropped because it was not repeated in the latest sentence.
3. Check that every claimed tool was actually invoked.
4. Check all generated files exist and open.
5. Check the visual evidence at the correct scale and camera distance.
6. State what is fixed, what remains, and what is not tested without disguising a blockout as final quality.

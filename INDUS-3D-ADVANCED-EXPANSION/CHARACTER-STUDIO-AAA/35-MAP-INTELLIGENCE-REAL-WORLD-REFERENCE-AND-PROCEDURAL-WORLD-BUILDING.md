# Manual 35 — Map Intelligence, Real-World Reference Analysis and Procedural World Building

## Mission
Teach the 3D production assistant to understand how real places are organized, translate map and satellite/topographic references into an original, readable game or film environment, and build a complete world with terrain, roads, water, vegetation, architecture, surface materials, atmosphere and optimized foliage.

This is a production workflow, not a claim that a text model has human vision or unrestricted access to Google Maps. The assistant must inspect only references and tools actually supplied or accessible. Google Maps may be used as a visual orientation/reference aid where its terms permit; do not scrape tiles, bypass access controls, copy proprietary map styling, or redistribute its imagery/data as a game asset. Prefer openly licensed geospatial datasets and verify each dataset's attribution and license.

## 1. Automatic task detection
Trigger this manual when the request includes a game map, open world, level, terrain, island, city, village, forest, road network, river, mountain range, farmland, biome, minimap, satellite reference, map recreation, landscape generation, or large foliage/vegetation placement.

Before building, classify:
- Map purpose: playable game level, open-world region, cinematic environment, simulation/training space, or map/minimap UI.
- Scale: room/block, village, district, city, region, or landscape.
- Camera: first-person, third-person, top-down, aerial, cinematic, or mixed.
- Traversal: walking, riding, driving, flying, boating, or none.
- Art direction: photoreal, stylized, low-poly, hand-painted, historical, fantasy, sci-fi, or hybrid.
- Target: Blender render, UE5 real-time, mobile, PC, console, or film.
- Required gameplay spaces, landmarks, boundaries, sightlines, and performance budget.

Do not assume the user wants a literal copy of a real map. Use the reference to understand spatial logic and create an original environment unless exact geospatial accuracy is explicitly required and legally usable source data is provided.

## 2. Map-reading and reference intelligence ("map eye")
Analyze a reference in structured passes. Never jump straight from a screenshot to detailed modeling.

### Pass A — Orientation and geography
Record north/orientation if known, scale if known, map extent, coastline, elevation changes, ridgelines, valleys, water bodies, drainage, vegetation zones, urban density and major landmarks. Separate observed facts from uncertain inference.

### Pass B — Spatial structure
Identify:
- Primary roads, secondary roads, paths, bridges, junctions, roundabouts and dead ends.
- Rivers, streams, canals, lakes, ponds, wetlands and drainage corridors.
- Settlements, building clusters, industrial zones, farms, parks and open land.
- Forest edges, tree clusters, clearings, orchards, grassland and transition zones.
- Natural barriers, slopes, cliffs, passes, shorelines and traversal bottlenecks.
- Landmark spacing, route loops, shortcuts, alternate paths and player navigation cues.

### Pass C — Gameplay and composition
Convert geography into player experience: spawn areas, safe routes, combat-free exploration areas, mission spaces, landmarks, cover, elevation advantage, vehicle routes, traversal gates, scenic viewpoints and recovery/return routes. Keep gameplay logic separate from real-world map facts. Avoid designing every area with equal density; use contrast and readable visual hierarchy.

### Pass D — Measurements and confidence
For every inferred dimension, record whether it is measured, estimated or artist-designed. Use a known scale bar, coordinates or trusted GIS data for measurement. If no scale exists, label dimensions approximate and create a consistent designed scale. Never invent precise coordinates or claim geographic accuracy from an unscaled screenshot.

### Reference board
Store untouched source references in a read-only folder. Create separate annotated copies with labels, arrows, region boundaries and route overlays. Maintain a table with: reference ID, source, date/access date, license/attribution, observed features, inferred features, confidence, and intended use. Do not overwrite original reference images.

## 3. Data sources and licensing
Choose data according to task and license:
- OpenStreetMap: roads, paths, building footprints, land-use and place features; comply with ODbL attribution/share-alike requirements where applicable.
- Public elevation/DEM datasets: terrain height and slope; verify region coverage, resolution, vertical datum and license.
- Government open-data portals: hydrography, boundaries, land cover and elevation where published with reuse rights.
- User-supplied drone, photogrammetry or survey data: use only within the user's rights and project permissions.
- Google Maps/Earth: visual reference and orientation only within the applicable product terms; do not scrape tiles or treat screenshots as freely redistributable source textures.

For each downloaded dataset, preserve its source URL, provider, license, attribution text, date, coordinate reference system, resolution and processing history. If rights or provenance are unclear, do not package it in the deliverable; replace it with a clean procedural/original asset.

## 4. GIS-to-3D preparation
1. Choose a projected coordinate reference system appropriate to the region; avoid measuring distances directly in latitude/longitude degrees.
2. Confirm units, horizontal datum, vertical datum, elevation units and origin.
3. Clip data to the project boundary and keep a safety margin.
4. Clean invalid geometries, duplicate paths, disconnected segments and inconsistent attributes.
5. Convert elevation to a heightfield with documented resolution and scale.
6. Convert roads, rivers, building footprints and land-use polygons into clean curves/meshes or masks.
7. Preserve a georeferenced source copy and create a separate normalized game-space copy.
8. Establish one project origin and consistent meters/centimeters before export.

Do not mix datasets with different coordinate systems or vertical datums without an explicit transform. Check for axis swaps, unit conversion errors, flipped terrain and floating geometry.

## 5. Terrain and landform construction
Build macro terrain first, then medium and fine detail:
- Macro: mountain ranges, valleys, plateaus, basins, coastlines and broad elevation zones.
- Meso: ridges, gullies, riverbanks, hills, terraces, road cuts and erosion channels.
- Micro: stones, soil breakup, roots, cracks, tracks, debris and surface displacement.

Use a heightfield/DEM for real terrain, or procedural noise and sculpting for designed terrain. Blend both when useful. Use slope, elevation, curvature, moisture and distance-to-water masks to drive material and vegetation distribution. Avoid uniform noise; landforms should follow plausible drainage, erosion and geological structure.

Create separate collision/landscape resolution from cinematic render detail. For UE5, evaluate Landscape, World Partition, streaming and Nanite support against the installed engine version and target hardware. For Blender, use non-destructive modifiers, Geometry Nodes and tiled terrain where appropriate.

## 6. Roads, paths and transport networks
Build the road hierarchy from primary routes to local paths:
- Main roads: clear width, shoulders, drainage, intersections and sightlines.
- Secondary roads: connect neighborhoods and landmarks.
- Dirt tracks and footpaths: follow terrain and natural desire lines.
- Bridges, tunnels and crossings: align with terrain, river clearance and approach grades.
- Vehicle routes: check turning radii, slope, width, collision, visibility and recovery space.
- Pedestrian routes: check width, continuity, stairs/ramps and destination readability.

Use curves/splines for road centerlines and procedural cross-sections for consistent construction. Create separate layers for road surface, shoulders, markings, curbs, barriers, drains, decals and roadside props. Avoid roads that float, clip into hills, terminate without purpose or have impossible grades. Validate routes with the intended player/vehicle camera and movement speed.

## 7. Water systems and drainage
Create coherent watersheds and connected water features. Rivers should respond to terrain and flow direction; lakes and ponds need believable shore transitions; wetlands need shallow water, saturated soil and vegetation gradients. Design water planes, banks, underwater zones, foam, ripples and reflections separately.

Choose between:
- Real-time water system/physics when gameplay interaction requires it.
- Fluid simulation for authored cinematic shots.
- Shader-driven water for distant or non-interactive surfaces.
- Hybrid systems for large worlds.

Do not label a shader as fluid simulation. Validate water level, shoreline intersections, flow direction, buoyancy/collision if used, reflections, transparency, underwater view and performance.

## 8. 100+ tree and vegetation asset library
Build a reusable library with at least 100 distinct tree entries or clearly documented species/visual variants when the project needs a broad forest system. Do not generate 100 identical trees by changing only color. Every entry must have a meaningful difference in silhouette, branching, foliage arrangement, bark, canopy density, age, season or scale.

Suggested coverage (select species that fit the chosen region/biome; these are candidate groups, not a requirement to place every species in one map):
1. Tropical broadleaf: banyan, peepal, neem, mango, jackfruit, sal, teak, mahogany, rain tree, tamarind.
2. Indian/subtropical: gulmohar, amaltas, arjun, jamun, kadam, palash, shisham, bamboo clumps, coconut palm, areca palm.
3. Temperate broadleaf: oak, maple, birch, beech, ash, alder, elm, willow, poplar, chestnut.
4. Conifers: pine, spruce, fir, cedar, larch, cypress, juniper, redwood, sequoia, hemlock.
5. Dryland and Mediterranean: acacia, baobab, olive, date palm, fan palm, desert willow, mesquite, eucalyptus, bottle tree, thorn tree.
6. Fruit/orchard: apple, pear, peach, plum, cherry, citrus, guava, pomegranate, fig, avocado.
7. Wetland/coastal: mangrove types, swamp cypress, river birch, nipa palm, screw pine, salt-tolerant coastal trees.
8. Mountain/cold climate: Himalayan pine, deodar cedar, rhododendron tree, mountain ash, larch, dwarf birch, alpine willow.
9. Flowering/ornamental: jacaranda, magnolia, dogwood, sakura/cherry, wisteria-trained tree forms, frangipani, tabebuia, crepe myrtle.
10. Stylized/fantasy: broad umbrella canopy, twisted ancient tree, sparse dead tree, glowing fantasy tree, giant root tree, sculptural low-poly tree.

Expand these groups into a 100+ asset register using distinct species and/or clearly labeled production variants. Do not claim a species is botanically exact unless validated against reliable references. For regional realism, prioritize native/invasive status and local ecology; do not randomly mix tropical palms, alpine conifers and temperate maples in one natural forest.

### Required tree asset fields
Each tree entry should record: asset ID, common/scientific name if known, biome, native range/source, age class, height range, trunk diameter range, crown silhouette, branch pattern, leaf/needle/frond type, bark material, leaf material, seasonal state, wind response, collision profile, LOD chain, billboard/impostor option, texture resolution, polygon/instance budget, source/license and validation status.

### Tree variation system
For each species create controlled variants:
- Young, mature and old growth.
- Narrow, broad, asymmetric and wind-shaped crowns.
- Dense, medium and sparse foliage.
- Healthy, dry-season, autumn, flowering and dead states where biologically plausible.
- Trunk/branch variation and randomized rotation/scale within believable limits.

Use Geometry Nodes, UE5 Foliage Mode/PCG or a compatible procedural vegetation tool. Preserve species identity; randomization must not destroy the recognizable silhouette.

## 9. Forest ecology and intelligent placement
Place trees using biome rules, not uniform random scatter. Use masks and constraints:
- Slope and elevation suitability.
- Moisture, distance to water and soil type.
- Sun exposure and aspect.
- Species spacing and mature crown radius.
- Forest edge density, clearings, paths and sightlines.
- Buildings, roads, gameplay areas and collision exclusion zones.
- Protected landmarks and camera composition.

Use clusters, groves, understory, canopy gaps, deadwood and transition edges. Add shrubs, saplings, ferns, grasses, flowers, reeds, vines, fallen logs, roots, rocks and leaf litter as separate ecological layers. Keep playable paths readable and do not block required routes. For 100+ tree types, use a curated subset per biome and stream the rest as needed rather than loading every high-detail asset everywhere.

## 10. PBR ground and vegetation texture system
Create or source separate texture sets for:
- Bark: base color, roughness, normal, height/displacement and optional ambient-occlusion detail.
- Leaves: base color, opacity/alpha, normal and optional subsurface/two-sided shading controls.
- Ground: soil, mud, grass, gravel, rock, sand, snow, leaf litter, wet earth and forest floor.
- Roads: asphalt, concrete, gravel, dirt, painted markings, tire wear and edge breakup.
- Water edges: wet sand, mud transition, stones, reeds and foam masks.

Use physically plausible scale, calibrated roughness and consistent texel density. Avoid obvious texture tiling with layered macro variation, decals, vertex paint and procedural masks. Keep original source textures immutable; store generated maps, atlases and compressed runtime derivatives in separate folders. Record resolution, bit depth, color space, channel packing and source/license. Never upscale a low-resolution image and call it true high-resolution detail.

## 11. Buildings, landmarks and set dressing
Derive building clusters from reference patterns, but create original assets unless the user has rights to reproduce exact structures. Establish architectural style, scale, roof language, material palette, street setbacks and building density. Create hero landmarks for navigation and smaller repeated modular assets for background areas. Add fences, poles, signs, benches, bridges, walls, drainage, street furniture, rocks and debris with deliberate density gradients.

Use modular kits and trim sheets where appropriate. Ensure doors, stairs, windows and road access make spatial sense. Validate scale against a human character, horse and vehicle if those are part of the game.

## 12. Blender + Unreal Engine 5 pipeline
### Blender
- Import and validate GIS/heightfield sources.
- Build terrain, road splines, modular structures, tree assets and procedural masks.
- Author Geometry Nodes systems for controlled distribution and variation.
- Create UVs, PBR maps, collision proxies and LODs.
- Keep editable source collections and named exports.

### Unreal Engine 5
- Import terrain and assets with correct units/origin.
- Use Landscape, Landscape materials, Foliage, PCG, spline meshes and World Partition when appropriate and available.
- Set up biome/material masks, foliage instances, Nanite/LOD strategy and streaming cells.
- Add water, atmosphere, sky, lighting, weather and gameplay collision.
- Profile foliage overdraw, shadow cost, draw calls, memory, shader complexity and streaming hitches.
- Test on the actual target hardware and engine version.

Blender remains the editable authoring source; UE5 is the real-time assembly and gameplay environment. Keep interchange formats and project sources organized.

## 13. Performance and scalability
Create at least three quality tiers when the target platform needs them:
- High: full hero trees, detailed materials, dynamic shadows and dense near-field foliage.
- Medium: reduced LOD distances, simplified shadows/material features and lower density.
- Low/mobile: aggressively simplified meshes, impostors/billboards, smaller texture sets, limited translucency, controlled shadow distance and reduced instance density.

Use HLOD/instancing, culling, streaming, LODs, impostors and density volumes. Profile actual GPU/CPU/memory and frame-time on target hardware. Do not promise a fixed FPS without a measured build and device. Watch foliage translucency, wind vertex cost, shadow maps, Nanite compatibility, overdraw and collision count.

## 14. Map readability and navigation
Use landmarks, road hierarchy, terrain silhouettes, color/value grouping and lighting to make navigation intuitive. A minimap or map UI should communicate player position, north/orientation, scale or distance cues, objectives, explored/unexplored regions and relevant route information. Keep UI map data separate from the 3D world's art textures. Test readability at actual screen size and in motion.

## 15. Automated quality gates
Before delivery verify:
- Map boundary, scale, origin, units and coordinate reference system.
- Terrain seams, holes, flipped normals and unexpected spikes.
- Road continuity, slope, bridge alignment and collision.
- River flow direction, water level and shoreline intersections.
- Tree asset count and unique asset IDs; no accidental duplicates counted as new species.
- Biome suitability, density masks, path clearance and landmark visibility.
- Texture resolution, UV coverage, tiling, mipmaps and compression.
- LOD transitions, impostors, culling, streaming and target-device performance.
- Collision/navigation and player/vehicle traversal.
- License/attribution and source provenance for every external dataset/asset.
- Reopen the saved Blender/UE5 project and verify the actual deliverables.

## 16. Project folder and naming
Suggested additive structure:
```
WorldProject/
  References/Original_ReadOnly/
  References/Annotated/
  GIS/Source_ReadOnly/
  GIS/Processed/
  Terrain/Source/
  Roads/
  Water/
  Vegetation/
    Trees/
      Species/
      Variants/
      Materials/
      LOD/
    Shrubs/
    GroundCover/
  Architecture/
  Props/
  Materials/
  Textures/Source_ReadOnly/
  Textures/Generated/
  Blender/
  Unreal/
  QA/
  Licenses_Attribution/
  Exports/
```
Use stable IDs such as TREE-IND-NEEM-001 and MAP-REGION-001. Do not rename or overwrite user files. Add new generated assets in new folders and version checkpoints.

## 17. Delivery report
Report separately:
1. Reference sources inspected and their licenses.
2. Map analysis: observed facts, inferred features and design changes.
3. Geographic accuracy level and measurement assumptions.
4. Terrain, road, water, building and biome systems actually created.
5. Tree library count, unique species count, variant count and files actually present.
6. Texture maps and resolutions actually created/imported.
7. Blender and UE5 project files and tested engine versions.
8. Performance measurements and target hardware.
9. Known gaps, approximations and next steps.

A written species list is not a 100-tree asset library. A foliage scatter setup is not proof that 100 unique tree meshes exist. A map screenshot is not a playable level. Be exact about what was created, imported, rendered and tested.

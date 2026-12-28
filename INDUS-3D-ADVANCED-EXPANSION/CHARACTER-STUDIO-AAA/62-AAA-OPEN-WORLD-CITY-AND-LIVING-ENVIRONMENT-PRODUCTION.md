# Manual 62 — AAA Open-World City and Living Environment Production

## Mission
Build a believable, navigable, visually rich city rather than a few buildings on a road. The city must have coherent urban planning, architecture, street-level life, terrain, roads, vegetation, traffic/crowd logic where supported, weather, lighting, soundscape and a tested performance budget. Create original places; use games and real cities as quality/research references, not as maps or assets to copy.

## 1. Define the city before generating it
- Choose a fictional or researched regional identity, climate, era, density, economic character, city age, transport patterns and target platform.
- Create a city bible: district list, street hierarchy, block sizes, landmarks, skyline, architecture families, material palette, vegetation, weather, time-of-day plan, traffic logic and player/camera routes.
- Build a top-down master plan with districts, arterial roads, local streets, pedestrian zones, parks, water, transit, industrial/commercial/residential zones and service access.
- Use a believable hierarchy: city → district → block → parcel → building → floor/facade → street prop.
- Establish human and vehicle scale before detailing. Check road widths, lane count, curb heights, sidewalk widths, door heights, floor-to-floor heights and streetlight spacing.

## 2. Road and mobility network
- Design connected road graphs with intersections, turn radii, lane widths, medians, junction control, sidewalks, crossings, service access, drainage and parking.
- Model road profiles and transitions: asphalt, concrete, paving, lane markings, manholes, patches, cracks, expansion joints, curbs, ramps, tactile surfaces where appropriate and realistic wear.
- Ensure roads connect continuously and respect terrain, bridges, tunnels, retaining walls and building access. No floating roads, abrupt ends or intersections with impossible geometry.
- Add believable traffic signals, signs, streetlights, barriers, bus stops, cycle parking and transit infrastructure based on the city's identity.
- If traffic simulation exists, validate routes, right-of-way, turning, spacing, braking and collision avoidance. If not, use authored traffic dressing and label simulation NOT TESTED.

## 3. Architecture system and non-repetition
- Create district-specific building families with consistent construction language but varied silhouettes, heights, setbacks, rooflines, facade depth, entrances and material aging.
- Use modular kits with controlled variation in width, height, bay rhythm, balconies, windows, storefronts, roof equipment, fire escapes, awnings and service details.
- Procedural grammar must respect building logic: floor alignment, structural bays, window spacing, entrances, roof drainage, stairs, accessible routes and believable structural support.
- Avoid one repeated building mesh with colour changes. Variation must include silhouette, proportions, module combinations, material, age, signage and function.
- Add street-level detail: storefronts, shutters, doors, window reveals, AC units, cables, meters, drains, bins, planters, bollards, benches, utility cabinets and service alleys.
- Design landmarks and skyline layers so the city has memorable identity, not generic repeated towers.

## 4. Grounding, materials and urban wear
- Every building must meet terrain and sidewalk correctly. Verify foundations, steps, ramps, retaining walls, basement openings and drainage.
- Use physically plausible asphalt, concrete, stone, brick, plaster, glass, painted metal, timber and roof materials with correct scale and roughness.
- Apply wear according to exposure and use: rain streaks under ledges, dust accumulation, foot traffic, tyre marks, repaired patches, faded paint and material transitions.
- Avoid random grunge overlays, mirrored wet roads, excessive decals, tiled textures and identical dirt on every building.
- Use decals and trim sheets strategically while keeping hero close-ups unique.

## 5. Vegetation and ecology
- Select species by region, climate, soil, water and street function. Separate street trees, parks, private gardens, weeds, riparian plants and distant vegetation.
- Create species-aware silhouette, trunk taper, branch structure, leaf/frond type, canopy gaps, root flare and seasonal appearance.
- Place trees according to soil volume, overhead cables, sightlines, sidewalk width and maintenance logic. Avoid roots through buildings and branches blocking all roads.
- Use LODs, instancing and density masks. Check foliage overdraw, shadow cost, wind consistency and silhouette at gameplay distance.
- Parks need layered planting, paths, benches, water/drainage and human-scale circulation—not a carpet of identical trees.

## 6. City life and environmental storytelling
- Populate with original, context-appropriate street props and signs. Give each district a readable purpose and lived-in history.
- Use storefront contents, loading areas, delivery zones, utility work, construction, public transport stops, waste collection and maintenance details to tell a coherent story.
- Crowd and pedestrian systems must respect sidewalks, crossings, entrances and obstacles. If no crowd simulation exists, use staged population assets with believable placement and mark dynamic behavior NOT TESTED.
- Create sound zones for traffic, distant city rumble, footsteps, public spaces, wind, rain, water and interior/exterior transitions. Audio must be tested by playback when available.
- Keep signage original or appropriately licensed; avoid copying real brand identity or another game's recognizable map/landmarks.

## 7. Lighting, weather and atmosphere
- Build lighting for actual time and weather: sun/sky direction, sky contribution, practical lights, windows, signage, vehicle lights, wet/dry surfaces and shadow softness.
- Use fog, haze, rain, clouds and reflections with physically coherent scale and density. Weather must affect surfaces and lighting, not merely add particles.
- Ensure night scenes have readable dark values and motivated light sources; avoid uniform emissive brightness everywhere.
- Test daylight, overcast, golden hour, night and wet-weather views as required by the brief.
- Check exposure, reflection stability, shadow artifacts, volumetric noise, flicker and temporal consistency.

## 8. Toolchain and procedural generation
- Choose the pipeline after a real tool audit. Candidate tools include GIS/GDAL/QGIS for spatial data; Houdini or procedural scripts for road/building generation; Blender/Maya/3ds Max for authored assets; Substance or alternatives for PBR; SpeedTree or verified vegetation tools; Unreal/Unity/Godot for world streaming, lighting and interaction; compositing and audio tools for finishing.
- These are candidates, not claims of availability. Use only tools verified as installed/connected and controllable. Do not force Blender to perform every domain if a suitable specialist tool is available.
- Separate data generation from visual assembly. Keep road graphs, parcels, building metadata, vegetation masks and traffic routes editable.
- Use seeds and versioned inputs for reproducibility. Preserve source data and generated outputs.
- For large worlds, partition by districts/tiles and use instancing, streaming, HLODs/LODs, occlusion and distance-based detail where supported.

## 9. Gameplay scale and performance validation
- Define target platform early: high-end PC/console, mid-range PC or mobile. Do not use one budget for all.
- Measure frame time, draw calls, memory, texture streaming, shader complexity, foliage overdraw, shadow cost, physics and streaming hitches in the target runtime.
- Use collision proxies and navigation data distinct from visual meshes. Validate walkable surfaces, vehicle clearance, ramps, stairs, doors, intersections and streaming boundaries.
- Profile representative dense district, open road, interior, night lighting and weather scenes.
- Keep high-detail source assets while creating platform-specific LODs and simplified collision.

## 10. Visual QA and acceptance
- Produce a top-down plan, district overview, street-level wide/medium/close contact sheets, architecture breakdown, road network checks, vegetation/ecology views, day/night/weather comparisons and performance report.
- Inspect player-height views, vehicle-height views, aerial views and landmark approaches. Aerial beauty renders cannot prove street-level quality.
- Defect list must include floating assets, broken intersections, repeated facades, scale errors, texture tiling, empty streets, incoherent districts, poor skyline, misplaced vegetation, lighting artifacts and performance failures.
- Re-render changed views and reinspect. PASS only when layout, architecture, streets, vegetation, lighting, visual QA and target performance gates required by the brief have evidence. Otherwise WIP/FAIL/NOT TESTED.

## 11. Originality and benchmark rule
Use public game footage, developer breakdowns and real-world city references to understand broad quality goals and production techniques. Do not rip maps, extract assets, trace layouts or recreate a recognizable copyrighted city. Build a new city with its own street graph, landmarks, building language and environmental storytelling.


## 12. Anti-placeholder city rule — mandatory

A city is not complete because the skyline is filled with boxes. The following are placeholder/background treatments, not finished architecture:
- backdrop-only buildings with no meaningful geometry beyond a silhouette;
- cubes or rectangular prisms with a flat/emissive window texture standing in for a building;
- one base building mesh repeated or instanced across most of the city with only colour changes;
- low-poly night-city blocks used as a substitute for designed architecture;
- flat facade cards or texture-only windows on hero or street-visible buildings.

These techniques are allowed only for genuinely distant background layers, low-cost HLOD/impostor representations, or when the user explicitly requests a stylized low-poly night city. Never use them for foreground, player-reachable, hero, landmark or medium-distance buildings.

### Required three-tier architecture

1. **Hero / landmark buildings:** individually designed silhouette and massing, readable floor structure, real facade depth, modeled or properly layered openings, roofline and rooftop equipment, entrances, structural logic, unique materials, and close-up detail.
2. **Street-visible district buildings:** varied modular construction with real depth and controlled combinations. Vary width, height, floor count, setbacks, roof shapes, balcony/storefront/entrance patterns, window recesses, materials, age and use. Reuse components, not an entire identical building.
3. **Distant skyline:** may use simplified meshes, HLODs or impostors, but must have varied silhouettes, heights, roof profiles and district-specific density. Do not use a uniform row of identical rectangles.

### Mandatory facade and geometry checks

For every foreground and street-visible building, verify:
- window and door openings have depth or a convincing layered construction, not merely a glowing rectangle;
- floors, columns/bays, lintels, sills, balconies, parapets, roofs and ground contact make architectural sense;
- facade material scale and roughness are believable and not one flat colour;
- entrances, sidewalks and street props align to human scale;
- at least several distinct building families exist for a city with multiple districts;
- repeated modules are deliberately recombined and not visibly stamped in a grid.

Use emissive windows selectively as interior lighting, not as a replacement for windows, frames, glass, walls or facade geometry. Night scenes still require readable material response, motivated practical lighting, varied interior illumination and shadow depth.

### Required proof before city approval

Create a building-family contact sheet showing close, medium and street-level views; a district overview; and a repetition audit. Record counts for unique building silhouettes/families and repeated whole-building instances. Inspect the same street from more than one camera position. If the result reads as box blocks, repeated cubes or a low-poly placeholder outside the allowed distant layer, mark FAIL/WIP and redesign before delivery.

Procedural generation and instancing are allowed for efficiency only when they produce controlled architectural variation. A shared base mesh may be used for a component kit, not as the only building design. The user's explicit style request overrides this rule only for the requested stylized treatment.

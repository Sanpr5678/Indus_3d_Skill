# 39 — Indian and International Environment Scene Library

## Mission
When a user asks for a scene, environment, map, level or cinematic location, do not default to a generic fantasy landscape or a single Japanese-garden example. Detect the requested region and style, then select an appropriate Indian, international or hybrid reference direction. Build culturally and geographically coherent environments with multiple meshes, suitable materials, vegetation, lighting, sound and scene composition.

This manual is a scene-design library and production workflow. It does not claim that finished scene assets exist until the project files and renders have actually been created and checked.

## 1. Automatic scene classification
Classify the brief before modeling:
- Region: India, another named country/region, fictional world, or hybrid.
- Environment: rural, urban, historical, contemporary, natural, industrial, coastal, mountain, desert, forest, interior or stylized.
- Era: ancient/historical, present-day, near-future or fantasy.
- Climate/biome: tropical, monsoon, arid, alpine, temperate, coastal, subtropical or locally appropriate.
- Use: game level, open world, film shot, architectural visualization, background plate or reusable asset kit.
- Reference confidence: directly observed, researched, inferred or artistic invention.

Never mix unrelated regional elements randomly. If the brief is underspecified, offer a small set of regionally coherent directions or ask one concise question.

## 2. Indian scene families
Use these as starting points and adapt to the named state, region, era and reference material.

### A. Rural and village environments
- Bengal riverside village: ponds, narrow lanes, brick/plaster homes, courtyards, bamboo, banana plants, palms, paddy fields and monsoon drainage.
- Rajasthan village: arid ground, locally appropriate stone/mud architecture, courtyards, shaded streets and drought-adapted vegetation.
- Himalayan village: sloped roofs, stone/wood construction, terraced land, mountain paths and alpine vegetation.
- Kerala backwater settlement: canals, coconut palms, laterite/wood details, boats and humid tropical planting.
- Punjab/Haryana agricultural village: fields, irrigation channels, farm compounds, trees and region-appropriate road layouts.
- Central Indian forest-edge settlement: dry deciduous vegetation, earth/stone paths, village edges and seasonal watercourses.

### B. Historic and architectural environments
- Rajasthan fort and palace courtyards: layered defensive walls, gates, courtyards, balconies, jharokha-inspired forms and stone surfaces.
- Mughal-era garden/courtyard: axial planning, water channels, terraces, planted quadrants and historically researched architectural details.
- Bengal heritage streets: courtyard houses, old market lanes, verandas, shutters and weathered masonry.
- South Indian temple-town street: regionally researched gopuram silhouettes, mandapam spaces, stone paving, shops and surrounding urban fabric.
- Stepwell environment: repeated stair geometry, water level, stone modules, shafts and controlled light.
- Colonial-era urban streetscape: period-appropriate facades, verandas, street furniture and researched signage.

Treat living religious and cultural sites respectfully. Do not invent specific historical claims; label fictional composites as fictional.

### C. Indian natural environments
- Western Ghats rainforest and waterfall.
- Sundarbans-inspired mangrove tidal channels.
- Thar desert dunes and sparse scrub.
- Himalayan valley, pine forest and glacial river.
- Konkan coastline, cliffs and fishing settlement.
- Assam/Brahmaputra floodplain and wetland.
- Deccan plateau, basalt formations and dry deciduous woodland.
- Bengal monsoon wetlands, ponds and paddy fields.

### D. Indian contemporary environments
- Dense metropolitan street with layered traffic infrastructure and mixed building heights.
- Modern business district with glass/concrete towers and public plazas.
- Railway station or transport hub with platform circulation and signage.
- Contemporary residential block, market street, campus or industrial estate.
- Modern Indian highway interchange with service roads, barriers, signage and landscape buffers.

## 3. International scene families
Select the named country or region when provided; these are broad design families, not substitutes for specific research.

### A. East Asia
- Japanese garden: pond, bridge, stone lanterns, pavilion, carefully composed rocks, moss, maples and seasonal foliage.
- Japanese traditional street: timber facades, narrow lanes, shopfronts and researched period details.
- Chinese classical garden: layered pavilions, framed views, rock compositions, water and curved paths.
- Korean hanok village: courtyard houses, timber structure, tiled roofs and sloped terrain.
- Modern East Asian city: dense vertical streetscape, transit, signage systems and layered lighting.

### B. Europe
- Mediterranean coastal town: plaster/stone buildings, narrow streets, terraces and dry-climate planting.
- Alpine village: timber/stone buildings, steep roofs, mountain terrain and conifer vegetation.
- Northern European harbor: waterfront warehouses, docks, brick/stone facades and cool maritime light.
- Historic European old town: researched street widths, squares, masonry, rooflines and public-space details.
- Modern European city district: mixed-use blocks, transit, pedestrian areas and contemporary materials.

### C. Middle East and North Africa
- Desert oasis settlement: water source, date palms, shaded courtyards and arid terrain.
- North African medina-inspired streets: dense passages, courtyards, plaster/masonry and researched regional details.
- Contemporary Gulf city: modern towers, road infrastructure, public realm and desert-edge landscape.
- Ancient-site-inspired environment: create a clearly fictional or researched reconstruction; distinguish evidence from artistic additions.

### D. Africa
- East African savanna: grassland, acacia-like silhouettes where regionally suitable, seasonal water and distant ridges.
- West African town street: region-specific architecture, shade, market spaces and climate-aware materials.
- Southern African coastal or dryland environment: locally appropriate vegetation, geology and settlement patterns.

### E. Americas and Oceania
- Pacific Northwest forest: temperate rainforest, conifers, moss, streams and wet surfaces.
- Southwestern US desert: mesas, rock strata, dry washes and sparse scrub.
- Tropical Central/South American rainforest: layered canopy, understory, humidity and waterways.
- Andean mountain settlement: steep terrain, terracing and regionally researched construction.
- Australian outback: red earth, distinctive rock formations, sparse vegetation and strong sun.
- New Zealand alpine/coastal environment: mountain relief, temperate vegetation and dramatic coastline.

## 4. Required multi-mesh asset breakdown
For each scene, create a scene graph before modeling. Split assets into logical independently editable meshes:
- Terrain, cliffs, road/path surfaces and water.
- Buildings: foundations, walls, roofs, doors, windows, frames and trim.
- Vegetation: trunks, branches, foliage clusters, roots and ground cover.
- Props: benches, fences, lamps, signs, market objects, boats and street furniture.
- Surface layers: decals, puddles, moss, dirt, leaves and material variation.
- Lighting and atmosphere elements where supported.

Use linked duplicates/instances for repeated assets, unique meshes for meaningful variation, and controlled triangle topology for runtime. Avoid turning the whole environment into one uneditable mesh.

## 5. Region-aware materials, vegetation and sound
Research local material appearance and weathering: stone type, brick, timber, plaster, roof materials, soil, road surfaces and water coloration. Select vegetation by biome, climate and season rather than generic random trees. Build species/shape variants and verify scale.

Plan ambience by environment: birds, insects, wind, rain, flowing water, market/city activity, distant transport, footsteps and interior reverberation. Use appropriate licensed or original audio sources; distinguish planned sound cues from actual audio files.

## 6. Lighting and camera direction
Match light to location, weather and story: monsoon overcast, humid haze, dry hard sunlight, alpine clear light, coastal fog, dense forest canopy or urban night illumination. Set exposure, shadow softness, reflection behavior, fog and color management coherently. Create wide establishing, medium navigation and close detail cameras where the deliverable needs them.

## 7. Reference and authenticity workflow
Use multiple independent references for architecture, terrain, vegetation, street furniture and materials. Prefer licensed/open sources and official or reputable cultural/heritage references. Do not scrape proprietary map imagery or reproduce restricted assets. Record source, location, date/era, confidence and what was artistically changed. Do not present a fictional composite as an exact real location.

## 8. Blender and Unreal Engine 5 workflow
Use Blender for modular modeling, UVs, materials, geometry nodes, vegetation variation and scene organization. Use UE5 when available for level assembly, foliage/PCG, landscape, lighting, water, atmosphere, audio and performance profiling. Choose additional tools only when relevant and actually available. Preserve source files and keep reusable asset libraries separate from scene instances.

## 9. QA and delivery
Check regional coherence, scale, composition, mesh hierarchy, triangle counts, UVs, material response, normals, collision, foliage density, navigation, lighting, audio coverage and target-platform performance. Deliver a scene breakdown, actual tool-use report, asset counts, unresolved gaps and preview renders only when generated and verified.

## 10. Prompt behavior
If the user says “make an Indian scene”, do not return a Japanese garden by default. Ask or infer a regionally coherent Indian environment and state the chosen direction. If the user says “international scene”, identify a clear country/region and style rather than blending random global motifs. If the user requests both, create separate scene variants or a clearly designed comparison. Preserve all existing project files.



## 11. Hard Indian environment acceptance gate — Manual 50
For Indian environments, also apply Manual 50. Identify a specific region/state, climate, settlement type and era; do not use a generic pan-India preset. Build a site/street circulation plan, multiple non-identical building archetypes, region-appropriate vegetation, believable ground/road/sidewalk materials, utility infrastructure, background depth and motivated lighting. Require reference boards and wide, player-height and detail-camera reviews. A flat plane with a few generic buildings/trees, repeated facades or unrelated decorative props is WIP, not a completed Indian environment.

For regional plant selection, read Manual 19 and verify species/biome suitability. Keep sourced observations distinct from artistic invention.


## 12. Required Indian settlement and Japanese garden recovery — Manual 54
Execute Manual 54 Work Packages D and E as actual Blender scene builds. For India, select one named region and build separate village and city studies from multiple non-identical regional building types, roads, utility infrastructure, local vegetation and street dressing. Candidate asset leads include https://mint.gg/free-3d-models/indian-village-house, https://mint.gg/free-3d-models/indian-village-scene and https://mint.gg/free-3d-indian-models; inspect the actual files and licences, and do not mistake a small diorama for a complete realistic settlement.

For the Japanese garden, use a reference-led layout with pond/stream, bridge, stepping stones, stone lanterns, varied trees, moss, gravel, shrubs and layered ground. Candidate leads include https://mint.gg/free-3d-models/japanese-zen-garden, https://mint.gg/free-3d-models/japanese-maple-tree and https://grab3d.com/kits/cozy-japanese-garden/. Poly Haven states its assets are CC0 at https://polyhaven.com/license. Verify each individual asset and ensure the final scene is more complete than a small stylized prop kit. Both environments require wide, eye-level and detail renders plus a saved editable .blend.

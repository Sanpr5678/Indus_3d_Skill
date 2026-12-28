# Manual 63 — AAA Mountains, Jungles, Seas, Boats and Ships

## Mission
Create complete, believable natural worlds and watercraft scenes: mountain ranges, cliffs, alpine valleys, tropical jungles, dense forests, coastlines, open sea, islands, harbours, rivers and lakes, plus original boats and ships. These must be navigable, coherent environments—not a mountain backdrop, a flat blue plane and a few repeated trees.

This manual is additive to Manuals 18, 19, 35, 39, 44 and 58. Use the specialist tools actually available; do not force Blender to do every stage.

## 1. World brief and geographic logic
Before building, define:
- Region/biome, climate, elevation, season, time of day, weather, wind and visibility.
- World scale, playable/cinematic area, player and vessel routes, shoreline access and camera coverage.
- Geological history and landform language: folded ranges, volcanic forms, glacial valleys, eroded cliffs, river-cut gorges, coastal stacks or island chains as appropriate.
- Vegetation zones by elevation, moisture, soil, exposure and species.
- Water type: river, lake, estuary, lagoon, shallow coast, open ocean or underwater zone.
- Target platform, streaming distance, frame-time and memory budgets.

Keep geography coherent. Snowline, treeline, vegetation, rock type, water colour, waves and weather should agree with the selected environment.

## 2. Mountain and alpine production
### Landforms
- Build primary range silhouettes first: ridgelines, peaks, saddles, valleys, plateaus and major cliff faces.
- Add secondary forms: gullies, talus fans, ridges, scree slopes, terraces, glacial cirques, moraines, river cuts and rock shelves.
- Add tertiary detail only where visible: fractures, strata, erosion channels, loose stones, soil pockets, snow crust and vegetation patches.
- Use slope, height, aspect, drainage and geology masks for material and vegetation distribution.
- Avoid noisy displacement that makes every slope look melted or uniformly craggy.

### Scale and traversal
- Maintain believable slope transitions, switchbacks, passes, ledges, paths, bridges and access routes.
- Check player collision, climbable surfaces, fall-safe barriers where required by game design, and distant silhouettes.
- Do not place vegetation on impossible slopes or rocks through paths.
- Create near/mid/far mountain representations and HLOD/streaming layers when supported.

### Snow, ice and weather
- Snow accumulation follows elevation, aspect, wind exposure, shelter and temperature logic.
- Distinguish fresh snow, compacted snow, ice, slush, exposed rock and wind-scoured surfaces.
- Add avalanche-like snow movement only as a visual/environment simulation when specifically needed; do not present untested particles as a physical solver.
- Validate snow shadows, sparkle, specular response, foot/vehicle contact and material transitions.

## 3. Forest and jungle world-building
### Layered vertical ecology
Build distinct layers instead of one repeated tree scatter:
1. Emergent canopy / tallest trees.
2. Main canopy with species-specific crown forms.
3. Understory trees and large shrubs.
4. Shrub, fern, palm, bamboo, vine and sapling layer.
5. Forest floor: leaf litter, roots, fallen branches, logs, fungi, stones, mud and exposed soil.
6. Canopy gaps, clearings, streams, wet depressions and human/animal paths where appropriate.

### Species and distribution
- Select vegetation by region, climate, soil, elevation, water availability and canopy conditions.
- Use Manual 19's species recognition and branching rules. Do not reuse a single generic tree mesh for an entire jungle.
- Vary tree age, crown height, trunk shape, branch architecture, leaf type, bark, damage and seasonal state.
- Use clustered growth, competition, light gaps, slope masks, moisture masks and exclusion zones.
- Add lianas, aerial roots, buttress roots, epiphytes, moss, ferns and broadleaf understory only where the biome supports them.
- Avoid paper-like leaf cards in close-up hero views; choose groom/mesh/card approaches based on distance and platform.

### Jungle depth and visibility
- Create layered sightlines with foreground leaves, midground trunks and distant canopy silhouettes.
- Use controlled density and authored clearings so gameplay navigation and landmarks remain readable.
- Avoid uniform green fog. Use atmospheric depth, colour variation, canopy shadow patterns and motivated sun shafts.
- Wind should vary by height and plant flexibility; do not animate every tree identically.

## 4. Sea, coast and underwater environments
### Surface and water body
- Choose a wave model appropriate to the scale: sheltered bay, harbour chop, river current, lake swell or open-ocean swell.
- Combine long swell, mid-scale waves, wind-driven chop and fine surface ripples only where appropriate.
- Keep wave direction, wind direction, current and shoreline exposure coherent.
- Use depth-aware colour, turbidity, roughness, reflection, refraction, foam and underwater absorption.
- Shorelines need transitions among dry sand/rock, wet sand, shallow water, breaking surf and deeper water.
- Foam must follow breaking waves, obstacles and shore contact; avoid a uniform white ring around the entire coast.
- Create underwater visibility and colour by depth, suspended material and light; do not simply tint the whole scene blue.

### Coast and seabed
- Build beaches, tidal flats, cliffs, reefs, rocky shelves, estuaries, mangroves or dunes according to the location.
- Use erosion, sediment deposits, tide pools, wet rock, seaweed and shoreline debris with geographic logic.
- Underwater scenes need depth falloff, seabed variation, rock/coral/vegetation silhouettes and appropriate suspended particles.
- Coral and marine life should be original or appropriately licensed and placed in plausible habitats.

### Weather and atmosphere
- Sea fog, spray, rain squalls, cloud shadows, haze, sun glitter and sunset colour must respond to wind, humidity and lighting.
- Test calm, breezy, rough and stormy visual states as required by the brief.
- Keep storms readable and coherent; do not add extreme effects merely to make a scene look dramatic.

## 5. Original boat and ship art pipeline
Create original watercraft appropriate to the brief: small fishing boat, river craft, sailboat, ferry, workboat, research vessel, cargo vessel or fictional ship. This section covers visual asset creation and game presentation, not weapon systems.

### Design and scale
- Define vessel role, environment, era, material language, scale, crew/passenger capacity as visual context, camera distance and target platform.
- Create side, front, rear, top and three-quarter design views before detailed modeling.
- Establish hull length/beam/draft proportions, bow/stern shape, deck plan, superstructure height and major silhouette.
- Make the vessel's visual design coherent; do not assemble unrelated generic shapes.

### Hull and construction
- Model a continuous hull with believable bow entry, stern transition, keel/underbody, transom and deck edge.
- Add hull thickness, rub rails, fenders, seams, plating/strakes, windows, doors, deck fittings and material transitions where visible.
- Use appropriate construction language for wood, fiberglass, steel or other selected material.
- Validate waterline and draft against the vessel's mass/scale; avoid floating above or sinking into the water.
- Create clean UVs, texel density, normal flow and LODs.

### Deck and superstructure
- Design a coherent deck layout with walkable circulation, railings, stairs, hatches, windows, doors, cabins, seating, lights, vents and safe visual access.
- Keep proportions consistent with human scale. Interior windows should reveal believable spaces where the camera can see inside.
- Add ropes, rigging, masts, sails, antennas, cranes or other visible structures only when appropriate to the vessel type.
- Validate attachment points and avoid floating or intersecting lines/ropes.
- Build original markings and signage; do not copy a real operator's branding.

### Buoyancy, movement and wake
- Use the target engine's verified buoyancy/physics system when available; otherwise create a clearly labelled visual approximation.
- Validate centre of mass, waterline, roll, pitch, yaw response and stability under the chosen simulation.
- Boat movement should produce a wake related to hull shape, speed and turn direction; the wake should trail and dissipate rather than remain attached as a static stripe.
- Add bow wave, stern wake, side wash, prop wash visuals and spray only where the chosen vessel motion warrants them.
- Test stationary floating, forward movement, turning, acceleration/deceleration and changing wave conditions.
- Avoid identical looping wave particles pasted to every vessel.

## 6. Soundscape and scene audio
- Build a separate soundscape plan for forest/jungle, mountains, shore, open sea, underwater, harbour and vessel interiors.
- Use layered ambience, localized emitters, distance, occlusion and weather states. Use the dedicated audio manual for event naming, loop QA, mix and voice casting.
- Do not substitute a generic conversational TTS voice for environmental sound effects or character voice casting.
- Verify all actual audio files and event triggers by playback in the target runtime when available.

## 7. Multi-tool production and automatic routing
Audit the real environment before selection. Candidate categories include:
- Terrain/GIS: GIS/elevation tools, heightfield generators and procedural terrain systems.
- Procedural environments: Houdini, Geometry Nodes, engine PCG or verified alternatives.
- Vegetation: species-aware tree tools, procedural branching, foliage instancing and verified vegetation authoring tools.
- Water: engine water systems, fluid solvers, shallow-water approaches, wave tools and shader workflows.
- Vessel modeling: CAD for dimensionally constrained components; DCC tools for hull surfacing, deck details, UVs and materials.
- Rendering/assembly: Unreal, Unity, Godot or offline renderers based on availability and target.
- Audio: audio middleware, native engine audio, DAW/editing tools and licensed/original sound sources.

These are candidate categories, not claims that a tool is installed. Select only tools verified as available, compatible and controllable. Do not install or download anything without required approval.

## 8. Performance and LOD
- Partition large terrain/worlds into streamable tiles or cells when supported.
- Use HLOD for distant mountains, forest masses, coastlines and settlements.
- Use instancing, culling, impostors and density falloff for vegetation.
- Keep hero assets detailed near camera and use simplified distant representations.
- Profile foliage overdraw, shadow cost, water translucency/refraction, volumetrics, particles, texture streaming and physics.
- Validate on the actual target platform. A cinematic render does not prove an open-world level is performant.

## 9. Visual QA and delivery
Produce:
- Top-down world layout and biome/elevation map.
- Mountain silhouette and terrain material views.
- Forest/jungle canopy, understory and forest-floor views.
- Coastline, water surface, underwater and weather views.
- Boat/ship front, side, rear, top, three-quarter, deck and hull close-ups.
- Floating/wake/movement test clips where implemented.
- Day/night/weather comparison contact sheets.
- Target-platform performance report and defect log.

Inspect for repeated trees, incorrect species, empty forest floors, noisy terrain, flat ocean, uniform foam, floating boats, broken waterlines, poor wakes, scale errors, missing deck logic, blurry textures and performance spikes. Fix, rerender and reinspect. Mark untested features NOT TESTED.

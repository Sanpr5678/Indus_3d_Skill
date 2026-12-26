# Manual 33 — Texture Fidelity, Water Physics, Detailed Modeling, Soundscapes and Interaction Logic

## Mission
Make every asset and scene feel complete at close range and during interaction. Automatically detect when the task needs high-fidelity textures, physically credible water, detailed props/characters, procedural hair, headwear, environmental audio or interactive logic. The user should describe the desired result; the assistant must identify the technical requirements, choose supported tools and validate the result.

This manual is additive. Preserve all original texture packs, reference images, source meshes, audio, project files and prior manuals. Never delete or replace a supplied texture image merely because a smaller preview or compressed runtime copy is needed.

## 1. Non-destructive texture preservation and sharpness
### Source-of-truth policy
- Treat supplied texture-pack images as immutable source assets. Keep the exact originals in a clearly named source/archive folder and record filenames, dimensions, bit depth, color space, format and checksums where practical.
- Never delete, resize-overwrite, recompress-overwrite, rename or silently substitute original images. Create derivatives in a separate generated/working folder with explicit suffixes and a manifest linking each derivative to its source.
- If an image appears blurred in a small preview, inspect the original file at native resolution before concluding that the source is low quality. A thumbnail is not evidence of source quality.
- If the user zooms in and sees blur, diagnose the whole chain: source resolution, UV coverage, texel density, texture filtering, mip selection, streaming pool, compression, anisotropy, screen-space sampling and display scaling. Do not simply upscale a blurry image and call it restored.
- Keep a texture manifest: asset/material name, source file, dimensions, color space, channel packing, UV set, intended platform, generated derivatives and validation status.

### Resolution and texel-density planning
- Choose resolution from camera distance, projected screen size, asset importance and platform memory budget—not a universal “4K for everything” rule.
- Hero/close-up assets may need larger texture sets or UDIMs for offline rendering; real-time assets should use platform-appropriate texture sizes, atlases or virtual texturing where supported.
- Measure texel density consistently across connected surfaces. Avoid tiny UV islands for visible details and avoid wasting large texture areas on hidden surfaces.
- For tiled materials, use seamless tiling and controlled variation; for unique assets, allocate UV space by visual importance. Avoid visible seams at normal camera distances.
- Use separate maps only where useful: base color, roughness, metallic, normal, height/displacement, ambient occlusion, opacity, emissive and subsurface data. Pack channels only when the target shader expects the same packing convention.
- Respect color spaces: base color/emission color textures are generally sRGB; normal, roughness, metallic, masks and other data maps are generally non-color/linear. Verify the engine's import settings.

### Filtering, mipmaps and streaming diagnosis
- Use mipmaps for real-time textures to reduce shimmer and aliasing at distance; inspect mip bias and streaming behavior so close-up surfaces do not select an unnecessarily small mip.
- Use anisotropic filtering for oblique surfaces such as roads, floors and long walls where supported.
- Inspect texture compression artifacts, blockiness, normal-map compression and alpha-edge halos. Choose compression by map type and platform; do not apply one compression preset to every map.
- In Unreal Engine, inspect texture group, maximum texture size, LOD bias, mip generation, streaming settings, virtual-texture settings and texture pool warnings according to the installed UE version.
- In Blender, inspect image source size, UV scale, shader image interpolation, render resolution, texture filtering and color management. Confirm the render is not only showing a reduced proxy.
- Test at native output resolution and at a close-up crop. Save a texture QA sheet showing source, derivative, UV layout and close-up result.

### Texture enhancement
- Prefer re-authoring missing detail with physically plausible material layers, decals, geometry or displacement instead of aggressive AI upscaling.
- Use high-quality source scans or licensed material libraries when available; record provenance and license.
- For close-ups, use micro-normal/roughness breakup carefully. Fine detail must match surface scale and lighting; noisy maps are not a substitute for material design.
- Validate texture sharpness under neutral lighting and final lighting. A strong denoiser, depth of field, motion blur or low render resolution can make a correct texture look soft.

## 2. Water physics and water appearance
First classify the water: still pool, pond, lake, river, ocean, waterfall, rain puddle, flowing stream, stylized water, underwater volume or a gameplay water body. Select the simplest simulation that satisfies the shot and interaction requirements.

### Physical behavior to represent
- Surface motion: wind-driven waves, ripples, wakes, wave interference and shoreline response.
- Object interaction: buoyancy, floating, sinking, displacement, splash, wake, bobbing and damping, with behavior appropriate to object mass and shape.
- Flow: direction, speed, turbulence, obstacles, channels, waterfalls and changing depth where the chosen solver supports them.
- Surface response: reflections, refraction, Fresnel response, absorption/tint by depth, roughness variation, foam, shoreline wetness and caustics where appropriate.
- Secondary effects: droplets, spray, bubbles, foam patches, wet footprints, drips and water trails.
- Environmental coupling: rain impacts, wind, moving boats/objects, footsteps in shallow water and water reacting to nearby movement.

### Blender workflow
- Use Blender's supported fluid/liquid simulation workflow for shots that need actual simulated volume and splashes; check the installed version and solver settings before use.
- Use procedural waves, displacement and Geometry Nodes for controllable art-directed surfaces when full simulation is unnecessary.
- Keep simulation domain, resolution, cache location, frame range and collision objects explicit. Cache to a project-owned folder; do not overwrite existing caches without permission.
- Verify collision geometry, scale, normals, time step, domain bounds and cache completion. A visually animated shader is not a fluid simulation; label it accurately.
- Build separate material controls for shallow/deep color, roughness, normal/wave scale, foam threshold, opacity/refraction and shoreline blending.

### Unreal Engine 5 workflow
- Check the installed UE version and available water plugins/features before relying on Water Body, Water Waves, buoyancy, Niagara or Chaos interactions.
- Use Water Body Ocean/Lake/River and supported wave systems for large-scale real-time water when available; use custom materials or Niagara for localized effects as needed.
- Use buoyancy/physics integration only after verifying collision setup, water query support, mass, damping and target-platform performance.
- Trigger splashes and ripples from actual gameplay events (overlap, impact, velocity, depth or footstep surface type), not arbitrary timers alone.
- Keep high-cost fluid simulation for shots or gameplay moments that justify it; use scalable approximations for distant water.

### Water QA
Test stillness, low/high wind, moving object, shallow/deep transition, shoreline, camera close-up, reflections, collision, frame-rate stability and packaged build. Record whether behavior is simulated, engine-driven, shader-driven or a visual approximation. Never describe shader-only waves as physically simulated buoyancy.

## 3. Object modeling and small-detail quality
- Identify the object category, reference, real-world scale, manufacturing logic, material and expected camera distance before modeling.
- Build primary silhouette first, then secondary structure, then tertiary details. Do not add random bevels, screws or panel lines without a design reason.
- Use correct dimensions, pivots, thickness, seams, edge radii, fasteners, joints, handles, hinges, labels and assembly boundaries when visible.
- Use bevels and weighted normals intentionally; apply transforms and check smoothing, hard edges, face orientation, non-manifold geometry and shading artifacts.
- Model close-up hero objects with real geometry for silhouette-changing features; use normal/height maps or decals for details that do not need parallax or silhouette.
- For repeated parts, use instances/procedural systems and preserve editable source objects. Avoid destructive joining until a delivery copy is made.
- Create clean UVs, appropriate texel density, material IDs, collision meshes and LODs for real-time delivery.
- Use reference comparison and a close-up QA camera. Review front, side, back, top and three-quarter views as relevant.
- Never claim an object is detailed because it has a high polygon count; proportion, edge quality, topology, materials and reference fidelity matter more.

## 4. Hair and fur production
Classify hair as groom strands, curves, cards, shells, sculpted clumps or a hybrid based on shot distance and target platform.
- Design hairline, parting, scalp coverage, silhouette, clump hierarchy, strand direction, flyaways and volume before fine strands.
- Use a few large clumps to establish hairstyle, medium clumps for flow and fine strands only as controlled accents. Avoid uniform spaghetti strands or a helmet-like mass.
- Match strand direction to growth and gravity; create believable roots, overlap, taper, breakup and asymmetry.
- Use curve/groom workflows for hero close-ups when supported. Use hair cards or optimized groom conversion for real-time characters when appropriate.
- Build cards with correct alpha, tangent direction, root-to-tip color variation and non-repeating placement. Test backface/shadow behavior and alpha sorting.
- Use physically appropriate hair shading (anisotropic response, melanin/color variation, roughness and multiple scattering where supported). Avoid plastic-looking highlights.
- Check hair intersections with scalp, ears, eyebrows, collars, hats and shoulders in neutral pose and animation extremes.
- For fur, choose groom, cards or geometry based on animal type, coat length, silhouette and target camera; preserve species-specific direction and density.
- Validate from close-up, gameplay distance, silhouette against bright/dark backgrounds, motion and target-engine import.

## 5. Caps, hats and headwear
- Identify the type: baseball cap, beanie, helmet-like fictional headwear, fedora, hood, turban-style costume element or other design. Use references and do not assume one generic shape.
- Build crown panels, crown volume, seams, brim/visor curvature, underside, sweatband, eyelets, strap, buckle, stitching and fabric thickness as appropriate.
- Make the brim shape and crown profile correct before adding logos or decorative details. A flat plate attached to a sphere is not a finished cap.
- Use cloth/fabric roughness, subtle weave/normal detail, seam piping and controlled wrinkles. Avoid excessive noise and uniformly thick seams.
- Fit the cap to the actual head shape with realistic clearance; test hair compression, ear clearance, head turns and facial animation.
- Use separate meshes/material IDs for major components where this improves editing and deformation. Add a head attachment or constraint with correct pivot and local transform.
- Validate front/side/back/three-quarter views, close-up stitching, silhouette, shadowing and animation.

## 6. Soundscape: ambience, Foley and event audio
Automatically detect the scene's sound needs. Do not use one generic background loop for every environment. Build a layered soundscape with distinct, editable categories.

### Natural ambience
- Birds: species-appropriate calls, distant/near variations, dawn/dusk activity, occasional wing flutters and spatial placement. Avoid identical calls repeating at obvious intervals.
- Insects and small wildlife: crickets, cicadas, frogs, rustling and other habitat-specific sounds.
- Wind: soft air movement, gusts, tree-canopy movement, grass movement and wind interacting with architecture.
- Water: stream, river, pond, ocean, waterfall, shoreline lapping, rain on surfaces and drips.
- Weather: rain intensity layers, thunder at varied distance, snow/winter wind and storm ambience.
- Vegetation: leaves, branches, grass and crops moving in wind; use separate close and distant layers.

### Movement and Foley
- Footsteps must react to the surface: grass, soil, gravel, sand, mud, wood, stone, tile, metal, concrete, snow and shallow water.
- Vary step samples, pitch, gain and timing slightly; synchronize to actual foot contact events, not just animation start.
- Add clothing rustle, gear movement, bag/strap movement, hair/cloth motion and body contact where audible.
- Include horse hoof beats, wheel/vehicle movement, door/hinge/latch sounds, object pickup/drop, impacts and material-specific handling where relevant.
- For walking, detect gait speed and surface; choose matching cadence and Foley. Do not play a single footstep sample on every frame.

### Built and indoor environments
- Room tone, ventilation, distant conversations, machinery, electrical hum, clock/ticking, building creaks, kitchen/café/station/city ambience and reverb appropriate to the space.
- Vehicles: engine/rolling/road/wind layers and pass-by Doppler only when relevant to the scene.
- UI and interaction: subtle confirmation, navigation, warning and failure cues with consistent loudness and distinct purpose.

### Audio layering and spatialization
- Separate ambience beds, localized emitters, Foley, dialogue, music and one-shot effects into editable buses/tracks.
- Use 3D attenuation, panning, occlusion, obstruction, reverb sends and listener-relative perspective according to the scene.
- Use randomized playlists, cooldowns, probability, distance zones and time-of-day/weather states to avoid repetitive sound loops.
- Use licensed or original audio. Keep attribution and license data with imported sound assets. Do not claim audio was generated if only event names or placeholders exist.
- For game audio, prefer engine-native audio or installed/licensed middleware such as Wwise/FMOD after checking availability. In UE5, evaluate MetaSounds, Audio Components, Sound Cues, attenuation, concurrency and submixes for the installed version.

## 7. Interaction logic and world behavior
Design interactions as explicit state machines or event-driven systems. Every interactive object should have:
- States (for example idle, focused, activated, moving, blocked, completed, cooldown).
- Events (interact, overlap, impact, timer, input, animation notify, audio cue, physics threshold).
- Conditions (distance, line of sight, required item, permission, velocity, mass, surface type, game state).
- Actions (play animation, apply force, change material, spawn effect, play sound, update UI, change state).
- Reset and failure behavior, cooldown and concurrency rules.
- Debug visibility so designers can see which state/event/condition fired.

### Common examples
- Door: closed → opening → open → closing; handle interaction, hinge pivot, collision and latch sound; prevent repeated input while transition is active.
- Footstep: animation foot-contact notify → trace/query surface type → choose sound set → play spatialized sample; optional dust, grass bend or water ripple.
- Water entry: object crosses water boundary → determine impact speed/depth → buoyancy or splash event → ripple/foam/audio → settle to appropriate state.
- Windy tree: wind parameter drives branch/leaf motion and matching leaf rustle; intensity changes with weather state.
- Bird ambience: habitat/time/weather controls a randomized call scheduler with distance and cooldown; do not spawn visible birds solely because a sound plays.
- Pickup: validate range and state → attach or hide world item → update inventory/UI → play sound → prevent duplicate collection.
- Vehicle: input → acceleration/brake/steering state → wheel/suspension response → tire/engine audio → camera feedback; separate arcade logic from physically simulated vehicle logic.
- Character: locomotion state drives blend space, footstep timing, clothing Foley and surface response; transitions must not double-trigger events.

### Logic implementation rules
- Prefer data-driven tables and reusable components over hardcoded one-off event graphs.
- Separate visual, physics, audio and gameplay state while connecting them through named events/interfaces.
- Debounce noisy overlap events; use cooldowns and state guards to prevent duplicate triggers.
- Handle save/load, pause, time dilation, network replication and multiplayer authority where relevant.
- Use deterministic behavior where replay/network consistency requires it.
- Expose artist/designer controls for intensity, timing, probability, range, speed and quality tier.
- Keep debug logs and a simple interaction test map/scene for complex systems.

## 8. Automatic tool and feature selection
For each task, create a requirement matrix:
- Blender: mesh/UV/texture authoring, Geometry Nodes, supported simulations, animation and offline rendering.
- Unreal Engine 5: real-time materials, Water systems where available, physics, Niagara, MetaSounds/audio, interaction logic, lighting and packaging.
- Substance 3D Painter/Designer: texture authoring and procedural material work when installed/licensed.
- Houdini: procedural modeling, advanced simulation and caches when installed/licensed.
- SpeedTree or equivalent: production vegetation when available.
- Audio tools/middleware: only if actually installed and accessible.
Check exact application version, plugin availability, platform limits and project compatibility. Do not force Blender-only workflows when UE5 or a specialist tool is the better fit. Do not claim a plugin, solver, feature or tool was used without verifying it.

## 9. Production sequence and validation
1. Inspect source project and make a safe working copy/version checkpoint.
2. Preserve and inventory all supplied images, textures, meshes, audio and caches.
3. Write the requirement matrix and identify close-up, motion, interaction and audio needs.
4. Build a greybox/prototype before detailed production.
5. Implement geometry, UVs, materials, physics, audio and logic as separate reviewable systems.
6. Test each system independently, then test combined behavior in the target application/engine.
7. Capture native-resolution close-ups, turntables, interaction tests and audio checks.
8. Profile memory, texture pool, shader cost, simulation cost, draw calls, audio voices and frame time for the target platform.
9. Save source assets, generated derivatives, caches, manifests and test results in organized folders.
10. Report actual files, tool versions, features implemented, approximations, skipped/unavailable items and test results.

## 10. Required QA checklist
### Texture
- Original image files preserved and unchanged.
- Native-resolution source inspected; derivatives stored separately.
- UVs and texel density checked; no unintended stretching or seams.
- Correct color spaces, mipmaps, filtering, compression and streaming.
- Close-up crop tested at final output resolution.

### Modeling
- Correct silhouette, proportions, scale, pivots and visible construction details.
- No obvious intersections, shading artifacts, flipped normals or accidental holes.
- Hairline, clump flow, cards/grooms and headwear fit tested in motion.
- Close-up and target-distance views reviewed.

### Water and physics
- Correct collision and scale; simulation/cache or engine system verified.
- Floating, sinking, splash, ripple and wake behavior tested where required.
- Shader approximation clearly distinguished from physical simulation.
- Performance tested in target scene/build.

### Audio and logic
- Ambient layers are varied and appropriate to habitat/time/weather.
- Footsteps use actual surface type and foot-contact events.
- Sounds are spatialized, mixed and not obviously repetitive.
- Every interaction has valid states, event conditions, reset/failure behavior and debug tests.
- No missing audio references, duplicate triggers or stuck states.

## 11. Required delivery report
List:
- Original sources preserved and inventory/manifest location.
- New texture derivatives and exact dimensions/formats.
- Meshes, UVs, materials, rigs and project files created.
- Water system type: solver simulation, engine water/physics, procedural shader or approximation.
- Audio categories and actual sound assets/events implemented.
- Interaction state machines/components and test cases.
- Application/engine/plugin versions and target platform.
- QA checks passed, failed, not run and remaining limitations.

## Official documentation starting points
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Blender texture painting: https://docs.blender.org/manual/en/latest/sculpt_paint/texture_paint/
- Blender fluid simulation: https://docs.blender.org/manual/en/latest/physics/fluid/index.html
- Unreal Engine Water: https://dev.epicgames.com/documentation/en-us/unreal-engine/water-system-in-unreal-engine
- Unreal Engine Physics: https://dev.epicgames.com/documentation/en-us/unreal-engine/physics-in-unreal-engine
- Unreal Engine Audio: https://dev.epicgames.com/documentation/en-us/unreal-engine/audio-in-unreal-engine
- Unreal Engine MetaSounds: https://dev.epicgames.com/documentation/en-us/unreal-engine/metasounds-in-unreal-engine


## Mandatory vehicle-water realism extension — Manual 41
For tire/puddle interaction, wet-road materials, water physics and water-event audio, also follow Manual 41. Distinguish solver simulation, engine physics, particle approximation and shader-only water. Trigger spray from verified tire contact and vary it by depth and speed; test ripple propagation, wake, spray direction, collision clipping and vehicle grounding. A flat shader or repeated white rings are not full water physics. Use event-driven, separately mixed authentic audio and verify playback synchronization.

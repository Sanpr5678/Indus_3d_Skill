# 45 — Advanced Volumetric Clouds, Weather, Sunlight and Cloud Shadows

**Status:** Additive production manual. Extends Manuals 18, 29, 30, 31, 36 and 43. Preserve all existing files and scenes.

## Mission
Create smooth, layered, physically convincing skies whose clouds, sunlight, shadows, atmosphere, wind and weather behave as one coherent system. A cloud is not a flat white texture or a collection of noisy blobs. Select the method according to shot distance, camera movement, target platform and weather.

## Specialist passes
Lead environment/lighting artist; cloud-volume technical artist; atmospheric-scattering/look-dev artist; weather and wind artist; shadow/lighting artist; sky-audio designer; performance engineer; independent visual QA.

## Cloud families and shapes
Automatically identify the requested sky: high cirrus wisps; cirrostratus veil; mid-level altostratus; altocumulus patches; low stratus sheets; stratocumulus rolls; cumulus humilis/mediocris/congestus; towering cumulonimbus; fog banks; coastal/mountain orographic clouds; storm anvils; dissipating fragments. Use references and weather context; do not mix incompatible cloud forms randomly.

## Smooth volumetric construction
- Use continuous density fields with multi-scale noise, erosion and controlled billow structure; avoid obvious repeated noise, harsh voxel edges, spherical blobs and tiled patterns.
- Blend macro shape, meso billows and fine wisps at different scales. Use domain-warped detail sparingly and preserve coherent large-scale silhouettes.
- Apply smooth density gradients at boundaries, temporal noise stability and camera-aware detail. Avoid frame-to-frame popping and swimming textures.
- For real-time skies, choose a verified volumetric cloud material/system with temporal reprojection and sensible view-distance/quality tiers. For offline shots, use volume rendering or a suitable cloud simulation/cache. Never claim true volumetric rendering when using a flat card.
- Separate cloud coverage, density, altitude, thickness, type, wind direction/speed and precipitation potential into exposed controls.

## Sunlight, scattering and shadows
- Model direct sun/sky contribution, multiple scattering approximation, silver lining, forward scattering, ambient fill and horizon haze coherently.
- Clouds must cast broad, soft, spatially varying shadows onto terrain, buildings, vegetation and water. Animate shadow drift from the same wind field as the cloud layer.
- Use cloud self-shadowing and depth-aware light attenuation. Avoid uniformly dark undersides or a glowing white outline around every cloud.
- God rays require a visible light source, cloud/scene occlusion, participating medium and suitable camera angle. Rays should vary with cloud gaps and atmospheric density.
- Keep exposure, sun angle, sky illumination, cloud brightness and ground shadow intensity balanced; prevent blown-out white masses and black ground patches.

## Weather coupling
Cloud selection drives weather state, not random effects: fair sky; scattered cumulus; overcast; mist/fog; drizzle; steady rain; heavy rain; thunderstorm; snow where climate supports it; post-rain clearing; sunrise/sunset haze. Couple cloud coverage and base height with precipitation, wind gusts, visibility, wetness, puddles, water response, foliage motion, distant haze and audio. Avoid thunder/rain audio when no corresponding weather is visible.

## Motion and transitions
Use coherent wind layers and altitude-dependent velocity. Animate cloud advection, billow evolution and dissipation without obvious looping. Blend weather states over authored durations; avoid abrupt swaps, cloud teleporting, shadow discontinuities or lighting pops. Keep cloud movement consistent with flags, trees, rain streaks, smoke and water-surface wind.

## Blender and Unreal Engine 5 routing
Inspect installed versions and project settings first. Blender: use procedural volume/noise nodes or cached volumetric workflows suitable for the renderer; test sampling, volume step size, shadowing and render noise. UE5: inspect the engine's supported volumetric-cloud, sky-atmosphere, directional-sun, volumetric-fog and cloud-shadow features; verify plugin/settings/version rather than assuming availability. Use scalable presets (cinematic, high, medium, low) and fallback sky methods only when needed. Do not claim a system is installed or tested without evidence.

## Audio integration
Read Manual 46. Weather audio must follow visible cloud/weather states: wind bed, leaf movement, distant rain, rain onset, roof/window impacts, thunder distance and decay, indoor muffling, post-rain drips and birds returning. Use occlusion, distance, stereo/spatial positioning and smooth crossfades.

## QA gates
Review wide, medium and close camera views; moving camera; day/night and sun-angle changes; cloud-shadow travel; terrain/building shadow softness; horizon blending; temporal stability; precipitation transitions; audio synchronization; and target-platform frame time. Reject flat-looking clouds when volumetric depth is required, harsh edges, repeating patterns, disconnected shadows, lighting pops and weather/audio mismatch. Record PASS/FAIL/WIP/NOT TESTED and preserve the original scene in a separate checkpoint.

## Official references
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Unreal Engine Volumetric Clouds: https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-clouds-in-unreal-engine
- Unreal Engine Sky Atmosphere: https://dev.epicgames.com/documentation/en-us/unreal-engine/sky-atmosphere-component-in-unreal-engine
- Unreal Engine Volumetric Fog: https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine


## User reference target — natural overcast sky with deep layered cloud fields

A supplied sky photograph is an approved visual target for this look: a broad, dense, naturally irregular overcast cloud field with layered depth, soft grey-white cloud masses, cooler blue-grey gaps and atmospheric distance. The reference has diffuse daylight and no clearly visible direct sun. Treat it as a visual target, not proof of exact meteorological cloud species; identify cloud types only when the reference supports that conclusion.

### Required visual construction
- Build a continuous sky volume with large-scale cloud banks, medium-scale billows and fine edge breakup. Preserve irregular, connected formations and varied vertical depth; avoid evenly spaced puffs, spherical blobs, tiled noise and a flat painted sky dome.
- Keep the overall overcast luminance soft and restrained: broad diffuse illumination, subtle cool-grey atmospheric variation, gentle highlight roll-off and no blown-out white patches.
- Create natural depth cues through density variation, self-shadowing, overlapping cloud layers, soft ambient scattering and distance-based atmospheric blending.
- Maintain a believable horizon and sky-to-world integration. Do not place a single flat cloud card across the camera view when volumetric depth is required.
- Cloud silhouettes must remain coherent at wide, medium and close views. Fine detail must not replace convincing macro-scale formations.

### Required animation
- Animate the cloud field continuously at the project's required 60 FPS output standard. Use temporally stable density evolution and coherent wind advection; do not move individual noise blobs independently.
- Vary drift by altitude and layer, with subtle billow growth/dissipation and no obvious short looping, texture swimming, popping or sudden cloud teleportation.
- Keep cloud-shadow drift synchronized with the same wind field. Under this overcast look, shadows should be broad, soft and low-contrast rather than hard theatrical patches.
- Support gradual transitions between broken overcast, denser overcast and clearing skies without abrupt lighting or exposure changes.
- Verify motion at normal speed and frame-by-frame; 60 FPS metadata alone does not prove smooth cloud animation.

### Acceptance checks
1. Compare a rendered contact sheet against the supplied reference for macro silhouette, density distribution, tonal range, atmospheric depth and horizon behavior.
2. Inspect at least one wide view and one closer crop; reject obvious blob repetition, flat-card appearance or noisy procedural mush.
3. Render a short 60 FPS motion test and verify frame count, temporal stability, cloud drift and synchronized shadow movement.
4. Record the reference comparison, render evidence and any limitations in the execution ledger. Mark unrendered or uninspected items NOT TESTED, not PASS.


## Image-reference addendum — dense natural overcast sky (2026-12-29)

Use the user's supplied sky photograph in the current conversation as a visual target for this specific sky family. The reference shows a broad, softly lit grey-blue overcast sky with dense, overlapping cloud masses, varied billow sizes, irregular natural silhouettes, muted contrast and visible atmospheric depth. It is a cloudy daytime look, not a dramatic sunset, a clear-sky cumulus postcard, or a stylized fantasy sky.

### Match the reference
- Build several depth layers of volumetric cloud formations with soft but readable separation between nearer and farther masses.
- Preserve irregular, naturally connected cloud structures; combine large macro formations with medium billows and restrained fine-scale texture.
- Keep the overall illumination diffuse and subdued, with a pale grey-blue sky and soft tonal variation. Avoid uniformly bright white clouds, crushed dark undersides, excessive blue saturation, sharp artificial edges or a dramatic sunbeam treatment absent from the reference.
- Use atmospheric perspective so distant formations lose contrast gradually while nearer formations retain richer volume and shading.
- Keep the cloud field continuous across the camera view; avoid obvious tiled noise, repeated identical blobs, isolated floating cotton-ball shapes and visible flat cards.

### Animation target
- Animate the cloud field with slow, coherent wind-driven advection and subtle billow evolution. Different altitude layers may move at different speeds, but must remain part of one consistent wind system.
- Maintain temporal stability: no texture swimming, frame popping, cloud teleporting, abrupt density changes or looping motion that is obvious in a short shot.
- Use the repository's mandatory 60 FPS animation standard. A 5-second 60 FPS test must export 300 frames; verify actual metadata and frame sequence rather than relabeling a 12 FPS render.
- Animate cloud-shadow drift only when the lighting setup supports visible ground or scene shadows; keep shadow softness and movement consistent with the cloud layer.

### Required reference-validation views
1. Wide sky view matching the reference's overall coverage and subdued grey-blue value range.
2. Medium crop showing layered billows and smooth density transitions.
3. Animated 5-second 60 FPS preview with stable cloud detail and no temporal popping.
4. Lighting/shadow comparison demonstrating coherent diffuse illumination.

Mark each criterion PASS, PARTIAL, FAIL or NOT TESTED with evidence. The supplied photograph is a visual reference, not proof that a volumetric system, animation, or render has already been produced. Keep the original reference available in the task context; do not invent a repository image URL or claim the binary photograph was uploaded to GitHub unless it is actually committed as an image asset.

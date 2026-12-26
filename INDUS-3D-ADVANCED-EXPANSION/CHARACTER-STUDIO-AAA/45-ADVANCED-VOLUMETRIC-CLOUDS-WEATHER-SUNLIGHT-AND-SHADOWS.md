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

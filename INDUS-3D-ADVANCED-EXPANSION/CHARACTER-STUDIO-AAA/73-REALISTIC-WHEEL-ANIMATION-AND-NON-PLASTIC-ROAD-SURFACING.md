# Manual 73 — Realistic Wheel Animation and Non-Plastic Road Surfacing

## Purpose

Address two reported visual defects together: wheel motion looks artificial even when the rotation math is linked to vehicle travel, and road surfaces look like shiny plastic. This manual adds visual/temporal realism requirements on top of Manual 72's kinematics. It does not replace the native-project diagnosis or prove that an unseen project has been repaired.

Preserve all original project files, meshes, materials, textures, animation and audio. Make a versioned copy before changes. Do not solve the problem by replacing the whole car or road with generic downloaded assets.

## Mandatory task routing

Read Manuals 26, 41, 43, 50, 53, 55, 56, 60, 68 and 72 as relevant. Assign vehicle, technical-animation, PBR/materials and independent visual-QA specialists. Inspect the actual scene and render before changing settings. Capture a baseline render from the same camera, lighting and exposure used for the corrected comparison.

## Part A — Natural wheel animation

### A1. Keep the kinematics correct

Use Manual 72: signed per-wheel traveled distance divided by effective rolling radius, or verified physics wheel state. Calibrate local axle axes and pivots. Do not drive wheel rotation from an arbitrary constant loop or engine RPM. Keep rolling spin, steering, suspension, camber and toe as separate transform channels.

### A2. Make motion feel mechanically connected

- Wheel spin must begin, accelerate, decelerate and stop with the vehicle's actual motion. Avoid instant full-speed spin when the chassis begins moving.
- Do not add arbitrary easing that makes the tire visibly slip on a no-slip road. Any lag must come from a modeled physical state such as tire slip, drivetrain response or suspension movement.
- The tire must remain centered on its hub and rotate around the true axle. Check rim, tire, brake disc, caliper and hub hierarchy so parts do not rotate together incorrectly. A brake caliper should remain attached to the non-rotating carrier where the rig represents one.
- Use the correct wheel radius and scale. Check non-uniform scale, unapplied transforms, parent inverse and constraints.
- Wheel deformation should be subtle and contact-driven. Avoid cartoonishly flattening the tire or allowing it to pass through the road. For a static visual model, use a small, controlled contact patch; for a deforming tire, use a stable solver/shape-key setup and verify it does not wobble.
- Suspension movement must follow road height and chassis load. Avoid independent vertical bobbing unrelated to bumps, braking, acceleration or cornering.
- Steering should be progressive and stable, with believable return-to-center and no sudden snapping. Use coherent inside/outside steering geometry where appropriate.
- During turns, each wheel follows its own path distance. During a skid, show deliberate slip rather than forcing the no-slip formula.
- At low speed, visible spokes and tread should move at the correct rate; at high speed, use motion blur only when shutter, camera and renderer support it. Do not hide incorrect wheel rotation behind blur.
- Avoid visible keyframe stepping, abrupt phase resets, wobble, wheel clipping, floating tires, axle separation and wheel-ground penetration.
- Keep tire tread and sidewall detail attached to the tire; do not animate texture coordinates in a way that makes the tread crawl independently.

### A3. Tire-road contact and chassis behavior

Check tire contact from multiple angles and at multiple points in the sequence. The bottom of the tire should meet the road without a visible gap or excessive intersection. Suspension travel, chassis roll, pitch under braking/acceleration and body response should be coherent with the motion. Avoid exaggerated bounce on smooth roads and avoid a rigid body on visibly uneven terrain.

### A4. Animation regression shots

Capture:
1. static side view with all wheels stopped;
2. slow forward roll with wheel close-up;
3. acceleration and coast;
4. braking to a complete stop;
5. reverse;
6. left and right turns, including inside/outside wheels;
7. a controlled bump/uneven-road pass;
8. a higher-speed pass with and without motion blur;
9. a close-up of tire contact and suspension;
10. a full 60 FPS sequence check.

Compare the same camera angles before/after. Review normal-speed playback and frame-by-frame. A 60 FPS export must contain genuinely evaluated motion, not duplicated frames or relabelled low-rate animation.

## Part B — Asphalt must read as asphalt, not plastic

### B1. Diagnose the source of the plastic look

Inspect the actual material and lighting before adding texture. Common causes include:
- roughness too low or one constant roughness value across the entire road;
- broad, clean, mirror-like highlights on dry asphalt;
- metallic value incorrectly above zero for ordinary asphalt;
- smooth, uniform base colour with no aggregate or tonal variation;
- missing or weak normal/bump response;
- overly strong clearcoat/specular response;
- excessive wetness applied uniformly to a dry road;
- texture scale that is too large, too small or visibly tiled;
- excessive bloom, exposure or reflection intensity;
- road geometry too perfectly flat or sharp at shoulders and joints.

Do not fix every issue by simply darkening the base colour. A darker plastic-looking road is still plastic-looking.

### B2. Physically grounded asphalt material

Use a measured, coherent PBR material:
- Treat ordinary asphalt as a dielectric, not a metallic surface. Keep metallic at zero unless a specific embedded material justifies otherwise.
- Use a rough, broad, restrained reflection response for dry asphalt. Avoid mirror-like glossy highlights.
- Use realistic albedo variation from aggregate, binder, dust, wear and patching; avoid pure black and avoid a single flat grey.
- Use a dedicated roughness map with subtle spatial variation. Aggregate-rich and binder-rich areas should not all reflect identically.
- Use a correctly scaled normal or bump map for fine aggregate texture. Keep the relief subtle at vehicle distance; avoid exaggerated rocky bumps.
- Use a height/displacement detail only where the renderer and camera distance justify it. Do not turn the road into a cobblestone field.
- Keep texture maps in their correct colour spaces: base colour as colour data; roughness, metallic, AO, height and normal as non-colour data where required by the application.
- Verify tangent-space normal format/channel convention and strength. A flipped green channel or excessive normal strength can create strange shiny ripples.
- Use consistent texel density and UV scale. Prevent obvious repeating stamps and texture swimming.
- Blend road wear, repaired patches, aggregate, tire-polished zones, dust and edge debris by location and traffic history, not as random uniform noise.

### B3. Road geometry and construction cues

The road should have believable crossfall/crown, lane transitions, shoulder joins, seams, repaired areas and drainage logic appropriate to the setting. Add subtle edge breakup and believable intersections with curbs, soil and drainage. Do not add arbitrary cracks everywhere. Cracks, potholes, patches and markings must be scale-correct, regionally plausible and placed with logic.

Road markings should have appropriate width, edge softness, wear and reflectance. Raised markings and reflective studs should be used only where suitable. Avoid perfectly bright, thick, glowing white paint unless the brief specifically calls for freshly painted markings.

### B4. Dry, damp and wet are different states

Do not use one glossy material for every weather condition.

- **Dry:** matte-to-satin diffuse response, visible fine aggregate, restrained highlights, localized dust and wear.
- **Damp:** selectively darker patches and slightly stronger reflections in low areas; preserve rough/dry zones.
- **Wet:** coherent water film/puddles where drainage and terrain allow them, reflections shaped by surface roughness, tire spray and contact response when vehicles pass.
- **Standing water:** distinct puddle geometry/material and correct road depression; do not coat the entire road in a mirror shader.
- **Snow/mud/gravel:** separate surface material and contact/audio behavior; do not reuse asphalt shading.

Wetness must follow weather, drainage, slope, shelter and vehicle traffic. Use masks or material layers with spatial logic, not a single global gloss slider.

### B5. Lighting and camera checks

Inspect the road under the actual scene lighting and camera exposure. A strong rectangular area light or overly intense reflection probe can make even a reasonable material look synthetic. Validate under:
- neutral overcast daylight;
- low-angle sun;
- shaded street/building areas;
- night lighting where requested;
- wet-road lighting only for wet states.

Keep exposure and colour management consistent between before/after comparisons. Do not hide the defect by changing the camera exposure alone. Reflections should match the environment and road roughness; no disconnected bright streaks or impossible reflection sources.

## Part C — Integrated car/road interaction

The vehicle and road must be evaluated as one scene:
- wheel spin matches actual distance (Manual 72);
- tire contact patch follows the road surface;
- suspension responds to road height and vehicle load;
- tire rolling/skid audio follows contact material and slip state (Manual 71);
- dust, spray or debris only appear when the surface and motion justify them;
- road markings, lane scale and vehicle scale agree;
- wheel motion blur follows actual wheel angular motion;
- shadows and contact darkening anchor the tire without a fake black halo.

## Part D — QA and acceptance criteria

A result cannot pass from a material preview sphere alone. Inspect actual road and vehicle renders at wide, medium and close camera distances.

| Check | PASS condition |
|---|---|
| Wheel speed | Measured spin agrees with travel distance/radius |
| Direction | Forward and reverse are correct |
| Starts/stops | No instant spin jump or residual spin after stop |
| Turning | Per-wheel travel and steering are coherent |
| Tire contact | No visible float, clipping or implausible penetration |
| Suspension | Responds to road profile and vehicle load |
| Tread/rim | No texture crawl, wobble or detached parts |
| Dry asphalt | No broad plastic/mirror highlights; aggregate reads at close range |
| Roughness | Spatial variation is subtle and scale-correct |
| Normal detail | Fine aggregate reads without exaggerated relief |
| Wetness | Localized and weather/drainage-aware, not uniformly glossy |
| Repetition | No obvious tiled texture stamps |
| Lighting | Material remains plausible under multiple lighting conditions |
| Export | Actual 60 FPS frame sequence is smooth and synchronized |

Record material values, texture filenames/resolution, colour-space settings, lighting setup, project version, camera views and test evidence. Report PASS/PARTIAL/FAIL/NOT TESTED per item.

## Non-destructive correction order

1. Save a versioned copy and capture baseline renders.
2. Fix wheel pivot/axis/radius and motion linkage using Manual 72.
3. Fix transform hierarchy and separate spin/steering/suspension channels.
4. Tune asphalt base material and roughness before adding more effects.
5. Verify normal-map channel/colour-space/strength and UV scale.
6. Add controlled aggregate and wear variation; then road geometry details.
7. Add wet/damp states only if the scene requires them.
8. Re-check lighting, exposure and reflections.
9. Render comparison views and run the full animation/contact QA.
10. Preserve original assets and document every change.

## Truthful execution rule

This manual and its routing updates are not an applied repair. If the actual `.blend` or `.uproject` and renderable scene are not available in the active workspace, report **SCENE FIX: NOT STARTED**. Do not claim the wheels or road have been visually corrected until the modified native project and comparison renders have been inspected.

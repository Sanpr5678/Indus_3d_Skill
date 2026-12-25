# Manual 30 — AAA Scene Direction and Environment Polish

## Mission
Raise complete 3D scenes from "objects placed in a location" to coherent, intentional environments. This manual specializes in composition, visual hierarchy, scene storytelling, spatial design, set dressing, material breakup, lighting direction, camera coverage, cinematic polish and real-time environment validation. Use it alongside Manual 20 (worlds, architecture and interiors), Manual 18 (natural atmosphere), Manual 19 (trees/vegetation), Manual 23 (reference comparison) and Manual 29 (VFX).

Core tools: Blender for editable scene construction and procedural dressing; Unreal Engine 5 for real-time assembly, lighting, atmosphere, Sequencer and final game/cinematic validation. Optional tools must be detected before use.

## 1. Scene brief and art direction
Before modeling, write a one-page scene brief:
- Subject, location, period, season, time of day and weather.
- Story beat: what happened here, what is happening now, what should the viewer notice?
- Intended camera: gameplay, isometric, architectural, close cinematic or wide establishing shot.
- Target: still, animation, real-time PC/console or mobile.
- Style: realistic, stylized, painterly, low-poly or hybrid.
- Focal point, secondary points of interest and areas intentionally kept quiet.
- Required assets, reusable assets, hero assets and performance limits.

Build a reference board with wide composition, camera height, architecture, terrain, vegetation, material close-ups, practical lighting, weather and human-scale props. Separate observed facts, inferred details and original design choices. Do not mix visual traditions randomly.

## 2. Composition and visual hierarchy
Use a deliberate hierarchy:
1. Primary focal point: strongest silhouette, contrast, color or light.
2. Secondary anchors: guide the eye and establish scale.
3. Supporting details: reward closer inspection without competing.
4. Negative space: allow the scene to breathe.

Check foreground, midground and background separation. Use overlapping shapes, controlled contrast, atmospheric perspective and varied scale. Avoid placing every interesting object at the same depth or brightness. Use leading lines, framing elements, asymmetry and controlled repetition. Keep the horizon and verticals intentional.

Create at least three camera tests before detailing: wide establishing, intended hero view and close detail. For playable scenes, add a top-down layout and test sightlines from player height. A beautiful single camera must not hide broken navigation, collisions or empty back sides.

## 3. Blockout and spatial logic
Build a simple greybox first:
- Terrain or floor footprint and elevation changes.
- Main architecture volumes and entrances.
- Paths, stairs, bridges, doors and circulation.
- Main landmark and secondary destinations.
- Camera/player route, playable boundaries and sightlines.
- Background skyline, distant terrain and occlusion.

Use human-scale reference dimensions. Verify stairs, doorways, railings, furniture, vehicle clearances and path widths. Do not detail props until the blockout reads at the intended camera distance.

## 4. Layered environment construction
Build the scene in readable layers:
- Macro: terrain, skyline, building masses, water bodies and major tree groups.
- Meso: roads, paths, walls, roofs, bridges, platforms, garden beds and large props.
- Micro: trim, joints, drainage, cables, signs, surface wear, leaf litter, stones, tools and small clutter.
- Life: subtle movement, environmental VFX, lighting cues and signs of use.

Use modular kits where repetition is expected, but introduce controlled variation in dimensions, rotations, materials and wear. Hero assets may be unique; background assets should be reusable and budgeted. Use decals and material masks for believable breakup rather than adding unnecessary geometry everywhere.

## 5. Set dressing and environmental storytelling
Every prop should have a reason to be there. Ask who placed it, how it is used, how weather affects it and how it relates to nearby objects. Group related objects into believable clusters; avoid evenly spaced "scatter". Add traces of use such as worn paths, dust accumulation, water staining, displaced gravel, faded paint, maintenance items and seasonal debris.

Use a detail-density gradient: focal areas receive more authored detail; distant areas simplify. Avoid clutter around the focal point. Keep silhouettes clean and leave purposeful empty areas.

## 6. Materials and surface realism
Create a material plan before assigning shaders:
- Base material identity and physical scale.
- Roughness range and variation.
- Normal/bump detail scale.
- Edge wear and damage only where contact or exposure explains it.
- Dirt, moisture, dust and aging based on environment.
- Consistent texel density and UV scale.

Avoid overusing one generic roughness/noise node across all surfaces. Wood needs grain direction and believable joins; stone needs scale and fracture logic; metal needs edge response and manufacturing cues; fabric needs weave and fold scale; painted surfaces need thickness and wear patterns. Check materials under neutral lighting before final grade.

## 7. Lighting direction and atmosphere
Choose a motivated key source: sun, sky, moon, window, lantern, practical fixture or designed cinematic source. Establish:
- Key, fill and rim/separation roles.
- Exposure and white balance.
- Shadow direction, softness and contact.
- Practical lights with plausible placement.
- Fog/volumetric depth only where it supports composition.
- Reflection and bounce behavior consistent with the scene.

Do not use bloom, fog or color grading to hide weak modeling or flat composition. Inspect a neutral-material lighting pass, a material pass and the final graded view. Test both bright and dark displays. In UE5, validate the chosen lighting method and project settings for the installed version and target platform.

## 8. Environment-specific polish — Japanese garden example
For a Japanese garden, first select a researched garden type (stroll garden, dry landscape, tea garden, courtyard or temple garden). Do not combine every recognizable symbol into one generic set.

- Establish a viewing sequence and controlled framed views.
- Compose stone groupings as intentional anchors, not random scatter.
- Give water a designed shoreline, depth cues, reflections and subtle ripples.
- Vary tree species, age, canopy shape, branch silhouette and seasonal state.
- Keep moss and ground cover tied to moisture, shade and surface conditions.
- Give bridges, stepping stones and paths believable scale and destinations.
- Use lanterns, gates and buildings only where the selected garden context supports them.
- Avoid perfectly uniform petals, identical trees, repeated rocks and excessive decorative props.
- Use restrained wind, petals, water movement, insects and mist from Manual 29; each effect should reinforce the scene, not distract.

## 9. Blender production workflow
1. Organize collections: blockout, architecture, terrain, vegetation, hero props, set dressing, lights, cameras, VFX and render helpers.
2. Use linked duplicates/collections and Geometry Nodes for repeatable assets.
3. Keep source meshes and procedural controls editable.
4. Use consistent naming, units, origins and transforms.
5. Create camera bookmarks and render tests.
6. Pack or document external textures and dependencies.
7. Save versioned checkpoints before major changes.
8. Run Manual 24's Blender QA and Manual 23's reference comparison when applicable.

Do not destructively apply or overwrite the user's original assets without approval.

## 10. Unreal Engine 5 scene assembly
- Import modular assets with correct scale, pivots, normals and collision.
- Use Nanite only where supported and appropriate for the asset and platform.
- Choose Lumen, baked lighting or another supported lighting strategy based on target hardware and project requirements.
- Use Landscape, foliage/PCG and instancing systems where available and suitable.
- Configure reflection, exposure, fog, sky and post-process settings deliberately.
- Use Level Instances/Data Layers/World Partition only when the scene scale and project architecture justify them.
- Use Sequencer for cinematic camera and lighting passes.
- Validate collision, navigation, streaming, occlusion and packaged build behavior for playable scenes.

## 11. Camera and cinematic polish
Create a shot list for multi-shot work. Keep focal length, camera height and movement intentional. Avoid accidental clipping, floating objects, awkward tangencies and distracting background intersections. Use depth of field sparingly; the environment must remain readable when focus is deep. Check the composition at final output resolution, not only in the viewport.

For animation, review camera movement at real playback speed. For gameplay, inspect the scene at player height and during movement. Verify that important landmarks remain legible from all required routes.

## 12. Performance and optimization
Profile the actual target, not an assumed desktop:
- Draw calls, material slots and shader complexity.
- Texture memory, resolution and streaming.
- Geometry density, Nanite suitability and LODs.
- Foliage overdraw, translucency and shadow cost.
- Lighting, reflections, volumetrics and post-processing.
- VFX overdraw and simulation cost (Manual 29).
- Collision complexity, navigation and streaming.

Create quality tiers for foliage density, shadow quality, volumetrics, reflections and VFX. Use instancing and culling for repeated assets. Do not optimize away the focal silhouette or necessary gameplay readability.

## 13. Mandatory scene review checklist
- [ ] Scene brief and reference board exist.
- [ ] Macro layout and scale work before detail.
- [ ] Focal point and visual hierarchy are immediately readable.
- [ ] Foreground, midground and background have clear separation.
- [ ] Architecture, biome, season and props are coherent.
- [ ] No obvious floating, intersections, repeated patterns or broken contact.
- [ ] Materials have correct scale and differentiated response.
- [ ] Lighting has a motivated direction and controlled exposure.
- [ ] Camera views and gameplay routes have been checked.
- [ ] VFX support the scene rather than overwhelm it.
- [ ] Blender source and dependencies reopen correctly.
- [ ] UE5 import, collision, lighting and packaged build are checked when requested.
- [ ] Target-platform performance has been measured.
- [ ] Final screenshots/renders and unresolved issues are documented.

## 14. Delivery and truthful status
Report actual files only: .blend, UE5 project/assets, textures, caches, camera renders, video, QA reports and dependency lists. State which camera views, target platform, quality tier and build were tested. If only a concept or design specification exists, label it accurately. Do not claim "AAA complete" based on one render.

## Related manuals
- Manual 18 — Natural Environments and Atmosphere.
- Manual 19 — Tree Biology, Procedural Modeling and Textures.
- Manual 20 — World Environments, Architecture, Interiors and Lighting.
- Manual 23 — Reference Analysis and Comparison.
- Manual 24 — Automated Blender QA.
- Manual 29 — AAA VFX and Simulation Studio.

## Official documentation
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Blender Geometry Nodes: https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/index.html
- Unreal Engine Environment Art: https://dev.epicgames.com/documentation/en-us/unreal-engine/environment-art-in-unreal-engine
- Unreal Engine World Building: https://dev.epicgames.com/documentation/en-us/unreal-engine/world-building-in-unreal-engine
- Unreal Engine Lumen: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine


## 15. Photogrammetry and scanned environment assets
Use photogrammetry or high-quality scanned assets when they improve realism and fit the scene's art direction:
- Hero scan candidates: a detailed vehicle, distinctive rocks, tree trunks/bark, roots, ground/road surfaces and unique natural formations.
- Confirm the source asset's usage rights and record its source/license in the project manifest. Do not assume a web preview grants production or redistribution rights.
- Inspect scan scale, orientation, color space, holes, floating fragments, duplicate surfaces, non-manifold areas and baked lighting before use.
- Preserve the untouched source scan. Create a cleaned working copy, then retopologize or decimate for the intended use; keep a high-resolution source for baking.
- Generate or validate albedo/base-color, normal, roughness and height/displacement maps. Remove baked shadows/highlights from base color where possible; avoid carrying scan lighting into a real-time material.
- Create UVs and bake with a tested cage. Check seams, texel density, tangent basis and color management.
- For trees, separate trunk/branch structure from foliage cards or foliage meshes when useful. Check silhouette, leaf translucency, wind response, pivot placement and LOD transitions.
- For rocks, create a small family of related but non-identical shapes; vary scale, rotation and material response without obvious copy-paste repetition.
- For a scanned car, inspect panel gaps, glass, tires, underbody, interior coverage and moving-part separation. A single fused scan is usually a visual reference/hero display asset, not automatically a riggable or drivable vehicle. Rebuild or separate functional parts when animation/gameplay requires them.
- In Blender, keep raw scan, cleaned mesh, retopology, bake targets and final asset in clearly named collections. In UE5, validate import scale, Nanite/LOD suitability, collision, material response and streaming cost on the target platform.

## 16. Road material depth: parallax occlusion mapping
For close road shots, POM can add a view-dependent depth illusion to asphalt aggregate, shallow cracks and worn painted markings:
- Use a calibrated height map; normal maps alone do not produce parallax displacement.
- Keep the height amplitude subtle and consistent with the road's real scale. POM does not alter silhouette, collision or the physical road profile.
- Use geometry or decals for deep potholes, broken edges, standing debris and cracks that must affect silhouette or gameplay.
- Test grazing camera angles, UV seams, motion and distance transitions. Disable/reduce POM in distant LODs and low-cost quality tiers.
- In UE5, use an implementation supported by the installed engine/material setup and profile its shader cost. In Blender, author and inspect the height source and use a renderer/material implementation that genuinely supports POM; do not label ordinary bump mapping as POM.
- Provide a normal-map/decal fallback for platforms where POM is too expensive or unavailable.

## 17. Environment reflection and vehicle mirror validation
When a car is placed in a scene, its paint, glass and mirrors must respond to the surrounding world:
- Validate reflections of the actual trees, rocks, road, sky and nearby structures, not just a studio environment.
- Select Lumen, ray tracing, reflection captures, screen-space or planar reflection according to engine version, scene needs and hardware.
- Treat mirrors separately from body reflections. A functional mirror needs a correctly oriented reflected camera/view or a suitable planar reflection solution; a glossy material alone is not enough.
- Check off-screen objects, camera movement, reflection noise, clipping, update rate and performance.
- Keep a lower-cost reflection fallback for mobile or constrained targets, and state what is approximated.

## 18. Scanned assets + car/road polish review
- [ ] Scan source and license/provenance are documented.
- [ ] Original scan is preserved separately from cleaned/optimized assets.
- [ ] Scale, UVs, textures, baked lighting and mesh defects are checked.
- [ ] Tree and rock variants avoid obvious repetition and have appropriate LODs.
- [ ] Scanned vehicle is separated/rebuilt where rigging or gameplay requires it.
- [ ] Road POM is height-driven, subtle and not mistaken for real geometry.
- [ ] Deep road damage uses geometry or decals where needed.
- [ ] Car paint, windows and mirrors reflect the scene correctly at the intended quality tier.
- [ ] Shader, texture, reflection and streaming costs are profiled.

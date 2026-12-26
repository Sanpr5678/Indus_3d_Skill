# Manual 31 — Automatic Requirement Detection and Render-Technique Orchestration

## Mission
Make the 3D assistant choose appropriate production techniques proactively. The user should describe the desired result, not be required to name every shader, simulation, rendering feature, asset type or application. Before building, infer the subject, shot, materials, motion, environment, target platform and quality needs; then select, test and use the techniques that materially improve the result.

This is a cross-project operating system, not a car-only checklist. Apply it to characters, creatures, vehicles, props, architecture, roads, terrain, trees, rocks, water, weather, interiors, cinematics, game levels and mixed scenes.

## 1. Mandatory automatic planning loop
For every new task and every major revision:
1. Parse the user's goal, references, corrections, intended use, camera, style and delivery format.
2. Inspect the existing project and available applications, render engines, plugins, scripts, hardware and target platform. Never assume a feature or tool is available.
3. Build a requirement map: geometry, surface/material, lighting, environment, motion/physics, VFX, camera/post, optimization and export.
4. Select techniques from the decision matrix below. Mark each as **required**, **use if beneficial**, **not applicable**, or **unavailable**.
5. Explain only important assumptions and missing blockers; do not ask the user to name technical features already implied by the brief.
6. Build a small representative test (shader ball, material patch, foliage sample, road tile, water patch, effect preview or camera blockout) before applying expensive techniques scene-wide.
7. Integrate selected techniques into the actual project, not merely mention them in a prompt.
8. Compare the result against references and the user's stated goal. Iterate on visible shortcomings.
9. Profile the target platform and create quality fallbacks.
10. Report which features were actually implemented, approximated, skipped, unavailable or tested.

Do not wait for the user to say "use POM", "enable translucency", "use Niagara", "add reflections" or name another technique when the need is evident from the task.

## 2. Requirement detection matrix

### Geometry and scanned assets
- Photoreal hero object, distinctive natural surfaces, real-world location or close-up asset: consider photogrammetry/scanned assets and high-quality reference capture.
- Trees and rocks: use species-/geology-aware asset variation, scanned or authored high-detail sources, optimized working meshes, LODs and collision.
- Hero vehicles: consider scanned/reference-derived body detail, but separate or rebuild doors, wheels, glass, suspension and other moving parts if rigging or gameplay is required. A fused scan is not automatically a functional vehicle.
- Characters/creatures: prioritize anatomy, topology, deformation and groom systems; scans are references or source data, not a substitute for clean riggable topology.
- Architecture and modular environments: use measured modular kits, trim sheets, decals and reusable material sets.
- Preserve raw scans and original user assets; work on versioned copies. Record provenance and usage rights.

### Materials and surface response
- Painted automotive surfaces: layered clearcoat; metallic flake only when scale and lighting support it; correct roughness, orange-peel/micro-surface variation and clean reflections.
- Asphalt, stone, brick, bark and other close surfaces: use calibrated normal/height data; consider parallax occlusion mapping (POM) for shallow view-dependent relief where supported. Use geometry/decals for deep cracks, potholes or silhouette changes.
- Glass, water and polished metal: select physically appropriate reflection/refraction/transparency methods; test sorting, thickness and view dependence.
- Leaves, thin fabric, waxy skin and other thin materials: consider subsurface scattering or transmission when light-through behavior is visible.
- Skin: use appropriate subsurface response, roughness breakup, micro-normal detail and calibrated color; do not apply leaf-style translucency indiscriminately.
- Cloth, leather, wood, concrete and painted surfaces: choose material-specific texture scale and response rather than one generic shader.
- Never add a named shader effect unless the chosen renderer/material implementation actually supports it.

### Lighting, shadows and reflections
- Outdoor sunlit scenes: use a coherent sun/sky setup, contact shadows and a shadow strategy appropriate to scene scale.
- Large outdoor environments: evaluate cascaded shadow maps or the engine's current virtualized shadow system; choose based on engine version, moving objects, foliage and platform constraints.
- Cars, glass, water and glossy surfaces: inspect dynamic environment reflections. Select Lumen, ray tracing, reflection captures, screen-space or planar methods based on engine, hardware and shot.
- Functional mirrors: use a correctly oriented reflected view/planar solution or an explicitly labeled approximation; a glossy material is not a mirror.
- Foggy, dusty or backlit scenes: consider volumetrics, light shafts/god rays and atmospheric perspective only when the light path and camera make them visible.
- Keep shadow/reflection/volumetric fallback tiers for lower-end devices.

### Vegetation and natural environments
- Trees, leaves, grass and plants: detect the need for leaf transmission/subsurface response, wind animation, species variation, branch hierarchy, foliage LODs and shadow/overdraw controls.
- Do not use translucency for every leaf by default; test it against the leaf thickness, sun direction, art style and target hardware.
- Rocks and terrain: use geological form variation, layered materials, displacement/normal detail, decals and contact integration as appropriate.
- Forests: use density gradients, biome logic, instancing/PCG, wind hierarchy and culling; avoid repetitive copies.

### Water, weather and simulation
- Water visible in frame: consider surface normals, depth, reflections, refraction, shoreline transition, ripples and interaction.
- Splashing or disturbed water: choose a simulation or layered animated effect appropriate to camera distance; do not use a costly full simulation for a tiny background ripple.
- Rain/snow/leaves/dust: use particle or Niagara/Geometry Nodes systems with wind, collision or surface interaction when visible and relevant.
- Smoke, mist and fog: select volumetric or sprite/flipbook methods based on scale, lighting, camera and performance.
- Heat haze: use a screen-space distortion or material/post-process approach only where supported and where a hot-air source is visible; provide a non-distorting fallback.
- Fire-like visuals are visual effects only; select flame, ember, smoke and heat distortion layers according to the shot.

### Motion, camera and post-production
- Fast-moving objects: consider motion blur, but use per-object/custom motion-blur controls when the hero subject must remain sharp. Verify engine support and temporal artifacts.
- Cinematic camera: evaluate depth of field, exposure, lens behavior, color management, temporal anti-aliasing and post-processing as a complete image pipeline.
- Gameplay camera: prioritize stable readability, low latency, clear silhouettes and predictable post effects; do not blindly apply cinematic blur or shallow focus.
- Animation: detect the need for rigging, constraints, physics, cloth, hair/groom, wind and contact tests from the subject and action.
- God rays, bloom, lens effects and chromatic effects are optional accents, not default substitutes for good lighting and composition.

## 3. Technique selection is contextual, not a checklist
The example techniques in this manual are candidates, not mandatory effects for every project. For each candidate ask:
- Is the feature visible at the final camera distance and output resolution?
- Does the asset physically/art-directionally need it?
- Is it supported by the installed Blender/UE5 version and selected render path?
- Does it improve the result more than a simpler method?
- What is its cost in shader instructions, overdraw, memory, simulation time, shadow maps and frame time?
- What fallback preserves the most important visual result?

Do not add every feature to every scene. Automatic intelligence means choosing the right subset without waiting for the user to enumerate it.

## 4. Blender and Unreal Engine 5 are complementary
Use Blender for editable source modeling, sculpting, UVs, baking, procedural geometry, Geometry Nodes, authoring simulations where appropriate, material prototyping, rigging and offline rendering.
Use Unreal Engine 5 for real-time scene assembly, supported material features, Lumen/reflection and shadow systems, Niagara, physics, foliage/PCG, Sequencer and packaged target validation.
Use both when the task benefits from a source-authoring plus real-time integration pipeline. Do not force UE5 into a Blender-only deliverable or force Blender into a task that specifically requires a UE5-native system.
Before choosing a feature, check the installed version and the actual project settings. Feature names and availability vary by engine version, renderer, platform and hardware.

## 5. Automatic feature activation examples
- Photoreal car in a detailed outdoor scene: inspect scanned/reference assets, separate riggable parts, layered clearcoat/flake paint, glass, dynamic reflections/mirror solution, road height detail/POM where appropriate, foliage transmission, outdoor shadows, contact, environment reflections and selective motion blur. Profile each expensive feature.
- Forest close-up: species-appropriate scanned/procedural trees, bark and leaf materials, leaf transmission where visible, wind hierarchy, ground scatter, volumetric atmosphere if motivated, shadow/LOD/overdraw control.
- Wet street at night: road roughness and puddle breakup, reflection strategy, decals/height detail, motivated practical lights, rain/ripples where visible, fog/volumetrics only if supported by the shot.
- River or waterfall: water depth/reflection/refraction, shoreline, foam/splash layers, ripples, mist and lighting interaction; use a simulation only where its detail is visible.
- Character close-up: skin/hair/cloth-specific shading, eye reflections, groom or hair cards, facial rig and deformation checks, key/fill/rim lighting; avoid irrelevant road/vehicle shaders.
- Game level: prioritize collision, navigation, LOD/streaming, target platform budgets, readable lighting and scalable VFX over expensive cinematic-only features.

## 6. Quality tiers and graceful fallbacks
Define at least the tiers relevant to the target:
- **Hero/Cinematic**: highest justified material fidelity, reflection quality, volumetrics, simulation detail and selective motion blur.
- **High real-time**: balanced dynamic lighting/reflections, optimized VFX and medium/high asset detail.
- **Performance**: reduced shader complexity, simplified reflections, baked/cheap lighting where appropriate, reduced translucency/volumetrics, LODs and capped simulation.
- **Mobile/low-end**: conservative overdraw, texture memory, shadow cost, material instructions and particle counts; use baked or simplified alternatives when necessary.

Do not assume a desktop GPU. Measure on the actual target when possible. If the target is unknown, state a sensible provisional tier and keep settings adjustable.

## 7. Implementation and verification rules
- Build a feature checklist from the requirement map and maintain status for each feature.
- A checkbox is complete only after the feature is present in the project and visually or technically checked.
- For shaders, inspect the material graph and test under representative lighting and camera angles.
- For scans, preserve the source and validate scale, topology, UVs, texture maps, baked lighting and license/provenance.
- For simulations, validate cache, playback, collision, bounds, loop behavior and reproducibility.
- For shadows/reflections/volumetrics/motion blur, test movement and camera changes, not just a single still.
- For real-time scenes, profile GPU/CPU frame time, memory, overdraw and shader complexity at the intended quality tier.
- For exported assets, reopen/import in the receiving application and verify materials, transforms, skeletons, collisions and dependencies.
- Do not say a feature is active because it appears in a written plan. State actual implementation status.

## 8. Required concise feature report
For substantial work, include:
- Detected requirements and why they matter.
- Techniques selected and where they were applied.
- Features deliberately skipped and why (not visible, unsupported, redundant or too expensive).
- Blender/UE5 versions and tools actually available/used.
- Quality tier and measured or unmeasured performance status.
- Files created/modified and verification performed.

## 9. Related manuals
- Manual 17 — specialist software ecosystem and task-based tool selection.
- Manual 18 — natural environments and atmosphere.
- Manual 19 — tree biology, procedural modeling and textures.
- Manual 20 — world environments, architecture, interiors and lighting.
- Manual 22 — tool installation and environment detection.
- Manual 23 — reference analysis and comparison.
- Manual 24 — automated Blender QA.
- Manual 26 — vehicles and cars.
- Manual 29 — VFX and simulation.
- Manual 30 — scene direction and environment polish.

## Official documentation starting points
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Blender shader nodes: https://docs.blender.org/manual/en/latest/render/shader_nodes/index.html
- Blender Geometry Nodes: https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/index.html
- Unreal Engine Materials: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-materials
- Unreal Engine Rendering: https://dev.epicgames.com/documentation/en-us/unreal-engine/rendering
- Unreal Engine Niagara: https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-visual-effects-in-niagara
- Unreal Engine Lumen: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine


## Mandatory multi-tool orchestration — Manual 36
For every substantial scene or asset task, also read `36-MULTI-TOOL-ORCHESTRATION-AND-SCENE-AWARE-PIPELINE-SELECTION.md`. Do not default to only Blender plus one extra tool. Decompose the complete scene into domains and discover every relevant installed/controllable tool and technique. Select all tools that materially help (no arbitrary maximum), coordinate dependencies and parallel work, and use multiple applications in one scene when appropriate. Detect PBR maps/material behavior, geometry methods, terrain/vegetation, lighting/rendering, VFX, physics/animation, audio, post and optimization from the brief. Do not force irrelevant tools or claim unavailable features. Verify each implementation and report tools actually used.


## Mandatory realism gate for water, vehicles, cinematic lighting and audio — Manual 41
When a brief includes vehicles crossing water, rain, puddles, wet asphalt, god rays, warm cinematic atmosphere, external asset downloads or vehicle sound, read Manual 41. Classify each water feature as solver simulation, engine physics, particle approximation or shader-only; do not misrepresent the implementation. Route actual contact events to splashes and audio, inspect grounding and water behavior, use legitimate inspected assets and licensed recordings, and validate the final camera render and playback. Avoid unrequested generic city backgrounds and reject cartoon-like or unrelated sound results.

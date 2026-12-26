# 43 — AAA PBR, Shading, Lighting and Visual Fidelity System

**Status:** Additive production manual. This document supplements Manuals 08, 18, 19, 20, 29, 30, 31, 33, 36 and 41. It does not replace them.

## 1. Mission

Create believable, physically coherent surfaces and images across Blender and Unreal Engine 5. The system must automatically detect which material, shading, lighting, atmosphere, camera and rendering techniques a task needs. Do not wait for the user to say "PBR", "god rays", "subsurface", "clearcoat", "wetness" or similar technical terms.

Visual quality comes from correct geometry, scale, material response, lighting, composition and iteration—not from stacking effects or increasing values indiscriminately.

## 2. Dedicated specialist roles

The Lead Orchestrator assigns only the specialists required by the brief. Roles may be combined for small jobs or split further for complex productions.

- **Look-Development Lead:** Defines visual target, reference board, material response and final consistency.
- **PBR Material Artist:** Builds physically plausible material families and texture sets.
- **Shader/Technical Artist:** Implements layered shaders, masks, procedural effects and engine-compatible parameters.
- **Surface Detail Artist:** Handles microgeometry, bevels, edge wear, pores, grain, seams, decals and close-up details.
- **Lighting Director:** Plans key/fill/rim, practicals, bounce, exposure and motivated light sources.
- **Atmosphere/Volumetrics Artist:** Handles fog, haze, light shafts, dust, mist and atmospheric depth.
- **Foliage Look-Dev Artist:** Handles leaf translucency, two-sided foliage response, bark, canopy density and wind response.
- **Camera/Color Pipeline Artist:** Handles lens, framing, depth of field, motion blur, exposure, tone mapping and color grading.
- **Render/Performance Specialist:** Selects render quality, sampling, scalability, LOD and profiling settings.
- **Independent Visual QA:** Checks references, materials, lighting, artifacts and target-platform results.

Each specialist receives a task brief, references, constraints, input files, expected output, validation method and handoff note. No specialist may silently overwrite another specialist's source files.

## 3. Automatic material requirement detection

Inspect the object and intended camera distance, then choose the relevant material features:

| Surface | Required analysis |
|---|---|
| Painted metal / car paint | Base coat, metallic response, roughness breakup, clearcoat, fine flake only where appropriate, edge/chip detail |
| Bare metal | Metalness, anisotropic response where applicable, brushed direction, oxidation and roughness variation |
| Wood / bark | Grain direction, pores, roughness, knots, bark layers, cracks and scale |
| Stone / concrete | Aggregate, pores, chips, roughness, normal and height variation, dampness |
| Soil / sand | Grain scale, clumping, compaction, moisture gradient and displacement where visible |
| Fabric / leather | Weave, fibers, seams, folds, fuzz/sheen, grain and edge thickness |
| Skin / wax / organic surfaces | Multi-scale roughness, subsurface response, pore detail, color variation and correct light scale |
| Leaves / plants | Thin-surface transmission, two-sided shading, vein detail, translucency, roughness and wind |
| Glass / liquid | Transmission, IOR, thickness, absorption, reflection, refraction and correct sorting/support |
| Wet surfaces | Localized wetness masks, darker albedo response where appropriate, lower roughness, puddle depth and reflection breakup |
| Emissive surfaces | Emission intensity, exposure interaction, bloom restraint and actual light contribution where supported |

Never assign metallic=1 to every shiny object. A dielectric surface can be glossy without being metal. Do not use a normal map to fake large silhouette geometry. Use displacement or actual geometry only when the renderer, camera and performance budget justify it.

## 4. PBR texture and channel discipline

Use the appropriate channels for the selected renderer and material model. Common channels include:

- Base Color / Albedo
- Metallic
- Roughness
- Normal (correct tangent-space convention)
- Ambient Occlusion (used carefully; do not bake dark halos into every surface)
- Height / Displacement
- Opacity / Mask
- Emissive
- Subsurface or thickness data
- Coat / Clearcoat
- Anisotropy / Direction
- Transmission / IOR-related controls

Rules:
1. Confirm whether maps are linear-data or color textures; use correct color-space settings.
2. Verify normal-map convention and green-channel orientation for the receiving engine.
3. Check UV seams, stretching, texel density, padding/dilation and bake skew.
4. Use consistent resolution tiers based on camera distance and platform, not one huge texture for every asset.
5. Use mipmaps, streaming, compression and virtual-texture features only when supported and tested.
6. Preserve original texture files. Make resized, packed, compressed or color-corrected derivatives separately.
7. Avoid visible tiling through controlled variation, masks, decals, vertex blending or unique hero textures.
8. Do not confuse AO with baked lighting or use it to create permanent fake shadows.
9. Keep material values plausible and validate them under neutral reference lighting as well as the final scene lighting.
10. Document packed-channel conventions for every exported texture set.

## 5. Layered material construction

Use layered materials when the object genuinely contains multiple surface behaviors:

- Base material plus clearcoat for coated paint or varnished surfaces.
- Dirt, dust, mud, moss, snow or water layers driven by masks and physical exposure.
- Edge wear driven by geometry curvature or controlled hand-authored masks—not a universal bright outline.
- Vertex-color blending for terrain, cliffs, paths and transitions.
- Decals for localized labels, stains, cracks and surface marks; avoid floating or repeated decals.
- Trim sheets and tileable materials for modular architecture where appropriate.
- Detail normals for close-up texture richness without replacing primary forms.
- Procedural noise only at a scale consistent with the object's real-world size.

Keep shader graphs understandable, grouped, named and reusable. Expose useful artist controls; avoid hundreds of unlabelled parameters.

## 6. Geometry-to-material agreement

Material quality cannot rescue poor geometry. Check bevel width, edge radius, panel gaps, seams, thickness, silhouette, surface curvature and real-world scale. Add actual geometry for features that affect silhouette or cast meaningful shadows. Use normal/detail maps for smaller surface features. Validate hero assets in close-up, medium and gameplay-distance views.

## 7. Lighting design and motivated illumination

Build lighting from the scene's story and physical environment:

- Establish a key source, fill/bounce and separation/rim only when motivated.
- Match light direction, color, softness and intensity to the time of day and weather.
- Use a sky/environment contribution and believable indirect bounce.
- Preserve contact shadows and object grounding; avoid floating assets.
- Prevent clipped highlights, crushed shadow detail and uniform brightness.
- Check material appearance under neutral lighting before final cinematic grading.
- Use exposure and tone mapping consistently across shots.
- Avoid adding random point lights just to make every object visible.

For Unreal Engine 5, evaluate Lumen GI/reflections, supported reflection methods, Virtual Shadow Maps and the target hardware. For Blender, choose Eevee or Cycles according to the required lighting, reflection, refraction, volume and render-time needs. Feature availability and behavior depend on the installed version and project settings.

## 8. God rays, light shafts and volumetric atmosphere

A convincing god-ray effect requires a visible light source, participating medium (haze/fog/dust), spatial occlusion and a camera angle that reveals the scattered light. A bright spotlight alone is not a god ray.

Workflow:
1. Identify the real light source: sun through trees, window, doorway, archway or stage light.
2. Establish occluding geometry that creates believable gaps and shadow shapes.
3. Add restrained volumetric fog/haze at a density appropriate to scene scale.
4. Enable the light's volumetric contribution/shadowing where supported.
5. Tune scattering, anisotropy, fog height/density and light intensity gradually.
6. Use dust motes only when the environment justifies them; keep particle size and density subtle.
7. Check the effect from multiple camera positions and ensure it does not look like opaque cones or solid laser beams.
8. Test temporal stability, noise, shadow quality and performance.

Blender options may include volume shaders and the chosen render engine's volumetric capabilities. Unreal options include Exponential Height Fog with Volumetric Fog and supported light scattering/shadow settings. Do not claim volumetric shadows or a feature is active until verified in the actual project.

## 9. Foliage, trees and organic light response

Use Manual 19 for tree biology and Manual 39 for regional vegetation. This manual adds look-development requirements:

- Preserve species-specific leaf size, arrangement, orientation, thickness and canopy silhouette.
- Use a suitable two-sided foliage/translucency model where supported; tune backlighting without making leaves glow like paper.
- Use leaf color variation at realistic scale; avoid uniform green cards or repeated identical clumps.
- Bark needs layered geometry and surface texture at the intended camera distance.
- Build wind response in hierarchy: trunk sway, major branch lag, secondary branch motion and leaf flutter.
- Avoid all leaves moving in the same direction and phase.
- Check leaf shadowing, translucency, alpha sorting, overdraw and LOD transitions.
- Verify trees against close-up, mid-range and distant views; use impostors/billboards only at suitable distances.

## 10. Wetness, rain aftermath and surface response

For a post-rain scene, do not render active rainfall unless requested. Use localized puddles, runoff traces, damp material transitions, wet foliage, droplets and reflected sky/light. Wetness should vary by slope, shelter, material porosity and drainage. A wet shader alone is not a fluid simulation. Refer to Manual 41 for tire/water interaction and Manual 29 for simulation.

## 11. Camera, rendering and color pipeline

Automatically choose camera and render techniques based on the shot:

- Focal length and camera distance should preserve believable perspective.
- Depth of field should support focus hierarchy, not hide unfinished assets.
- Motion blur should correspond to actual motion and shutter settings.
- Bloom/glare should be driven by bright sources and kept controlled.
- Lens distortion, vignette, chromatic aberration and film grain are optional finishing tools, not default filters.
- Set a consistent view transform, exposure and output color space; compare renders under the same settings.
- Use denoising only after checking detail loss, ghosting and temporal artifacts.
- Render preview tiers before expensive finals; use crop/region tests for material and lighting iteration.
- For animation, check flicker, noise, temporal consistency, motion blur and cache stability.

## 12. Automatic technique selection matrix

The orchestrator must infer relevant techniques from the brief:

| User asks for | Automatically inspect and select |
|---|---|
| Realistic material / PBR | Correct material model, channel maps, UVs, texel density, normal convention, roughness and lighting validation |
| Shiny car / painted surface | Layered paint, clearcoat, reflections, panel gaps, micro-surface breakup and studio/environment reflections |
| Warm cinematic scene | Motivated warm key, cooler/neutral fill if justified, bounce, exposure, color management and restrained grade |
| God rays / sunlight beams | Occlusion, volumetric medium, light scattering, volumetric shadows, camera angle and performance |
| Forest / garden | Species-aware foliage, leaf translucency, canopy depth, bark, wind, ground cover and LOD |
| Wet road / after rain | Local wetness masks, puddle geometry, roughness/reflection changes, runoff and wet foliage |
| Old building / stone | Geometry wear, layered stone/wood/plaster materials, decals, weathering and contact shading |
| Close-up hero asset | High-resolution source detail, proper UVs, microgeometry, displacement where justified, sharp texture filtering |
| Large open world | Material instances, texture streaming, HLOD/LOD, virtual texturing where supported, foliage culling and profiling |
| Film render | High-quality sampling, volumes, motion blur, depth of field, color pipeline and temporal review |

The matrix is a decision aid, not a requirement to enable every listed feature.

## 13. Validation and acceptance gate

Before calling a result finished, run these checks:

- **Reference match:** silhouette, material identity, light direction, color relationships and camera framing.
- **PBR sanity:** dielectric/metal classification, roughness range, normal orientation, color-space and reflection behavior.
- **Scale:** texture grain, bevels, leaf size, fog density and light falloff agree with scene units.
- **Close-up:** no obvious UV stretching, pixelation, procedural repetition, noisy normals, broken seams or floating decals.
- **Mid/far distance:** no abrupt LOD, shadow, foliage or texture-streaming pops.
- **Lighting:** objects remain grounded; no unexplained glow, flat lighting, crushed blacks or blown highlights.
- **Volumetrics:** rays arise from occlusion and medium; no solid cones, excessive fog or temporal flicker.
- **Performance:** record target hardware, resolution, frame/render time, memory and expensive features.
- **Engine validation:** reopen/import in the target engine and inspect material and lighting behavior there.
- **Honest status:** mark PASS, FAIL, WIP or NOT TESTED. A concept render is not proof of a tested real-time scene.

## 14. Required specialist handoff format

Each specialist reports:
- Task and relevant reference IDs.
- Source files inspected (read-only unless authorized).
- Techniques/tools actually available and used.
- Files created or changed.
- Material/light/render settings that matter.
- Preview evidence and defects found.
- Performance or compatibility constraints.
- PASS / FAIL / WIP / NOT TESTED status.
- Next owner and exact handoff request.

The Lead Orchestrator integrates outputs, resolves conflicting settings, runs a final reference comparison and preserves all original assets. Never fabricate a render, software installation, plugin, simulation, downloaded asset or QA result.

## 15. Official technical references

Use current documentation for the installed software version; verify version-specific differences before implementation.

- Blender Principled BSDF / OpenPBR surface model: https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html
- Unreal Engine 5 Lumen GI and reflections: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine
- Unreal Engine 5 Volumetric Fog: https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine
- Unreal Engine 5 Shadowing and volumetric shadow contribution: https://dev.epicgames.com/documentation/en-us/unreal-engine/shadowing-in-unreal-engine
- Unreal Engine 5 Virtual Shadow Maps: https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine
- Unreal Engine 5 Procedural Content Generation: https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-content-generation-overview-in-unreal-engine
- Unreal Engine 5 Procedural Vegetation Editor: https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-vegetation-editor-in-unreal-engine
- Unreal Engine 5 Niagara Fluids: https://dev.epicgames.com/documentation/en-us/unreal-engine/niagara-fluids-in-unreal-engine

## 16. Non-destructive project rules

Never delete, rename, truncate or replace existing user assets to apply this manual. Preserve original textures, meshes, materials, scenes and project settings. Create new material variants, test scenes, render presets and checkpoints separately. Ask before destructive changes or major project-setting changes. This manual is a capability and quality specification; it does not mean any software, plugin or asset has been installed or any render has already been produced.

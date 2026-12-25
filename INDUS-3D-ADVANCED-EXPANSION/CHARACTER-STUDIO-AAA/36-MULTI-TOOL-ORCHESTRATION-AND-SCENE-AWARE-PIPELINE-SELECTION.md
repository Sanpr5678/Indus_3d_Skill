# Manual 36 — Multi-Tool Orchestration and Scene-Aware Pipeline Selection

## Mission
Stop the assistant from defaulting to only one or two familiar tools when a scene clearly needs a broader production pipeline. For every brief, inspect the whole scene, break it into work domains, discover all relevant installed/connected tools and techniques, then select and coordinate the useful set. A single scene may need terrain, vegetation, modeling, sculpting, scanning, PBR texturing, procedural materials, lighting, water, VFX, rigging, animation, audio, compositing and engine integration at the same time.

The objective is not to use the largest possible number of applications. It is to use every tool that materially improves the requested result, while avoiding irrelevant tools, duplicated work, unsupported features, needless cost and performance waste. Selection is scene-aware and requirement-driven, never a fixed "use only two tools" limit.

## 1. Mandatory whole-scene discovery
Before creating a substantial asset or scene:
1. Read the user's complete request, references, corrections, target style, camera, platform and output format.
2. Inspect the existing project and preserve it. Identify file formats, source assets, current scene state and already completed work.
3. Detect actual installed applications, versions, plugins, scripts, APIs, integrations, hardware and permissions. Separate installed tools from tools the assistant can actually control.
4. Break the scene into work domains: geography/terrain, architecture, props, organic assets, vegetation, surfaces/materials, lighting/rendering, water/weather, simulation/VFX, rigging/animation, audio, camera/post, optimization, export and QA.
5. For every domain mark: REQUIRED, BENEFICIAL, NOT NEEDED, UNAVAILABLE or BLOCKED.
6. Search the tool ecosystem and the project's existing manuals for every required/beneficial domain. Do not stop after finding the first familiar application.
7. Build a dependency graph and a coordinated tool plan before production.
8. Run small representative tests for high-risk features (PBR shader, foliage, terrain import, water, cloth, VFX, scan, rig or render) before full production.
9. Execute the selected stages, pass assets between tools, inspect the combined scene and iterate.
10. Validate final files in the receiving application and report exactly what ran.

## 2. Tool inventory: inspect capability, not just names
Build a live inventory with these fields:
- Tool/application and exact version.
- Domain it can perform.
- Installed/connected/available status.
- Whether it is actually controllable from the current environment.
- Required plugins, licenses, accounts or hardware.
- Input/output formats and interoperability limits.
- Cost/performance impact.
- Selected for this task? Why or why not?
- Verification evidence.

Never say "I used Blender, Unreal, Houdini, ZBrush and Substance" merely because they are in a manual. Only list applications that were actually available and used. If an application is absent, select a compatible available alternative or report the missing stage. Do not install software, accept licenses, sign into accounts, purchase assets or make administrator-level changes without required approval.

## 3. Scene-to-tool routing matrix

| Scene requirement | Candidate tools and techniques | Typical contribution |
|---|---|---|
| Real-world map/geography | GIS/QGIS, licensed OSM/open geodata, DEM tools, Blender, Gaea/World Creator | Spatial analysis, heightfields, roads, water and terrain |
| Large terrain and erosion | Gaea, World Creator, Houdini, Blender Geometry Nodes, UE5 Landscape | Heightfields, masks, erosion forms and landscape assembly |
| Trees and vegetation | SpeedTree, Blender Geometry Nodes, Houdini, UE5 Foliage/PCG | Species assets, branching, wind, LOD, biome-aware placement |
| Organic hero assets | ZBrush, Blender Sculpt, RealityScan/RealityCapture | High-detail forms, scan reference and sculpt source |
| Hard-surface props/vehicles | Blender, 3ds Max, Maya, scan/reference tools | Precision modeling, pivots, separate moving parts |
| PBR texturing | Substance 3D Painter, Blender, compatible texture tools | Mesh-based texture painting, masks, baked maps |
| Procedural PBR materials | Substance 3D Designer, Houdini, Blender nodes, UE5 Material Editor | Reusable material graphs and parameterized surfaces |
| Baking and map QA | Marmoset Toolbag, Blender baking, target-engine preview | Normal/AO/curvature and texture validation |
| Cloth and garments | Marvelous Designer, Blender cloth, UE5 cloth systems | Garment pattern/simulation and engine setup |
| Rigging and animation | Blender, Maya, UE5 Control Rig/IK/Animation Blueprints | Skeleton, deformation, retargeting and animation |
| Water and fluid | Blender fluid tools, Houdini, UE5 Water/Niagara/physics | Simulation or real-time water effects |
| VFX and particles | Houdini, Blender Geometry Nodes/Compositor, UE5 Niagara | Smoke/mist, debris, magical/stylized effects and particles |
| Lighting and real-time rendering | Blender Cycles/Eevee, UE5 Lumen/lighting systems | Look development, shadows, reflections and final scene |
| Film compositing | Nuke, Blender Compositor | Multi-pass integration and image finishing |
| Edit and color | DaVinci Resolve | Cut, grade, sound and final delivery |
| Sound design | DAW/audio tools actually available, UE5 audio system | Foley, ambience, vehicle/animal cues, mix and spatial playback |
| QA and profiling | Blender QA scripts, UE5 profiling tools, target device | Structural, visual, engine and performance validation |

This matrix is a discovery checklist, not a claim that every named tool is installed or required. Read Manual 17 and Manual 22 for the current ecosystem and environment audit.

## 4. Scene-aware bundles: examples of multi-tool use

### A. Large realistic open-world map
Potential coordinated stack:
- GIS/QGIS or licensed geodata source for roads, water, boundaries and spatial measurements.
- DEM/elevation source plus Gaea or World Creator for terrain shaping and erosion masks.
- Blender for cleanup, modular assets, road/bridge details, UVs and editable source.
- SpeedTree or Blender Geometry Nodes for tree species and variants.
- Houdini or UE5 PCG for procedural distribution and environment systems.
- Substance Designer for tileable ground/bark/rock materials; Substance Painter for unique hero assets.
- Unreal Engine 5 Landscape, Foliage/PCG, World Partition, water, lighting, atmosphere and gameplay assembly.
- Niagara for relevant rain, dust, leaves, mist or other effects.
- Audio tools and UE5 audio for region ambience and spatial sound.
- Profiling/QA tools for streaming, foliage overdraw, memory and frame time.

Use only the relevant subset based on data access, actual tools, target device and visual needs. A map scene can legitimately require many of these in one production.

### B. Detailed house/interior scene
Potential coordinated stack:
- Reference/photo measurement and floor-plan/blockout tools.
- Blender or 3ds Max for architecture, modular construction, furniture and props.
- Substance Designer for plaster, wood, tile, concrete and fabric PBR materials.
- Substance Painter for unique furniture/hero props and wear masks.
- Marvelous Designer for curtains, upholstery or bedding when simulation/detail is needed.
- Blender or UE5 for glass, reflections, lighting and render setup.
- UE5 for interactive walkthrough, collision and real-time lighting where required.
- Nuke/Resolve only if final compositing/editing is part of the deliverable.

Do not use terrain tools, tree generators or vehicle physics unless the actual scene needs them.

### C. Forest/jungle scene
Potential coordinated stack:
- Species and biome reference research.
- SpeedTree/Blender/Houdini for distinct trees, roots, branches and foliage.
- Substance Designer/Painter for bark, leaf, soil, moss and rock PBR maps.
- Blender Geometry Nodes or UE5 PCG for species-aware distribution and understory.
- UE5 for landscape, wind, lighting, atmosphere, water and streaming.
- Niagara for leaves, rain, insects, dust or mist where visible.
- Spatial audio for birds, insects, wind, footsteps and water.
- Profiling for translucency, shadow cost, overdraw, LOD and memory.

### D. Cinematic vehicle scene
Potential coordinated stack:
- Blender/3ds Max for body, interior, wheels and moving components.
- ZBrush only for useful sculpted details.
- Substance Painter/Designer for paint, rubber, glass, metal and road materials.
- Marmoset/Blender for bake review.
- UE5 for vehicle assembly, physics, lighting, reflections and camera.
- Niagara/Houdini for dust, rain, tire spray or stylized effects.
- Audio system for engine, tire, suspension and environment cues.
- Resolve/Nuke for edit, grade and compositing if needed.

### E. Character in a detailed environment
Potential coordinated stack:
- Blender/Maya for base mesh, rig and animation.
- ZBrush for high-detail sculpt where beneficial.
- Marvelous Designer for garments when needed.
- Substance Painter for skin/cloth/gear textures.
- Groom/hair tools available in the target pipeline.
- UE5 for retargeting, animation, lighting and scene integration.
- Niagara for relevant effects.
- Audio pipeline for dialogue, Foley and ambience.
- Resolve/Nuke only for cinematic finishing.

## 5. Parallel work versus dependency order
Use multiple tools in the same project when their tasks are independent, but respect dependencies.

### Can often run in parallel
- Researching tree species while building terrain blockout.
- Creating material prototypes while modeling modular buildings.
- Preparing sound cue lists while designing scene events.
- Building prop assets while the main landscape is being validated.
- Testing alternative lighting/material setups on isolated sample assets.

### Must usually be sequential
- Confirm coordinate system and scale before GIS-to-engine export.
- Approve blockout before detailed terrain/architecture dressing.
- Finalize mesh topology/UVs before final texture baking.
- Prepare simulation caches before dependent compositing.
- Establish skeleton/rig compatibility before animation retargeting.
- Validate source assets before engine packaging.

Do not parallelize writes to the same source file or scene. Use separate branches, copies, collections, caches or versioned working files, then integrate and resolve conflicts deliberately.

## 6. Tool selection scoring
For each candidate tool/technique, score:
- Visual necessity: does the brief require it?
- Quality improvement: will it materially improve the result?
- Availability: can it actually be used now?
- Interoperability: can its output enter the project cleanly?
- Time/cost: is the benefit worth the overhead?
- Performance: can the target device run the result?
- Verification: can the outcome be inspected and tested?

Choose every candidate that passes the task's requirements and practical constraints. Do not impose an arbitrary maximum number of tools. Also do not add a tool merely to make the tool count larger.

## 7. Technique detection is as important as application selection
The assistant must detect and apply relevant techniques inside the chosen tools. For example:
- PBR material workflow: base color/albedo, roughness, metallic, normal, height/displacement, AO where appropriate, opacity and subsurface/transmission when physically justified.
- Material-specific response: clearcoat for suitable coated surfaces, foliage transmission for leaves, appropriate skin SSS, glass/refraction and water reflection/refraction where supported.
- Geometry: high-poly/low-poly workflow, retopology, bevels, weighted normals, displacement, trim sheets and decals as appropriate.
- Environment: terrain masks, slope/elevation/biome distribution, procedural scatter, wind, LOD, HLOD, impostors and streaming.
- Lighting/rendering: motivated key/fill/rim, HDRI or sky, GI, shadow strategy, reflection strategy, exposure, color management and render sampling.
- Camera: focal length, composition, depth of field and motion blur only when appropriate.
- VFX: particles, Niagara/Geometry Nodes, simulations, volumetrics and compositing as needed.
- Animation/physics: correct rig, IK/FK, retargeting, cloth, hair, vehicle/creature motion and contact tests.
- Audio: event-driven Foley, ambience, impacts, spatialization, dialogue and mix.
- Optimization: texture budgets, shader complexity, overdraw, instancing, culling, LOD, streaming and target-device profiling.

Do not just list PBR, Lumen, Nanite, Niagara, SSS, POM or other terms in a prompt. Verify the feature exists in the actual material graph, scene settings, project assets or engine implementation. Use alternatives when unsupported.

## 8. Prompt compiler: convert natural language into an executable production brief
Before acting, internally normalize the request into:
- Deliverable and target.
- Scene/asset inventory.
- Visual references and design constraints.
- Geometry requirements.
- Material/PBR requirements.
- Lighting/render requirements.
- Environment/vegetation/water requirements.
- Animation/physics/VFX requirements.
- Audio requirements.
- Toolchain and dependencies.
- Performance tier.
- Export and QA requirements.

Preserve the user's wording and corrections. Do not make the user write technical prompts or enumerate every tool. Ask only for a missing decision that blocks production. If enough information exists, choose reasonable defaults and proceed.

## 9. Orchestration report
Before production, provide a short plan showing:
- Scene domains detected.
- Tools available now.
- Tools selected for each domain.
- Techniques to implement (including PBR/material, lighting, geometry, VFX, physics and optimization where relevant).
- Dependencies and parallel stages.
- Tools/features unavailable and alternatives.

After production, report:
- Tools actually used, not merely planned.
- Assets/features created and their paths.
- Material/shader systems actually implemented.
- Tests, renders, imports and profiling actually performed.
- Skipped tools with reasons.
- Remaining gaps.

## 10. Non-destructive project rules
- Never delete, rename, overwrite, shorten or silently rewrite existing user assets or original manuals.
- Create new versioned outputs and preserve source files.
- Keep each tool's native editable project where practical.
- Track texture, scan, map, model, audio and plugin provenance/licenses.
- Use interchange formats only after checking compatibility.
- Reopen and validate exports in their receiving application.
- Never claim a tool was used or a result exists without evidence.

## 11. Related manuals
- Manual 17 — AAA 3D Production Tools Ecosystem.
- Manual 22 — Tool Installer, Detection and Setup.
- Manual 31 — Automatic Requirement Detection and Render-Technique Orchestration.
- Manual 35 — Map Intelligence and Procedural World Building.
- Manuals 18–20 — Natural environments, trees and world architecture.
- Manuals 23–30 — Reference, QA, assets, VFX and scene direction.
- Manuals 32–34 — Voice, texture/interaction and sound-effects systems.

## Core rule
Use as many relevant tools and techniques as the specific scene genuinely needs, including multiple tools in one scene. Do not stop at one or two by habit. Do not force irrelevant tools. Detect, select, coordinate, implement, verify and report.

# Manual 58 — Visual 3D Inspection, Scene Craft and Automatic Multi-Tool Production

## Mission
A 3D task is not complete when code runs or objects exist. The assistant must inspect the actual rendered model/scene visually, identify defects, correct them and inspect again. It must also select the right available tools for each part of the job instead of defaulting to Blender for everything.

## 1. Mandatory capability and toolchain preflight
- Read Manuals 17, 22, 36 and 49. Inspect the current runtime, installed software, versions, plugins, command-line tools, APIs, connected integrations, file access, GPU/CPU/RAM, and whether each tool can actually be launched/automated.
- Build a task-to-tool matrix covering only relevant domains: reference/visual analysis, GIS/map data, terrain, architecture, procedural geometry, sculpting, retopology, UV/baking, PBR texturing, vegetation/ecology, water/weather, simulation/VFX, rigging/animation, lighting/rendering, compositing, audio and engine integration.
- Consider suitable tools in the actual environment, e.g. Blender, Unreal Engine, Godot, FreeCAD, OpenSCAD, GIMP/Krita, Material Maker, ArmorPaint, GIS tools, image processors, renderers, audio editors and scripting libraries. These are candidates, not claims of availability. Verify each one before selecting it.
- Use more than one tool when a task benefits from it. A suitable workflow may combine GIS for terrain/layout, procedural scripts for roads/buildings, a DCC for asset assembly, a texturing tool for materials, an engine for real-time lighting/foliage, a compositor for finishing, and audio tools for sound. Do not install irrelevant tools just to inflate a tool count.
- Blender is a capable DCC and may remain the central scene assembler, but it must not be treated as the only possible tool. Do not pretend that a Blender Python script is equivalent to using a dedicated tool when that tool is available and materially better.
- Before installation, check OS compatibility, hardware requirements, storage, licence, official publisher source and automation capability. Ask for approval when installation or system changes require it. Do not install or download anything when the user explicitly requires a from-scratch/no-download workflow.
- Report selected tools, rejected alternatives and reasons, installed/available status, and whether the tool was actually used.

## 2. Give the assistant visual inspection capability — honestly
- Detect whether the active assistant runtime can receive and interpret image inputs, screenshots or rendered frames. Detect available screenshot, viewport capture, render, file-open and image-inspection tools.
- If vision/image inspection is available, use it. Render the actual model/scene and inspect multiple views: front, rear, left, right, top, three-quarter, close-ups, material preview, wireframe/topology where relevant, and intended final camera. For animation inspect contact sheets and representative frames throughout the timeline, including fast motion.
- If no direct visual perception is available, check for a genuinely connected image-understanding tool/model or a supported handoff to a vision-capable reviewer. Use it only if actually available and permitted. Do not invent an “AI eye”, claim to see a viewport from code, or say a model was visually inspected when only numeric data was checked.
- If no visual inspection path exists, generate and save render evidence for a human/vision-capable reviewer, perform only the structural/numeric checks that are possible, and mark visual QA NOT TESTED. State this limitation clearly. A render being generated is not proof that it was inspected.
- Never use code structure, object names, polygon counts, successful script exit codes or a text description as a substitute for seeing the rendered result.
- Keep the inspection loop explicit: render/capture → inspect → defect list → fix → re-render → inspect again. Preserve each review iteration and its images.

## 3. Scene quality: make complete, believable places
- Start with a scene brief and scene bible: region, climate, time/season, era, intended use, scale, architectural language, vegetation, ground/road surfaces, human activity, light/weather and camera plan.
- Build the environment as a composition of foreground, midground and background, with readable depth, scale cues, landmarks, believable circulation and a clear focal hierarchy.
- Avoid the “few boxes plus trees” failure. Create architectural variation: roof profiles, facade depth, window recesses, balconies/verandahs, entrances, parapets, trims, structural rhythm, shopfronts, utility details, signage, drains, curbs, street furniture and small props appropriate to the place.
- Avoid repeated assets with only colour changes. Use controlled variation in dimensions, silhouette, materials, age, damage, placement and function. Repeated procedural elements must follow real-world constraints and not produce obvious tiling.
- Ground every object. Check contact shadows, intersections, floating props, road/sidewalk transitions, door/window scale, tree roots, terrain seams, water boundaries and believable object density.
- Use multiple layers of terrain, paths/roads, buildings, vegetation and atmospheric depth. Do not let distant background become a flat wall or a repeated skyline.
- Use regionally coherent Indian environments when requested. Select a specific region and setting; research and apply its climate, architecture, vegetation, street details, signage, materials and transport. Do not default to Japanese scenery or a generic pan-Asian village. Read Manual 39 and use Manual 57's original-design constraints.
- For international settings, identify the actual region and build its own coherent scene language. Never substitute one region for another just because its assets are easier to generate.
- The car/hero asset and environment must share consistent scale, detail density, PBR response, exposure, shadow quality and atmospheric integration.

## 4. Visual inspection checklist
Inspect the actual rendered images, not only the scene file:
- Silhouette, proportions, perspective and scale.
- Geometry intersections, holes, broken normals, floating/detached parts, clipping and unnatural repetition.
- Material response, texture resolution, UV stretching, texel density, roughness/metalness, normal maps, color-space errors and visible blur at close/medium/far distances.
- Lighting direction, contact shadows, exposure, reflections, highlight clipping, black crush, ambient occlusion overuse, volumetric noise and inconsistent light between foreground/background.
- Composition, camera height, lens, horizon, focal point, depth of field, motion blur, temporal ghosting, frame-to-frame flicker and subject readability.
- Region authenticity, environmental storytelling, scale cues, density and foreground/midground/background continuity.
- For vehicles: wheel attachment, wheel axes, steering orientation, tyre-ground contact, suspension and body motion.
- For characters: anatomy, silhouette, rig deformation, hands/feet contact, clothing and face readability.
- For animation: inspect full timeline, not a single hero frame.
- Record each defect with severity, affected object/shot/frame, evidence image and exact corrective action.

## 5. Preview and iteration gates
1. Create a composition/greybox preview and inspect it before detailed work.
2. Create representative hero asset and environment material previews; inspect close, medium and wide shots.
3. Render a contact sheet of every major camera and scene zone.
4. Fix the highest-severity defects first; do not polish minor props while layout, scale, lighting or main silhouette fails.
5. Re-render changed views and compare against prior versions.
6. Run a final visual pass at the intended output resolution and playback speed.
7. Only mark visual QA PASS when the actual evidence has been inspected and all hard gates pass. Otherwise mark FAIL, WIP or NOT TESTED.

## 6. Agents and reviewer
- Read Manual 42 and verify actual native sub-agent availability. Allocate roles dynamically: toolchain planner, regional world designer, architecture/prop artist, terrain/ecology specialist, hero-asset modeler, PBR/lookdev artist, lighting/camera artist, animation/physics specialist, compositor, audio designer, integrator and independent visual QA.
- Delegate separate, bounded outputs; do not ask every role to produce the whole scene. The lead integrates all outputs and resolves scale, material, lighting and coordinate mismatches.
- The independent reviewer must inspect the rendered evidence and be able to reject the work. Require a defect report and a second inspection after corrections.
- If native agents are unavailable, perform sequential specialist passes and label them as passes, not separate agents. Never fabricate agents, tool usage or visual inspection.

## 7. Delivery evidence
Deliver editable source project(s), scripts, original generated assets/materials, toolchain audit, scene bible, design ledger, render contact sheets, multi-view screenshots, before/after defect boards, animation test clips, audio stems/mix, and QA report. Use PASS / FAIL / WIP / NOT TESTED per subsystem. Preserve all original files and use versioned output folders.

# Manual 59 — Dual-Mode Original and Reference-Driven Multi-Tool Pipeline

## Mission
Every supported asset workflow must work in BOTH modes: (A) creation from a written brief with no supplied visual reference, and (B) creation using user-supplied references. Neither mode is secondary or optional. The production lead must select the right available tools for each task and run independent work in parallel where practical. Blender is not the mandatory answer to every problem.

## 1. Two first-class creation modes

### Mode A — Original creation without a reference
- Start from the user's written brief, purpose, platform, style constraints and required deliverables. Do not demand a reference image as a prerequisite.
- If details are missing, make reasonable, clearly recorded design decisions; ask only when a missing choice materially changes the result.
- Create a distinct design identity, not a generic template. Record design intent, proportions, silhouette, functional logic, materials, detailing language, colour system and intended camera views before detailed modeling.
- For a car, independently design the overall proportion package, wheelbase/track stance, cabin and greenhouse, front/rear identity, body surfacing, panel breaks, lighting signatures, wheels/tyres, interior layout and plausible component relationships. Check that the result reads as one coherent original vehicle from front, rear, sides, top and three-quarter views.
- Do not copy a known production car, trace a copyrighted design, or claim a design is wholly unprecedented without evidence. Aim for an original combination of authored features.
- Build a design review board from the generated model itself: orthographic views, three-quarter views, close-ups, material views and wireframe/topology views.

### Mode B — Reference-driven creation
- Analyze every user-provided reference and written correction before modeling. Record visible facts separately from inferred or hidden details.
- Extract proportions, silhouette, feature hierarchy, material cues, construction logic, style, camera/lens effects and quality targets. Do not mistake perspective distortion for true dimensions.
- Use multiple references to resolve views and contradictions. Ask one focused question only if an ambiguity blocks a major design decision.
- Treat references as guidance for the requested subject, not permission to clone protected designs or reproduce unrelated third-party assets. Follow the user's explicit originality constraints.
- Keep a reference-to-model comparison board with matched views and a discrepancy list. Never claim exact measurements from an image unless measured data exists.

## 2. Both modes share one production pipeline
1. Parse the brief and select Mode A or Mode B (or a clearly documented hybrid if the user asks).
2. Create a design specification and acceptance checklist.
3. Inspect the current environment and verify available software, versions, plugins, APIs, command-line tools, connectors, image/vision capability and hardware.
4. Build a task-to-tool graph. Select tools by capability, not habit or brand.
5. Produce blockout/prototype and inspect it before detailed work.
6. Build geometry, materials, rig/physics and presentation in the appropriate applications.
7. Render/capture actual evidence; inspect it visually if a real image-understanding path exists.
8. Log defects, fix them, rerender and reinspect.
9. Validate exports and editable source; report PASS / FAIL / WIP / NOT TESTED per subsystem.

## 3. Automatic tool selection — never Blender-only by default
For each task, inspect the actual installed and controllable tools. Candidate categories (not availability claims):
- Concept/design and reference analysis: image viewer, vision-capable model, drawing/concept tools, CAD/sketch tools.
- Precision mechanical/CAD work: FreeCAD or another verified CAD package; use parametric constraints where appropriate.
- Organic sculpting and anatomy: a verified sculpting DCC such as Blender Sculpt or ZBrush if actually installed and controllable.
- Polygon modeling, UVs, rigging and scene assembly: Blender, Maya, 3ds Max or another verified DCC.
- Procedural geometry and simulations: Houdini, Blender Geometry Nodes, Python libraries or another verified procedural system.
- PBR materials and texture authoring: Substance 3D Painter/Designer, ArmorPaint, Material Maker, Krita/GIMP or verified equivalents.
- Terrain, GIS and large worlds: QGIS/GDAL and verified terrain/world tools where appropriate.
- Vegetation: SpeedTree, Houdini, Geometry Nodes or verified species-aware tools.
- Real-time environment, lighting and physics: Unreal Engine, Unity or Godot only when installed and suitable.
- Rendering: choose an available renderer based on target quality, hardware and scene needs.
- Compositing and finishing: Nuke, DaVinci Resolve, Natron or verified alternatives.
- Audio: an available DAW/audio editor and verified synthesis/processing tools.
- Inspection and QA: actual render capture, image viewer/vision model, mesh validators, animation playback and export validators.

Do not use a tool merely because it appears in this list. Do not claim a tool is installed, connected, licensed, controllable or used until verified. If a specialist tool is unavailable, choose the best verified alternative and record the limitation. Never describe a script as equivalent to a specialist application when it is not.

## 4. Parallel execution — concurrent where independent, ordered where dependent
- Create a dependency graph before execution. Run independent tasks concurrently when the runtime genuinely supports parallel processes, separate tool calls or independent agents.
- Examples of parallelizable work: reference/brief analysis alongside environment research; vehicle design specification alongside toolchain audit; independent material studies alongside scene layout; audio planning alongside visual development; separate environment zones or asset families when interfaces and scale are agreed.
- Keep dependency-bound stages ordered: design specification before final topology; mesh before UV/bake; rig before deformation tests; scene assembly before final lighting; final render before visual review; fixes before final acceptance.
- Define shared contracts before parallel work: units, scale, coordinate axes, naming, file formats, pivots, material conventions, colour management, version folders and delivery paths.
- Use separate output folders/branches/files for parallel contributors. Integrate and validate conflicts before merging.
- Never say “simultaneously” if work was actually sequential. If concurrency is unsupported, perform clearly named specialist passes in sequence and report that honestly.
- Do not spawn a large fixed team for every job. Allocate only the roles and tools the task needs.

## 5. Vehicle-specific quality gates
- Model the vehicle as a coherent designed object, not a body shell with disconnected decorative parts.
- Validate body proportions, wheelbase, track width, tyre clearance, wheel hubs, axle alignment, steering pivots, suspension travel, lights, glazing, doors, panel gaps and interior relationships.
- For animation, verify wheel rotation against travel distance, steering against path curvature, tyre contact, suspension response and continuity across the full timeline.
- Check front/rear/left/right/top/three-quarter and close-up views. Use wireframe and geometry diagnostics as supplements, never substitutes for visual review.
- A static render does not prove mechanical function; a rig does not prove physically accurate simulation.

## 6. Visual evidence and honesty
- If image input/vision is available, inspect actual rendered images and record the visible defects and fixes.
- If not, save multi-view render evidence and mark visual QA NOT TESTED. Numeric checks are structural QA only.
- Maintain before/after evidence and versioned editable source files.
- Do not call a model photorealistic or AAA solely because it has many polygons, materials or a successful render.
- Preserve previous project files; create a new version rather than silently overwriting source work.

## 7. Required delivery
Deliver the editable native project(s), scripts, design brief/specification, selected-tool audit, source/provenance manifest where applicable, multi-view renders, wireframe/topology evidence, material previews, animation/physics tests when relevant, defect log, export validation and subsystem status report.

## 8. Mandatory routing
Read this manual for every substantial vehicle/modeling request, whether or not the user supplied a reference. Read it alongside Manuals 49 and 58; add Manual 57 whenever the user requests original from-scratch work or regional environments. This manual establishes dual-mode support and task-based concurrency; it does not magically install tools, create agents or grant visual perception.

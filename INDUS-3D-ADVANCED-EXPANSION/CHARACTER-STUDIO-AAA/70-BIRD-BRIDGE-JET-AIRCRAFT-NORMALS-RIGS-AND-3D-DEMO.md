# Manual 70 — Bird, Bridge and Jet Aircraft: Normal Maps, Reference Research, 3D Demos and Rigging

## Purpose

This manual adds three distinct asset tracks to Indus 3D Studio: (1) birds and their biological bone rigs, (2) bridges and their structural systems, and (3) jet aircraft as nonfunctional visual/game/film assets with mechanically correct exterior articulation. Each track requires reference research, a real editable 3D demo when tools are available, material/normal-map work, and evidence-based QA.

This is a production workflow and reference guide. It does not mean that finished meshes, textures, animations or demo project files are already present. Never report an asset as created until its actual project files and outputs have been inspected.

## 1. Mandatory task routing

- Bird: read Manual 02 (species skeletons), Manual 07/11 (rigging and deformation), Manual 18 (natural environments), Manual 23 (reference comparison), and the creature, vegetation/environment, rigging, materials and visual-QA agent definitions as relevant.
- Bridge: read Manual 07 (mechanical rigs), Manual 20 (worlds/architecture), Manual 23 (reference comparison), Manual 24 (Blender QA), and architecture, civil-structure, world-building, materials and technical-art agents as relevant.
- Jet aircraft: read Manual 16 (vehicles/aircraft), Manual 26 (vehicle art), Manual 23 (reference comparison), Manual 24 (QA), and vehicle, hard-surface, materials, lighting, animation and technical-art agents as relevant.
- For all three, read Manual 05/06 for UV, baking and PBR, plus Manual 69 for tangent-space normal mapping. Use the actual installed tools and do not assume a plugin or application is available.

## 2. Reference research and evidence

Build a reference board before modeling. Record source URL, creator/organization, licence or usage terms, date accessed, view direction, scale clues and which visible features are confirmed versus inferred. Prefer multiple orthographic or near-orthographic views, detail photographs, structural diagrams and clearly licensed assets. Do not use a single attractive image as proof of unseen geometry.

**Bird reference set**
- Species identity and body proportions; front, side, back and three-quarter views.
- Beak profile, skull/eye placement, neck, torso, tail, wing planform, primary/secondary feather layering, legs, feet and talons/claws as appropriate to the species.
- Feather overlap and attachment direction; distinguish contour feathers, flight feathers and down where visible.
- Perching, standing, take-off, glide and landing pose references. Do not force one generic bird anatomy onto every species.

**Bridge reference set**
- Overall span, deck profile, support spacing, abutments, piers, foundations, bearings, joints, railings, expansion gaps and approach roads.
- Identify bridge family from evidence: beam/girder, arch, truss, cable-stayed, suspension or another documented type.
- Capture elevation, side, deck-level and underside views where available. Separate real structural members from decorative cladding.
- Use measured drawings or authoritative public engineering diagrams when available. Do not infer hidden load paths from a beauty photograph.

**Jet-aircraft visual reference set**
- Overall planform, nose/canopy, fuselage sections, wing sweep, tail arrangement, engine nacelle/exhaust exterior, landing-gear doors and wheel arrangement.
- Record panel boundaries, access panels, fasteners, control-surface gaps, material zones and weathering from licensed/public visual references.
- Keep the asset strictly a visual 3D model/animation prop. No operational aircraft design, performance calculations, weapon systems or functional construction instructions.

## 3. Normal-map and PBR requirements

Create separate material sets for each asset; do not bake one generic noisy purple texture and reuse it everywhere. A normal map encodes surface direction, not colour, dirt, lighting or height by itself.

**Bird materials**
- Feather normal detail should follow feather shafts, barbs and overlap direction; keep the large feather silhouette in geometry/cards/curves appropriate to camera distance.
- Use separate feather, beak, claw, skin/leg and eye materials. Avoid strong high-frequency noise that makes feathers look like scales.
- Keep normal intensity restrained on soft plumage; stronger detail may be appropriate for keratin beaks/claws.
- Use layered geometry and normal detail together; a normal map cannot create a feather silhouette.

**Bridge materials**
- Separate concrete, weathered concrete, steel, painted steel, corrosion, asphalt, stone and railing materials.
- Concrete normals: pores, formwork traces and fine aggregate; steel normals: subtle rolled/brushed direction, seams and fastener recesses; asphalt: fine aggregate and restrained wear.
- Do not bake major cracks, missing chunks or deep structural gaps into a normal map where silhouette/geometry is required.
- Avoid repeating obvious tile patterns across large bridge spans. Use world/object variation and decals where appropriate.

**Jet-aircraft materials**
- Separate painted composite/metal, bare metal, glass, rubber, tyres and exhaust-area exterior materials.
- Use subtle panel-line and fastener relief; avoid exaggerated grooves that make the aircraft look toy-like.
- Keep paint roughness and metallic response physically plausible and distinct from bare metal. Glass must not be represented by a normal map alone.
- Do not encode logos or markings from a reference as invented claims of real-world affiliation.

**Technical validation for every normal map**
1. Confirm tangent-space convention and the target renderer's green-channel convention.
2. Import as a non-colour/linear data texture, not sRGB colour.
3. Verify UV orientation, tangent basis, triangulation consistency and matching bake settings.
4. Inspect under a neutral rotating light and at grazing angles; check seams, skewing, gradients, inverted channels and projection artefacts.
5. Compare the high-poly source to the low-poly bake. Preserve geometry for major forms.
6. Test mipmaps and target resolution. A 16K label is not proof of a 16K source; inspect actual dimensions and file metadata.
7. Record texture dimensions, bit depth, file format, colour-space setting, channel convention and whether the map is seamless. Do not call a generated reference image a validated production normal map.

## 4. Bird skeleton, skinning and animation

Use a species-appropriate armature. Name bones consistently and keep left/right hierarchy symmetrical where the anatomy supports it.

Suggested rig groups:
- Root, pelvis/body, spine/chest and neck chain.
- Head and beak controls where facial motion is needed.
- Left/right shoulder or wing-root, upper wing, forewing and wrist/hand region; add secondary feather-control bones only when the mesh and animation budget justify them.
- Tail base and fan controls.
- Left/right upper leg, lower leg, ankle/foot and toe chains; adapt to the bird's actual leg anatomy.
- Optional eye and jaw controls only where the species requires them.

Weight the wing membrane/feather bases and body transitions carefully. Test folded wing, full extension, downstroke, upstroke, glide, landing and perched poses. Check shoulder volume, wrist folding, feather interpenetration, tail deformation, feet contact and root motion. Use corrective shape keys or helper bones only to solve observed deformation defects. Do not attach every feather to an unnecessarily dense control rig.

Animation demo should include a short, readable sequence: idle/perch, head look, wing fold/unfold, take-off preparation, wing cycle, glide and landing. Use a 60 FPS output target when requested; verify rendered frame count and metadata rather than merely setting a timeline rate. For example, a five-second 60 FPS export contains 300 frames.

## 5. Bridge structural assembly and optional motion rig

A bridge is not a biological skeleton. Organize it as a clear structural hierarchy/assembly graph: terrain and foundations, abutments, piers, bearings, primary girders/trusses/cables/arches, deck, barriers, lighting and modular accessories. Use object names and collections that expose the real assembly logic.

For a static bridge, keep the model rigid and validate intersections, support alignment, deck continuity, scale, collision and underside views. For a stylized or cinematic demonstration of controlled movement, use a mechanical control rig only for explicitly moving components (for example a drawbridge deck or movable span). Do not invent structural motion for a fixed bridge.

Create modular variants only when supported by the brief: span length, pier spacing, deck width, railing type and structural family. Keep repeated parts instanced where useful, but avoid a single repeated block mesh standing in for the complete bridge. Show close-up joints, bearings, connections and surface transitions.

## 6. Jet aircraft exterior model and control rig

Build a coherent exterior asset from multiple reference views. Prioritize silhouette and proportions before panel details. Keep the cockpit, fuselage, wings, tail, engine exterior, landing gear, doors and control surfaces as logically separated components where animation or material assignment requires it.

Use a non-operational animation/control rig for visual demonstrations:
- Main root and aircraft presentation control.
- Separate pivots for aileron-like, elevator-like and rudder-like exterior surfaces solely for animation/visualization.
- Landing-gear and gear-door presentation controls.
- Canopy open/close only when the design/reference supports it.
- Engine exterior rotation or exhaust visual effects only as a cinematic effect, not an engineering simulation.

Check pivot placement, local axes, parent hierarchy, object origins, transform application and motion limits. Test each control independently, then test combined animation for clipping and hierarchy errors. Do not provide or infer operational flight, propulsion, weapons or aircraft construction specifications.

## 7. Required editable 3D demo deliverables

When a compatible 3D runtime is available, create three separate editable demo scenes rather than one overcrowded showcase:

**A. Bird demo**
- Native project file, species reference board, clean mesh, UVs, separate material slots, normal maps, named armature, skin weights, action clips and rendered turntable.
- Required review poses: side neutral, front neutral, wing spread, wing folded, perched, take-off/glide pose.
- Include a bone-name/hierarchy screenshot or machine-readable rig report.

**B. Bridge demo**
- Native project file, reference board, modular structural parts, material/normal maps, assembly hierarchy, scale marker and renders from side, deck, underside and close-up connection views.
- Include a component manifest and collision/overlap check. Add a mechanical rig only if the selected bridge type is movable.

**C. Jet aircraft demo**
- Native project file, reference board, separated exterior parts, UVs, material/normal maps, pivot/control hierarchy, landing-gear presentation animation if required, and rendered front/side/top/three-quarter views.
- Include a clear statement that the asset is a nonfunctional visual model.

Use a separate output folder for each demo. Save source project, textures, renders, animation exports, manifest and QA report. Preserve the source project and create versioned checkpoints.

## 8. Visual and technical QA gates

Each asset receives PASS / PARTIAL / FAIL / NOT TESTED per criterion:
- Reference coverage and source/licence record.
- Silhouette and proportion match across multiple views.
- Geometry completeness and topology quality.
- UV coverage and normal-map bake integrity.
- Material response under neutral and target lighting.
- Rig hierarchy, pivot placement and deformation/motion tests.
- Export/re-import in the intended engine when available.
- Frame rate, frame count and playback checks for animation.
- File inventory and reproducible project-open test.

A beauty render alone cannot pass the model, normal-map, rig or export checks. Include evidence: actual filenames, dimensions, screenshots/renders, test output and known limitations. If Blender/UE5 or another required runtime is absent, mark the demo creation stage BLOCKED or NOT TESTED and provide a runnable project script only as a clearly labelled fallback.

## 9. Reference and documentation links

Use these as starting points; inspect the current page and licence/terms before using downloadable assets:
- LearnOpenGL — Normal Mapping: https://learnopengl.com/Advanced-Lighting/Normal-Mapping
- Blender Manual — Armatures: https://docs.blender.org/manual/en/latest/animation/armatures/index.html
- Blender Manual — UV Editing: https://docs.blender.org/manual/en/latest/modeling/meshes/uv/index.html
- Blender Manual — Baking: https://docs.blender.org/manual/en/latest/render/cycles/baking.html
- Unreal Engine — Skeletal Meshes: https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletal-meshes-in-unreal-engine
- Unreal Engine — Control Rig: https://dev.epicgames.com/documentation/en-us/unreal-engine/control-rig-in-unreal-engine
- NASA — Aircraft: https://www.nasa.gov/aeronautics/
- US Federal Highway Administration — Bridges: https://www.fhwa.dot.gov/bridge/
- Cornell Lab of Ornithology — All About Birds: https://www.allaboutbirds.org/

These links are research entry points, not blanket permission to copy assets. Verify each downloadable model, photo, texture and sound's own licence and attribution requirements.

## 10. Completion rule

Manual 70 is complete as documentation only when this file is present and indexed. The bird, bridge and jet demos remain separate production tasks until actual editable project files, textures, renders/animations and QA evidence have been created and checked. Never report the demos, bones or normal maps as finished merely because this manual exists.

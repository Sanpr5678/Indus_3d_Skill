# Manual 51 — Asset-First Production, Licensed Asset Acquisition and CPU-Aware Quality

## Purpose
This manual prevents the failure mode where every requested subject is assembled from a few primitive meshes and presented as a finished asset. It establishes an asset-first workflow: search the project's existing library, inspect legally reusable external assets, use specialized creation tools where available, and reserve procedural modeling for the parts it is good at.

A CPU-only or resource-limited machine changes resolution, preview strategy and simulation complexity. It does not justify replacing a detailed horse, human, tree, car or environment with a handful of cubes and cylinders.

## 1. Mandatory decision order
For each major requested asset, follow this order and record the decision:

1. **Existing project/library asset:** Search the entire workspace, archives, asset folders, installed content libraries and prior approved projects. Inspect actual files and previews; do not assume a file exists because a manual mentions it.
2. **Reusable licensed source asset:** Search accessible, reputable asset catalogs and repositories. Verify the exact asset's licence, attribution, redistribution and modification terms from its asset page or included licence file. Do not infer a whole site's licence from one asset.
3. **Specialist generator or authoring tool:** If an appropriate installed and controllable tool exists, use it for the relevant stage (for example character base generation, sculpting, vegetation authoring, CAD/vehicle surfaces, terrain, PBR texturing or real-time assembly).
4. **Procedural construction:** Use procedural methods for repeatable structures, modular architecture, terrain distributions, variation, foliage placement, details and optimization. For hero organic assets, procedural construction must include art-directed forms, not just primitive stacking.
5. **Manual modeling/sculpting:** Build missing custom parts with deliberate topology, proportions and detail. Use reference-led blockout and progressive refinement.

Do not stop after the first search result. For hero assets, compare multiple candidates or explain why no suitable reusable source was found.

## 2. Asset acquisition and licence gate
Before downloading or incorporating an external asset:
- Open the exact asset page and inspect the asset-specific licence.
- Record creator, asset title, source URL, licence name/version, attribution text, download date, modification status and redistribution permission.
- Check whether the licence permits commercial use, modification, redistribution and inclusion inside a downloadable Skill ZIP. These are separate questions.
- Check required attribution and include it in the project.
- Preserve the original licence/readme file alongside the asset.
- Do not bypass paywalls, access controls or download restrictions.
- Do not use assets with unknown, missing or incompatible licences in a distributable ZIP. They may be used only as temporary visual references when the source terms allow that use; otherwise do not download them.
- Never assume that a repository, model format, sample pack or hosting site gives every asset the same licence.

Create `ASSET_MANIFEST.csv` (or JSON if CSV is unsuitable) with columns:
`asset_id, subject, filename, creator, source_url, licence, attribution, commercial_use, modification_allowed, redistribution_allowed, original_or_modified, date_acquired, intended_use, verification_status`.

Allowed verification statuses: `VERIFIED`, `RESTRICTED`, `UNKNOWN`, `REJECTED`. Only VERIFIED assets may enter a redistributable project package, subject to their recorded conditions.

## 3. No primitive-only hero assets
Primitive meshes are allowed for blockout, collision, distant proxies and modular construction. They are not acceptable as the final hero asset when the user asked for a realistic detailed subject.

Reject as final:
- Human made from a sphere head, box torso and cylinder limbs without sculpted anatomy and face.
- Horse made from a barrel body and four cylinder legs.
- Car made from a box body, four wheels and flat windows.
- Tree made from a cylinder trunk and sphere canopy.
- Indian street made from repeated cubes, flat roads and generic props.

A hero asset must have subject-specific silhouette, primary/secondary forms, detail appropriate to camera distance, coherent materials and reference comparisons. If time or hardware prevents completion, deliver a clearly labelled blockout/WIP rather than pretending it is final.

## 4. Subject-specific asset strategy

### Human characters
- Search approved existing character libraries and base meshes first.
- Evaluate dedicated character-generation/creation tools if installed and controllable.
- Use a suitable base mesh only as a starting point; verify identity, anatomy, face, hands, feet, clothing, hair, topology, UVs, rig and deformation.
- Replace generic faces, identical body templates and repeated outfits with a new design brief and reference-led edits.
- If no suitable base asset/tool is available, create a detailed custom model in staged passes; do not substitute a primitive mannequin as a finished character.

### Horses
- Search for a correctly licensed equine base mesh or production-ready model before starting from scratch.
- Verify that the model is genuinely equine and inspect head, neck insertion, barrel, shoulder, topline, croup, leg joints, fetlocks, pasterns and hooves from multiple views.
- Check groom/mane/tail, coat markings, tack, rig and gait separately. A quadruped-looking mesh without correct equine anatomy is not acceptable.
- If only a generic quadruped is available, use it as a blockout, not as a final horse.

### Cars and vehicles
- Search for a licensed, suitable vehicle model or CAD-derived base where permitted.
- Check body surfacing, wheelbase, track, stance, glass, lamps, wheels, tyres, panel gaps, interior and material assignments.
- If the source is a glTF sample or demonstration model, verify its exact licence and whether it is a complete production asset or only a test fixture.
- Use custom modeling for missing or incorrect components; do not pass a simple box-on-wheels as a car.

### Trees and vegetation
- Prefer species-specific source assets, scanned bark/leaf references, or dedicated vegetation tools where available.
- Build species-correct branching, trunk taper, root flare, leaf morphology, crown silhouette and age/season variants.
- Use procedural systems for population, biome distribution and LODs, not to produce one generic green sphere for every species.
- Preserve high-detail source variants and generate optimized LODs from them.

### Indian environments
- Search regional architecture, material, street furniture and vegetation references before constructing a scene.
- Use reusable licensed building/prop/vegetation assets where suitable, but validate their region, climate, scale and style.
- Create a coherent regional kit rather than scattering random Indian-themed props.
- Use procedural placement for street blocks, terrain, utility networks, vegetation and set dressing while keeping hero buildings and landmarks art-directed.
- A complete scene needs foreground, midground and background depth, circulation, ground materials, region-appropriate planting, lighting and lived-in detail.

## 5. CPU-aware production — preserve detail, reduce preview cost
When GPU or memory is limited:
- Use low-resolution proxy geometry for layout and composition only.
- Keep a high-detail source asset separate from optimized preview/LOD copies.
- Use Eevee or another available lightweight preview renderer when appropriate; reserve expensive final settings for small test crops and final shots.
- Reduce preview samples, render resolution, texture loading and simultaneous open applications.
- Use texture atlases/UDIMs only when the pipeline and memory budget justify them.
- Bake expensive detail into normal, roughness and ambient-occlusion maps where appropriate and supported.
- Use instancing for repeated vegetation and props; avoid duplicating dense meshes.
- Generate LODs and impostors for distant assets; never use a distant LOD in a hero close-up.
- Simulate only the necessary region/time window; cache approved results.
- Save checkpoints before high-cost operations.

Do not claim CPU constraints make an asset high quality. Report the exact quality/performance trade-off and keep source detail available.

## 6. Asset inspection and integration gate
Before accepting an acquired model:
1. Inspect file format, dimensions, scale, orientation, pivots and object hierarchy.
2. Inspect mesh count, topology, normals, UVs, material slots and texture paths.
3. Check missing textures, broken links, embedded media and color-space assignments.
4. Inspect for non-manifold geometry, flipped normals, duplicate geometry and obvious intersections.
5. Verify skeleton, skin weights, animation clips and deformation for rigged assets.
6. Verify material appearance under neutral lighting.
7. Import into the target application/engine and inspect the result there.
8. Record fixes and preserve the untouched source copy.

Do not assume that successful download or import means production-ready quality.

## 7. Required source and deliverable structure
For substantial asset work, keep:
- `source/original/` — untouched source download or original project.
- `source/working/` — editable working copy.
- `textures/` — textures with meaningful names and color-space notes.
- `references/` — references and provenance notes.
- `licenses/` — exact asset licences and attribution.
- `exports/` — target-ready outputs.
- `reports/ASSET_MANIFEST.csv` — asset provenance and licence status.
- `reports/asset-inspection.md` — import, topology, material and rig checks.

Do not put restricted or unknown-licence files into a public/distributable ZIP. Report exclusions and keep local-only assets separate.

## 8. Acceptance gate and honest reporting
For every hero asset report:
- Existing asset search performed and result.
- External asset search performed and exact candidates reviewed.
- Licence status and redistribution decision.
- Tools detected, controllable and actually used.
- Whether the asset is source, modified, custom-built or a proxy.
- Reference views and inspection evidence.
- Visual quality status: BLOCKOUT, WIP, REVIEW or PASS.
- CPU/performance compromises and what detail was preserved.

A task is not complete because a model downloaded, imported or rendered once. It is complete only when the asset passes the subject-specific manuals and Manual 50, its provenance is documented, and the editable source and verified output are saved.

## 9. Mandatory rule for assistant responses
Do not tell the user that primitive code-generated shapes are the only possible route before checking existing project assets, licensed reusable models, specialist tools and accessible source libraries. Do not claim that a human has only eye assets, that no horse/character/car asset exists, or that a repository model is licensed until the exact source and licence have been inspected.

If network access, download capability, licence verification or a suitable tool is unavailable, state that specific blocker and continue with the best verified route. Never fabricate downloaded assets, licences, tools, renders or agent activity.

# Manual 66 — Real Asset Library, Discovery, Intake and Specialist Asset Pipeline

## Mission
Give Indus 3D Studio access to a usable, organised library of real production resources instead of relying on generic primitives or repeatedly rebuilding common materials and environment assets. The library may contain licensed/downloadable meshes, scans, textures, HDRIs, vegetation, sounds, reference packs and original procedural assets. This manual defines discovery, inspection, licensing, intake, integration and evidence. It does not claim that any external asset has already been downloaded or that a binary asset pack is included in this documentation commit.

## 1. Asset-first, but respect the brief
1. Parse the complete brief and prior corrections before searching.
2. Detect whether the user wants (A) licensed external assets, (B) original-from-scratch assets, or (C) a hybrid. Never download finished assets when the user explicitly says from scratch/no downloads; Manual 57 takes priority.
3. Search the current project, mounted folders, existing asset libraries and connected integrations first. Avoid duplicate downloads.
4. Search external catalogues only when network access and the relevant terms permit it.
5. Do not stop after finding a thumbnail. Inspect the actual downloadable file, formats, geometry, textures, rig, scale, dependencies, source and licence.
6. If a suitable asset cannot be accessed or its licence cannot be verified, mark it BLOCKED/REJECTED and move to another candidate or create an original replacement.
7. Never use a placeholder, low-poly proxy or thumbnail as a finished hero asset. Proxies are permitted for blockout, distant LOD and preview only.

## 2. Asset specialist agents
The lead producer should automatically delegate bounded tasks to actual supported subagents:
- **Asset Librarian** — searches existing project folders and catalogues, deduplicates candidates and records provenance.
- **Licence & Provenance Reviewer** — checks exact item-level licence, author, attribution, commercial-use, modification, redistribution and platform terms. This role must not assume that a site's general licence applies to every upload.
- **Model Inspector** — checks mesh completeness, topology, normals, scale, pivots, hierarchy, UVs, rig and file health.
- **Texture/PBR Inspector** — checks resolution, map set, colour space, bit depth, tiling, seams, normal convention and material compatibility.
- **Environment/Vegetation Curator** — selects region- and biome-appropriate plants, rocks, terrain, architecture and set dressing; avoids repeated generic assets.
- **Character/Rig Curator** — checks anatomy, topology, skeleton, skin weights, facial setup, clothing/hair and animation rights.
- **Audio Curator** — checks actual audio files, format, sample rate, channels, loops, metadata and licence; cue definitions are not sound files.
- **Asset Integration Specialist** — converts/imports assets, repairs paths, builds materials, sets scale/pivots/collisions/LODs and records changes.
- **Independent Asset QA** — rejects unsuitable or poorly integrated assets and verifies the final project.
Use only relevant roles. Launch real subagents through the host's supported mechanism; if unavailable, label work as sequential specialist passes. Never invent agents or search results.

## 3. Discovery sources — candidates, not blanket approvals
Search suitable catalogues by asset type and inspect each item's own download and licence page:
- **Poly Haven** — https://polyhaven.com/ — HDRIs, textures and 3D assets.
- **ambientCG** — https://ambientcg.com/ — PBR materials, textures and some 3D assets.
- **Sketchfab** — https://sketchfab.com/ — varied user-uploaded 3D models; item-level licence and downloadable status must be checked.
- **Fab** — https://www.fab.com/ — marketplace assets; check the exact listing, seller terms and applicable licence.
- **BlenderKit** — https://www.blenderkit.com/ — Blender-integrated assets; verify the item licence and account/plan restrictions.
- **CGTrader** — https://www.cgtrader.com/ — commercial and free 3D listings; verify the individual product terms.
- **TurboSquid** — https://www.turbosquid.com/ — 3D marketplace; verify the exact licence and permitted uses.
- **OpenGameArt** — https://opengameart.org/ — game art and audio; licences vary by item.
- **Kenney** — https://kenney.nl/assets — game-ready asset packs; inspect current pack terms and intended use.
- **Quixel / Megascans** — https://quixel.com/ — scan-based assets; check current Epic/Fab access, account, engine and redistribution terms before use.
- **Mixamo** — https://www.mixamo.com/ — character animation/rigging resources; verify current Adobe terms and whether the selected character/animation may be used in the intended project.
- **Official software sample libraries** — Blender Studio, Epic sample projects, engine samples and vendor demo packs. Check each sample's distribution and reuse conditions.

A catalogue name is not a licence. A free download is not automatically commercial-use, redistributable or suitable for a shipped game. Do not scrape, bypass sign-in, evade paywalls or circumvent download restrictions. Use official download paths and respect access controls.

## 4. Required asset categories
Build the library progressively from actual inspected assets. Prioritise the user's current project needs:
1. **PBR/materials:** concrete, asphalt, soil, sand, rock, snow, water, bark, foliage, wood, metal, glass, ceramic, fabric, leather, rubber, paint, road markings and decals. Prefer complete, correctly labelled map sets where available: base colour, roughness, metallic, normal, height/displacement, AO and opacity/transmission as appropriate.
2. **Environment:** rocks, cliffs, ground cover, grass, shrubs, flowers, trees, roots, fallen logs, debris, terrain details, modular buildings, doors, windows, roofs, street furniture, road props, signs and interiors.
3. **Characters/creatures:** licensed base meshes, clothing, hair/groom, accessories, facial resources, skeletons and animation clips only when the licence permits the intended use. Preserve original author/source metadata.
4. **Vehicles/transport:** wheels, tyres, rims, interiors, mechanical visual components, trains, aircraft, boats and ships. Inspect scale, pivots, moving parts and material slots. Do not mistake a static model for a functional rig.
5. **Lighting/reference:** HDRIs, sky resources, photographic references and scan data, with source and usage rights recorded.
6. **Audio:** ambience, Foley, footsteps, animals, weather, water, vehicles, UI and cinematic sounds. Record whether each file is a recording, generated original, licensed library file or placeholder.
7. **Original procedural library:** Geometry Nodes/Houdini/engine-generated assets authored by Indus, including reusable trees, rocks, road pieces, architecture modules and material generators. Record source project and generation parameters.

## 5. Repository/project folder convention
Create these folders in the user's project or asset-library root when the runtime can write files. Do not assume this documentation repository is the user's production asset store:
```text
IndusAssetLibrary/
  00-INBOX/
  01-APPROVED/
    Materials/
    Textures/
    HDRI/
    Vegetation/
    Rocks-Terrain/
    Architecture/
    Props/
    Vehicles/
    Characters/
    Animation/
    Audio/
    Reference/
    Procedural-Originals/
  02-REJECTED/
  03-LICENSES-AND-ATTRIBUTION/
  04-MANIFESTS/
  05-PREVIEWS/
  06-CONVERSION-CACHE/
  07-REPORTS/
```
Keep downloaded originals immutable in the approved source folder. Put converted/optimised derivatives in a separate cache/output folder. Never overwrite the original download. Store project-relative paths where possible and make missing external dependencies visible.

## 6. Mandatory asset manifest
Create or update `04-MANIFESTS/asset-manifest.csv` (or JSON) for every approved asset. Required fields:
- stable asset_id and human-readable name
- category, tags, biome/region/use case
- author/creator and source catalogue
- exact item URL and download date
- original filename, file size and SHA-256 checksum
- licence name/version and exact licence URL or item terms snapshot
- commercial-use, modification, attribution and redistribution status
- attribution text and required notices
- original format, converted formats and conversion notes
- texture maps/resolutions, mesh count, triangle count and material count where applicable
- rig/animation status, scale, units, pivot and dependencies where applicable
- inspection status, integration status, QA status and evidence paths
- reviewer and approval date
Do not mark licence fields as approved until the exact asset's terms have been checked. Keep licence text/screenshots or a dated local record when terms allow. If redistribution rights are unclear, do not include the asset in a shared ZIP or public repository.

## 7. Intake and inspection gate
For each candidate:
1. Record its exact source and licence before download.
2. Download only through the official permitted route.
3. Scan/archive-inspect the file safely; reject unexpected executables, scripts or suspicious embedded content. Do not execute untrusted files.
4. Verify archive integrity and list contents before extraction.
5. Inspect model formats and dependencies. Open in the intended DCC/engine where possible.
6. Check geometry, normals, non-manifold edges, UVs, material slots, missing texture paths, scale, orientation, pivots, hierarchy, rig and animation.
7. Inspect textures at 100% and close camera distance. Check resolution, channel packing, colour space, bit depth, normal orientation, tiling and visible seams.
8. Render a neutral material preview and a target-lighting preview. Inspect front, side, rear, top and three-quarter views for models where relevant.
9. Reject assets with broken topology, missing dependencies, misleading previews, unsuitable quality, unclear provenance or incompatible terms.
10. Record all fixes and preserve the unmodified original.

## 8. Import, conversion and integration
- Prefer native formats where practical; retain original source and record every conversion.
- Use FBX/glTF/USD/OBJ/WAV/FLAC/PNG/EXR or other formats only when the receiving application supports the required features. Do not assume format conversion preserves rigs, materials, animation or metadata.
- Validate units, axes, scale, origin, pivot, naming, hierarchy, material slots, texture paths and animation frame rate after import.
- Rebuild materials when source shaders are unsupported; record the remapping and compare the result.
- Generate LODs, collision proxies, texture derivatives and compressed audio as separate outputs. Preserve hero-resolution sources.
- Deduplicate by checksum and semantic inspection, not filename alone.
- Do not silently replace an asset with a visually similar one. Record substitutions in the manifest and RTM.

## 9. Automatic task-to-asset routing
- **Car/cinematic:** body/interior/wheel resources, road/asphalt/tyre materials, HDRIs, city/track dressing, rain/wetness resources and licensed audio; then vehicle specialist, material, lighting and QA passes.
- **Human/horse/creature:** base mesh, topology, rig, hair/fur, clothing/tack and permitted animation resources; then anatomy, retopology, rig/deformation, lookdev and QA.
- **Forest/jungle:** species-specific trees, shrubs, ground cover, bark/leaf materials, rocks, terrain and biome ambience; check ecological/region coherence and variation.
- **Indian/international city:** regional architecture modules, roads, signage, vegetation, street props, vehicles and local environmental cues; avoid mixing unrelated regional assets.
- **Mountain/coast/sea/ship:** geology, terrain, rocks, vegetation, water materials, vessels, harbour props, sky/HDRI and environment audio.
- **PBR/lookdev:** build a curated material set with complete map metadata, consistent scale and neutral preview scenes.
- **Audio-rich scenes:** acquire or create actual playable audio files and event metadata; audition and test in target runtime.

## 10. Original asset fallback
If no suitable legal asset is available, or the user requests original-from-scratch work:
1. Assign the relevant original-model, material, texture, rig, environment or audio specialists.
2. Build original geometry and procedural/material resources with available tools.
3. Use references for broad visual research only; do not trace or clone protected models, textures, maps or audio.
4. Keep source project, generation scripts/nodes and editable files.
5. Label the asset ORIGINAL, MODIFIED-LICENSED, or IMPORTED-LICENSED in the manifest.
6. Do not disguise a proxy or generic primitive as a finished asset.

## 11. Asset quality score and hard rejection rules
Score each candidate 0–5 for: visual fidelity, technical integrity, texture quality, editability, compatibility, documentation/provenance and task fit. A high average cannot override a failed licence or broken critical component.
- **PASS:** licence verified, source recorded, files inspectable, task fit demonstrated, integration and required QA passed.
- **CONDITIONAL:** suitable for a limited role (e.g. distant LOD/proxy) with restrictions documented.
- **REJECT:** unclear rights, broken/missing files, malware suspicion, misleading listing, severe technical defects or incompatible use.
- **NOT TESTED:** the runtime could not inspect/open/test it. Never report as PASS.

## 12. Final report
For every asset-library task, report:
- catalogues and project folders actually searched
- candidate assets found and exact item links
- downloaded assets versus candidates only
- licence decisions and attribution requirements
- manifest path and count of approved/rejected/unverified assets
- original source files and converted derivatives
- import/preview/rig/material/audio tests actually run
- missing categories, blockers and next acquisition priorities
- confirmation that no original source files were overwritten

The Skill documentation is not itself an asset library. A real library exists only when actual binary assets, manifests, licences and QA evidence are present in the production project.

## 13. Relationship to existing manuals
Use this manual with Manuals 17, 19, 22, 25–27, 32–36, 39, 41–43, 49–54, 57–59 and 65 as relevant. Manual 57 overrides external asset acquisition when the user explicitly requires original-from-scratch work. Manual 51 remains the general asset-first policy; Manual 66 supplies the operational catalogue, intake, folder, manifest and integration detail.

# 19 — Tree Biology, Species Recognition, Procedural Modeling and Tree Textures

## Purpose

This manual teaches the assistant to understand trees as living organisms before building them as 3D assets. A convincing tree is not a generic trunk with repeated green balls. Its silhouette, trunk taper, branch hierarchy, crown density, leaf arrangement, bark, roots, age, habitat and seasonal state must agree with the selected species.

Use this manual for individual hero trees, forests, orchards, jungles, parks, street trees, dead trees, stylized vegetation and procedural vegetation systems. Blender and Unreal Engine 5 remain the core tools; SpeedTree and Houdini are optional specialist tools.

## 1. Tree recognition: identify before modeling

Never identify a species from one photograph or one feature alone. Compare several clues:

- Overall silhouette and crown architecture.
- Trunk form, bark colour, plate/scale/furrow pattern and buttress roots.
- Leaf type: broad simple leaf, compound leaf, needle, scale or frond.
- Leaf margin, tip, base, venation, size and surface.
- Leaf arrangement on the twig: alternate, opposite or whorled.
- Branching pattern, twig shape, buds, flowers, fruit, cones and seeds.
- Habitat, climate, soil, elevation, water availability and geographic range.
- Seasonal state: new growth, full leaf, flowering, fruiting, autumn colour or leafless dormancy.

A single tree can vary with age, pruning, competition, drought, wind exposure and growing conditions. Treat field identification as evidence-based rather than guessing from a common name.

### Major tree and tree-like groups

| Group | Recognition cues | Modeling implications |
|---|---|---|
| Deciduous broadleaf | Broad leaves; many species shed leaves seasonally | Build leaf-on and leaf-off variants; show species-specific branching |
| Evergreen broadleaf | Broad leaves retained across seasons, with gradual leaf turnover | Dense layered canopy; avoid conifer needle geometry |
| Conifer | Needles or scales, often cones; many have strong central leaders | Whorled/spiral branch systems, needle clusters or scale sprays |
| Palm | Large crown of fronds, often a single unbranched stem | Frond rachis and leaflets; do not model it like a broadleaf tree |
| Cycad | Stiff pinnate crown around a stout trunk; ancient gymnosperm lineage | Rigid radial leaf crown and strong leaf bases |
| Tree fern | Fibrous trunk and large fronds | Frond-based silhouette; no ordinary woody branch network |
| Mangrove | Species-dependent prop roots, pneumatophores or exposed root systems | Model root adaptation to tidal mud/water and correct habitat |
| Banyan / strangler fig | Aerial roots can descend and become supporting trunks | Multi-trunk growth and hanging root systems |
| Bamboo | A woody grass, not a tree | Segmented culms, nodes and clumping/running rhizomes; classify separately |

### Crown and growth-form library

Build different architectural silhouettes, not one repeated tree preset:

- Conical / pyramidal: strong leader, lower branches often wider than upper branches.
- Columnar: narrow crown and upright branch angles.
- Spreading / rounded: broad lateral crown with distributed scaffold limbs.
- Vase-shaped: main limbs rise outward, creating an open centre.
- Umbrella / flat-topped: broad upper crown, often shaped by species or pruning.
- Weeping: flexible descending branchlets and gravity-draped foliage.
- Multi-stem / coppice: multiple trunks emerging from the base.
- Open savanna crown: widely spaced limbs, sparse foliage and strong trunk character.
- Dense rainforest crown: layered foliage, competition-driven height and irregular gaps.
- Dead / snag: broken leader, missing limbs, exposed heartwood and sparse remnants.

### Species reference shortlist for varied production

Use these as starting study subjects, not as universal templates:

- Neem — compound pinnate leaves, irregular spreading crown; common South Asian street/yard tree.
- Mango — dense evergreen broadleaf crown, heavy scaffold limbs and leathery leaves.
- Banyan — massive spreading crown, aerial prop roots and multiple supporting columns.
- Peepal / sacred fig — heart-shaped leaves with long drip tips and a broad crown.
- Gulmohar — wide umbrella-like crown and bipinnate leaves; strong flowering-season colour.
- Sal and teak — large forest broadleaf trees with distinct leaf and trunk character.
- Coconut and date palms — crown of long pinnate fronds and unbranched trunks; do not merge their silhouettes.
- Deodar / cedar and pine — conifer silhouettes, needle clusters and cone-bearing structures.
- Birch — pale bark and fine branching; useful for high-contrast bark studies.
- Oak and maple — varied crown forms, distinctive leaves and branching; species differ greatly.

For each named species, collect at least: whole-tree view, trunk/bark close-up, leaf-on-twig view, leaf underside, branching close-up, root/base view, and seasonal or fruit/flower view when relevant. Verify the exact species and geographic form before treating a reference as authoritative.

## 2. Tree biology and growth logic

### Main anatomical systems

1. Root system: structural roots, lateral roots, fine absorbing roots, root flare and species-specific aerial/prop/buttress roots.
2. Root collar: transition between root system and trunk; avoid a straight cylinder simply entering the ground.
3. Trunk: wood cylinder with taper, flare, scars, knots, bark and possible buttressing.
4. Leader: dominant upward stem in species with strong apical dominance.
5. Scaffold branches: major limbs attached to the trunk.
6. Secondary and tertiary branches: progressively finer branching hierarchy.
7. Twigs: newest growth carrying buds and leaves.
8. Buds: terminal and lateral buds determine future extension and branching.
9. Foliage: leaves/needles/fronds attached according to species-specific phyllotaxis.
10. Reproductive structures: flowers, fruits, cones or seeds, where relevant.

### Growth rules that should influence the model

- Apical dominance: the active terminal bud can suppress nearby lateral growth. Model a stronger leader where the species exhibits it; do not force it on naturally spreading forms.
- Phototropism: shoots tend to orient toward available light. Crowns become asymmetric around obstacles and competing trees.
- Gravitropism: roots and shoots respond differently to gravity; hanging/weeping branches are an architectural trait, not random downward noise.
- Branch hierarchy: primary limbs support secondary branches, which support smaller branches and twigs. Every branch should have a plausible parent connection.
- Branch taper: diameter reduces from parent to child and along each branch. Abrupt constant-width tubes look artificial.
- Branch insertion: branches emerge from plausible nodes and attachment zones; avoid perfect radial spacing.
- Crown competition: shaded inner/lower branches may be sparse or die back; exposed outer crown tends to carry more foliage.
- Age: young trees have simpler architecture; mature trees have thicker scaffold limbs, larger trunks, scars, deadwood and complex crowns.
- Wind and loading: prevailing wind, snow, fruit load and gravity can influence lean and branch curvature.
- Wound response: broken or pruned limbs create collars, scars and altered growth; do not place clean circular cuts everywhere.

Do not claim that a single fractal equation reproduces real tree biology. Procedural rules create controllable approximations; references and manual art direction are still required.

## 3. Branching architecture and fractal logic

Use a hierarchical branch graph:
- Level 0: trunk and leader.
- Level 1: primary scaffold branches.
- Level 2: secondary branches.
- Level 3: tertiary branches.
- Level 4+: twigs and fine shoots, only as needed for camera distance.

For each child branch, derive its origin, direction, length, radius, curvature and rotation from its parent plus controlled species-specific variation.

Useful controls:
- Branch count per parent and branch distribution along parent length.
- Branch insertion angle and azimuth.
- Length and radius reduction per generation.
- Taper curve and tip sharpness.
- Curvature, droop, twist and directional bias.
- Apical dominance strength and leader continuation probability.
- Branch whorls or spiral phyllotaxis where appropriate.
- Collision avoidance and crown envelope.
- Random seed for reproducible variants.

Use fractal branching as a structural guide, not as a mandate for identical self-similarity. Real trees contain asymmetry, missing limbs, local damage, growth competition and species-specific exceptions.

### L-system and procedural grammar

A simple L-system can describe repeated branching symbols, but production systems should expose parameters and support manual overrides. Keep the grammar species-specific. Do not use the same branching angle, segment count or leaf placement for every species.

A production generator should support:
- Deterministic seed and reproducible output.
- Per-species parameter presets.
- Artist-editable curves and branch pruning.
- Growth stages and seasonal variants.
- Collision checks and ground/root placement.
- Density controls for near, mid and far assets.
- Export of source curves, branch meshes and foliage instances separately.

## 4. Procedural tree modeling workflow

### Blender

1. Gather and label reference views; define species, age, season, target camera and platform.
2. Block the whole silhouette with trunk and primary limbs only.
3. Check proportions from front, side, back and three-quarter views.
4. Create trunk/branch curves with radius taper and smooth junctions.
5. Add secondary branches according to the species branching architecture.
6. Build leaves, needles, fronds, cones or flowers as separate reusable assets.
7. Place foliage with species-specific phyllotaxis and canopy density masks.
8. Add controlled variation: branch length, leaf rotation, colour, scale and local gaps.
9. Add roots, buttress, scars, knots, deadwood and ground transition.
10. Build LODs and billboards/impostors only after the hero silhouette reads correctly.
11. Save generator controls, random seed and editable source geometry.

Use Geometry Nodes for curve-based generation, point distribution, instancing, attribute-driven variation and procedural masks. Keep source geometry editable. Avoid realizing every instance unless unique per-instance geometry operations require it.

### Unreal Engine 5

- Import validated tree meshes, material sets, LODs and collision data.
- Use Foliage Mode or PCG for distribution, with slope, height, biome, moisture, distance and exclusion masks.
- Use instanced foliage for repeated assets; reserve unique actors for hero trees or interactive trees.
- Validate shadow, Nanite/foliage path, WPO bounds, material complexity and target platform on the installed UE version.
- Keep wind response coherent between trunk, large limbs, small branches and leaves.
- Use density/LOD transitions to prevent visible popping and sudden canopy changes.

### Optional specialist tools

- SpeedTree: procedural branch/leaf generation, manual curve refinement, growth stages, wind and LOD workflows.
- Houdini: procedural branching, terrain-aware distribution, simulation and large-scale vegetation generation.
- Substance 3D Designer/Painter: bark and leaf material authoring, masks, weathering and texture variation.
- Gaea / World Creator: terrain context and biome masks for vegetation placement.

## 5. Tree texture and PBR material library

Do not use one generic brown bark material for every species. Build material families with real reference variation.

### Bark material maps

Recommended texture set where the target renderer supports it:
- Base Color / Albedo: bark hue and value variation; avoid baked lighting.
- Roughness: broken by species, moisture, age, lichen and polished contact zones.
- Normal: medium-scale ridges, plates, cracks and fine surface grain.
- Height / Displacement: deeper fissures and plates for close-up hero assets; keep restrained for game assets.
- Ambient Occlusion: only as a controlled baked/contact contribution when appropriate; do not double-darken with real-time AO.
- Optional masks: moss, lichen, wetness, exposed wood, damage and material blending.

Bark pattern families:
- Deep longitudinal furrows (some mature oaks and other species).
- Scaly or plated bark (species-specific).
- Smooth pale bark with horizontal marks (birch-like reference).
- Fibrous or stringy bark.
- Flaking/papery bark.
- Ringed or segmented palm trunk.
- Corky or spongy bark.
- Buttress-root transition and exposed root bark.

### Leaf / needle / frond material maps

- Base Color: subtle natural hue variation; avoid neon green and uniform saturation.
- Opacity / Mask: clean leaf silhouette; check alpha sorting and mipmaps.
- Two-sided shading: leaves are thin and should transmit light appropriately.
- Normal: veins and gentle curvature, not noisy stone-like bumps.
- Roughness: waxy, leathery, dusty or soft surfaces depending on species.
- Subsurface / transmission: restrained backlighting through thin leaf tissue.
- Wind mask: vertex colours or texture channels separating petiole/base, midrib and flexible blade.
- Seasonal variants: fresh spring, mature summer, dry/autumn, leafless winter, flowering or fruiting.

### Texture production and resolution

- Use real photo references with permission and clear attribution/licensing.
- Remove baked highlights and shadows from albedo when making tileable materials.
- Create seamless bark tiles only when needed; hero trunk assets may use unique UVs and hand-authored masks.
- Use trim sheets, tileable materials, decals and vertex blending strategically.
- Pack masks only when the target engine's channel convention is documented.
- Set texel density according to camera distance and platform; do not give every distant tree 4K textures.
- Test mipmaps, compression, alpha coverage, normal-map format and colour-space settings in the actual engine.

## 6. Noise displacement and procedural surface detail

Use noise at multiple scales, each with a clear purpose:
- Large scale: trunk irregularity, broad bends, root flare and crown silhouette.
- Medium scale: bark ridges, branch undulation, knot distribution and leaf clumps.
- Fine scale: bark grain, small cracks and leaf surface breakup.

Displacement must follow the underlying form. Use masks to reduce distortion near branch junctions, leaf attachment points and silhouette-critical areas. Never apply identical high-amplitude noise to every axis; it creates melted or coral-like trees.

## 7. Weathering and age

Add weathering according to exposure and species:
- Moss/lichen in damp, shaded or slow-drying zones.
- Dust and dry deposits on exposed horizontal surfaces.
- Dark wetness near water paths and persistent damp areas.
- Sun bleaching on exposed bark.
- Scratches, scars, knots, cracks and broken branch stubs.
- Root exposure and soil staining near the base.
- Dead branches and canopy gaps appropriate to tree age and health.

Use slope, curvature, height, exposure, moisture and world-space masks as starting signals, then art-direct them. Avoid uniformly painting moss around the whole trunk.

## 8. Foliage placement and instancing

Foliage should be attached to twig/branch structure, not scattered as random spheres.

- Follow leaf arrangement: alternate, opposite, whorled, spiral or clustered as the species requires.
- Use correct leaf scale and orientation relative to the petiole and light.
- Create leaf clusters or needle bundles from reusable meshes/cards.
- Vary size, rotation, hue and density within a restrained biological range.
- Keep gaps in the canopy so the branch structure remains readable.
- Use multiple foliage prototypes and random seeds to avoid repeated clones.
- Use instancing for forests; use unique geometry only for hero trees or close-up shots.
- Keep a clear distinction between a leaf card, a leaf cluster and a complete canopy clump.

## 9. Wind simulation and tree motion

Wind should travel through a hierarchy, not move the whole tree as one rigid object.

- Root/trunk: very low movement; large mature trunks remain comparatively stable.
- Main limbs: small delayed bending.
- Secondary branches: greater motion and phase lag.
- Fine twigs: more responsive motion.
- Leaves: flutter and local rotation with restrained high-frequency motion.
- Use vertex weights or masks to control influence from fixed base to flexible tips.
- Combine broad gusts with smaller variation; avoid constant sine-wave synchrony.
- Account for species stiffness, tree height, branch length, wind direction and gust intensity.
- Test bounds/culling in UE5 when using World Position Offset.
- For close cinematic work, use rigged branches, simulation or authored animation where material WPO is insufficient.

## 10. Forests, biomes and distribution

Do not scatter every species uniformly. Define a biome palette and ecological layers:
- Canopy trees.
- Sub-canopy and understory trees.
- Shrubs and saplings.
- Ground cover, grasses, ferns and fallen leaves.
- Deadwood, roots, rocks and soil.

Distribution masks can use terrain height, slope, aspect, moisture, sunlight, distance to water, soil type, path clearance and human-use zones. Add clustered patches, gaps, age variation and species competition. Match the tree species to the climate and habitat of the scene.

For South Asian environments, research the actual local biome and season before choosing neem, banyan, peepal, mango, sal, teak, gulmohar, coconut or other species. Do not put all of them into one forest without ecological reason.

## 11. Lighting and the environment effects stack

Tree scenes may also use the natural-environment systems from Manual 18. Apply them purposefully:

- Ambient occlusion: contact depth in roots, branch intersections and dense foliage; avoid black halos.
- Water refraction: correct for the water body and camera; foliage reflections and shoreline context matter.
- Caustics: use only when light passes through/reflects from water and the scene benefits from it.
- Subsurface scattering: restrained leaf backlighting; avoid waxy/plastic foliage.
- Volumetric light: atmospheric shafts through canopy gaps; density should preserve scene readability.
- Global illumination: indirect bounce from ground, trunks and foliage; validate cost and temporal stability.
- Depth of field: use for cinematic focus, not to hide weak modeling.
- Color grading: preserve believable leaf greens and bark hues; avoid a single orange/teal grade that destroys species colour.
- PBR materials: consistent roughness, normals, opacity and transmission across all tree parts.

## 12. LOD, optimization and delivery

Create tiered assets based on screen size and gameplay:
- Hero tree: detailed trunk, visible branch hierarchy, unique bark variation, leaf geometry and close-up QA.
- Mid-distance tree: simplified branches, clustered foliage, reduced material count and controlled texture resolution.
- Far tree: efficient canopy representation, impostor/billboard or suitable engine-supported representation.
- Forest population: instanced placement, density controls, streaming and occlusion strategy.

Validate:
- Silhouette at target camera distances.
- No floating leaves or disconnected branches.
- Correct branch taper and parent-child junctions.
- No repeated obvious clumps or identical tree clones.
- Texture seams, mipmaps, alpha sorting and normal orientation.
- Wind motion, deformation bounds and collision.
- LOD transitions, shadow cost, overdraw, memory and frame time on target hardware.
- Root-to-ground contact and correct scale.
- Species and seasonal consistency.

Deliver editable Blender source, generator parameters/random seed, texture maps and licences/credits, exported engine assets, material setup notes, LOD/collision notes and a QA report. Never claim a texture pack or model is included if only a web reference link exists.

## 13. Visual reference board

These are reference photographs/diagrams for observation, not ready-to-use game textures. Open the source page to inspect the full image, creator and licence before reuse.

### Crown silhouette and tree form

![Live oak crown shape diagram](https://commons.wikimedia.org/wiki/Special:FilePath/Tree_shape_diagram_for_live_oak.jpg)

Source: [Tree shape diagram for live oak — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Tree_shape_diagram_for_live_oak.jpg). Use it to study crown spread versus height, not as a universal oak template.

### Bark and trunk surface

![Oak bark close-up](https://commons.wikimedia.org/wiki/Special:FilePath/Oak_bark.jpg)

Source: [Oak bark — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Oak_bark.jpg).

![Oak bark texture close-up](https://commons.wikimedia.org/wiki/Special:FilePath/Oak_tree_bark_texture.jpg)

Source: [Oak tree bark texture — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Oak_tree_bark_texture.jpg), CC0.

### Root architecture

![Banyan root system](https://commons.wikimedia.org/wiki/Special:FilePath/Banyan_tree_root_system.jpg)

Source: [Banyan tree root system — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Banyan_tree_root_system.jpg).

![Rainforest buttress roots](https://commons.wikimedia.org/wiki/Special:FilePath/Buttress_Roots_%285156251514%29.jpg)

Source: [Buttress Roots — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Buttress_Roots_(5156251514).jpg), CC BY 2.0.

### Species and growth-form reference

- [Banyan tree, aerial roots and canopy — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Banyan_tree_(Ficus_benghalensis).JPG)
- [Baobab branching reference — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Baobab_tree_branches.jpg)
- [Pine bark texture — Wikimedia Commons](https://commons.wikimedia.org/wiki/File:BARK_OF_PINE_TREE.jpg)
- [Tree identification features — Texas A&M Forest Service](https://texastreeid.tfs.tamu.edu/content/howToID/)
- [Tree identification guide — University of Florida IFAS](https://ask.ifas.ufl.edu/publication/FR296)

Image attribution and licensing must be retained when images are redistributed. For the repository's long-term stability, prefer adding locally stored, properly licensed image files in a future dedicated reference-assets folder; these embedded source links do not add binary texture files to the repository.

## 14. Technical references

- Blender Geometry Nodes introduction: https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/introduction.html
- Blender Geometry Nodes instances: https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/instances.html
- Epic — World Position Offset material functions: https://dev.epicgames.com/documentation/en-us/unreal-engine/world-position-offset-material-functions-in-unreal-engine
- Epic — Nanite foliage and skinning: https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-foliage
- SpeedTree modeling approach: https://docs.unity.com/en-us/speedtree-modeler/10/modeling-approach
- SpeedTree growth: https://docs.unity.com/en-us/speedtree-modeler/10/growth
- Texas A&M Forest Service tree identification: https://texastreeid.tfs.tamu.edu/content/howToID/
- University of Florida IFAS — How to Identify a Tree: https://ask.ifas.ufl.edu/publication/FR296

Check documentation against the exact installed software version before implementation.


## 15. Downloadable texture and production resource library

The links below are direct asset pages where the artist can select a resolution and download the maps. They are external resources, not files bundled into this Git repository. The listed ambientCG and Poly Haven assets are CC0 according to their asset pages; still retain a small local asset manifest with the exact source URL, asset name, download date and licence for project tracking.

### Bark PBR texture downloads

- [ambientCG — Bark 001](https://ambientcg.com/view?id=Bark001): bark material; 1K/2K/4K JPG and PNG ZIP options. CC0. Good lightweight starter bark set.
- [ambientCG — Bark 002](https://ambientcg.com/view?id=Bark002): dark/smooth tree wood bark variation. CC0.
- [ambientCG — Bark 004](https://ambientcg.com/view?id=Bark004): light/smooth bark variation. CC0.
- [ambientCG — Bark 014](https://ambientcg.com/view?id=Bark014): photogrammetry bark surface; 1K/2K/4K/8K options. CC0.
- [ambientCG — Bark 015](https://ambientcg.com/view?id=Bark015): layered, rough, aged bark; 1K/2K/4K/8K options. CC0.
- [ambientCG — Bark 016](https://ambientcg.com/view?id=Bark016): mossy bark surface; choose resolution based on memory and platform. CC0.
- [Poly Haven — Tree Bark 03](https://polyhaven.com/a/tree_bark_03): high-detail bark material with AO, diffuse/base colour, displacement, normal and roughness maps; CC0. The full download is large, so do not add it to the core Skill ZIP by default.

### Leaf and foliage texture downloads

- [ambientCG — Leaf 001](https://ambientcg.com/view?id=Leaf001): leaf material set; 1K/2K/4K options. CC0.
- [ambientCG — Leaf Set 004](https://ambientcg.com/view?id=LeafSet004): green leaf surface/leaf set. CC0.
- [ambientCG — Leaf Set 027](https://ambientcg.com/view?id=LeafSet027): green and autumn-coloured leaf set; 1K/2K/4K/8K options. CC0.

### What to download for a practical starter kit

For a compact first tree-texture library, download:
1. Bark 001 at 2K JPG for a general bark material.
2. Bark 014 or Bark 015 at 2K JPG for a more detailed bark variation.
3. Leaf 001 at 2K JPG for leaf surface study.
4. Leaf Set 027 at 2K JPG for leaf colour/seasonal variation.
5. Tree Bark 03 from Poly Haven only when a close-up hero tree needs its higher-detail map set.

For game foliage, a leaf surface texture is not automatically a usable leaf-card asset. The artist may still need to create a clean alpha silhouette, correct pivot, two-sided material, leaf-card mesh, normal map and wind vertex mask. Check whether the downloaded asset actually includes opacity/alpha before relying on it.

### Expected map setup

| Map | Blender | Unreal Engine 5 |
|---|---|---|
| Base Color / Diffuse | Principled BSDF Base Color; sRGB | Base Color; sRGB |
| Roughness | Principled BSDF Roughness; Non-Color | Roughness; Linear/Non-Color |
| Normal | Normal Map node into Normal; Non-Color | Normal Texture Sample into Normal; Normal map compression |
| Height / Displacement | Displacement node; use suitable geometry/microdisplacement settings | Height/displacement workflow appropriate to the material and engine version |
| Ambient Occlusion | Use sparingly as a controlled shading contribution | AO input or documented packed-mask channel |
| Opacity / Alpha | Principled Alpha with correct blend mode | Opacity Mask for cutout foliage, with masked blend mode |
| Leaf transmission | Principled BSDF Subsurface/Translucent approach appropriate to render engine | Two-sided foliage shading / subsurface profile as appropriate |

Never connect every downloaded map blindly. Inspect its filename, channel meaning, colour space, bit depth and normal convention first. A packed ARM/RMA texture is not the same as three independent greyscale maps; unpack or route channels correctly.

### Size and repository policy

- Keep large binary texture archives outside the core Skill ZIP by default, so the source repository stays within upload limits.
- Store the resource URLs and licences in this manual; let the artist download only the maps needed for the current tree.
- If a small redistributable starter pack is later committed, keep it in a separate `TREE-TEXTURE-STARTER/` folder, include original licence/attribution files, and check the repository size before committing.
- Do not copy or redistribute an asset merely because its page is viewable. Follow the asset's stated licence and terms.



## 13. Hero-tree acceptance gate — Manual 50
Apply Manual 50 to hero trees and visible foreground vegetation. Do not accept a cylinder with a generic foliage cloud, evenly spaced radial branches or repeated identical copies. Verify species or label approximation; compare whole-tree, bark, leaf/twig, branching and root references; build trunk taper, root flare, branch hierarchy and species-appropriate foliage; then inspect close-up, mid-distance and silhouette views. Record wind, LOD and engine checks separately.


## 14. Japanese garden tree recovery task — Manual 54
For the outstanding Japanese garden/tree work, execute Manual 54 Work Package E rather than stopping at tree theory. Build several distinct species silhouettes and age/season variants; do not reuse one canopy mesh across the whole garden. Candidate references include Poly Haven's CC0 library (https://polyhaven.com/license), a Japanese maple study (https://mint.gg/free-3d-models/japanese-maple-tree), and a Blender Japanese maple study (https://blendswap.com/blend/29804). Verify each individual asset's current licence and inspect the actual source mesh, leaf cards, branch structure, texture resolution and scale before use. A candidate tree is not accepted until it passes bark, branch, canopy, close-up and silhouette QA.

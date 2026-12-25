# Manual 28 — Game Weapon and Katana Prop Art

## Scope and boundary
This manual is for fictional, nonfunctional visual props used in games, animation, cinematics and portfolio art. It covers appearance, silhouette, materials, safe prop presentation, rigging for animation and game-engine import. It does not teach real weapon construction, internal mechanisms, operation, performance, sharpening, handling or modification. Keep designs clearly nonfunctional where possible: fictional forms, solid decorative geometry, no working internals and no real-world build specifications.

## 1. Prop brief
Record whether the asset is a fictional firearm-like game prop, fantasy blade, katana-inspired decorative prop, sci-fi device or other nonfunctional object. Define art style, fictional setting, scale for visual consistency, camera distance, animation role, target platform and whether it is held, displayed or attached to a character. Use original designs and avoid copying a real product blueprint.

## 2. Silhouette and design language
Create front, side and three-quarter concept views. Establish a readable outline at thumbnail size. Separate primary silhouette, secondary panels and tertiary decorative detail. Use asymmetry, color blocking, fictional insignia and distinctive shapes to establish identity. Do not add real-world functional construction detail.

## 3. Fictional firearm-like game props
Model only the exterior art shell and decorative components. Use fictional proportions, sealed/solid forms and non-operational details. Avoid internal mechanisms, functional assembly, real-world dimensions, firing systems, ammunition interfaces or instructions that could make the prop usable. Keep moving pieces purely animation-driven and cosmetic. A game reload animation is a character animation cue, not a mechanical tutorial.

## 4. Katana-inspired fantasy props
Create a clearly decorative, non-sharpened visual prop. Focus on silhouette, guard (tsuba), handle wrapping as a texture/mesh detail, pommel/end cap, scabbard and ornamental motifs. Use blunt, stylized blade geometry and fictional material effects. Do not provide sharpening angles, metallurgy recipes, heat treatment, cutting tests or real-world weapon fabrication guidance. Model the scabbard as a separate prop with a safe attachment point for animation.

## 5. Materials and visual storytelling
Use PBR materials for painted polymer-like surfaces, fictional alloys, fabric wraps, lacquer, wood-like decorative finishes, emissive accents and ornamental inlays. Distinguish roughness, metallic response and edge wear without implying a real functional edge. Add wear based on the fictional story and use, not random grunge.

## 6. Character attachment and animation
Create a nonfunctional socket/attachment point for holster, back mount, hand grip or display stand. Animation should focus on safe staged poses, draw/sheath choreography for fictional scenes, idle presentation and camera readability. Do not model operational manipulation or teach real-world handling. Validate hand alignment and prevent mesh clipping.

## 7. Topology, UVs, LOD and collision
Use clean hard-surface topology, bevel control and weighted normals. Keep high-detail source and optimized game mesh separate. Pack UVs, bake normal/AO maps and create LODs based on screen size. Use simple collision only for game interaction; it is not a physical design specification. Ensure the prop is clearly an art asset.

## 8. Blender + Unreal Engine 5
Create and name the prop in Blender, set a documented origin and cosmetic attachment socket, then export to UE5. Validate scale relative to the character, material slots, normals, collision, socket position and animation clipping. Preserve the .blend source and exported asset. If no 3D application is available, provide a modeling brief or script and label it as such rather than claiming a finished prop.

## 9. QA checklist
- [ ] Clearly fictional, nonfunctional visual design.
- [ ] Original silhouette and concept views approved.
- [ ] No operational internal or real-world build details.
- [ ] PBR materials and decorative details validated.
- [ ] Hand/holster/scabbard attachment alignment checked.
- [ ] Animation and clipping tests pass.
- [ ] UVs, LODs, collision and UE5 import checked.
- [ ] Editable source and final exports saved.
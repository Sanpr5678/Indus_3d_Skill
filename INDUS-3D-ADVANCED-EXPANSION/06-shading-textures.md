# PBR Shading and Texture Production

## Texture set planning
Define resolution, channel packing, color space and naming before painting. Base color is color data; normal, roughness, metallic and masks are data maps and should use appropriate non-color interpretation in the renderer.

## Core maps
- Base Color: surface color without baked lighting.
- Roughness: micro-surface response; validate under broad and small highlights.
- Metallic: identifies conductive metal regions; most cloth, skin, wood and stone are non-metal.
- Normal: tangent/object-space detail; confirm convention and green-channel orientation.
- Ambient Occlusion: contact/cavity support, not a replacement for real lighting.
- Height/displacement: use only when geometry or shader budget supports it.
- Opacity/mask: hair cards, decals or layered materials where appropriate.

## Material response
Skin needs layered response and subtle roughness variation; eyes need cornea/iris separation and correct highlight behavior; hair requires strand or card strategy; cloth needs weave-scale roughness and directional response; leather, rubber and metal require distinct highlight widths and wear logic.

## Texture QA
Check seams, mirrored UV artifacts, mipmap behavior, normal-map shading, texel density, compression, channel packing and material consistency under neutral lighting. Never claim a texture is 4K or physically scanned unless its actual dimensions/source are verified.

# 08 — PBR Look Development and Studio Presentation

## 1. Material response
Build physically plausible materials with a consistent metallic-roughness or target-engine workflow:
- Skin: non-metal, layered color variation, roughness variation and subsurface response only where supported.
- Eyes: layered cornea/iris/pupil treatment appropriate to render engine.
- Cloth: weave scale, roughness and fiber response.
- Leather: grain and controlled roughness variation.
- Rubber: broad roughness response and restrained specular.
- Painted metal: coating response distinct from exposed metal.
- Bare metal: metallic response with realistic roughness and edge wear only where justified.

Do not use metallic as a generic brightness slider. Calibrate materials under neutral lighting before dramatic lighting.

## 2. Texture discipline
- Use consistent color-space settings.
- Keep base color free of baked lighting unless the pipeline explicitly requires it.
- Validate normal-map format and tangent basis.
- Use roughness variation at the correct scale.
- Avoid excessive grunge, edge wear and noise.
- Inspect at final resolution and target display size.

## 3. Skin shading
Skin should read through broad color variation, roughness, specular response and subtle subsurface scattering where supported. Avoid uniform wax-like gloss or strong red subsurface everywhere. Make sure the shader remains believable under neutral, warm and cool light.

## 4. Lighting rig
Create repeatable studio lighting:
- Neutral key light for form.
- Fill light to retain shadow information.
- Rim/separation light used with restraint.
- Neutral world/background.
- Optional turntable camera and orthographic model-sheet cameras.
Save a neutral material-check setup separately from the beauty render setup.

## 5. Presentation package
Produce:
- Front, side, back and three-quarter views.
- Neutral clay/wireframe views for technical review.
- Face and hand close-ups.
- Material swatches.
- Rig pose sheet or short motion preview.
- Beauty render with readable silhouette.
Keep camera, scale and lighting consistent across comparison renders.

## 6. Render quality
Use enough samples and denoising appropriate to the renderer, but inspect detail loss from denoising. Check contact shadows, shadow acne, fireflies, reflections, color management and background clipping. A dramatic render must not hide modeling problems.

## 7. Studio handoff
Name render files consistently, preserve camera and lighting scene, include material IDs and note render engine/version. Never describe a viewport screenshot as a final cinematic render.

# Manual 23 — Reference Analysis, Camera Matching and Visual Comparison

## Purpose
Turn a supplied reference into a traceable production target, then compare the actual render against it. This manual supplements Manual 21's five specialist roles. It does not claim that one image reveals hidden geometry or exact physical dimensions.

## 1. Reference intake
For every reference, record:
- Original filename and source supplied by the user.
- Intended subject, style, use and target application.
- View type: front, rear, side, three-quarter, top, close-up or environment establishing view.
- Camera/lens clues, perspective distortion and visible occlusion.
- Features that must remain unchanged and features the user explicitly wants modified.
- Unknowns that require inference or another view.

Keep an untouched copy of each source image. Never crop, recolor, mirror or overwrite the source reference. Make working copies for alignment.

## 2. Evidence versus inference
Create a feature ledger with three labels:
- **Observed:** directly visible in the reference.
- **Inferred:** likely but hidden or ambiguous; state the reason and confidence.
- **Designed:** intentionally added because the reference does not specify it.

Do not invent rear-side details, hidden joints, exact measurements or internal construction and then describe them as observed facts. Ask for another view only when the missing information materially changes the model.

## 3. Reference board requirements
For a character, request or create separate views for:
- Front, side and back full-body views.
- Three-quarter face and neutral expression.
- Hands, feet, clothing seams, footwear and accessories.
- Material close-ups under neutral light.
- Pose/action reference where animation is required.

For an environment or prop, use:
- Wide composition / establishing view.
- Orthographic or near-orthographic elevations where possible.
- Top-down layout or floor plan when layout matters.
- Material and construction close-ups.
- Scale reference and lighting/time-of-day reference.

Do not fabricate a reference sheet by repeating generic primitives or decorative placeholders. Each panel must answer a specific modeling question.

## 4. Camera matching before judging shape
A mismatch in focal length, camera position, perspective, crop or object scale can make a correct model appear incorrect. Before comparing:
1. Match image aspect ratio and crop.
2. Align the subject's center and overall scale.
3. Match camera elevation and azimuth as closely as evidence allows.
4. For perspective references, estimate focal length and camera distance together; do not change geometry to compensate for a camera mismatch.
5. Record any alignment transform so the comparison is reproducible.

Do not use image warping to conceal geometric errors. Alignment is for fair comparison, not cosmetic manipulation.

## 5. Iterative review loop
Use this order:
1. Silhouette and overall proportions.
2. Major landmarks and negative spaces.
3. Secondary forms and construction.
4. Small details and accessories.
5. Materials, roughness, reflections and texture scale.
6. Lighting, shadows and presentation.
7. Final target-engine view.

At each review, list the three most important visible mismatches, their likely cause (camera, geometry, material, lighting or reference ambiguity), and the next corrective action. Fix the largest structural mismatch first. Do not polish small details while the silhouette is wrong.

## 6. Comparison deliverables
For each review, save:
- Untouched reference.
- Render used for the review.
- Side-by-side comparison.
- Optional 50/50 overlay and difference image.
- Short review note with alignment assumptions and mismatch list.

Use `tools/compare_reference.py` to create a repeatable side-by-side/overlay/difference board. Install Pillow with `python -m pip install Pillow` if it is not already available. The script never edits the input files.

Example:
```bash
python tools/compare_reference.py --reference reference.png --render render.png --output review.png
```

Optional:
```bash
python tools/compare_reference.py --reference reference.png --render render.png --output review.png --alpha 0.5
```

The numerical pixel difference is only a rough image-space indicator. It is sensitive to lighting, camera alignment, antialiasing and color management; it is not a substitute for artistic review or 3D geometry inspection.

## 7. Approval and change control
After each milestone, preserve a checkpoint and record approved features. Do not silently redesign approved details. If a correction conflicts with an earlier instruction, show the conflict and ask one focused question. Keep source scene, reference, textures and exports in separate, clearly named folders.

## 8. Completion gate
A reference-driven asset is ready for handoff only when:
- Required views and known unknowns are documented.
- Camera and framing are reasonably matched.
- Silhouette and major landmarks have been reviewed.
- Materials are checked under neutral and final lighting.
- The native editable project and requested exports exist.
- The receiving application has successfully opened the export, when that application is available.
- Comparison images and unresolved limitations are included in the report.

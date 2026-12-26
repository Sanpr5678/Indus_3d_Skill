# Manual 48 — Consistent AAA Character, Horse and Fictional Prop Production

## Mission
Stop every new scene from falling back to the same generic human, toy-like horse or placeholder weapon prop. This manual adds a repeatable design-variation system, stronger subject-specific construction gates and a visual-prop workflow. It supplements Manuals 25, 27, 28, 37, 40 and 47; it does not replace them.

## 1. Start with a distinct design brief — never reuse the last default
For every new human, horse, creature or prop, create a fresh asset identity card before modeling:
- Intended world, role, culture/region or fictional faction, era and narrative purpose.
- Realistic, grounded stylized, graphic stylized or fantasy style; do not mix styles accidentally.
- Silhouette, proportions, age category where relevant, pose, expression and camera distance.
- Reference board with front/side/rear/three-quarter views and close-ups.
- Materials, palette, surface condition, clothing/tack/accessory language.
- Animation, rig, interaction and target-platform needs.
Maintain a project design ledger containing prior approved assets. Compare the new brief against it and deliberately vary silhouette, proportions, face, clothing, coat/markings, palette, accessories and presentation. Reuse only what the user explicitly wants repeated. Do not randomize anatomy or culturally meaningful details.

## 2. Human character build gate
Use Manuals 27, 37 and 40. Build connected anatomy rather than primitive assemblies:
- Establish skull, rib cage, pelvis, shoulder girdle, neck and limb volumes with believable transitions.
- Sculpt face planes, eye sockets and eyelids, nose, lips, jaw, ears and expression; check front, profile and three-quarter views.
- Build hands with palm, thumb and distinct fingers; build feet appropriate to barefoot or footwear design.
- Give clothing real layered volume, thickness, seams, closures, folds and believable fit. Check cloth/body intersections in poses.
- Build hair from a coherent hairline, roots, clumps, direction and silhouette; never use a few spike-shaped clumps as finished hair.
- Fit the full humanoid skeleton to the mesh, including fingers and feet; validate weights, facial controls where required and representative animation poses.
- Use neutral studio lighting to expose defects before cinematic lighting.

## 3. Horse build gate
Use Manuals 25 and 40. A horse must read unmistakably as an equine from every major view:
- Match the reference-supported breed/type silhouette: skull, muzzle, neck insertion, withers, barrel, shoulder, topline, croup and hindquarters.
- Build anatomically ordered equine limbs with correct joint directions, distinct fetlock, pastern and hoof forms, and grounded hoof contact.
- Shape the head with coherent jaw, cheek, nostrils, lips, ears and eye placement.
- Create coat and markings as coherent material layers; vary coat type and markings only according to the brief.
- Create mane and tail with roots, layered clumps, flow, silhouette and appropriate groom/card/mesh technique.
- Fit optional tack as separate assets; test intersections during head and neck movement.
- Use a dedicated quadruped rig. Test stance and the gaits required by the brief; inspect footfall, weight shift, head/neck counter-motion, sliding and clipping.
Reject dog-like, deer-like, toy-like or four-primitive-leg results.

## 4. Fictional game and film prop gate
Use Manual 28 for firearm-like fictional props, fantasy blades and katana-inspired decorative assets. Keep every such asset a nonfunctional visual prop:
- Create original fictional silhouettes, ornamental panels, material language, decals and color identity.
- Model only sealed exterior art forms and decorative geometry; do not add operational internals, real-world construction dimensions, firing mechanisms, ammunition interfaces or functional assembly details.
- For blade-inspired props, use blunt decorative geometry and fictional ornament; do not create sharpening or fabrication specifications.
- Provide clean topology, UVs, PBR material slots, cosmetic attachment sockets and safe staged animation poses.
- QA silhouette readability, hand alignment, clipping, LODs and engine import. Never claim a visual prop is a working device.

## 5. Variation matrix — avoid same-looking outputs
Before finalizing, compare against the design ledger and confirm deliberate, brief-supported variation in:
- Human: face shape, head/ body proportions, hairstyle, clothing layers, footwear, accessories, posture, palette and material wear.
- Horse: breed/type silhouette, head/neck proportions, coat, markings, mane/tail, tack and stance.
- Fictional prop: overall silhouette, fictional design language, panel layout, ornament, palette, materials and cosmetic attachments.
Variation must remain coherent with references and the world. Do not add random details just to make assets different.

## 6. Reference-led visual QA and iteration
For each asset:
1. Save a versioned checkpoint and preserve the user's original files.
2. Capture front, side, rear and three-quarter views plus relevant close-ups.
3. Compare with references at matched framing and scale.
4. Rank defects: silhouette, proportions, anatomy, face/head, hands/hooves, topology, surface, materials, groom/clothing/tack, rig/deformation, presentation.
5. Fix the highest-impact defects first; do not hide them with lighting, camera angle, depth of field or accessories.
6. Re-render the same views and repeat until hard gates pass or remaining defects are documented.
7. Use Manual 47 for image-based diagnosis and Manual 23 for reference comparison.

## 7. Mandatory acceptance report
For each requested subject, report:
- Unique design identity and references used.
- Asset stage: BLOCKOUT / WIP / REVIEW / PASS.
- Views captured and defects fixed.
- Mesh, UV, material, rig, deformation and animation checks actually performed.
- Actual saved source/export paths and target-engine import status.
- Remaining defects, unavailable tools and approximations.
Never label an asset AAA or production-ready solely because a single attractive render exists. If a required check was not performed, mark it NOT TESTED.

## 8. Non-destructive production rule
Never delete or overwrite the user's existing models, textures, rigs, scenes or approved design sheets. Work in a new versioned folder or duplicate, preserve source files, and make changes only within the requested scope. Keep rejected iterations available for comparison.

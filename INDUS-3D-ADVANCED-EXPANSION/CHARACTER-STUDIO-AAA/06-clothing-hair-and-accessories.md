# 06 — Clothing, Hair and Accessories

## 1. Clothing design and construction
Treat clothing as designed garments, not random shells:
- Identify garment type, panels, seams, hems, closures and layers.
- Establish fabric thickness and intended fit.
- Distinguish tight, tailored, loose, padded and rigid sections.
- Model folds from tension, compression, gravity and contact.
- Keep seam placement consistent with garment construction.
- Check front, side, back and seated/crouched silhouettes.

## 2. Layering
For each layer define:
- Base garment.
- Outer garment.
- Padding or armor-like non-weapon protective pieces where relevant.
- Straps, buckles and closures.
- Accessories and detachable parts.

Set a clear overlap order. Prevent floating straps, buried buckles, cloth clipping and unexplained intersections. Use hidden geometry reduction only after confirming it cannot become visible in required poses.

## 3. Cloth simulation
Simulation is a starting point, not final art:
- Use sensible collision thickness and solver settings for the scene scale.
- Establish stable pinning and attachment points.
- Test representative motion.
- Fix collisions and intersections.
- Refine folds artistically after simulation.
- Bake/cache only after the garment and rig are stable.
For real-time games, decide whether cloth is simulated, skinned, bone-driven or static per garment section.

## 4. Hair
Choose a representation based on camera, platform and style:
- Curves/guides for authoring.
- Hair cards or strips for many real-time game characters.
- Strand/groom systems for close-up or cinematic use when supported.
- Sculpted clumps for stylized designs.

Design primary hair mass, secondary clumps and fine breakup. Follow plausible growth direction and avoid uniform spikes. Check silhouette from every view, intersections with ears/shoulders, and motion during head turns. Include brows and facial hair where required.

## 5. Accessories and hard surfaces
Use clear object hierarchy and meaningful pivots. Add bevels appropriate to scale and material. Avoid razor-sharp edges unless the design specifically requires them. Separate rigid pieces from cloth and body where independent motion is needed.

## 6. Final checks
Test walk, run, crouch, jump, turn, arm raise and head rotation. Inspect cloth clipping, hair penetration, accessory wobble, attachment failures and silhouette changes.

# 03 — Head, Face, Eyes and Expressions

## 1. Head construction
Treat the head as connected anatomical forms:
- Cranium and facial skeleton planes.
- Brow and orbital region.
- Cheek and mid-face.
- Nose bridge, tip, alae and nostril openings.
- Mouth mass, lips, philtrum and chin.
- Jaw, ear and neck transitions.

Check the head in front, profile, three-quarter and top views. Avoid building a face only from a front photograph.

## 2. Eye region
The eye is a volume seated inside the orbit, not a flat sphere pasted onto the face.
- Establish orbital depth and eyelid thickness.
- Build upper and lower lids that wrap around the eyeball.
- Define inner and outer canthi.
- Ensure lids meet cleanly when closed.
- Place tear duct and brow forms with restraint.
- Validate gaze direction and eye convergence.
- Use cornea/iris/pupil layering appropriate to the renderer and target platform.

## 3. Mouth and speech
- Build upper and lower lip volumes with a clear separation line.
- Ensure mouth corners can move without tearing.
- Plan mouth cavity, teeth and tongue only to the detail level required by close-ups and animation.
- Test neutral, open, closed, wide and compressed mouth shapes.
- Keep teeth from intersecting lips during speech shapes.

## 4. Facial topology
For an animatable face, plan edge flow around:
- Eye loops that support blink and squint.
- Mouth loops that support speech and expression.
- Nasolabial and cheek transition regions.
- Jaw and chin deformation.
- Forehead and brow movement.
Topology should follow deformation needs; a dense uniform grid is not a substitute for purposeful loops.

## 5. Expression system
Build a small, controlled expression library before creating dozens of arbitrary shapes:
- Blink and eye closure.
- Brow raise, lower and asymmetry.
- Squint.
- Smile, frown and lip press.
- Jaw open and close.
- Basic speech visemes required by the project.
- Corrective shapes for combinations that collapse.

Use a consistent neutral base and test combinations. Avoid uncontrolled shape-key stacking that causes facial volume loss.

## 6. Face QA
Check:
- Blinks without gaps or eyelid intersections.
- Eyes track and converge correctly.
- Jaw opens without splitting the cheek.
- Smile and frown preserve lip volume.
- Speech poses do not expose unintended cavities.
- Expression changes do not cause texture stretching artifacts.
- The face remains recognizable under neutral and production lighting.

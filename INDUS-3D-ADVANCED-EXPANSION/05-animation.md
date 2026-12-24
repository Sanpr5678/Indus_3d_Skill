# Character and Creature Animation

## Motion design
Define action, intent, contact points, timing, weight shift and anticipation before keying detail. Animation must communicate mass and balance, not only move joints.

## Human locomotion
A walk cycle needs stance, weight acceptance, passing and swing phases. Coordinate pelvis translation/rotation, spine counter-rotation, arm swing, foot roll and contact. Running increases flight and impact, changes stride timing and requires stronger vertical/forward energy. Sprinting needs more pronounced lean and recovery.

## Animation systems
Separate in-place cycles from root-motion clips. Define a consistent root convention. Use blend spaces or equivalent parameterized blending for speed and direction. Add start, stop, turn, pivot, jump, land, crouch and transition clips as needed.

## Creature locomotion
Derive gait from limb count and anatomy. Quadrupeds need footfall sequence, spine response and head stabilization. Birds require wing cycles and landing/launch phases. Dragons need wing lift/drag timing and tail counterbalance. Insects need coordinated leg groups. Fish need phase-shifted body and tail waves.

## Facial animation
Use a blendshape or joint-based system suitable for the target engine. Cover blink, eye direction, jaw open, brows, smile/frown and phoneme or viseme shapes when dialogue is required. Check shapes in combinations, not only individually.

## Animation QA
Check foot sliding, ground penetration, joint popping, root drift, looping seams, hand contact, head stabilization, motion arcs and transitions at multiple playback speeds. Validate in the target engine, not only in the DCC viewport.

# Species-Specific Skeleton Architecture

A rig is derived from the creature's anatomy and locomotion. Never reuse a human bone tree for an incompatible species. Names below are conceptual templates; adapt bone count and pivots to the mesh and motion needs.

## Human biped
Root → pelvis → spine chain → chest → neck → head. Chest branches to clavicle → upper arm → forearm → hand → finger chains. Pelvis branches to thigh → shin → foot → toe chains. Add optional twist bones, scapula helpers, facial joints or facial controls as required.

## Quadruped mammal
Root → pelvis and lumbar spine → thoracic spine → neck → head. Hind limbs branch from pelvis; forelimbs branch from thorax/scapular region. Each limb has upper segment, lower segment, wrist/hock region and paw/hoof. Tail is a separate multi-segment chain where present. Locomotion must support diagonal and lateral gait timing.

## Equine
Long neck chain, substantial torso, pelvis, shoulder/scapular motion, forelimb and hindlimb segment proportions, fetlock and hoof orientation. Hoof contact and limb timing are critical; do not map horse joints to human elbow/knee positions by visual guess.

## Canine/feline
Flexible spine, neck, pelvis, scapular forelimb attachment, digitigrade hindlimb proportions, paws and optional tail chain. Include shoulder blade glide and back flexion for running and turning.

## Bird
Body root, flexible neck, head, pelvis, legs and toes. Wings require shoulder, elbow, wrist and digit/finger-like feather-support segments appropriate to the species. Primary and secondary feather groups may be driven by controls or feather simulation. Tail fan can use a compact articulated chain or feather controls.

## Reptile
Long axial spine, neck, tail chain, ribcage and four limbs where applicable. Body wave and tail counter-motion are central. Snakes need a dense spine chain and body-follow controls, not a four-limb template.

## Dragon / winged fantasy creature
Use a quadruped or biped base according to design. Add a dedicated wing root, shoulder, upper wing spar, wrist, finger spars and membrane deformation controls. Tail, neck, jaw, horns and claws receive separate structures only where they deform or articulate. Wing fold, extension and flap must be tested independently.

## Insect
Thorax is the locomotion hub; six legs branch as three pairs, each with coxa, trochanter, femur, tibia and tarsal segments. Antennae and abdomen use their own chains. Wings use hinge pivots and membrane controls. Avoid human limb naming.

## Fish / aquatic creature
Axial spine and tail fin drive propulsion; pectoral and pelvic fins have their own pivots and fin-ray deformation. Body bend should propagate down the spine with phase delay.

## Tentacled creature
Use independent spline/segment chains per appendage with distributed controls, volume preservation and collision checks. Do not pretend a single humanoid arm chain represents a tentacle.

## Robot
Use a mechanical transform hierarchy based on pivots, actuators and rigid links. Separate visual meshes from joint pivots; define allowed axes, limits, parent-child relationships, collision envelopes and cable/hoses where visible. Mechanical joints are not biological bones.

## Vehicle
Use chassis/root, suspension arms, steering pivots, wheel hubs, wheels, drivetrain components and doors/controls as needed. Rig the actual mechanical degrees of freedom. Never use a humanoid skeleton.

## Required rig specification
For every subject document: root, joint list, parent-child hierarchy, pivot location, local axes, range of motion, deformation method, control interface, constraints, contact requirements and test poses.

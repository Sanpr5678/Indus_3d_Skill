# Mechanical Assemblies, Vehicles and Product Animation

## Mechanical hierarchy
Start from assembly root and define each component's transform relative to its real pivot. Separate static frame, moving links, joints, actuators, wheels, doors, levers and cosmetic parts.

## Joint types
- Revolute: one rotational degree of freedom around a defined axis.
- Prismatic: one translational degree of freedom along an axis.
- Fixed: no relative motion.
- Ball/socket: multi-axis rotation with limits.
- Screw: coupled rotation and translation.
- Suspension: constrained linkage or spring/damper representation.

## Vehicle systems
Wheels rotate around hubs; steering pivots change wheel heading; suspension moves according to linkage geometry; doors and hatches rotate around hinges; tracked vehicles require linked track motion or a suitable deformation system. Keep tire contact and chassis response coherent.

## Validation
Check pivots, axes, limits, clearances, collisions, hierarchy, scale, units and motion range. Animate slow diagnostic cycles before polished motion. Avoid interpenetration and impossible link motion.

## Product and industrial visualization
Model parts as an assembly with meaningful names, separate materials, exploded-view transforms and dimension metadata where available. Preserve real-world units and distinguish measured dimensions from visual estimates.

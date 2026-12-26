# 44 — Real Water Dynamics, Vehicle Splash, Wake and Interaction

**Status:** Additive specialist manual. Supplements Manuals 29, 33, 35, 36, 41 and 43. Does not replace them.

## 1. Purpose: water must react, not decorate the vehicle

This manual addresses a common failure: a car moves through water while the water remains visually unchanged except for a few repeated circular rings. That is not convincing interaction. Real water responds to the shape, speed, direction and motion of the object entering it. A vehicle must disturb the water volume and surface, and the disturbance must evolve after the vehicle passes.

A single ring emitter attached to a car is not a water simulation. A white circular halo, repeated white loops, rigid white tubes, floating spray, or a static splash decal is a failed result—not an acceptable approximation unless explicitly labelled as a simple placeholder.

## 2. First classify the physical situation

The orchestrator must identify which scenario the brief actually describes:

- **Damp road / thin water film:** tire hiss, small droplets and localized surface disturbance; no giant splash.
- **Shallow puddle:** tire displaces a limited volume; low sheets and fans of spray, short-lived ripples and a small wake.
- **Deeper standing water:** stronger displacement around the tire, larger sheets and droplets, visible wake and more persistent surface recovery.
- **Wheel partly submerged:** water interaction depends on the wheel's immersed area and rotation; avoid treating the whole car as submerged.
- **Car moving through a pool / flooded road:** water piles and flows around the front and sides, a bow-like disturbance forms, the vehicle leaves a trailing wake, and the surface closes behind it.
- **Vehicle entering/exiting water:** transition the effects smoothly as immersion changes; do not switch abruptly between dry and wet presets.
- **Vehicle stationary in water:** disturbances decay and settle; continuous splash loops must stop unless another source is moving.

Do not use deep-water effects for a thin wet road. Do not make every puddle behave like a swimming pool.

## 3. What physically visible water should do

### 3.1 At the front of the tire / vehicle

Water is displaced by the approaching tire and vehicle body. Depending on depth and speed, show a small raised front ridge, a low outward-moving sheet, or a broader bow wave. The disturbance should begin at the actual contact/immersion region, not at a floating point above the wheel.

### 3.2 Around the sides and wheel arches

Water moves sideways around the tire and body. Wheel rotation and travel direction create an asymmetric spray fan. The near-side and far-side effects should differ naturally because of camera, wheel orientation, puddle shape and occlusion. Avoid mirrored identical particle bursts.

### 3.3 Behind the tire and vehicle

The vehicle leaves a disturbed path. Use a combination of surface depression/height displacement, trailing wake, converging ripples and smaller droplets. The wake should broaden or decay with distance and time; it must not remain a rigid stripe attached to the vehicle.

### 3.4 Droplets and sheets

Large coherent sheets break into smaller droplets. Droplets follow gravity, inherit a plausible initial velocity, slow under drag and land back in the water or on nearby surfaces. Particle size distribution should contain a few larger drops and many smaller ones, not identical beads. Secondary splashes occur where droplets hit water or the vehicle body.

### 3.5 Surface recovery

After the car passes, the water surface does not instantly return to a perfect flat plane. Disturbances propagate, overlap, reflect or dissipate according to the boundaries and scale. Amplitude and velocity decay over time. Avoid endlessly repeating rings with identical radius, speed and brightness.

### 3.6 Foam and bubbles

Foam is not a universal white outline. Use it only in areas of sufficient turbulence, aeration or breaking flow. It should be irregular, fragmented, transient and scale-appropriate. Do not use solid white tubes or thick cartoon outlines to represent spray.

## 4. Contact and motion inputs

Use actual vehicle state and water information wherever the target platform permits:

- Per-wheel contact/immersion point and contact normal.
- Wheel angular speed and vehicle linear velocity.
- Vehicle travel direction and lateral velocity.
- Wheel radius, width, rotation and steering angle.
- Water depth and local water-surface height.
- Puddle or water-body boundaries and local surface flow.
- Vehicle/body clearance and submerged body area where relevant.
- Collision/overlap events and a stable contact identity.
- Simulation time step and target frame rate.

Use stable contact IDs and event filtering so a wheel does not spawn duplicate effects every frame. Effects should be driven by contact state and continuous motion parameters, not by arbitrary timers alone.

If exact water depth, wheel contact or fluid velocity is unavailable, state the approximation and do not pretend the result is physically solved.

## 5. Select the right simulation architecture

Use the lightest method that can reproduce the visible behavior required by the camera and target hardware. A hybrid is often appropriate, but label each layer honestly.

| Method | Appropriate use | Limitation to disclose |
|---|---|---|
| Water body / wave surface | Rivers, lakes, pools, oceans, authored wave motion, depth/flow queries | Does not automatically create every local tire splash or full fluid collision |
| Shallow-water height field | Surface displacement, wakes, moving-object disturbances in pools | Not a complete 3D splash-sheet solver |
| 2D FLIP / camera-focused fluid | Hero splash and complex-looking spray in a controlled view | Camera-oriented approximation; not a general full pool simulation |
| 3D FLIP / full liquid solver | Close-up fluid volume, sheets, collisions and complex flow | High compute and memory cost; usually not ideal for every real-time gameplay interaction |
| Niagara particles | Droplets, mist, small spray, secondary splashes and foam fragments | Particles alone do not reproduce a continuous water volume |
| Surface shader / ripple normals | Appearance, fine ripples, reflections and low-cost surface response | Shader-only ripples are not physical displacement or fluid simulation |
| Collision-driven hybrid | Real vehicle contact plus surface wake, local fluid effect and secondary particles | Must be described as a hybrid, not a full fluid solve |

### Unreal Engine routing

- Use Water Body actors for the authored body, surface, wave model, depth and flow information where appropriate.
- Use a shallow-water method for surface wakes where supported by the project.
- Use Niagara Fluids / FLIP for suitable hero fluid interactions; inspect the current engine version and plugin status because feature maturity and performance constraints can vary.
- Use collision and trace events to locate contact and drive secondary effects.
- Use Chaos vehicle state or the project's verified vehicle system for wheel position, rotation and velocity.
- Do not assume enabling the Water plugin automatically enables physical wheel-water interaction.
- Niagara droplets must be secondary to a coherent surface response, not a substitute for it.

### Blender routing

- Use a liquid-domain workflow for offline hero shots when the required fluid volume and collision behavior justify baking.
- Ensure the vehicle/wheel collider geometry is suitable and correctly scaled.
- Use caches and repeatable preview frames; inspect domain bounds, resolution, collision thickness, time scale and cache completeness.
- Use geometry/particles for secondary droplets only after the main fluid motion reads correctly.
- For real-time game scenes, author a separate optimized implementation rather than assuming an offline fluid bake can run interactively.

### Houdini or other specialist solvers

Use only when installed, licensed, controllable and justified by the shot. Verify import/export, scale, cache format and target-engine compatibility. Never list a tool as used merely because it appears in the skill's ecosystem.

## 6. Vehicle-specific response logic

The water response should be continuous and parameterized, not a single on/off effect.

- **Speed:** increases displacement and spray energy within a plausible range; do not scale effects linearly without bounds.
- **Water depth:** determines immersed wheel area and available displaced volume; shallow water cannot produce a huge pool-sized wave.
- **Wheel rotation:** influences the spray direction and the water carried around the tire.
- **Steering/lateral motion:** changes the spray fan and wake orientation.
- **Braking/acceleration:** changes vehicle motion and therefore wake evolution; avoid unrelated splash spikes.
- **Puddle edge:** entering and leaving water must produce a smooth transition.
- **Surface slope and drainage:** affect water distribution and post-pass flow.
- **Vehicle geometry:** wheel arches, fenders, underbody and side panels occlude or redirect droplets.
- **Camera:** near and far wheels should not emit identical visible bursts when occlusion differs.

Use tunable curves or measured ranges only after testing. Do not invent exact physical coefficients without project scale and simulation data.

## 7. Realistic event sequence for a car crossing a puddle

1. Detect the leading tire's approach to the puddle boundary.
2. Determine local water depth and the wheel's immersion.
3. Start a small leading-edge disturbance at the true contact point.
4. As the tire enters, displace water outward and slightly forward according to direction and geometry.
5. Emit an asymmetric spray fan that inherits wheel and vehicle velocity.
6. Allow sheets to fragment into droplets; apply gravity and drag.
7. Add secondary droplets on plausible collision/landing events.
8. Build a trailing surface wake and ripple field behind the tire.
9. Let the second axle interact with the already disturbed water; it should not repeat the first axle's exact pattern.
10. Let the body/underbody contribute only when it actually approaches or enters the water.
11. On exit, create a short draining/spray transition and stop contact-driven emission.
12. Let the wake propagate and decay after the vehicle has passed.

This sequence is a visual/physics specification, not proof that a particular project has implemented it. Validate the actual scene and simulation.

## 8. Why common fake effects fail

Reject these failure patterns:

- A single circular ring follows the car like a force field.
- Multiple rings repeat with the same radius and speed.
- Water remains perfectly flat while particles appear above it.
- Spray originates from the wheel center instead of the tire-water contact patch.
- White spray looks like a solid cable, tube or ribbon.
- Droplets move upward forever or do not return to the surface.
- Water passes through tires or bodywork without collision response.
- The entire puddle changes uniformly when only one tire touches it.
- The wake is a decal that follows the car rigidly.
- Every wheel emits the same burst at the same time.
- Foam appears on calm water without turbulence.
- A deep-water splash is used for a shallow film.
- The effect continues after the vehicle leaves the water.
- The surface instantly resets to flat after the vehicle passes.
- A beautiful shader is incorrectly reported as fluid physics.

## 9. Required test scene and camera evidence

Build a small controlled test map before polishing the full environment. Include a known water surface, measurable depth zones, a vehicle with verified wheel positions, and repeatable speed paths.

Capture:
- Water surface before contact.
- First tire entering shallow water.
- Front/leading-edge displacement.
- Side spray at peak contact.
- Droplet trajectories and landing.
- Rear wheel entering already disturbed water.
- Wake immediately after vehicle passage.
- Wake several moments later as it decays.
- Vehicle exiting water and returning to dry ground.
- Multiple depths and at least two speeds.
- A wide shot proving the effect is connected to the actual vehicle and environment.

Use identical camera, vehicle path and test settings when comparing iterations. Inspect frame-by-frame and in real-time playback; a single still image cannot validate motion.

## 10. Quality gates

**PASS only when:**
- Contact point follows the real wheel/water intersection.
- Water displacement is directionally coherent with vehicle movement.
- Surface response, spray, droplets and wake form one connected event.
- Droplets follow plausible trajectories and return/land.
- Front, side and rear disturbances differ according to geometry and motion.
- Disturbances decay and surface recovery looks coherent.
- Effects scale sensibly with depth and speed.
- No obvious rings-only, white-cord, floating-particle or clipping artifacts remain.
- Performance is measured on the target platform.
- The implementation type (solver, shallow-water, particles, shader or hybrid) is documented honestly.

Mark **WIP** if the surface wake or contact response is missing. Mark **NOT TESTED** if no repeatable runtime test was performed. Never call a ring-only shader "realistic water physics".

## 11. Agent assignments and handoffs

The Lead Orchestrator may create these roles as needed:

- **Water Physics Researcher:** identifies the correct water regime and solver architecture from current official documentation.
- **Vehicle Contact Engineer:** validates wheel traces, collision, wheel state, immersion and vehicle motion.
- **Fluid Simulation Artist:** owns the main surface/volume displacement and solver/cache.
- **Splash & Droplet Artist:** owns sheets, droplets, mist and secondary impacts.
- **Wake/Surface Artist:** owns ripples, height fields, flow and decay.
- **Water Look-Dev Artist:** owns depth color, reflections, roughness, foam breakup and material response.
- **Performance Engineer:** measures simulation cost, particles, overdraw, memory and target frame rate.
- **Independent QA:** checks physical continuity, timing, camera evidence and failure patterns.

One owner integrates the result. Do not let several agents modify the same simulation graph or project file simultaneously. Each handoff must identify source files, settings, test evidence, unresolved defects and next owner.

## 12. Required delivery report

Report:
- Water regime: wet film, shallow puddle, deep puddle, pool, river or other.
- Implementation: full solver, shallow-water, particles, shader or hybrid.
- Engine/application and exact version/plugin status.
- Vehicle contact source and how wheel immersion is determined.
- Surface displacement, splash, droplet, wake and decay components actually implemented.
- Test speeds/depth categories and camera evidence.
- Performance and memory observations.
- Known approximations, failed gates and untested features.
- Source files preserved and new derivatives/caches created.

## 13. Official technical references

Check the documentation matching the installed engine version before implementation:

- Unreal Engine Water Body Actors: https://dev.epicgames.com/documentation/en-us/unreal-engine/water-body-actors-in-unreal-engine
- Unreal Engine Fluid Simulation overview: https://dev.epicgames.com/documentation/en-us/unreal-engine/fluid-simulation-in-unreal-engine-overview
- Unreal Engine Niagara Fluids / FLIP and collision objects: https://dev.epicgames.com/documentation/en-us/unreal-engine/fluid-simulation-in-unreal-engine-overview
- Unreal Engine collision overview: https://dev.epicgames.com/documentation/en-us/unreal-engine/collision-in-unreal-engine-overview
- Blender Manual — Fluid simulation: https://docs.blender.org/manual/en/latest/physics/fluid/index.html

Epic's fluid simulation documentation describes collision-driven fluid displacement, 2D FLIP, shallow-water and 3D FLIP approaches. It also notes the computational trade-offs and that the fluid feature set may have beta status in some engine versions. Confirm the status of the exact version used.

## 14. Non-destructive project rules

Preserve all original vehicle models, water materials, scenes, simulation caches and source files. Create separate test maps, simulation variants and versioned caches. Never delete or replace the old water setup merely to test a new approach. Do not claim a fluid solver, collision system, runtime test or performance result exists until it has actually been implemented and verified.

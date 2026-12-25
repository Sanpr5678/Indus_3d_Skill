# Manual 34 — Comprehensive Game and Film Sound-Effects Library

## Mission
Provide a broad, production-ready sound-effects taxonomy for games, films, trailers, cinematics, animation and interactive worlds. Do not stop at a handful of ambience examples. For each scene, infer the full soundscape: environment beds, movement, vehicles, animals, character Foley, props, impacts, fictional combat/game effects, UI, transitions, dialogue support and music cues.

This manual defines sound categories, event logic, recording/design requirements, naming, variation, mixing and QA. It is a production specification, not a claim that audio recordings are already included. Generate or source only original, licensed or otherwise permitted audio. Keep imported source recordings untouched and store edited derivatives separately.

## 1. Mandatory audio discovery pass
Before building a scene or sequence, scan every visible and implied sound source:
1. Environment and location: indoor/outdoor, biome, architecture, time of day, weather, crowd density and acoustic size.
2. Characters: footsteps, breathing, clothing, gear, vocalizations, movement and interaction.
3. Animals/creatures: species-specific calls, movement, wings, paws/hooves and proximity.
4. Vehicles: type, propulsion, movement, surface, interior/exterior perspective and mechanical state.
5. Props and world objects: doors, gates, furniture, tools, machines, switches, glass, wood, metal, stone, paper and fabric.
6. Action: impacts, collisions, falls, breakage, movement, fictional combat and ability effects.
7. Water and weather: surface, flow, rain, wind, thunder, splash, wet footsteps and environmental response.
8. Story: dialogue, narration, crowd walla, music, silence, transitions and emotional emphasis.
9. Interactive logic: trigger event, state, distance, surface, speed, cooldown, priority and interruption behavior.
10. Delivery: game engine, film timeline, animation timeline, platform, channel layout, loudness and localization.

Build a cue sheet before implementation. Mark each cue as required, optional, ambience, loop, one-shot, dialogue, music or interactive. Never leave a visible action silent merely because the user did not name its sound.

## 2. Vehicle sound library
Create layered vehicle audio with separate mechanical, rolling, environmental and cabin perspectives. Match vehicle class and state; do not reuse one generic engine loop for every vehicle.

### Cars and road vehicles
- Engine start, ignition, starter, idle, cold start, warm idle, shutdown and stall.
- Engine load layers: low/medium/high load, acceleration, deceleration, rev rise/fall, limiter-style fictional effect where appropriate, and engine strain.
- Gear changes: upshift, downshift, clutch/transmission transitions, automatic shift behavior and drivetrain response.
- Exhaust tone, intake/turbo-like cinematic whine, radiator/fan, belt/accessory hum and engine-bay vibration as appropriate to the fictional design.
- Tire rolling on asphalt, concrete, gravel, dirt, sand, mud, wet road, snow and metal decking.
- Tire squeal, controlled skid, loose-surface slide, braking, ABS-like pulsing effect, handbrake-style slide and stop.
- Suspension compression/rebound, chassis creak, body rattle, panel vibration, cabin trim and seat movement.
- Doors open/close, lock/unlock, window movement, hood/trunk latch, seatbelt, indicator, horn, wiper, lights and dashboard controls.
- Passing-by Doppler, distant traffic, tunnel pass, bridge resonance, underpass echo and parking-garage reflections.
- Collision layers: low/mid/high body impact, glass-like breakage, loose debris, scrape, rollover-style cinematic sequence and aftermath rattle. Keep these as designed fictional sound effects, not real crash analysis.
- Interior cabin: muffled engine, tire/road noise, ventilation, dashboard alerts, turn signal, occupant movement and window-open/closed perspective.
- Exterior camera: engine/exhaust, tire contact, body movement, air rush, pass-by and distance attenuation.
- Electric vehicle: power-on chime, inverter/motor whine, regenerative deceleration, tire/road noise, cooling fan, charge connector and alert tones.
- Hybrid vehicle: transitions between electric and combustion-style layers, with clear state blending.
- Truck/bus/van: heavier low-frequency engine/body mass, air/brake-style cinematic cues, cargo rattle, passenger cabin, doors and suspension.
- Motorcycle/scooter: engine start/idle/rev, gear transition, chain/drivetrain, tire roll, lean/turn, brake, suspension and helmet/cabin perspective.
- Bicycle: freewheel clicks, chain/pedal, gear shift, tire roll, brake, suspension, frame creak and bell.
- Emergency/service vehicles: siren and warning patterns from original/licensed recordings, radio chatter, idle, doors and equipment movement. Respect scene context and avoid using emergency signals as random ambience.

### Trains and rail vehicles
- Electric traction hum, diesel locomotive engine layers, startup, idle and acceleration.
- Wheel-on-rail rolling, track joints, curve squeal, bogie movement, carriage vibration and coupling clank.
- Horn/whistle, warning bell, door chime, doors, brake release, braking, air movement and station announcements.
- Interior passenger ambience, seat/floor vibration, ventilation and distant carriage movement.
- Platform approach, pass-by, tunnel resonance, crossing bell and distant rail ambience.

### Aircraft and helicopters
- Propeller/rotor wash, turbine/jet-like engine layers, spool-up/down, idle and distant flyover.
- Cabin hum, air conditioning, structural vibration, warning chimes and radio ambience.
- Landing gear movement, door/hatch, ground roll, tire contact and wind rush.
- Helicopter rotor pulse and changing distance/perspective; keep rotor audio synchronized with visual motion.
- Small aircraft, large aircraft, sci-fi craft and fantasy flying vehicles each need distinct sound identity.

### Boats and watercraft
- Motor start/idle/load, propeller wash, hull slap, wake, water displacement and shoreline approach.
- Oar/paddle strokes, rope/cleat, sail flutter, mast/rigging creak, deck footsteps and cabin/interior.
- Waves against hull, dock contact, buoy bell and underwater muffling where the scene calls for it.

## 3. Horse and animal sound library
Horse sounds must vary with action, distance, emotion and environment. Avoid looping one neigh repeatedly.

### Horses
- Neigh/whinny variants, short calls, distant calls, greeting calls and alert calls.
- Snorts, soft breaths, heavy breathing after exertion, nostril movement, quiet vocalizations and occasional chewing.
- Hoof impacts by gait: walk, trot, canter, gallop, halt, pivot, backing and uneven terrain.
- Hoof surface sets: packed earth, grass, mud, gravel, sand, stone, wood bridge, stable floor, snow and shallow water.
- Four-beat gait timing and intensity variation; synchronize hoof sounds to actual foot contacts and animation.
- Horseshoe/clop accents only where appropriate; do not make every hoof surface sound like hard pavement.
- Tack: saddle creak, leather strap movement, bridle/reins, buckle, stirrup, blanket and rider clothing.
- Stable: stall movement, hay, feed, water trough, gate, distant horses, footsteps and barn room tone.
- Herd: layered distant calls, multiple hoof patterns, movement and spatial spread.
- Grooming/handling: brush, hoof care Foley, lead rope, bucket, gate and calm handling sounds.

### Other animals and creatures
- Dogs: bark varieties, whine, growl, pant, sniff, paw steps, collar/tag and drinking.
- Cats: meow, purr, hiss, growl, paw movement, jump/landing and collar.
- Birds: chirps, songs, calls, wing flaps, takeoff/landing, feather flutter, beak taps, flock movement and nest ambience.
- Farm animals: cow lowing, calf calls, sheep bleats, goat calls, pig grunts, chicken clucks, rooster crow, duck calls and geese.
- Wildlife: deer calls/footsteps, fox calls, wolves howls, big-cat vocalizations, elephant calls, monkey calls and species-appropriate movement.
- Reptiles/amphibians: frog croaks, insect-like habitat calls, reptile movement and water-edge activity.
- Insects: crickets, cicadas, bees, flies, mosquitoes and buzzing swarms; control density and avoid constant harsh repetition.
- Fantasy creatures: original vocal identity, breathing, movement, wing/tail/body motion and size-based low-frequency presence. Do not simply pitch-shift one animal recording for every creature.

## 4. Character movement and Foley
- Footsteps for walk/run/sprint/sneak/stop/turn/jump/land on grass, leaves, soil, mud, gravel, sand, snow, ice, wood, stone, tile, concrete, metal, carpet, glass-like set surfaces and shallow/deep water.
- Distinguish footwear: boots, shoes, sneakers, heels, sandals, barefoot and heavy costume footwear.
- Character weight, speed, gait, surface wetness and movement direction influence timing and tone.
- Breathing: idle, exertion, recovery, cold air, nervousness and underwater-muffled fictional presentation as appropriate.
- Clothing: cotton, leather, denim, armor-like costume, robe, coat, rainwear, backpack, straps, belts, jewelry and loose accessories.
- Hair movement, fabric flutter, armor/prop contact, pocket items, keys and carried equipment.
- Hand contact: touch, grab, push, pull, drag, tap, knock, scrape, handle turn and object placement.
- Body movement: sit/stand, crouch, roll, jump, landing, stumble and surface contact.
- Character-specific movement signatures must be subtle and not distract from dialogue.

## 5. Fictional game and film weapon/prop sound effects
This category is for non-instructional fictional audio design only. Create stylized, non-operational sound effects for invented or game/film props. Do not derive real weapon construction, handling, operation or tactical guidance from sound design.

- Fictional firing/event cue families: short, medium and heavy cinematic impact signatures; energy pulse, beam, arc, plasma-like, magical projectile and sci-fi launch sounds.
- Mechanical prop handling Foley: safe fictional prop movement, holster/attachment movement, decorative part rattle and stylized transform cues.
- Reload-like game UI sequence sounds may be represented as abstract, invented interface Foley; do not model real mechanisms.
- Projectile travel: stylized whoosh, pass-by, ricochet-like game cue, distant impact and environmental tail.
- Impact families: wood, stone, metal, dirt, glass-like break, shield, armor-like costume, energy barrier and soft surface.
- Melee game props: blade draw/return as stylized Foley, air-swish variations, contact with fictional materials, block/parry, deflection, heavy impact, magical trail and safe prop movement.
- Bow/fantasy projectile: string-like musical twang, airy release, stylized flight and target impact; keep it fictional and non-instructional.
- Explosive-looking fictional VFX: designed cinematic low/mid/high impact layers, debris-like foley and reverberant tail only as sound art. No real-world explosive recipes or device detail.
- Weapon/prop UI: equip, select, cooldown, empty-state, upgrade, ability-ready and inventory cues.
- Avoid excessive loudness, piercing transients or identical repeated samples. Provide accessibility options and separate mix controls.

## 6. Impact, destruction and material interaction library
- Wood: light knock, hollow knock, creak, scrape, flex, crack and stylized break.
- Metal: tap, clang, ring, rattle, scrape, panel flex and resonant impact.
- Stone/concrete: tap, heavy thud, grit, crumble, chip and debris fall.
- Glass/ceramic: light clink, resonance, crackle and designed breakage.
- Paper/cardboard: rustle, fold, tear, crumple, box movement and paper stack.
- Fabric/leather: rustle, flap, stretch, buckle, strap pull and soft contact.
- Plastic/rubber: click, squeak, flex, bounce, scuff and impact.
- Soil/sand/gravel: scatter, compression, drag, fall and foot contact.
- Water: drip, plop, splash, slosh, ripple, spray, bubble and underwater movement.
- Object handling: pick up, put down, slide, rotate, drop, roll, bounce, stack, open, close, latch and lock.
- Destruction: staged pre-impact, impact, breakup, debris motion, settling and aftermath. Match the visible material and scale; do not use one generic crash sound.

## 7. Doors, furniture, machines and world props
- Doors: handle, latch, unlock, hinge, open, close, slam, soft close, rattle, creak, bolt and room-specific resonance.
- Gates/fences: metal gate swing, wooden gate creak, chain, latch and fence vibration.
- Windows/shutters/blinds: glass movement, frame rattle, shutter movement, curtain and wind.
- Furniture: chair drag, chair creak, drawer, cabinet, table contact, bed movement, sofa compression and object placement.
- Appliances: refrigerator, fan, AC, washing machine, microwave, kettle, lift/elevator and household controls.
- Industrial: motors, pumps, fans, conveyors, hydraulic-like ambience, switches, relays, alarms, machinery loops and shutdown.
- Workshop: tool handling, workbench impacts, clamps, containers and ventilation. Keep tool sound cues generic and non-instructional.
- Electronics: button, switch, touchscreen, device boot/shutdown, notification, charging, static-like fictional UI and power hum.
- Architecture: room tone, pipes, vents, footsteps from other rooms, stairwell echo, elevator movement and building creaks.

## 8. Environment, weather and nature sound library
### Forest, jungle, park and garden
Bird species layers, insects, distant wildlife, leaf rustle, branch creak, grass movement, canopy wind, small animal movement, distant stream and seasonal changes.

### Village, farm and countryside
Farm animal calls, distant people, carts, wind, crops, trees, water pump ambience, bells, field insects, birds, footsteps and rural machinery.

### City and street
Traffic beds, distant horns, pedestrians, crowd walla, footsteps, bicycle bells, public transport, storefront doors, construction ambience, crosswalk cues and alley reflections.

### Indoor public places
Restaurant/cafe crowd, dishes, cutlery, chairs, kitchen room tone, mall crowd, station/airport PA, escalator, elevator, queue ambience, footsteps and doors.

### Weather
Light/heavy rain, roof rain, window rain, puddles, gutter flow, thunder distant/near, wind gusts, storm pressure, snow wind, ice crackle and post-rain drips.

### Water locations
Pond, lake, river, stream, waterfall, ocean surf, shoreline, dock, underwater ambience, boat wake, rain impacts, flowing drain and fountain.

### Desert, mountain, cave and snow
Dry wind, sand movement, sparse wildlife, mountain gusts, distant echoes, cave drips, underground water, snow crunch, ice movement and altitude-exposed ambience.

### Sci-fi/fantasy worlds
Original energy hums, magical ambience, portals, alien wildlife, spacecraft interiors, machinery, holographic UI, fantasy village, enchanted forest and supernatural room tone.

## 9. UI, game feedback and interaction sound library
- Navigation: hover/focus, select, confirm, back, cancel, tab change, scroll, open/close panel.
- Inventory: pickup, equip, unequip, item inspect, drop, combine, unavailable, full inventory and rarity reveal.
- Gameplay: objective update, checkpoint, quest accepted/completed/failed, save/load, map marker, interaction prompt and tutorial cue.
- Status: health/energy/state warning, cooldown ready, ability activation, low resource, success/failure and pause/resume.
- Match/game: countdown, round start/end, victory/defeat, score update, team status and spectator transition.
- Accessibility: adjustable volume groups, reduced sharp transients, mono compatibility, subtitle/caption pairing and optional visual indicators.
- Keep UI sounds short, recognizable, consistent and non-fatiguing. Never let them mask dialogue or important world cues.

## 10. Dialogue, crowd, radio and cinematic support
- Dialogue clean tracks, alternate takes, breaths, efforts, reactions, whispers, shouts and off-screen lines.
- Crowd walla: small group, medium crowd, large crowd, indoor/outdoor, calm/excited/tense, language-aware but non-intelligible background layers.
- Radio/PA: filtered voice, static-like transition, call sign style fictional cues, announcements and distance perspective.
- Cinematic transitions: risers, whooshes, impacts, drones, tonal transitions, reverse textures, stingers and silence drops.
- Keep music, dialogue, ambience, Foley and effects on separate stems.
- Build silence intentionally; not every moment needs a sound. Use contrast to make important events readable.

## 11. Sound implementation architecture
Every sound event should be data-driven and carry:
- Stable event ID and human-readable name.
- Category, asset path, source/license, duration and loop/one-shot classification.
- Trigger condition and owner object/actor.
- Surface/material/vehicle/animal/character state tags.
- Distance, attenuation, spatialization and reverb settings.
- Priority, concurrency group, cooldown, probability and variation set.
- Volume/pitch ranges and random seed policy.
- Platform quality tier and fallback.
- Subtitle/caption or accessibility label if relevant.

### State-driven examples
- Car: engine state + RPM/load + gear + speed + surface + camera perspective select layered loops and one-shots.
- Horse: gait + foot-contact events + surface + tack movement + breathing state + distance select hoof and animal Foley.
- Bird ambience: biome + time of day + weather + distance + cooldown select calls and wing movement.
- Footsteps: animation notify + physical material/surface query + gait + footwear select the correct step family.
- Door: state transition + material + movement speed + room acoustics select latch/hinge/impact cues.
- Water: impact velocity + depth + object scale + surface state select splash/ripple/wake layers.
- Fictional prop action: game animation/event state selects stylized cue; no real-world operational modeling.
- UI: navigation/gameplay state selects consistent feedback and prevents duplicate events.

### Anti-repetition and adaptive behavior
- Use multiple takes and carefully varied layers.
- Randomize within a designed range; do not randomize so much that identity changes.
- Use cooldowns, weighted selection and state-aware transitions.
- Avoid restarting long ambience loops on every trigger.
- Crossfade loop changes and avoid phase-aligned repetition.
- Use distance and occlusion to prevent every source sounding equally close.
- Use dynamic mixing/ducking to preserve dialogue and important alerts.

## 12. Recording, sourcing and asset creation
- Record or generate clean isolated takes with room tone and metadata.
- Capture multiple performances for footsteps, animal calls, doors and impacts; avoid cloning a single sample into an obvious loop.
- Use close, mid and distant perspectives where useful.
- Record sample rate, bit depth, channel count, loudness, peak and file format.
- Edit clicks/noise carefully without removing natural transients.
- Create seamless loops with inspected loop points and no audible boundary.
- Keep original recordings read-only; place edited, normalized, filtered and engine-ready files in separate derivative folders.
- Use original sound synthesis, commissioned recording or licensed libraries. Track source, license, attribution and usage restrictions.
- Do not label a placeholder, event name or generated description as an actual sound asset.

## 13. Unreal Engine, Blender and middleware integration
### Unreal Engine
Check installed UE version and available plugins. Use appropriate Audio Components, MetaSounds, Sound Cues, Sound Attenuation, concurrency, submixes, Quartz/timing tools, animation notifies, physical materials, gameplay events and packaged-build tests where supported. Use Niagara only for visual effects, with audio events coordinated through real gameplay/animation events.

### Blender
Use the audio sequencer for animatic, shot timing and review. Synchronize animation and sound using frame rate/timecode and markers. Do not treat Blender as a full game-audio middleware replacement.

### Wwise/FMOD
Use only when installed, licensed and integrated. Build event naming, switches/states, RTPC-like parameters, banks, buses, snapshots and profiling according to the chosen middleware version.

## 14. Suggested asset folder and naming convention
Organize audio without overwriting source assets:
- Audio/Source/ — immutable original recordings and licensed source files.
- Audio/Edited/ — cleanup and designed takes.
- Audio/Game/ — engine-ready one-shots, loops and event assets.
- Audio/Film/ — dialogue, Foley, ambience, design and stems.
- Audio/Metadata/ — cue sheets, licenses, event manifests and mapping tables.
- Audio/QA/ — loudness reports, loop checks and test recordings.

Suggested IDs:
- AMB_NATURE_BIRDS_FOREST_DAY_001
- AMB_WEATHER_RAIN_ROOFLIGHT_001
- VEH_CAR_ENGINE_IDLE_INTERIOR_001
- VEH_CAR_TIRE_GRAVEL_ROLL_001
- ANM_HORSE_HOOF_TROT_MUD_001
- ANM_HORSE_NEIGH_DISTANT_001
- CHR_FOOTSTEP_BOOT_WOOD_WALK_001
- PROP_DOOR_WOOD_OPEN_CREAK_001
- IMPACT_METAL_HEAVY_HIT_001
- UI_MENU_CONFIRM_001
- FX_FICTIONAL_ENERGY_PULSE_001
Use consistent IDs and never rename supplied originals without explicit permission; map legacy names in a manifest.

## 15. Mixing and technical quality
- Balance dialogue, ambience, Foley, effects, UI and music using separate buses.
- Preserve headroom; avoid clipping and harsh peaks.
- Check mono compatibility, stereo phase, low-frequency buildup and excessive reverb.
- Use perspective: close sources have detail; distant sources are filtered and quieter.
- Match acoustic space and occlusion to geometry and listener position.
- Use appropriate loudness targets for the actual platform/distributor rather than assuming one universal target.
- Provide per-category volume controls and master accessibility options.
- Profile simultaneous voices, memory, streaming and CPU cost on target hardware.
- Test headphones, speakers, phone speakers and mono where practical.

## 16. Required sound coverage checklist
For every production, explicitly mark each relevant category as implemented, sourced, generated, intentionally silent, not needed or unavailable:
- Dialogue, narration, crowd, radio and music.
- Environment beds, weather, nature, water and interiors.
- Character movement, footsteps, breathing, clothing and gear.
- Horse/animal/creature voices and movement.
- Cars, bikes, trucks, trains, aircraft and boats.
- Doors, furniture, machines, electronics and props.
- Material-specific handling, impacts, collisions and breakage.
- Fictional game/film prop and combat effects.
- UI, gameplay feedback, transitions and cinematic design.
- Interaction triggers, variations, spatialization, mixing and accessibility.

## 17. Required delivery report
Report the number of actual sound files and events separately. Include:
- Cue sheet and event manifest.
- Source/derivative file inventory and license metadata.
- Implemented categories and intentionally omitted categories.
- Engine/middleware versions and integration status.
- Loop, variation, spatialization, concurrency and state-trigger tests.
- Mix/technical QA, target platforms and known gaps.
- Distinguish real recordings/generated audio from placeholder cues and written specifications.

## Official documentation starting points
- Unreal Engine Audio: https://dev.epicgames.com/documentation/en-us/unreal-engine/audio-in-unreal-engine
- Unreal Engine MetaSounds: https://dev.epicgames.com/documentation/en-us/unreal-engine/metasounds-in-unreal-engine
- Unreal Engine Sound Cues: https://dev.epicgames.com/documentation/en-us/unreal-engine/sound-cue-in-unreal-engine
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Wwise documentation: https://www.audiokinetic.com/en/library/
- FMOD documentation: https://www.fmod.com/documentation/

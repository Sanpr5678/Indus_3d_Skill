# Manual 71 — Vehicle Engine Start, Tire Rolling and Mechanical Audio Integration

## Mission

Make every vehicle scene sound like a designed, event-driven soundscape rather than a silent animation, generic loop, assistant voice, operating-system sound or arbitrary local placeholder.

**Critical distinction:** Claude's conversational voice, a local assistant voice, system TTS, text narration and temporary placeholder audio are not vehicle sound effects. Never use them as a substitute for engine, tire, brake, suspension or mechanical sounds. Game/film audio must be actual playable project audio assets, triggered by the correct events.

This is an additive workflow. It does not claim that sound files or project integrations already exist.

## 1. Mandatory preflight

1. Locate the actual .blend, Unreal, Unity, Godot or other source project. If absent, mark runtime integration NOT STARTED and request the project file.
2. Inventory audio folders, engine events, sound banks, mixer buses, animation notifies, vehicle scripts and existing audio references.
3. Detect the real audio runtime: Unreal Audio Components/MetaSounds, Unity AudioSources/AudioMixer, Godot AudioStreamPlayers, FMOD, Wwise or another installed system. Do not assume one is available.
4. Classify existing sounds as original recordings, generated audio, licensed imports, placeholders, assistant/TTS output or missing references.
5. Preserve source files and existing assets. Make changes in a versioned copy or additive patch.
6. Reproduce one startup and one rolling event before making broad changes.

Do not say audio is fixed until the real project plays the correct files at the correct events and has been auditioned.

## 2. Required vehicle audio event map

Every visible vehicle action that is audible in context needs a named event.

| Event ID | Trigger | Sound |
|---|---|---|
| VEH_ENGINE_START | Start input / ignition transition | Starter engagement, engine catch and start transient |
| VEH_ENGINE_IDLE | Engine running at rest | Stable idle loop with natural variation |
| VEH_ENGINE_SHUTDOWN | Engine stop transition | Wind-down and shutdown transient |
| VEH_ENGINE_REV | RPM rises while stationary | RPM-following rev layer |
| VEH_ENGINE_LOAD | Throttle/load while moving | Load-dependent engine layer |
| VEH_GEAR_SHIFT_UP / DOWN | Gear transition | Distinct drivetrain shift transition |
| VEH_TIRE_ROLL_ASPHALT | Wheel contact and movement on asphalt | Continuous speed-dependent tire roll |
| VEH_TIRE_ROLL_GRAVEL | Wheel contact and movement on gravel | Loose aggregate tire roll |
| VEH_TIRE_ROLL_DIRT | Wheel contact and movement on dirt | Granular rolling layer |
| VEH_TIRE_ROLL_MUD | Wheel contact and movement in mud | Wet suction/squelch and tire movement |
| VEH_TIRE_ROLL_WET | Wet road contact | Wet tire hiss/spray scaled by speed and wetness |
| VEH_TIRE_ROLL_SNOW | Snow contact | Compressed snow crunch/roll |
| VEH_BRAKE | Brake input / deceleration | Brake and tire deceleration layers |
| VEH_SUSPENSION_BUMP | Suspension compression/rebound | Short chassis/suspension impact |
| VEH_BODY_RATTLE | Surface vibration/body motion | Subtle speed/state-dependent rattle |
| VEH_STEERING | Audible low-speed steering/contact | Tire scrub or mechanical cue, not a constant loop |
| VEH_HORN | Horn input | Vehicle-specific horn |
| VEH_DOOR_OPEN / CLOSE | Door animation | Latch, seal and panel movement |
| VEH_PASSBY | Vehicle passes listener | Distance, direction and Doppler-aware exterior mix |
| VEH_INTERIOR_LOOP | Listener inside cabin | Filtered engine, road, ventilation and trim |
| VEH_EXTERIOR_LOOP | Listener outside | Exterior engine, tire and air movement |

These are event definitions, not proof that corresponding audio files exist. The manifest must distinguish FILE PRESENT, PLACEHOLDER, MISSING and NOT TESTED.

## 3. Engine startup sequence

A start action is a timed sequence, not a generic beep or spoken voice:
1. Optional electrical/ignition wake cue where appropriate.
2. Starter motor/cranking while the start state is active.
3. Engine catch/ignition transient at the actual state transition.
4. Brief RPM rise and settle.
5. Crossfade to the idle loop.

Do not enter idle if the start event fails. Prevent duplicate startup sounds from repeated input, animation re-entry or network replication. Support cold/warm variants only where appropriate. Shutdown must fade engine layers and play a wind-down.

## 4. Tire rolling and wheel synchronization

Tire sound follows actual wheel contact, speed, surface and camera perspective.

- Read wheel contact from vehicle physics/collision or a verified ground-contact trace.
- Determine surface material from the hit surface/material tag, not a hardcoded global setting.
- Drive rolling intensity and pitch from vehicle speed and wheel state within a restrained range.
- Blend surface layers when wheels cross asphalt, gravel, dirt, mud, wet ground, snow or metal decking.
- Tire roll fades to silence at rest; never leave a rolling loop active while parked.
- Use short bump transients from actual suspension/contact events, not every animation frame.
- Wet-road spray responds to wetness and speed. Never play heavy splash on dry asphalt.
- Tire squeal/skid cues require an actual slip/skid state.
- Test forward/reverse, crawl, cruise, acceleration, braking, turning and surface transitions.

A rotating wheel while the vehicle is stationary should not automatically trigger full-speed road-roll audio.

## 5. Real audio files and provenance

Use original recorded/generated audio or properly licensed library material. Check each exact licence and attribution before import. Suggested additive folder layout:

    Audio/Vehicles/Cars/Engine/Start
    Audio/Vehicles/Cars/Engine/Idle
    Audio/Vehicles/Cars/Engine/Rev
    Audio/Vehicles/Cars/Engine/Load
    Audio/Vehicles/Cars/Engine/Shutdown
    Audio/Vehicles/Cars/Tires/Asphalt
    Audio/Vehicles/Cars/Tires/Gravel
    Audio/Vehicles/Cars/Tires/Dirt
    Audio/Vehicles/Cars/Tires/Mud
    Audio/Vehicles/Cars/Tires/Wet
    Audio/Vehicles/Cars/Tires/Snow
    Audio/Vehicles/Cars/Mechanical/GearShift
    Audio/Vehicles/Cars/Mechanical/Brake
    Audio/Vehicles/Cars/Mechanical/Suspension
    Audio/Vehicles/Cars/Mechanical/Doors
    Audio/Vehicles/Manifest

Each manifest row must include stable asset/event ID, filename/path, vehicle class/state, source category, source URL/creator/licence when imported, duration, sample rate, channels, codec, loop points, engine import status and audition result.

Do not commit unlicensed third-party recordings into the public Skill repository. Project-specific sound files belong in the user's project or a separately licensed asset package. A cue sheet or manifest is not a playable audio library.

## 6. Mixing and spatial behavior

- Separate engine, tire/road, mechanical, interior, exterior, ambience, dialogue, music and UI buses.
- Crossfade idle/load/rev and surface layers.
- Apply distance attenuation, obstruction/occlusion and listener-relative perspective.
- Interior audio is filtered/damped compared with exterior; opening a window/door can change the mix.
- Avoid clipping, excessive volume, phasey wheel loops and repeated identical bumps.
- Keep assistant narration, chat voice and OS TTS out of vehicle SFX buses unless a character voice/navigation prompt is explicitly requested.

## 7. Aircraft, train and boat routing

Aircraft use aircraft-specific turbine/propeller and cabin/ground-roll layers, not car engine/tire loops. Trains distinguish traction, rail roll, bogie, brake, door and horn. Boats distinguish engine load, hull slap, wake, rope/rigging and water contact. These are visual/game sound-design tasks, not real-world operational engineering instructions.

## 8. Required integration tests

1. Vehicle off → start → idle → shutdown.
2. Repeated start input; verify one sequence, no stacked duplicates.
3. Stationary rev; verify engine rev without tire roll.
4. Slow asphalt drive; verify tire roll starts with movement/contact.
5. Full stop; verify tire roll fades out.
6. Asphalt → gravel → dirt → wet transition; verify correct crossfades.
7. Accelerate, coast, brake and reverse; verify engine/tire behavior follows state.
8. Bump; verify suspension cue syncs to contact.
9. Cabin and exterior listening positions; verify perspective/attenuation.
10. Missing-file test; never substitute assistant voice, TTS, system sound or unrelated local audio.
11. Reload project; verify all references remain valid.
12. Export a short capture and audition the final mix.

Record project/tool versions, event IDs, filenames and results. Mark each test PASS, FAIL, BLOCKED or NOT TESTED.

## 9. Automatic sound omission audit

Before delivery, compare the visual/action brief against the audio map:
- Does the engine visibly start, idle, rev, accelerate or stop?
- Do wheels rotate and contact the ground?
- Does the vehicle move across different surfaces?
- Are gear, brake, suspension, steering, door, horn or collision actions present?
- Does the listener move between cabin and exterior?
- Are passing vehicles and environment audible where appropriate?

Any required visible action without a corresponding event is an omission. Report and implement it; do not mark the scene complete.

## 10. Completion rule

A manual update is not a runtime fix. If the source project or audio-generation/integration tools are unavailable, report PROJECT INTEGRATION: NOT STARTED and AUDIO FILES: NOT CREATED/NOT VERIFIED. Ask for the actual project file to integrate the event system. Never claim the vehicle now sounds correct until the files exist, events trigger and the result has been auditioned.

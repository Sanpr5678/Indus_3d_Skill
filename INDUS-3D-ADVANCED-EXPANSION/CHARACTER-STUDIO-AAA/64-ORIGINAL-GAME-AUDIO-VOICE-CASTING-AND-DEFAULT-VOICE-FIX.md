# Manual 64 — Original Game Audio, Voice Casting and Default-Voice Fix

## Mission
Ensure Indus projects use deliberate, scene-aware audio rather than silently falling back to a generic assistant/default voice or a few unrelated placeholder sounds. Separate dialogue, voice performance, environmental ambience, Foley, designed sound effects, music and interactive audio events. This manual is additive to Manual 32 and the existing audio systems.

## 1. First diagnose what “default voice” means
Before changing anything, inspect the actual project and runtime:
- Is the output spoken by the assistant/chat interface, a TTS provider, a game engine voice asset, a temporary placeholder, or an imported recording?
- Identify the actual provider, model, voice ID, locale, project settings and playback path where available.
- Inspect the audio asset/event references and determine whether the intended Indus voice profile is mapped or whether a generic default is selected.
- Do not assume a Claude conversational voice is a game voice-generation service. Do not claim that changing a Skill markdown file changes the assistant's platform voice.
- Keep chat-assistant voice settings separate from the audio assets and voice profiles inside a game/film project.

## 2. No silent default-voice fallback
- Every speaking character must have an explicit casting record: character ID, role, language/locale, internal Indus profile ID, performance direction, pronunciation notes and approved voice asset/provider mapping.
- Never silently substitute a generic/default voice when the chosen profile is unavailable.
- If a configured provider cannot generate the selected profile, report VOICE NOT GENERATED / PROVIDER UNAVAILABLE and request a supported alternative or use an approved human recording.
- Do not invent provider voice IDs. Internal Indus profile IDs are catalogue labels, not provider API identifiers.
- Do not clone or imitate a real person's voice without appropriate permission and rights.
- Maintain stable voice identity across scenes, dialogue revisions and localization. Store provider/model/voice ID and generation settings with each take.
- If the user explicitly requests a neutral placeholder, label it TEMP VOICE and keep it separate from final dialogue.

## 3. Use the Indus voice catalogue correctly
- Read the existing voice catalogue and Manual 32 before dialogue generation.
- Match character role, age range as fictional casting context, language, locale, accent, vocal texture and performance direction to a catalogue profile.
- Verify the real provider's available voice list and mapping at runtime. Do not assume every catalogue profile has an external TTS equivalent.
- Create a voice assignment table before generating lines.
- Generate a short approved audition sample first; review pronunciation, consistency, intelligibility and performance before producing the full line set.
- Keep separate localized takes for each language and stable line IDs for subtitles/lip-sync.

## 4. Build real audio assets, not just descriptions
For every sound category, report separately:
- Actual recorded source files.
- Actual generated/synthesized audio files.
- Licensed imported files.
- Engine events that reference playable files.
- Temporary placeholders.
- Planned but not yet created cues.

A written sound list, cue name or event stub is not an audio asset. A successful file export is not proof that it sounds correct; audition it.

## 5. Environmental soundscape layers
Create a scene-specific audio map with emitter positions, radii, states, variations and mix priority.

### Forest and jungle
- Continuous low-level forest bed, varied insect layers, distant birds, near bird calls, canopy wind, leaf movement, branch creaks, occasional falling debris and water/stream sounds where present.
- Use time-of-day, season, weather, canopy density and location to vary the mix.
- Avoid one repeated bird loop or identical calls at every tree. Randomize start offsets and use non-repeating variations with cooldowns.
- Use occlusion and distance filtering so deep-forest sources feel embedded in vegetation.

### Mountains and alpine zones
- Wind beds with gust variation, ridge exposure, distant valley wind, snow/ice ambience, rock movement, stream/waterfall beds and surface-specific footsteps where relevant.
- Use altitude, shelter, weather and camera/listener exposure to change wind intensity.
- Avoid a single loud wind loop covering every mountain area.

### Shore, sea and underwater
- Separate gentle shoreline wash, breaking surf, distant open-sea swell, water against rocks, wind, seabirds and harbour activity.
- Underwater audio should have a distinct filtered perspective and transition smoothly across the waterline.
- Add localized water movement near rocks, docks, hulls and shallow areas.
- Match surf intensity to wave state and shoreline geometry; do not use one generic ocean loop for all conditions.

### Boats, ships and harbours
- Layer hull water slap, low hull creaks, ropes/fenders, deck movement, wind across rigging, vessel ambience and engine/machinery ambience appropriate to the fictional vessel.
- Separate interior and exterior acoustic spaces.
- Boat movement, turning and wake events should trigger corresponding water audio only when the visual/physics event occurs.
- Use distance and occlusion for other vessels and harbour sources; avoid all sounds at full volume.

## 6. Foley and interaction
- Footsteps vary by surface and movement state: soil, leaf litter, mud, rock, gravel, snow, wet deck, wood, metal and interior flooring.
- Character Foley includes clothing, straps, equipment movement, breathing and contact sounds appropriate to the scene.
- Object sounds must match material, size, mass impression and action; avoid reusing the same generic thud for every prop.
- Use animation/gameplay events for sync rather than arbitrary looping.
- Keep source recordings immutable and create edited derivatives in separate folders.

## 7. Sound event architecture
- Use stable event IDs and clear naming: AMB_BIOME_ZONE_STATE_VARIANT, WTR_SURF_TYPE_INTENSITY_VARIANT, VSL_HULL_ACTION_VARIANT, CHR_FOOTSTEP_SURFACE_GAIT_VARIANT, UI_ACTION_VARIANT.
- Separate ambience beds, one-shots, Foley, dialogue, music and UI into editable buses/stems.
- Use event-driven state changes for biome, time, weather, interior/exterior, underwater/above-water, vessel speed and proximity.
- Support crossfades, cooldowns, random start offsets, variation pools, concurrency limits and priority.
- Prevent duplicate emitters, runaway loops, abrupt cutoffs and excessive simultaneous sources.
- Add accessibility controls and independent volume sliders for dialogue, ambience, effects, music and UI.

## 8. Audio tools: choose by verified availability
Candidate approaches include:
- Engine-native audio systems and spatial emitters.
- FMOD or Wwise if actually installed, licensed and integrated.
- DAW/audio editing tools for editing, cleanup, layering, mixing and mastering.
- Original procedural synthesis for appropriate non-dialogue effects.
- Properly licensed field recordings and sound libraries.
- Verified TTS provider only for dialogue/voice performance, with a real provider voice mapping.

Do not force Blender to be the audio workstation or voice generator. Blender can help with timing/animatics, but use an appropriate audio tool for editing and mixing. Do not claim middleware integration until a test event plays in the target project.

## 9. Audio QA
- Audition every hero cue and representative variations.
- Verify loop seams, clicks, clipping, noise, phase, mono compatibility and loudness for the actual target.
- Test near/far, indoor/outdoor, occluded/unoccluded, above/below water, calm/storm, day/night and transition states.
- Test multiple simultaneous emitters and voice concurrency on target hardware.
- Confirm that character voice identity remains stable and no unapproved default voice appears.
- Confirm that subtitles, dialogue IDs, lip-sync and localized audio match.
- Record actual playback test results; if no playback/inspection path exists, mark AUDIO QA NOT TESTED.

## 10. Required delivery structure
- Audio/Source/ — immutable original recordings and licensed source files.
- Audio/Generated/ — actual generated/synthesized files.
- Audio/Edited/ — cleaned and designed derivatives.
- Audio/Dialogue/ — final character dialogue by stable speaker/line IDs.
- Audio/Game/ — engine-ready loops and one-shots.
- Audio/Stems/ — dialogue, ambience, Foley, effects, music and UI stems.
- Audio/Metadata/ — cue sheet, voice map, event manifest, locale map and license records.
- Audio/QA/ — audition notes, loop checks, playback captures and mix reports.

## 11. Required report
State:
- Whether the observed voice was assistant voice, project TTS, imported recording or placeholder.
- Internal Indus profile IDs and actual provider voice IDs separately.
- Number of real audio files generated/imported/recorded.
- Number of implemented playable events.
- Categories completed, missing, placeholder or intentionally silent.
- Middleware/provider and version only if verified.
- Actual playback QA performed and remaining gaps.

Never claim “voice fixed” or “sound complete” merely because a catalogue or cue sheet exists. Verify the actual project playback.

# Manual 32 — Voice Casting and Audio Production for Film, Games and Animation

## Mission
Provide automatic, multilingual voice casting and production planning for films, games, trailers, cinematics, animation, machinima and interactive characters. The user describes the story, character and performance; the assistant detects the audio requirements and selects a suitable voice profile without requiring the user to specify technical audio terminology.

The companion catalogue is:
`voice-catalog/indus-voice-profiles.json`
It contains 215 stable internal casting profiles: 100 Indian and 115 international.

## Important ID distinction
- `INDUS-VOICE-IN-###` and `INDUS-VOICE-GL-###` are Indus internal casting-profile IDs. They describe desired voice qualities and are stable catalogue identifiers.
- They are **not** real ElevenLabs, OpenAI, Google, Azure, Resemble or other provider API voice IDs.
- Never fabricate provider IDs or claim a profile is directly playable.
- At runtime, inspect the connected provider's current voice-list API/documentation, permissions, supported languages and account access. Map an internal profile to a real provider voice only after verifying its actual ID and language/accent support.
- Store provider mappings separately (provider name, actual provider voice ID, model, supported locale, retrieval date, permission/consent status). If no provider is connected, use the profile as a casting brief and say that generated audio is not yet available.

## 1. Automatic casting workflow
For each movie/game/animation task:
1. Detect whether dialogue, narration, character barks, radio/PA, crowd walla, singing, accessibility narration or no voice is needed.
2. Extract each speaking role's language, locale/accent, approximate vocal age range for fictional casting, pitch range, timbre, personality, emotional range, speaking pace, scene context and continuity needs.
3. Select an internal profile from the catalogue based on character and scene—not simply the first matching language.
4. Check the provider's real available voice catalogue. Verify language/accent support, voice style, model capabilities, commercial/project permissions and current provider ID.
5. If a good exact match is unavailable, choose the closest verified voice, disclose the compromise, or produce a casting brief for a human voice actor.
6. Keep one consistent voice mapping for each character across scenes, episodes, cutscenes and localization unless the story deliberately changes it.
7. Generate a short audition line first; review pronunciation, emotion, pacing, age suitability, intelligibility and character fit before producing full dialogue.
8. Produce dialogue in scene-sized batches with stable speaker IDs, script version, pronunciation dictionary and timing metadata.
9. Integrate dialogue with animation/game timelines, edit, mix and validate.
10. Report which audio was generated, which is only planned, and which requires an external provider or human recording.

## 2. Catalogue usage
- Indian profiles: 100 across Hindi, Bengali, Tamil, Telugu, Marathi, Gujarati, Punjabi, Malayalam, Kannada, Urdu, Assamese, Odia and Bhojpuri, including selected regional accent profiles.
- International profiles: 115 across English, Japanese, Korean, Mandarin Chinese, Arabic, Spanish, French, German, Portuguese, Russian, Turkish, Indonesian and Thai.
- Each profile provides language code, accent profile, archetype, timbre, pitch range, pace, delivery and use cases.
- Internal IDs are casting descriptors. They do not guarantee a real speaker, a specific person's voice, or a provider voice's availability.
- Never imitate a living actor, celebrity, known voice actor or private person by name. Use broad vocal characteristics and original fictional performances. Use voice cloning only with explicit documented consent and provider permission.

## 3. Casting archetypes and character fit
Match the voice to the character's dramatic function:
- Protagonist/lead: grounded, expressive, intelligible; avoid generic trailer delivery for ordinary dialogue.
- Mentor/elder: measured pace, warm or authoritative resonance, controlled breath.
- Antagonist: distinctive rhythm and restraint; do not rely only on an artificially low pitch.
- Comic side character: timing, articulation and contrast; avoid caricaturing a real accent or community.
- Youthful animated role: energetic, agile delivery with age-appropriate direction.
- Creature/fantasy role: original vocal design, layered processing and clear intelligibility; do not over-process every line.
- Narrator: stable diction, breath control and pacing matched to documentary, cinematic or game exposition.
- Background NPCs: varied but coherent voice sets, short barks, localized pronunciation and controlled repetition.
- Crowd: licensed crowd recordings or synthesized non-identifiable walla layers; avoid duplicating a single line unnaturally.

## 4. Performance direction
For each line specify:
- speaker and internal profile ID;
- exact script text and language/locale;
- intention and subtext;
- emotional intensity (subtle, medium, strong);
- pace, pauses, emphasis and breath;
- distance/space (close mic, room, radio, outdoors);
- pronunciation notes for names, places and invented terms;
- continuity notes and any alternate takes.

Do not put stage directions inside spoken text unless the TTS system explicitly supports markup. Keep dialogue and direction in separate fields.

## 5. Film and animation audio pipeline
- Script breakdown: extract dialogue, narration, reactions, breaths, efforts, chants and off-screen lines.
- Casting: assign a profile and verify a real voice implementation or human performer.
- Audition: render one short sample per candidate; compare naturalness and emotional range.
- Recording/generation: use consistent model, settings, pronunciation and loudness targets per character.
- Editing: remove unwanted silence/noise, align takes, preserve intentional pauses and breaths.
- Sync: use phoneme/word timing where available; drive facial animation and lip-sync with the chosen tool, then manually correct important close-ups.
- Sound design: separate dialogue, Foley, ambience, impacts, transitions and score.
- Mix: prioritize dialogue intelligibility, spatial consistency, dynamic range and platform loudness requirements.
- Master/export: archive stems, clean dialogue, final mix, cue sheet, subtitle file and metadata.

## 6. Game audio pipeline
- Use dialogue events and stable speaker IDs rather than embedding one long audio file for every interaction.
- Design event naming, localization keys, subtitle IDs, line variants, priority, cooldown and interruption behavior.
- Support reactive barks, combat efforts, traversal, damage reactions, NPC conversations, radio filters and environmental announcements where relevant.
- Use middleware such as Wwise or FMOD only when installed/licensed and appropriate; otherwise use the engine's native audio system.
- In Unreal Engine, evaluate MetaSounds, Sound Cues, Audio Components, Dialogue Wave/Dialogue Voice assets, Sound Attenuation, concurrency, submixes and audio gameplay integration according to the installed UE version.
- Set 2D/3D spatialization, attenuation, occlusion, reverb sends, voice limits and streaming budgets.
- Build localization-ready dialogue tables and verify missing/duplicate audio assets.
- For mobile, control decoded audio memory, voice concurrency, sample rates, compression, streaming and package size.

## 7. Music, ambience and sound effects
- Detect whether the project needs score, adaptive music, ambience, Foley, UI sounds, creature sounds or cinematic transitions.
- Keep music, dialogue, Foley, ambience and effects on separate editable tracks/stems.
- Use original compositions or properly licensed assets; do not reproduce copyrighted film/game scores or existing songs.
- Use procedural synthesis or sound libraries only when available and permitted.
- Match reverb, distance, perspective and room tone to the visual scene.
- Avoid masking dialogue with music or excessive low-frequency effects.
- For interactive games, use adaptive layers, transitions and state-driven cues only where the gameplay benefits.

## 8. Localization and pronunciation
- Keep source script, translation, localized script, subtitle and audio files linked by stable line IDs.
- Use native-language pronunciation review for names, dialects and culturally specific terms.
- Do not assume that a language label guarantees the right accent.
- Maintain a pronunciation dictionary for character names, locations, fictional terms and recurring phrases.
- Provide subtitles/captions and speaker labels where required.
- Preserve meaning, timing and character intention during localization; do not mechanically translate idioms.

## 9. Blender, Unreal and DCC integration
- Blender: use available audio strips/sequencer tools for timing, animatic review and synchronization; do not assume Blender is a full voice-generation service.
- Unreal Engine 5: integrate dialogue assets, MetaSounds/audio systems, animation curves, facial/lip-sync data and Sequencer/cutscene timing where supported by the installed version.
- Animation DCCs: use supported import/export formats and timecode/frame-rate alignment.
- Keep source audio, generated takes, cleaned dialogue, final mixes and metadata in separate folders with versioned filenames.
- Preserve the original project and source assets; add audio systems without deleting existing animation or scene content.

## 10. QA checklist
- Correct language, locale and pronunciation.
- Character voice consistency across every scene.
- No unintended voice switching or profile mismatch.
- Dialogue is intelligible over score and effects.
- Timing, pauses and lip-sync checked at target frame rate.
- No clipped peaks, abrupt edits, unwanted artifacts or excessive silence.
- Spatial position, attenuation, reverb and occlusion match the scene.
- Subtitle text and audio line IDs match.
- All provider voice IDs were verified; no invented API identifiers.
- Consent, license and usage rights recorded for human voices, voice clones and source recordings.
- Game audio tested under realistic concurrency and target-device limits.

## 11. Required audio delivery report
For substantial work, report:
- Number of speaking roles and dialogue lines.
- Internal profile IDs assigned to each role.
- Actual provider/model/voice IDs only if verified from the connected service.
- Languages/locales and localization coverage.
- Generated audio files, timing/lip-sync assets, stems and subtitles actually created.
- Human-recording or provider dependencies.
- QA performed and known limitations.

## Official starting points
- Unreal Engine Audio: https://dev.epicgames.com/documentation/en-us/unreal-engine/audio-in-unreal-engine
- Unreal Engine MetaSounds: https://dev.epicgames.com/documentation/en-us/unreal-engine/metasounds-in-unreal-engine
- Blender Manual: https://docs.blender.org/manual/en/latest/
- Wwise documentation: https://www.audiokinetic.com/en/library/
- FMOD documentation: https://www.fmod.com/documentation/


## Indus voice identity enforcement — additive requirement
For every new or revised game/film dialogue task, also read Manual 64:
`64-ORIGINAL-GAME-AUDIO-VOICE-CASTING-AND-DEFAULT-VOICE-FIX.md`.

Do not silently use a generic assistant/conversational default voice as a character's final voice. Assign each character a stable Indus profile, verify the actual connected provider's available voice ID, create an audition, approve it, and then generate dialogue. If the provider/profile is unavailable, report VOICE NOT GENERATED rather than substituting a default. Keep assistant/chat voice settings separate from project voice assets; a Skill file cannot change the host assistant's own voice setting.

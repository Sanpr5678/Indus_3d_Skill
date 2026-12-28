# Manual 68 — Execution-First Vehicle Diagnostics and Audio Asset Realization

## Mission
Prevent the assistant from responding to a production request with another promise such as "I will check the wheel bug" and then stopping. The assistant must inspect the actual project, identify the first reproducible defect, run a focused diagnostic, make a versioned correction when possible, and provide evidence. It must also distinguish an audio workflow/manual from actual playable sound files.

## 1. Execution-first rule
Do not send a progress-only response when the project is accessible and the next diagnostic action is clear. In the same task:
1. Locate the actual project, scene, scripts, build logs and current output.
2. Inventory files and preserve originals.
3. Open/read the relevant native project and source scripts.
4. Reproduce the defect or run the smallest diagnostic that can isolate it.
5. Record the exact first failing frame/event, object, property, error or missing dependency.
6. Trace the root cause to concrete evidence.
7. Make the smallest safe correction in a separate version/copy.
8. Re-run the same diagnostic and compare before/after evidence.
9. If the project or runtime is inaccessible, name the exact missing file/access/tool and stop pretending diagnosis has begun.

Never say "I checked", "the cause is", "fixed" or "verified" unless the corresponding inspection/test was actually performed. Never substitute a checklist or new manual for inspecting the actual project.

## 2. Vehicle wheel and motion bug — diagnostic order
Open the real .blend/project and inspect the hierarchy before changing it. Record:
- Vehicle root and chassis object names.
- Each wheel mesh, wheel centre, effective rolling radius and local spin axis.
- Steering pivots and front/rear assignment.
- Suspension pivots/constraints and travel direction.
- Parent hierarchy, object origins, local/world transforms, applied scale/rotation.
- Drivers, constraints, animation actions, NLA tracks, path/curve settings and frame range.
- Physics/collision settings if physics is actually used.

Run these tests in order:
1. **Static alignment:** inspect all wheels at rest; verify each wheel centre aligns with its axle and tyres do not intersect body/ground.
2. **Axis test:** rotate each wheel control by a small known angle in a diagnostic copy; verify the mesh spins around its axle, not around its object origin or chassis.
3. **Direction test:** move the vehicle forward and reverse; verify wheel spin direction is correct on all four corners despite mirrored local axes.
4. **Distance test:** measure chassis travel and effective tyre radius; compare expected wheel angle (travel distance / rolling radius) with the actual driven rotation. State units and sign convention.
5. **Steering test:** test left and right turns; confirm steering yaw occurs around the steering pivot and only intended axles steer.
6. **Suspension test:** move each wheel through its permitted travel; check attachment, body clearance, return and tyre contact.
7. **Timeline continuity:** sample start, first motion, middle, last motion and transition/loop frames; detect root-transform jumps, frame wrapping, action/NLA switches, path endpoint discontinuities, duplicate keys, constraint conflicts and interpolation overshoot.
8. **Full motion test:** run straight travel, reverse, acceleration, braking, left/right turns and uneven-road preview.

Do not assume the bug is wheel rotation. The symptom may originate in parent transforms, origins, scale, wrong local axis, mirrored wheel signs, driver expression, root motion, path parameter, action/NLA blending, frame range, constraint spaces or physics. Identify the cause from the actual project evidence.

## 3. Fix protocol
- Preserve the original project and imported asset unchanged.
- Create a clearly named versioned working copy.
- Correct only the diagnosed cause; avoid broad rig rewrites when a local pivot/driver correction is sufficient.
- Keep chassis motion, steering yaw, wheel spin and suspension travel on separate controls.
- Make wheel rotation derive from travelled distance and effective rolling radius where the animation is distance-driven.
- Keep a diagnostic test scene/action if useful, but do not leave test controls in the final user-facing rig unless intended.
- Re-run the exact failing test and all adjacent regression tests.
- Render a before/after contact sheet and save a concise diagnostic report with object names, frames, values, root cause, changed files and test outcome.

If the source project is absent, do not invent object names or a fix. Ask for the actual .blend/project or accessible folder after stating that it is required to diagnose the real cause.

## 4. Audio reality check — manuals are not sound files
A sound manual, cue sheet, event name, voice catalogue or list of 1000 planned sounds is not a playable audio library. Audit actual binary files:
- Count supported audio files by format and category.
- Check duration, sample rate, channel count, bit depth/codec and file integrity.
- Listen/audition representative files through a real playback path.
- Verify source, licence, attribution and permitted project use for imported audio.
- Distinguish original generated, recorded, licensed imported, placeholder and planned-but-missing files.
- Do not fabricate a sound count or claim that audio exists because a cue is listed in Markdown.

When actual audio is required and the runtime supports creation, generate or record original sound files in the user's production project, save them under the Manual 64 folder structure, create a manifest and audition them. Use synthesis only for sounds it can plausibly create; use permitted recordings or libraries where realism requires them. Keep generated audio separate from licensed source recordings. Never put unlicensed audio into the public Skill repository.

For game weapon-like sounds, only create fictional, non-operational sound design for fictional visual props; do not provide real weapon operation or replication guidance.

## 5. Minimum useful first audio pack
If the project needs ambience and Foley, prioritize a small, real and tested starter pack instead of claiming "1000+ sounds":
- 3–5 distinct forest/jungle ambience beds.
- 3–5 wind/mountain ambience beds.
- 3–5 shore/ocean/water ambience beds.
- 10–20 varied footsteps across requested surfaces.
- 10–20 object/material Foley clips.
- Relevant vehicle ambience and movement layers for the current scene.
Every entry must be an actual playable file with a stable ID, source/provenance, duration, format, licence/status and audition result. These are planning targets, not claims that the files already exist.

## 6. Mandatory result format
Return:
- Project and exact files inspected.
- Runtime tools/versions actually used.
- Defect reproduced: yes/no, with first failing frame/event.
- Root cause: confirmed / likely / unknown, with evidence.
- Exact files changed and preserved originals.
- Before/after tests and render/playback evidence.
- Audio files found/created/listened to, counted by category.
- Remaining blockers and statuses: PASS, PARTIAL, BLOCKED, NOT TESTED.

A task is not fixed by writing a plan. A task is fixed only when the real project is changed and the relevant test passes. If the source project is unavailable, provide the diagnosis plan but clearly mark the actual bug FIX = NOT STARTED.

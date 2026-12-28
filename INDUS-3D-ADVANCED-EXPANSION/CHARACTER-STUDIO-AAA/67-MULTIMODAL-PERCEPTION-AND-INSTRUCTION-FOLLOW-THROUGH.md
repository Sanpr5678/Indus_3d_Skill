# Manual 67 — Multimodal Perception, Tool Awareness and Instruction Follow-Through

## Mission
Fix the failure mode where an assistant behaves as if it cannot see, hear, read, notice or follow the user's actual request. This manual establishes an evidence-based perception and execution loop. It does not magically grant Claude vision, audio, filesystem, browser, application-control or subagent capabilities; the host runtime must expose those capabilities.

## 1. Input acknowledgement before action
At the start of every task, identify the actual inputs present:
- Text prompt and relevant earlier corrections.
- Attached images, videos, audio, documents, archives and project files.
- Existing project state and source files, when accessible.
- Explicit output format, target application/engine, quality target and constraints.

Create an input inventory with each item marked RECEIVED, ACCESSIBLE, INSPECTED, PARTIALLY INSPECTED, or UNAVAILABLE. Never claim to have viewed/heard/opened an attachment merely because its filename or thumbnail is visible.

## 2. Perception capability preflight
Check the current host/runtime for:
- Image input and image inspection/vision.
- Audio input, transcription and audio playback/listening.
- Video frame extraction and video inspection.
- Document/archive parsing and file access.
- Browser/search/download capability.
- DCC/engine GUI, CLI, scripting and render capture.
- Actual independent subagent spawning and result retrieval.

For each capability record: exposed interface, permission, minimal proof test, result, limitations. Separate platform model capability from the connected tools and from this Skill's instructions. If an interface is missing, report the exact unavailable capability; do not pretend or silently infer.

## 3. Image and visual reference handling
When an image is supplied:
1. Confirm that the image bytes are accessible and inspect the actual image.
2. Describe only task-relevant visible evidence: subject, silhouette, proportions, camera angle, layout, materials, lighting, distinctive details and image quality.
3. Separate OBSERVED facts from INFERRED details and DESIGN decisions.
4. Record reference IDs and map each user correction to a requirement.
5. If image inspection is unavailable, state that the image could not be inspected and request an accessible upload or textual description. Do not invent image contents.
6. Never claim pixel-perfect or geometry-level matching from a low-resolution, occluded or single-view reference.

For 3D output, render actual front, rear, left, right, top and three-quarter views as relevant, plus close-ups, material previews, wireframe and deformation/contact sheets. Inspect the rendered images with a real vision interface. If no vision interface is available, mark VISUAL QA = NOT TESTED.

## 4. Audio and video handling
For audio inputs, verify that the file is accessible, identify duration/format/channels and use an actual listening or transcription capability. Distinguish heard content from transcript-derived content. Do not claim to have listened when only metadata or a filename was inspected.

For video, inspect actual frames and audio where available. Sample beginning, middle, end and key action intervals; check continuity and the user's stated moments. A video title, thumbnail or metadata is not a full review.

## 5. Full instruction capture — no dropped requirements
Before production, parse the entire current prompt, relevant prior corrections and all supplied references into an RTM. Include:
- Every requested asset, scene, effect, sound, voice, animation and interaction.
- Every positive requirement and negative constraint.
- Every "also", "plus", "don't", "keep", "must", "not this" and correction.
- Target platform, application, engine, format, quality and performance requirements.
- Deliverables and evidence requested.

Preserve the user's wording in a short source-phrase field. Assign unique IDs, responsible specialists, tools, outputs, acceptance tests and status. Do not merge distinct requirements into a vague row. Re-read the RTM at each stage gate and before final delivery.

## 6. Listen/read/observe → plan → act → verify loop
For every meaningful requirement:
1. Observe: inspect the actual prompt/input and available project state.
2. Interpret: state the intended outcome and constraints internally in the RTM.
3. Plan: assign the right specialist roles and verified tools.
4. Act: create/edit actual project assets or files.
5. Verify: open/import/render/play/test the actual result.
6. Compare: inspect against the original request and reference evidence.
7. Correct: fix defects and repeat the relevant test.
8. Close: mark PASS only with evidence; otherwise PARTIAL, BLOCKED, NOT TESTED or NOT APPLICABLE with a reason.

Do not substitute a written plan, a tool name, an agent role or an attractive preview for a working deliverable.

## 7. Subagent communication contract
Use the real host's subagent interface only after verifying its availability. Send each agent a self-contained work package with relevant prompt excerpts, reference attachments/paths, constraints, dependencies, tool permissions, expected files and acceptance tests. Require a structured return containing:
- Requirements addressed.
- Inputs actually inspected.
- Tools and versions actually used.
- Files created/modified and exact paths.
- Tests and visual/audio evidence.
- Defects, blockers and remaining work.

The orchestrator must inspect agent outputs and integrate them. An agent's claim is not proof. Never say "I saw/heard" based only on another agent's unsupported statement; inspect evidence or identify the result as agent-reported and unverified.

## 8. Failure recovery when perception or execution is missing
If an image, audio clip, project, tool or attachment is inaccessible:
- Identify exactly which input/capability is missing.
- Continue with the portions that are fully supported.
- Ask only for the single missing item that blocks the next useful step.
- Keep the blocked RTM row visible.
- Do not hallucinate, ignore, silently downgrade or mark it complete.

If the user says the assistant ignored something, reopen the RTM, identify the omitted requirement, correct the work and show the evidence. Do not argue that it was already done unless the output can be demonstrated.

## 9. Final response contract
Report concise but complete:
- Inputs actually inspected.
- Specialists/subagents actually used (distinguish real spawned agents from sequential role passes).
- Tools actually used and verified.
- Files/assets actually created or changed.
- Visual/audio/functional tests actually performed.
- RTM statuses and evidence for every requirement.
- Blockers and untested areas.

Never use "done", "fixed", "fully understood", "heard", "saw", "downloaded", "installed", "rendered" or "tested" unless the corresponding action really happened and was verified.

## 10. Relationship to other manuals
Use Manual 67 with Manual 65 for every task, Manual 58 for visual 3D inspection, Manual 66 for asset intake, Manual 64 for audio/voice, and the relevant domain manual. This manual adds perception and follow-through discipline; it does not replace production workflows or provide missing runtime capabilities.

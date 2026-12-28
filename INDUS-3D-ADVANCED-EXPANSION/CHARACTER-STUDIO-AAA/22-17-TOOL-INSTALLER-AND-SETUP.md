# Manual 22 — 17-Tool Installer, Detection and Setup System

## Purpose

This manual adds a practical tool-availability and installation workflow to Indus 3D Studio. The goal is to make all 17 tools in the documented ecosystem usable when the user's operating system, hardware, permissions, network access and licences support them.

**Important:** a tool being listed in this Skill does not mean it is installed, licensed, running or callable by the AI. A download link is not an installation. An installation is not proof that the application can launch. A launch is not proof that the AI has a working integration or automation interface.

## The 17-tool ecosystem

The ecosystem count is 17 entries: Blender and Unreal Engine 5 as the core, plus 15 specialist entries. RealityCapture/RealityScan is one combined photogrammetry entry.

| # | Tool | Main use | Official download / product page |
|---:|---|---|---|
| 1 | Blender | Modeling, sculpting, Geometry Nodes, UVs, animation and rendering | https://www.blender.org/download/ |
| 2 | Unreal Engine 5 | Real-time scenes, lighting, materials, animation, PCG and final integration | https://www.unrealengine.com/download |
| 3 | ZBrush | High-resolution digital sculpting | https://www.maxon.net/en/zbrush |
| 4 | Autodesk 3ds Max | Modeling, visualization and asset production | https://www.autodesk.com/products/3ds-max/overview |
| 5 | Autodesk Maya | Character rigging, animation and production workflows | https://www.autodesk.com/products/maya/overview |
| 6 | Substance 3D Painter | PBR texture painting and baking | https://www.adobe.com/products/substance3d/apps/painter.html |
| 7 | Substance 3D Designer | Procedural material authoring | https://www.adobe.com/products/substance3d/apps/designer.html |
| 8 | Marvelous Designer | Garment and cloth simulation | https://www.marvelousdesigner.com/ |
| 9 | Houdini | Procedural modeling, simulation and VFX | https://www.sidefx.com/products/houdini/ |
| 10 | Marmoset Toolbag | Baking, look development and presentation | https://marmoset.co/toolbag/ |
| 11 | SpeedTree | Procedural trees and vegetation | https://store.speedtree.com/ |
| 12 | Gaea | Terrain generation | https://quadspinner.com/ |
| 13 | World Creator | Procedural terrain and landscape creation | https://www.world-creator.com/ |
| 14 | RealityCapture / RealityScan | Photogrammetry and 3D reconstruction | https://www.capturingreality.com/ |
| 15 | Cinema 4D | Motion graphics, modeling and visualization | https://www.maxon.net/en/cinema-4d |
| 16 | DaVinci Resolve | Video editing, color grading, audio and finishing | https://www.blackmagicdesign.com/products/davinciresolve |
| 17 | Nuke | Node-based compositing and finishing | https://www.foundry.com/products/nuke-family/nuke |

Official product pages may redirect or change. Re-check the publisher's current download page, system requirements, supported operating systems, licence terms and version before installation. Do not use cracked installers, unofficial mirrors or repackaged executables.

## Mandatory pre-installation audit

Before installing anything, inspect and report:

1. Operating system and exact version.
2. CPU architecture and available CPU resources.
3. GPU model, driver and supported graphics API.
4. RAM and free disk space.
5. Whether the environment is a phone, desktop, laptop, cloud VM, container or remote sandbox.
6. Whether GUI applications can launch, or whether the environment is terminal-only.
7. Whether the current user has installation permissions.
8. Network access and download restrictions.
9. Existing installed application versions and executable paths.
10. Licence/account requirements and whether the user has authorised sign-in or installation.

Use read-only checks first. Examples on Linux include `uname -a`, `cat /etc/os-release`, `lscpu`, `free -h`, `df -h`, `command -v blender`, `blender --version` and, when available, `nvidia-smi`. On Windows, use Settings > System > About, Task Manager > Performance, installed-app listings and the vendor's own system checker. Do not assume a command exists on every system.

Never infer that a cloud sandbox can run a desktop application just because it can download a file. Check GUI, GPU, drivers, storage and execution permissions.

## Installation workflow

For each missing tool:

1. Explain why that tool is relevant to the user's current task.
2. Open the official publisher link from the table above.
3. Check current supported OS, hardware, storage, version and licence requirements.
4. Select the correct installer for the detected environment.
5. Ask for confirmation before actions that install software, change system packages, use administrator privileges, accept licence terms, sign in, purchase a licence or consume paid credits.
6. Prefer the publisher's official installer or documented package repository. Use a package manager only when the publisher supports that method and the package source is trusted.
7. Do not run opaque remote shell scripts, pipe unreviewed downloads into a shell, disable security controls, or enter credentials into scripts.
8. Install one application at a time and preserve existing versions/projects.
9. Verify the installed version and launchability using the vendor-supported method.
10. Test the specific capability needed for the task (for example, Blender background render, UE project launch, Painter texture export or Houdini batch execution).
11. Record status, version, path, verification result and any remaining blocker.

Do not claim installation success until the verification step passes. If installation cannot be performed in the current environment, provide the official link and exact compatible manual steps instead.

## Tool status report

Maintain a truthful status table for every session:

| Status | Meaning |
|---|---|
| Installed + verified | Application exists and a launch/version test passed |
| Installed, not verified | Found on disk but could not be launched or tested |
| Available through remote service | User has a working authorised remote/cloud session |
| Not installed | No usable installation found |
| Unsupported here | OS, hardware, GUI, driver or environment prevents use |
| Licence/account required | Publisher access or licence is still needed |
| User action required | Sign-in, approval, download or confirmation is pending |

Also distinguish application availability from AI control. For each tool, report whether the assistant can: (a) launch it, (b) read/write project files, (c) control it through scripting/API/CLI, and (d) visually inspect its output. Never mark all four capabilities available merely because the application is installed.

## Compatibility and fallback rules

- Blender is the default authoring fallback when it is installed and usable.
- Unreal Engine 5 is an additional real-time environment and integration tool; it is not a replacement for Blender.
- On terminal-only Linux or container environments, do not attempt to install GUI-first commercial tools unless their publisher explicitly supports that environment.
- Some tools are Windows/macOS-first, require a graphical installer, account sign-in, GPU drivers or a commercial licence. Check current official requirements rather than guessing.
- Use free/community/learning editions only when the user is eligible and the edition's terms fit the project. Explain any feature or usage limits.
- If a specialist tool is unavailable, use a practical Blender or UE5-native alternative and label the difference honestly.
- Never promise that all 17 applications can run simultaneously. Hardware, licence, OS and workflow constraints may require selective installation.
- Do not modify or delete the user's existing projects, source files, assets, settings or installed application versions without explicit permission.

## Task-based installation priority

Do not install all 17 tools for every request. Select the smallest useful set:

- Japanese garden / natural environment: Blender, UE5; optionally SpeedTree, Houdini, Gaea or World Creator.
- Character sculpt and game asset: Blender; optionally ZBrush, Maya, Substance Painter and Marmoset Toolbag.
- Clothing: Blender; optionally Marvelous Designer and Substance Painter.
- Procedural VFX: Blender or UE5; optionally Houdini and Nuke.
- Terrain: Blender or UE5; optionally Gaea and World Creator.
- Photogrammetry: RealityCapture/RealityScan plus Blender for cleanup.
- Motion graphics / video finishing: Cinema 4D and/or DaVinci Resolve; Nuke when node-based compositing is required.
- 3ds Max is an optional modeling/visualization path where the user's pipeline requires it; do not install it merely to increase the tool count.

## Japanese garden example

For a high-quality Japanese garden, first verify Blender and decide whether UE5 is available for real-time presentation. Build the scene in Blender if that is the working environment. Install or request SpeedTree only if species-level procedural vegetation is needed and the OS/licence support it; use Houdini only when procedural growth or simulation complexity justifies it; use Gaea or World Creator only when dedicated terrain authoring is useful. Do not claim these tools were used if the scene was created entirely in Blender.

The final garden quality checklist must include species-aware tree silhouettes, trunk taper, root flares, branch hierarchy, distinct Sakura/maple/bamboo forms, layered foliage, bark and leaf PBR response, moss and stone detail, physically plausible water, composition, soft shadow quality, controlled warm lighting and a rendered review. A tool list cannot substitute for actual scene quality.

## Completion report template

At the end of setup, report:
- Environment detected:
- Tools already installed:
- Tools newly installed:
- Tools verified:
- Tools unavailable / unsupported:
- Official links provided:
- Permissions or licences still needed:
- AI automation interfaces tested:
- Recommended tools for the current task:
- Files or settings changed (exact list):

Never say “all 17 tools installed” unless all 17 are genuinely installed and individually verified in the current environment.

## 12. Installation execution and environment boundary

A user request to install a missing tool starts an installation assessment; it does not authorize guessing the target computer or claiming a remote install.

1. Identify the exact target: the user's local Windows/macOS/Linux computer, a cloud VM/container, or a remote desktop controlled by the assistant.
2. Inspect the target OS, architecture, CPU/GPU, RAM, free storage, GUI capability, permissions, network and existing tool versions.
3. Check the official product link and current vendor system requirements for that exact target.
4. Produce a per-tool result: ALREADY INSTALLED, INSTALLABLE HERE, MANUAL INSTALL REQUIRED, LICENCE/ACCOUNT REQUIRED, UNSUPPORTED or NOT NEEDED.
5. For an installable tool, request explicit confirmation before downloading/installing, changing packages, using administrator privileges, accepting licence terms, signing in or consuming paid credits.
6. Install only from the official vendor source or its documented trusted package repository. Preserve existing versions and projects.
7. Verify version, launch and the required task-specific capability. Record exact evidence and path.
8. If the assistant cannot access the target machine, do not imply it installed anything there. Provide the official link and target-specific steps, or ask the user to connect the intended environment.

**Local-device boundary:** editing this Skill repository does not install software on the user's phone or computer, and it does not install software inside Claude's separate runtime. Installation must happen on the actual target environment. Never report an install as successful based only on a download link or manual instructions.

**No bulk-install assumption:** do not install all 17 tools by default. Prioritize the current task. For character animation, start by verifying Blender and UE5; specialist tools such as Maya or ZBrush are optional when the job requires their specific capabilities. Rigify is a Blender add-on/extension, not an eighteenth application; verify that it is enabled and available in the installed Blender version.



## Lightweight and task-specific tools — verify before recommending

The 17-tool ecosystem is not the complete runtime inventory. For lightweight, open or command-line tasks, also detect these candidates rather than assuming Blender is the only usable application:

| Tool | Best-fit tasks | Detection / practical check |
|---|---|---|
| Godot | Interactive real-time scenes, vehicle prototype, game playback and simple cinematic sequences | Detect `godot` / `godot4`; check version, renderer, GUI availability and a minimal project launch |
| FreeCAD | Mechanical/CAD parts, dimensions, assemblies and technical exports | Detect `FreeCAD` / `freecad`; verify GUI or supported Python console and export |
| OpenSCAD | Parametric mechanical parts and repeatable geometry | Detect `openscad`; test a tiny command-line render/export |
| GIMP | Raster texture editing, masks and image cleanup | Detect `gimp`; verify launch and supported batch/plugin path |
| ImageMagick | Image conversion, resizing, contact sheets and batch processing | Detect `magick` or `convert`; run a harmless version and sample conversion |
| Three.js | Browser-based interactive 3D previews and lightweight web scenes | Detect Node.js, then separately resolve the `three` package; Node alone is not Three.js |
| FFmpeg | Video assembly, encoding, audio sync and frame-sequence finishing | Detect `ffmpeg`; verify codecs needed by the requested export |
| Python | Automation, asset processing and pipeline scripts | Detect Python version and required modules separately |

These are optional candidates, not mandatory installs. For each task, choose only tools whose contribution is real and whose runtime requirements fit the target machine.

### Constrained-runtime decision gate

When the environment reports low resources (for example, around 1 CPU core and 3 GB RAM), do not immediately conclude that every non-Blender tool is impossible, and do not blindly install everything.

1. Capture exact OS, architecture, CPU, available RAM, free disk, GPU/driver, GUI/headless state and permissions.
2. Run `python tools/toolchain_audit.py --json`; include its expanded Godot, FreeCAD, OpenSCAD, GIMP, ImageMagick, Node/Three.js, Python and FFmpeg results.
3. Check the official current requirements for each relevant candidate and compare against actual free resources, not total advertised machine specs alone.
4. Prioritize a small reversible proof-of-capability test. Examples: OpenSCAD command-line export; FFmpeg one-second encode; ImageMagick sample resize; Three.js package resolution and minimal local page; Godot minimal project launch; FreeCAD minimal document/export; GIMP launch or batch test.
5. Do not install a GUI-heavy tool in a headless container just because its package exists. Prefer CLI/headless mode only where officially supported.
6. Ask before package installation, system changes, administrator privileges or large downloads. Install one candidate at a time from official sources/trusted documented repositories.
7. Re-run the audit and the exact capability test after installation. Record versions, paths, test command, exit status and output artifact.
8. If the current runtime cannot access its package manager, network or target filesystem, mark the tool `NOT INSTALLABLE FROM THIS SESSION`; do not imply the separate Claude runtime or user's device was changed.

### Racing-film example

For a car trailer on a small CPU-only runtime, first verify Blender background rendering, FFmpeg encoding, ImageMagick image processing and Python automation. Evaluate Godot only if a real-time driving sequence or interactive playback adds value and a minimal project test passes. Three.js is suitable for a browser-based interactive preview, not a substitute for a rendered MP4 by itself. FreeCAD/OpenSCAD are only useful if the car needs dimensioned mechanical parts. GIMP is optional for texture touch-ups. Do not install unrelated tools merely to increase the tool count.

#!/usr/bin/env python3
"""Read-only inventory of locally discoverable 3D, art, audio and pipeline tools.

This script does not install, launch, modify or license software. It reports executable
presence and best-effort version strings; the caller must separately verify GUI/API
controllability and connected remote integrations.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import platform
import shutil
import subprocess
from datetime import datetime, timezone

TOOLS = {
    "Blender": ["blender"],
    "Godot": ["godot", "godot4"],
    "FreeCAD": ["FreeCAD", "freecad"],
    "OpenSCAD": ["openscad"],
    "GIMP": ["gimp"],
    "ImageMagick": ["magick", "convert"],
    "Three.js runtime (Node.js)": ["node"],
    "Unreal Engine": ["UnrealEditor", "UnrealEditor-Cmd", "UE5Editor"],
    "Houdini": ["houdini", "hython"],
    "Autodesk Maya": ["maya"],
    "Autodesk 3ds Max": ["3dsmax"],
    "ZBrush": ["ZBrush", "zbrush"],
    "Substance 3D Painter": ["Adobe Substance 3D Painter", "substance3d-painter"],
    "Substance 3D Designer": ["Adobe Substance 3D Designer", "substance3d-designer"],
    "SpeedTree": ["SpeedTree Modeler", "speedtree"],
    "Gaea": ["Gaea"],
    "World Creator": ["WorldCreator", "World Creator"],
    "Marvelous Designer": ["MarvelousDesigner", "Marvelous Designer"],
    "RizomUV": ["RizomUV"],
    "Marmoset Toolbag": ["Marmoset Toolbag", "toolbag"],
    "QGIS": ["qgis"],
    "RealityCapture": ["RealityCapture", "RealityScan"],
    "Nuke": ["Nuke", "nuke"],
    "DaVinci Resolve": ["resolve"],
    "Krita": ["krita"],
    "FFmpeg": ["ffmpeg"],
    "Audacity": ["audacity"],
    "Reaper": ["reaper"],
    "Git": ["git"],
    "Python": ["python3", "python"],
}

PY_MODULES = {
    "Blender Python API (bpy)": "bpy",
    "Unreal Python API": "unreal",
    "Houdini Python API": "hou",
    "OpenImageIO": "OpenImageIO",
    "OpenColorIO": "PyOpenColorIO",
    "Pillow": "PIL",
    "NumPy": "numpy",
    "Three.js (Node package)": "three",
}

def version_for(path: str) -> str | None:
    for flag in ("--version", "-version", "-v"):
        try:
            p = subprocess.run(
                [path, flag], capture_output=True, text=True,
                timeout=2, check=False
            )
            output = (p.stdout or p.stderr).strip().splitlines()
            if output:
                return output[0][:240]
        except (OSError, subprocess.TimeoutExpired):
            continue
    return None

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()

    applications = []
    for label, candidates in TOOLS.items():
        found = []
        for candidate in candidates:
            path = shutil.which(candidate)
            if path:
                found.append({"command": candidate, "path": path, "version": version_for(path)})
        applications.append({
            "name": label,
            "status": "CLI_DETECTED" if found else "NOT_DETECTED",
            "cli_controllability": "NOT_TESTED",
            "executables": found,
        })

    modules = []
    for label, module in PY_MODULES.items():
        try:
            present = importlib.util.find_spec(module) is not None
        except (ImportError, ValueError):
            present = False
        modules.append({"name": label, "module": module, "status": "DETECTED" if present else "NOT_DETECTED"})

    report = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "platform": platform.platform(),
        "python": platform.python_version(),\n        "cpu_count": os.cpu_count(),\n        "memory_total": memory,\n        "working_directory_disk": disk,\n        "three_js_package_path": three_package,
        "working_directory": os.getcwd(),
        "applications": applications,
        "python_modules": modules,
        "limitations": [
            "A missing CLI does not prove a GUI application is absent.",
            "Detection does not prove the assistant can control an application.",
            "Remote connectors, MCP tools and native agent capabilities must be inspected separately.",
            "No software was installed, launched for production, modified or licensed by this audit.",\n            "Node.js detection does not prove the Three.js package is installed; see three_js_package_path.",
        ],
    }
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Platform: {report['platform']}")
        for item in applications:
            if item["executables"]:
                for exe in item["executables"]:
                    print(f"[CLI DETECTED] {item['name']}: {exe['path']} | {exe['version'] or 'version unknown'}")
            else:
                print(f"[NOT DETECTED] {item['name']}")
        print("\nPython modules:")
        for item in modules:
            print(f"[{item['status']}] {item['name']}")
        print("\nNote: detection is not proof of controllability or actual use.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

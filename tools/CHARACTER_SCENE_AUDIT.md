# Indus Character Scene Audit

Read-only Blender Python audit for scene structure.

## Run

```bash
blender --background path/to/project.blend --python tools/character_scene_audit.py
```

Write the JSON report to a custom path:

```bash
blender --background path/to/project.blend --python tools/character_scene_audit.py -- /path/to/report.json
```

The audit reports mesh counts, UV layers, materials, vertex groups, weighted vertices, armatures, bone counts, non-manifold edges and loose geometry. It does not modify the scene.

A clear report is not proof of anatomical realism, good deformation, animation quality, visual quality or Unreal Engine compatibility. Review the project and renders independently.

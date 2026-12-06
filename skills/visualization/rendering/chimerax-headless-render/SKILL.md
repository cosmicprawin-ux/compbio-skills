---
name: chimerax-headless-render
description: "Render a molecular structure with ChimeraX offscreen and diagnose rendering context failures using a checked PNG output."
---

# Render a molecular structure with ChimeraX CLI

1. Verify the input, selected structure and target image size. Use a CXC script to load the structure, set the representation and camera, and save to a fresh PNG path.
2. Check the installed ChimeraX version and its documented offscreen options. The [native command-line manual](https://www.cgl.ucsf.edu/chimerax/docs/user/options.html) documents `--offscreen` as Linux-only software rendering through its included OSMesa library. `--nogui` disables the interface and by itself does not select an offscreen rendering backend.
   The measured macOS profile used the installed application with isolated preferences and a test-local OSMesa backend. Record the actual backend and its path.
3. Read the save log. A successful structure load only verifies parsing. Confirm that saving succeeded, decode the PNG and check its dimensions and nonblank foreground. Preserve a failed offscreen attempt with its diagnostic.

## Applicable decision details

Choose a version/backend profile for the actual operating system; the macOS ChimeraX 1.9/test-local OSMesa 24.3.4 result is not a portable installation recipe or a Linux-cluster capability. Preserve the stock failed OpenGL/save attempt alongside the working adapter evidence.

Validate source/script selections and inspect intended image content as well as decode/dimensions/foreground; successful parsing or a nonblank PNG alone is not semantic scene verification.

Select and verify an actual supported operating-system/backend build. Check source molecule/model/component selection, camera, exported geometry and intended image content at its actual size. A render/decode success does not establish a portable installation or another platform's capability.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/chimerax-headless-render.md)

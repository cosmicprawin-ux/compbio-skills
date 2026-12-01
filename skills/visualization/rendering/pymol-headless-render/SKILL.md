---
name: pymol-headless-render
description: "Render a local molecular structure to a checked PNG with open-source PyMOL in command-line mode."
---

# Render a molecular structure with PyMOL CLI

1. Verify the structure, model and intended atom selections before visualization. Use a reproducible PML script and pin the camera when renders will be compared.
2. Run the tested open-source PyMOL executable in command-line mode with the script and a fresh output path. The archived profile used -c for command-line-only mode, -k to skip pymolrc/plugins and -q to suppress the startup message, plus PyMOL ray rendering for PNG output. Declare the selected coordinate state: orient defaults to all states, whereas state=-1 uses the current state.
3. Check process status and the log, decode the PNG, and verify exact dimensions and visible foreground for the expected selection. Save the input digest, script, version and image.

## Applicable decision details

Select an actually compatible version/backend for the operating system. Verify chain/model/component selections and camera against source coordinates and inspect intended image content. Process success, decodable/nonblank pixels and dimensions are separate engineering checks, not semantic molecular-content proof or cross-platform qualification.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pymol-headless-render.md)

---
name: vmd-headless-render
description: "Export a verified protein C-alpha selection in VMD text mode and render that selection to PNG with standalone Tachyon."
---

# Headless VMD coordinate export and Tachyon rendering

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Record the structure, model, chain, and atom selection. Use a new output directory. Run VMD with DISPLAY unset and use text mode to export the selected chain, residue, and coordinates to TSV. Compare the exported identities and coordinates with the input PDB before rendering.
2. Preserve the exported order and explicit residue/chain mapping before constructing a trace. Reject an unsupported gap or break; consecutive rows are not automatically peptide neighbors. VMD text-mode coordinate export and a custom standalone Tachyon scene are separate operations.
3. For the crambin Cα trace, draw one sphere per selected atom and one cylinder per consecutive Cα pair. Check consecutive distances and preserve the input-order check. A different illustrative case may require chain, missing-residue, or insertion-aware breaks.
4. For the documented context, send the constructed scene to standalone Tachyon with one CPU renderer thread; for another supported profile record its actual renderer/thread configuration. Decode the output, save PNG, and verify dimensions, a visible foreground, and rejection of a blank image. Keep the module log, inputs, scene, render log, and PNG.

## Additional decision checks

- For renderer/platform portability, read [public source metadata](../../../../citations/by-skill/vmd-headless-render.md). Select a renderer profile for the actual operating system, graphics backend and version.

These checks preserve the original native/evidence scope.

For a separately installed compatible VMD build, bind molecule/model/chain/atom selection and rendering settings to the source. Reopen selected coordinate identities before rendering, select a supported renderer and inspect the actual image content at its intended size. A successful process, file signature or nonblank image is not semantic content or scientific validation; no Tcl/renderer helper or prior image is bundled.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/vmd-headless-render.md)

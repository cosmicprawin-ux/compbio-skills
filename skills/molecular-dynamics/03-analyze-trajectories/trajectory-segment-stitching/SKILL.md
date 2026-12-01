---
name: trajectory-segment-stitching
description: "Verify and concatenate continuation trajectory segments while preserving atom order, physical timestamps and periodic cells and refusing conflicting overlaps or undocumented gaps."
---

# Stitch trajectory segments across a restart

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Bind each segment to its producing run, topology and atom order. Check that the segments follow the same physical realization and imaging convention. Confirm the recorded time unit and frame interval against the run log. Audit engine step counters separately when downstream analysis uses them. Identify a reset clock from restart provenance before applying any offset.
2. Inventory frame times and cells for each segment in order. When a time appears in multiple files, compare coordinates in a common image convention and compare cell dimensions and angles. Use tolerances derived from source storage precision. Keep one copy of a verified overlap. Flag incompatible overlaps and gaps before concatenation.
3. Write to a new trajectory. GROMACS trjcat normally retains the later frame for a duplicate timestamp. It cannot resolve whether that duplicate is scientifically valid. Preserve required velocities and forces by choosing a format that carries them.
4. Reopen the output with the matching topology. Verify order, times, cell metadata, and the coordinates around each join against the selected originals. Report differences at the precision of the readback representation. Keep segment bounds and evidence for any dropped frame.

## Execution and evidence

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-segment-stitching.md)

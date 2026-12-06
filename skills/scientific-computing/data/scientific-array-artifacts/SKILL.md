---
name: scientific-array-artifacts
description: "Use for PLM/structural numeric arrays, residue axes and safe serialization readback."
---

## Numeric array procedure

Accept numeric NPY/NPZ with allow_pickle=False. Reject object arrays and unexpected executable payloads. Bind model/checkpoint identity, sequence, layer, pooling, special-token policy, masks and ordered residue keys. Check numeric dtype, dimensions, finite values and residue-axis correspondence. If using a contiguous one-based axis, declare it; author numbering/insertion codes require a separate explicit key map.

Save metadata in JSON or non-object arrays, reopen the export and compare schema, content and axes. Equal width or row count alone does not establish identity. Executable model/checkpoint loading has a separate trusted-artifact policy.

## Release-sensitive applicability review (2026-11-29)

When porting a NumPy 1.x profile to2.x, check compiled-extension ABI compatibility separately from successful Python package discovery. An ABI import error is an environment failure, not evidence that the scientific input is invalid.

NumPy 2 also changes scalar/type-promotion and copy=False behavior; declare intended dtypes and compare representative numerical outputs and serialized artifacts before reusing old tolerances or feature caches. Retain the validated1.x environment for its original profile when appropriate; do not repair a shared environment by an incidental upgrade.

Sources: [official source 1](https://numpy.org/doc/2.0/numpy_2_0_migration_guide.html) · [official source 2](https://api.github.com/repos/numpy/numpy/releases/tags/v2.0.0)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/scientific-array-artifacts.md)

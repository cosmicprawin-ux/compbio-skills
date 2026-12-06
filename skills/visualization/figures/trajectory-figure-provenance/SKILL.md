---
name: trajectory-figure-provenance
description: "Plot verified trajectory observables with explicit time origin, fit and atom selection, and archival figure exports."
---

# Build a reproducible trajectory figure

1. Read the producing trajectory-analysis report with the numerical table. Confirm time origin, units, frame order, selection, fit and reference. Keep fitted and unfitted series explicit.
2. Preserve the original table and the plotted subset. Use axis labels that match the recorded timing and units. Draw uncertainty bands only when the underlying uncertainty is supported by the analysis.
3. Export editable vector text and a PNG preview, and verify the expected labels, source rows, axis values and legibility at the intended size.

## Applicable decision details

Keep plotted source rows, time origin, atom/frame selection, fit/reference and any filtering recoverable from editable code and receipts. The tutorial's 0–4.5 ps axis is relative to its first saved frame, not an inferred absolute simulation start. Validate numerical/semantic content and legibility beyond image dimensions.

For suitable publication Matplotlib plots use the user's figures4papers preference and preserve editable plotting code plus vector and PNG outputs; molecular rendering retains its own renderer provenance. If comparing selected model/sample series, record their different native confidence/centrality or selection semantics instead of treating them as equivalent independent samples.

Bind plotted values, transformations, reference frame, units and source artifacts to editable figure output. Image/export success cannot establish sampling uncertainty or scientific adequacy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-figure-provenance.md)

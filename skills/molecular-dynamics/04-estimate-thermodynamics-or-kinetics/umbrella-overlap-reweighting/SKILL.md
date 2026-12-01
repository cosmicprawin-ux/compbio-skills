---
name: umbrella-overlap-reweighting
description: "Check umbrella input provenance, window overlap and PMF diagnostics before reporting a reconstructed free-energy profile."
---

# Audit umbrella overlap and profile reconstruction

1. Bind each window to its collective-variable definition, units, center, force constant, temperature, sampling range and source trajectory. Confirm the bias convention and equilibration or decorrelation treatment before constructing histograms.
2. Use common bins and check the connectivity of neighboring windows and sampled regions before trusting a reconstructed PMF. Keep poor overlap, effective sample size and relative zero decisions visible alongside the profile.
3. Confirm estimator behavior on a known profile and evaluate binning and per-window or per-replica uncertainty for actual MD. Report which coordinate interval the available samples support.

The official pyrimidine tutorial supplied 24 completed 5 ns GROMACS pull-coordinate traces. The maximum difference on common supported bins was 0.293 kJ/mol after aligning the far-distance zero. The lowest adjacent histogram overlap was 2.28%. Preserve this coverage and time-window sensitivity alongside the profile.

## Diagnose a weak adjacent pair

Start with the same physical coordinate range and a fixed set of shared bin edges. Compare the sum of the smaller normalized bin mass across disjoint time blocks, and repeat at plausible bin resolutions. Record the pair's centers, widths, sample counts and overlap with the binning and time range. A coarse grid can merge distinct tails. If the weakest bridge persists, localize the unsupported interval and use that diagnosis to assess where an intermediate center or additional sampling would help. Finite overlap and similar blocks do not establish independent sampling or PMF convergence.

For the archived pyrimidine run, windows 06 and 07 were centered at 0.638 and 0.736 nm, with coordinate SDs near 0.022 nm. They shared 2.25–2.37% across both disjoint blocks at 120 or 240 bins. At 60 bins shared mass appeared higher at 6.54–6.66%. Use the documented resolution when quoting overlap.

24 archived pyrimidine5ns windows, regenerated analysis TPR/native WHAM and block/bin sensitivity; not new sampling or proven global PMF convergence.

## Version and method applicability through 2026-11-29

If choosing a PyMBAR route, [v4 separates](https://pymbar.readthedocs.io/en/4.0.0/moving_from_pymbar3.html) MBAR sample weights from FES estimation. Record the histogram/kernel/spline representation and coordinate measure, bins/support and zero convention as well as the estimator version. Finite MBAR weights are not an independently converged continuous PMF. Keep the archived native WHAM profile, its time-discard and bin-sensitivity results, as the originally qualified method.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/umbrella-overlap-reweighting.md)

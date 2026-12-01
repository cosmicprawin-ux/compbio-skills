---
name: milestoning-kinetic-inference
description: "Assess SEEKR2 milestoning models, transition statistics, first-passage estimates and MD/BD coupling before interpreting binding kinetics."
---

Use for SEEKR2/MMVT or related milestoning results. Require model version, milestone surfaces/anchors, collective-variable units, atom selections, boundaries, physical timestep, initial ensembles, transition/collision counts and incubation/exposure times, plus Brownian-dynamics boundary conditions when association is estimated.

Identify the actual milestoning formulation first. Classical first-hitting trajectories, MMVT reflected-cell collision statistics, and an MSM transition matrix use different estimators. Do not transplant a generic count normalization into native MMVT analysis. The supplied renewal-chain example is a mathematical control, not a SEEKR2 implementation.

Inspect each anchor for physical preparation, local equilibration and representative boundary-hitting configurations. Check missing anchors, disconnected routes, recrossings, restart duplicates, exposure units and sparse transitions. Preserve zero/unobserved transitions; pseudocounts must not create unsupported kinetic pathways. Verify MD/BD interface assumptions, solvent/flexibility treatment, encounter geometry and concentration/standard-state conversions.

Use the native formulation to estimate kinetics and uncertainty, then inspect anchor-level counts, times, bottlenecks, block convergence and independent repeats. Large counts do not ensure adequate sampling of hidden slow degrees of freedom or correct first-hitting distributions. Compare alternate milestone placements/CVs or initialization when these assumptions are uncertain. Report uncertainty from both local statistics and coupled regions; do not interpret a nominal rate with a disconnected network as identified.

A renewal-chain sanity check uses t_i=tau_i+sum_j K_ij t_j with the target absorbing, provided those are the correct embedded transition probabilities and mean incubation times. Restrict to states that reach the target; a singular transient solve flags nonidentifiability. A continuous-time generator needs rates/exposures and a different normalization.

Return the formulation, anchor/interface audit, native estimator outputs with time/concentration units, convergence/error evidence, pathway sensitivity and experimental construct/condition match. k_off, k_on, MFPT and residence time need explicit state definitions; an algorithmic toy result is not a measured molecular rate.

Read [public source metadata](../../../../citations/by-skill/milestoning-kinetic-inference.md) for the exact local passages and limits.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/milestoning-kinetic-inference.md)

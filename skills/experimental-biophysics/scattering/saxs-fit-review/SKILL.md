---
name: saxs-fit-review
description: "Audit a SAXS curve and model fit with matched grids/errors, sample-quality and ambiguity checks; distinguish supplied-fit review from structural inference."
---

# Review SAXS evidence and a supplied fit

Identify the sample, composition, curve, model and fit program/version. State whether the task is auditing a supplied fit, evaluating raw scattering quality or performing a new model/ensemble optimization; evidence for one does not establish the others.

## Match the numerical evidence

Record concentration, buffer, q definition/units, q range, intensity/error changes, scale/background treatment and adjustable parameters. Require finite increasing q, finite intensities and positive finite uncertainties. Map fit points unambiguously to the experimental grid using a tolerance justified by output precision. Compare both observed intensities and uncertainties before asserting that a deposited fit used the original data; record all omitted points and the fitted q range.

Compute standardized residuals on the fit's declared uncertainties and inspect them versus q. State the statistic and denominator: a mean of squared standardized residuals is not automatically reduced chi-squared with known degrees of freedom. A longest sign run is descriptive; it is not a CorMap P-value without the specified statistical method and correction.

Compare models only with matched experimental arrays, q window, error model and allowed nuisance parameters. Inflating uncertainties lowers a weighted discrepancy without improving the structural model. Changed hydration/excluded-volume/background parameters or software versions can alter fit values. Do not rank unrelated fits from their header chi-squared alone.

## Gate structural interpretation

Consult [the 2017 guidelines decisions](../../../../references/guide-3a282ec6e63acb30.md) for exact source scope.

- Ask for sample purity/monodispersity or a stated mixture model, dilute-solution/concentration-dependence evidence, matched solvent subtraction and particle-mass/composition checks. Absence of this information limits interpretation; fitting a curve cannot establish sample quality by itself.
- Guinier linearity is necessary but insufficient evidence for a suitable monodisperse sample. The useful qRg range depends on shape and scattering-density assumptions. Do not turn the sphere example into a universal 1.3 cutoff. Preserve excluded low-q points and the justification; truncation may leave contamination effects.
- Evaluate P(r) stability across justified dmax and q-range choices. Do not choose dmax merely to agree with a known structure or a desired Guinier Rg.
- Report model ambiguity and variability across adequately explored, similarly scoring alternatives. A one-dimensional curve may support multiple 3D structures; a good global residual statistic does not determine atomic linker positions, interfaces or a unique conformation.
- For flexible/mixture systems, distinguish a population-weighted scattering profile from a single rigid model. Added ensemble freedom increases overfitting risk; complementary information and sampling/ambiguity checks matter. Representative structures can be qualitative illustrations.
- State hydration/contrast treatment and imposed symmetry. Compare relevant unconstrained alternatives before treating a symmetry assumption as data-supported.

Return the matched-array audit, residual summary, parameter/data comparability decision, available sample QC and an interpretation limit. Existing lysozyme fit reviews are artifact checks on two different fit tables, not a new refinement, sample-quality validation or preferred atomic model.

Use [public source metadata](../../../../citations/by-skill/saxs-fit-review.md) and the separate execution guide for exact historical data and runtime context.

## Applying the evidence to the requested task

A supplied-fit residual or grid audit remains reportable when sample-quality metadata are missing. Carry those unknowns into the structural interpretation rather than withholding the numerical audit.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/saxs-fit-review.md)

<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Optional probability calibration

Do not require calibration merely to evaluate a frozen classifier, score ranking or report uncalibrated probabilities. State whether calibration is requested, fitted or claimed; a valid discrimination-only evaluation can omit it.

An eligible held-out calibration split is one route. Respect the same task-specific independent units in these folds; ordinary row-wise CV does not resolve related-sample leakage. Ensure necessary classes occur in each fit/calibration fold; source docs explain failure when they do not.

Keep final assessment observations outside every fitting or selection step that affects their evaluated predictions. A prespecified final test cannot be recycled into calibration; nested outer assessment can protect evaluated predictions without requiring an additional universal named calibration dataset. Record fold membership, fit provenance, calibrator inputs, ensemble/refit behavior and final-assessment role. Cross-fitting without evidence that predictions were out of fold is an unverified claim.

Consult the official scikit-learn calibration guide for classifier/calibrator sample separation and the actual CalibratedClassifierCV alternatives of the selected version. Explicitly compare disjoint task/independent-unit sets and preserve unresolved provenance; a bookkeeping check is not probability calibration or biological validation.

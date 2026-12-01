<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located paper decisions

These authored decision rules interpret the cited methods; they do not reproduce source text or establish biological performance.

## MD-K01

[Markov state models of biomolecular conformational dynamics](../citations/by-skill/markov-state-kinetic-validation.md) · DOI 10.1016/j.sbi.2014.04.002

- Trigger: Choose many states, RMSD clustering or a slow basis
- Action: Balance finite-data statistical error against state/basis approximation error; inspect kinetic relevance and compare feature/state/lag choices rather than maximizing metastable lifetimes alone.
- Assumptions: Time-ordered physical trajectories and a defined target observable.
- Limits: More states do not monotonically improve finite-data kinetics; neglected slow solvent coordinates can matter.

## MD-K02

[Markov state models of biomolecular conformational dynamics](../citations/by-skill/markov-state-kinetic-validation.md) · DOI 10.1016/j.sbi.2014.04.002

- Trigger: Report an MSM rate, equilibrium population or experimental relaxation assignment
- Action: Report connected-set coverage and estimator assumptions, uncertainty over matrices, and an observable-specific forward model when comparing kinetic experiments.
- Assumptions: Transition support, lag definition and equilibrium/detailed-balance assumptions justified.
- Limits: Paper does not validate an installed deeptime release or universal lag; a measured experimental relaxation need not reveal every simulated mode.

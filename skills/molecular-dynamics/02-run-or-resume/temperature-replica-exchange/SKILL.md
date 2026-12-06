---
name: temperature-replica-exchange
description: "Same-Hamiltonian NVT temperature replica exchange, MPI launch checks, walker demultiplexing and coordinated checkpoint continuation."
---

# Temperature Replica Exchange

## Intake and native launch

1. Scope: identical-Hamiltonian temperature exchange in NVT. Require identical topology/atom order, force field, composition, box, integrator and constraints. Declare only temperature/velocity-seed differences. Independent replicas, REST2/HREX/lambda exchange and NPT require different analysis.
2. Tested ladder: 300/302/304/306 K, 17,254-atom 1PGA, dt 0.001 ps, v-rescale NVT, 200 steps then 400 total. This narrow short ladder exercises execution; it is not an optimized production ladder.
3. Use a version-compatible multi-replica executable; keep replica directory order, exchange interval and seed explicit. The historical MPI/resource launch recipe remains in the source profile.
4. Prepare each TPR with its own ref-t/gen-temp and velocity seed. Check effective MDPs and matching invariants, not merely atom count. Native preprocessing must succeed without blanket maxwarn.

## Coordinated continuation

Snapshot every first-part checkpoint and output. Extend run length in all TPRs and resume all matching md.cpt files together with unchanged directory order, ladder and interval. Require the same checkpoint clock in every replica.

The appended log has 19 exchange events from steps 20 to 380; no exchange occurs at the final integration endpoint. Second-part exchange statistics cover that part, so do not mistake them for the full experiment.

## Walker and acceptance audit

Run the installed demux.pl on complete appended replica-0 logs, writing output into a new directory. replica_index.xvg maps temperature slots to walkers; replica_temp.xvg is the inverse map. A temperature directory is not a continuously followed physical walker.

A separately chosen implementation independently replays accepted swaps and checks the recorded exchange interval, chronological steps, permutations and inverse maps. The historical fixture used 20 steps between attempts. Read the actual -replex setting rather than treating 20 as an engine default. For the conventional neighboring-temperature GROMACS protocol, odd/even adjacent pair sets alternate between attempts.

For this same-Hamiltonian NVT case:
    beta=1/(R*T)
    delta=(beta_a-beta_b)*(U_b-U_a)
    acceptance=min(1,exp(-delta))
R=0.008314462618 kJ/mol/K. This sign convention is equivalent to exp[(beta_a-beta_b)*(U_a-U_b)]. Use potential energies and beta in reciprocal matching molar energy units. Avoid post-swap-frame/pre-swap-energy mismatches. [Native REMD acceptance and velocity scaling](https://manual.gromacs.org/documentation/2025.1/reference-manual/algorithms/replica-exchange.html) defines this scientific contract.

Preserve native velocity rescaling rather than applying manual swaps.

Report all final clocks, neighbor attempts/acceptances and walker-map consistency. Accepted exchanges alone do not prove round trips, mixing, independent effective samples or convergence. Reject duplicated/nonpositive temperatures, wrong intervals, nonpermutations and noninverse maps. Production requires equilibrated energy-overlap, replica/walker diagnostics and observables with uncertainty.

## Decisions carried into this core

Keep the full exchange protocol and state/temperature identity with analysis. The historical 19 accepted-event opportunities and walker-map replay test execution/identity only. Inspect actual replica travel, round trips, energy-overlap and observable-specific uncertainty before interpreting a free-energy landscape; temperature-slot output is not a physical walker trajectory.

Same-Hamiltonian four-temperature NVT 200→400-step native mechanics, maps and energy deltas; no optimized ladder/mixing/effective-sample claim.

## Version and method applicability through 2026-11-29

[OpenMM 8.6](https://github.com/openmm/openmm/releases/tag/8.6.0) adds upstream ReplicaExchangeSampler and ExpandedEnsembleSampler as optional implementations, distinct from openmmtools. They do not extend this illustrative case into Hamiltonian/pressure exchange or validate new checkpoint formats.

If selecting openmmtools, pin its minimizer: [0.27.0](https://github.com/choderalab/openmmtools/releases/tag/0.27.0) replaces MultiStateSampler FIRE with LocalEnergyMinimizer, and 0.27.1 fixes context-cache use during replica minimization. Preserve original ladder/walker/restart evidence and separately verify acceptance, state identity, reporter and restart semantics for the selected implementation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/temperature-replica-exchange.md)

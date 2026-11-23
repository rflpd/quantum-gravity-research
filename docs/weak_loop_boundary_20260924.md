# Weak heavy-loop operator variation and boundary map

Date: 2026-09-24. Previous goal turn: progress, generic connection potential
derived and checked. This batch specializes it to actual weak spinor-loop
coefficients. It does not replace the all-field target with a weak-field model.

## Source and normalization

Primary source rechecked: [Bastianelli, Davila and Schubert,
0812.4849v1, section 5](https://arxiv.org/html/0812.4849v1).
Its spinor SI weak-field bracket is the C used by local
`scripts/nled_jet_response.py:weak_invariants`:

    C = -R F^2/72 + RicciFF/180 + RiemannFF/36 + a G + b Bop
    G = (nabla_c F_ab)(nabla^c F^ab)
    Bop = F_ab box F^ab
    a = -1/180; b = 1/36.

The common physical prefactor is -1/(8 pi^2 m^2) with charge absorbed into F,
or -e^2/(8 pi^2 m^2) otherwise. Do not count e twice. Our helper returns
bracket-level coefficients, not a dimensionful effective action or flux.
The published SI/DH relation is already checked locally at the density level;
it is not a new result of this batch. The source's rendering date must not be
interpreted as a new publication date for this 2008 paper.

## Action-specific variation

In the ordered-index variation convention of the preceding notes, the
derivative sector gives

    P^{c ab} = 2a nabla^c F^{ab}
    Q^{cd ab} = b g^{cd} F^{ab}
    (C_F^{ab})_derivative = b box F^{ab}
    S^{c ab} = (2a-b) nabla^c F^{ab}
    H_derivative^{ab} = 2(b-a) box F^{ab} = box F^{ab}/15.

No curvature derivatives have been commuted to obtain these expressions.
They do not include the explicit curvature contributions to C_F or H.
Using the product rule, an exactly equivalent representative is

    Cbar = C_curvature + (a-b)G = C_curvature - G/30
    C - Cbar = nabla_mu J^mu
    J^mu = b F^{ab} nabla^mu F_ab.

It has Pbar=2(a-b)nabla F and Qbar=0. The fixed-metric boundary difference
is delta_A J^mu. Substitution in the metric-connection potential derived in
`gradient_metric_connection_20260924.md` gives the stronger metric identity

    Theta_conn[C]^mu - Theta_conn[Cbar]^mu
      = delta_g J^mu + (g^{ab}h_ab) J^mu/2
      = delta_g(sqrt(|g|) J^mu)/sqrt(|g|).

This is why a vector-current comparison that omits the volume variation
fails, even though both action representatives are equivalent. Explicit
curvature terms are unchanged in this particular map and cancel from the
difference; this does not compute their individual metric potentials.

## Reproducible checks

New helper: `scripts/weak_loop_boundary.py`. New tests:
`tests/test_weak_loop_boundary.py`. Input choices were encoded before running:
seeds23,61; Euclidean and Lorentzian diagonal orthonormal metrics; exact
Fractions; all four vector components. Sixteen metric boundary comparisons
must vanish exactly. A direct quadratic-density variation independently checks
P,Q,C_F for both representatives. Removing the volume term must fail for the
fixed seed23, Lorentzian, component0 negative control.

These tests use arbitrary antisymmetric tensors at a point, not solutions of
Maxwell's equations or a curved black-hole simulation. No sampling tolerance,
fit, or inferred physical parameter is involved. They establish the local
boundary map, not all-field nonperturbative coefficients or the complete
SI-to-DH metric/symplectic-current map.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_weak_loop_boundary tests.test_gradient_metric_connection tests.test_gradient_em_current -v`.
All six combined test methods passed in1.140seconds, including the new
volume-term omission control. No full-suite claim.

## Decision

Use the Q=0 representative as a weak-field calibration of the remaining
curvature-sector metric potential. Do not drop the divergence when comparing
potentials, and do not use this reduction to justify the strong-field charged
absorption result. The full kernel contains field-dependent tensors, so its
integration by parts requires differentiating those coefficients as well.
Next missing component: explicit curvature metric potential and its weak-field
coupled variation, with consistent Riemann conventions. Background correction,
order reduction, EFT remainder and a qualified observable remain outstanding.
No new physics or discovery. Production stays NO-GO. No source downloads;
acquisition ledger unchanged at4,375,978,153bytes. No ongoing jobs.

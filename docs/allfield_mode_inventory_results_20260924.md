# Physical mode and unit inventory

Date: 2026-09-24. Previous batch: progress, completed independent integrated
current check. This batch moves to the existing spherical mode representation;
it does not repeat the polynomial calibration or compute a loop observable.
Contract: `allfield_mode_inventory_contract_20260924.md`.

## Unit map checked in the actual equations

Keep the already frozen model: canonical Maxwell -F^2/4, Einstein
R/(2*kappa^2), coupling e=.3, mu=m*r_plus=1000, eta=.5, chi_h=1.
Strict one-loop about RN, fixed physical mass/charge, not a resummed background.
The dimensionless canonical magnetic charge and gravitational coefficient are

    q = chi_h*mu^2/e = 10000000/3,
    kappa_bar^2 = kappa^2/r_plus^2 = 2*eta/q^2 = 9/100000000000000.

The kernel input is charge-absorbed and mass-scaled. Multiply ALL canonical
gauge-potential derivative jets by e/mu^2=3/10000000, including perturbations,
not just q. The metric jets do not receive this factor. The existing
`covariant_jet` mass argument supplies D/mu, H/mu^2 and R/mu^2; it does NOT
itself convert canonical F to e*F/m^2. This follows directly from its code.

The charge-absorbed convention and retained effective-action scope are
described in [Bastianelli et al.,0812.4849v1, introduction and Eq.4.6](https://arxiv.org/html/0812.4849v1).
The dimensional conversion above is our explicit map to the local mode code,
not a claimed new result from that paper. Relative normalization of the
complete classical and one-loop actions still needs to be applied; no loop
prefactor, corrected action, or flux was computed in this audit.

At r=2,theta=1, the existing four-dimensional classical field-equation
implementation accepts this q,kappa_bar pair with residual below1e-35 at
50digits. Replacing canonical q with1 at fixed kappa_bar fails above1e-4.
This catches the tempting but incorrect reuse of the same chi number across
the two implementations. It is not a newly observed departure from RN.

## Actual slot support and rank

All52 stored six-field profile directions were evaluated.48 enter the local
primitive tensors; the four total-order-three G slots do not. Keep them in
the broader profile interface: later derivatives can need them. Local
support is not a global gauge reduction or a declaration of physical degrees
of freedom. A dense48-slot local Hessian would have1176 symmetric entries
before additional identities, so we did not launch that calculation.

Only these two slots have a nonzero linear coordinate-F Pfaffian at the
selected generic angle:

    p0 derivative (time=0,radial=1),
    p1 derivative (time=1,radial=0).

Independently of the tensor-construction implementation, the harmonic ansatz
gives Y=sqrt(5/(16*pi))*(3*cos(theta)^2-1), B_theta,phi=q*sin(theta), and

    delta F_01 = (p0,r-p1,t)*Y,
    Pf(F) = q*sin(theta)*Y*(p0,r-p1,t)

for this isolated variation. Thus det(F)=Pf(F)^2 is nonzero at a finite
nonzero variation away from angular zeros. These are two stored slots of
ONE combination, not two newly identified physical modes. Their Pfaffian
coefficients have opposite signs. The tests check those signs against the
harmonic formula and check the determinant independently with matrix algebra.

This exposes a specific limitation of the earlier fixed-plane current check:
the physical electric radial combination moves a rank-two magnetic field to
rank four. A kernel implementation that is only independently qualified at
invertible fields is not yet an independent second-derivative oracle at the
magnetic base point. Neither nonzero determinant nor this coverage gap is an
instability, new particle, or black-hole discovery. Inventory uses Lorentzian
primitive tensors and coordinate F only; no Lorentzian Cholesky call or Wick
continuation has been attempted.

## Next bounded target

The next pilot should evaluate the curvature/gradient Hessian specifically
along p0,r-p1,t on the existing spherical jets, with the correct gauge-jet
scale. Require an independent removable-zero-frequency treatment and a
weak-field published-limit comparison; include the cancelling equal-slot
combination as a field-strength control. Equal F01 cancellation alone does
not certify an entire pure-gauge derivative jet or the diffeomorphism Ward
identity. Do not infer the latter from a bare loop Hessian on an uncorrected
background.

Before a large projection, bound that pilot's cost and retain all applicable
constraints and remaining action terms. Corrected background, full mode
projection, continuation, order reduction, conserved flux, EFT uncertainty
and novelty remain open. The production NO-GO is unchanged; this identifies
one concrete missing derivative check, not approval for a scattering run.

## Verification and provenance

Runner: `scripts/allfield_mode_inventory.py`. Receipt:
`data/derived/allfield-mode-inventory-v1/checks.json`,12,981bytes, no overwrite.
Recorded source hashes and all52 slot rows replay exactly. Four tests pass
in0.139seconds, including exact Fraction conversions, tensor background
equations with a failing incorrect-unit control, independent harmonic/rank
checks, and complete inventory replay. No full repository suite was run.

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest tests.test_allfield_mode_inventory -v

An initial module launch failed before creating output because the older
mode module uses sibling imports. The new runner was adapted to the existing
scripts-path convention before its first receipt was written. No frozen
dependency was edited or result discarded. One lightweight serial inventory
was sufficient; no artificial32-worker load, downloads, installs or deletion.
Source-acquisition total unchanged; no jobs remain running and no discovery.

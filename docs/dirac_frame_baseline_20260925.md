# Dirac Frame And Conservative Baseline Audit

## Decision

Narrow the candidate issue to the literal ordinary-translation claim about the
specified master equation. Do not describe it as new gravitational physics or
an established equivalence-principle failure. The previous turn was progress:
positive-free-energy packet verification. This audit identifies an important
shared conservative-baseline effect and the observer-change distinction.

## Source Domain

The retained [Dirac source](https://arxiv.org/pdf/2307.00170), Eqs. 2.40-2.43,
derives an observer-coordinate Hamiltonian, then discards its redshift term
for a low-energy approximation. Eq.4.2 uses that simplified conservative
Hamiltonian. Eq.4.19 replaces the linear gravitational term by the dissipator.
The explicit origin-independence claim is made in Sec. IV. These are targeted
passages, not a completed audit of relativistic open-system covariance.

## Baseline Subtraction

For H_c=c*alpha_z*p+beta*m*c^2+beta*m*g*z, an ordinary shift z->z+a gives

    delta H_c=beta*m*g*a
    delta L_c(rho)=-i*m*g*a*[beta,rho]/hbar.

Unlike a scalar potential zero, this need not commute with the full spinor
density matrix. Therefore even this conservative approximation has a nonzero
ordinary-origin residual. At fixed mg/hbar, lambda/ell=mg/hbar, expansion of
the dissipator's translated kernel yields precisely delta L_c at ell->infinity.
The leading finite-ell difference after subtracting that baseline is O(1/ell).
The previously computed nonzero limiting residual is not uniquely dissipative.

`scripts/dirac_frame_baseline.py` checks the internal z=z'=0 kernel with
a=0.37 and illustrative units. At p/(mc)=0.001, the conservative norm is
0.0005232587564. The subtracted norm decreases from 0.0001906786572 at ell=1
to 0.0000001936057370 at ell=1000. It is not identically zero at finite ell.
The quantity 2*Tr(rho*delta D) for this internal matrix is nonzero, excluding
a purely Hamiltonian internal correction for this witness; it is NOT the
purity change of the full spatial wavepacket. Ten combined tests pass.

Output: `data/derived/dirac-frame-baseline-v1/checks.json`.
Run: `.venv/bin/python -m scripts.dirac_frame_baseline` (new output path required
to repeat; existing evidence is deliberately not overwritten).
These dimensionless witnesses are equation checks, not calibrated low-energy
predictions: small momentum alone does not make ga/c^2 small, and no bound on
discarded terms has been derived for a laboratory experiment.

## Reanchoring Is Not An Ordinary Translation

The untruncated static Rindler observer Hamiltonian has the symmetrized form

    H_g(z) = (1/2)*{1+g*z/c^2, H_0}, H_0=c*alpha_z*p+beta*m*c^2.

For k=1+g*a/c^2>0 and g_new=g/k,

    H_g(z+a)=k*H_g_new(z).

Together with t_new=k*t, this describes reanchoring the static observer;
it changes the clock normalization and reference acceleration, not merely
the origin while keeping all parameters fixed. It does not establish an
isometry of a fixed dissipative environment. Extending this transformation
to a reservoir requires a rule for its jump operators/rates and coupling.
We have not derived that rule. Ordinary coordinate reexpression of a fixed
physical origin is also different from deleting the origin from a model.

## Status And Next Verification

The exact ordinary-translation counterexample remains valid for Eq.4.20 on
the full spinor domain. Its interpretation as a physical contradiction has
NOT been established. No source correction or novel result has been verified
independently, and the unification objective is not complete.

Next, consolidate a short technical claim with the exact source wording,
translation operation, normalized witness, conservative comparison and missing
frame assumptions. Check the source's cited translation-covariance theorem
for its scalar versus matrix jump hypothesis before proposing any repair.
Do not add more momentum/box sweeps or infer empirical limits from these norms.

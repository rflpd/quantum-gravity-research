# Dirac Covariance And Limit Compatibility

## Outcome

The split-channel repair fails to preserve the intended full-spinor conservative
limit. More generally, exact ordinary translation covariance and convergence
to that noncovariant conservative generator cannot both hold on the same
translation-stable state domain with the same translation representation.
This is an elementary conditional consistency argument, not a new general
no-go theorem for gravity. Prior work in this thread supplies the target's
noncovariance, not an experimental violation.

Previous turn made progress by checking the covariance references. This batch
formalizes the domain/limit requirement and tests the tempting split repair.

## Common-Domain Argument

Let T_a(rho)=U_a*rho*U_a^dagger, U_a=exp(-ia*p/hbar) acting trivially on
spinor indices. Let D be a linear subspace of trace-class operators invariant
under T_a. Finite-rank operators formed from smooth rapidly decaying spinors
are an example on which the free Dirac and linear-potential commutators exist.
Suppose the generators L_sigma and L_c are defined on D, with

    L_sigma(T_a rho)=T_a(L_sigma rho)
    ||L_sigma rho-L_c rho||_1 -> 0 for every rho in D.

Because conjugation by U_a is a trace-norm isometry,

    ||L_c(T_a rho)-T_a(L_c rho)||_1
      <= ||(L_c-L_sigma)(T_a rho)||_1
         + ||(L_sigma-L_c)(rho)||_1 -> 0.

Hence L_c is covariant on D. But for
H_c=H_free+beta*mg*z the corresponding commutator generator has a defect
proportional to mg*a*[beta,rho]/hbar, up to translation/sign convention.
It is nonzero on beta-coherent members of D. This contradicts the simultaneous
requirements, not quantum mechanics or GR. It does not require uniform
convergence of unbounded generators on all trace-class states. A different
limit topology, parameter-dependent representation or restricted domain needs
its own argument; none is silently assumed here.

## Split-Channel Calculation

Original: U=exp(-iz/ell)P+ + exp(+iz/ell)P-, D=lambda*(U rho U^dagger-rho).
Proposed split: L_s=sqrt(lambda)*exp(-is*z/ell)P_s, with dissipator sum_s D[L_s].
Each L_s gains a scalar phase under a translation, so the split dissipator is
covariant. Its beta-off-diagonal kernel, however, is exactly

    D_split(rho)_(+,-)(z,z')=-lambda*rho_(+,-)(z,z').

At fixed mass and g, ell=x0*sigma and lambda=mg*ell/hbar grow with sigma.
Thus dephasing grows, instead of approaching the finite conservative dynamics
on the full state domain. Beta-diagonal blocks agree with the original jump,
which explains why a projected test would miss this difference. That restricted
space is not generally preserved by H_free=c*alpha_z*p+beta*m*c^2.
Quantum-Zeno projected limits, if considered, are not the original target.

`scripts/dirac_split_gate.py` independently evaluates the two-projector kernel.
For ell=1,10,100 with lambda=ell, the chosen internal witness's split norm is
0.5,5,50; ordinary covariance residual is at roundoff. The original jump at
z=z'=0 has zero internal residual. These numbers are algebra checks, not full
packet dynamics or physical heating predictions. Three new tests and ten prior
Dirac tests pass. Output: `data/derived/dirac-split-gate-v1/checks.json`.

## Scope Of The Technical Finding

Source equations and references are pinned in
`dirac_covariance_claim_20260925.md`; the Rindler observer/time distinction is
in `dirac_frame_baseline_20260925.md`. Our result identifies incompatible
requirements under one precisely specified symmetry operation. It does not
select the right observer-covariant gravitational reservoir, rule out the
nonrelativistic projected model, or invalidate qBounce data. No independently
reviewed correction, novelty determination or new fundamental physics exists.

## Batch Closure And Next Work

Internal ordinary-translation audit is complete. Stop repeating packet,
momentum, mass or coupling sweeps to strengthen the same algebraic statement.
Retain this package for eventual independent review; no outreach was performed.
The useful next question is what observer-covariance requirement a relativistic
reservoir model should actually satisfy, including the transformation of its
environment and time parameter. Begin with an existing covariant open-system
formulation and its assumptions, not an arbitrary patch to Eq.4.20. Do not
claim a unified theory from repairing this one model. Main goal remains open.

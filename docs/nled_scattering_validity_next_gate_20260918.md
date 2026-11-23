# Next gate: independent scattering identity and omitted-operator budget

Previous goal turn: PROGRESS. Physically normalized full/S-only scattering
contrasts pass the small frozen pilot and exact replay. This is conditional
matter-loop model physics, not a final theory or a discovery. The broad
goal remains ACTIVE. Do not expand the frequency/charge grid yet.

## First: independently attribute the contrast

The two models share f,rh,A but differ in E. Therefore their exact local
potential difference has only the electric diagonal entry

```text
DeltaV_ee=j/r^2*(A/E_full-1), j=ell(ell+1).
```

For scattering solutions Psi_S,Psi_F normalized to unit incoming matrices
in the SAME asymptotic phase convention, the bilinear (not Hermitian)
cross-Wronskian obeys

```text
W=Psi_S^T f Psi_F'-(f Psi_S')^T Psi_F
W'=Psi_S^T DeltaV Psi_F
W(infinity)=2i omega*(R_F-R_S^T), W(rh)=0
R_F-R_S = integral_rh^infinity Psi_S^T DeltaV Psi_F dr/(2i omega).
```

This is a proposed independent exact distorted-wave identity, NOT yet an
implemented result. Derive/check its signs, transpose, ordering and phase
normalization before freezing it. Both fields are exact model solutions;
replacing one by the other gives a first-order approximation, not this
finite-difference identity. Reuse omega0.2/0.5,eta0.5,chi100 before adding
points. Compare against complex reflection matrices as well as derived
probabilities. No fit to reproduce the pilot contrast.

Finite integration needs its actual starting Wronskian and a controlled
outer tail. Do not silently drop the rh-to-start region or use a plane-wave
tail without bounding the remaining Jost terms. Common f permits a common
tortoise phase; separately rephasing the two scattering matrices would
invalidate the comparison. This test should help locate radial sensitivity
and quantify how potential errors propagate to the particular observable.

## Then: omitted terms, beginning with curvature and gradients

The full goal still requires the previously omitted heavy-field curvature
corrections, not merely a larger known-electromagnetic calculation. The
retained primary source is
[Bastianelli/Davila/Schubert0812.4849v1](https://arxiv.org/abs/0812.4849v1),
`data/raw/physics-bridge-references/dirac-batch1-v1/bastianelli_0812.4849v1.pdf`,
SHA256c0ba0b57f459cd03fa9ec36234e58e64acd214ab570d577806307b01cbf66071.
Its introduction, Eq4.6 and Section5 were read this turn. It treats arbitrary
electromagnetic field at one loop through leading curvature/two derivatives;
it is NOT an all-curvature or all-loop answer. Its gravitational coupling
and curvature conventions must be converted, not equated by symbol name.

1. Recheck Eq4.6, worldline Green functions and weak-field Eq5.1/DH matching.
   Retain both electromagnetic invariants BEFORE variation. The background
   radial magnetic field is not covariantly constant: derivative terms are
   of the same expansion order as curvature terms and cannot be omitted.
2. Specify all background, kinetic, mixed and potential variations needed
   for the coupled scattering observable, with reduction of higher-order
   EFT equations and boundary terms explicit. A general correction changes
   p,w,q in (p Psi')'+(omega^2 w-q)Psi=0. It cannot always be represented
   by DeltaV_ee at fixed f; use the general variational identity and account
   for the horizon displacement. No spurious higher-derivative modes.
3. Derive a genuine operator/remainder envelope, or clearly retain unknown
   coefficients. omega/m and1/(mRplus) alone are power counting, not an
   absolute observable error bound in a large magnetic field. Propagate
   any justified envelope through the scattering sensitivity, not through
   a unit-response assumption. Include pure-curvature terms already screened
   in earlier work when comparing the complete theory.
4. Check current strong-field higher-loop results with a separately frozen
   source gate if additional primary sources are needed. Lambda small does
   not on its own bound field-enhanced response derivatives. Distinguish
   a reorganized one-loop action from an expansion of its response about
   Maxwell. No automatic import of S-only two-loop coefficients as full
   two-invariant response coefficients.
5. Address lifetime and source existence with stated particle content.
   Magnetic fields avoid electric Schwinger discharge into ordinary electric
   charges, but unknown monopoles, evaporation and state assumptions are
   not thereby solved. An allowed model spectrum is not observed evidence.
6. Only after a controlled conditional effect survives, audit novelty and
   measurement reach. A classical nonlinear electromagnetic action can
   mimic this local response; identify a discriminating prediction before
   calling it evidence for quantized gravity or a unique UV completion.

The first cross-identity calculation needs no new source acquisition.
Freeze settings/tolerances/resources before running it; retain failures.
Use existing libraries and meaningful parallel tasks.100GiB disk reserve;
counted acquisitions2,181,846,815bytes. No paid work, author code, installs,
observations, outreach, public release or deletion. No guaranteed discovery.

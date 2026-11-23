# Dirac Translation Covariance Gate

## Result

Candidate equation-level inconsistency under ordinary spatial translations,
not an experimentally discovered effect or a refutation of entropic gravity.
The previous turn was progress through prior-art narrowing. Here the analytical
kernel calculation and direct matrix evaluation agree: the unrestricted
finite-sigma dissipator is not covariant under spatial translations acting
trivially on the spinor index. Physical domain and frame qualifications remain.

## Source And Claim

[Sung et al., arXiv:2307.00170](https://arxiv.org/pdf/2307.00170), Sec. IV,
Eqs. 4.14-4.20, motivates the matrix-valued jump by translation invariance
and explicitly makes that claim after Eq. 4.20. Immediately before Eq. 4.11,
the derivation demands identities for arbitrary initial states. We checked
these passages in the retained PDF text, not just its abstract. The source
SHA256 is 72176d543ddbb18bf55ada680709baa923499a7532d36b9c39a82308e56d979a.
Two targeted correction/erratum searches did not identify a resolution; this
is not an exhaustive novelty audit. No author contact or external review.

## Exact Calculation

Define ell=x0*sigma>0, lambda=mg*x0*sigma/hbar, and beta eigenvalues s=+/-1.
For the spatial density kernel in beta blocks, Eq. 4.20 becomes

    D[rho]_(s,s')(z,z')
      = lambda * [exp(-i*(s*z-s'*z')/ell)-1] * rho_(s,s')(z,z').

Ordinary translation covariance requires the kernel multiplier unchanged when
both coordinates are shifted by a. The difference is exactly

    lambda * exp(-i*(s*z-s'*z')/ell)
      * [exp(-i*(s-s')*a/ell)-1] * rho_(s,s')(z,z').

This is zero for same-beta blocks and generally nonzero for opposite-beta
coherences. Equivalently U(z+a)=exp(-i*beta*a/ell)U(z), where the extra factor
is a matrix, not a scalar phase. At generic a, conjugation by that factor is
not the identity channel. The free Hamiltonian in Eq. 4.19 is translation
invariant under this operation, so it cannot cancel this residual.
Changing the sign convention for a changes phases, not the nonzero conclusion.

A normalized smooth spatial envelope times a beta-coherent spinor defines a
valid full-Hilbert-space pure density operator with a nonzero multiplier on a
set of nonzero measure. Thus this is not a finite-spatial-grid boundary effect.
The test below evaluates its internal kernel coefficient, not a trace norm
of a simulated wavepacket or an experimental rate.

## Matrix Cross-Check

Use beta=diag(1,1,-1,-1), ell=lambda=1, a=0.37, and u equal to the normalized
spin-up positive eigenvector of alpha_z*p+beta*m at p=m=1 (c=1).
At z=z'=0, rho_internal=u*u^dagger. The Frobenius norm of the residual is
0.36161543196496193, analytically abs(sin(0.37)). Direct conjugation and
the block formula agree to 1.14e-16. Beta-diagonal and scalar-beta controls
give zero to roundoff. Four tests cover the eigenvector, full kernel identity,
nonzero residual and the two null controls.

Artifacts: `scripts/dirac_translation_gate.py`,
`tests/test_dirac_translation_gate.py`,
`data/derived/dirac-translation-gate-v1/checks.json`.

## Essential Qualifications

- Beta eigenspaces are not energy eigenspaces at nonzero momentum. The tested
  positive-energy spinor has beta-off-diagonal components. This does not by
  itself construct an exactly positive-energy *localized* wavepacket: multiplying
  a fixed spinor by an envelope generally mixes free-energy sectors.
- A restriction to beta-diagonal kernels restores the dissipator's covariance,
  but the full free Dirac kinetic operator need not preserve that restriction.
- A different joint coordinate/tetrad/internal-frame transformation is not
  tested here. Ordinary translation covariance is narrower than the full
  strong equivalence principle; failing this check does not falsify GR.
- The paper's nonrelativistic projected limit and its finite-sigma full-spinor
  model must not be conflated. Neither observational qBounce results nor the
  separate coherence-limit calculation is invalidated by this audit alone.

## Next Verification

Construct an exactly positive-free-energy normalized wavepacket and evaluate
the same covariance residual with resolution controls. Then inspect whether a
specified frame transformation in the source changes the relevant symmetry
test. Keep this a candidate technical issue until those domain checks and
independent review establish its scope. No significant independently checked
new-physics finding; overall goal remains open.

# Quantum entropy bound technical review dossier

Status: working argument suitable for a narrowly framed mathematical review,
not a discovery manuscript. No external submission or external review has
occurred. Novelty remains unestablished. The objective of connecting gravity
and quantum theory is unchanged; this is one controlled model calculation.

## Claim and model

Einstein gravity in AdS3 of radius one; minimally coupled real scalar with
Delta=3/2, m^2=-3/4 and standard reflecting boundary conditions. Use the
normalized one-particle local-quench state psi at preparation scale alpha=1,
vacuum phi, and their convex mixture phi+epsilon(psi-phi), 0<=epsilon<=1.
The scalar excitation is not Gaussian. The wedge algebra is the common
free-field bosonic Araki-Woods representation in the domain argument.

At fixed radius R, time and center, the working claim is

```text
|Delta S_gen^(0)(epsilon) - [epsilon K_boundary - epsilon^2 D2]|
    <= epsilon^3 K4^(3/4)/2,
K4 = ||psi-phi||_(4,phi)^4.
```

Here D2 is the exact continuum BKM quadratic coefficient. Superscript (0)
means the G^0 contribution, not the full finite-G entropy. The physical
modular strip max(s_plus,s_minus)<pi/4 is required. The previous analytic
small-radius envelope gives O(epsilon^3 R^9); floating spectral quadratures
do not have certified numerical error intervals. No all-order series
convergence or empirical confirmation is claimed.

## Proof dependencies

| Step | Authoritative local argument | What must be challenged |
| --- | --- | --- |
| Finite remainder | [Cubic protocol](quantum_cubic_remainder_protocol_20260930.md) | Positive path, contraction orientation, endpoint and integral bounds |
| Continuum transfer | [Transfer lemma](holographic_entropy_continuum_transfer_20260930.md) | Compatible restrictions, signed-functional Lp contraction, order of limits |
| Common algebra | [Domain construction](holographic_continuum_domain_argument_20260930.md) | Faithfulness, generating subalgebras, physical state identification |
| Cutoff control | [Mixed-tail argument](holographic_cutoff_lp_argument_20260930.md) | Actual modular norms rather than ordinary divergent moments |
| Unbounded products | [Product argument](holographic_modular_product_argument_20261001.md) | Spectral clips, closed modular domains, mixed form sums |
| Hessian identification | [Hessian argument](holographic_hessian_argument_20261001.md) | Tomita graph core, Galerkin resolvents, L2 limit and pair normalization |
| Geometry at the same order | [Synthesis](holographic_synthesis_argument_20261001.md) | Common wedge, subtraction and stationary-surface power counting |

This is a dependency map, not an independent proof certificate. The same
agent implemented the different numerical and analytical routes. Green
tests challenge particular identities and bookkeeping, not all infinite-
dimensional hypotheses.

## Physical limits

The known stress contribution scales as G R^4 while the scalar leading
term scales as R^6. The [order audit](holographic_synthesis_order_addendum_20261001.md)
therefore requires a correlated small-G / small-R limit for scalar dominance.
Putting one known omitted term below the scalar remainder is not a bound on
all higher-G contributions. Gravitational renormalization, matter-state
corrections and entropy-induced surface displacement remain outside the
present certificate. An explicit next-order gap is identified in the
[source comparison](holographic_citation_comparison_20261001.md); it is not
filled by simply retaining the stress term.

## Reproduction commands

Run from `/home/rfl/jwst` with system `python3`, not the older astronomy venv.
Set `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` for these small checks.

```sh
python3 scripts/holographic_citation_audit.py --verify
python3 scripts/holographic_citation_sources.py
python3 scripts/holographic_citation_review.py --verify
python3 scripts/holographic_quantum_synthesis.py --verify
python3 scripts/holographic_hessian_identification.py --verify
python3 -m unittest discover -s tests -p 'test_entropy_*.py'
python3 -m unittest discover -s tests -p 'test_holographic_*.py'
```

The citation index replay is exact; synthesis and Hessian replay use their
documented numerical comparison, not bitwise equality. Original failures
in older cubic, modular-moment and quench replays remain archived. Their
separate audit scripts distinguish numerical, canonical and serialized
replay. Do not overwrite frozen reports to make a failed replay pass.

## Review questions and decision

1. Does the construction really identify the L4 functional with the physical
   non-Gaussian state on the intended continuum algebra?
2. Are the closed-product argument and mixed-cutoff polarization valid on
   their stated domains, without an unproved uncut Riesz vector?
3. Does the Galerkin limit identify precisely the computed Hessian, including
   complex Tomita orientation and bosonic measure factors?
4. Is the explicit remainder already a corollary of published entropy bounds?
5. Which additional hypotheses would permit a joint finite-G certificate?

Decision: preserve the current result as a candidate quantitative bound.
Finish the recorded citation screening and ask the next calculation to
resolve an actual hypothesis or missing physical term. Do not claim a final
theory, many-worlds evidence, a string completion, or a newly solved public
problem. Independent technical review is appropriate for finding errors;
a novelty-focused submission is premature.

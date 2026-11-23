# Boson Chirp Consistency Gate

## Decision

Do not promote the constant chirp ratio into a new-physics discriminator.
It is an identity of a restricted frequency model, with poor sensitivity to
one already-known correction. No signal, new particle, or GR violation found.
The previous cleanup-status turn was no research progress; this batch adds
a source-backed mathematical limitation and reproducible coefficient check.
The heavy-curvature prerequisite and spin-population closures remain closed.

## Sources And Scope

[Directed search, Appendix A Eq. 5](https://arxiv.org/html/2608.11620v1)
gives the approximate post-saturation law f=f_inf-A/u, with
u=1+(t-t_sat)/tau. Appendix A warns about relativistic corrections;
Appendix B attributes final candidates to instrumental artifacts.
Those candidates are not revived here.

[Self-gravity calculation, III.2 and E.2](https://arxiv.org/html/2410.21442v2)
includes quadratic cloud-mass dependence. This is published prior art.
[Author package 0.3.0](https://pypi.org/project/superrad/0.3.0/)
was downloaded, not installed or imported. Inside the pinned wheel,
`matched_waveform.py:104` supplies inverse-time post-saturation cloud mass;
`:127` evaluates its frequency via the cloud model. `rel_vec_cloud.py:397`
uses linear and quadratic shift coefficients. The precomputed NPZ is read
directly with pickle disabled; the table-generation script was not executed.
This version is not established as the exact LVK production version.

Raw HTML, PyPI metadata, wheel and SHA256 receipts:
`data/raw/boson-chirp-sources-v1/`. Acquisition script:
`scripts/boson_chirp_sources.py`. Approximately 20.6 MB retained.

## Local Derivation

For f=f_inf+a/u, derivatives are -a/(tau*u^2), 2a/(tau^2*u^3),
and -6a/(tau^3*u^4). Thus J=f' f'''/(f'')^2=3/2.
The physical upward chirp has a<0. Constant cosmological redshift leaves
J unchanged because the nth derivative scales as (1+z)^(-n-1).
Time-dependent Doppler shifts are not covered by that statement.

For the matched post-saturation model f=f_inf+a/u+b/u^2, define r=b/(a*u).
Direct differentiation yields

    J = (3/2)*(1+2*r)*(1+4*r)/(1+3*r)^2
      = (3/2)*(1-r^2/(1+3*r)^2).

The first-order change in r cancels. Physically, a small b/u^2 term can
be absorbed to first order by shifting the denominator of a/u. Hence
this nuisance-independent statistic discards first-order shape information.
The ratio requires nonzero f''; the equivalent polynomial residual also
vanishes for constant/linear tracks and cannot identify a boson cloud.
Third derivatives of noisy tracks are not a qualified observable here.
No novelty claim is made for either identity.

## Reproducible Check

`scripts/boson_chirp_identity.py` reads nearest table knots to alpha
0.15, 0.20, 0.25, at fixed cloud/BH mass ratio q=0.05 and u=1.
This is an illustrative coefficient calculation, not a self-consistent
remnant or a full cloud-evolution run. Exact knots and coefficients are in
`data/derived/boson-chirp-identity-v1/checks.json`.
The quadratic/linear shift ratios are 0.01518, 0.01727, 0.02025;
J-1.5 is respectively -0.0003163, -0.0004043, -0.0005468.
No physical uncertainty, detectability, or significance follows from these.
Four exact-rational tests pass: linear identity, quadratic identity,
constant-redshift invariance, and undefined-curvature rejection.
Run: `.venv/bin/python -m unittest tests.test_boson_chirp_identity`.

## Next Bounded Action

Before any strain downloads, compare direct phase differences after fitting
the nuisance time/frequency parameters, using a physically consistent example
from the author model and its documented validity/error range. Audit the
phase/frequency derivative contract first. Compare numerical error and
published model uncertainty with the remaining difference. If no distinguishable
effect survives, close this proposed discriminator, not the entire physics
mechanism. Do not start a broad parameter scan or claim this establishes a
quantum-gravity bridge. The main goal remains unachieved.

## Prior Access Search

The preceding bounded GWOSC publication-link check led to the existing DCC
records; no revised SGWB spectrum was verified. Stop repeating that access
search without a new release pointer. This is not a claim of global absence.
Historical SGWB mismatch and all prior receipts remain unchanged.

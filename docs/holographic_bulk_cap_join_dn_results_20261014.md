# Relative DN Response: Numerical Refinement

## Outcome

The original exact-radial DN calculation failed its x and y refinement
gates (relative changes 0.00896733 and 0.00134401). Preserve that report.
The separately preregistered higher-resolution supplement passes all six
empirical refinement gates at tolerance 0.001.

Base response: 3.1048173967164274e-5.
Joint x/y refined response: 3.104382087211666e-5.
These are derivatives of the declared relative covariance trace before
the source-action prefactor, not quantum entropy coefficients.

| Independent change | Relative response change |
| --- | ---: |
| x modes 40 to 56 | 2.66857e-6 |
| y modes 96 to 128 | 1.42873e-4 |
| radial quadrature 128 to 192 | 1.46261e-12 |
| source quadrature 64 to 80 | 1.00264e-12 |
| projection quadrature 256 to 384 | 1.91847e-13 |
| joint x/y | 1.40205e-4 |

## Reproduction

Run with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1:

```
python3 -m unittest discover -s tests -p test_holographic_bulk_cap_join_dn.py
python3 scripts/holographic_bulk_cap_join_dn_refinement.py --verify
```

Both focused tests pass. Full supplement replay exits zero and matches
the recorded report and nine provenance hashes. Production and replay
processes are terminal. No full-suite claim or independent review of this
supplement is made.

Report: data/derived/holographic-bulk-cap-join-dn-refinement-v1/report.json
SHA256: a903a157c9ad9798e26707d278622148880fd90f6ba7bcb5fb139812ec558885

An additional diagnostic compared bump_matrices(128,192) against
bump_matrices(128,384). Relative Frobenius changes of its two matrices
were 2.44716e-14 and 2.48118e-14. This is not a certified propagated
response bound and is not a gate in the frozen report.

## Interpretation and Next Physical Tests

This supplies empirical numerical stability for a fixed finite box,
fixed source and fixed finite-part prescription. It does not establish
an unrestricted continuum operator trace: Gaussian corner tails can
have divergent unweighted energy, even if the weighted variation exists.
The positive spectral response also does not retroactively validate the
negative coarse finite-difference responses. Their failed refinement
and possible first-plane contact errors remain in the record.

Next derive or test the compatible-source limit of the weighted form,
then independently enlarge box dimensions while holding physical source
and perturbation fixed and increasing mode resolution appropriately.
Most importantly, the full metric derivative may include the variation
of the heat-prepared source and reference. This fixed-source response is
only one ledger term. Do not insert it directly into an entropy sum.

Full gravitational state selection, selected modular surface term, actual
QES displacement and missing matter contribution remain open. The goal
remains active. The preceding status-only turn made no scientific-state
progress; this turn supplies new refinement evidence without changing
the objective or claiming publication readiness.

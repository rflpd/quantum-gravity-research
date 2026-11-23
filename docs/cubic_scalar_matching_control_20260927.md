# Cubic Scalar Matching And Cross-Contour Check

## Result

The new cubic solver reproduces the already archived zero-spin axial response
from the separate BeyondKerrQNM author table. Across the original and two new
contour/boundary settings, the maximum canonical derivative spread is
`2.20e-7`; the maximum difference from the table is `1.84e-7`. The additional
null-direction controls remain below `1.19e-8` in source normalization.

This is an independent numerical check of a known result used earlier in
the project, not a newly discovered prediction. The table was not used to
choose the response or root: the independent roots started near the GR
frequency. The same source equations and published Wilson coefficients
remain inputs, so this is not independent experimental evidence.

## Normalization

Write the source action as `Mpl^2*R/2 + d9*I3/m_heavy^2` and its expansion
parameter as `epsilon=1/(m_heavy^2*Mpl^2*rg^4)`. Our canonical action is
`[R+lambda*I3]/(16*pi*G)`, with `Mpl^2=1/(8*pi*G)`, `rg=2*M_BH`.
Therefore

```
lambda = 2*d9/(m_heavy^2*Mpl^2)
alpha = lambda/M_BH^4 = 32*epsilon*d9
K = d(M_BH*omega)/d alpha = source_d9_derivative/32.
```

The independently archived table gives
`K=0.2460610731330508-0.13213393827730824i` for the axial fundamental mode.
The retained one-real-scalar coefficient is
`c1=1/(483840*pi^2)` multiplying `I3/m_scalar^2`, hence
`lambda=G/(30240*pi*m_scalar^2)`. Exact rational checks reproduce this from
the two archived coefficient extractions, with pinned primary-PDF hashes.

Under this restricted leading local model:

```
delta(M_BH*omega) = K * G/(30240*pi*m_scalar^2*M_BH^4).
```

This does not fix additional UV coefficients, the full finite-mass response,
state-dependent/nonlocal effects, or the next curvature order. Heavy-mass,
weak-curvature and loop-perturbativity conditions still apply. It does not
establish observability. The earlier `heavy_curvature_results_20260918.md`
already contains the published-coefficient reach analysis; do not label this
normalization as newly discovered or restart that scan without new input.

## Provenance And Reproduction

The pinned zero-spin table hash is
`2c3f8cd734e538ab18522a7aa462a44148c3f910c3a07a2430cfac4211ce8ef0`.
The receipt retains the author-repository commit URL. A browser request for
that pinned repository tree failed with a cache miss; the retained bytes and
receipt were verified locally, not represented as newly downloaded.

```
python3 scripts/cubic_scalar_matching_control.py
python3 -m unittest discover -s tests -p 'test_cubic_*control.py' -v
```

Eleven focused tests pass, including changed-table rejection. The full suite
was not rerun. All additional roots, source/index hashes and upstream report
hash are retained in `data/derived/cubic-scalar-matching-control-v1/report.json`.
No packages, data fits or new data downloads were performed.

The next unresolved task is a complete, consistent next-order comparison:
the quartic printed-coefficient discrepancy and the full scalar-loop m^-4
operator matching remain open. More digits on the verified leading cubic
coefficient do not by themselves advance the discovery goal.

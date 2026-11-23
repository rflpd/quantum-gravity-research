# Actual Time-Boundary Join Results

October 4, 2026. The [bulk-reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md)
remains ACTIVE. We have evaluated the previously missing isolated
time-boundary join for the actual compact source, in a qualified
pre-boundary-arrival domain. It is not legitimate to drop this term.
The selected full causal fold and its entropy/surface assembly remain open.

## What Changed

The fixed-cap metric response contains `3G(H_L[F]+J_F)`, not just the
continued Euclidean `3G H_L[F]`. The previous batch derived J_F but left
it unevaluated. The [new review](holographic_bulk_join_review_20261004.md)
now proves compact causal support, controls the exterior of that support,
and reduces the complete tensor discontinuity to fixed finite-part
distributions. The parent implemented that regulator-free formula and
checked it against separate finite-regulator integrals.

At(T,rx,Yx)=(.2,2.4,.35), for the fixed source and complete corrected G2:

| Covariant Component | Isolated Join |
| --- | ---: |
| tt | -1.53766709e-5 |
| tr | -8.36382579e-6 |
| tY | -7.18310016e-6 |
| rr | -4.38125354e-6 |
| rY | -3.42918414e-6 |
| YY | 1.01516393e-4 |

These components omit the3G cap-leg multiplier. They depend on the chosen
coordinates and covariance prescription; they are not observable entropy
coefficients. Degree12/20/32 and angular144/216 checks agree at roughly
1e-12 in tensor norm. That is convergence evidence, not a certified
interval for every displayed digit. No replica target or fitted regulator
extrapolation was used to obtain these numbers.

There is also an independent analytic nontriviality result: nearT=0,
the spatial join is `-N T^2 STF(D D F0)/2+O(T^4)`. The actual nonzero,
decaying radial source cannot have identically zero spatial traceless
Hessian. Direct evaluation of the full kernel confirms the unfitted
small-time coefficient:

| T | Relative Error in J_spatial/T^2 Against Leading Coefficient |
| --- | ---: |
| .1 | .0167023210 |
| .05 | .0041705680 |
| .025 | .0010423807 |

The approximately fourfold decrease follows the predicted next order.
This does not prove a nonzero net result after the selected causal fold,
or a nonzero component everywhere. Other required terms can combine with it.

## Independent Regulator Check

The causal ball is entirely inside the initial slice when
0<T<arccoth(rx). At our point its polar radius is.4713176023, whereas
the wedge boundary is1.6387756455 from its center. Two smooth test windows
therefore preserve its full causal support. The exact finite cap endpoint
jets use F at plus/minus i eta. The frozen-initial-data proxy uses F(0).
The review proves that both have the same removed limit, without an extra
endpoint contact. Their finite-regulator values need not agree.

For the first window, exact endpoint YY values approach the independently
calculated finite-part limit:

| eta | Exact Endpoint YY |
| --- | ---: |
| .04 | 7.05659782050e-5 |
| .02 | 8.50246470387e-5 |
| .01 | 9.31118532884e-5 |
| .005 | 9.72974991344e-5 |
| .0025 | 9.94063551703e-5 |
| .00125 | 1.00461699219e-4 |
| Regulator-Free Finite Part | 1.01516393222e-4 |

At eta=.00125, the second window gives1.00963877380e-4. Its different
finite-eta error is consistent with the proven common limit and O(eta)
remainder. The remainder constant has not been bounded numerically, so
these differences are not a rigorous error bar. Neither a raw timelike
integral nor a pointwise extrapolation defines the null-shell distributions.

## Direct Cap Check

An independent volume integral uses U:H[F] with the actual source Hessian
on the finite cap and compares it with all six oriented boundary faces.
With the unchanged domain, Gauss order54 gives

```text
Volume             = 1.3283862351924765e-5
Six-Face Boundary  = 1.3283857777661144e-5
Relative Difference= 3.44347411912e-7
```

The exact time-face flux is-2.55034434255e-6. Replacing its finite complex
endpoint gradients by F(0) gives-2.65839903740e-6, an error of4.23687%.
This checks the Wick factors, sign and finite-regulator source prescription;
it does not itself remove the contour regulators.

## Failures Preserved

- Uniform32/64/96 spatial grids failed the original refinement target.
  Composite panels resolved eta=.12,.08,.04,.02 without changing tolerance.
- Composite54/80 still failed at eta=.01. A separately declared causal
  polar chart resolved it; the failed rectangular values remain recorded.
- The coarse32-node source gradient missed1e-7 at one point. Production64
  and independent96/plane-source controls pass; the coarse error remains.
- The first cap calculation raised a measure-vector broadcasting error.
  Its explicit tensor axis was repaired and guarded by a regression test.
- The36-point cap volume/face error1.63225e-5 failed the1e-5 bound.
  Order54 passes; neither the domain nor tolerance changed.
- The first saved report failed strict replay because tuple metadata
  serialized as JSON lists. Its numerical values and all nine original
  provenance inputs are retained in v1; v2 uses JSON-native metadata.

The source's plane/global values and gradients agree to about3e-14;
high-precision differentiated tensor checks agree to about1.3e-14. The
review's algebra assertions were inspected and replayed by the parent.
Its later symbolic and spectral-method challenges are documented as
independent analytic work, not an independent run of the parent's numerics.

## Next Required Work

Use the evaluated J_F in the region-labelled, jointly regulated cap and
causal fold. The entire modular range is required: atT=arccoth(rx), the
compact-ball argument fails as support reaches the conformal boundary.
Either extend the response with those boundary terms controlled, or
retain the full shared contour before separating limits. Restricting the
goal to the successful early-time domain would not reproduce the diagram.
Beyond that arrival, the invariant can reach Z=-1 and Z<-1 on the initial
slice. The hypergeometric branch that was real analytic on our compact
ball can then have a discontinuity. Do not extend the early-time
algebraic-only formula through that region without the complete kernel.

The previously evaluated bare charge/current remain fixed inputs, not
renormalized entropy coefficients. The full state and same-order ledger,
independent feasibility decision and unfitted total comparison remain
required. No completed selected diagram, full order-G entropy, empirical
signal, new physics or unification is claimed.

## Reproducibility

[Protocol](holographic_bulk_join_protocol_20261004.md),
[argument](holographic_bulk_join_argument_20261004.md),
[independent review](holographic_bulk_join_review_20261004.md),
[script](../scripts/holographic_bulk_join.py),
[tests](../tests/test_holographic_bulk_join.py), and
[report](../data/derived/holographic-bulk-join-v2/report.json) are local.
Report creation is exclusive; replay recomputes all numerical cases and
checks pinned primary sources and provenance. Independent quadratures
use up to32 worker processes with BLAS threads limited to one per worker.

All21 report gates pass. The v1-to-v2 comparison passes the unchanged
replay tolerance;23 entries differ only at floating-point rounding level
(largest absolute change3.96e-16 in a normalized error diagnostic).
The metadata repair changes no physical formula or frozen threshold.
All nine archived v1 input hashes match their original receipts.
Full v2 saved-report replay passes. All486 distinct regression tests
pass:409 holographic,67 entropy and10 citation. The33 new join tests
are included, not added again. All parent command sessions completed;
the independent reviewer finalized and closed. Active-document local
links and all14 current report/primary-source hashes were checked.

Current v2 report SHA256:
`01ab8fbe1700776aeb2e97b3e442827b67cc93d0284d069ac6531b1aa8f5e5de`.
Frozen independent review SHA256:
`186229604cd5963af5b107fa7fc9c4d8e0f020502ddf94c61b433d0da7b76124`.
Preserved v1 report SHA256:
`17324de11e5ba50801620a5d131dd128bd53c31c6f15af2300fdf6bf476929cd`.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_join.py --verify --workers 32
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_entropy*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_citation*.py'
```

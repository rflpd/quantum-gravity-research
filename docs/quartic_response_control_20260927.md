# Local Quartic Axial Response Pilot

## Result And Unresolved Comparison

The local quartic axial ell=2 fundamental-mode derivative is approximately
`d(M*omega)/db1 = 0.07938 + 0.05761i`. This is a numerical result for a
published effective action, not the physical massive-scalar answer or new
physics. The required cubic sector and full scalar-loop matching are absent.

The four smaller-step results have maximum absolute derivative spread
`3.07e-6`. Dividing real and imaginary parts separately by the corresponding
GR frequency parts gives roughly `(0.2124,-0.6475)`. The source reports
`(0.22,-0.64)` in Eq. (19), using its dimensionless epsilon1, called b1 here:
[Cardoso et al. 1808.08962v3](https://arxiv.org/abs/1808.08962v3).
The source equation and response definition were checked online and the
retained PDF/extraction hashes verified before calculation.

The agreement passes the predeclared coarse component tolerance 0.015,
but NOT a nearest-rounding comparison at the printed 0.01 resolution.
`published_printed_precision_match=false` explicitly preserves this failure.
Neither a successful coarse gate nor a stable numerical derivative establishes
that our implementation is correct or the paper wrong. Do not claim an
independent reproduction at printed precision or an author-confirmed error.

## Calculation

The shared GR matching routine now accepts an optional operator and boundary
function; its default result was rerun and remains unchanged. The local
quartic functions use the previously derived fixed-horizon coordinate and
frequency-weight transformation. Numerical outgoing coefficients retain
separate zeroth/first coupling orders and agree with the exact symbolic
recurrence at nonzero positive and negative couplings.

Twelve roots cover b1 = +/-0.001, +/-0.0003, +/-0.0001 with two contour,
boundary and tolerance settings. Every root and residual is retained.
Symmetric differences target the derivative at zero. Solving truncated
first-order equations at finite coupling introduces uncontrolled higher-order
terms; finite-step roots are not complete EFT predictions. The fine-step
spread is empirical, not a certified uncertainty.

| Settings | Step | Real derivative | Imaginary derivative |
| --- | --- | --- | --- |
| base | 0.001 | 0.07938231 | 0.05760768 |
| base | 0.0003 | 0.07938150 | 0.05760786 |
| base | 0.0001 | 0.07938130 | 0.05760677 |
| changed boundary/contour | 0.001 | 0.07938211 | 0.05760782 |
| changed boundary/contour | 0.0003 | 0.07938117 | 0.05760742 |
| changed boundary/contour | 0.0001 | 0.07937856 | 0.05760698 |

## Verification

```
python3 scripts/quartic_response_control.py
python3 -m unittest discover -s tests -p 'test_quartic_*control.py' -v
.venv/bin/python scripts/quartic_gr_global_control.py
```

Twenty focused tests pass. An initial relative-only coefficient test failed
on an approximately zero coefficient at floating-point roundoff; an absolute
1e-12 floor was added while retaining the relative tolerance. No physical
acceptance threshold was changed. The GR benchmark still passes.
The full repository suite was not rerun. Report and dependency hashes:
`data/derived/quartic-response-control-v1/report.json`.

Next: compare against direct integration of the original frequency-dependent
master equation, without the Liouville transformation, and improve horizon
seed order. That will help separate transformation/integration errors from
the unresolved published-coefficient difference. Do not start an observational
fit or combine this coefficient with the heavy-field model yet.

# Lateral Walls Remain Significant

The previous turn made progress by removing the radial wall and bounding
its integration tail. This turn independently tests lateral boundaries
with that decaying kernel and repeats source/projection refinements.

| L,T | Response |
| --- | ---: |
| 3,4 | 4.729343829551397e-5 |
| 6,4 | 3.9369315953744425e-5 |
| 3,8 | 4.644931406082235e-5 |
| 6,8 | 3.6711284504136566e-5 |

Relative boundary changes against baseline are16.7552%,1.78487%,22.3755%
for x, y, joint. All three fail the frozen0.1% sensitivity threshold.

Independent numerical refinements in the joint enlarged box pass:

| Refinement | Relative response change |
| --- | ---: |
| x modes112 to144 | 2.83957e-11 |
| y modes256 to320 | 1.47696e-5 |
| source order64 to80 | 7.04770e-13 |
| projection768 to1024 | 1.70042e-12 |
| radial quadrature192 to256 | 3.31990e-12 |

Intermediate boxes do not have their own complete refinement audits.
These comparisons do not constitute certified error bars. Nonetheless,
the response is not presently boundary independent, and no infinite-AdS
value is accepted. Retain every failed report without fitting a correction.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_join_dn_lateral.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_cap_join_dn*.py'
```

Production exits1 on failed boundary gates. Eleven focused tests pass;
no full-suite claim. Report has14 provenance entries.
Full replay matches all values and provenance, then intentionally exits1
on those same failed gates. All owned jobs are terminal.

Independent Hypatia review confirmed mode scaling and comparison indices
and found no implementation defect. The wrapper tests cover forwarding
and restoration, not the scaling table or gate-index mapping themselves.
The reviewer checked the latter by inspection.

Important interpretation qualification: enlarging the box changes both
the wall and the restricted bottom source data. The source-center closure
has |bx|<=csch(.5)=1.919035 and by between -coth(.25)=-4.082988 and
-tanh(.25)=-.244919. Some centers therefore lie outside T=4, and Gaussian
tails extend beyond every finite box. Do not identify the percentages
above exclusively with reflected-field wall effects. The review's small
Gaussian tail-mass diagnostic is not a response-error bound.

Report: data/derived/holographic-bulk-cap-join-dn-lateral-v1/report.json
SHA256: 3e6ce19b0a767841970c52518f6cc1124d1d865172f3f112aa90bc866f1581e8

## Next Physical Test

The probe is exactly independent of x. Remove the spatial wall using
the continuous x Fourier transform, preserving the y-cap kernel, actual
source weights and decaying radial factor. Translation of each source
in x then cancels from its own quadratic form. This is not permission to
replace source weights by a uniform distribution or average amplitudes
before squaring. Keep the full y covariance and source integration.
The separately documented Fourier normalization and tail bound were
independently checked by Hypatia; the next computation is not yet run.

This remains a covariance-response ledger term, not entropy. The state
dictionary, gravitational join data, selected modular surface term,
actual QES and missing matter remain unresolved. Goal ACTIVE.

# First Q1024 Full-Plane Response Pilot

This turn fixes high-frequency perturbation aliasing and combines the
stable capped source, frequency-scaled eta transform and hybrid radial
moments in an actual Q1024 calculation. The previous tail-feasibility
statement now has a computed truncated response, not just a future cutoff.

"Banded" means partitioned quadrature intervals, NOT a sparse matrix:
all same-band, cross-band, mixed-sign and off-diagonal terms are retained.

| Run | Response |
| --- | ---: |
| Q48 anchor | 3.543393624419622e-5 |
| Q1024 base | 3.543529803829997e-5 |
| Q1024 finer q grid | 3.5435298234307633e-5 |
| Q1024 finer k grid | 3.543529812721978e-5 |

Anchor agreement with the earlier split-fine response is1.16432e-8
relative. Independent q/k refinements change the Q1024 base by
5.53143e-9 and2.50936e-9. All four planned pilot gates pass.

The certified omitted q-tail bound is2.5014710721151294e-8 absolute,
about0.070593% of the base response. This is a bound for the exact
smooth-source momentum tail, NOT total numerical error. The reference
mass report's Q48 failure remains valid; its separate Q1024 bound is
the one used here. No fitted coefficient or correction is introduced.

## Verification and Scope

Two band-grid/configuration tests and three eta-transform tests pass.
Production uses two processes launched with OPENBLAS_NUM_THREADS=4
and OMP_NUM_THREADS=4. The script does not enforce those environment
settings; they are part of the recorded command. Source and kernel
matrices remain dense. No full-suite claim.

Independent Arendt review confirmed measures/reflection factors,
cross-band retention, independent q/k gates and tail-only scope.
The grid tests do not replace full response replay or independently
test every gate construction. Dependency hashes were separately checked:
118 stored provenance entries across the five direct dependency reports
match current files. The combined report contains49 provenance entries.
Full replay exits0 and matches all values/provenance. All owned jobs
are terminal and reviewer closed.

```
env OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 python3 scripts/holographic_bulk_cap_banded_plane.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_banded_plane.py
```

Report: data/derived/holographic-bulk-cap-banded-plane-v1/report.json
SHA256: 20401a3ccb1700c1e2894d04857f00c3b21a20390056bb2af53c75c074da2693

## Still Required

This is not yet a certified total-error response. Refine the source
quadrature, source-transition quadrature, eta transform and low-energy
radial quadrature at Q1024, and combine justified error contributions.
The present separate q/k checks are empirical; no joint check was run.
Sampled helper accuracy does not establish a uniform error certificate.

One propagated contribution has been bounded analytically. For S>=32,
c=2+k^2+d^2/4<=2+S^2/2 and the series kernel error is bounded by
1.2*[B4(S)+(2+S^2/2)B2(S)]. This decreases with S, so evaluate at32.
Using |W|<=M_both, q-domain area(2Q)^2/(2*pi)^2 and the full Gaussian
k integral gives

    error <=1.2*[B4(32)+(2+32^2/2)B2(32)]
           * M_both*(2Q)^2/(2*pi)^2*sqrt(pi)/ell.

Arendt independently checked normalization and monotonicity. AtQ1024
the bound is less than7.646e-12 (also evaluated with30-digit interval
arithmetic and an outward float endpoint). This bounds exact-arithmetic
high-S series truncation in the continuum integral only. It does not
bound floating-point evaluation, the finite quadrature sum, or low-S
quadrature. Keep these errors separate rather than promoting this
small contribution to a total accuracy claim.

After those controls, return this derivative to the same-order ledger
and gravitational join/state-matching task. It remains one prescribed
metric probe, not full join data, selected modular surface/QES/matter
terms or quantum entropy. The full objective remains ACTIVE.

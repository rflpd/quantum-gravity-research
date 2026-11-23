# NS5 Spacelike Correlation Without the Sharp Cutoff Artifact

September30,2026. The full-line elliptic calculation reproduces independent
flat-space and exact zero-frequency benchmarks and passes all16 frozen
checks. Its full report and saved sample arrays replay exactly. The same
five fixed probes remain far below the leading entanglement threshold.
This resolves the previous regulator ambiguity for the retained-field cross
correlation; it does not establish a full string-theory prediction or new physics.

The preceding conversational goal-control turn supplied instructions, not
research progress. This batch implemented and executed the next method,
closed the earlier last-bit replay diagnosis, and changed the next action.

## Same Observable and State

The [method note](ns5_spacelike_resolvent_next_20260930.md) and
[frozen numerical contract](ns5_spacelike_resolvent_numerics_20260930.md)
retain the two-probe geometry, compact switching, five Killing-gap pairs,
ground state and centered scalar A=(dq)^2/2. No fitting or gap search occurred.
For H=-d_x^2+V, V=2f-f^2, write G_zeta=(H+zeta^2)^-1. On x<y,

```text
W_q(t;x,y)/epsilon = integral_0^infinity cosh(zeta t) G_zeta(x,y) dzeta
                    /[pi sqrt(X(x)X(y))],  |t|<y-x.
```

The Euclidean scalar spectral identity fixes the normalization. Positivity
and heat-kernel domination for V>=0 give
0<G_zeta<=exp[-zeta(y-x)]/(2zeta). Together with the finite local G_0 limit,
this yields locally uniform analytic convergence in |Im(tau)|<y-x.
Continuation from positive real Euclidean time fixes the stated spacelike
ground-state kernel. It is NOT a globally convergent cosh operator integral;
coincident and timelike use would be invalid.

The general [static Wick-rotation literature](https://arxiv.org/html/1608.06441v3)
provides context; the comparison argument above establishes the domain used
here, not a blanket application of every theorem in that source. The flat
reference uses the [Bessel-K integral representation](https://dlmf.nist.gov/10.32#E9):
W=K0(m sqrt(d^2-t^2))/(2pi). Both sources were read online, not downloaded
as new local PDFs in this batch.

Left/right decaying solutions are integrated as log derivatives and log
amplitudes. With r_L,r_R their log derivatives, the four cross derivatives are

```text
W_xx' = integral cosh(zeta t) (r_L-f_x)(r_R-f_y) G_q dzeta/pi
W_tt' = -integral zeta^2 cosh(zeta t) G_q dzeta/pi
W_tx' = integral zeta sinh(zeta t) (r_R-f_y) G_q dzeta/pi
W_xt' = -integral zeta sinh(zeta t) (r_L-f_x) G_q dzeta/pi.
```

Here G_q=G_zeta/sqrt(X_x X_y). Epsilon is removed from each displayed
derivative. The complete connected Wick expression is
(W_xx'^2+W_tt'^2-W_tx'^2-W_xt'^2)/(2 Z_A Z_B), integrated over both
spatial bumps. Dropping the mixed squares would change the observable.
The temporal triangle reduction is checked against a separate double-time
integral, including a fixture with all four derivative contributions.

## Results

M coefficients have the common lambda^2 epsilon^2 factor removed.
P_A,P_B below the ratio are the positive spectral partial integrals from
the earlier E,E'<320 calculation, not claimed full local excitation noise.

| Killing gaps | Re M | Im M | abs(M)/sqrt(P_A,partial P_B,partial) |
| --- | ---: | ---: | ---: |
| 0,0 | -0.0812966913 | 0 | 0.000679873 |
| 8,8 | -0.0688490740 | 0.0141848635 | 0.001423479 |
| 16,16 | -0.0409382850 | 0.0176166852 | 0.001925098 |
| 32,32 | -0.00316287762 | 0.00334075109 | 0.000518009 |
| 8,16 | 0.0532403120 | -0.0167482946 | 0.001651858 |

The threshold is ratio>1. The largest value is approximately519 times
below it. All five leading partial-transpose eigenvalues evaluated using
partial noise are positive. Adding omitted positive local noise cannot
turn this leading negative result into a positive witness, provided the
numerical values are accurate. This is strong numerical evidence for these
fixed settings, not an interval-certified theorem about all probes or
all perturbative orders. Entanglement elsewhere is not ruled out.

The new M values differ from the previous symmetric spectral expression
by5.38e-7 to1.80e-6 absolute, compatible with its unresolved spectral tail.
They do NOT reproduce the large, growing imaginary contribution in the
old sharp-square time-ordered expression. The previously predicted cutoff
artifact remains rejected; increasing that cutoff cannot create evidence
for physical entanglement. Earlier failed causality and exact-replay gates
remain recorded in the [original result](ns5_spacelike_harvest_results_20260930.md).

## Analytic Tail and Numerical Error

Invariant Riccati intervals give |r|<=sqrt(zeta^2+1), while 0<f<1.
For zeta>=K>=1, each differentiated integrand is dominated by
C exp(-m zeta)(zeta+4+4/zeta), with m=.12 and
C=1/[2pi sqrt(X(-.20)X(.40))]. Integrating, and using1/zeta<=1/K,
gives the method note's common derivative-tail bound d_K. For zeta<=1,
G_zeta<=G_0, whose scaled value is log(1+exp(-2y))/2; for zeta>=1,
the free comparison supplies the global derivative bound B=9.22186317028.

Since the bumps are nonnegative and normalized, Z_A>=f(-.20), Z_B>=f(.40)
and the total absolute switching weight is1. Propagating the four squares
gives4(2B d_K+d_K^2)/(2 f(-.20) f(.40)) as a conservative absolute M-tail
envelope. This derivation is independent of sampled maxima or measured M.

| Upper integration cutoff | Common derivative-tail envelope | M-tail envelope |
| --- | ---: | ---: |
| 128 | 1.71172e-5 | 0.00228032 |
| 192 | 1.15127e-8 | 1.53370e-6 |
| 256 | 6.98412e-12 | 9.30410e-10 |

These are analytic bounds evaluated in floating point for the exact
retained-field full-line integrand. They are NOT bounds on numerical ODE
or quadrature errors, finite-k corrections, or the entire string spectrum.
Round the last number upward to9.4e-10 when quoting a conservative value.

Observed refinements in complex M, maximum over all five settings:

| Refinement | Maximum absolute shift |
| --- | ---: |
| zeta panel order16 to24 | 2.50e-16 |
| boundary B12 to16 | 3.65e-14 |
| ODE relative tolerance1e-11 to2e-12 | 1.25e-16 |
| spatial order64 to96 | 1.72e-13 |
| time order64 to96 | 8.00e-15 |
| cutoff192 to256 | 0 at stored precision |

Small refinement differences do not prove equivalent all-error bounds.
No interval certification is claimed, nor is a zero stored cutoff change
described as a mathematically zero remainder.

## Verification and Receipts

Each run used1056 elliptic jobs with32 workers and one BLAS/OMP thread,
13,009,146 RHS evaluations. Eight numerical configurations produced40 M
values; no new astronomical data or packages were needed. Largest flat
radial relative error1.57e-13, flat spacelike/derivative absolute error
4.45e-16, zero-frequency/derivative absolute error2.59e-15. All sampled
Riccati invariants and free comparisons pass. Primary sampled largest
cross derivative2.21825 is below the analytic global envelope9.22187.

The main run and full exact report/array replay both exited0. The initial
selected suite passed84 tests in47.348s, including7 new tests. Two further
independent tests cover the complete Wick combination and numerical
integration of the analytic tail envelope; the final suite passes86 tests
in37.147s. An independent80-digit evaluation gives the K256 envelope
0.000000000930409879074384897550349455249883475630565130247751,
confirming the rounded-up9.4e-10 figure. Report, implementation, protocol,
method, parent inputs and saved-array payload hashes were checked after
the replay. Existing upstream integration warning at
ns5_quantum_response_map.py:94 remains visible and is not newly resolved.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_spacelike_resolvent.py --workers 32
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_spacelike_resolvent.py --workers 32 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py'
```

Artifacts in data/derived/ns5-spacelike-resolvent-v1:

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| report.json | 385325 | 44031606e79ef56544d47d00fdfacc5993762f177f7774dd587e54486a0cc325 |
| elliptic_samples.npz | 4845365 | ce52efac383fbf2ec4ae904e6acbb87acd330ad5b61b1eb49d1bce07fe31bb06 |

Canonical array payload SHA256:
fe19f66f4b215de2616c861ae412eccc58defa2a46ba8ce4e2fc45f91b387d42.
Script SHA256:6f1965fc41420259dbac266b9625f14bdb3516fef103602db03c5c9ce04da304.
Frozen numerical contract SHA256:4a26c215ec98cae93047d70a4020f731bcdecd7c654f092c617afe1be9cf3ff0.
All original spectral and diagnostic artifacts are preserved. Nothing deleted.

## Decision and Next Work

Close the sharp-cutoff ambiguity for this fixed cross observable. Do not
launch more radial precision grids or optimize gaps as a substitute for
the next physical limitation. The single tensor field is not automatically
the total gravitational fluctuation of string theory. Other massless fields
can contribute at the same perturbative order; large k alone does not
justify removing them. The next bounded task is a source-qualified
multi-field audit, starting with the toroidal NS-NS scalar sector and
explicitly separating its leading Gaussian contribution from quantum closure.

The [next field-content contract](ns5_field_content_next_20260930.md)
states the derivation, conditional multiplicity prediction and falsifiers.
All launched processes are terminal. The broad goal remains active.
No new-physics or full-string claim is made.

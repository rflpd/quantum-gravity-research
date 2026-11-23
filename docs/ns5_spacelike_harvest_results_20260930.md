# NS5 Spacelike Probe Results and Cutoff Failure

September 30, 2026. The fixed five-setting two-probe calculation has
finished. Seventeen of eighteen qualification checks pass, but the
signed causal-correction check FAILS. No entanglement is established.
A separately derived, pre-result asymptotic coefficient predicts the
cutoff artifact, including its sign reversal, within 0.073% in all five
settings. This is a reproducible regulator consistency result, not a
discovery of quantum gravity or a physical violation of causality.

The first full replay FAILED its exact report comparison. The completed
diagnostic replay identifies roundoff-scale differences in six complex
samples of one derivative array, at one energy. All scientific checks
have identical outcomes. Do not describe the main batch as exactly
reproduced; the underlying cause of the last-bit differences is not proven.

## Fixed Experiment

The [scientific protocol](ns5_spacelike_harvest_protocol_20260930.md) and
[numerical supplement](ns5_spacelike_harvest_numerics_20260930.md) were
frozen before the run. Both normalized spatial bumps have half-width
0.12, centers xA=-0.08 and xB=0.52; the common temporal bump has center
0.38 and half-width0.12. Their support closures have a strict spacelike
margin0.12 in the conformal exterior coordinates. Gaps below are in
Killing-time units, not equal central proper-time gaps.

Each main run solves1200 radial equations with32 process workers and one
numerical thread each, totaling284,485,092 RHS evaluations. Three bases
are used: coarse300 energies atB16, fine450 energies atB16 andB12. Both
receivers and spatial orders64/96 are sampled. Fine basis:864 open-channel
mode samples including the subgap horizon sector. Four complete spectral
squares have per-mode cutoffs128,192,256,320. There are14 numerical
configurations and70 response rows for the five fixed gap pairs.

The observable is the leading centered scalar
`A=R+2 box(phi)=(dq)^2/2` of the retained model, not the full metric,
not all NS5 quantum fields and not a constructed experimental probe.
The reference state is the retained exterior ground state. No radiation
state or globally regular horizon state is inferred.

## Main Findings

Define `r=|M|/sqrt(P_A P_B)`. At leading perturbative order, r>1 is
necessary and sufficient for the relevant negative partial-transpose
eigenvalue. The largest square gives:

| Gaps | P_A | P_B | r using spacelike symmetric expression | r using raw cutoff time ordering |
| --- | ---: | ---: | ---: | ---: |
| 0,0 | 394.195889 | 36.2725853 | 0.000679883 | 0.460071 |
| 8,8 | 162.707649 | 14.9878769 | 0.00142346 | 0.895917 |
| 16,16 | 76.3883402 | 7.01632923 | 0.00192502 | 0.905262 |
| 32,32 | 29.3739705 | 2.68515453 | 0.000518069 | 0.380582 |
| 8,16 | 162.707649 | 7.01632923 | 0.00165181 | 0.978411 |

Every reported apparent leading negativity is zero, including the raw
cutoff values. The near-threshold raw0.978411 is NOT promising physical
entanglement: almost all of it is the failed causal correction.
The spacelike expression is also not an accepted full-theory prediction
until its tail and approximation uncertainties are established. Within
these computed finite domains, all five settings are unpromising.

The unsigned ordering defect passes: worst value3.25796e-5 of
sqrt(P_A P_B). But the SIGNED time-order correction reaches0.97840996,
against the frozen0.001 limit. Merely comparing two Wightman orderings
would therefore have missed the dominant failure. The run exits1 with
`Harvest qualification gate failed; artifacts retained`, as intended.

## Checks That Pass

The following observed numerical errors are not total-theory error bars:

| Check | Largest error |
| --- | ---: |
| Incoming-channel flux | 1.09859e-9 |
| Subgap reflection probability | 4.44089e-16 |
| Quadrature moments | 1.88738e-15 relative |
| Energy refinement, all response terms | 9.71918e-11 in witness scale |
| Boundary refinement, all response terms | 1.62818e-10 in witness scale |
| Spatial refinement, all response terms | 2.65033e-9 in witness scale |
| Time-order refinement | 1.15376e-12 in witness scale |
| Half-line kernel interpolation | 8.74172e-13 absolute |
| Independent time-triangle algebra | 1.19910e-14 absolute |

Witness scale means sqrt(P_A P_B), not the ungapped variance. The parent
g=0 variance on its own archived nodes is recovered exactly. Positive
weights/noise, both Gram bounds and the zero-gap control pass. The
classical shared local-rotation mixture has minimum partial-transpose
eigenvalue0.000254801 and zero negativity. This excludes no general
alternative-gravity model; it is a restricted classical-surrogate control.

From cutoff256 to320, the largest local P drift is0.000846706 in witness
scale, the largest Q drift0.00254684, the largest symmetric M drift
4.57383e-7, but the time-ordered M drift is0.19561156. Good quadrature
convergence at a fixed cutoff does not cure a wrong cutoff limit.

## Predicted Failure Mechanism

The [cutoff hypothesis](ns5_harvest_cutoff_hypothesis_20260930.md) was
written while the main job was still solving modes, before the response
report existed. No coefficient was fitted to those responses. It uses
the leading traveling-wave approximation to predict

```text
exp[-i(gA+gB)t0] M_T(Lambda)
  = i Lambda F_(gA+gB)(0) D/(4 pi^2 Z_A Z_B) + subleading terms,

D = integral dx dy b_A(x)b_B(y) / [X(x)X(y)(x-y)^2].
```

Spatial supports are disjoint, so D is nonsingular and positive.
D=0.4097015285263. An independent Fourier calculation gives the absolute
first moment `-2D=-0.8194030570526`, agreeing within9.33e-15 relative.
The vanishing zeroth and second cross moments do not eliminate the
absolute-first moment introduced by the square cutoff's corners.

The Fourier identity can be checked without guessing a distribution:
`integral |k| exp(-eta |k|) exp(i k z) dk
=2(eta^2-z^2)/(eta^2+z^2)^2`, which tends to `-2/z^2` for nonzero z.
Our separated supports avoid z=0 throughout the corresponding integral.

Phase-removed imaginary slopes between cutoffs256 and320:

| Gaps | Predicted slope | Observed slope | Relative discrepancy |
| --- | ---: | ---: | ---: |
| 0,0 | 0.171819465 | 0.171695714 | 0.072024% |
| 8,8 | 0.138205163 | 0.138138973 | 0.047893% |
| 16,16 | 0.065512983 | 0.065540283 | 0.041672% |
| 32,32 | -0.0105641215 | -0.0105674587 | 0.031590% |
| 8,16 | 0.103289947 | 0.103269843 | 0.019464% |

All pass the separately frozen2% prediction tolerance. Earlier cutoff
intervals are retained in `cutoff_audit.json`, not discarded. The signed
artifact grows with the cutoff rather than tending to zero. It originates
in applying a sharp per-mode restriction to a time-ordered quadratic
observable. It does not prove that the correctly defined local observable
is divergent. Nor may we subtract the fitted/derived linear term and call
the remaining constant physical without specifying a valid prescription.

This is a technical consistency constraint on our calculation. Spectral
cutoff causality concerns are established prior art; novelty of this
specific coefficient beyond its application here has not been established.

## Verification and Receipts

The focused two-probe suite passed9 tests; the cutoff audit suite passed3.
The full selected suite then passed77 tests in76.171 seconds. The existing
upstream `ns5_quantum_response_map.py:94` integration warning remains
visible; its separately documented audit is not replaced here.
The cutoff-audit report replay exited0 and matched exactly.
Main whole-report replay: FAILED with `Harvest report replay differs`.
It stopped before its mode-array comparison. Input/script/protocol hashes,
the auxiliary control calculations and kernel tables reproduce exactly.
Recomputing the five fine-cutoff320 responses from the original saved
mode archive also matches exactly. The completed full diagnostic replay
captures the differences without modifying the original artifacts.

Of19 archived arrays,18 match exactly. In `hx_0_96`, six samples in
column50 differ, at spatial indices9,34,54,63,76,92. The maximum absolute
difference is2.7755575615628914e-17. These belong to the E=1.1915350034651,
B16 radial solution (metadata index343). Its sample hash changes; all
other1199 radial metadata records match. There are15 recursive report
differences, including the two hashes. Largest response-component shift
is2.7755575615628914e-17; all P,Q,M_T, negativity values and gate outcomes
are unchanged. Both runs pass17 checks and fail the causal check. This
diagnosis closes the numerical-impact investigation, not the failed exact
replay gate. No further1200-mode repeat is justified just to chase a bit.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_spacelike_harvest.py --workers 32
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_spacelike_harvest.py --workers 32 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_harvest_cutoff_audit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_harvest_cutoff_audit.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py'
```

Artifacts in `data/derived/ns5-spacelike-harvest-v1`:

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| report.json | 366557 | f9c064f35c71ed0e4147a28927ed493f1a1fdc7bb78ebe05d91fd38a7e4fd5fd |
| fine_modes.npz | 8467055 | 454502f1dcce25a5b32021343aad49138b673942bd6ed58d2fff20ad31460966 |
| cutoff_audit.json | 6951 | 5e36d5e0bda15302738076d42c2f4188ae513ef1621a83178317f28278a878f5 |
| replay_diagnostic_report.json | 366556 | 30b47af7e273341d7b896b5954a7612653f85afe3362ff7a4bc3cf25ffc3a3aa |
| replay_diagnostic_modes.npz | 8467058 | fd210eb7c2b72235de1efab793cf1c689e6bd161798d053ed656600aa4db55ce |
| replay_differences.json | 6900 | 57711a2c5d3c3d14f77339facdd928278f12a38094fc65415fe5645fbeda8745 |

Main canonical array payload SHA256:
`49fd22e782ccaa1001fd0f1c2831b162b05580d6429ca26a6f61d12cdd3c9229`.
Reports pin their scripts, protocols, source receipts and parent inputs.
No additional PDFs were downloaded in this batch. Nothing was deleted.

## Decision and Next Work

Reject the sharp-square time-ordered output as a physical entanglement
witness. Preserve the failed gate and its successful analytic diagnosis.
Do NOT increase the cutoff until the artifact crosses an entanglement
threshold, adjust gaps, or relax the causality tolerance.

The [next bounded task](ns5_spacelike_resolvent_next_20260930.md) is to define the composite cross correlator with a
locality-compatible distributional/point-splitting prescription, then
challenge it against the same spacelike identity. A pair-energy or smooth
regulator is only a candidate until its limit is justified; do not assume
changing regulators by itself fixes the physics. Reuse the modes where
valid, and derive a full-tail bound for the finite, spacelike expression
before making a certified exclusion for these five settings. No indefinite
detector optimization follows from this negative qualification batch.

At cutoff320, even the nominal receiver derivative-expansion condition
requires `k >> 255163` because `Emax^2/f_min` is about255163. There is no
finite-k error certificate, closed full NS5 quantum sector, assigned
physical epsilon, operational apparatus, or perturbative remainder bound
here. These remain requirements of the broad goal, not details a passing
numerical suite can supply. The goal stays active.

Bounded prior-art search found established black-hole harvesting
([BTZ study](https://arxiv.org/abs/1712.10018)) and gravitational-vacuum
harvesting ([linearized gravity study](https://arxiv.org/abs/2210.14921));
these are abstract-level scope checks, not locally reproduced studies.
The recently read [temporal-profile optimization preprint](https://arxiv.org/html/2604.06303v1)
shows why profile optimization is a possible later method, but also warns
that amplified results require stronger perturbative control. Its
Minkowski linear-field implementation is not an NS5 result. Absence of an
exact match in a short literature search is not evidence of novelty.

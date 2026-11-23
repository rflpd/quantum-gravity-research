# Plane-Wave Mode And Scalar Vertex Results

The fixed pre-caustic mode and separated-vertex batch passes. The relative
polarization dependence has an independent Gaussian derivation, and a known
quartic-curvature amplitude provides a promising matching check. This is
progress on a calculational prerequisite, NOT a new effect, final theory,
observed birefringence, full causal susceptibility or black-hole QNM result.

## Inputs And Scope

Contract: `docs/plane_wave_vertex_contract_20260918.md`, SHA256
`4b6cc895ed1ce98d9c809c41a6d8b058a06895cb54e48f776719f0739fda228f`.
Configuration: `config/discovery_plane_wave_vertex_v1.json`, SHA256
`c558f9e3762f49dff2b864031657a6528277a8ccc6f44a3b9047fa8420142260`.
All pinned dependencies and the frozen parent/register pass verification.
One massive minimally coupled real scalar is the intended eventual loop
model; this batch derives its relative vertex, not a state-specific kernel.

Coordinates `(u,v,x,y)`, metric `ds^2=2du dv+E1^2 dx^2+E2^2 dy^2`,
`Ei''=-Hi Ei`, `Ei(0)=1`, `Ei'(0)=0`. Positive Hi uses cos, negative Hi
uses cosh. Restrict to the first Rosen patch, before any positive-Hi cosine
vanishes. Tidal eigenvalues in the numerical ledger are dimensionless.

## External Mode

With `A=1/sqrt(E1 E2)`, `Oi=Ei'/Ei`, `P:P=2`, the nonzero contravariant
components, after factoring out `exp(i omega v)`, are

```text
h^ij = A Pij/(Ei Ej)
h^vv = -i A sum_i(Pii Oi)/omega.
```

The candidate is drawn from Stanley-Hollowood arXiv1106.4675v2 Eq.2.6.
The implementation independently constructs the metric connection and
Riemann tensor, differentiates the mode, then computes trace, divergence,
norm and the full `Box h^ab + 2 R^a_c^b_d h^cd` operator. It does not
replace the wave equation with only a geometric-optics transport test.

For Ricci-flat `H=(0,0),(1,-1),(-1/3,1/3)`, both polarizations,
`u=0,0.3`, `omega=1,5`, all 24 cases pass at 60 decimal digits.
Maximum full-mode/geometry absolute error: `1.2446031e-60`, against the
fixed `1e-45` tolerance. The norm is `2 A^2`. Removing h^vv fails four
mandatory nonzero-h^vv controls and four additional u=0 wave-equation
controls. Its value can vanish at u=0 while its derivative still matters.
No vacuum mode equation is asserted for the non-vacuum isotropic control.

## Independent Vertex Derivation

Observer `u=0`, source `u'=-t`. Define Jacobi functions

```text
ai = sin(sqrt(Hi)t)/sqrt(Hi), or sinh(sqrt(-Hi)t)/sqrt(-Hi)
bi = cos(sqrt(Hi)t), or cosh(sqrt(-Hi)t)
di = t/ai, Di = bi di, Oi' = Hi ai/bi
T = t/[2 omega xi(1-xi)], T1=T xi, T2=T(1-xi).
```

The Hi=0 limits are `ai=t, bi=1`. Mixed derivatives of the scalar phase
`exp[i sigma/(2Tj)]`, with
`sigma=t(v-v')+sum_i Di(xi-xi')^2/2`, give the polynomials

```text
Mac(Tj) = -i Da delta_ac/(2Tj) + Da Dc xa' xc'/(4Tj^2)
Mav(Tj) = -t Da xa'/(4Tj^2).
```

Contract the product of these polynomials with observer P and the source
spatial tensor `Qcd/(bc bd)` plus source `h^vv/A=-i sum Qcc Oc'/omega`.
The normalized transverse Gaussian covariance is
`<xa' xb'> = 2i T xi(1-xi) delta_ab/Da`. Evaluate its second and fourth
moments without inserting the reduced vertex as an input. Define the
relative kernel by multiplying this expectation by `-4T^2`.

Independently reducing the contractions uses
`di/bi - t Oi' = bi di`, a consequence of `bi^2+Hi ai^2=1`, and yields

```text
K_PQ = (sum_i Pii bi di)(sum_j Qjj bj dj)
       + 2 sum_ij Pij Qij di dj.
K_cross,cross = 4 d1 d2
K_plus,plus = (b1 d1-b2 d2)^2 + 2(d1^2+d2^2)
K_cross,plus = K_plus,cross = 0.
```

Without the longitudinal source term the second trace factor is instead
`sum Qii di/bi`: it cannot be dropped in the curved vertex. The apparent
smallness of h^vv is offset by scalar phase derivatives.

Source measure `b1 b2`, external amplitude `1/sqrt(b1 b2)`, two scalar
Van Vleck factors `d1 d2`, and the Gaussian determinant combine to leave
`sqrt(d1 d2)` in the relative proper-time integrand. This is distinct from
the polarization vertex K. Its constant flat limit is fixed as `4 delta`,
consistent with the previous explicitly separated flat normalization;
this does not prove the intended repair to any printed source equation.

All 144 polarization entries (four H choices, three t, three xi) agree:
maximum scaled residual `7.6278233e-61`. An independent 4x4 Gauss-Hermite
evaluation after transverse `pi/4` contour rotation agrees to `1.1283583e-15`
(fixed double-precision tolerance `1e-11`). This rotation is only justified
for this pre-caustic Gaussian polynomial; it is NOT a global proper-time
contour or state prescription.

## Exact Small-Separation Expansion

Fraction arithmetic multiplies
`di=1+Hi t^2/6+7Hi^2 t^4/360` and
`bi=1-Hi t^2/2+Hi^2 t^4/24`. Including `sqrt(d1 d2)` gives:

| H | Polarization | t^0 | t^2 | t^4 |
|---|---|---:|---:|---:|
| (0,0) | either | 4 | 0 | 0 |
| (1,-1) | cross | 4 | 0 | 1/15 |
| (1,-1) | plus | 4 | 0 | 11/15 |
| (-1/3,1/3) | cross | 4 | 0 | 1/135 |
| (-1/3,1/3) | plus | 4 | 0 | 11/135 |
| (1,1) | either, algebra only | 4 | 2 | 17/30 |

All off-diagonal entries vanish. The t^2 term is `Ruu delta`, matching a
necessary subtraction structure but not deriving all local contact terms.
Sixteen matrix-entry series cases include 32 small-t checks at .01 and
.005. Maximum `|exact-through_t4|/t^6` is 0.120902, below the fixed diagnostic
ceiling 10. This is not a rigorous remainder bound or full EFT error bar.
The ratio 11 was anticipated before the contract, not a blind discovery.

## Published Matching Lead

[Bern, Kosmopoulos and Zhiboedov, arXiv2103.12728v2](https://arxiv.org/html/2103.12728v2),
Eqs.66-67, 84, 92-93 and footnote 7, provide a real-scalar amplitude check.
Writing their common factor as `Q=(kappa/2)^4/[(4pi)^2 m^4]`, they give
`beta_plus/Q=1/6300`, `beta_minus/Q=1/7560`. Thus our arithmetic finds
`beta/Q=11/75600`, `beta_tilde/Q=1/75600`, and ratio 11. Their action
convention gives coefficients `11/(9676800 pi^2 m^4)` and
`1/(9676800 pi^2 m^4)` multiplying `(R.R)^2` and `(R.*R)^2` respectively.
This agrees with our relative ratio. It does not yet establish the absolute
phase coefficient: explicitly vary these invariants on the plane wave next.
Only selected primary HTML sections were read; no PDF retained, amplitude
reproduction, source-file hash or full-paper audit. Transcription and scope
are recorded in `data/index/plane_wave_vertex_sources_v1.json`.

## Verification And Artifacts

Code `scripts/plane_wave_vertex.py`, SHA256
`f1ec64af542686b3acede296e9847015e788f507a7466cb063e5b743b85f50dd`.
Ledger `data/derived/plane-wave-vertex-v1/vertex_20260918T181904987674Z.json`,
SHA256 `9fc9c6914750d36db8465ac88db597b48f257aa02b57022b3076e1d133624cd5`.
195,179 bytes, one worker, 2.396509 s arithmetic. All 184 fixed rows pass
(24 mode, 144 vertex, 16 series). First run successful; no numerical or test
failure hidden. Eleven new tests pass in 2.683 s; **270 main tests pass in
10.570 s**. Separate ringdown/native suites not rerun. Same-code scientific
fields replay exactly; that is reproducibility, not external replication.

```sh
.venv/bin/python scripts/plane_wave_vertex.py --run
.venv/bin/python -m unittest discover -s tests -p 'test_plane_wave_vertex.py' -v
.venv/bin/python -m unittest discover -s tests -v
```

Logs: `data/verification/discovery_plane_wave_*20260918.log`. Browser access
to 2205.01655v3 HTML returned an internal error; no source content was used.
No new retained acquisitions; counted total remains **2,173,319,389 bytes**.
No QNM solves, observations, fits, packages, author code, paid work, outreach
or deletion. A single worker is sufficient for this seconds-long arithmetic.

## Next Gate

Derive the principal quadratic variation of the two quartic invariants and
Einstein kinetic term in the same metric/phase conventions. Compare absolute
low-frequency coefficients, not just a ratio. Then address omitted curvature
operators, state, local contact terms and a global causal contour before any
mixed-tidal proper-time integral. Nothing here licenses a global black-hole
frequency shift or a claim to have violated GR. Broad goal stays ACTIVE.

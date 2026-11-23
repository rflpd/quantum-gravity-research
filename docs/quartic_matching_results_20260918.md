# Quartic-Curvature Phase Matching

The two absolute local principal-symbol coefficients match exactly between
our separated-vertex expansion and an independently varied published R4
action. This resolves the specific low-frequency normalization check, not
the whole curved kernel. These are known one-loop coefficients, not a new
interaction, observation, complete quantum-gravity theory or GR violation.

## Source Verification

[Bern, Kosmopoulos and Zhiboedov, arXiv2103.12728v2](https://arxiv.org/abs/2103.12728v2)
is now retained: 2,843,734-byte PDF, SHA256
`6e6886c133700117d76eefc4d5f0f3fdfa28cb08f3140b24718eea25313ca3ff`.
PDF Eqs.3.1,3.2,3.19,3.27,3.28 correspond to HTML Eqs.66,67,84,92,93.
The coefficient and real-scalar conventions agree with our earlier selected
HTML transcription. PDF page images 35,39,40 were inspected. Coefficients
are inputs; we did not reproduce the authors' four-graviton amplitude.
See `data/index/quartic_matching_sources_v1.json` for exact source scope.

Write the local quartic Lagrangian as

```text
L4 = c C^2 + d Cdual^2
C = R_abcd R^abcd, Cdual = R_abcd (*R)^abcd
c = 11/(9676800 pi^2 m^4)
d =  1/(9676800 pi^2 m^4).
```

Conversion from the source's canonically normalized graviton uses
`kappa^2=32pi G`, `g=eta+kappa h_canonical`. Here h denotes the metric
perturbation itself. The source's Einstein sign is paired with its opposite
metric-signature convention; in our (-+++) convention the Einstein action
is `+R/(16pi G)`. The quartic invariants and coefficients are unchanged by
the overall metric-signature flip. This batch does not infer a new sign for
every intermediate nonlocal source convention audited earlier.

## Tensor Calculation

At a point on the reference ray use null coordinates `g_uv=1`, `g_xx=g_yy=1`.
Orient `epsilon_uvxy=+1`; the Lorentzian dual obeys `**R=-R` on a two-form
pair. Construct full Riemann tensors with antisymmetry, pair exchange and
Bianchi identities, not just a pre-contracted polarization formula:

```text
Background B_uiuj = Hij,  H=diag(h,-h)
Leading perturbation D_vivj = omega^2 Pij/2.
```

Other entries follow from the Riemann symmetries. Both tensors are Ricci
flat. Each separately has C=Cdual=R3=0. For an amplitude psi and
P_cross=[[0,1],[1,0]], P_plus=diag(1,-1), the first invariant variations are

```text
                   delta C                 delta Cdual
cross                   0                  8 h omega^2 psi
plus              8 h omega^2 psi                 0.
```

Changing orientation changes the sign of delta Cdual but not its square.
Since the background invariants vanish, only their first variations squared
enter the highest-derivative quadratic R4 action. Thus

```text
L4_cross^(2) = 64 d h^2 (partial_v^2 psi_cross)^2
L4_plus^(2)  = 64 c h^2 (partial_v^2 psi_plus)^2.
```

Exact rational contractions also verify this polynomial at amplitudes
-2,-1,1,2 and after rational orthogonal screen rotations. Both background
and polarization tensors are rotated; this checks covariance, not just
relabeling a diagonal coefficient. In the aligned polarization basis the
off-diagonal entries vanish.

## Einstein Normalization And Phase

The principal Einstein quadratic action for a TT metric perturbation is
`L_EH^(2)=-partial h_ab partial h^ab/(64pi G)`. A polarization of norm
`N=P:P=2` therefore has Euler variation `N Box psi/(32pi G)`. This norm
division is essential. Varying `B (partial_v^2 psi)^2` contributes
`2 B partial_v^4 psi`, with B=64d h^2 or 64c h^2 above.

Use `psi ~ exp[i omega(v+theta(u))]`, and the earlier convention
`n_eff=1+2 theta'`. To leading eikonal order,
`Box psi=-omega^2 (n_eff-1) psi`. The resulting local phase coefficients are

```text
(n_eff-1)_cross = G h^2 omega^2/(4725 pi m^4)
(n_eff-1)_plus  = 11 G h^2 omega^2/(4725 pi m^4).
```

These expressions refer to this affine-coordinate phase convention, NOT
automatically a laboratory refractive index, coordinate-time damping rate,
detector strain shift or black-hole quasinormal frequency.

The independent previous vertex expansion had t4 coefficients
`a_cross=h^2/15`, `a_plus=11h^2/15`. For its LOCAL Taylor term only,

```text
lim_epsilon->0+ integral_0^infinity t exp[-(epsilon+i z)t] dt = -1/z^2
z=m^2/[2 omega xi(1-xi)]
integral_0^1 xi^4(1-xi)^4 dxi = 4!4!/9! = 1/630.
```

Together with the previously separated flat normalization this gives
`delta n_eff = G a omega^2/(315pi m^4)`, exactly the coefficients above.
No full proper-time kernel was integrated. Extending a local Taylor term
under an Abel regulator is an asymptotic coefficient match, not a proof of
the global contour, state or nonlocal answer. No factor was fitted.

## What This Does Not Establish

The principal cubic contraction `tr[(B+psi D)^3]` vanishes in these fixed
null-frame tests. That does NOT establish that all R3/m^2 corrections vanish:
subleading derivatives, metric variations, background gradients and terms
discarded by the Penrose/eikonal approximation have not been varied here.
In particular, this leading R4 calculation cannot be presented as the entire
leading heavy-mass correction to a real black hole.

The intended overlap needs at least weak curvature relative to m^2,
short wavelength relative to curvature, and a local expansion with
`eta=omega sqrt(|h|)/m^2` small. Loop perturbativity and accumulated-phase
errors need separate control. These qualitative conditions are not yet a
rigorous full-EFT error envelope. We have not specified a global quantum
state, derived all local contact terms, or proved the full off-shell curved
Ward identity. Higher-order Wilson coefficients and independent UV gravity
terms are not fixed by the retained scalar model.

No inference about observability follows merely from ratio 11. In particular,
rewriting the leading term gives `delta n_cross=G |h| eta^2/(4725pi)`;
the semiclassical curvature and validity domain matter as much as the ratio.
There has been no new observation, fitted anomaly, detector forecast or
claim that this scalar-loop model is the particle content of nature.

## Fixed Checks And Artifacts

Contract SHA256
`44043adcad717163ba49df3f2fccb1b3877309ea27b75f25066acd1c373178bd`;
config SHA256
`c953e1036f442dc333b64e3a4d1353a8caaed47a8d0c199f57d2a5923fba9c18`.
Code `scripts/quartic_phase_matching.py`, SHA256
`1382b67060f4d1e1ac937b3591167509dfc6232883a2ea9f3541db7ec804b1f1`.
Science ledger
`data/derived/quartic-matching-v1/matching_20260918T182930501969Z.json`,
SHA256 `d2c10d7904302f5da75f02478f422ea5a1025608a022de24d30185ba03138e95`.
16 fixed settings: h=0,1,-1,1/3; rotation cos/sin=(1,0),(3/5,4/5);
omega=1,2. Each includes two polarizations, 2x2 phase matching, tensor
controls and eight amplitude checks (128 total). Incorrect norm and dual
normalization controls fail at nonzero curvature. All exact checks pass.

Ledger 76,298 bytes, 5.358944 s including source validation, one worker.
First run and all nine new tests successful (6.056 s). All **279 main tests
pass in 16.881 s**; separate native/ringdown suites not rerun. Same-code
scientific fields replay exactly; source receipts and frozen dependencies
verify offline. This is local reproducibility, not a second group's full
calculation. No science/test/download failure in this batch.

```sh
.venv/bin/python scripts/quartic_phase_matching.py --verify-sources
.venv/bin/python scripts/quartic_phase_matching.py --run
.venv/bin/python -m unittest discover -s tests -p 'test_quartic_phase_matching.py' -v
.venv/bin/python -m unittest discover -s tests -v
```

Source ledger: `data/derived/quartic-matching-v1/sources_20260918T182915418938Z.json`.
Logs: `data/verification/discovery_quartic_*20260918.log`. New PDF/receipt
bytes **2,844,110**; cumulative counted source acquisition **2,176,163,499**.
Free space checked at 140,278,558,720 bytes before the next checkpoint,
above the 100 GiB reserve. No new modes, observations, fits, installations,
author-code execution, paid work, outreach or deletion. Everything local.

## Next Bounded Question

Determine whether subleading cubic-curvature and beyond-Penrose terms can
compete with the matched R4 phase in a black-hole application. Do not use
the vanishing leading-principal R3 contraction to erase those terms. Either
derive their common-domain hierarchy or keep the physical prediction null.
Only after that should a specified state/contact/causal-contour construction
support any finite-frequency nonlocal integration. Continue the broad goal;
this known-physics match is not the requested remarkable discovery.

# NS5 Spacelike Geometric Probe Test

September 30, 2026. Frozen scientific contract before the two-probe
calculation. Status: derivation and source qualification only; NO computed
NS5 detector entanglement. The continuum variance benchmark is complete,
but noise alone is not an information-sensitive result.

## Question and Limits

Can two initially uncorrelated probes acquire entanglement through local
coupling to the retained NS5 geometric scalar
`A = R + 2 box(phi) = (dq)^2/2` in the specified exterior ground state?
Test a model-specific operational prediction, not the truth of string
theory, many-worlds, or a theory of everything. A positive answer would
still require demonstrating controlled approximations and checking prior
art. A negative answer for these settings is not a universal no-go result.

Use the existing leading retained field and epsilon=hbar/C. Assume two
weak probe couplings of equal strength lambda, initially in their ground
states. This is an explicitly idealized external probe construction; no
physical apparatus that isolates this scalar is yet specified. Do not
identify it with a metric-only detector or the full quantum string state.

## Source Qualification

All four version-pinned PDFs and SHA256 receipts are in
`data/raw/ns5-spacelike-harvest-v1/sources.json`; extracted text is in the
corresponding derived directory. Total source PDFs: 9,326,410 bytes.
Sources were read, not just located by search.

- [Zambianco, Ragula and Martin-Martinez, 2607.13131v1](https://arxiv.org/html/2607.13131v1):
  equations 16-24 give the detector density matrix and centered negativity
  criterion; equation 28 gives the Gaussian energy-density contraction.
  Its finite-dimensional UV conclusions concern Minkowski energy density
  and specified smearing, NOT an established theorem for our NS5 coupling.
- [Ng, Mann and Martin-Martinez, 1805.01096v2](https://arxiv.org/pdf/1805.01096v2):
  section III separates commutator and anticommutator contributions. The
  spacelike simplification and the warning about spectral cutoffs are
  relevant; their linear mode formula is not imported as a quadratic one.
- [Sachs, Mann and Martin-Martinez, 1704.08263v1](https://arxiv.org/pdf/1704.08263v1):
  quadratic detector pairs can have UV problems even when individual
  detector responses are finite. Smooth switching alone is not acceptance.
- [Pozas-Kerstjens, Louko and Martin-Martinez, 1703.02982v2](https://arxiv.org/pdf/1703.02982v2):
  zero-gap limitations are established prior art. Our Gram-matrix control
  below is an elementary consistency check, not a new theorem.

The 2026 paper is a recent preprint. Its presence is a reason to inspect
our observable's singularities carefully, not evidence our result is new.

## Geometry and Detector Conventions

Keep the first receiver at xA=-0.08, introduce xB=0.52, both with spatial
half-width 0.12 and the existing normalized smooth bump. Both switching
functions have t0=0.38 and half-width 0.12. Thus the supports are
`xA in (-0.20,0.04)`, `xB in (0.40,0.64)`, `t in (0.26,0.50)`.
The minimum spatial separation is 0.36 and maximum time separation 0.24:
the support closures are strictly spacelike, with margin 0.12 in the
conformal coordinates `ds^2=L^2 f(x)(-dt^2+dx^2)`.

These two receivers lie in the static exterior, not necessarily in the
earlier anchored finite null diamond. Define
`Zj = integral b_j(x) f(x) dx` and
`O_j(t) = integral b_j(x) :[q_x^2-q_t^2]: dx / (2 Zj)`.
The interaction is `H_I=lambda sum_j a(t) mu_j(t) O_j(t)` in units
hbar=1 for probe evolution, with epsilon retained in field fluctuations.
Normal ordering/centering is with respect to the specified reference
state. A fixed-background scalar counterterm contributes only a local
mean drive at this order; no full interacting renormalization claim.

Probe gaps g_j are conjugate to Killing time t. Equal g_j does NOT mean
equal central proper gaps: `Omega_j,proper = g_j/(L sqrt(f(xj)))`.
Spatially extended two-level probes also need their time-order/covariance
limitations stated. Do not quietly switch to proper-time-identical probes.

The initial five gap pairs are (0,0), (8,8), (16,16), (32,32), (8,16).
No post hoc gap or distance optimization within this qualification batch.

## Spectral Derivation to Implement

Let n=(E,channel), use the FULL subgap and above-threshold spectrum, and
define the symmetric pair vertex with unweighted continuum q amplitudes:

```text
v_j(n,m) = integral b_j(x) [h'_n h'_m + E_n E_m h_n h_m] dx / (2 Zj)
s_nm = E_n + E_m
dmu_nm = dE_n dE_m, with sums over open channels

W_ij(t,t')/epsilon^2 = 2 integral dmu_nm v_i v_j* exp[-i s_nm(t-t')]
```

The factor two is Wick contraction multiplicity, not an extra channel
degeneracy. For `a_hat(nu)=integral a(t0+s) exp(i nu s) ds`, real and
even here, define dimensionless response coefficients with lambda^2
epsilon^2 factored out:

```text
P_j = 2 integral |v_j|^2 a_hat(g_j+s_nm)^2 dmu_nm
Q_j = 2 integral |v_j|^2 a_hat(g_j-s_nm)^2 dmu_nm
M_AB = -2 exp[i(g_A+g_B)t0]
       integral v_A v_B* a_hat(g_A-s_nm) a_hat(g_B+s_nm) dmu_nm
```

P is excitation noise. Q is the corresponding de-excitation response
used for positivity controls. The displayed M uses the exact spacelike
commutator-zero identity. Reverse the Wightman ordering to obtain

```text
M_BA = -2 exp[i(g_A+g_B)t0]
       integral v_B v_A* a_hat(g_A+s_nm) a_hat(g_B-s_nm) dmu_nm.
```

In the untruncated spacelike theory they must agree. At finite cutoff they
need not agree, and agreement alone is not enough: compute the signed
commutator correction in the actual time-ordered Dyson integral,

```text
M_T = - integral a(t)a(t') exp[i(g_A t+g_B t')]
      [theta(t-t') W_AB(t,t') + theta(t'-t) W_BA(t',t)] dt dt'
      / epsilon^2.

M_sym = (M_AB + M_BA)/2
M_T - M_sym = -1/(2 epsilon^2) integral a(t)a(t')
              exp[i(g_A t+g_B t')] sign(t-t')
              [W_AB(t,t')-W_BA(t',t)] dt dt'.
```

Split time triangles or transform this correction analytically; do not
sample the discontinuity with an unexamined rectangular quadrature.
Equal-gap symmetric switching can hide an unsigned commutator integral
by symmetry, which is why the signed correction and unequal-gap case are
required. Strict support separation keeps the exact cross correlation
away from coincidence/light-cone singularities. Individual local noise
still requires distributionally valid smooth smearing and UV control.

The leading partial-transpose eigenvalue is

```text
e_minus = [P_A + P_B - sqrt((P_A-P_B)^2 + 4 |M|^2)]/2
N_leading = lambda^2 epsilon^2 max(0,-e_minus).
```

It is negative exactly when `|M|^2 > P_A P_B`. Do not use
`|M|-(P_A+P_B)/2` unless P_A=P_B has actually been established.
Position-dependent background normalization generally makes them unequal.
Compute the equivalent stable expression near threshold to avoid
cancellation. No claim about a fourth-order eigenvalue inferred from a
density matrix truncated at second order.

## Analytic Controls

Cauchy-Schwarz gives `|M_AB|^2 <= Q_A P_B` and
`|M_BA|^2 <= P_A Q_B`. With zero gaps, Q_j=P_j, and hence the
spacelike leading negativity must vanish. This follows directly from
the positive pair measure, even with different receiver normalizations.
It is a useful mandatory null control and known reasoning, not discovery.

A prescribed classical shared random source with only local probe
Hamiltonians produces a mixture of product unitaries and cannot entangle
initial product probes. A valid positive witness would reject that
restricted surrogate, NOT all semiclassical models or all alternative
gravity theories. Derive an explicit classical-surrogate control.

## Numerical Acceptance and Claim Gates

Reuse the pinned parent modes at the original receiver only where the
energy nodes and normalization agree. New nodes and the second spatial
receiver require actual mode evaluation, not spatial translation of a
background that is not translation invariant. Parent continuum report
SHA256: `5f2f673b1096bc7b8610a68e096651ce30dbebf059bd060c1d0de3f22f544f95`.

Before implementing the run, freeze a numerical supplement specifying
energy panels, cutoff extensions, spatial/time orders and job counts.
Resolve spatial-separation oscillations, not only the one-receiver
variance. Use up to 32 independent radial workers and one BLAS thread
each; retain compact arrays, receipts and failed gates.

Mandatory gates for each fixture:

1. Recover the parent single-receiver g=0 variance on identical nodes to
   relative 1e-10. Check the unequal-noise eigenvalue independently against
   the Hermitian 2x2 block and test both known-sign fixtures.
2. P_j,Q_j nonnegative; both Cauchy-Schwarz inequalities hold within 1e-10
   relative roundoff. Zero-gap leading negativity must be zero within
   1e-10 of max(P_A,P_B).
3. Refine each P and each complex M separately. Differences normalized by
   sqrt(P_A P_B) must be below 1e-3, rather than normalized to the much
   larger ungapped variance. Boundary/spatial/time refinements must each
   be below 1e-5 on that same scale.
4. Both the ordering defect and signed causal correction must be below
   1e-3 sqrt(P_A P_B). If this fails, preserve the failure; do not declare
   entanglement from the spacelike shortcut at that cutoff.
5. Keep numerical refinement evidence separate from rigorous remainder
   control. A positive entanglement claim requires a lower witness bound
   after propagated local, cross, tail, approximation and perturbative
   uncertainties. An unknown full remainder means provisional only.

Require exact report/payload replay and focused regression tests. A
finite-domain negative margin may reject a candidate setting only to
its established uncertainty; absence of a certified full remainder is
not a global no-entanglement proof. If the five fixtures are unpromising,
report that before considering a new physical setup. Do not turn this
into an indefinite detector-parameter scan.

Finite-k string control remains separate: `E^2/(k f_min) << 1`, curvature
and coupling control on the receivers, and the omitted-channel/state
effects must be addressed before promoting any retained-model result.
The source literature does not fill these gaps. No many-worlds assumption
is needed anywhere in this test.

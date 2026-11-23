# Scalar Loop: Independent Normalization And Causal Sign

## Result

The flat tensor response has now been derived locally from a scalar stress
vertex, Wick/Gaussian integration and two-particle phase space. It reproduces
the known spectral density and finite response without fitting a normalization.
This is stronger than comparing implementations of a supplied formula,
but it is **known physics, not a discovery or external independent replication**.
No black-hole response, QNM shift, observational signal or unified theory has
been obtained.

The remaining gate is the curved calculation: external mode normalization,
curved stress vertices, contact terms, state and curvature-operator matching.
The flat result does not authorize replacing k^2 by a curved wave operator.
Previous source discrepancies remain recorded, not silently edited away.

Frozen scope: [contract](scalar_loop_contract_20260918.md),
[configuration](../config/discovery_scalar_loop_v1.json). Cached primary
sources only; no new acquisition. This is an unblinded derivation/verification
batch, not a preregistered discovery experiment.

## Conventions First

Use (-,+,+,+), c=hbar=1, one real scalar of mass m>0 in Minkowski vacuum.
The covariant metric perturbation is h_ab=delta g_ab, not delta g^ab.

```text
delta S_m = +(1/2) integral h_ab T^ab
delta g^ab = -h^ab
H_int = -(1/2) integral_space h_ab T^ab    [spatial TT source]

C_R(x,x') = i theta(t-t') <[T(x),T(x')]>
Fourier transform in time: integral dt exp(+i E t) C_R(t)
delta<T>_nonlocal = +(1/2) C_R * h.
```

The sign follows by expanding `U^dagger T U` to first order with
`U=1-i integral H_int`. The conventional retarded Green function sometimes
defined with `-i theta[ , ]` is **minus** this susceptibility. A name such
as Pi does not specify which object is meant.

For an oscillator with unit transition matrix element and excitation energy
Omega, this convention gives `C_R(t)=2 theta(t) sin(Omega*t)`, hence
`C_R(z)=2 Omega/(Omega^2-z^2)` for Im(z)>0. Three damped time integrals
reproduce that transform. The finite integration endpoint has a separate
analytic tail bound. Positive real frequency has the positive absorptive sign.

Do not claim this resolves every intermediate sign in either source paper.
Our comparison uses the explicit AMP spectral prescription, Eqs. (4.3),
(4.4), (B37a), and its final tensor dispersion relation (4.7). Intermediate
variation notation/signs were read but not fully reconciled here. Invoking
inverse-metric variation alone is not proof that every printed intermediate
equation is consistent. The code sets its convention from the action and
Kubo derivation above.

## Momentum-Space Derivation

Let P be a real symmetric traceless polarization orthogonal to the external
momentum, with P_ab P_ab=2. After Wick rotation and a Feynman-parameter shift,
the projected connected scalar bubble is

```text
B_P(k_E) = 2 integral_0^1 dxi integral d^4l/(2pi)^4
             (P_ab l_a l_b)^2 / [l^2+m^2+k_E^2 xi(1-xi)]^2.
```

The factor 2 is the real scalar's two connected Wick contractions.
The Gaussian measure is `1/(16 pi^2 T^2)` and its fourth moment is
`(delta_ab delta_cd+delta_ac delta_bd+delta_ad delta_bc)/(4T^2)`.
Contracting with P twice gives 4. Two propagator proper times supply the
Jacobian T. Thus

```text
B_P = 1/(8 pi^2) integral_0^1 dxi integral_0^infinity dT T^-3 exp(-A*T)
A = m^2 + k_E^2 xi(1-xi).
```

The tensor-channel coefficient is B_P/(P:P), so its coefficient is
**1/(16 pi^2)**. Both polarizations and rescaling invariance are checked.
The coefficient comes from vertices and measure, not reference fitting.

Remove the constant, k^2 and (k^2)^2 Taylor terms. This is a specified flat
renormalization scheme; it does not determine independent gravitational
couplings. Write b=k^2 xi(1-xi). The subtracted proper-time integral gives

```text
J(b) = -(m^2+b)^2/2 * log(1+b/m^2) + m^2*b/2 + 3*b^2/4
C_T,R(k^2) = 1/(16 pi^2) integral_0^1 dxi J(k^2 xi(1-xi)).
```

Verify J by differentiating three times: `J'''(b)=-1/(m^2+b)`, with
J(0)=J'(0)=J''(0)=0. Continue using `k^2=|p|^2-(E+i0)^2`; above threshold the
logarithm uses its lower lip for positive E, and the conjugate lip for negative
E. The endpoint A=0 is finite because A^2 log(A) tends to zero.

The independent finite parameter integral agrees with `C_T,R=-(k^2)^2 F_T`
from the saved AMP calibration at 19 spacelike, timelike, threshold, cut-lip
and complex arguments. Maximum residual divided by `max(1,abs(reference))`
is **1.875e-51** at 70-digit arithmetic, below the frozen 1e-45 tolerance.
This is internal agreement, not an error-certified physical prediction.
See [AMP, gr-qc/0209075v1](https://arxiv.org/abs/gr-qc/0209075v1), Appendix B,
and [the earlier calibration](retarded_response_results_20260918.md).

The independently derived local coefficients, for j>=3, are

```text
C_T,R = m^4/pi^2 * sum_j c_j (k^2/m^2)^j
c_j = (-1)^j * (j!)^2 / [16*j*(j-1)*(j-2)*(2j+1)!]
c_3 = -1/13440;  c_4 = 1/241920.
```

The first eight match the earlier spectral expansion exactly as rationals.
This does not fix any curvature operator starting at cubic order in h.

## Phase-Space And Ward Checks

With both particles on shell and q=p+p', the two-scalar stress matrix element is

```text
M_ab = -(p_a p'_b+p_b p'_a) + eta_ab (p.p'-m^2)
       + 2 xi (q_a q_b-eta_ab q^2).
```

Direct contraction gives q^a M_ab=0. The last term is the curvature-improvement
contribution in flat space and is removed by the timelike TT projector. Nine
exact checks cover three momentum pairs and xi=0,1/6,1, including non-rest
frames. This is conservation on the physical cut, not the full off-shell curved
Ward identity, which also needs contact terms and background stress variations.

In the pair rest frame, contraction with P reduces to 2 P_ij p_i p_j.
Let `beta=sqrt(1-4m^2/s)` and `p^2=s/4-m^2`. Then

```text
angular mean of |P:M|^2 = 16 p^4/15
integrated two-body phase space = beta/(8 pi)
identical real-scalar state factor = 1/2!

W_P(s) = beta p^4/(15 pi)
W_T(s) = W_P/(P:P) = beta p^4/(30 pi)
rho_T(s) = W_T/(2 pi) = beta p^4/(60 pi^2)
Im C_T,R(s) = pi rho_T(s) = s^2 beta^5/(960 pi).
```

Support is zero for s<=4m^2. Six phase-space cases match the reference density
with maximum absolute residual 1.82e-71. The m->0 cut limit at fixed s>0 is
`rho_T=s^2/(960 pi^2)`; a massless subtracted real response needs separate
treatment and is not implemented. The off-shell spin-2 projector is not a
claim of five propagating polarizations of an on-shell massless graviton.

For our h convention, `delta G_ab=-Box h_ab/2` in flat TT gauge. Combining
Einstein's equation with the Kubo response gives the nonlocal terms

```text
Box h = -8 pi G C_T,R * h + local terms
k^2 - 8 pi G C_T,R(k^2) = 0
      = k^2 [1 + 8 pi G k^2 F_T(k^2)]   [local fourth-order term omitted].
```

The last form matches reference Eq. (4.7) with its independent local coefficient
set to zero. The absorptive contribution has magnitude
`8 pi G Im C_T,R = G s^2 beta^5/120`. This is a response coefficient for
timelike momentum, not a decay rate for an on-shell flat massless graviton.
At the physical s=0 pole the scalar-pair cut is closed.

## Curved-Source Implications

The beta^5 threshold and absolute flat stress normalization are reproduced
by our own derivation routes. In the source's effective phase convention
`n_eff=1+2 theta'`, the flat nonlocal shift inferred above is
`delta n_eff=8 pi G C_T,R/omega^2`, with absorptive part
`G s^2 beta^5/(120 omega^2)`. This supports the preceding shape audit.

It does **not** establish a full curved formula. A normalization can move
between a four-index kernel's definition and its prefactor; only their product
is fixed by the flat result. Curvature-dependent terms vanishing in flat space
remain unconstrained. Do not just drop the printed 1/16 and declare repair.

One additional conditional check concerns the constant flat kernel. Changing
t to -t on the negative half of the stated contour gives

```text
J_full = J_half - J_half* = 2i Im(J_half)
delta n = -G/(2pi) J_half
Im(delta n) = iG/(4pi) J_full.
```

Equation (4.10) prints iG/(2pi), a factor 2 against (3.38) in this test.
The retained PDF page-19 image was checked. This is an additional
**conditional arXiv-v2 consistency issue**, not an author-confirmed correction
or a statement about the unavailable journal PDF. Source:
[Stanley and Hollowood](https://arxiv.org/abs/1106.4675v2).

Affine phase index and laboratory refractive index must not be equated without
fixing null-coordinate normalization. From `h~exp(i omega theta u)` and
n_eff=1+2theta', probability changes as
`|h|^2~exp[-omega Im(n_eff) u]`. Coordinate time requires du/dt. No
astrophysical damping time or curved conjugate-point contour is certified.

## Verification

- **47 fixed scientific checks pass:** two Gaussian normalizations, nine
  on-shell Ward checks, 19 parameter integrals, eight series coefficients,
  six phase-space cuts and three causal-sign controls.
- All **259 main tests pass in 8.062 s**. Eleven added tests passed first run;
  no failed implementation/science case. Separate native/ringdown suites were
  not rerun. Same-code replay is not external replication. One documentation
  patch was rejected for a missing patch marker before any file changed;
  the corrected patch does not affect the scientific result.
- Ledger: `data/derived/scalar-loop-v1/normalization_20260918T175707849918Z.json`;
  SHA256 `3f1524e393fd0be9146951f8162d680f87f16295420e6440922cbcc21e3d7401`.
- Code SHA256 `d77f964e19af603fbb21981d0c368447eb2e62df3346b98e0782646c71551e16`.
  One worker, 3.836584 s arithmetic excluding imports; 30,971-byte ledger.
- Zero acquired bytes; counted total **2,173,319,389 bytes**. Cached sources
  and dependencies checked; parent/register unchanged. No observations, QNM
  solves, fits, installs, outreach, author-code execution, paid work, deletion
  or background science job.

Reproduce:

```bash
.venv/bin/python -m unittest discover -s tests -p test_scalar_loop_normalization.py -v
.venv/bin/python scripts/scalar_loop_normalization.py --run
```

## Next Work

Derive the **curved external modes and scalar vertices** in a plane-wave
background with a tractable scalar Green function. Track the subleading h^vv
component and the full polarization inner product. Check the flat limit
established here and derive the coincident/local subtraction structure.
Do not identify a local phase shift with a global QNM shift.

Before mixed-tidal integration, require a state and conjugate-point contour,
an applicable Ward identity, control of the retained curvature order, and a
distinction between the Penrose approximation and the full black-hole problem.
The classical mode/gauge paper 2509.03598v1 is a method lead, not a supplied
scalar-loop calculation. Goal remains ACTIVE; reliability has advanced, but
the evidential status of a new theory has not.

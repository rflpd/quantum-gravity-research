# Curved Response: Formula Audit And Photon-Orbit Geometry

## Decision

No verified discovery. This bounded batch identifies two concrete internal
consistency issues in **arXiv:1106.4675v2**, checks the relevant Schwarzschild
geometry, and explains why the stress-noise alternative is not yet a ready
metric-fluctuation prediction. Do not feed the unresolved printed kernel into
a black-hole solver. These are checks of known theory and source formulas,
not evidence that nature violates GR or a new unification result.

The journal PDF was not obtained. Do not assert that the final published
version has the same issues or that the authors have confirmed a correction.
Limited correction searches found no relevant primary correction, which is
not an exhaustive absence claim. No external independent replication yet.

Frozen scope: [contract](curved_response_contract_20260918.md) and
[configuration](../config/discovery_curved_response_v1.json). This was an
unblinded development audit: the potential discrepancies were noticed in HTML
before the contract. Precise reading depth, source hashes and failed retrieval
are in [the source audit](../data/index/curved_response_source_audit_v1.json).

## First Check: Flat Normalization

The two matrices in Eq. (2.7) are symmetric, traceless, orthogonal, and each
has squared Euclidean norm 2. In flat space, A=tI, B=I and Delta=I.
Direct contraction of the bracket in Eq. (3.29) gives

```text
P_s^ij [delta_ij delta_kl + delta_ik delta_jl + delta_il delta_jk] P_t^kl
 = tr(P_s) tr(P_t) + 2 tr(P_s P_t)
 = 4 delta_st.
```

The **printed prefactor 1/16** therefore makes Eq. (3.31) equal to
`delta_st/4`. Equations (3.32)-(3.33) instead subtract or assert
`4 delta_st`. Their ratio is 16. Literal use leaves a nonzero flat remainder
`-15 delta_st/4`, where the stated subtraction requires zero.

This exact arithmetic does not identify which upstream normalization is
correct. Removing 1/16 would align these particular equations, but has **not**
been adopted as a complete repair. PDF images on numbered pages 8 and 15 were
visually checked, so this is not merely an HTML/OCR reading. Source:
[Stanley and Hollowood, v2](https://arxiv.org/abs/1106.4675v2).

## Second Check: Threshold Shape

Let `s=mu^2`, where mu is the external off-shell invariant mass, not the
Schwarzschild mass M. Let m be the loop scalar's mass and
`beta=sqrt(1-4m^2/s)` for `s>4m^2`.

Equation (4.13) prints a shape proportional to `m^4 beta`. But carrying
the external phase in Eq. (4.12) through the flat `t^-3` residue gives a
different parameter integral. Write `x=xi(1-xi)` and
`a=(m^2-s*x)/(2 omega x)`. The coefficient of t^2 in `exp(-i*a*t)` is
`-a^2/2`; multiplication by x^2 retains `(m^2-s*x)^2`, not m^4.
The support where the contour encloses the pole is `s*x>m^2`.

Our exact reduction is

```text
xi = (1+beta*y)/2,           -1 < y < 1
m^2-s*xi*(1-xi) = -s*beta^2*(1-y^2)/4

I(s,m) = integral_support dxi (m^2-s*xi*(1-xi))^2
       = s^2*beta^5/32 * integral_-1^1 dy (1-y^2)^2
       = s^2*beta^5/30.
```

This shape has two cross-checks:

- A minimally coupled scalar's flat stress vertex contracted with a physical
  transverse-traceless polarization is proportional to `P_ij p_i p_j`.
  Its squared magnitude carries p^4, while two-body phase space supplies beta.
  The angular average `mean[(P_ij n_i n_j)^2]=4/15` for either printed P is
  checked exactly. Since `p^2=s beta^2/4`, the threshold power is beta^5.
- The independently published tensor density already calibrated locally is
  `rho_T(s)=beta*(s/4-m^2)^2/(60 pi^2)` above threshold. Thus
  `I(s,m)=32 pi^2 rho_T(s)`. See Eq. (B37a) in
  [Anderson, Molina-Paris and Mottola](https://arxiv.org/abs/gr-qc/0209075v1)
  and [our preceding calibration](retarded_response_results_20260918.md).

At fixed m=1, the ratio of this parameter-integral shape to the printed shape
is `(s-4)^2/30`, not a constant:

| s/m^2 | I / printed shape |
| --- | --- |
| 5 | 1/30 |
| 8 | 8/15 |
| 16 | 24/5 |
| 100 | 1536/5 |

Below threshold and at threshold both shapes vanish. Six fixed support/cut
cases were checked. The polynomial identity and 60-digit direct quadrature
agree to residual <=2.995e-61 using `max(1,abs(I))` scaling. This is arithmetic
agreement, not a measurement precision or a rigorous quadrature-error bound.

A constant factor cannot reconcile different threshold powers. Local real
counterterm polynomials do not supply this branch-cut shape. This conclusion
is conditional on the source's stated off-shell phase prescription and the
same TT channel; it is **not** a complete loop recalculation. Absolute Im(n),
rate normalization and the full off-shell continuation remain unassigned.
The high-frequency off-shell construction also requires mu^2/omega^2 small;
one can compare these invariant-mass shapes at arbitrarily large omega.
PDF pages 19-20 were visually checked. No numerical continuation to QNM poles.

## Photon-Orbit Geometry

This calculation is independent of adopting the disputed kernel. Use
Schwarzschild mass M in geometric units, affine energy E=1 at infinity,
radius r=3M, and signature (-,+,+,+). The null tangent in a static orthonormal
frame is `k=sqrt(3)*(1,0,0,1)`. Take radial and polar screen directions.

Contracting the existing Ricci-flat Weyl tensor with the screen and k gives

```text
H_ij = R(e_i,k,e_j,k) = diag(-1,+1)/(3M^2)
R_uu = trace(H) = 0
sigma = 1/(sqrt(3) M).
```

The polar screen is parallel transported; the radial screen's derivative is
proportional to k and can be removed by a null shift. Thus these are parallel
screen classes, appropriate to the transverse Jacobi equation.

A separate radial-geodesic check uses `b^2=27M^2`, `V=b^2 f/r^2`, and
`(dr/du)^2+V=1`. At r=3M, `V=1`, `V'=0`, `V''=-2/(3M^2)`.
The affine instability exponent is sigma. Because `dt/du=3`, its coordinate
time value is `1/(3 sqrt(3) M)`, agreeing with the orbital frequency. These
are known GR relations, not a new result.

The source's isotropic example H=sigma^2 I is **not** this mixed-sign vacuum
geometry. Ricci-proportional local terms and its Ricci-proportional high-
frequency logarithm vanish on this ray; that does not set all nonlocal
Weyl-dependent effects to zero.

Using only the leading eikonal estimate `omega_inf M~(ell+1/2)/(3 sqrt(3))`,
and E=1 so omega_inf is the ray's frequency parameter, gives

```text
sigma^2/m^2 = 1/[3(mM)^2]
sigma^2/omega_inf^2 ~ 9/(ell+1/2)^2
eta = omega_inf*sigma/m^2 ~ (ell+1/2)/[9(mM)^2].
```

For mM=10, eta is about 1 at ell=900; for mM=100, at ell=90000.
Eight fixed diagnostics cover mM=10,100 and ell=2,20,900,90000. The ell=2
rows explicitly fail eikonal control. All physical-response fields stay null.
Large eta alone is not a large measurable correction: loop control, the
state, finite couplings, omitted terms and global boundary conditions still
need checking. Do not turn these rows into a high-ell observability forecast
or a proof that the low-multipole approximation is valid.

## Noise Route

[Hu, Roura and Verdaguer](https://arxiv.org/abs/gr-qc/0402029v1), Eq. (14),
separate intrinsic metric fluctuations from the response-filtered noise.
Their Appendices D-E require distributional smearing and consistent initial
conditions; abrupt coupling changes can violate conservation. The alternative
runaway-removing contour is not automatically a strictly retarded propagator.

[Eftekharzadeh et al.](https://arxiv.org/abs/1011.4903v2) address a conformal
massless thermal scalar, including Hartle-Hawking temperature, not our
massive minimally coupled field in an evaporating-hole state. Section V
explicitly leaves the coincidence integration prescription to further work.
Their separated-point approximation can be useful without yet supplying a
complete finite metric convolution. Do not subtract the Hadamard singularity
from the field correlator before forming the noise: that changes the intended
observable and would erase flat vacuum fluctuations. Noise is not the retarded
commutator. We have not ruled out a useful distributional completion.

## Verification And Resources

- Code: `scripts/curved_response_consistency.py`, SHA256
  `1bcdf169c9f648b52b1f11696a6076bc5d04611e9dfb371b5494f6af4b1bf0df`.
- Ledger: `data/derived/curved-response-v1/consistency_20260918T174159887519Z.json`,
  SHA256 `ba03da836880bebfc0e530fbb42be843b7f60e9d678b270c1658b70880cfb02e`.
- One worker, 0.047685 s arithmetic excluding imports; 13,141-byte ledger.
  Exact contractions/polynomials, six threshold cases and eight scale rows.
  Software checks pass while the source-flat-consistency field is **false**.
- All **248 main tests passed in 2.065 s**. Eleven initial tests passed;
  one angular-average test was then added before the science run. No failed
  physics/software case. Separate ringdown/native suites were not rerun.
- Three PDF/receipt pairs retained: **1,108,661 bytes**; cumulative counted
  source acquisition **2,173,319,389 bytes**. Serial retrieval took 3.526774 s
  including the rejected publisher response. Failed attempt ledger preserved.
  Offline verification of the three files took 0.004241 s and explicitly
  reports the missing publisher version. No evasion/replacement source used.
- Derived PDF text and page images are local verification aids, not additional
  acquired sources or numerical-case payloads. Parent/register hashes unchanged.
  No fits, new observations, QNM solves, installs, author-code execution, paid
  work, outreach, automatic deletions or hidden background computation.

Reproduce:

```bash
.venv/bin/python scripts/audit_curved_response_sources.py
.venv/bin/python -m unittest discover -s tests -p test_curved_response_consistency.py -v
.venv/bin/python scripts/curved_response_consistency.py --run
```

## Next Decision

Continue with a bounded **independent flat normalization and curved-vertex
derivation**, not parameter scanning. Reconcile the stress coupling, scalar
Wick factors, external polarization normalization, causal cut and necessary
contact terms. Only then decide whether a mixed-tidal integral is admissible.
Require the known tensor spectrum as a non-negotiable check, not a parameter
to fit. Keep a finite-mass plane-wave propagation result distinct from a
global black-hole QNM correction and from a quantum-gravity discovery.

A current method lead is
[Fransen, Pereniguez and Redondo-Yuste, 2509.03598v1](https://arxiv.org/abs/2509.03598v1),
published December 2025. Its classical tensor-harmonic and gauge machinery
may help with external modes; only the abstract and selected introduction
were read here. It neither supplies our matter loop nor resolves these
source issues. No author code or new PDF acquired for this lead.

The broad discovery goal remains ACTIVE. A completed audit does not satisfy it.

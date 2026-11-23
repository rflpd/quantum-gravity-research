# Compact assembled fold: action, phases and normalization review

26 October 2026. Independent bounded review; only this file is owned.
The core is saved before the interval closes. The original minimally
coupled scalar, source, fixed C0, ordered endpoint pair and both internal
preparation branches are retained. No numerical campaign or old check
was run. Weekly reserve checks remain mandatory.

**Conclusion.** Accept the compact-real-metric UV lemma for the ASSEMBLED
Gaussian matter-vertex contribution. CF5 has the correct covariance power
1/(2h) on each contracted scalar leg and the correct vertex time derivative
-i epsilon h. All components of the minimal stress, including shift and
mass terms, satisfy the stated form bound. The external metric retains its
actual time dependence. This is not a convergence theorem for the bare
trunk, the endpoint geodesic rows, or the actual noncompact b-cap pairing.
The separate domain review supplies the infrared completion; it is not
rederived here. No action-normalization correction to CF3--9 is required.

## 1. Contracted scalar fields and the vertex time

Write the static Lorentzian wedge metric as
g=-N^2 dlambda^2+gamma_ij dx^i dx^j. The optical scalar Hilbert space is
L2(dmu_opt), with h=sqrt(-Delta_opt-1/4) in its odd/Dirichlet realization.
The unitary transformation is u=sqrt(N) phi. An original smeared scalar
endpoint is

```text
Phi(q)=int dmu_h q phi=int dmu_opt Q u,
q=N^2 s, Q=sqrt(N)q, dmu_h=N dmu_opt.                 (FA1)
```

The free scalar covariance in these variables has spectral factor 1/(2p).
Thus contracting a field at the vertex with the smeared endpoint supplies
(2h)^-1 Q, not (2h)^-1/2 Q. The latter is a state creation amplitude, not
the field-to-endpoint covariance. The commutator on one leg removes that
leg's Bose factor; the other leg retains the ordered Bose factor already
recorded in IF5. No additional thermal multiplier belongs on both legs.

For endpoint signs epsilon,eta, put omega=epsilon p+eta q. The real-trunk
scalar phase is exp[i omega(s-lambda)]. It follows that

```text
r=s-lambda,
u_epsilon(r;Q)=exp(i epsilon r h) E_(mu,L) Q/(2h),
phi_epsilon=N^-1/2 u_epsilon,
J_0 phi_epsilon=-i epsilon N^-1/2 h u_epsilon,
J_i phi_epsilon=partial_i(N^-1/2 u_epsilon).           (FA2)
```

Here J is the physical coordinate jet at the stress insertion. In
particular J_0=-partial_r on this contracted wave. Replacing it by
+partial_r would change the shift terms. After factorization the dummy
vertex time is t and r=s-t. This changes neither the minus sign in J_0
nor the metric Fourier phase exp(+i nu t). The lapse is time independent,
so there is no omitted time derivative of N. The spatial derivative of
N^-1/2 is essential. One may use real spectral eigenfunctions or the
usual conjugate mode pairing; the resulting stress pairing is bilinear,
not a silently substituted sesquilinear energy.

## 2. The full minimal action form

For two contracted fields phi,chi set a=J_0 phi, b=J_0 chi,
P_i=J_i phi, Q_i=J_i chi, and
Z=gamma^ij P_i Q_j+m^2 phi chi, with m^2=-3/4. The minimal polarized
stress has the following complete coordinate components:

```text
S_00=(a b+N^2 Z)/2,
S_0i=(a Q_i+b P_i)/2,
S_ij=(P_i Q_j+P_j Q_i)/2
                         +gamma_ij(a b/N^2-Z)/2.       (FA3)
```

Consequently, for a covariant metric test H_ab,

```text
H_ab S^ab
 =H_00(a b+N^2 Z)/(2N^4)
  -H_0i gamma^ij(a Q_j+b P_j)/N^2
  +H_ij gamma^ik gamma^jl(P_k Q_l+P_l Q_k)/2
  +(gamma^ij H_ij)(a b/N^2-Z)/2.                      (FA4)
```

This explicitly retains the Lorentzian raising-index minus sign in the
shift term, both time jets, every spatial tensor slot and the minimal
mass term. No conformal improvement is allowed merely because the free
wave operator admits an optical simplification. No integration by parts
in time or space was used, so this step creates neither derivatives of H
nor an action face term.

Define V_H=int_B N sqrt(gamma) H_ab S^ab, without including the canonical
interaction coefficient -1/2. For fixed mu>0 the exact form identities are

```text
||u||_2 <= ||Q||_2/(2mu),
||h u||_2 <= ||Q||_2/2,
||grad_opt u||_2^2=||h u||_2^2+||u||_2^2/4.          (FA5)
```

They hold for resolved waves even though the raw actual Q has nonzero
boundary trace and is not in D(h). On compact B strictly inside the
optical half-plane, all lapse and index-conversion coefficients in FA4
are bounded. Cauchy--Schwarz applied separately to its displayed terms
gives

```text
|V_H(u_epsilon,u_eta)|
 <= C_B(1+mu^-1)^2 ||H||_C0(B) ||Q_A||_2 ||Q_B||_2.  (FA6)
```

The constant is uniform in r and upper scalar cutoff L. A single B or C
spectral multiplier multiplies the bound by its operator norm. On p>=mu
that norm is at most b_mu=(1-exp(-beta mu))^-1. In particular mu=1 proves
the requested UV estimate. These are positive SCALAR norm estimates of
an indefinite bilinear action; no positive metric covariance or physical
gravity tensor factor is being assumed.

## 3. Exact matched assembly and its coefficient

Let B(q)=[n_q+1_(eta=+)] exp(-2d eta q) and
C(p)=[n_p+1_(epsilon=-)] exp(2d epsilon p), precisely as in IF14/CF3.
The divided difference obeys

```text
F_a^[1](nu,omega)
 =i int ds W_a(s) int_0^s dt exp(i nu t)exp[i omega(s-t)]. (FA7)
```

Performing the oriented t integral proves this sign, for s positive or
negative. The resonance is the continuous derivative of F; no pole
estimate is needed. The two endpoint angles in IF14 are theta_> and
theta_<, rather than an arbitrarily chosen common midpoint.

For ONE ordered Wick assignment the reconstructed action expression is

```text
-i/(2sqrt(2)) sum_(epsilon,eta) {
 epsilon int ds W_theta_>(s) int_0^s dt
       V_H(t)(u_epsilon(s-t;Q_A),u_eta(s-t;B(h)Q_B))
 +eta int ds W_theta_<(s) int_0^s dt
       V_H(t)(u_epsilon(s-t;C(h)Q_A),u_eta(s-t;Q_B)) }.
                                                               (FA8)
```

The second Wick assignment is retained as well. For symmetric H its
polarized stress agrees after exchanging the two contracted legs, but
one must not both multiply by two and sum those assignments again.
The coefficient in FA8 is the original vertex -1/2, source 1/sqrt(2),
and the i in FA7. The separate b-cap half vertex, the outer entropy sign,
and the metric commutator/Wightman normalization are not absorbed here.
Taking H to be the already contracted metric profile is a linear test of
that slot, not a new state or a choice of positive metric covariance.

FA8 is the original trunk plus BOTH oriented internal branches after
their common finite regulator identity. Those labels remain attached to
the sum. It is not a new real-trunk interaction obtained by deleting the
internal insertions, and is not the selected physical E/L graph.

## 4. Time-dependent metrics and the cutoff limit

Initially take a common finite metric Fourier band and scalar band. For
each metric mode H_hat(nu,x) exp(i nu lambda), FA7 gives exp(i nu t),
so integrating nu reconstructs H(t,x), exactly as displayed in FA8.
Neither H(s) nor a static frozen H may replace this value. The Fourier
band makes the original internal complex-time values well defined before
assembly; their separately growing limits are not taken.

After assembly the sharper useful test norm is

```text
J_H=sup_(a in [theta_g,beta-theta_g])
       int ds |W_a(s)| int_0^|s| dt ||H(sign(s)t)||_C0(B),
J_H <= M_g sup_t ||H(t)||_C0(B),
M_g=sup_a int ds |s W_a(s)| < infinity.                (FA9)
```

No scalar time jet differentiates H. Smooth compact real metric tests
have Fourier-L1 coefficients; their Fourier truncations converge
uniformly on the entire real line. FA9 therefore removes the metric
Fourier cutoff after assembly. At fixed mu, the scalar cutoff converges
in the form norm of FA5 for each actual row, uniformly under real unitary
evolution. FA6 and FA9 then dominate the same-source angular integral.
CF2 gives int dtheta ||Q_c,theta|| <= sqrt(2pi I_c), hence

```text
|F_mu[H]| <= C_(B,mu) b_mu J_H int |dJ(c)| I_c.        (FA10)
```

The finite sign/Wick sums are included in C. This proves the compact
test UV limit with the original two angular triangles and same-c source
measure. It uses only their integrable L2 row norms, not a nonexistent
uniform high-energy source moment. The direct expression FA8 also
defines its bounded-real-time-profile extension when the displayed
integrals exist; no evaluation of a general smooth real test at an
undefined imaginary argument is asserted.

## 5. Accepted scope and outstanding pieces

The parent's corrected CF1 spatial signs agree with differentiating
x=a cosh(v)sinh(u)/(cosh(v)cosh(u)+cos(theta)) and
z=a sinh(v)/(cosh(v)cosh(u)+cos(theta)): both spatial derivatives have
the positive sign. The lapse-square formula and CF2 are unchanged. The
source density check is direct: dV_E=z^-3 dz dx dy,
N^2=P/(4a^2z^2), |s|^2=2pi z^5 tau^2 f^2, giving precisely
pi P tau^2 f^2/(2a^2), with no leftover power of z.

The separate compact-fold domain review establishes the local infrared
estimate for the actual compact optical source support. Its CF10--12
input can be combined with FA8--10: only one Bose multiplier occurs on
either term, and every stress slot needs at most one derivative per leg.
No stronger global inverse domain is required by this action argument.
The detailed threshold spectral estimate is that review's result, not a
second independent proof here.

Fixed C0 has zero derivative in this particular response. Both ordered
geodesic rows, their endpoint/ordering contacts, normalized reference
responses and EH/GHY/RT current conversion remain separate. Compact B
also prevents inferring any horizon or conformal-boundary estimate from
FA6. The actual noncompact homogeneous b-cap still requires its global
spatial/causal-data pairing bound. Its sourced particular has a different
vertex placement and is not substituted here. No value of Res_EL, T2,
full joint entropy, or published volume-plus-surface expression follows.

The final parent CF13--14 were read and agree with FA9. Its positive
majorant k_g(t)=int_|t|^infinity ds/[4(sinh(s/2)^2+sin(theta_g/2)^2)]
gives J_H <= int dt k_g(t)||H(t)||_C0(B). Orientation is removed only
in the absolute bound. Combining the domain review's local first-jet
error with the explicit stress components above yields

```text
|F[H]-F_mu[H]| <= C_(B,C) mu J_H int |dJ(c)| I_c.      (FA11)
```

Thus the full compact-test matter-vertex conclusion, including both
scalar frequency ends, is accepted using that explicitly identified
domain input. This does not require an individual thermal leg to exist
globally as h^-2 Q; the low band is its local kernel limit. Spectral
projectors remain inside that kernel, applied to the original compactly
supported Q, rather than being assumed to preserve its spatial support.

## 6. Final receipt

Reviewed [parent CF1--14](holographic_bulk_compact_fold_argument_20261026.md),
the [domain review](holographic_bulk_compact_fold_domain_review_20261026.md),
[IF14--15](holographic_bulk_internal_fold_spectral_review_20261026.md),
the [optical source](holographic_bulk_optical_source_domain_20261026.md),
and the original [internal preparation derivative](holographic_bulk_internal_preparation_derivative_20261025.md).
Final input SHA256 receipts:

```text
holographic_bulk_compact_fold_argument_20261026.md
c26da5dd110a552dad913fae51180f6218c226757a9bf45a2a3223d039bd2320
holographic_bulk_compact_fold_domain_review_20261026.md
ec47118bf66707766e5322fab1df5cfa61b132ac4ea45973423a8cbe169f6ade
holographic_bulk_internal_fold_spectral_review_20261026.md
592651927597eacc5408017867c083229a2aec8c8127b2cf1424da274b4dbb90
holographic_bulk_optical_source_domain_20261026.md
22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df
holographic_bulk_internal_preparation_derivative_20261025.md
320c3c035848cb7257c3b135d68aec73225413c3f6b50a8065bbe424a87687a6
```

The action and phase audit is complete within the bounded interval.
Its calculation is analytic; no numerical tests or frozen scripts were
rerun. Only this review was written. The latest live weekly meter check
at 09:07:12 UTC reported 92% remaining, above the 35% stop threshold.
The actual noncompact cap/fold norm and physical goal remain incomplete.

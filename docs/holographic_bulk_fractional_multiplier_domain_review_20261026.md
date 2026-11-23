# Homogeneous peeled remainder: a scalar cascade value bound

2026-10-26. Completed bounded independent domain review. Core saved
at 12:58 UTC; only this file is edited. The multiplier SC8 and its
companion dual bound are now supplied by the reviewed parent proof
and accepted independent action audit. Their use does not settle the
original inhomogeneous error.

**Concrete result.** Using SC8 and the scalar Hardy bounds specified below,
the homogeneous fully peeled remainder has a bounded small positive
flat-spacetime Sobolev norm on the physical finite wedge. Every scalar
Cauchy row is controlled by finitely many of the already proved actual
remainder norms. Its lower-radial cutoff error converges in that value
norm, hence in the established TD8 tail pairing. The time-forcing terms
do not require an extra unprovided time derivative of the tensor values.

## 1. Spaces, admitted data, and the two multiplication inputs

Let B_nu=1+K_nu and H_nu^s be its Hilbert scale, including dual spaces.
Choose 0<sigma<min(eta,sqrt(5)-2), where the actual fully peeled initial
remainder r_0,r_1 has power s=4+eta and the finite conormal/x orders
in RD9. The two inputs are

```text
z^-3: H_sqrt5^(3+sigma) -> H_2^sigma,                   (FM1)
z^-3: H_2^(2+sigma) -> H_1^(-1+sigma).                 (FM2)
```

FM1 is precisely the parent's SC8. FM2 follows from the scalar weighted
Hardy inequalities, with no cross-index positive target estimate:

```text
|<z^-3 f,g>| <= ||z^(-2-sigma)f||_2 ||z^(-1+sigma)g||_2
             <= C ||f||_(H_2^(2+sigma)) ||g||_(H_1^(1-sigma)).
```

The exponents 2+sigma<3 and 1-sigma<2 are strictly within the respective
index-plus-one ranges. Constants are uniform for fixed sigma. Neither
input asserts ordinary L2 control of div div of the repaired forcing.

## 2. Every scalar Cauchy row, not just chi

Use the homogeneous tracefree tensor equation to compute the scalar
initial jets from r_0,r_1. In the notation of the frozen VA2/VA5 set
c=z^-1/2 chi, u_z=z^-1/2 w_z, u_i=z^1/2 w_i and
v=(U/z^(5/2),V_i/z^(3/2),A_ij/z^(1/2)). The required initial norm is

```text
I_sigma = ||(c,c_T)|0||_(H_sqrt5^(4+sigma) x H_sqrt5^(3+sigma))
 + ||(u_z,u_z,T)|0||_(H_2^(2+sigma) x H_2^(1+sigma))
 + sum_i ||(u_i,u_i,T)|0||_(H_2^(2+sigma) x H_2^(1+sigma))
 + sum_rows ||(v,v_T)|0||_(H_1^sigma x H_1^(sigma-1)).  (FM3)
```

The lower-end powers of these data are as follows:

| Row | Value power | Ordinary-time velocity power, at worst |
| --- | --- | --- |
| c | 7/2+eta | 5/2+eta |
| u_z | 5/2+eta | 3/2+eta |
| u_i | 7/2+eta | 5/2+eta |
| v_U | 3/2+eta | 3/2+eta |
| v_V | 5/2+eta | 5/2+eta |
| v_A | 7/2+eta | 7/2+eta |

For w_z and w_i use the explicit first-divergence formulas VA4. Their
time derivatives contain second tensor time derivatives, eliminated by
the HOMOGENEOUS tensor equation; this costs at most two radial powers.
For chi the verified SC6 identity and its time derivative give the first
row. This is not the assertion that differentiated scalar data have the
same power as the undifferentiated tensor. No forcing jet was omitted:
the present construction is specifically its homogeneous Cauchy piece.

On z~epsilon a normalized power p contributes to H_nu^k at scale
epsilon^(p+1/2-k). Compact dyadic cutoffs, integer graph estimates and
spectral interpolation therefore give all rows of FM3. The smallest
margin is eta-sigma, in the c row. Finitely many conormal and ordinary
x orders suffice; taking ten of each for both r_0,r_1 is a safe sufficient
choice, available in the existing RD9 bounds. No infinite generator
regularity of the original unpeeled cap is being imposed.

For the finite wedge, an auxiliary smooth upper-radial cutoff can equal
one on its complete initial causal past and vanish above a larger fixed
z. Causal propagation of the matched reflecting kernel makes the wedge
solution independent of this cutoff. Its fixed transition lies in the
smooth preparation gap, where finite local elliptic regularity applies.
The x variable need not be cut, preserving the original Gaussian x
condition. This localization avoids silently claiming a new global
upper-end graph norm from a lower-end expansion. It is not a change to
the original source or its boundary condition.

## 3. The Ward cascade with no low-frequency inverse

For each index define E_nu^r(y)=sup_(0<=T<=T0)
[||y(T)||_(H_nu^r)+||y_T(T)||_(H_nu^(r-1))]. The inhomogeneous wave
estimate for K_nu holds in every Hilbert order r:

```text
E_nu^r(y) <= C_T0 [initial norm + ||f||_(L1 H_nu^(r-1))]. (FM4)
```

This follows directly from the spectral cosine and sine multipliers;
sin(T sqrt(K))/sqrt(K) is bounded at zero by T. Equivalently, one may
use B_nu and retain y on the right side. Thus no inverse K at its
zero spectral endpoint appears.

First c_TT+K_sqrt5 c=0 gives E_sqrt5^(4+sigma)(c)<=C I_sigma.
FM1 implies f_z=2z^-3 c and its time derivative belong to
C([0,T0];H_2^sigma), bounded by I_sigma. To gain the extra order for
u_z, first apply FM4 at order 1+sigma. Then use B=1+K_2 and g=f_z+u_z:

```text
int_0^T B^-1/2 sin((T-s)sqrt(B))g(s) ds
 =B^-1[g(T)-cos(Tsqrt(B))g(0)
                         -int_0^T cos((T-s)sqrt(B))g'(s) ds]. (FM5)
```

The base estimate already bounds u_z,T in H_2^sigma, so g' is controlled;
there is no circular assumption of the improved estimate. FM5 and its
first time derivative yield E_2^(2+sigma)(u_z)<=C I_sigma. The initial
term g(0) is retained, not discarded as an irrelevant contact.

Next u_i,TT+K_2 u_i=-2partial_i u_z. Both forces are in H_2^(1+sigma):
for i=T use the just-proved velocity norm; for i=x use that partial_x
commutes with K_2 and is bounded H_2^(2+sigma)->H_2^(1+sigma).
FM4 directly gives E_2^(2+sigma)(u_i)<=C I_sigma. No second time
derivative of u_i is needed for this step.

## 4. The three tensor rows lose no further positive regularity

The normalized tensor equations are exactly

```text
v_U,TT+K_1 v_U=4z^-3 u_z,
v_Vi,TT+K_1 v_Vi=2z^-3 u_i-2partial_i v_U,
v_Aij,TT+K_1 v_Aij=-2K_boundary,ij(v_V).                (FM6)
```

FM2 puts the first force in H_1^(sigma-1). FM4 at order sigma gives
E_1^sigma(v_U)<=C I_sigma. In the second row, FM2 controls the u_i
term, while partial_T v_U is already in H_1^(sigma-1). The spatial
derivative obeys the same bound by commutation with K_1. Thus FM4 gives
E_1^sigma(v_V)<=C I_sigma. Every entry of the boundary tensor K in the
last row is a first time or x derivative of v_V; the same argument
gives E_1^sigma(v_A)<=C I_sigma. In particular no integration by parts
that would demand v_U,TT in L2 is necessary here. All original initial
values and velocities in FM3 remain in the solutions.

Consequently, using the proved multiplier and Hardy inputs,

```text
sum_rows E_1^sigma(v) <= C_(T0,sigma) I_sigma.           (FM7)
```

This is a value estimate for the full tracefree homogeneous remainder,
not a positive gravitational energy or a physical TT restriction.

## 5. Flat spacetime regularity and the actual tail functional

At orders |s|<=1 the H_1^s scale is equivalent to the ordinary Dirichlet
Laplacian scale. Indeed on H_0^1 the scalar forms are equivalent by
integral |u/z|^2<=4 integral |u_z|^2; interpolation and duality give
the claimed range. Use the same odd spatial extension across z=0 for
the positive and negative norms. It commutes with the time derivative.

On the finite time interval use reflection at its endpoints followed
by a smooth time cutoff to extend v. This extension is bounded both
in L2_T H_D^sigma and in H1_T H_D^(sigma-1). Continuity of v into
H_D^(sigma-1) prevents an artificial endpoint delta. The elementary
Fourier inequality, for 0<sigma<1,

```text
(1+omega^2+|k|^2)^sigma
 <= C_sigma[(1+|k|^2)^sigma
                      +omega^2(1+|k|^2)^(sigma-1)]    (FM8)
```

then proves the full, ordinary, three-dimensional spacetime estimate

```text
||Ext(v)||_(H^sigma(R^3)) <= C_(T0,sigma) I_sigma.      (FM9)
```

This is not an inference from a spatial estimate alone. Both temporal
and spatial contributions are controlled by FM7. The extension is a
Sobolev device, not a new scalar boundary state or a continuation of
the source to imaginary angles.

The preceding scalar-cascade argument proves that the exact fixed tail
weight K_tail=W z^-5/2 belongs to flat Lp for every 0<p<2. On z<=a,
|q|<=C_a z^1/2|v|. Apply the three-dimensional Sobolev inequality to
FM9 with q_sigma=6/(3-2sigma)>2 and p_sigma=6/(3+2sigma)<2. It gives

```text
N_tail(r_hom) <= C_(a,T0,sigma) I_sigma.                (FM10)
```

Here r_hom is the HOMOGENEOUS evolution of the fully peeled initial
remainder, with the inherited reflecting realization. This is the
specified TD8 tail bound for that component. The same argument after
the fixed negative-fold time pullback applies to the other sign; it
does not assert equality of their values. Compact SMOOTH tensor test
pairings are also continuous under FM9. This is not continuity against
the actual compact quantum-stress/fold kernel: that interaction requires
its own estimate and remains open. No isolated imaginary-angle kernel
was taken as a distribution in this argument.

## 6. Matching the old kernel, approximation, and actual data scope

First apply the cascade to tensor Cauchy data smooth and separated from
z=0, with a fixed upper cutoff. Compute all scalar rows from those same
tensor data and the homogeneous tensor equation. Do not cut chi and w
independently: that would break their Cauchy compatibility. On this
core the existing full reflecting kernel and the scalar cascade agree,
including the forced fractional/logarithmic scalar traces and both
zero-error uniqueness equations. The positive norms in this review do
not replace that inherited scalar boundary realization.

For the actual remainder, cut off its tensor data below epsilon and
recompute their scalar rows. Dyadic graph estimates from section 2,
including every derivative of the cutoff, imply

```text
I_sigma(r-r_epsilon) <= C epsilon^(eta-sigma) R_eta(r), (FM11)
```

where R_eta is a finite sum of the already proved z^(4+eta) conormal
and x remainder norms, and their actual first time-jet norms. The
smallest margin again comes from chi; all other rows have a larger
margin. The estimate follows by summing the annular factors
epsilon_j^(eta-sigma) against their conormal square sum. It uses the
strong source-jet topology, not arbitrary X2 or Gaussian-X2 convergence.

FM9--FM10 give the SAME O(epsilon^(eta-sigma)) error in the spacetime
value norm and the fixed tail functional. Thus the old compact-tested
continuation has a unique value extension on this homogeneous remainder:
the cutoff data also converge in the earlier N2 weak topology, so their
distributional limit agrees with the previously specified Cauchy Green
extension. There is no freely added homogeneous solution at this step.

For the upper localization needed in section 2, choose a radial cutoff
which is one for z<=2a and zero above a larger fixed radius. Every
initial point influencing a physical wedge observation has z_initial
<=z+|T|<=2a by finite coordinate-speed propagation. Reflections at the
fixed timelike AdS boundary do not enlarge that coordinate cone. Thus
changing data above the cutoff leaves the wedge field unchanged on the
common causal core; the continuity just established passes this equality
to the remainder limit. This is an auxiliary comparison of evolutions,
not replacement of the original Euclidean source.

The transition band is bounded away from z=0. In the original Euclidean
preparation gap P=0 there and the image source is smooth with every
needed finite derivative, uniformly in whole-line x by the existing
Gaussian moment bounds. Interior elliptic regularity on nested strips
therefore supplies the finite high-order band norms needed by FM3.
No smoothness at a radial preparation join outside that gap is inferred.
The radial cutoff commutes with the fixed Gaussian x multiplier. If
compact x cores are used to identify the kernel, their convergence is
only asserted in the finite graph norms, never in a Gaussian norm for
compactly supported functions.

This completes a uniform-approximation estimate for the homogeneous
fully peeled component, using the multiplication lemmas provided by the
parent. It does not make q_app alone the complete peel:
the other original families and all actual initial jets must be retained.

## 7. The remaining full-cap problem is explicitly different

If the actual cap is decomposed as a selected lift plus a remainder,
the remainder equation also has the lift's forcing. The present proof
does not estimate div div of that forcing in L2, H^sigma, or any higher
graph norm. A bound on its L1_T weighted component norm is not such an
estimate. The weak common-source Hessian functional of the preceding
domain review must be composed with the actual retarded cascade, or an
additional source-specific estimate must be proved for this forced part.

Accordingly FM10 establishes TD8 for r_hom, not the entire original cap,
not the physical constrained mixed legs, and not the order-G entropy.
No source, collar, heat parameter, fixed C0, gauge/edge contact or action
half-vertex has been changed to obtain this component estimate.

## 8. Exact force-injection ledger for the next question

A sufficient Duhamel route for the forced tensor equation would require
integral I_sigma(0,F(s)) ds finite, with the first-order Cauchy injection
(q,q_T)=(0,F) and ALL scalar rows computed from that tensor injection.
This is not the already proved integral of F_beta(F). It also need not
be a necessary condition for a more weakly assembled physical response.

In the five-slot convention F=(F_a,F_b,F_t,F_x,F_U), direct substitution
in the homogeneous scalar Cauchy formula gives the two strongest rows:

```text
c_0[0,F]=-2 z^(3/2)(partial_x F_b+partial_z F_t),
c_1[0,F]=z^(3/2)[
 F_a,zz+2F_a,xx+3F_a,z/z-4F_a/z^2
 +2F_x,xz+(3/2)F_U,zz+(3/2)F_U,z/z-2F_U/z^2].         (FM12)
```

Here c_1 is the initial ordinary-time derivative of the normalized chi
for the homogeneous evolution of this injection, not a derivative of
the externally chosen F(s) in its injection time. The relation used is
q_TT|0=-B_T F/z when q|0=0. Thus no unprovided F_s derivative has been
silently introduced. The other rows are obtained from the first
divergence and need at most one spatial derivative of F, or its value
in the tensor velocity slots; they are lower-order requirements.

FM3 requires these rows in H_sqrt5^(4+sigma) and
H_sqrt5^(3+sigma), respectively. On a fixed interior band a sufficient
condition is F in ordinary H^(5+sigma): one derivative for c_0 plus
4+sigma, or two for c_1 plus 3+sigma. At z=0, a generic conormal F
of power gamma gives powers gamma+1/2 and gamma-1/2 in FM12. The
same dyadic test therefore requires the strict margin
gamma>3+sigma, in addition to enough differentiated conormal norms.
Specific slot cancellations can improve this; no necessity statement
for every original forcing is asserted.

This identifies exactly why the present weighted L2 forcing theorem
does not finish the task: it supplies neither the five-plus-sigma
interior derivative bound nor these differentiated boundary margins.
Extra ordinary x derivatives, even Gaussian x control, do not supply
missing radial/front derivatives. The selected zeroth corner has a
fractional front, so its force cannot be declared in that stronger
class from a fixed-time radial power count. No finite-descendant
front repair or new parametrix has been proved in this interval.
Any use of FM12 for the actual forcing must preserve its full sum
and source/contact terms, rather than estimate artificial rows as
independent physical sources.

## 9. Input receipts and final scope

Read the complete parent [fractional multiplier argument](holographic_bulk_fractional_multiplier_argument_20261026.md),
lines 1--182, SHA256:

```text
22fec264494041f39ceb775bf58dc8c83c202bcb01a1f4ac4b055f1a6ce8c83e
```

Its fixed-total-order interpolation evaluates at zeta=sigma to exactly
z^-3. The radial cutoff derivative is absorbed in the same Pitt weight,
the target spectral cutoff commutes with its imaginary powers, and
strong L2 plus weak graph convergence identifies the uncut multiplier.
Those domain qualifications and its B=1+K convention are essential.
The companion dual bound is independently derived in section 1 here.
The independent action audit's acceptance and domain/endpoint discussion
were read at SHA256
139658d6956871b09b5c6697324583ea826f5615896f6ebeb0ab99bf146b5816,
in [its sections 5--6](holographic_bulk_fractional_multiplier_action_review_20261026.md).
This receipt uses that acceptance; it does not claim a second independent
primary-paper download or a duplicate audit of every preceding line.

The proved advance is the homogeneous fully peeled remainder's small
positive flat spacetime value norm, its TD8 TAIL bound, and uniform
source-compatible radial exhaustion. The actual compact interaction,
the forced error, every retained affine lift, and the full original
physical cut/entropy identification remain separate obligations.

Operational receipt: fresh AGENTS and both checkpoint tops were read.
Direct guards and the dedicated 45-second watcher, session 44535, were
inspected; the 13:05:10 direct guard reported 44% remaining. Some early
drafting gaps exceeded the separate two-minute direct-check rule despite
the live watcher; this is not represented as full cadence compliance.
No agents, numerical/source campaigns, new scripts, or frozen-file edits.
Final direct guard at 13:06:57 reported 43%. The dedicated watcher was
stopped and its exit confirmed before finalization; the parent's monitor
was not touched. Markdown fences balance and all local links resolve.

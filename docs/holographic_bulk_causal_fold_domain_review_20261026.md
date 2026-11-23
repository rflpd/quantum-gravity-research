# Causal sign sum and spatial exhaustion of the original assembled fold

26 October 2026. Completed bounded independent domain review; only this file is
owned. Core saved at 09:37 UTC during the 09:28--09:47 UTC interval. Weekly quota
checked before research and during the audit. No agents, new source
data, or numerical campaign. Original same-c rows, two endpoint angles,
both internal branches, fixed C0 and minimal stress are unchanged.

**Core conclusion.** The FA8 sign sum supplies one genuinely causal
wave. The other, thermal, leg has local energy growth at most
(1+R)^(3/2) on the optical R-neighborhood of the original source.
The singular coth(v) conversion at the AdS boundary is controlled.
This proves a spatial-exhaustion extension for an explicit weighted
static-frame metric class, not automatic membership of the actual
gravitational cap. The proposed exp(2 min(|t|,|r|)) cap majorant fails
that sufficient criterion on the diagonal; this is not a divergence
proof for the original pairing.

## 1. Exact original sign sum and the support it really earns

Use [FA1--4 and FA8, lines 21--89 and 118--157](holographic_bulk_compact_fold_action_review_20261026.md)
and [IR1--15](holographic_bulk_compact_fold_domain_review_20261026.md).
The optical half-plane, spectral realization and common original support are

```text
g_o=dv^2+cosh(v)^2 du^2, v>0,
h=sqrt(-Delta_o-1/4)_D, N=csch(v),
supp Q_c,theta subset C,
C subset {cosh(v)cosh(u)<=1+a/g}, g=tanh(.25)/2.       (CA1)
```

C is compact in the CLOSED half-plane and may meet v=0. The source
need only lie in L2(C); its nonzero boundary trace is not discarded.
Let C_R be its closed optical R-neighborhood within the half-plane.

In the first term of FA8, B_(eta,d) does not depend on epsilon;
in the second, C_(epsilon,d) does not depend on eta. Therefore the
corresponding signed, unthermalized leg is exactly

```text
sum_epsilon epsilon exp(i epsilon r h) Q/(2h)
                = i sin(rh) Q/h =: c(r;Q),
partial_vertex_time c = -partial_r c = -i cos(rh) Q.  (CA2)
```

The spatial and time jets are summed together: shift components are
not obtained by attaching a new sign after taking the stress. The
remaining leg is the finite sum over the other sign with its original
B or C multiplier. The estimates below apply to each such term.
No additional Wick, source or interaction factor is introduced.

The full wave c solves the local shifted optical wave equation with
initial displacement zero and velocity iQ. Odd extension across the
totally geodesic boundary realizes Dirichlet reflection. Finite speed
one gives supp c(r), supp partial_r c(r) subset C_|r|. Indeed reflected
source points are farther from a positive-half-plane observation than
their unreflected partners, so reflection creates no shorter support.
The constant lower-order potential -1/4 does not change propagation speed.
L2 initial velocities follow by energy approximation of compact data.

This support statement is ONLY for the fully resolved wave. A finite
spectral band does not preserve support, and E_(mu,L)Q is not a compact
source. First use the already proved compact-metric cutoff limit; then
use CA2 and exhaust metric support. Arbitrary simultaneous spatial and
spectral limits against a growing metric have not been justified.

## 2. A global conical bound, including spatial derivatives

The primary integral [NIST DLMF 14.12.7 at order zero](https://dlmf.nist.gov/14.12#E7)
gives, for d>=0 and 0<=p<=1,

```text
P_(-1/2+ip)(cosh d)
 = (1/pi) int_0^pi (cosh d+sinh d cos alpha)^(-1/2+ip) d alpha.
|P_(-1/2+ip)(cosh d)| <= C (1+d) exp(-d/2).           (CA3)
```

Here is a direct uniform estimate, rather than a nonuniform large-d
oscillatory asymptotic. The positive base of the integrand equals
exp(d) cos^2(alpha/2)+exp(-d) sin^2(alpha/2). Near alpha=pi its inverse
square root is bounded by a constant times
exp(-d/2)/sqrt((pi-alpha)^2+exp(-2d)). Its integral is O((1+d)exp(-d/2));
the rest is bounded by the same expression. Bounded d is harmless.

For a fixed source point Y and ideal-boundary direction the logarithm
of this positive base is a Busemann function, up to sign/convention.
Its gradient has norm one and its covariant Hessian is, up to sign,
g_o-db tensor db; its next fixed derivatives are bounded as well.
Differentiating the integrand with respect to X therefore costs only
a uniform constant for bounded p. Thus for each fixed finite k,

```text
|nabla_X^k P_(-1/2+ip)(cosh d(X,Y))|
                    <= C_k (1+d(X,Y)) exp(-d(X,Y)/2).
|nabla_X^k e_p^D(X,Y)|
 <= C_(C,k) p^2 (1+d_o(X)) exp(-d_o(X)/2), Y in C.    (CA4)
```

d_o is distance from a fixed point o on the reflection geodesic.
The second line uses the normalized spectral density
p tanh(pi p)/(2pi), subtracts the reflected kernel without an extra
factor 1/2, and uses compactness of C union its reflection. The
Busemann integral also avoids a spurious distance-coordinate singularity
at coincidence. This argument proves the derivative estimate needed
here directly from the primary integral; no derivative asymptotic is
being assumed.

## 3. Thermal low frequencies on expanding regions and the boundary term

For b_(sign,d)(p)=B or C use the existing bound
|b_(sign,d)(p)|<=(1-exp(-2pi p))^-1. Define the low leg by its local
kernel limit, with its original phase exp(i sign r p)/(2p).
The product of the covariance, Bose and spectral factors is bounded
at p=0: p^-1 p^-1 p^2=1. Consequently

```text
|u_<|+|nabla_o u_<|+|partial_r u_<|
 <= C_C ||Q||_2 (1+d_o) exp(-d_o/2),                  (CA5)
```

uniformly in real r, signs, actual angles, and lower spectral cutoff.
The same bound for the missing band (0,mu) gains a factor mu.
The low kernel is odd and hence vanishes at v=0, even when Q does not.
For 0<v<1, integrate its v derivative from zero to v. Distances along
that segment differ by at most one. This proves CA5 also with
|coth(v) u_<| on the left. For v>=1 coth(v) is bounded. In particular
the singular conversion to the physical scalar has not been bounded
by an invalid supremum of the lapse near the boundary.

Since C_R lies in a ball of radius R+O_C(1), hyperbolic polar area
is 2pi sinh(d_o) dd_o. Squaring CA5 cancels its exponential growth.
One obtains the explicit polynomial bound

```text
||u_<||_(L2(C_R))+||nabla_o u_<||_(L2(C_R))
 +||coth(v)u_<||_(L2(C_R))+||partial_r u_<||_(L2(C_R))
                  <= C_C (1+R)^(3/2) ||Q||_2.         (CA6)
```

The (0,mu) error satisfies the same inequality times mu. This is a
local-in-space inverse bound; it does not assert the false global
thermal h^-2 source-vector norm established to fail in IR14--15.

## 4. Global form bounds for the causal and high-energy legs

On p>=1 the single Bose multiplier is uniformly bounded. The high
leg has global H1_0 form norm and time-jet norm bounded by C||Q||_2,
by IR9. The boundary Hardy inequality, in the actual cosh(v) dv du
measure, gives

```text
||coth(v)u||_2 <= C (||nabla_o u||_2+||u||_2), u in H1_0.
                                                               (CA7)
```

To verify it, localize to v<2, use the one-dimensional zero-trace
Hardy inequality there (cosh(v) is comparable to one), and bound
coth(v) on v>=1. Localization costs only an L2 term. This proof does
not impose Dirichlet compatibility on the raw Q.

There is a useful stronger bound for the causal wave than the generic
|r| spectral estimate. For Q supported in the fixed C, IR2--5 give

```text
d<Q,E_h(p)Q>/dp <= C_C p^2 ||Q||_2^2, 0<p<=1,
||h^-1 Q||_2 <= C_C ||Q||_2.                           (CA8)
```

The high-frequency part follows from p^-1<=1. The low part follows by
integrating p^-2 times the displayed density, using absolute values
of the kernel on C x C; no sign restriction on Q is needed. Therefore
CA2, h c=i sin(rh)Q and the form identity
||nabla_o c||^2=||h c||^2+||c||^2/4 prove

```text
||c(r)||_2+||nabla_o c(r)||_2+||coth(v)c(r)||_2
                    +||partial_r c(r)||_2 <= C_C ||Q||_2. (CA9)
```

This is uniform in ALL real r. CA8 concerns one inverse power, not
the divergent two-inverse-power thermal vector. It supplies an actual
source-specific improvement to the sufficient action majorant.

## 5. Static-frame action bound with all lapse factors retained

Write g=N^2(-dt^2+g_o) and use the static physical orthonormal frame.
For phi=N^-1/2 u the derivative factors are N^-3/2 times

```text
J(u)=( -partial_r u, partial_v u+coth(v)u/2,
                                      sech(v)partial_u u ).     (CA10)
```

The measure N^3 dmu_o cancels the two factors N^-3/2. The mass term
leaves N^2 u_A u_B, controlled by ||coth(v)u_A|| ||coth(v)u_B|| since
N=csch(v)<=coth(v). Thus the full MINIMAL polarized stress, including
shift and negative mass terms, obeys

```text
|V_H(t)(c(r;Q_A),u_th(r;Q_B))|
 <= C_C (1+|r|)^(3/2)
      sup_(X in C_|r|) |H_hat(t,X)| ||Q_A||_2 ||Q_B||_2. (CA11)
```

H_hat denotes ALL metric components in this static physical frame,
not optical coordinate components. The same bound holds when the two
legs exchange roles. No derivative of H, conformal stress improvement,
new counterterm or boundary integration by parts was used. The original
angular integral is exactly CF2 and contributes at most
2pi int |dJ(c)| I_c to this majorant.

## 6. Explicit global test norm and a legitimate order of limits

Put H_*(t,R)=ess sup_(X in C_R) |H_hat(t,X)|, and let theta_g be the
existing positive original angular margin. For s of either sign,
the oriented vertex time t and r=s-t have that same sign and
|s|=|t|+|r|. The original modular kernel has the majorant

```text
w_g(s)=1/[4(sinh(s/2)^2+sin(theta_g/2)^2)],
|W_theta(s)|<=w_g(s)<=C_g exp(-|s|).                  (CA12)
```

The last inequality holds globally, not only asymptotically: the
positive angular gap bounds the finite-s denominator. Keeping the
actual time dependence rather than freezing H gives the sufficient norm

```text
M_causal(H)=sum_(sigma=+/-) int_0^infinity dt int_0^infinity dr
       w_g(t+r) (1+r)^(3/2) H_*(sigma t,r),
|F[H]| <= C_C M_causal(H) int |dJ(c)| I_c.             (CA13)
```

The orientation and phases remain those of FA8; only the absolute
estimate uses nonnegative t,r. The scalar source angular identity is
exactly [CF2, lines 25--46](holographic_bulk_compact_fold_argument_20261026.md),
not a new integrated or pointlike source. In particular no extra
pointwise-angle Sobolev norm is required by this extension.

To identify CA13 with the original compact-tested functional, first
remove its scalar and Fourier cutoffs with H smooth and compact in
the optical interior, using CF10--14. Then perform the FA8 sign sum
on these resolved fields. Exhaust spatial support, including v=0,
with bounded smooth metric cutoffs tending to one; temporal cutoffs
may be exhausted as well. For each fixed t,r the Hardy and local form
bounds make the stress product absolutely integrable on C_r. Ordinary
dominated convergence removes the spatial cutoffs there; CA13 and
the actual angular norm dominate the remaining integrals. This also
gives independence of such dominated smooth exhaustions.

Convergence of metric cutoffs in the SUPREMUM norm M_causal is not
necessary for this dominated-pairing argument. For example a metric
nonzero at v=0 may fail that norm convergence even though its omitted
boundary-layer action tends to zero by the integrable Hardy majorant.
There is no boundary integration by parts or implicit edge term in
this assertion about the minimal volume action.

This establishes a bounded linear action functional on the displayed
metric class and a faithful iterated extension from the compact-test
construction. It does NOT prove a bound for every finite spectral
truncation on a noncompact growing metric. Such truncations lose the
support used in CA11. In particular the old compact-test O(mu) floor
error is not asserted uniformly in this new metric class. The full
resolved causal wave must precede the spatial-support argument.

## 7. What the actual cap growth estimate does and does not imply

CA13 immediately admits bounded static-frame metrics and polynomial
growth in t and optical distance. A more relevant sufficient envelope is

```text
H_*(sigma t,r) <= A (1+t+r)^k exp(gamma min(t,r)),
gamma<2  ==>  M_causal(H)<infinity, for finite k.       (CA14)
```

To see the critical exponent, write m=min(t,r), d=|t-r|. The two
triangles have unit Jacobian and the exponential majorant becomes
exp(-(2-gamma)m-d), which integrates every fixed polynomial.

The parent's proposed frame-boost estimate for the actual regular
Poincare cap instead allows gamma=2. Substituting that upper envelope
in CA13 gives exp(-|t-r|)(1+r)^(3/2), or worse if there are further
polynomials. On a strip |t-r|<1 its integral over large t diverges.
Thus that envelope supplies NO usable domination for the actual cap.
It does not prove that H itself saturates the envelope, that its
true M_causal norm diverges, or that the original oscillatory/sign-summed
pairing diverges. The obstruction is to this sufficient estimate.

For scale, an improved bound
H_*<=A exp(2 min(t,r))(1+min(t,r))^(-beta) without additional growth
would pass this particular majorant when beta>5/2. This is only a
quantification of the missing decay for this route, not a proposed
source change, a necessary condition, or a claim that the actual cap
has it. Component-specific/null cancellations or a direct paired
estimate can establish a limit without this supremum criterion.

The exact isolated source norm failure ||h^-2 Q||=infinity in IR14--15
has not reappeared as an action divergence. The causal leg samples only
C_|r|, and the thermal leg is used there in its local kernel limit.
The new unresolved issue is the actual metric's simultaneous large-time
and spatial behavior, rather than a missing low-frequency counterterm.

## 8. Scope and input receipt

CA3--6 prove the requested uniform conical/thermal growth estimate,
including the v=0 conversion. CA8--9 improve the causal norm using the
ACTUAL compact source class. CA11--13 supply a spatial-exhaustion
theorem for the assembled Gaussian matter vertex with its original
source and both endpoint angles. They do not identify the actual b-cap
with a member of that class. The two endpoint geodesic rows, transported
order/reference contacts, physical right algebra, and EH/GHY/RT gluing
remain separate. No selected physical T2 or full entropy limit follows.

The conical integral was checked directly at NIST DLMF 14.12.7 on
26 October 2026. Its derivative and large-distance bounds above are
derived here, not quoted as an unverified uniform asymptotic. No raw
primary-file download is claimed. The spectral normalization and odd
reflection coefficient are the already reviewed IR2--3 inputs.

Input SHA256 values checked at 09:37 UTC:

```text
holographic_bulk_compact_fold_action_review_20261026.md
4ac1fe76fc97d8f68ae0ddb0f632466ab6f5dbeb612416335a2de8662bea7baf
scope: FA1--10, especially FA8 signs, jets, original coefficient/labels.

holographic_bulk_compact_fold_domain_review_20261026.md
ec47118bf66707766e5322fab1df5cfa61b132ac4ea45973423a8cbe169f6ade
scope: IR1--17, local kernel construction and actual source domination.

holographic_bulk_compact_fold_argument_20261026.md
c26da5dd110a552dad913fae51180f6218c226757a9bf45a2a3223d039bd2320
scope: CF1--14, especially CF2 and the established compact-test limit.

holographic_bulk_optical_source_domain_20261026.md
22d37445b60190322bcc8cd29f65ff65cc1f1dedbaf8ee4e229fe37ce92c26df
scope: OS1--4 original operator, boundary condition and common support.

holographic_bulk_internal_fold_spectral_review_20261026.md
592651927597eacc5408017867c083229a2aec8c8127b2cf1424da274b4dbb90
scope: original IF14--15 one-leg Bose bound; no branch-algebra replay.
```

## 9. Scoped challenge of the new parent CG1--10

Read [the parent causal argument](holographic_bulk_causal_fold_argument_20261026.md)
through CG10 and its remaining-scope text at 09:40 UTC. The following
are the concrete dispositions, without expanding into the separate
radiation-limit calculation.

1. **CG1--2 accepted.** The C multiplier on the first leg in the second
   FA8 term is precisely G_d(-r); the time jet must differentiate the
   composite function as -partial_r. No extra normalization is needed.
2. **CG3 accepted and strengthened.** Finite propagation includes weak
   first jets for the L2 initial source, including its nonzero boundary
   trace. Its printed |r| L2 bound is correct. CA8--9 replace that growth
   by a uniform constant for the actual compact source class. They do
   not assert support for a finite spectral band.
3. **CG4 accepted.** The physical static-frame action has exactly the
   three converted jets displayed there. CA5--7 control its boundary
   factors on both low and high parts; no unbounded inverse-lapse
   constant is hidden in the global estimate.
4. **CG5 now proved with P(r)=(1+r)^(3/2)**, in the iterated cutoff and
   dominated spatial-exhaustion scope of CA13. In particular the result
   is stronger than multiplying a generic linearly growing causal norm
   by the thermal estimate. It remains an absolute sufficient metric
   criterion, not a test already passed by the actual cap.
5. **CG8's counterexample is valid for that criterion.** At u=0,t=v,
   the chart tends to the regular point (a/2,0,a/2), while the displayed
   boost yields H_hat_tt~exp(2v)/16 for M_TT=1 near that point. Any
   nonempty bounded source support is within distance v+O_C(1) of
   (v,0); hence that observation lies in C_r for r in a fixed-width
   strip above t+O_C(1). The positive norm integrand is bounded below
   there for every P>=1. A tensor smooth and compact in a Poincare box
   can therefore have infinite N_P. This is neither the actual cap
   nor a tensor satisfying its homogeneous equation, as the parent says.
6. **No new radiation or physical-cap claim.** CG9--10 keep the needed
   null component and conditional radiation hypotheses visible. This
   review supplies neither those scalar radiation limits nor their
   signed angular cancellation, and it does not endorse a nonzero
   divergence from that candidate asymptotic. The parent's CG8 warning
   and the failure of the boost-only majorant are sufficient to reject
   automatic extension of CA13 to the actual cap.

Parent input at this read (199 lines):

```text
holographic_bulk_causal_fold_argument_20261026.md
d42eafd505caba3cf472efbd8000b1ad84fa5f16e5c2b8a6397a98f0119a2083
scope: independent acceptance of CG1--5 and the CG8 criterion
counterexample; CG9--10 read for scope, radiation limit not proved here.
```

This completes the assigned analytic domain calculation. Only this
owned review was written. The actual-cap membership/paired horizon
limit remains open; no old frozen note or parent was edited.

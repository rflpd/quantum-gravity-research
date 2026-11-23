# Actual fixed-angle source: sharp polynomial energy domain

26 October2026. Parent analytic calculation for the original minimally
coupled scalar, m^2=-3/4 and the normalizable Delta=3/2 boundary condition.
The wave equation at this particular mass admits the following conformal
coordinate simplification. Its metric variation still uses the MINIMAL
stress; no conformal improvement of that stress is made.

## 1. Exact optical coordinate and unitary transformation

Use the actual wedge operator and source from
[OD6--9](holographic_bulk_ordered_replica_domain_review_20261025.md):

```text
N^2=rho^2-1,  dmu_h=rho/(rho^2-1) drho du,
A=-N^2/rho partial_rho[rho N^2 partial_rho]
                         -N^2/rho^2 partial_u^2+N^2 m^2,
h=sqrt(A), q_c,theta=N^2 s_c.
```

Put v=arccoth(rho), so rho=coth(v), N=csch(v), v>0. Directly,

```text
gamma/N^2=dv^2+cosh(v)^2 du^2=:g_opt,
dmu_h=coth(v) dv du=N dmu_opt,
U q=sqrt(N) q,
U A U^-1 = -Delta_opt-1/4=:A_opt,
Delta_opt=partial_v^2+tanh(v)partial_v+sech(v)^2 partial_u^2.
                                                               (OS1)
```

U is unitary between the displayed positive scalar L2 spaces. The AdS
boundary is v=0 and its Delta=3/2 condition becomes Dirichlet there.
The horizon is v=infinity, not v=0. Reflection across v=0 is an isometry
of the complete hyperbolic plane in these Fermi coordinates. The
Dirichlet A_opt is its odd sector for -Delta_H2-1/4, a nonnegative
operator. No gravitational state positivity is inferred from this
scalar wave-operator identity.

## 2. The original source has a nonzero Dirichlet-boundary trace

With D=cosh(v)cosh(u)+cos(theta), the exact source chart is

```text
z=a sinh(v)/D, x=a cosh(v)sinh(u)/D, y=a sin(theta)/D,
Q_c,theta:=U q_c,theta
 =sqrt(2pi) (a/D)^(5/2) tau(z) f_c(x,y).                 (OS2)
```

Here tau=-w', ell=.16, epsilon=.04 and R=.4 retain their original
values. The implementation [CollarWeight](../scripts/holographic_bulk_collar_smear_transport.py)
gives tau(0)=1/(epsilon^2 normalization)>0. The heat Gaussian is positive;
the [cap filter](../scripts/holographic_bulk_heat_preparation.py) is positive
inside its own bank beyond g=tanh(.25)/2 and vanishes at or inside that gap.

Fix any angle for which this source row is nonzero. It lies strictly
inside one angular bank, so D(0,u)>0. The cap support implies

```text
cosh(v)cosh(u) <= a/g-cos(theta) <= 1+a/g.               (OS3)
```

Thus Q is supported in a bounded optical rectangle, including its
possible boundary v=0, and away from the horizon. At each such fixed
angle it has H^1 regularity up to that boundary. The original C2 w
is sufficient for this statement; no analytic or infinitely smooth
radial collar is assumed. Constants here need not be uniform in theta.

Its boundary trace is explicitly

```text
Q(0,u)=sqrt(2pi) [a/(cosh(u)+cos(theta))]^(5/2) tau(0)
       *f_c(a sinh(u)/(cosh(u)+cos(theta)),
                           a sin(theta)/(cosh(u)+cos(theta))). (OS4)
```

For a nonzero row this trace is nonzero on an open set of u. Indeed,
decreasing v at fixed u increases |y|, keeping it inside the same cap;
the Gaussian remains positive and tau(0)>0. The point where the row
was nonzero therefore supplies a nonzero boundary trace nearby. The
exceptional angles 0,pi,2pi have no nonzero finite source row and are
not used to manufacture a trace at the chart's infinity.

## 3. Sharp high-frequency threshold

Oddly reflect Q to the complete optical H2. Its nonzero trace makes
the odd extension jump at v=0. Piecewise H^1 and compact support give
membership in H^sigma for 0<=sigma<1/2. It is NOT in H^(1/2).
For a patch where |Q(0,u)| is bounded below, the opposite-side part
of the fractional seminorm is bounded below by a positive multiple of

```text
int_0^epsilon dv int_0^epsilon dw (v+w)^(-1-2sigma).
                                                               (OS5)
```

The u separation was integrated over a distance comparable to v+w.
The last integral diverges at sigma>=1/2, logarithmically at equality.
This is a local seminorm statement; no exact spectral-cutoff rate is
claimed. Odd reflection is the Dirichlet spectral realization, and
the complete-space shifted Laplacian has the usual elliptic Sobolev
norms. On frequencies >=1 its fractional powers are equivalent to
those of 1-Delta_opt. Consequently, for the ACTUAL row's spectral
measure dmu_q(omega)=d<q,E_h(omega)q>,

```text
int_[1,infinity) omega^(2sigma) dmu_q(omega) < infinity
                              for 0<=sigma<1/2,
int_[1,infinity) omega dmu_q(omega) = infinity.          (OS6)
```

Every higher positive moment with sigma>=1/2 also diverges. This is
stronger information about polynomial regularity than the earlier
absence of all exponential moments. It comes from the original
nonzero lower-collar trace, not a numerical fit or an added sharp source.

For the positive-frequency creation row
`g_q=[(1+n_h)/(2h)]^(1/2)q`, n_h=(exp(2pi h)-1)^-1, the corresponding
UV statement is

```text
1_[1,infinity)(h) g_q belongs to D(h^r) for 0<=r<1,
1_[1,infinity)(h) g_q does NOT belong to D(h).           (OS7)
```

The restriction isolates the UV; it supplies no infrared estimate.

## 4. Consequence for the assembled fold test

The [internal-branch calculation](holographic_bulk_internal_fold_spectral_review_20261026.md)
removes an exponential midpoint term but retains inverse-energy tails.
OS6--7 identify the actual endpoint regularity available for testing
those tails. One cannot grant arbitrarily many Rindler derivatives
to a row merely because its original Gaussian and radial profile look
smooth. At the same time OS6 is not a proof that the assembled diagram
diverges: the vertex's spatial matrix elements, angular integration,
metric cap, remaining rows and contacts can supply additional decay.

The Euclidean PREPARED vector, the complete scalar BKM tangent, the
complete b-cap metric source and this UNEVOLVED fixed-angle scalar row
are different objects. The earlier positive-transfer/prepared-vector
estimates remain intact. No independent endpoint limit is exchanged
with the actual same-c angular/source integration here.

The remaining task is to estimate that assembled integral using the
explicit branch kernel and the actual spatial stress/row matrix elements,
then check the negative-Sobolev causal data criterion. This result is
an actual-source domain constraint, not a physical entropy calculation,
new empirical evidence, a novelty claim or a solution of quantum gravity.

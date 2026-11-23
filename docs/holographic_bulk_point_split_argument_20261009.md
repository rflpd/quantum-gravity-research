# Point-Split Preparation and Interior Forcing

October9,2026. Leading canonical real scalar, dimension3/2 and
mass-squared-3/4, in radius-one Euclidean AdS3. This identifies the
interior source distribution for a specified leading prescription,
not the full boundary action or the physical metric response.

## Prescription and Order

At fixed flat boundary metric, define

```text
Q_epsilon(b) = 1/sqrt(2) average_theta [
 O(b+epsilon e_theta/2) O(b-epsilon e_theta/2)
 - <O(b+epsilon e_theta/2) O(b-epsilon e_theta/2)>_vac * 1 ].
```

The midpoint and angle refer to the stated plane chart; the subtraction
uses the fixed reference vacuum. This is a leading generalized-free
prescription, not all interacting scalar OPE subtractions or the anomalous
dimension/finite normalization of Q_G. Angular projection alone does not
prove finite-cutoff conformal covariance in another chart.

O is already the leading renormalized extrapolate boundary operator.
The code does NOT simulate a finite source radial cutoff. Its order is:
extrapolate at fixed nonzero separation and compact interior observation
support; take coincidence at a fixed positive observation cutoff; then
consider boundary removal. This does not yet derive the metric variation
of a regulated boundary functional. Fixed-reference identity subtraction
leaves connected bulk stress correlations unchanged.

## Canonical Finite-Split Stress

Put D_+-=z^2+|x-b_+-|^2 and k_+-=(z/D_+-)^(3/2)/sqrt(2pi).
With bulk derivatives taken at FIXED split,

```text
K_ab,epsilon = [partial_a k+ partial_b k- + partial_a k- partial_b k+
 - g_ab (grad k+ . grad k- - (3/4) k+ k-)]/sqrt(2).
```

Both kernels obey the canonical scalar equation, hence this bilinear
stress is conserved. With n_+-=d log(z/D_+-), the exact identities
n_+^2=n_-^2=1 and n_+.n_-=1-2z^2 epsilon^2/(D_+D_-) give

```text
trace K_epsilon = 9 z^5 epsilon^2 /
                 [4pi sqrt(2) (D_+D_-)^(5/2)] > 0,
K_ab,0 = 3 H_ab[f]/(16pi sqrt(2)), f=z^3/(z^2+|x-b|^2)^3.
```

The finite split is NOT TT. Its trace cannot be projected out before a
justified limit or accounting for the trace sector. The positive trace
is that of K; the source-action variation of the state has opposite sign.

## Complete Interior Distributional Limit

For compact bulk tests, z>=eta>0, and compact source support,
D_+- >= eta^2. Every fixed-order bulk derivative has a common bound for
small epsilon. Source integration and angular averaging converge in
C-infinity-local, hence against arbitrary compact smooth tensor tests:

```text
int J K_epsilon -> 3 H[F_J]/(16pi sqrt(2)),
delta<T_ab> = -3 H_ab[F_J]/(16pi sqrt(2)),
E^(1) h = -3G H[F_J]/(2sqrt(2)).
```

The minus sign is for action +lambda int JQ and normalized expectation
values. This rules out additional INTERIOR contact distributions in this
specified leading limit. It does not include boundary-reaching tests or
justify interchange with the global gravitational inverse. Since E(HF)=HF/2,
h_part=-3G HF_J/sqrt(2) solves the complete interior forcing. Its physical
boundary and gauge completion remain unidentified.

## Exact Nonuniform Boundary Layer

Only AFTER differentiating at fixed epsilon, set epsilon=lambda z and
rescale b=x+zv. For smooth compact J,

```text
z int J(b) trace K_epsilon(X,b) d^2b -> J(x) chi(lambda),
chi(lambda) = 24 lambda^2/(pi sqrt(2)) int_0^1
 [u(1-u)]^(3/2) / [1+lambda^2 u(1-u)]^4 du
 = 3 lambda^2 (lambda^2+24) / [sqrt(2) (lambda^2+4)^(7/2)].
```

Feynman parametrization and the radial integral derive the first form.
The beta integral reduces to 2F1(4,5/2;3;-lambda^2/4), yielding the second.
In particular chi(2)=21/128 and
chi(lambda)=9lambda^2/(16sqrt(2))+O(lambda^4) near zero.
The kernel is even in v with finite second moment, so the smooth-source
correction at fixed lambda is O(z^2). The limit is orientation independent
and survives angle projection. Finite-z report rows have one fixed
orientation, not a finite-z angle average.

Positive chi proves nonuniform boundary coincidence, not disagreement
of the two sequential limits: the joint path is the obstruction. It is
not an entropy divergence, a new force or proof of a nonzero renormalized
boundary term in a particular physical prescription.

## Boundary Stress Ward Projection

For <T(w)T(0)>=c/(2w^4), h_O=3/4 and <OO>=|epsilon|^-3,
direct application of the holomorphic Ward differential operator gives

```text
<T(w) O(b+) O(b-)> = h_O (b+-b-)^2 |epsilon|^-3 /
                    [(w-b+)^2 (w-b-)^2].
```

With delta=epsilon exp(i theta), a=w-b and |a|>epsilon/2,

```text
delta^2/(a^2-delta^2/4)^2
 = sum_{n>=0} (n+1) delta^(2n+2)/(4^n a^(2n+4)).
```

Every term has nonzero angular spin, so the exterior angle average is
zero. A fixed-direction identity-only subtraction retains the OPE term
(2h_O/(c epsilon))[exp(2i theta)T+exp(-2i theta)Tbar], with another
1/sqrt(2) for unit Q. Angular averaging removes this spin-two pollution;
its nominal1/c does not make the split divergence safe to ignore.
This does not discard contacts on the shrinking split circle, scalar
operator mixing or boundary counterterms. Source-local contacts differ
from separated correlations; see
[Skenderis, section4.5](https://arxiv.org/html/hep-th/0209067).
An attempted retrieval of the Hartman stress-tensor lecture PDF timed out;
no claim here relies on its unread contents.

## Remaining Gate

Derive boundary variations/counterterms at an explicit source radial
regulator, keeping its relation to the point split explicit. Control the
full regulated Einstein/gauge solution and show that the matched
difference enters the prior uniqueness domain. The interior limit alone
does not establish this. QES contours, matter/reference terms, interacting
state mapping and the full unfitted entropy comparison remain required.

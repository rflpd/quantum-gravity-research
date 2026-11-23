# Assembled cap: a stronger original-source test domain

26 October2026. Parent calculation; scope stated below. No change to the
source, state, regulator or gravitational inverse. This uses the actual
completed b-cap before deciding which c-fold limits it can test.

## 1. Recombine the original banks before estimating the cap data

The [prepared-domain result D2,D9](holographic_bulk_actual_prepared_domain_review_20261025.md)
already proves, for the original completed tensor K_E,b including its
single P_b, the unweighted and weighted H^2(H3) bounds. Its weight is
`w=z^(-alpha)(cosh r_o)^eta`, with alpha,eta nonnegative,
alpha+eta<1 and eta<1/2. The complete elliptic inverse R_E=D_H,E/2
therefore maps this input to H^4(H3), including the weighted norm.
The bank mask alone loses regularity to H^s, 0<s<1/2. That loss is
unnecessary after adding the two original metric-vertex banks:

```text
K_+ + K_- = K_E,b,
e_b=A K_+ + A K_-=A K_E,b,
e_b=(W R_E K_E,b|Sigma, i W nabla_nE R_E K_E,b|Sigma),
||e_b||_Y2 <= C |kappa| ||K_E,b||_X2,                 (AF1)
X2=H^2 intersect w^-1 H^2,
Y2=(H^(7/2) intersect w^-1 H^(7/2))
               x (H^(5/2) intersect w^-1 H^(5/2)).
```

The equality is of Cauchy data. It follows from linearity of the SAME
Euclidean inverse, with the observation value and Wick first normal
derivative already matched in CB1--8. It does not equate the homogeneous
cap evolution with the later sourced mean. Both continued banks keep
their own order; the angular complement and its normal sign remain.
An individually windowed cap cannot use AF1 without its complementary
bank. No endpoint-center reflection factor is introduced.

For a controlled approximation take globally smooth compact K_n tending
to K_E,b in X2. For each n split K_n into its two banks and apply the
already proved bankwise weak extension. Their sum has data A K_n, and

```text
||A K_n-e_b||_Y2 <= C |kappa| ||K_n-K_E,b||_X2 ->0.   (AF2)
```

Do not demand that approximants which vanish in a shrinking seam collar
converge in H^2: they generally do not. The bankwise inner limit uses
H^s; the globally recombined outer limit uses H^2. This preserves the
original source and both bank integrals rather than erasing a seam flux.
AF1 is a consequence of existing elliptic/trace bounds, not a new inverse.

## 2. Explicit negative-Sobolev fold data now suffice

For compact real tensor T let j(T)=(j0,j1) be the original causal metric
cut data, j(T)=data[-C_H T/2]. The known ordered minimal pairing is

```text
Omega(e,j)=(1/(4kappa)) [<e0,S j1>-<j0,S e1>],
S=I-g tr/2.                                           (AF3)
```

Duality uses a positive bundle regularity norm; S and the Lorentzian
contraction remain explicitly in the bilinear. In particular a sufficient
unweighted distribution norm for the folded data is

```text
N(j)=||j0||_H^(-5/2)(Sigma)+||j1||_H^(-7/2)(Sigma),
|Omega(e_b,j)| <= C |kappa|^-1 ||e_b||_Y2 N(j).         (AF4)
```

More generally use the dual of each weighted-plus-unweighted intersection,
not the intersection of the two dual spaces. Thus the respective allowed
slots are `H^(-5/2)+w H^(-5/2)` and `H^(-7/2)+w H^(-7/2)`, with the
infimum sum norm over decompositions. This permits weights only through
the existing cap estimate; it does not assume w is everywhere at least1.
The simple unweighted sufficient class AF4 avoids that extra notation.

For matched regulated fold data j_l with N(j_l-j)->0, the actual paired
limit follows with the explicit error

```text
|Omega(A K_n,j_l)-Omega(e_b,j)|
 <= C |kappa|^-1 [||A K_n-e_b||_Y2 N(j_l)
                            +||e_b||_Y2 N(j_l-j)].     (AF5)
```

This is weaker than requiring ordinary L2 fold data. Uniform N(j_l)
and convergence on a dense smooth Cauchy core also give convergence
against this fixed e_b, by the standard two-approximation argument.
No convergence or uniform bound for the actual fold is assumed here.

## 3. Contacts admitted by this concrete domain

On a compact part of the two-dimensional initial slice, smooth densities
on a curve and their normal derivatives of order m belong to H^(-r)
for r>m+1/2. A point-supported derivative of total order m belongs to
H^(-r) for r>m+1. These are the usual local trace/dual estimates; all
strict inequalities matter. Applying AF4 gives the following sufficient
contact classes, with smooth compact densities on curve segments:

| Cut slot | Curve-supported normal derivatives | Point-supported derivatives |
| --- | --- | --- |
| j0 | m<=1 | m<=1 |
| j1 | m<=2 | m<=2 |

For example a second derivative of a point delta is in H^(-7/2),
whereas a third is not supplied by this estimate. A second curve-normal
derivative requires r>5/2, so it is not covered in the j0 slot at r=5/2.
These statements control a declared fixed contact, not its arbitrary
cutoff-dependent coefficient or an accumulating family of contacts.
Noncompact RT endpoints require the corresponding global/weighted norms;
compact local admissibility is not their endpoint proof.

## 4. Actual missing input and its limits

The c-side must retain the two actual endpoint angles, midpoint W,
oriented real trunk and internal imaginary branches, same-c integration,
both normal-source rows, centering and inherited cutoff/contact order.
Only after assembling them can AF4 or AF5 be tested on their causal data.
The real-trunk divided difference still has a 1/omega tail; AF1 gains
finitely many powers, not exponential frequency damping. It cannot
repair an independently exposed out-of-strip midpoint product.

AF1--5 concern the whole-slice harmonic sewing. They do not select the
right region, convert the current to EH/GHY/RT, identify a geometric T2
with the original two-angle replica coefficient, or complete the
published local-boundary-source dictionary. Those are separate existing
obligations. No physical entropy, nonzero numerical residual, external
peer review or new-physics result is claimed.

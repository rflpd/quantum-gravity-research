# Disjoint Euclidean Exchange and Fixed-Cap Join

October 4, 2026. This advances the existing bulk-reconstruction goal; it
does not replace its completion requirements. The frozen
[protocol](holographic_bulk_exchange_protocol_20261004.md),
[independent analytic review](holographic_bulk_exchange_review_20261004.md)
and [implementation](../scripts/holographic_bulk_exchange.py) distinguish
the Euclidean control from the unfinished selected real-time diagram.

## Domain and Cutoff

Use Euclidean Poincare AdS3, radius one, metric g=delta/z^2, and

```text
f_i=z^3/(z^2+|x-b_i|^2)^3,
H_i=(nabla nabla-g)f_i,
R=|b1-b2|>0,
I_e(R)=integral_(z>=e) dV H1:H2.
```

The finite-cutoff point integral is absolutely convergent. Its removed
point-source cutoff is only a signed radial-cutoff limit, not an
absolutely convergent volume integral. Set s_i=z^2+|x-b_i|^2. Direct
Hessian differentiation gives the density

```text
sqrt(g) H1:H2 = 96z^3/(s1^3 s2^3)
              -576z^5 R^2/(s1^4 s2^4)
              +576z^7 R^4/(s1^5 s2^5).
```

Since H1 is transverse and traceless, integration by parts gives the
lower radial face `-e integral d^2x H1_za partial_a f2`. The other faces
vanish at fixed e. Schwinger parametrization of the transverse integral
and elementary integration of the z powers give the volume reduction.
Writing q=e^2, v=u(1-u), c=R^2v and D=q+c, the boundary reduction is

```text
I_e=24pi q^2 integral_0^1 du
         v^2(4q^3-43q^2c+52qc^2-6c^3)/D^8.
```

The volume reduction yields the SAME rational integrand after expansion.
Thus their separate implementations check two independently derived
algebraic routes, but their shared one-parameter quadrature is not an
independent full-volume numerical measurement. To address that limitation,
the code additionally integrates the unreduced three-dimensional volume
density and two-dimensional radial face directly, with rational maps of
the whole coordinate domain. Both checks use the actual metric densities,
not differentiation of the final pairing formula.

The endpoint scaling u=q t/R^2 gives the exact beta-function moment

```text
integral_0^infinity dt t^2(4-43t+52t^2-6t^3)/(1+t)^8=1/12.
```

The two endpoints yield `lim I_e=4pi/R^6`. Near one source, putting
x=b1+zy, the volume density has a dz/z term proportional to
`(|y|^4-4|y|^2+1)/(1+|y|^2)^5`. Its signed transverse integral is zero,
while its absolute integral is positive. The logarithmic absolute
point-source divergence must not be lost when using the signed limit.

## Exact Fast Evaluation and Retained Failure

The initial 64-node transformed Gauss rule missed the frozen 1e-8
relative accuracy at e/R=.03 and .01. Its function and outputs remain
in the script and report; the threshold was not relaxed. The replacement
uses the exact recurrence

```text
a=1+4(e/R)^2,
J1=atanh(1/sqrt(a))/sqrt(a),
Jn=1/[2a(n-1)(a-1)^(n-1)]+(2n-3)J(n-1)/[2a(n-1)].
```

An exact symbolic reduction of the boundary polynomial gives, with d=a-1,

```text
I_e/(4pi/R^6)=(P(d)+Q(d)J1)/(256a^7),
P=-81d^6-516d^5+10924d^4-86528d^3+38784d^2+1792d+256,
Q=d^2(81d^5+570d^4+2520d^3-30960d^2+88320d-13824),
J1=log((sqrt(1+d)+1)^2/d)/(2sqrt(1+d)).
```

Using d, rather than subtracting nearly cancelling polynomials in a,
improves stability. The exact recurrence equality and unchanged 60-digit
targets are tested. No physical normalization is inferred from numerical
agreement or adjusted to make it occur. This fast implementation is
qualified on the frozen range, not claimed uniformly accurate for every
possible positive scale ratio in machine arithmetic.

## Actual Preparation and Double Exchange

Reuse the fixed smooth compact source and its bra reflection, including
the previously frozen conformal weights. Their boundary supports are
disjoint, with a positive gap. On each quadrature grid,

```text
Rij^2=(b_i-b_j)^2+(eta_i+eta_j)^2,
N= sum_ij wi wj/Rij^6,
B_e=sum_ij wi wj I_e(Rij),
lim B_e=4pi N.
```

The cross norm is compared with the earlier global-mode/boundary source
norm, without refitting its profile. This is the separated ket-bra
pairing, not all possible self-pairings of the source on the cap.

There is an additional analytic question: may the common-cutoff DOUBLE
inverse exchange be replaced by the iterated single inverse and this
bilinear? The independent review supplies a sufficient proof for fixed
disjoint smooth sources. In Euclidean orthonormal tensor norm the complete,
trace-reconstructed kernel obeys

```text
|G2(X,Y)| <= C/r                    for r<=1,
|G2(X,Y)| <= C(1+r) exp(-2r)        for r>=1.
```

All apparently slower and more singular terms cancel in the COMPLETE
five-coefficient kernel. Those cancellations and the tensor residues are
checked symbolically in the review. In a boundary collar, a smooth-source
H has norm O(z) near its support and O(z^3) away. Disjoint supports ensure
that at nearby boundary points at least one factor has the better bound.
Integrating the large-distance kernel bound over transverse separation
reduces the potential joint collar singularity to a multiple of

```text
w^2/(z^2+w^2) [2+log((z^2+w^2)/(zw))] dz dw
```

or its z,w reverse, both integrable. Tangentially separated boundary
patches have only integrable logarithms. The 1/r coincidence singularity
is locally integrable in three bulk dimensions and its collar contribution
is bounded by C z dz. Compact interior regions pose no additional issue.
Thus the norm of the complete double integrand is integrable. Fubini and
dominated convergence apply to common or independent radial exhaustions.

Together with the qualified single-inverse theorem this proves

```text
lim_e integral_Me integral_Me H1:G2:H2
  = integral H1:(G2 H2)
  = integral H1:H2
  = 4pi integral J1(b1)J2(b2)/|b1-b2|^6.
```

Constants depend on the fixed profiles and their support gap. This is
not uniform under a delta-function source limit, does not prove a
coincident contact extension, and does not cover overlapping supports.
The qualification is analytic, not a numerical six-dimensional run.

Restoring the canonical half-vertices and `G_E=32piG G2` gives

```text
D_s,E=(1/4)(3/(16pi))^2(32piG) integral H1:G2:H2
     =(9G/8) integral J1 J2/|b1-b2|^6.
```

For unit composites Q/sqrt(2), the coefficient is 9G/16. This is one
ordered Euclidean exchange topology in the declared bulk-only,
leading-primary, no-extra-finite-metric-source-vertex scheme. It is not a
full interacting two-point function, an anomalous dimension, the selected
real-time placement, or the entropy correction. Additional operator
renormalization and same-order terms are still part of the active goal.

## The Actual Next Calculation

The selected Figure 4(a) keeps one vertex on the fixed Euclidean cap and
the other on an oriented real-time interval. Continuing the already
integrated, unlabelled Euclidean topology does not retain that placement.
The independent review derives, with all finite spatial faces initially
retained, the exact cap Ward formula

```text
I_cap=B_spatial+i integral_Sigma rho d rho dY
        [(U_L^{tb} partial_b F_L)_upper
         -(U_L^{tb} partial_b F_L)_lower].
```

Here F is the smooth source field, with its source gapped from the joins.
The source tensor Wick factors are `U_E^{tau tau}=-U_L^{tt}`,
`U_E^{tau i}=i U_L^{ti}`, and `partial_tau F_E=-i partial_t F_L`.
Define the actual cap-boundary discontinuity with observation-first order
by `C2=i(U_upper-U_lower)`. Under controlled boundary limits the formula
becomes

```text
h_cap=3G (H_L[F]+J_F),
J_F,mn(y)=integral_Sigma rho d rho dY
           C2_mn{}^{tb}(y;0,rho,Y) partial_b F_L(0,rho,Y).
```

This J_F has NOT been evaluated for the actual source. Reflection gives
partial_t F_L(0)=0 but leaves both spatial-gradient terms. It establishes
neither a vanishing nor a nonzero J_F. At finite regulators keep B_spatial
instead of presuming every removed-limit term has the stated value.

With physical scalar discontinuity c_f, canonical half-vertices give

```text
D_a[J1;b2]=-(9G/(32pi)) integral_0^s rho dt d rho dY
             (H_L[F]+J_F):H_L[c_f(y;b2)].
```

Unit normalization of both composites divides this by two. The sign for
an external source variation is separate. The paper's literal opposite
causal ordering must be translated everywhere together, not repaired by
changing a single final sign. Products require the same contour
regulators and a specified smooth external test function before their
boundary values are taken. No homogeneous Einstein mode-only cut is
inserted.

An exact thermal scalar example in the review demonstrates the danger:
continuing a complete Euclidean inverse of constant forcing gives
1/omega^2, whereas the same inverse integrated on a fixed cap gives
cos(omega t)/omega^2. Their initial values and first derivatives agree,
but the missing real-time segment matters later. This example is a
counterexample to the interchange of operations, not an evaluation of
the tensor J_F.

Next evaluate the actual regulated J_F contraction, with the complete
kernel, source, spatial faces and Wick conventions above. Determine its
contribution to the selected placement before using the previously
evaluated bare surface charge. The state dictionary, interacting ledger,
independent feasibility gate and unfitted total bulk comparison remain
requirements of the unchanged ACTIVE goal. No new physics is claimed.

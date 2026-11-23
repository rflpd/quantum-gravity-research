# Replica endpoint: conditional optical pullback and source derivative

2026-10-28. Independent sidecar; only this file written; no nested agents.
Read endpoint results, sewing argument ec6103ae92b3355c0f9d185c8f3449a50f748292e01042ad2fdd0c9617962873,
and its parent review. This review assumes the stated uniform odd optical
C3 leg bound; it does not re-prove the spectral estimate or physical sewing.
Initial guard79% at18:22:56UTC; watcher46516 confirmed live18:22:57UTC.

## 1. A precise finite-order hypothesis and division by the boundary factor

Let I be the original angular interval with positive seam gap. On a
fixed closed optical rectangle B (enlarged if necessary), suppose U_c
is C3 in(theta,v,u), has a C3 odd extension in v, and ||U_c||_C3<=M_c.
The notation U_c here means the differentiated optical LEG, not the
radial preparation moment. Set A_c=U_c/sinh(v). On B,

```text
A_c=(v/sinh(v)) int_0^1 partial_v U_c(theta,lambda v,u)dlambda,
||A_c||_C2 <= C_B M_c.                                  (RP1)
```

The quotient extends evenly through v=0. Each derivative of order<=2
under the integral uses at most3 derivatives of U_c; lambda factors
are bounded. The same estimate holds for differences of optical legs.
All segments(lambda v,u) stay in the chosen rectangle. No Dirichlet
condition is imposed on the original unevolved scalar source.

## 2. Original coordinate derivatives have only polynomial growth

Write X=(x,y),0<=z<=R, |y|>=g>0, H=1+|X|, and

```text
C=a^2+|X|^2+z^2, P=(a^2-|X|^2-z^2)^2+4a^2 y^2,
v=asinh(2az/sqrt(P)), u=atanh(2ax/C),
theta=arg(a^2-|X|^2-z^2+2iay), P>=4a^2 g^2.            (RP2)
```

The atanh argument obeys |2ax/C|<=a/sqrt(a^2+g^2)<1.
Also P<=C_(a,R)H^4 and |D^j P|<=C H^(4-j), j=1,2.
Differentiating these explicit formulas, with the lower bounds above,
gives the sufficient coarse estimates

```text
|D q|<=C H^3, |D^2 q|<=C H^6, q=(theta,v,u),
|D^j(P^(-3/4))|<=C H^(3j), j=0,1,2.                  (RP3)
```

For theta, Dtheta=(A dB-B dA)/P with A=a^2-|X|^2-z^2,
B=2ay: its first numerator has degree<=2; the second derivative has
growth at most H^5. For v use asinh and2az P^-1/2; for u use the
uniform atanh gap and C>=a^2+g^2. Thus RP3 has no hidden z^-1 factor.
The estimates are uniform along every original radial anchor segment.

The physical conversion in the parent review is exact:

```text
dot psi_c=z (2a)^(3/2) P^(-3/4) A_c(q(z,X))=:z B_c(z,X),
|D^j B_c|<=C M_c H^(3j), j<=2,
|partial_X^alpha dot psi_c|<=C M_c z H^(3|alpha|), |alpha|<=2,
|partial_z dot psi_c|<=C M_c H^3.                       (RP4)
```

Only first radial and second tangential derivatives are needed below;
no mixed third derivative of dot psi or all-order radial regularity
is being inferred. Unbounded X is harmless because its cost is polynomial.

## 3. Actual preparation moments and Gaussian source envelope

Use the ORIGINAL U,V,W moments and f_c from endpoint ES2/ES4, replacing
psi_c by dot psi_c and holding f_c,w' fixed. RP4 and finite radial support give

```text
|U[dot psi_c]|<=C M_c H^3,
|partial_X V[dot psi_c]|+|partial_X W[dot psi_c]|<=C M_c H^3,
|partial_X^2 W[dot psi_c]|<=C M_c H^6,
|dot P_cc,zz|+z^-1|dot P_cc,zi|
 <=C M_c H^6(|f_c|+|grad f_c|)<=C M_c exp(-b|X|^2).     (RP5)
```

Here b>0 is fixed using the original bounded centers and heat width.
The cap and its first derivatives remain present. Only bounded w' is
used in these integrals; the actual C2 w is more than sufficient.
No Gaussian decay of the pulled-back leg is assumed. Its polynomial
growth is multiplied by the explicit original Gaussian source factor.
At zero, dot P_zz=B_c+O(z^2), dot P_zi=z C_c,i+O(z^3), with the
same envelope. This follows by integrating RP4 over0<r<z, not by
assuming any extra radial differentiability. All moments vanish at R.

The preparation support stays in |y|>=g,0<=z<=R, hence in the SAME
closed optical compact B. Euclidean orthonormal changes are rotations.
For N=csch(v) and P_geom=P of RP2, the exact measure gives

```text
N^3|dot P_hatE|<=C M_c N^3 z^2 exp(-b|X|^2)
 =C M_c N P_geom exp(-b|X|^2)/(4a^2)<=C M_c/v,
int dtheta N^3|dot P_hatE|<=C M_c/v.                    (RP6)
```

Thus the existing N_EP metric norm and its rough-cap exhaustion apply
unchanged to this source insertion. Its original sign is -dot P/2;
both endpoint rows, normal covariance contact, fixed C0 and metric-word
prescription are retained. This is not another copy of P.

## 4. Branches and a strong derivative of the P slot

Use theta in(0,pi) on y>=g and theta in(pi,2pi) on y<=-g. The constant
2pi adjustment in the second chart has zero derivative. Every radial
anchor segment stays on its own bank. The larger optical rectangle
and angular interval are fixed coordinate neighborhoods, not moved cuts.
No interpolation crosses y=0 or wraps an endpoint through the period seam.
At theta=pi the parent leg is smooth on its original angular interval;
approaching chart infinity from either bank introduces no new branch.

Let D_n=(U_n-U_1)/(n-1), where U_n denotes the optical leg at fixed
original coordinates. Suppose the parent's smoothing estimate supplies
||D_n-dot U||_C3<=C|n-1| on the fixed neighborhoods. Apply RP1--6 to
that DIFFERENCE, whose odd boundary condition is preserved. Linearity
of the original moments gives the quantitative conclusion

```text
||(P_n-P_1)/(n-1)-dot P||_Gaussian <=C|n-1|,
|[(E_fixedF(P_n;H)-E_fixedF(P_1;H))/(n-1)]
                       -E_fixedF(dot P;H)|<=C|n-1| N_EP(H). (RP7)
```

The Gaussian norm is the weighted supremum in RP5. E_fixedF retains
the original endpoint window F_theta and all tensor Wick factors.
This proves the P-SLOT derivative against the actual rough cap once
the optical secant hypothesis holds. Derivatives of the metric/window,
geometry, source coordinates, cut or normalization remain outside RP7.
For finite-variation center measure, integrate the uniform M_c bound;
the same continuous map controls source differences whenever their
optical C3 norms converge. No independent center or boundary source is added.

## 5. Independent read of the completed parent's spectral and domain steps

Read parent RD1--4, including equations RD1--9, at SHA256
a4c49cf517625afed8caa8c600173d3fd07c9779cbb2c4be5aea48afe02a41b2.
Disposition: ACCEPT in its fixed-background P-slot scope. The precise
spectral checks are: |theta-theta'|<=beta-3gamma/2 and
beta n>=beta-gamma/2, hence a positive margin>=gamma; the extra n
derivative multiplies the displayed d_n by -beta p coth(beta n p/2),
which is bounded at threshold and costs only one power at high frequency.
Angular derivatives also preserve the worst O(p^-2) infrared bound.
The local O(p^2) kernel therefore controls mixed spatial/angular jets;
the high-frequency exponential gives every finite shifted-Laplacian
graph norm. Choosing a Sobolev order greater than k+1 in spatial
dimension2 gives the claimed C^k bound, with the odd realization intact.

Integrating this uniform bound for partial_n d_n proves RD4 in C3.
This applies to secants even if the individual vacuum legs lack C3
regularity. RP1--7 verify the remaining RD5--9 steps independently,
including all radial-path and original-coordinate derivatives. The
extended rectangles/angle interval remain fixed and need not impose
an artificial reflecting wall. Source, frequency and metric exhaustion
are dominated in these norms. RD9 is a strong derivative of P alone;
it does not differentiate F_theta, the metric/cut or the full replica row.

Closeout: coordinate core saved18:25UTC and full conditional source proof
18:26UTC, before the18:28 checkpoint; final parent scope saved18:28:03UTC.
Latest guard78% at18:27:58UTC; owned watcher stopped18:28UTC. No further
physics is required for this assigned review. Meter-report timestamps
18:22:56.355--18:24:56.522 differed by120.167seconds; later gaps were shorter.

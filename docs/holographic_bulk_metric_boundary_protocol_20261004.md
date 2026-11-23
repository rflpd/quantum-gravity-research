# Full Tensor Metric Boundary Protocol

October 4, 2026. Determine the conformal-boundary response of the SAME
frozen covariant TT inverse U, rather than rechecking its Einstein
projector. This is needed to determine actual fixed-fold metric Cauchy
data. A proved map for this inverse still does not identify a physical
graviton operator or complete the prepared entropy pairing.

## Exact Tensor Reduction

With Y depth epsilon and X fixed in the interior, write

```text
Z=c/epsilon+b*epsilon,  c=(z_X^2+(x-x_X)^2-(t-t_X)^2)/(2z_X),
b=1/(2z_X), p_a=c_a/epsilon+b_a*epsilon,
q_z=-c/epsilon^2+b, M_az=-c_a/epsilon^2+b_a.
```

Use the existing raw coefficients B1,...,B5, not a new trace-deleted
kernel. Direct contraction gives

```text
U_ab,zz = B1*g_ab/epsilon^2 + B2*p_a*p_b*q_z^2
          +2B3*M_az*M_bz + B4*(g_ab*q_z^2+p_a*p_b/epsilon^2)
          +2B5*q_z*(p_b*M_az+p_a*M_bz).
```

The leading Euclidean expansion is

```text
U_ab,zz = epsilon*a_ab + O(epsilon^2 log epsilon),
a_ab=(3c_a c_b-g_ab c^2)/(pi c^5)
    =(2/pi) H_X,ab[(2c)^-3].
```

Test this algebra for arbitrary component symbols before assigning an
actual source. It is not, by itself, a causal distributional proof.

## Causal Moments and Remainder

For earlier X use C_F=i(F_lower-F_upper). The two leading invariant
combinations are

```text
F_G=B1+Z^2 B4 = -1/(pi Z^3)+O(log Z/Z^4),
F_P=Z^2 B2+2B3+B4+4ZB5 = 3/(pi Z^5)+O(log Z/Z^6).
```

Their complete causal moments are respectively (0,0,2) through degree2
and (0,0,0,0,-6) through degree4. Use canonical analytic boundary values
at both null endpoints. For a circle of radius R>1 the moment inside
the circle is -integral_-pi^pi Z^(n+1) F(Z) dtheta. Add the EXACT reflected
tail from Z<-R; omitting it generally gives the wrong moment. For u=-1/Z,

```text
tail_G,n=3(-1)^n/8 integral_0^(1/R)
              (4+u^2)u^(2-n)/(1-u^2)^(7/2) du,
tail_P,n=-15(-1)^n/8 integral_0^(1/R)
              (4+3u^2)u^(4-n)/(1-u^2)^(9/2) du.
```

Check these formulas against the full analytic kernel banks. The full
kernel's integer-pole cancellations and canonical half-integer endpoint
extensions are inherited from the frozen global/join analysis, not from
a pointwise discontinuity alone.

The other radial combinations must start sufficiently far down their
large-Z expansions that their total distributional order is at least
epsilon^2 log epsilon. Moment subtraction and their reflected tails
then give U_C,ab,zz/epsilon -> (2/pi)H_X C_K3 in finite smooth boundary
test norms on compact interior observation collars, including any fixed
number of observation derivatives. This claim must be challenged
independently before using it for full Cauchy data.

## Source Flux and Cauchy Data

Source-side TT conservation gives the exact radial face

```text
B_ab^epsilon=(1-epsilon partial_epsilon)
               integral dt dx q_A U_C,ab,zz.
```

The actual source has q_A=A/epsilon+O(epsilon), A=-pi*j/2, in the
required differentiated test norms. If the distributional limit and its
scale derivative hold, this face tends to -H[q_A]. The frozen join
analysis gives zero equal-time U_C and zero first jet for temporal source
legs, so the initial-face term has zero value and first observation jet.
These facts would identify the fixed-fold inverse Cauchy data with
-alpha H[q_A], and the action-normalized response -16piG U_C J with
(3G/sqrt(2))H[q_A]. Do not infer off-slice equality from this statement.

## Checks

Require exact symbolic leading coefficients and order bounds. At 60-digit
precision, check both complete moment lists on radii3 and5 to 1e-30
absolute, and full-kernel reflected banks to 1e-7 relative. As an
independent smooth-test control, pair the complete radial tensor formula
against exp(-(c+.3)^2) along an upper displaced contour, with
(g,c_a,c_b,b,b_a,b_b)=(1,.3,-.4,.5,.1,-.2). Its causal value is twice the
imaginary part. Compare displacements .3 and .45 at epsilon=.01 to 1e-25
relative. Record epsilon=.04,.02,.01,.005 approach to the unfitted target
g*f''(0)-c_a*c_b*f''''(0)/4; require the last halving to reduce the error.
This synthetic test does not replace the actual source proof or certify
the earlier failed scalar-face quadrature. Freeze reports, replay, and
retain all failures and the original goal's remaining requirements.

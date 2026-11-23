# Actual affine-wavepacket metric and its surface force

2026-10-24. Prospective calculation. The preceding goal turn made verified
progress: the actual mixed-source canonical matter force passed independent
mode, spatial-energy and null-flux checks. This turn computes its matching
leading metric response, a necessary same-order input to the surface ledger.
No complete entropy or selected pure-source diagram is claimed.

## State and constraints

Use exactly the normalized wavepacket and affine probability derivative
in [the null-force argument](holographic_mixed_null_force_argument_20261024.md).
Delta=D=3/2, m^2=-3/4, unit AdS radius and minimal canonical stress remain
fixed. Denote the probability by epsilon; T>=1 is the preparation gap.
Let v(t,r)=sum c_n u_n(r)exp[-i(D+2n)t], sum|c_n|^2=1. The coefficients
and KG-normalized radial modes are already independently checked. Retain
every coherent radial cross term, including their time dependence.

For A=1+r^2, vacuum-subtracted stress is

```
T_tt=|v_t|^2+A^2|v_r|^2+A m^2|v|^2,
T_rr=|v_r|^2+|v_t|^2/A^2-m^2|v|^2/A,
T_tr=2 Re(v_t conjugate(v_r)),
T_phiphi=r^2[|v_t|^2/A-A|v_r|^2-m^2|v|^2].                 (1)
```

In diagonal areal gauge write
ds^2=-(A+epsilon G a)exp(2epsilon G b)dt^2
+dr^2/(A+epsilon G a)+r^2dphi^2. The established leading constraints give

```
a(t,r)=-16pi integral_0^r ds s T_tt/A,
b(t,r)=-8pi integral_r^infinity ds s[T_rr+T_tt/A^2],
hhat_rr=-a/A^2, hhat_tt=-a-2A b, hhat_tr=hhat_phiphi=0,
a_r=-16pi r T_tt/A, b_r=8pi r[T_rr+T_tt/A^2],
a_t=-16pi r A T_tr.                                        (2)
```

Regular-center and boundary-clock conditions are a(t,0)=0 and
b(t,infinity)=0. No homogeneous mass or lapse constant is fitted. The
last equation will be checked against a_t obtained by differentiating
the stress integral, rather than used to construct it. The full angular
Einstein equation will be checked with a direct metric-jet Ricci operator.
Solving two radial constraints alone is insufficient verification.

For stable integrals at every radius, set u=1/sqrt(1+r^2). Then

```
a=-16pi integral_u^1 dx T_tt(t,r(x))/x,
b=-8pi integral_0^u dx [T_rr(t,r(x))+x^4 T_tt(t,r(x))]/x^3.  (3)
```

For D=3/2 and a finite radial-mode sum, the first integrand is a polynomial
in x^2 and the second also has smooth nonnegative powers of x. This follows
from u_n=(-1)^n x^D P_n^(0,D-1)(2x^2-1)/sqrt(2pi) and
dr/dx=-1/(r x^3). No large-r subtraction of two fitted masses is needed.
The continuum mode tail remains controlled by the fixed positive source
gap; the numerical mode cutoff is checked separately.

Time derivatives are exact spectral factors -i(D+2n). Radial second
derivatives follow from the mode KG equation
A u_n''+(1/r+3r)u_n'+[(D+2n)^2/A-m^2]u_n=0. Differentiate the quadratic
stress and (3) for time jets, and (2)'s radial integrands for radial jets.
Use the complete metric jets in the physical three-dimensional Einstein
operator. The existing four-dimensional helper may be used with one inert
flat coordinate only if its Ricci trace is restricted to the physical3D
block before forming the Einstein variation.

An independent integral and mode-energy control is

```
a(t,infinity)=-8 E_T, E_T=sum_n(D+2n)|c_n|^2,
primary: a=-8D[1-A^(1-D)], b=-4D A^(-D), hhat_tt=8D.          (4)
```

The total energy is time independent, although the interior metric for
finite T is not. The old pure-source tangent's vanishing mass must not
be transferred. These first-order constraints do not settle higher-order
mass renormalization, scalar frequency shifts or ADM binding energy.

## Metric force in the same surface frame

At t=0 and interval half-angle alpha=pi/4, put C=csc(alpha), B=cot(alpha),
H=cosh(Y), S=sinh(Y). The original geodesic has

```
r^2=S^2+B^2 H^2, A=C^2 H^2,
e^r=C^2 H S/r, e^phi=B/r^2,
n^r=C B H/r, n^phi=-C S/r^2.                               (5)
```

Here e is its unit tangent and n its inward unit spatial normal. They
are parallel along the background geodesic. At the time-symmetric slice,
only hhat_rr=-a/A^2 contributes to a spatial length variation. Covariant
differentiation gives the metric force

```
f_n=(1/2)n^k e^i e^j nabla_k hhat_ij
                     -e^k n^i e^j nabla_k hhat_ij
   =n^r[(e^r)^2 a_r/(2A^2)-(e^r)^2 r a/A^3
                                    +r(e^phi)^2 a/A],
fhat_p=fhat_m=f_n/2.                                      (6)
```

The division by two follows from the null frame g_pm=1/2; the sum of
the two null vectors is n. A separate analytic model review and a direct
normal-graph metric-area check must challenge (6) before using it in a
QES result. Setting time-reflection-odd metric derivatives to zero away
from t=0 would invalidate the Einstein check.

For the direct check choose p=m=q(Y)=delta u(Y), compactly supported.
The exact background embedding at t=0 is

```
X1=sqrt(1+q^2)sinh(Y),
X2=B sqrt(1+q^2)cosh(Y)+C q,
r=sqrt(X1^2+X2^2), phi=atan2(X1,X2),
L0=sqrt(1+q^2+q'^2/(1+q^2)),
L_h[q]=(1/2)integral hhat_rr(r) r'(Y)^2/L0 dY.
```

Central differences of L_h[delta u] at delta=0 must agree with
integral f_n u dY. This is an independent coordinate-area calculation,
not a reuse of the force formula or a quantum entropy assumption.

From v=O(r^-D), a=-8E+O(r^-1), a_r=O(r^-2), b=O(r^-3), equation(6)
gives f_n=O(exp(-3|Y|)). The already checked matter force is O(exp(-4|Y|)).
Thus the combined forcing F_a=fhat_a+4s_a is integrable. The decaying
J=1-partial_Y^2 Green solution generally has an exp(-|Y|) tail, rather
than inheriting the forcing's faster exponent. A separate surface solve
must check these tails and its fixed-endpoint terms explicitly.

## Completion boundary

After successful checks, use the actual fhat with the checked s in
[the mixed surface ledger](holographic_mixed_surface_orderG_20261024.md).
The present metric and force are first-order expectation responses,
not a graviton two-point function, a selected exchange diagram, a
second-order fixed-surface metric, or a complete entropy. The free-algebra
identification and entropy shape/domain qualifications remain those of
the existing reviews. No dense production is justified by this pilot alone.

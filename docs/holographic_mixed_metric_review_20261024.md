# Actual affine one-particle metric: independent analytic review

2026-10-24. Bounded internal analytic review. Only this file is written.
No parent implementation, numerical pilot, quadrature, replay, or QES
calculation was executed. Standalone symbolic algebra checked the Einstein
variation and several elementary identities without importing parent code.

The proposed constraints, their signs and normalization, the spatial force,
and `fhat_p=fhat_m=f_n/2` are correct. The primary potentials are correct.
The endpoint estimates `f_n=O(exp(-3|Y|))`, `s=O(exp(-4|Y|))`, and a
generically `exp(-|Y|)` decaying Green solution are also correct. No analytic
correction to the frozen metric argument or protocol is indicated.

Inputs are the [mixed surface ledger](holographic_mixed_surface_orderG_20261024.md),
[mixed null-force review](holographic_mixed_null_force_review_20261024.md),
[October 4 finite-shape review](holographic_bulk_finite_shape_review_20261004.md),
and [Fock constraint protocol](holographic_bulk_fock_constraint_protocol_20261004.md).
The preparation and null-force arguments and canonical radial modes were
also read. The subsequently available [metric argument](holographic_mixed_metric_argument_20261024.md),
[protocol](holographic_mixed_metric_protocol_20261024.md), and
[implementation](../scripts/holographic_mixed_metric.py) were inspected
without execution. The older review supplies the general geometry, not
the mixed state's stress or its special pure-source displacement.

The review concerns the coefficient of `epsilon G` in the metric, with
unit AdS radius, `D=3/2`, `m^2=D(D-2)=-3/4`, minimal coupling, standard
reflecting boundary conditions, and fixed boundary time. Its conclusions
do not require interpreting the canonical modular-energy force as a
finite-probability entropy derivative.

**The number-state contraction retains all radial interference.** Write

```text
v(t,r)=sum_n c_n u_n(r) exp(-i omega_n t),
omega_n=D+2n,  sum_n |c_n|^2=1,
delta W(X,X')=v(X)v*(X')+v*(X)v(X').                         (R1)
```

The canonical, vacuum-subtracted real-scalar stress is therefore

```text
T_munu=2 Re(partial_mu v conjugate(partial_nu v))
       -g_munu[partial v . conjugate(partial v)+m^2 |v|^2].

T_tt=|v_t|^2+A^2|v_r|^2+A m^2|v|^2,
T_rr=|v_r|^2+|v_t|^2/A^2-m^2|v|^2/A,
T_tr=2 Re(v_t conjugate(v_r)),
T_phiphi=r^2[|v_t|^2/A-A|v_r|^2-m^2|v|^2], A=1+r^2.       (R2)
```

For example the summand of `T_tt` is
`c_n conjugate(c_m) exp[-i(omega_n-omega_m)t]` times
`omega_n omega_m u_n u_m+A^2 u_n' u_m'+A m^2 u_n u_m`.
Replacing this double sum by its diagonal would change the state and its
interior metric. Reality of the preparation gives `v(-t)=conjugate(v(t))`:
the diagonal stresses are even and `T_tr` is odd. In particular the first
metric time derivatives vanish at zero, but the second generally do not.

**An independent Einstein variation fixes the constraints.** Define
`E_munu=G_munu-g_munu` and expand the proposed diagonal areal metric.
The coefficient of `epsilon G` in its covariant Einstein equation is

```text
delta E_tt = -A a_r/(2r),
delta E_rr = a_r/(2rA)+b_r/r,
delta E_tr = -a_t/(2rA),
delta E_phiphi = r^2[a_rr/2+A b_rr+3r b_r+a_tt/(2A^2)].      (R3)
```

Every expression must equal `8pi T_munu`; the other components vanish.
These formulas follow directly from the metric's connection and Ricci
tensor, and were also checked by standalone symbolic differentiation of
the full three-dimensional ansatz. In particular the last line retains
`a_tt` on a reflection slice. No assumption of a static finite-gap state
is permissible in that equation.

Solving the first two lines with regular center and fixed clock gives

```text
a_r=-16pi r T_tt/A,
b_r=8pi r(T_rr+T_tt/A^2),
a(t,r)=-16pi integral_0^r ds s T_tt(t,s)/(1+s^2),
b(t,r)=-8pi integral_r^infinity ds s[T_rr+T_tt/(1+s^2)^2],
hhat_rr=-a/A^2,  hhat_tt=-a-2A b.                          (R4)
```

Regular modes have `v_r=O(r)` at the center, hence `a=O(r^2)` and finite
`b`. These conditions remove the homogeneous mass constant; `b(infinity)=0`
removes the time-dependent homogeneous lapse. There is no free mass shift
to fit to an entropy coefficient.

Stress conservation supplies the independent time identity:

```text
partial_t(r T_tt/A)=partial_r(r A T_tr),
a_t=-16pi r A T_tr.                                       (R5)
```

The center term vanishes. The other conservation equation is

```text
-partial_t T_tr/A+(1/r)partial_r(r A T_rr)
              +r(T_rr+T_tt/A^2)-T_phiphi/r^3=0.            (R6)
```

Substitution of (R4)-(R5) in the angular line of (R3) gives exactly (R6).
Thus conserved KG stress supplies analytic closure of all components.
The parent's separately implemented all-component Ricci and independent
time-integral checks remain useful verification of the actual metric jets.

KG normalization and the radial KG equation imply

```text
4pi omega_n integral_0^infinity r u_n^2/A dr=1,
2pi integral_0^infinity r T_tt/A dr
                 =E=sum_n omega_n |c_n|^2,
a(t,infinity)=-8E.                                       (R7)
```

For unequal modes, radial integration by parts makes the gradient-plus-mass
bilinear equal to `omega_m^2 integral r u_n u_m/A`; orthogonality kills
the cross terms in the total energy. The boundary term behaves as
`r^(2-2D)` and vanishes for `D=3/2`. Cross terms do not vanish in the
partial radial integrals (R4). The energy is positive, time independent,
and distinct from the old vacuum-to-pair tangent's zero energy derivative.

**The compact radial integrands are regular polynomials at finite cutoff.**
With `x=A^(-1/2)`, `r dr=-dx/x^3`, so

```text
a=-16pi integral_x^1 dz T_tt(t,r(z))/z,
b=-8pi integral_0^x dz [T_rr(t,r(z))+z^4 T_tt(t,r(z))]/z^3. (R8)
```

To exhibit the regularity rather than infer it from quadrature, write a
finite mode sum as `v=x^D P(t,z)`, `z=x^2`, where P is a polynomial, and
put `R=D P+2z partial_z P`. Then

```text
T_tt/x = x^(2D-3)[z |P_t|^2+(1-z)|R|^2+m^2|P|^2],
(T_rr+x^4 T_tt)/x^3
        =2x^(2D-1)[(1-z)|R|^2+z |P_t|^2].                 (R9)
```

At `D=3/2` these are polynomials in `x^2`; the second starts at `x^2`.
The cancellation of the mass term in the second line is exact. For a
cutoff `n<=N`, their degrees in x are at most `4N+2` and `4N+4`.
Consequently the 64-node and 96-node radial Gauss rules both integrate
the finite `N=24` polynomials exactly in exact arithmetic. Their comparison
chiefly checks floating-point evaluation and assembly, while the separate
mode/source checks address the continuum preparation. Positive-gap
exponential mode bounds control every fixed number of derivatives; none
of these polynomial statements is an interacting entropy error bound.

**The metric force has the proposed sign.** On the reference spatial
geodesic the nonzero background spatial connection coefficients are

```text
Gamma^r_rr=-r/A,  Gamma^r_phiphi=-Ar,
Gamma^phi_rphi=Gamma^phi_phir=1/r.                         (R10)
```

The supplied `e,n` obey `e.e=n.n=1`, `e.n=0`, `nabla_e e=nabla_e n=0`.
Set `h=hhat_rr=-a/A^2`. The nonzero spatial covariant derivatives needed
in the force are

```text
nabla_r hhat_rr=-a_r/A^2+2ra/A^3,
nabla_phi hhat_rphi=nabla_phi hhat_phir=-ra/A.              (R11)
```

The terms proportional to `n^phi e^r e^phi` cancel between the two
contractions. The result is exactly

```text
f_n=(1/2)n^k e^i e^j nabla_k hhat_ij
                    -e^k n^i e^j nabla_k hhat_ij
   =n^r[(e^r)^2 a_r/(2A^2)-(e^r)^2 ra/A^3
                                      +r(e^phi)^2 a/A].   (R12)
```

An independent connection check gives
`delta Gamma^r_rr=-a_r/(2A)+ra/A^2` and
`delta Gamma^r_phiphi=-ra`; contracting
`-n_mu delta Gamma^mu_ij e^i e^j` reproduces (R12). Thus this f is the
mixed length-variation density, and is the negative of the fixed-curve
metric variation of the normal geodesic curvature.

Let `tau=A^(-1/2)partial_t` be the unit future timelike normal. The actual
null basis is `l_p=(n+tau)/2`, `l_m=(n-tau)/2`, with `g_pm=1/2` and
`l_p+l_m=n`. The timelike force vanishes on the reflection slice, so

```text
fhat_p=fhat_m=f_n/2.                                      (R13)
```

An equal-component graph `p=m=q` has physical spatial displacement `q n`.
There is no additional square root of two. Lapse b is absent from this
spatial length force because the slice has `dt=0`; it remains essential
to the spacetime Einstein equations.

**Direct differentiation of the normal graph gives the same target.**
Use the embedding in the new metric argument, with `q=delta w(Y)`.
At `delta=0` it obeys

```text
partial_delta r=w n^r,
partial_delta r'=(w n^r)',
partial_delta L0=0,
L_h[q]=(1/2)integral h(r) r'^2/L0 dY.
```

It follows, before discarding endpoints, that

```text
partial_delta L_h[delta w]|0
 = integral [(1/2)h_r n^r(e^r)^2 w+h e^r(n^r w)'] dY
 = integral n^r[-(1/2)(e^r)^2 h_r-h(e^r)']w dY
                                      +[h e^r n^r w].    (R14)
```

The background geodesic equation gives
`(e^r)'=(r/A)(e^r)^2+Ar(e^phi)^2`; inserting h reduces the interior
coefficient to (R12). The endpoint term vanishes for the specified compact
probe. Hence the centered difference of L_h has target `integral f_n w`,
without a factor two or a stationarity assumption. The implementation's
graph and compact-probe derivative agree with these identities by inspection.

**Exact primary controls include a force which changes sign.** The
normalized primary is `v_0=exp(-iDt)A^(-D/2)/sqrt(2pi)`, giving

```text
T_tt=D(D-1)/pi A^(1-D),
T_rr=D/pi A^(-D-1),  T_tr=0,
a=-8D[1-A^(1-D)],  a_r=-16D(D-1)r A^(-D),
b=-4D A^(-D),  hhat_tt=8D.                               (R15)
```

In particular `a=-12+12/sqrt(A)`, `b=-6 A^(-3/2)`, and `hhat_tt=12`.
The finite constant `hhat_tt` is compatible with fixed boundary time:
`hhat_tt/A` tends to zero. It is not a boundary-metric deformation.

For `D=3/2`, set `Q=sqrt(A)=C cosh(Y)` and use `C^2=1+B^2`. Inserting
(R15) in (R12) and simplifying gives the exact rational control

```text
f_n,primary(Y)
 =6B[2Q^3+Q^2-4C^2 Q-3C^2]/[Q^4(Q+1)^2].                (R16)
```

At the specified angle this becomes

```text
C=sqrt(2), B=1, Q=sqrt(2) cosh(Y),
f_n,primary=6(2Q^3+Q^2-8Q-6)/[Q^4(Q+1)^2],
f_n,primary(0)=6(1-sqrt(2)),
f_n,primary=12/Q^3-18/Q^4+O(Q^-5).                        (R17)
```

The null force is half of each expression. The primary metric force is
even in Y, negative at the midpoint, and positive sufficiently far out.
Positivity or negativity of the canonical matter force does not determine
the pointwise sign of this metric force.

There is also a purely analytic integrated metric control. For the primary
define `L1(alpha)=(1/2)integral hhat_YY dY`. Direct radial-metric integration
gives, for `0<alpha<pi/2`,

```text
L1=12[1-alpha cot(alpha)]
                       -3pi[1-cos(alpha)]^2/sin(alpha).   (R18)
```

For example its integrand is
`6(Q^2-C^2)/[Q^3(Q+1)]`; partial fractions reduce it to integrals of
`sech(Y)`, `sech(Y)^2`, `sech(Y)^3`, and
`1/[C cosh(Y)+1]`. The last integral is `(pi-2alpha)/B`.
Changing alpha at fixed Y moves the geodesic by `-C cosh(Y)n`, with zero
tangential component. Equation (R14)'s endpoint term still vanishes for
this profile, so at `alpha=pi/4` the exact weighted metric-force moment is

```text
integral cosh(Y) f_n,primary(Y) dY
 =-sin(alpha) partial_alpha L1
 =6sqrt(2)+(3sqrt(2)-15/2)pi.                              (R19)
```

This is a metric-area identity, not a new entropy or QES calculation.

**The nonzero total mass fixes the leading force tail.** The gapped,
normalizable mode sum has an asymptotic expansion

```text
v(t,r)=U(t)r^-D+O(r^(-D-2)),
U(t)=sum_n c_n (D)_n/n! exp(-i omega_n t)/sqrt(2pi).
```

The exponential preparation bounds allow the needed radial and time
derivatives. For `D=3/2` let `K(t)=24pi|U(t)|^2`. Equations (R2)-(R4) give

```text
T_tt=(3/2)|U|^2 r^-1+O(r^-3),
T_rr=3|U|^2 r^-5+O(r^-7),
a=-8E+K/r+O(r^-3),  a_r=-K/r^2+O(r^-4),
b=-K/(2r^3)+O(r^-5),
hhat_tt=8E+O(r^-3),  hhat_rr=8E/r^4+O(r^-5).              (R20)
```

The `r^-1` terms cancel in `hhat_tt`; imposing its decay to zero instead
of fixing its boundary conformal metric would incorrectly remove the mass.
Since `n^r=B+O(r^-2)` and `e^r=sign(Y)r+O(r^-1)`, (R12) yields

```text
f_n=8EB/r^3-(3/2)BK/r^4+O(r^-5)
   =(64EB/C^3) exp(-3|Y|)+O(exp(-4|Y|)).                  (R21)
```

At `alpha=pi/4`, its leading coefficient in the second line is
`16sqrt(2)E`, strictly positive. This sharper statement explains why the
metric force has a slower endpoint falloff than the canonical matter
force. Removing the asymptotic mass would remove a physical leading term.

The metric contractions relevant to endpoint integrations by parts obey

```text
hhat_YY=O(exp(-2|Y|)),
hhat_nY=-(a/A^2)n^r e^r=O(exp(-3|Y|)),
hhat_pY=hhat_mY=hhat_nY/2.                               (R22)
```

The supplied null-force review establishes `s_p=s_m=O(exp(-4|Y|))` for
the same preparation. Thus `F=f_n/2+4s` is `O(exp(-3|Y|))` and both
weighted moments `M_+=integral exp(z)F(z) dz` and
`M_-=integral exp(-z)F(z) dz` converge absolutely. For any subsequent
conditional solve with the previously reviewed J, its free-space solution
has the exact representation and endpoint consequences

```text
V(Y)=-integral exp(-|Y-z|)F(z) dz,
V(Y)=-M_+ exp(-Y)+O(exp(-3Y)),       Y -> +infinity,
V(Y)=-M_- exp(Y)+O(exp(3Y)),         Y -> -infinity.        (R23)
```

The first derivatives have the corresponding bounds. Faster decay requires
vanishing weighted moments; it cannot be inferred from the forcing's
decay alone. Reflection makes `M_+=M_-`. A finite source truncation with
free-space Green tails respects this structure; a wall imposing zero
displacement is a different finite problem.

For `vhat^p=vhat^m=V`, the metric mixed-area endpoint term is
`[hhat_aY vhat^a]=[hhat_nY V]=O(exp(-4|Y|))` at each end. The Jacobi
endpoint terms are `O(exp(-2|Y|))`. The background quadratic shape
integrand is `O(exp(-2|Y|))`, the metric mixed integrand is
`O(exp(-4|Y|))`, and the matter mixed integrand is `O(exp(-5|Y|))`.
These estimates justify geometric endpoint exhaustion after retaining the
finite endpoint terms. The faster endpoint powers of the older pure-source
special solution do not transfer to this state. They also do not prove a
noncompact finite-probability entropy differentiation theorem.

The inspected implementation retains coherent mode sums, independent
integrated time jets, both metric components, and the prescribed graph.
Its primary-force insertion uses the correct derivative in (R15).
No analytic issue requiring a frozen-input change was found. The parent
reported terminal pilot and replay success during this review; those runs
were not independently replayed here. Their convergence qualification,
the subsequent conditional joint QES solve, and the full fixed-surface
entropy ledger remain outside this bounded analytic task.

Read-only hashes of the metric inputs inspected here:

```text
docs/holographic_mixed_metric_argument_20261024.md
98b84946e9bfa864a8827140f1ab75446ca3c23bf2592a3ce49a68a656081339
docs/holographic_mixed_metric_protocol_20261024.md
10cce62c13a12919acf43655e92806181c7499e3bfc153b53b8f99ad70b05b48
scripts/holographic_mixed_metric.py
bc3c9e8e377b56c9241dcfa372c5e8e2a03bd907ea5ccc5eeb78e1f3c76dcfdf
```

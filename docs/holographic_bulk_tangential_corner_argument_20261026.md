# Tangential descendants of the retained corner model

2026-10-26. This bounded calculation keeps the original source coefficient
U(x)=3 kappa A(x), the full frame operator and the reflecting slow traces.
It extends a selected reduced model, not the complete prepared cap. In
particular, an exact truncation residual is retained throughout.

## TC1. Full tracefree operator and exact hierarchy

Use y=(a,b,v_t,v_x,u), with q_TT=a+u/2, q_xx=a-u/2,
q_Tx=b, q_Tz=v_t, q_xz=v_x, q_zz=u. The normalized operator is

```text
L = d_T^2-d_x^2-d_z^2+z^-1 d_z
                       +z^-1(B_t d_T+B_x d_x)+z^-2 C,
B_t = [[0,0,2,0,0],[0,0,0,2,0],[2,0,0,0,3],
       [0,2,0,0,0],[0,0,4,0,0]],
B_x = [[0,0,0,2,0],[0,0,2,0,0],[0,-2,0,0,0],
       [-2,0,0,0,3],[0,0,0,-4,0]],
C=diag(0,0,3,3,4).
M_s=(1-r^2)d_r^2+[(2s-3)r I+B_t]d_r+C-s(s-2)I,
r=T/z.
```

Direct differentiation gives, for every smooth U and vector profile f,

```text
L[z^s U(x)f(r)] = z^(s-2) U M_s f
                +z^(s-1) U' B_x f-z^s U'' f.        (TC1)
```

Let f_0 be the previously selected reflecting three-component model,
embedded in slots (a,v_t,u). The formal descendant equations are

```text
M_(3+n) f_n = -B_x f_(n-1)+f_(n-2),
f_-1=f_-2=0,
q_N=sum_(n=0)^N z^(3+n) U^(n)(x) f_n(T/z).           (TC2)
```

The exact finite-sum residual, with no asymptotic remainder suppressed, is

```text
L q_N = z^(N+2) U^(N+1)(B_x f_N-f_(N-1))
                         -z^(N+3) U^(N+2) f_N.      (TC3)
```

No convergence of the infinite hierarchy follows from TC2. The original
initial expansion also contains fixed nonlocal a,c,gamma families. They
must be kept separately or recombined consistently; they are not zero
because this note follows the U family.

## TC2. First descendant and its compulsory source jet

For f_1=(b_1,v_x1), the equation is

```text
(1-r^2) f_1''+(5r I+[[0,2],[2,0]])f_1'
                       +diag(-8,-5)f_1
                         =(-2 v_0,2 a_0-3 u_0).
```

The source-specific initial radial expansion has v_x=(1/2)U' z^4.
For the reflected U branch the first ordinary time jets vanish. Thus
its retained data are f_1(0)=(0,1/2), f_1'(0)=0, rather than zero values.
The equation then gives f_1''(0)=(0,-1/2), f_1'''(0)=(1,0).
This assignment does not dispose of initial jets from the other families
or justify zero data for every higher descendant. See the action review.

## TC3. Exact first forced fractional wavefront

Write delta=1-r. The earlier model proof establishes
f_0=f_analytic+c_* e_- delta^(1/2)+higher fractional terms, c_*>0,
where e_-=(1/2,-1,1) in (a,v_t,u). In the opposite sector let
e_o=(1,-1). Then -B_x e_-=2e_o and B_t e_o=-2e_o.
The leading indicial action of M_s on delta^p e is

```text
p[2p I-(2s-1)I-B_t] e delta^(p-1).                  (TC4)
```

For s=4,p=3/2,e=e_o its coefficient is -3. Consequently

```text
f_1 = analytic -(2/3)c_* e_o delta^(3/2)
                              +higher fractional terms.          (TC5)
```

The homogeneous first fractional exponents here are 5/2 and 9/2.
They cannot cancel TC5, and no logarithm is required at its first power.
Thus this descendant has a bounded first derivative at the front, while
its second derivative has a nonzero inverse-square-root singularity.
This is a statement about the interior side of this model hierarchy;
it is not a regularity or singularity theorem for the full cap.

## TC4. Leading fractional coefficients at every formal order

Alternating even/odd sectors give, inductively, the lowest nonanalytic
terms (analytic terms and higher fractional powers are omitted here):

```text
f_(2m)   ~ E_m e_- delta^(m+1/2),
f_(2m+1) ~ O_m e_o delta^(m+3/2),
E_m=(-1)^m 2^m c_*/(2m+1)!,
O_m=-2 E_m/(2m+3).                                  (TC6)
```

For m>=1 the even forcing of lowest fractional order comes from
f_(2m-2); the -B_x f_(2m-1) term is one fractional power higher.
The even indicial coefficient is -m(2m+1), so
E_m=-E_(m-1)/[m(2m+1)]. In the odd equation both predecessor terms
contribute at the lowest forcing power, with total 2E_m+O_(m-1).
The odd indicial coefficient is -(m+1)(2m+3), giving TC6, with O_-1=0.
All these first forced powers lie below the corresponding homogeneous
fractional powers, so the induction encounters no leading resonance.
Homogeneous analytic solutions only change the analytic part.

TC6 is a formal coefficient theorem, not an infinite-series solution.
For example the even leading-front subseries can be written formally as

```text
c_* z^3 sqrt(delta) sinc(sqrt(2) z sqrt(delta) d_x) U.
```

Here sinc(D)=sum_m (-1)^m D^(2m)/(2m+1)!, so its Fourier multiplier
is hyperbolic, not bounded by one. This notation neither removes the
higher fractional terms nor supplies the original higher initial jets.
It is therefore not used as a propagation estimate or a completed sum.

## TC5. Why an extra power of z does not close the late-time estimate

The earlier pre-front estimate only treated T<z. At fixed T>0 and z->0,
r=T/z tends to infinity. A reflecting tangential fast coefficient can
have f_N^A proportional to r^(N+1), since z^(3+N)r^(N+1) is order z^2.
If its image in B_x f_N-f_(N-1) has a nonzero coefficient at that power,
the first term of TC3 is order z, irrespective of N. Its proposed
forcing norm squared then contains integral z^-5 |z|^2 dz, which
diverges at zero. Actual coefficients or their cancellations must be
calculated before calling this an obstruction for this source.

Accordingly, this note does NOT prove that every finite truncation fails,
or that the full solution fails. It proves that pre-front power counting
alone gives no post-front forcing estimate. The candidate remedies are
a justified tangential resummation with the complete original jets, a
matched boundary construction, or direct causal-source pairing in B2.

## Scope and inherited evidence

The previous [corner argument](holographic_bulk_corner_evolution_argument_20261026.md)
and [action review](holographic_bulk_corner_evolution_action_review_20261026.md)
fix f_0, c_* nonvanishing and its reflecting selection. The
[initial radial argument](holographic_bulk_initial_radial_argument_20261026.md)
fixes the source jets. This is a new derivation from those equations,
not a new published result or external peer review. Exact algebra checks
support the identities; they do not prove convergence, the complete
physical entropy or new physics.

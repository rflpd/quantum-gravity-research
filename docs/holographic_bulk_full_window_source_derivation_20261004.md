# Combined Source Window and Differentiated Boundary Bounds

October 4, 2026. This derivation supplies the source-side assumptions used
in the [independent full-window review](holographic_bulk_full_window_review_20261004.md).
It retains the original probe and source state. The finite scalar-face
quadrature failed refinement and is not used as proof of any limit.

## Insertion Windows in the Original Wedge

The fixed plane source is smooth and compact, with .7<s<1.3 and
1.7<b<2.3. Right-wedge boundary coordinates are
T_B=atanh(s/b), Y_B=log(sqrt(b^2-s^2)), with the previously fixed source
weight j_R=exp(-Y_B)j_P(s,b). For a bulk point

```text
t=exp(Y)*sqrt(rho^2-1)*sinh(T)/rho,
x=exp(Y)*sqrt(rho^2-1)*cosh(T)/rho,
z=exp(Y)/rho,
```

the bulk-boundary null equation is

```text
rho cosh(Y-Y_B)=sqrt(rho^2-1) cosh(T-T_B).
```

On rho<=R, every null pair therefore has
|T-T_B|>=acosh(R/sqrt(R^2-1))=atanh(1/R)>0. Causal ordering agrees with
the sign of T-T_B. The discontinuity of the Delta=3 scalar boundary
kernel is supported on its null distributions, including derivatives.
Multiplication by Theta(T_B-T) selects the future-boundary root on every
compact bulk set. Derivatives of this upper step have disjoint support
there, so applying H_ab commutes with that selection in the bulk interior.

Consequently smearing the insertion-dependent upper windows in equation
(4.36) of the archived paper gives, in that interior,

```text
J_ab=Theta(T) tau_A,ab,       tau_A=3 H[q_A]/(16pi sqrt(2)).
```

This is not a common upper step times the globally homogeneous
commutator. For example the symmetric temporal bump gives
q_R(t,z,x)=q_A(2-t,z,x); at (t,z,x)=(2,.9,2), q_A=0 but q_A-q_R is
nonzero. The [frozen window report](../data/derived/holographic-bulk-full-window-v1/report.json)
tests this negative control and the null-gap formula. The gap vanishes as
R tends to infinity; the conformal boundary must still be treated as a
separate source distribution, not discarded by this interior argument.

## Exact Supported Finite Domain

In the forward wedge t>=0, a point contributing to q_A has a source root
s=t+sqrt(z^2+(x-b)^2). Thus

```text
x-t >= b-s >= .4,
x+t <= b+s <= 3.6,
z <= s-t <= 1.3,
T < T_B <= atanh(13/17).
```

All differentiated jets have the same closed support. The source stays
away from the Rindler horizon. One can choose upper and outer spatial
faces strictly outside this support; those contributions then vanish
exactly. A cutoff z=epsilon inside this original supported region is a
declared regulator, not a proof of regulator independence. Its initial
face is t=0, identical to T=0. An arbitrary small test box cannot be given
the same outer-face conclusion.

For a compact interior observation collar near the initial slice, the
causal travel time from z=epsilon remains bounded below when epsilon is
small. The sharp t=0 endpoint of the radial face can be replaced by a
smooth cutoff in a spacelike collar without changing its pairing. This
licenses smooth compact boundary test estimates there, not a uniform
bound over the entire initial slice or a prepared-leg integral.

## Exact Source Identities

Let u=z^2, R=sqrt(u+(x-b)^2), and introduce the linear functional

```text
F[j](t,u,x)=(1/2) integral db j(t+R,b)/R.
```

Differentiating the future null-root distribution gives q_A=-pi*z^3 F_uu.
Moving boundary derivatives onto the smooth source has no endpoint term:
partial_t F[j]=F[partial_s j] and partial_x F[j]=F[partial_b j]. With
Box_boundary=-partial_t^2+partial_x^2, differentiation of the root kernel
away from z=0 also gives

```text
Box_boundary F=-4(F_u+u F_uu),
Box_boundary^2 F=16(2F_uu+4uF_uuu+u^2F_uuuu).
```

The AdS covariant derivatives then imply the stable normal component

```text
H_zz[q_A]=-pi*z/4 Box_boundary^2 F
        =-pi*z/8 integral db (Box_boundary^2 j)(t+R,b)/R.
```

The mixed components likewise obey, for mu=t,x and the corresponding
source derivative mu=s,b,

```text
H_zmu[q_A]=(pi*z^2/2) partial_mu partial_u Box_boundary F
         =(pi*z^2/8) integral db [g_s(t+R,b)/R^2-g(t+R,b)/R^3],
g=partial_mu Box_boundary j.
```

These identities eliminate the subtraction of leading z^-3 Hessian
terms. They follow from the actual source, not an assumed boundary
series. The normal identity and local jets are checked in the window
report; the mixed differential identity is tested symbolically in
[the source-bound tests](../tests/test_holographic_bulk_full_window_bounds.py).

## Uniform Source Seminorm Bounds

Every fixed number of t,x derivatives merely replaces j by a higher
derivative of the same smooth compact source. On fixed compact x sets,

```text
integral_[1.7,2.3] db/R = O(1+|log z|),
integral_R db/R^2 = pi/z,
integral_R db/R^3 = 2/z^2.
```

The exact source formulas therefore establish, in every fixed finite
boundary test seminorm,

```text
H_zz = O(z(1+|log z|)),
H_zmu = O(1).
```

Differentiating H_zz at fixed b gives

```text
partial_z H_zz=-pi/8 integral db J4/R
              -pi*z^2/8 integral db (J5/R^2-J4/R^3),
J4=Box_boundary^2 j,       J5=partial_s J4.
```

Hence z*partial_z H_zz also is O(z(1+|log z|)) in the same seminorms.
This is sufficient for the radial derivative in the scalar face. The
constants depend on finitely many source derivatives and the fixed sets;
they need not be numerically small. Highly differentiated compact bumps
can make a coarse finite-face quadrature inaccurate despite the bound.

For a common normalizable causal scalar domain, combine these estimates
with the [longitudinal-tail estimate](holographic_bulk_scalar_tail_protocol_20261004.md)
or the review's independent Fourier-Bessel argument. Through any fixed
number of observation derivatives on the compact interior collar,

```text
Phi_3^boundary = O(epsilon^4(1+|log epsilon|)),
Phi_4^boundary = O(epsilon^(2+sqrt(5))(1+|log epsilon|)).
```

The massless scalar also has a bound but cancels algebraically from the
full projector. These source and scalar results do not supply the direct
covector kernel normalization, identify the paper's physical operator,
or permit exchanging this local limit with the full prepared-leg pairing.
Those requirements remain explicit in the independent review and active
goal. No entropy or new-physics conclusion follows here.

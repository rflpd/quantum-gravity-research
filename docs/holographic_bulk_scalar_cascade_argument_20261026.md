# A weaker tail target for the scalar cascade

2026-10-26. The proved result here is a sufficient weighted tail criterion
in ordinary Poincare measure, plus an initial graph-norm observation.
The final scalar propagation estimate is not asserted. Original source,
frame conversion, reflecting realization and Cauchy contacts are retained.

## SC1. Rescaled fields and the exact tail pairing

For the tracefree frame components q=(A,V,U), define

```text
v_A=z^(-1/2)A, v_V=z^(-3/2)V, v_U=z^(-5/2)U.
```

These are exactly the flat scalar normalizations of the tensor rows
in [VA5](holographic_bulk_retarded_value_action_review_20261026.md).
On the physical finite interval wedge0<z<=a, finite-dimensional norm
equivalence gives |q|<=C_a z^(1/2)|v|. Use the already fixed positive-fold
tail weight and coordinate map:

```text
W=e^-t tanh(v)^3 cosh(u)^(-3)||Lambda||^2,
z=a sinh(v)/D, D=cosh(v)cosh(u)+cosh(t),
||Lambda||<=2 min(cosh(t),cosh(v)cosh(u)),
dV_g=cosh(v)/sinh(v)^3 dt dv du,
dT dx dz=z^3 dV_g.
```

The static radial coordinate v in these formulas is distinct from the
vector of rescaled component fields v_A,v_V,v_U. Then

```text
N_tail(q)<=C_a integral K |v| dT dx dz,
K=W z^(-5/2).                                        (SC1)
```

Unlike a physical-volume Lq requirement on q, SC1 permits a small
positive ordinary Sobolev regularity of these rescaled fields.

## SC2. The dual weight is integrable below exponent two

For every0<p<2, direct substitution gives

```text
integral K^p dT dx dz
 <= C_(a,p) integral e^(-pt) sinh(v)^(p/2)
  cosh(v)^(1-3p) cosh(u)^(-3p)
  D^(5p/2-3) min(cosh(t),cosh(v)cosh(u))^(2p) dt dv du.
                                                               (SC2)
```

Set A=cosh(v)cosh(u)>=1 and B=cosh(t). For B<=A, D is comparable
to A and the time integral is bounded by
A^(5p/2-3) integral_0^arcosh(A) exp(pt)dt <=C_p A^(7p/2-3).
For B>A, D is comparable to B and the time integrand is bounded by
C_p A^(2p) exp[(3p/2-3)t]. Its integral has the same bound because
p<2 and A<=exp(arcosh(A))<=2A. These comparisons remain valid when
the power5p/2-3 is negative; their constants depend on p.

After integrating t, SC2 is bounded by

```text
C_(a,p) integral_0^infinity sinh(v)^(p/2) cosh(v)^(p/2-2)dv
       *integral_R cosh(u)^(p/2-3)du < infinity.         (SC3)
```

At v=0 the first integrand is O(v^(p/2)); at infinity it decays as
exp[(p-2)v]. The second decays since p<6. Thus K belongs to Lp in
ordinary Poincare measure for every0<p<2, including all Holder dual
exponents1<p<2. This is a global upper bound on the positive-fold
coordinate domain, so restricting to the actual tail only improves it.
No endpoint p=2 assertion follows from this estimate.

Consequently, for every r>2,

```text
N_tail(q)<=C_(a,r)||v||_Lr(dT dx dz).                  (SC4)
```

If a cutoff extension of v belongs to H^sigma(R^3), for any
0<sigma<1/2, the ordinary three-dimensional Sobolev inequality gives
r=6/(3-2sigma)>2, hence SC4. This extension is part of the sufficient
hypothesis, not something already proved for the actual cap. The
negative fold has the same conclusion after its already specified
signed time pullback. No equality of positive and negative fold values
is assumed. Compact interaction continuity remains separate.

## SC3. Initial graph norms available after the FULL peeling

Write K_nu=-d_x^2-d_z^2+(nu^2-1/4)/z^2 for the Friedrichs operator
on ordinary L2(dx dz), and H_nu^s=D((1+K_nu)^(s/2)) for s>=0.
Let chi=div w in the scalar cascade, normalized as u_chi=z^-1/2 chi.
For a homogeneous tracefree remainder with the previously proved fully
peeled data r_0,r_1 in z^(4+eta) conormal classes, the tensor equation
and its first time derivative imply

```text
chi_0 in z^(4+eta), chi_1 in z^(3+eta),
u_chi,0 in z^(7/2+eta), u_chi,1 in z^(5/2+eta).         (SC5)
```

All statements include enough finite conormal and ordinary x derivatives.
Each divergence carries the actual coordinate factors z^2; replacing a
second time derivative by the tensor equation costs at most two radial
powers. A third time derivative costs one further power. For example,
with the five-slot tracefree notation and no forcing,

```text
chi/z^2 = a_zz+2a_xx-a_z/z-2b_Tx-2(v_t)_Tz
          +2(v_x)_xz-4(v_x)_x/z
          +(3/2)U_zz-(9/2)U_z/z+4U/z^2.              (SC6)
```

This also gives chi_0=-U_0 z^3/2 for the unpeeled leading corner;
that unpeeled field is not the remainder in SC5.

For0<sigma<eta, the local lower-end data in SC5 therefore lie in
H_(sqrt5)^(4+sigma) x H_(sqrt5)^(3+sigma). One can verify this without
assuming a generic high-order boundary expansion for a scalar solution:
partition into annuli z~epsilon and apply integer powers of K to each
compact interior piece. Spectral interpolation between orders0 and6
bounds its order-s graph norm by epsilon^-s times finitely many rescaled
derivative norms. The remaining annular factors are epsilon^(eta-sigma)
for both entries. Their sum is controlled by Cauchy--Schwarz against the
proved conormal square sum. The compact upper transition is smooth and
does not change this lower-end conclusion. This statement requires the
full original subtraction and its actual first jets; SC1 alone is not
such a subtraction. It does not assert that the unpeeled data admit
these graph norms.

## SC4. A concrete proposed map, with its missing lemma exposed

In flat scalar variables the homogeneous Ward part begins with

```text
u_chi,TT+K_(sqrt5)u_chi=0,
u_z,TT+K_2 u_z=2 z^-3 u_chi,
u_i,TT+K_2 u_i=-2 partial_i u_z, i=T,x,
u_z=z^-1/2 w_z, u_i=z^1/2 w_i.                        (SC7)
```

The tensor rows then have sources4z^-3u_z for v_U,
2z^-3u_i-2partial_i v_U for v_V, and -2K_boundary(v_V) for v_A.
Time-derivative forcing must be integrated with its initial term;
spatial derivatives commute but must be supplied by the actual norms.

A prospective route uses0<sigma<min(eta,sqrt5-2) and the multiplication
estimate

```text
z^-3 : H_(sqrt5)^(3+sigma) -> H_2^sigma.              (SC8, OPEN)
```

Together with the actual induced boundary realization, SC8 would permit
time integration by parts to give u_z,u_i in H_2^(2+sigma), followed by
a dual Hardy map z^-3:H_2^(2+sigma)->H_1^(-1+sigma).
The tensor rows could then be estimated in a small positive value norm.
Neither the cross-index map SC8 nor the complete forced cascade and
spacetime extension estimate is proved here. Weighted L2 control of
z^-3u alone does not prove SC8. The repair forcing also contributes
divergences and initial contacts, so a homogeneous-remainder statement
would not by itself settle the complete cap error.

The literature search located
[De Carli--Gorbachev--Tikhonov's Pitt/Hankel inequalities](https://doi.org/10.1016/j.jmaa.2013.06.045),
which concern weighted transform bounds. They are a lead for the missing
lemma, not a theorem imported here for the cross-index graph map. The
proved progress is SC1--SC6 and a precise reduced mapping target, not
TD8 for the actual cap, the selected entropy contribution or new physics.

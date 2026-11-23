# Actual source Cauchy ledger for generalized integer corner profiles

2026-10-26. Independent source review; early checkpoint at 13:46 UTC.
Only this file is owned. This is a finite initial-data matching task, not
the parent's boundary completion calculation or a full-cap proof.

## 1. Actual integer Cauchy ledger

Use the five tracefree frame slots `(a,b,v_T,v_x,U)` of the tangential
corner argument: `q_TT=a+U/2`, `q_xx=a-U/2`, `q_Tx=b`,
`q_Tz=v_T`, `q_xz=v_x`, `q_zz=U`. Set

```text
Delta=1+sqrt(5), 0<eta<Delta-3,
u(y,x)=3 kappa sqrt(2) integral_J l(y,x)^2, u0=u(0,x),
c(x)=c_x(0,x), e(x)=partial_y c_y(0,x), D=e+partial_x c,
h(x)=partial_y^2 c_x(0,x), k(x)=partial_y^2 u(0,x).
```

The center integral and the complete preparation inverse are unchanged.
After the separate a and gamma branches, the integer coefficient ledger is

```text
q0,int = z^3 (0,0,0,c,u0)
       + z^4 ((c_x-e)/4,0,0,u0_x/2,-D) + R0,
q1,int = z^3 (0,0,-e,0,0)
       + z^4 (0,-(h+e_x)/4,-k/2,0,0) + R1.
```

Here subscripts on the scalar c mean ordinary x derivatives; the original
coefficient c_x(y,x) is a covector component. The minus signs in q1 are
the two Wick factors in `q_Tx=i q_yx`, `q_Tz=i q_yz` and
`partial_T=i partial_y`. Reflection does not set h or k to zero.
The proved RD9 remainder, with finite ordinary y derivatives before the
cut, gives both R0 and R1 in `z^(4+eta) H_b^k H_x^m` for fixed finite
orders. This stronger common power must not be confused with a velocity
power reduced by one merely because profiles use T/z.

For `Q_N=sum_(n=0)^N z^(3+n) F_n(x,T/z)`, set
`A_n=F_n(x,0)`, `V_n=partial_r F_n(x,0)`. Thus

```text
A0=(0,0,0,c,u0),
A1=((c_x-e)/4,0,0,u0_x/2,-D),
V0=(0,0,0,0,0),
V1=(0,0,-e,0,0),
V2=(0,-(h+e_x)/4,-k/2,0,0).
```

V_n multiplies `z^(2+n)` in the ordinary Cauchy velocity. Therefore V2,
despite living in F2, is compulsory for matching through strict order
4+eta. A2 is order-five value data, not fixed by this matching demand.
The independent k=u_yy and h=c_x,yy are not replacements by x derivatives.

These coefficients are extracted directly from RD9, TA2 and VA10.
For clarity, `V_n` here means profile initial velocity, not the mixed
tensor block; `A_n` here means profile initial value, not the parent's
large-r connection coefficient also denoted A_n in BC4. Those are
different quantities and should be renamed when the notes are combined.

Reflection gives `c_y(0)=0`, `partial_y c_x(0)=0`, `u_y(0)=0`.
It leaves `e`, `e_x`, `h` and `k` independent for this finite ledger.
The Euclidean order-four tensor is `K_ij(c)/4`, so
`a_4=(c_x-e)/4` and
`partial_T b_4=-(partial_y^2 c_x+partial_x partial_y c_y)/4`.
Also `partial_T(i z^3 c_y)=-z^3 e` and
`partial_T(i z^4 u_y/2)=-z^4 k/2`. This displays every Wick sign
instead of replacing normal source derivatives by spatial derivatives.

## 2. Generalized profiles and the overlap decision

The required hierarchy is the finite, x-dependent one:

```text
M_(3+n) F_n=-B_x partial_x F_(n-1)+partial_x^2 F_(n-2),
F_-1=F_-2=0,
L Q_N=z^(N+2)(B_x partial_x F_N-partial_x^2 F_(N-1))
                                      -z^(N+3)partial_x^2 F_N.
```

The five assignments in section 1 are enough to match the integer
initial data through strict order 4+eta. A concrete finite choice is
`A_n=0` for n>=2 and `V_n=0` for n>=3, while keeping the displayed V2.
These higher zero choices define an auxiliary peel; they do not assert
that the actual order-five and higher coefficients vanish. Their
difference from the actual data stays in the remainder. One may instead
insert further actual coefficients, provided their subtraction is recorded.

**Yes: this generalized integer family contains both U and c at the
required order without a second c lift.** Its leading F0 already has
the c entry, and F1/F2 carry e and the independent c-normal derivative.
The old ansatz `u0^(n)(x) f_n(r)` is too restrictive for these data.

If the earlier VA8 Proca c peel is retained for a different decomposition,
subtract its actual Cauchy entries from this ledger before constructing
F_n. It supplies the c part of A0, the c part of A1, and V1. Its V2
has b slot `c_xx/2`, so the complementary V2 becomes

```text
V2,complement=(0,-(h+e_x+2c_xx)/4,-k/2,0,0).
```

The Proca peel also has its explicit order-five values and velocities
from VA9; these must be subtracted from the retained remainder. Adding
the full section-1 integer family to that peel would double count c.
Neither construction sets the normal Ward root to zero.

## 3. Separate a branch and fractional gamma branch

Let `a_*(x)` be the Lorentzian initial tangential coefficient, namely
minus the Euclidean yy coefficient. Its exact local chiral lift is

```text
q_a=z^2(a_ch,b_ch,0,0,0),
a_ch(T,x)=[a_*(x+T)+a_*(x-T)]/2,
b_ch(T,x)=[a_*(x+T)-a_*(x-T)]/2.
```

It has initial value `z^2(a_*,0,0,0,0)` and velocity
`z^2(0,a_*',0,0,0)`. The signs agree with the Euclidean Ward equations
after Wick pullback. This is an exact local homogeneous solution:
`Box_eta a_ij=0` and `div_eta a=0`. The upper radial localization
introduces its retained commutator forcing. An uncut chiral formula
alone is not a global upper-domain assertion.

For gamma put `G=Delta^2/4-1/3`. After tracefree projection the actual
leading fractional initial value is

```text
q0,gamma=z^Delta(0,0,0,0,G gamma(x)),
q1,gamma=0 through the required order.
```

The first possible omitted mixed fractional power is `Delta+1`, above
`4+eta`. A concrete exact differential lift is available at the local
operator level: choose a scalar solution `(-Box+4) tau_gamma=0`, with
initial value `chi_z(z) z^Delta gamma(x)` and ordinary velocity zero,
in the inherited reflecting scalar realization, and put

```text
t_gamma=(1/4) Hess_g(tau_gamma)-(1/3)g tau_gamma,
q_gamma=z^2 t_gamma.
```

On that scalar solution `tr t_gamma=Box(tau_gamma)/4-tau_gamma/1=0`,
`P_tf t_gamma=0`, and `div t_gamma=d tau_gamma/6`. In the collar
`z^2 Hess_zz(z^Delta gamma)=Delta^2 z^Delta gamma`, giving exactly
the coefficient G above. The inherited Hessian intertwiner, rather
than a new scalar state, supplies this local operator identity.

This does NOT identify the entire actual fractional Cauchy germ with
that simple scalar lift. Its first omitted mixed values and velocities
are of order `z^(Delta+1)`; the actual normal derivatives of gamma need
not equal those induced by the chosen homogeneous scalar. Those
differences remain in R0/R1 and satisfy the required strict power gap.
All cutoff-dependent data are retained. A global bound for this Hessian
lift in the desired tensor value topology is NOT proved here; nor is
the scalar-Hessian contact Z eliminated. This is an explicit local
matching lift with a stated remaining mapping obligation.

If only an elementary fractional initial peel is wanted, subtract the
displayed q0,gamma and its actual first jet with the fixed collar cutoff
and retain its full tensor forcing. This gives the same finite ledger
without claiming a global exact Hessian realization. The two choices
are alternative decompositions, not additive gamma contributions.

## 4. New remainder power and the full trace

After the separate a/gamma peels and the section-1 integer profile data,
the **certified initial remainder** is

```text
r0,r1 in z^(4+eta) H_b^k H_x^m,
0<eta<sqrt(5)-2,
0<sigma<eta for the existing homogeneous compatible-cascade estimate.
```

This uses ordinary first time derivatives traced from the differentiated
Euclidean RD9 expansion. It is not merely `r1 in z^(3+eta)`.
Choosing zero A2 contributes only order-five value differences; choosing
the stated V2 is necessary to remove all order-four velocity differences.
The fractional `Delta+1` differences just described are in this weighted
space because `Delta+1>4+eta`. No stronger universal remainder power
such as 5 is established by the finite matching in this review.

The trace has its own proved, separately retained data:

```text
tau0=gamma z^Delta+(4 kappa/11) B z^5+r_tau,
tau1=0 for the full reflected source,
r_tau in z^(5+eta) H_b^k H_x^m,
B=(sqrt(2)/2) integral_J [l Delta_E l-|d_E l|^2].
```

The coefficient B lies above the requested tracefree matching threshold,
since `5>4+eta`. That fact permits it to remain outside this finite
tracefree ledger; it does NOT permit dropping the full trace. The full
field remains `m=t+g tau/3`, with the homogeneous mass-four evolution
of the actual trace Cauchy data, including B and r_tau. The tensor stress
and order-five tracefree coefficients of TA8--TA9 likewise remain in
the initial remainder. The original source, preparation subtraction,
half-vertex, Ward root and contact Z are unchanged.

The ordinary Ward checks at the first affected integer orders are
explicit: the initial x row at z^3 has `u0_x/2-u0_x/2=0`; the radial
row at z^3 has `e+c_x-D=0`. At the next order TA10 needs the retained
`-u_yy/2` mixed velocity and the actual order-five values. Setting the
latter auxiliary A2 to zero therefore moves their Ward contribution
into the remainder; it does not force each peel to be independently
Ward-free. Scalar rows and their source/contact terms must be derived
from the same tensor decomposition, as in SC9, not assigned separately.

## 5. Sources, read scope, and incomplete flags

Read the complete [initial radial argument](holographic_bulk_initial_radial_argument_20261026.md)
and [initial radial domain review](holographic_bulk_initial_radial_domain_review_20261026.md),
especially RD9--RD10. Read the complete
[tangential action review](holographic_bulk_tangential_corner_action_review_20261026.md),
especially TA2 and TA8--TA10, and the complete
[retarded action review](holographic_bulk_retarded_value_action_review_20261026.md),
especially VA8--VA11. Read the
[scalar cascade action review](holographic_bulk_scalar_cascade_action_review_20261026.md),
including SC7--SC11 on initial contacts and coherent tensor subtraction.
The five-slot definitions and generalized hierarchy use the
[tangential argument](holographic_bulk_tangential_corner_argument_20261026.md).

At 13:49 UTC read the complete parent's BC1--BC8 and scope discussion,
SHA256 `25b2d452bde415a326f58b7633cb06af6883b46c58609ad93b9379b1cc30f548`.
The parent then reported a formatting-only repair of `+applies` after
a link and final hash
`d7b7b66afc969a1eb8e42f5e8d4500602916963c6c71f6fcea7a1214e24135e0`.
The mathematical read receipt refers to the first hash; a final hash
check is recorded below. The parent's eight exact gates are reported
by the parent and were not rerun by this source review.

Scope approval only: the parent's BC1 generalized x-dependent hierarchy
can accept the actual independent coefficient functions above; BC5's
stated finite-coefficient derivative estimate does not require them to
be derivatives of one u0. Its BC4 scope correctly keeps a, gamma,
trace, common-domain identification and compact physical interaction
separate. This is not an independent proof audit of its regular-singular
theorem, connection matrices, front theorem or common-core passage.

The finite actual Cauchy matching task is complete at the displayed
strict order. Still open here: global mapping/upper-domain control of
the retained a and gamma lifts, any stronger initial power beyond RD9,
the actual compact interaction, and the full physical fold/entropy.
No full-cap proof is claimed and no boundary-proof calculation was
duplicated. No nested agents or frozen-file edits were used.

## Operational closeout

Final parent hash was checked directly and equals the reported
`d7b7b66afc969a1eb8e42f5e8d4500602916963c6c71f6fcea7a1214e24135e0`.
No full reread of that formatting-only revision was performed.
The dedicated watcher was session 35668, PID 2533963, started at
13:45:18 UTC and confirmed live. Its final observed reading at
13:53:47 reported 37%; the direct guard at 13:53:49 also reported 37%.
Only that owned watcher was stopped. No nested agents were launched.

The early ledger was saved before the deadline, but the final substantial
write completed at 13:53:27, missing the 13:52 hard-save and 13:53 stop.
The final composition interval also exceeded the required two-minute
direct guard/inspection cadence, despite the watcher's live readings.
These are operational failures, not represented as compliance. Physics
stopped at that final write; subsequent actions were quota inspection,
hash verification, watcher shutdown and this essential closeout record.

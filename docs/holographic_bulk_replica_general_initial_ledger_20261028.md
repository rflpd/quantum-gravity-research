# Replica initial data without a reflection assumption

2026-10-28. Parent algebraic continuation of the437 checkpoint. This ledger
is conditional on the actual local RD9--10 expansion and its differentiated
remainder. It does not claim that its replica coefficient secants or the
whole Lorentzian cap domain have been established. Fixed original source,
same-center contractions, minimal action, C0 and contact Z are retained.

## GL1. Keep all Euclidean coefficients until after the Wick map

Write u(y,x)=3 kappa sqrt(2) int dJ(c) l_c(y,x)^2, and retain BOTH
components c_y(y,x),c_x(y,x) of the actual mixed coefficient. Here
u is a source coefficient, not the scalar Fourier/Hankel field. Let
d=partial_y c_y+partial_x c_x. The local conserved-source RD9 series is

```text
A_ij=z^2 a_ij+(z^4/4)(partial_i c_j+partial_j c_i-delta_ij d)+r_A,
V_i=z^3 c_i+(z^4/2)partial_i u+r_V,
T_b=-u z^3+t z^Delta+d z^4+r_T,
U= u z^3+v z^Delta-d z^4+r_U,
Delta=1+sqrt(5), t=-Delta gamma/2, v=Delta^2 gamma/4.
```

The full trace is tau=z^Delta gamma+(4kappa/11)B z^5+r_tau.
All coefficients are functions on the Euclidean boundary strip, not
arbitrarily assigned initial data. For the tracefree Lorentzian tensor use
q_TT=a+U_tf/2, q_xx=a-U_tf/2, q_Tx=b, q_Tz=v_T, q_xz=v_x,
q_zz=U_tf. Wick y=iT gives

```text
a=-A_yy, b=i A_yx, v_T=i V_y, v_x=V_x,
U_tf=(2U-T_b)/3, partial_T=i partial_y.               (GL1)
```

In particular a vanishing Euclidean mixed VALUE is not the same as
a vanishing Lorentzian ordinary VELOCITY. No reflection is imposed below.
Evaluate every coefficient on y=0 only AFTER the displayed derivatives.

## GL2. General integer ledger through the required order

In the five slots (a,b,v_T,v_x,U_tf), separate the a and fractional gamma
branches. The integer value and ordinary time derivative are

```text
q0,int=z^3 (0,0,i c_y,c_x,u)
 +z^4 ((partial_x c_x-partial_y c_y)/4,
       i(partial_y c_x+partial_x c_y)/4,
       i partial_y u/2, partial_x u/2, -d)+R0,

q1,int=z^3 (0,0,-partial_y c_y,i partial_y c_x,i partial_y u)
 +z^4 (i(partial_x partial_y c_x-partial_y^2 c_y)/4,
       -(partial_y^2 c_x+partial_x partial_y c_y)/4,
       -partial_y^2 u/2, i partial_x partial_y u/2,
       -i partial_y d)+R1.                           (GL2)
```

This follows directly by applying GL1 once to RD9. At the reflected base,
c_y=0, partial_y c_x=0 and partial_y u=0 at y=0, with the corresponding
derivatives of those parity relations. GL2 then reduces exactly to the
saved boundary-completion ledger, including its NONZERO velocity entries
-partial_y c_y and -partial_y^2 u/2. A replica variation must differentiate
GL2 before using any parity actually proved for that family.

For Q_N=sum_(j=0)^N z^(3+j)F_j(x,T/z), assign A0 to GL2's order-three
value vector, A1 to its order-four value vector, V0=0, V1 to its order-three
velocity vector and V2 to its order-four velocity vector. Higher auxiliary
initial choices A_j=0 for j>=2 and V_j=0 for j>=3 retain the actual higher
data in the remainder. The factor z^(2+j) in an ordinary profile velocity
is why V2 is compulsory. This algebra gives input to the generalized
integer hierarchy; it does not itself prove a new profile selection theorem.
Do not add a separate complete c lift to this combined family.

## GL3. Two chiral data and two scalar data

Set a0(x)=-a_yy(0,x) and b0(x)=i a_yx(0,x). Local Ward and tangential
tracelessness give partial_T a=partial_x b and partial_T b=partial_x a.
Thus the general exact local chiral solution is

```text
a_ch(T,x)=[(a0+b0)(x+T)+(a0-b0)(x-T)]/2,
b_ch(T,x)=[(a0+b0)(x+T)-(a0-b0)(x-T)]/2.              (GL3)
```

Its initial ordinary velocity is (partial_x b0,partial_x a0), not an
independent pair. The original b0=0 case is a special case. Fixed upper
and lateral localization must retain the corresponding commutator terms.

For the fractional sector let gamma0=gamma(0,x) and gamma1=i partial_y
gamma(0,x), with G=Delta^2/4-1/3. Through strict order4+eta, eta<Delta-3,

```text
q0,gamma=z^Delta(0,0,0,0,G gamma0),
q1,gamma=z^Delta(0,0,0,0,G gamma1).                   (GL4)
```

Choose the SAME scalar-Hessian lift with scalar value chi z^Delta gamma0
and scalar ordinary velocity chi z^Delta gamma1. Its other actual tensor
initial components start at Delta+1 or higher and stay in the matched
remainder. The separate velocity-lift review derives ALL its components,
its graph norms and finite-slab boundary estimate. They cannot be freely
assigned independently of the scalar wave. Contact Z remains separate.

The FULL trace similarly retains two data:

```text
tau0=z^Delta gamma0+(4kappa/11)z^5 B0+r_tau,0,
tau1=z^Delta gamma1+(4kappa/11)z^5 B1+r_tau,1,
B0=B(0,x), B1=i partial_y B(0,x).                    (GL5)
```

This full trace is not a second tracefree gamma lift. The changing
ordinary velocity must not be set to zero solely because it vanished
for the originally reflected preparation.

## GL4. The local source-gap and coefficient-domain gate

RD1--3 used a fixed source-free observation strip on the WHOLE x line.
The actual common-cut rotation requires checking that hypothesis again.
If source intersections escape to infinity as n approaches1, an alternative
is to retain the full nonlocal Euclidean source/inverse, then localize the
ACTUAL initial data outside the entire observation's causal past. One must
prove a fixed compact source-free strip there for nearby n, carry all
upper/lateral commutators, and use the same original reflecting kernel's
finite propagation. Truncating the source BEFORE its Euclidean inverse
would change the initial data and is not this construction.

Even such a geometric repair would not alone prove strong secants of
the extracted a,c,u,gamma,B and both conormal remainders. The Euler/Hardy
bootstrap needs parameter-uniform local source expansions AND enough
ordinary tangential derivatives of the actual solution secant. The437
weighted Sobolev theorem alone does not supply arbitrarily many ordinary
tangential derivatives at z=0. These remain explicit requirements before
GL2--5 can be attached to a differentiated actual cap or its c-row pairing.

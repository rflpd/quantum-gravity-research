# Full initial-strip radial coefficients: action, Ward and corner review

2026-10-26. Completed bounded independent review; only this new file is edited.
Core saved at 11:19 UTC before the final receipt. The source, preparation term,
half-vertex, kappa, scalar mass and reflecting domain are unchanged.

**Accept the parent's source coefficients and metric recurrence with the
precise domain scope in section 5.**
The leading source trace vanishes, the initial-strip Ward identity removes
the leading mixed logarithm, and the fast scalar coefficients are correlated.
The homogeneous cap nevertheless has a definite tracefree second-time-jet
mismatch with this sourced expansion. None of these algebraic statements
alone proves a uniform positive-time radial expansion or a propagation norm.

## 1. Source and action normalization

Use g_E=z^-2(dz^2+dy^2+dx^2), q=z^2 h_E, and K_E equal to the original
completed mean source, with P subtracted once. In the initial strip P=0
locally, so K_E=sqrt(2)S(L,L), but P remains in the full inverse defining h_E.
The minimal stress and m^2=-3/4 are those of the original source vertex.
The mean normalization is

```text
h_E=(1/2)D_H,E K_E,
E_H h_E=kappa K_E,
P_E h_E=2kappa S^-1 K_E, S^-1=I-g tr,
F_E h_E=0.                                             (RA1)
```

There is no further factor 1/2 in this equation. The metric half-vertex
has already supplied the factor D_H/2. No sign from the negative action
state-response source is transferred to this mean-source convention.

The actual image expansion, equivalently the local flat harmonic equation
for L/sqrt(z), gives

```text
L=z^(3/2)[l+z^2 b+O(z^4)], b=-Delta_E l/6,
A=sqrt(2)l^2, B=(sqrt(2)/2)[l Delta_E l-|d_E l|^2],
z^2 K_ij=-(3/4)delta_ij A z^3+O(z^5),
z^2 K_zz=(3/2)A z^3+O(z^5),
z^2 K_zi=(3/4)partial_i A z^4+O(z^6),
tr K=B z^5+O(z^7).                                    (RA2)
```

All bilinears are integrated with the original center measure when that
integration is present; l^2 is not replaced by |l|^2. For example
tr S=-|grad L|^2/2+9 L^2/8. Its z^3 coefficient is zero and its z^5
coefficient is -3 l b-|d l|^2/2, proving the displayed B. The covariant
conservation law also checks the leading radial stress: the derivative
of (3/2)A z^3 cancels its -3/z frame-divergence term; the tangential
divergence cancels between K_ij and K_zi at the next order.

## 2. Full coupled recurrence and Ward constraints

Write q_ij=A_ij+delta_ij T/2, q_zi=V_i, q_zz=U, tau=T+U. Here A_ij
is metric tracefree tangential data, distinct from the source scalar A.
Put Delta=1+sqrt(5), d_i=partial^j a_ji, and
K_ij(c)=partial_i c_j+partial_j c_i-delta_ij partial.c.
Apply the FULL Euclidean T3 system to RA1, including all source slots.
Before the Ward constraint, the resonance is

```text
A_ij=z^2 a_ij+...,
V_i=z^3[c_i-(d_i/2)log z]+... .                         (RA3)
```

The exact Euclidean Ward expressions are

```text
F_i=partial^j A_ji+V_i'-3V_i/z-(1/2)partial_i U,
F_z=partial^i V_i+(U'-T')/2+(T-2U)/z.                   (RA4)
```

Since there is no local order-z^2 scalar source in this strip, there is
no forced U_2 term which could cancel F_i at that order. The coefficient
of z^2 in F_i is d_i/2. Hence d_i=0, delta^ij a_ij=0 and Delta_E a_ij=0
locally. The leading mixed logarithm is absent in this FULL sourced strip
expansion; this is not a claim about an arbitrary harmonic source or bank.

Once this condition is imposed, the displayed coefficients are

```text
A_ij=z^2 a_ij+(z^4/4)K_ij(c)+higher powers,
V_i=z^3 c_i+(3kappa/2)partial_i A z^4+higher powers,
T=-3kappa A z^3+t z^Delta+z^4 partial.c+...,
U= 3kappa A z^3+u z^Delta-z^4 partial.c+... .            (RA5)
```

The scalar indicial multiplier at power 3 is 1. The mixed multiplier
at power 4 is -5, and its scalar forcing is 9kappa dA; subtracting the
source's (3kappa/2)dA gives V_4=(3kappa/2)dA. Thus the mixed coefficient
is not an arbitrarily dropped constraint component. In RA4, the forced
T_3,U_3 terms cancel in F_z, and V_4 cancels -dU_3/2 in F_i.

At power Delta-1, F_z further requires

```text
(Delta/2-2)u+(1-Delta/2)t=0,
gamma=t+u, u=Delta^2 gamma/4, t=-Delta gamma/2,
V_(Delta+1),i=((Delta+1)/4)partial_i gamma.              (RA6)
```

The last identity follows either from the mixed equation (whose multiplier
at Delta+1 is -2Delta) or the next F_i coefficient. These are precisely
the leading full-tensor coefficients of Hess(z^Delta gamma)/4. The trace
equation gives

```text
(-Box_E+4)tau=-4kappa tr K,
tau=z^Delta gamma+(4kappa/11)B z^5+... .                 (RA7)
```

Its next homogeneous descendant is at Delta+2. No local equation sets
gamma to zero. Nor does it determine a_ij or c_i: these depend on the
complete inverse, including preparation outside the strip. In particular
one must not eliminate the scalar fast coefficient merely because tr K
starts at z^5. The scalar Green function has a nonlocal fast homogeneous
coefficient in this collar.

These recurrence statements are conditional on the differentiable
fast-domain asymptotic expansion. The source expansion RA2 has its own
image-integral justification. A proof of the metric expansion and remainder
belongs to the separate domain audit; this action calculation is not such
a proof and does not interchange an infinite radial series with time evolution.

## 3. Wick and the actual initial corner

Use y=iT and the covariant tensor pullback:

```text
q_TT^L=-q_yy^E, q_Tx^L=i q_yx^E, q_Tz^L=i q_yz^E,
q_xx^L=q_xx^E, q_xz^L=q_xz^E, q_zz^L=q_zz^E,
partial_T=i partial_y,   rho_L=-rho_E.                  (RA8)
```

For the FULL reflected source, components with one y index are odd in y;
the other components are even. Thus mixed time-space values vanish at
the cut, but their first real-time derivatives need not vanish. If
a_yy^E=a, a_xx^E=-a and a_yx^E=b, the Euclidean constraints are
partial_y a+partial_x b=0 and partial_y b-partial_x a=0.
They become the correct Lorentzian tracefree/transverse relations.
At the reflected cut, a_L=-a, b_L=i b=0, and
partial_T b_L=partial_x a_L; this first jet must be retained.

Let h_an be the locally continued sourced full field, m the homogeneous
cap with its same value and first normal jet, and p=h_an-m. Their exact
old zero-data identity implies in Gaussian normal coordinates

```text
p|Sigma=nabla_n p|Sigma=0,
nabla_n^2 p|Sigma=2kappa S^-1 K_L|Sigma.                 (RA9)
```

At this cut n=z partial_T. Since lower jets of p vanish, connection terms
drop out and (RA9) becomes the following ordinary-coordinate identity
for Q=z^2 p:

```text
partial_T^2 Q_ab=2kappa z^-2(S^-1 K_L)^frame_ab.
partial_T^2 Q_TT= (3kappa/2)A z+O(z^3),
partial_T^2 Q_xx=-(3kappa/2)A z+O(z^3),
partial_T^2 Q_zz= 3kappa A z+O(z^3),
partial_T^2 Q_zx=(3kappa/2)partial_x A z^2+O(z^4).       (RA10)
```

The normal density is rho_L=(3/4)A z^3+O(z^5), and the normal momentum
vanishes at the cut for the full reflected source. Accordingly

```text
F m|Sigma=0,  nabla_n F_b(m)|Sigma=2kappa n^a K_L,ab,
partial_T F_T(m)|Sigma=(3kappa/2)A z+O(z^3).             (RA11)
```

The time normal is signed consistently throughout. The leading RA10
tensor has Lorentzian trace zero, so this obstruction is in the full
tracefree sector, not in the scalar trace already controlled by TD6.
At every fixed z>0, m has the opposite second-jet difference to RA10.
If the sourced coefficients are differentiated as stipulated above,
its own normal-normal and tangential scalar accelerations therefore have
order z, although its initial forced metric values have order z^3.

This is an initial-corner compatibility condition. It forbids simply
continuing the sourced z^3 particular as a homogeneous boundary branch
for T>0. It does not prove a divergent solution or determine a wavefront
coefficient. Initial F=0 does not remove RA11. The earlier scalar-Hessian
Cauchy contact is part of the same full data; no independently positive
TT sector or omission of that contact has been used.

## 4. Parent receipt and remaining audit

Read parent [initial radial argument](holographic_bulk_initial_radial_argument_20261026.md),
IR1--IR8, SHA256

```text
1d5ae61dfbca2b51b94fe71efb74cdb422c87ebc983335c94cb3220c392a9274
```

IR1--IR7 agree with RA1--RA7, including the single half-vertex and all
displayed signs. IR8 is only a reduced corner model: direct substitution
z^s f(T/z) gives the coefficient (2s-3)rho in its first derivative;
at s=3 this is the parent's 3rho. Its possible exponents at rho=1 do
not establish their actual coefficients, a continuation, or convergence
of the full source solution. No parent correction is required so far.

The reduced model's initial data isolate the forced z^3 scalar block;
they are not the complete initial cap. The actual a, c and gamma sectors,
their first jets and the same constraints must be restored before making
any claim about a front coefficient. No such coefficient was computed here.

## 5. Cross-review of the preserved domain core

Read and accept RD1--RD8 of the exact preserved
[domain-core snapshot](../data/derived/holographic-initial-radial-20261026/domain-core-action-reviewed.md),
SHA256

```text
d492748dd3cbdb6996df091b6588f540c25d1fff10938485d966e77bca26fefc
```

This receipt concerns that core only, not qualifications appended later
to the live domain review. Its Euler formula has the correct sign:
for forcing z^s its two integral terms combine to
-z^s/[(s-s_+)(s-s_-)], the inverse of E_c on that power. The weighted
Hardy denominators therefore match the claimed root exclusions. The
starting weight 2-epsilon follows from alpha=1-epsilon in the old full
Euclidean estimate; it is not an assumption of ordinary radial H4.

The successive powers also check. Initially the z times first tangential
couplings improve forcing to 3-epsilon. Extracting the A root 2 then
exposes the mixed resonant forcing 2z^3 div(a). The scalar source is
explicitly of order z^3; its fast root Delta lies below 4-epsilon. The
next finite step therefore gives the claimed remainder in
z^(4-epsilon) H_b^k with any fixed needed tangential Sobolev order.
Finite ordinary y derivatives are available from the real smooth cap
and the existing source bounds; no Gaussian analyticity in y is assumed.
This justifies extracting the Ward coefficients, and hence the absence
of the leading logarithm and the fast scalar correlation, on the actual
source range.

In particular RA3, the z^3 parts of RA5, and the scalar t,u relation in
RA6 are now supported by an actual remainder estimate. RD6's remainder
alone does not extract every higher coefficient displayed in this review:
the z^4 descendants, the V_(Delta+1) term and the z^5 trace particular
above are checked recurrence coefficients; claiming them with a sharper
metric remainder requires the corresponding additional finite bootstrap.
The scalar source expansion itself, including B, is already justified.

The remainder norm in RD8 is consistent with its weights. RD6 controls
integrals with radial density z^(-9+2epsilon); since a radial derivative
costs z^-1, the extra beta=2 energy requires at worst z^-7 times a
conormal derivative squared. For epsilon<1 the former dominates the
latter. Time and x derivative terms are weaker; one further ordinary y
derivative controls the initial trace. The whole-line x coefficient
norms and the cutoffs are retained, so this is not just a pointwise
or compact-x conclusion.

This proves a stronger INITIAL remainder class after peeling the actual
coefficients and their first jets. It does not prove that the peeled
terms evolve separately in that norm or that the remainder norm is
preserved by the full tensor evolution. RA9--RA11 exhibit a specific
source-forced corner term that any such continuation must reproduce.
The explicit peeled field and its forcing cannot be erased. The physical
source/fold coefficient, the actual positive-time bound and the physical
entropy identification remain unproved.

## 6. Exact checks and operational receipt

A small exact symbolic calculation, without creating a script, verified:
the zero z^3 source trace and its z^5 coefficient; indicial multipliers
1,-5,-11; the scalar fast Ward and mixed equations; the forced mixed,
radial and tangential Ward cancellations; the reduced corner eigenvalues;
and the tracefree Wick second-jet coefficient. All residuals vanished.
Eight mechanical parent gates were reported as passing; none were rerun.

AGENTS.md and both checkpoint files were read. Live weekly checks reported
65% at 11:09:13, 64% at 11:11:33 and 11:12:59, 63% at 11:16:48,
11:19:21 and 11:20:36, and 62% at 11:22:39 and the final 11:25:10 UTC
check, all above the 35% stop. The requested two-minute cadence was exceeded
during five composition/check intervals
intervals (longest 11:12:59--11:16:48); it is not described as compliant.
No agents, numerical source campaign, old-test rerun, new script, other
file edit, or changed action/source/reflecting condition.
Final file checks: all eleven RA labels unique, code fences balanced,
local Markdown links valid, parent and preserved domain-core hashes
unchanged. The domain receipt remains limited to RD1--RD8 in that snapshot.

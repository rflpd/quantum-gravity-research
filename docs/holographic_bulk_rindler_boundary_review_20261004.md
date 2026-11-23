# Compact Rindler Radial Boundary: Graph Proof

October 4, 2026. Bounded analytic sidecar. Only this document was written.
The accepted [challenge](holographic_bulk_boundary_challenge_20261004.md)
and [boundary review](holographic_bulk_boundary_review_20261004.md) remain
frozen. No parent implementation, finite double-volume/double-face
calculation, numerical report, or test suite was run. The parent's retained
coarse failure is neither evidence for nor against the estimates below.

## Result and Hypotheses

The variable-cutoff graph lemma is TRUE for a fixed compact boundary
patch, a fixed interior observation X, and a uniformly positive
holomorphic graph profile. The proof below constructs the holomorphic
graph family before taking its boundary value; it does not substitute a
variable depth into a fixed-depth distributional estimate.

Use Poincare coordinates `y=(z,b)`, `b=(t,x)`, metric
`g=z^-2(dz^2-dt^2+dx^2)`, and the complete corrected TT causal kernel C
with observation-first ordering and all tensor Wick factors. Observation
indices are suppressed. All displayed source components are COVARIANT.
Keep the kernel, scalar Hodge decomposition, and branch conventions of
the frozen review and [global argument](holographic_bulk_global_argument_20261004.md).
Those inverse identities are inputs, not reconstructed here.

Let `K` be fixed compact inside the right wedge `x>|t|`. On a fixed
neighborhood of K let

```text
h_epsilon(b)=epsilon B(b),  epsilon>0,
0<b0<=B(b)<=b1,
```

where B is real on the real patch and has a nonvanishing holomorphic
extension to a fixed complex neighborhood. A family B_epsilon is also
allowed if these bounds and its holomorphic derivative bounds are uniform.
The original Rindler cutoff below is such a family.

For every test phi supported in K, with `L_epsilon=1+|log epsilon|`,

```text
T_epsilon := [C_X,zz/h_epsilon]_(z=h_epsilon),
T_0 := (2/pi) H_X[c_f,P(X;b)],

|<T_epsilon-T_0,phi>| <= C epsilon L_epsilon ||phi||_(C^16),
|<[C_X,zi]_(z=h_epsilon),phi>|
                         <= C epsilon L_epsilon ||phi||_(C^16),
|<[C_X,ij]_(z=h_epsilon),phi>|
                         <= C L_epsilon ||phi||_(C^16).       (1)
```

The brackets mean the distributional graph restriction justified below,
not an informal pointwise evaluation of a distribution. Constants depend
on X, K, the fixed holomorphic neighborhoods and profile bounds.

With a fixed smooth localization chi, the inward graph flux paired with
the EXACT advanced scalar q_A[j_P] consequently satisfies

```text
B_epsilon[chi;j_P]
 = <H_X[c_f,P],chi j_P>
   +O(epsilon L_epsilon S_48(j_P)).                          (2)
```

S_48 is the finite Fourier-Laplace seminorm of the frozen review, at a
fixed positive Laplace weight; no optimal derivative count is claimed.
The outward lower-face flux has the opposite sign.

The local statement (1)-(2) holds for arbitrary fixed interior X. For
the unlocalized positive-time radial face of the original problem, use
the inherited initial-slice anchor `X=(0,a,x_X)`, `a>0`, inside the right
wedge. Section "Original Region" supplies a fixed smooth localization
equal to one on its actual pairing support. For other observation times,
(2) is the smooth-localized statement; it does not dispose of a sharp
time-face intersection. There is no uniform observation-to-boundary,
infinite-boost, or arbitrary simultaneous contour-limit claim.

## Common Strip and Conormal

Write `X=(t_X,a,x_X)` and

```text
D=a^2+(x-x_X)^2-(t-t_X)^2,
Z=(D+z^2)/(2az).
```

On `D=0`, `|t-t_X|>=a`. Thus `(D,x)` are regular coordinates on each
sheet meeting K. Choose finitely many such patches, with the appropriate
local root `t=t_X +/- sqrt(a^2+(x-x_X)^2-D)`. In this section B denotes
its composition with that root. Differentiate tensor components in their
original ambient variables BEFORE this coordinate change and graph
restriction. In particular, H_X holds the physical source point fixed;
it is not differentiation at fixed `(D,x)`.

For complex `d=D+i delta`, the graph invariant is

```text
Z_epsilon(d,x) = [d+epsilon^2 B(d,x)^2]/[2a epsilon B(d,x)],
partial_d Z_epsilon
 = [1/B-d B_d/B^2+epsilon^2 B_d]/(2a epsilon).               (3)
```

At d=0 on the real cone, `1/B>0`. By first shrinking the fixed real
D interval and complex strip, and then choosing epsilon small, obtain

```text
Re[1/B-d B_d/B^2+epsilon^2 B_d]>=c>0,
|1/B-d B_d/B^2+epsilon^2 B_d|<=C,
c epsilon<=|h_epsilon(d,x)|<=C epsilon.                     (4)
```

For example, positivity of `Re(1/B)` persists on a sufficiently small
complex neighborhood; the d B_d term is then made smaller than one
quarter of its lower bound, followed by the epsilon^2 term. Compactness
and a finite cover make all choices independent of epsilon. Since
Z_epsilon is real for real d, vertical integration of (3) gives

```text
c delta/epsilon <= Im Z_epsilon(D+i delta,x)
                         <= C delta/epsilon,  delta>0,     (5)
```

on a strip of FIXED height delta0. For the lower bank the imaginary
part has the opposite sign and comparable magnitude. The composed
kernel is therefore holomorphic on each strip and never crosses its
real singularities `Z=+1,-1`. This is the common-strip statement that
was missing from the fixed-z proof.

There is also a direct check that this analytic construction is the
physical distributional restriction. The two ambient null surfaces have
defining functions

```text
F_+(z,D)=D+z^2-2az,  F_-(z,D)=D+z^2+2az.
```

On the graph their D derivatives are

```text
partial_D F_+|graph = 1+(2h-2a)h_D = 1+O(epsilon),
partial_D F_-|graph = 1+(2h+2a)h_D = 1+O(epsilon).           (6)
```

Both are bounded below by 1/2 for sufficiently small epsilon. In ambient
`(z,D,x)` coordinates, the graph conormal is proportional to
`dz-h_D dD-h_x dx`, whereas the null conormals are proportional to
`dD+(2z-/+2a)dz`. A common nonzero conormal would force one derivative
in (6) to vanish. It cannot. The kernel's local singularities are analytic
boundary values of powers/logarithms of F_+ or F_- with smooth coefficients;
coincidence is excluded by `h<a/4`. Thus its singular covectors are normal
to these surfaces, and its graph pullback exists. Equivalently, the
nonzero derivatives in (6) give local null-normal coordinates in which
the one-variable boundary distributions can be pulled back explicitly.

Equation (5) selects the same banks as these transverse pullbacks, with
the inherited causal ordering. It does not introduce a new null contact.
Away from `D=0`, the two surfaces are absent for small epsilon. There
one uses regular large-Z expansions on the locally continued upper/lower
branches. A negative-real branch is continued locally with its chosen
logarithm; it is not reset to a principal value. A partition of unity is
applied to the resulting real distributions, after this construction.

## Tensor Bounds on the Graph

Put `R=|d|` in this section, reserving h for the graph depth. Use the
analytic decomposition `G2=S+E`, `S=(1/2)H_X H_y G3` from the frozen
review. All estimates here concern these analytic functions composed
with the graph, before their causal boundary values.

### Outer Region

Choose a fixed sufficiently large M. For `R>M epsilon`, (4) gives
`|Z_epsilon|>2`. The geodesic identities for the source unit coordinate
directions remain algebraic identities at complex z=h. They imply

```text
n'.e_i=O(epsilon/R),
e_z=(n'.e_z)n'+v_z,  v_z=O(epsilon/R),
n_X=O(R^-1),  P e_i=O(R^-1),  P v_z=O(epsilon/R^2).
```

Here P is parallel transport to a fixed observation frame; these are
component bounds, not positive-norm estimates. The radial transport
cancellation follows from the exact identity for
`p_m=partial_Xm Z=A_m/z+z B_m`,

```text
P_m,e_z=p_m(1+z/a)/(1+Z)-2z B_m.
```

Together with the fixed-bank generating-function bounds
`g_E=O(Z^-4(1+|log Z|))`, `f_E=O(Z^-3(1+|log Z|))`, and tangential
geodesic coefficients `O(Z^-2(1+|log Z|))`, this gives

```text
|E_zz| <= C epsilon^2 R^-6 L,
|E_zi| <= C epsilon   R^-5 L,
L=1+|log epsilon|+|log R|.                                  (7)
```

This repeats the algebraic contractions with a controlled complex
graph depth; it does not invoke a fixed-z distribution estimate.

For the previously missing tangential component, decompose
`e_i=alpha_i n'+v_i`, where `alpha_i=O(epsilon/R)`, `v_i=O(1)` and
`P v_i=O(R^-1)`. Normal-normal, normal-tangential and
tangential-tangential terms, after dividing by the two coordinate-leg
factors `h^2`, are bounded respectively by

```text
C epsilon^4 R^-8 L,
C epsilon^2 R^-6 L,
C R^-4 L.
```

For the last estimate, both transported observation legs and the
observation tangential projector have at most `O(R^-2)` component
growth. Thus all three terms give

```text
|E_ij| <= C R^-4 L.                                        (8)
```

For S, ambient derivatives give

```text
H_y,zz=partial_z^2+z^-1 partial_z-z^-2,
H_y,zi=partial_i(partial_z+z^-1),
H_y,ij=partial_i partial_j-eta_ij(z^-1 partial_z+z^-2).
```

Using `G3=z^3 f_X(d)/(2pi)+...`, `f_X=a^3/d^3`, including the
`d+z^2` shift before estimating the remainder, gives

```text
S_zz=(2/pi)h H_X[f_X]+R^S_zz,
|R^S_zz| <= C epsilon^3 R^-7,
|S_zi| <= C epsilon^2 R^-6,
|S_ij| <= C(epsilon R^-5+epsilon^3 R^-7)
         <= C epsilon R^-5.                               (9)
```

In particular the leading scalar tangential term is
`-(h/pi) eta_ij H_X[f_X]`; there is no inverse-depth tangential term
in S. Equations (8)-(9) imply `|G2_ij|<=C R^-4 L` in the outer region.

### Inner Region and Boundary Values

For `R<=M epsilon`, Z stays bounded, and (5) bounds its imaginary part
below by `c delta/epsilon`. The raw tensor basis has no artificial
parallel-transport denominators. Its ambient derivatives obey

```text
p,q_z,q_i=O(epsilon^-1),
M_mz=O(epsilon^-2),  M_mi=O(epsilon^-1).
```

Every raw component has prefactor at most `C epsilon^-4`. The scalar
generating function and its first two derivatives have endpoint order
at most 9/2 for S or E. Bounding by integer order 5 therefore gives

```text
|S_ab|+|E_ab| <= C epsilon^-4(epsilon/delta)^5
                    = C epsilon delta^-5.                 (10)
```

The scalar leading radial term subtracted in (9) obeys the same bound.
Because `delta<=M epsilon` in this region, (7)-(10) combine over the
FIXED strip into

```text
|E_zz|    <= C epsilon^2 L_epsilon delta^-12,
|E_zi|    <= C epsilon   L_epsilon delta^-12,
|E_ij|    <= C           L_epsilon delta^-12,
|R^S_zz|  <= C epsilon^3             delta^-12,
|S_zi|    <= C epsilon^2             delta^-12,
|S_ij|    <= C epsilon               delta^-12.             (11)
```

For example, the strongest absorption compares
`epsilon delta^-5` with `epsilon^3 delta^-12`; their ratio is
`delta^7/epsilon^2<=C epsilon^5`. In the outer region use `R>=delta`
and absorb `|log R|` into one additional inverse power. There is no
estimate of the absolute value of a real null distribution here.

Apply the fixed-strip almost-analytic boundary-value lemma of the frozen
review to these COMPOSED holomorphic families. Order `12+2` suffices;
order 16 covers the fixed real coordinate maps and partitions. Divide
the radial residual by the nonvanishing analytic h, whose reciprocal
is bounded by `C/epsilon`. Taking the correctly ordered discontinuity
then proves precisely (1). This establishes both the graph restriction
and its uniform seminorm estimates.

## Scalar Derivatives After Restriction

A further derivative argument is necessary: the frozen scalar estimate
displays only zero and one radial derivative, whereas a C^16 bound on
a graph-composed function can involve more. Write, in ambient variables,

```text
q_A(z,b)=-pi j_P(b)/(2z)+(pi z/8)D_P j_P(b)+r(z,b),
D_P=partial_t^2-partial_x^2,  E_z=z partial_z.
```

For all fixed nonnegative m,l, the same Fourier-Laplace calculation gives

```text
||E_z^l r(z,.)||_(C^m(K))
 <= C_(m,l) z^3(1+|log z|) S_(m+l+6)(j_P).                 (12)
```

Here is the needed extension of the calculation. At `|w|=|lambda z|<=1`,
apply finitely many Euler derivatives to the convergent power/log series
after subtracting `2/w^2-1/2`; the remainder remains
`O(|w|^2(1+|log w|))` for K2, or `O(z^3|lambda|^4(1+|log w|))` for Q.
At `|w|>=1`, repeated differentiation of K2 is a finite sum of fixed-order
K functions. Thus Euler derivatives of Q are bounded by
`C_l z^-1 |w|^(3/2)(1+|w|)^l exp(-Re w)`. Since `z<=1`, this is at
most `C_l z^3 |lambda|^4 (1+|lambda|)^l` in the upper frequency region.
The subtracted terms obey that bound too. Tangential derivatives and
`log(1+|omega|+|k|)` are absorbed in the stated seminorm. The derivative
recurrences and large-argument sector are those of
[DLMF 10.29](https://dlmf.nist.gov/10.29) and
[DLMF 10.40](https://dlmf.nist.gov/10.40). All orders here are finite.

For an ambient function F, graph differentiation is

```text
partial_i [F]_(z=h)
 = [partial_i F]_(z=h)+(partial_i h/h)[E_z F]_(z=h).          (13)
```

All derivatives of `partial_i h/h` are uniformly bounded on K.
Iteration of (13), using (12), controls the required graph C^m norms.
In particular, define functions of b by restricting AMBIENT derivatives:

```text
f_epsilon=(2h^2/pi)[partial_z q_A]_(z=h),
g_epsilon,i=h[partial_i q_A]_(z=h).
```

Then

```text
f_epsilon=j_P+(h^2/4)D_P j_P+O_(C^m)(epsilon^4 L_epsilon),
g_epsilon,i=-(pi/2)partial_i j_P
          +(pi h^2/8)partial_i D_P j_P
          +O_(C^m)(epsilon^4 L_epsilon).                   (14)
```

The omitted constants are controlled, for example, by
`S_(2m+8)(j_P)`. Thus S_48 is ample for m=16 and the extra fixed
coordinate-change derivative used below.

Do not replace the ambient `partial_i q_A` in a flux by
`partial_i q_graph`, where `q_graph(b)=q_A(h(b),b)`. They differ by
`h_i [q_z]`, which contributes at leading order:

```text
h partial_i q_graph
 = -(pi/2)[partial_i j_P-(h_i/h)j_P]+O_(C^m)(epsilon^2).
```

Likewise an epsilon derivative at fixed Rindler boundary coordinates
is different from a z derivative at fixed Poincare b. The explicit
chain rule and coordinate displacement are given below.

## Directed Tilted Flux

For the region `z>=h(b)`, put
`A_h=1+eta^ij h_i h_j`. Since `h_i=O(epsilon)`, `A_h>1/2`; the graph
is timelike with spacelike outward normal. Its induced density and
outward unit conormal are

```text
sqrt(|gamma|)=h^-2 sqrt(A_h),
n_a=(-1,h_i)/(h sqrt(A_h)).
```

Let `J^a=C_X^{ab} partial_b q_A`, raising only source indices. The
outward flux is `-B_epsilon`, with the inward expression exactly

```text
B_epsilon[chi;j_P]=integral db chi h [
 C_zz q_z+C_zi eta^ij q_j
 -h_i eta^ik(C_kz q_z+C_kj eta^jl q_l)
]_(z=h).                                                   (15)
```

The induced square root cancels the unit-normal square root; inserting
an additional surface factor would be wrong. The signs of all time
contractions come from `eta^tt=-1`.

Using (14), (15) is the sum of distributional pairings

```text
(pi/2)<T_epsilon,chi f_epsilon>
+ <[C_zi],chi eta^ij g_epsilon,j>
- (pi/2)<[C_kz],chi eta^ik(h_i/h) f_epsilon>
- <[C_kj],chi eta^ik h_i eta^jl g_epsilon,l>.                (16)
```

Every test in this formula is smooth on a fixed compact set. In order,
their errors/contributions relative to the desired boundary pairing are
`O(epsilon L_epsilon)+O(epsilon^2)`, `O(epsilon L_epsilon)`,
`O(epsilon L_epsilon)`, and `O(epsilon L_epsilon)`. The last term uses
the newly proved C_ij bound and `h_i=O(epsilon)`. This proves (2) and
shows why retaining the normal tilt is compatible with the same limit.
No product of two sharp singular distributions has been used.

## Original Region and Boundary Coordinates

Set `rho=1/r`, `Omega=e^xi`, `c_epsilon=sqrt(1-epsilon^2)`. The exact
Rindler-to-Poincare map is

```text
z=Omega rho,
t=Omega sqrt(1-rho^2) sinh(tau),
x=Omega sqrt(1-rho^2) cosh(tau).
```

For the cutoff `rho=epsilon`, define the conformal boundary point
`b_0=(Omega sinh(tau),Omega cosh(tau))`. Its cutoff projection and
the graph expressed in projected coordinates are

```text
b_epsilon=c_epsilon b_0
         =b_0-(epsilon^2/2)b_0+O_(C^m)(epsilon^4),
z_epsilon=epsilon Omega,
h_epsilon(t,x)=epsilon sqrt(x^2-t^2)/c_epsilon,
dt dx=c_epsilon^2 Omega^2 d tau d xi.                       (17)
```

Thus `B_epsilon=sqrt(x^2-t^2)/c_epsilon` satisfies the uniform
holomorphic hypotheses on any fixed compact wedge patch, and differs
from its limiting profile by O(epsilon^2). A profile assumed merely
smooth, without the stipulated holomorphic extension, is not covered
by the complex-strip proof above.

For the dimension-three scalar, the boundary metric and source weights
are

```text
g_P,b=Omega^2(-d tau^2+d xi^2),
j_P(b_0)=Omega j_R(tau,xi),
c_f,R(X;tau,xi)=Omega^3 c_f,P(X;b_0).                        (18)
```

The last relation uses the leading primary convention of the inverse
argument. In particular
`j_P c_f,P dt dx=j_R c_f,R d tau d xi` at the conformal boundary.
H_X acts before any observation-frame conversion and does not
differentiate the source-side Omega.

The O(epsilon^2) displacement in (17) cannot be omitted inside an exact
finite-cutoff expression. If `E_b=t partial_t+x partial_x`, then

```text
j_P(b_epsilon)
 =j_P(b_0)-(epsilon^2/2)E_b j_P(b_0)+O_(C^m)(epsilon^4).
```

For a singular boundary kernel the corresponding statement is a weak
one: changing variables moves the displacement to a smooth test. The
difference of its pushed-forward tests is bounded by
`C epsilon^2 ||phi||_(C^(m+1))` in C^m, including the Jacobian.
Since T_0 has finite order, its pairing changes by O(epsilon^2) with
that one extra derivative. This justifies the displaced null support;
there is no pointwise Taylor expansion of a delta distribution.

Substituting (17) in the scalar expansion, and retaining the displacement,
gives an explicit further check. Let
`q_R(rho,tau,xi)=q_A(z(rho,tau,xi),b(rho,tau,xi))` and
`D_R=partial_tau^2-partial_xi^2`. Then

```text
q_R(epsilon,tau,xi)
 =-pi j_R/(2epsilon)+(pi epsilon/8)(D_R+1)j_R
    +O_(C^m)(epsilon^3 L_epsilon).                          (19)
```

Indeed the displacement contributes
`(pi epsilon/4)(j_R+partial_xi j_R)`, and the ambient D_P term contributes
`(pi epsilon/8)(D_R j_R-2 partial_xi j_R-j_R)`. Their sum is the
displayed `(D_R+1)` coefficient. Dropping the displacement would miss it.

The derivative at fixed `(tau,xi)` is exactly

```text
partial_rho q_R|_(rho=epsilon)
 =Omega [q_z]_(y_epsilon)
  -(epsilon/c_epsilon)b_0^i [q_i]_(y_epsilon).              (20)
```

It is not `[q_z]` and is not a derivative at fixed projected b_epsilon.
The weighted radial bounds already proved also control the derivative
of the remainder in (19), giving

```text
partial_rho q_R|epsilon
 =pi j_R/(2epsilon^2)+(pi/8)(D_R+1)j_R
    +O_(C^m)(epsilon^2 L_epsilon).
```

One can check the coefficient directly with the scalar wave equation.
In rho coordinates its radial part is
`(rho^2-rho^4)partial_rho^2+(-rho-rho^3)partial_rho`. For
`q=A/rho+rho B`, the order-rho coefficient of `(Box-3)q` is
`-A-D_R A-4B`, reproducing (19).

The exact Rindler version of the inward face density supplies an
independent coordinate check on (15). In these variables

```text
sqrt(|g_R|)=rho^-3,
g_R^rho rho=rho^2(1-rho^2),
g_R^tau tau=-rho^2/(1-rho^2),  g_R^xi xi=rho^2.
```

Consequently the inward radial flux, with the full transformed covariant
source tensor, is

```text
B_R,epsilon=integral d tau d xi epsilon [
 (1-epsilon^2)^2 C_rho rho partial_rho q_R
 -C_rho tau partial_tau q_R
 +(1-epsilon^2)C_rho xi partial_xi q_R
]_(rho=epsilon).                                          (21)
```

It equals (15) with (17)'s exact Jacobian and the appropriate pulled-back
chi. For an explicit normal-density check, write
`R_0=sqrt(z^2+x^2-t^2)` and `rho=z/R_0`. Then

```text
d rho=((x^2-t^2)dz+zt dt-zx dx)/R_0^3,
sqrt(|g_R|) partial_y rho
 =c_epsilon^2 Omega^2 h^-3 (1,-h_t,-h_x)|_(y_epsilon).
```

This is precisely the density transformation underlying the inward
normal in (15). The outward face at increasing r, or decreasing rho,
has sign `-B_R,epsilon`.

The tensor transformations also give, weakly in fixed `(tau,xi)` tests,

```text
C_rho rho/epsilon=(2/pi)H_X[c_f,R]+O_D'(epsilon L_epsilon),
C_rho A=O_D'(epsilon L_epsilon),  A=tau,xi.
```

Here `partial_rho y=(Omega,O(epsilon),O(epsilon))`; hence C_rho rho
contains the leading `Omega^2 C_zz`, mixed terms O(epsilon) times C_zi,
and terms O(epsilon^2) times C_ij. All errors have the asserted size by
(1), and (17)'s distributional coordinate shift is controlled as above.
This check recovers (2) directly from (19)-(21).

For compact `j_R` at fixed positive times, its image j_P is smooth
compact with positive Poincare times. There are constants m,T,M>0 such
that its support has `x_b-t_b>=m`, `0<t_b<=T`, and `|x_b|<=M`.
Exact advanced support at a bulk point with `t>=0` requires

```text
t_b-t>=sqrt(z^2+(x_b-x)^2),
x-t>=x_b-t_b>=m.
```

It is therefore bounded and strictly inside the original wedge. Rindler
tau is a time function there, so each causal source contribution obeys
`0<=tau_y<=s`, the original Lorentzian vertex window. For the fixed
initial-slice observation, the collar tensor has no support near t=0:
`t^2-(x-x_X)^2>=(a-h)^2`. Fixed smooth cutoffs can thus be one on the
whole radial pairing support while avoiding t=0, the horizon, and
transverse ends. This is only a support statement for this sharp causal
radial pairing, not for all faces of the double-vertex contour.

For that pairing, (2) now yields the original-region radial identity

```text
B_R,epsilon[j_R]
 -> integral d tau d xi j_R(tau,xi) H_X[c_f,R(X;tau,xi)],
error = O(epsilon(1+|log epsilon|) S_48(j_P)).               (22)
```

No Poincare vertex-region enlargement has been assumed. The original
region is preserved by the coordinate map and the demonstrated support.

## Limits, Verification, and Remaining Work

The proved limit uses the exact advanced scalar and causal tensor at
each positive cutoff, followed by epsilon->0 on fixed compact data.
The frozen challenge's diagonal finite-width counterexample remains
valid. The graph construction does not restore a contact discarded by
a truncated finite-width scalar prescription. Nor does it authorize
shrinking sharp windows or integrating these fixed-X constants through
a cap where X approaches its boundary.

The local graph gate and its compact original-Rindler radial-face
application are closed under the stated inputs. The full cap/fold,
actual prepared-state integration, projector flux Q=L A, other faces,
corner/current improvements, contour winding, renormalization and
counterterm data, infinite modular range, matter/other placements,
state comparison, and full order-G result remain undone here.

Independent in-memory symbolic checks verified (3), the rho gradient,
the directed normal-density identity, the rho metric, the order-rho
Klein-Gordon coefficient, and the cancellation giving the `(D_R+1)`
term. They imported no parent module and wrote no artifact.
The proof's inner/outer estimates and flux cancellations are analytic,
not inferred from test counts or numerical precision.

Frozen challenge SHA256 at start:
`580876c5f1843ccd3a69ecc9e6894272f83512abb0efd791fe78c1289c590b35`.
Frozen boundary-review SHA256 at start:
`c29f6667c0ba122d2dcef0037533e3dc24e68aa953a9a940ba0895691f474607`.
Both frozen hashes matched at finalization. The new sidecar's local links,
ASCII encoding and paired code fences passed a read-only check.

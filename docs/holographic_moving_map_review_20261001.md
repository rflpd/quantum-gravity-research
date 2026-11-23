# Independent moving-map and small-radius review

Date: 2026-10-01. Independent challenge sidecar, frozen without evaluating
interacting numerical data. Only this document was written; no scripts or
parent protocols were edited. Convention: `fixedphysicalD1.5`, unit external
two-point normalization, real minimally coupled scalar, standard reflecting
boundary conditions, zero independent finite scalar quartic,
`c_CFT=3/(2G)`, and connected scalar shift `K=-9/2`. No VMFT substitution.

**Finding:** the proposed two cross-ratios are correct for the specified
normalized primary local quench. The derivation requires separate chiral
continuations and the half-circle separation supplied by the mixture
Hessian. The frozen scalar logarithm is
`K (z_plus*z_minus)^(3/2) log(z_plus*z_minus)` in `F1`, not twice this
expression. Relative entropy and entropy have opposite quadratic signs.
This verifies the analytic map and selected OPE constraints, not the full
moving order-G integral or its numerical error coverage.

## Inputs and coefficient convention

Read the [moving gate](holographic_order_G_moving_gate_20261001.md),
[moving protocol](holographic_moving_protocol_20260930.md), and
[four-point argument](holographic_fourpoint_entropy_argument_20261001.md).
The [quench preparation](holographic_quench_protocol_20260930.md) fixes

```text
|psi(t)> = (2 alpha)^D exp(-iHt) exp(-alpha H) O(0)|0>,
tau = reduced |psi(t)><psi(t)|, sigma = interval vacuum,
rho_epsilon = sigma + epsilon(tau-sigma),
D_rel(rho_epsilon||sigma) = epsilon^2 [Q0 + G Q1 + ...] + o(epsilon^2),
D_rel''(0) = 2Q,          Q = Q0 + G Q1 + ... .
```

The insertion derivation below is direct coordinate algebra. The bilocal
density representation and half-circle modular gluing are established in
[Sarosi--Ugajin, 1705.01486v3](https://arxiv.org/html/1705.01486v3),
Eqs. (2.6)-(2.8), (3.19)-(3.21), and (3.33)-(3.35). Those passages were
checked in the primary HTML and local archived text. Their method already
allows time-dependent insertion locations. The spectral Hessian in the
local four-point argument fixes the coefficient normalization here; the
displayed Fisher expression (3.37) should not override `D_rel''=2Q`.

The imported binding input is the fixed-physical result documented in the
[Mellin review](holographic_mellin_inverse_review_20261001.md), especially
its identical-scalar normalization. This sidecar does not independently
recompute that gravitational binding energy. It independently derives its
moving entropy implication. The [prior-art comparison](holographic_static_entropy_prior_art_20261001.md)
distinguishes this input from the formal VMFT value `K=-9`.

## Actual quench pair in interval coordinates

Use physical time `t_phys`, interval center `c`, radius `R`, observation
time `t`, and preparation scale `alpha>0`. Retain `0<R<alpha/2`.
With the state evolved into the observation surface, equivalently evaluate
Heisenberg observables at time `t` with ket source at `t_phys=+i alpha`
and bra source at `t_phys=-i alpha`, both at physical position zero.
Indeed `O(+i alpha)|0> = exp(-alpha H) O(0)|0>`. Thus the source times
have not been guessed from a metric or a coherent-state tangent.

Define, independently in each chirality,

```text
q_plus  = x_phys + t_phys,       C_plus  = c+t,
q_minus = x_phys - t_phys,       C_minus = c-t,
eta_pm(q) = (R+q-C_pm)/(R-q+C_pm) = exp(v_pm),
v_plus = Y+T,                   v_minus = Y-T.
```

The last equality follows from the moving protocol's boundary Rindler
map, since `q_pm=C_pm+R tanh(v_pm/2)`. The actual preparation points are

```text
             q_plus             q_minus
bra          -i alpha           +i alpha
ket          +i alpha           -i alpha

eta_plus,bra  = (R-C_plus-i alpha)/(R+C_plus+i alpha),
eta_plus,ket  = (R-C_plus+i alpha)/(R+C_plus-i alpha),
eta_minus,bra = (R-C_minus+i alpha)/(R+C_minus-i alpha),
eta_minus,ket = (R-C_minus-i alpha)/(R+C_minus+i alpha).
```

For either real `C`, introduce positive `L(C)` and `s(C)` by

```text
L(C) = sqrt(((R-C)^2+alpha^2)/((R+C)^2+alpha^2)),
s(C) = atan2(2 alpha R, C^2+alpha^2-R^2),
sin s(C) = 2 alpha R /
           sqrt((C^2+alpha^2-R^2)^2+4 alpha^2 R^2).
```

Here the second `atan2` argument is strictly positive, so `0<s<pi/2`
and this agrees with the ordinary arctangent in the moving protocol.
Let `L_pm=L(C_pm)` and `s_pm=s(C_pm)`. Then, exactly,

```text
eta_plus,bra  = -L_plus  exp(+i s_plus),
eta_plus,ket  = -L_plus  exp(-i s_plus),
eta_minus,bra = -L_minus exp(-i s_minus),
eta_minus,ket = -L_minus exp(+i s_minus).
```

The factors `L_plus` and `L_minus` carry the real spatial and temporal
Rindler shifts. They are generally different. They cancel by common
chiral dilations in the normalized four-point function; setting them
equal before deriving the map is unnecessary and would misstate the
actual insertion locations.

For an explicit logarithmic coordinate description, set

```text
Y0 = (log L_plus + log L_minus)/2,
T0 = (log L_plus - log L_minus)/2,
b = (s_plus+s_minus)/2,          v = (s_minus-s_plus)/2.
```

On the preparation contour the bra and ket are respectively
`(T,Y)=(T0+i(pi+b),Y0-i v)` and `(T0+i(pi-b),Y0+i v)`.
The imaginary spatial displacement is the tilt. Erasing it replaces
the distinct chiral separations by their average.

## Four insertions, ordering, and modular continuation

Write `W=sigma^(-1/4)(tau-sigma)sigma^(-1/4)` and choose the orientation
of the real integration variable so

```text
C(u) = Tr[W sigma^(-iu) W sigma^(iu)],
Q = (pi/4) integral_R du sech^2(pi u) C(u).
```

This is the `u -> -u` version of the spectral convention in the earlier
argument and gives the same integral. It makes forward modular evolution
of the second pair `T -> T+2 pi u`. With the opposite convention, invert
all modular scale factors below, not just one of them.

The quarter sandwiches move the first pair's center to imaginary Rindler
time `pi/2`. Gluing the two copies places the second center at `3pi/2`.
In order `1=bra_1, 2=ket_1, 3=bra_2, 4=ket_2`, the four points are

```text
1: T=T0+i(pi/2+b),             Y=Y0-i v,
2: T=T0+i(pi/2-b),             Y=Y0+i v,
3: T=T0+2 pi u+i(3pi/2+b),     Y=Y0-i v,
4: T=T0+2 pi u+i(3pi/2-b),     Y=Y0+i v.
```

These labels specify the two bilocals and the `12-34` OPE channel; they
are not an assertion of increasing Euclidean time in index order. Follow
the density-matrix contour, continuously from `u=0`, without permuting
one bra/ket pair alone. Both chiral gaps remain nonzero since `s_pm<pi/2`.

Set `lambda=exp(2 pi u)`. Exponentiating the four points gives

```text
eta_plus = ( i L_plus e^(i s_plus),
             i L_plus e^(-i s_plus),
            -i lambda L_plus e^(i s_plus),
            -i lambda L_plus e^(-i s_plus) ),

eta_minus = ( -i L_minus e^(-i s_minus),
              -i L_minus e^(i s_minus),
               i lambda^(-1) L_minus e^(-i s_minus),
               i lambda^(-1) L_minus e^(i s_minus) ).
```

Divide these coordinates by `i L_plus` and `-i L_minus`, respectively.
This gives the convenient normalized representative

```text
w_plus  = (e^(i s_plus), e^(-i s_plus),
           -lambda e^(i s_plus), -lambda e^(-i s_plus)),
w_minus = (e^(-i s_minus), e^(i s_minus),
           -lambda^(-1) e^(-i s_minus),
           -lambda^(-1) e^(i s_minus)).
```

If physical-plane coordinates are wanted, use
`q_pm,j=C_pm+R(eta_pm,j-1)/(eta_pm,j+1)` on the unnormalized points,
then `x_j=(q_plus,j+q_minus,j)/2` and
`t_phys,j=(q_plus,j-q_minus,j)/2`. Alternatively a common imaginary
modular translation by `+i pi/2` puts points 1 and 2 back at the original
preparation pair. In that representative points 3 and 4 obey
`eta_plus,3/4=-lambda eta_plus,1/2` and
`eta_minus,3/4=-lambda^(-1) eta_minus,1/2`. Common translations do not
change the normalized four-point function.

The antiholomorphic coordinates are NOT obtained by conjugating the
holomorphic coordinates at real nonzero `u`. Their inverse modular scale
is essential to the actual Lorentzian configuration. Cross-ratios alone
cannot detect this particular mistake: `lambda -> 1/lambda` leaves the
answer below invariant. A positions-level check is therefore necessary.

## Cross-ratios and free analytic checks

In each chirality define `z=w12*w34/(w13*w24)`. Direct multiplication gives

```text
z_plus  = 4 lambda sin(s_plus)^2/(1+lambda)^2
        = sin(s_plus)^2 sech(pi u)^2,
z_minus = 4 lambda^(-1) sin(s_minus)^2/(1+lambda^(-1))^2
        = sin(s_minus)^2 sech(pi u)^2.
```

Thus both candidates pass. Primary Jacobians cancel between the
four-point numerator and the two normalized bilocals. Each single-pair
expectation equals one, so subtracting the vacuum in each tangent leaves
`C(u)=F(z_plus,z_minus)-1`. There is no additional moving amplitude
outside `F-1`. There is also no license to remove the two crossed free
pairings.

With `A_pm=sin(s_pm)^2`, `B=sin(s_plus)sin(s_minus)>0`, and
`x=tanh(pi u)` on the positive half-line,

```text
Q  = (1/2) integral_0^1 [F(A_plus(1-x^2),A_minus(1-x^2))-1] dx,
Q1 = (1/2) integral_0^1 F1(A_plus(1-x^2),A_minus(1-x^2)) dx.
```

Both arguments are even in `u` on the continued sheet. The positive,
generally unequal `z_plus,z_minus` are independent Lorentzian chiral
variables, not a conjugate Euclidean pair. If the Mellin interface uses
invariants, its inputs are `U=z_plus*z_minus` and
`V=(1-z_plus)(1-z_minus)`. Do not replace them by `z^2,(1-z)^2`.
Here `u` denotes modular time, whereas `U` denotes the Mellin invariant.

The off-diagonal generalized-free expression is

```text
F0-1 = (z_plus*z_minus)^D
       + [z_plus*z_minus/((1-z_plus)(1-z_minus))]^D.
```

At `D=3/2` its analytic small-angle expansion yields

```text
Q0 = (16/35) B^3 [1+(2/3)(A_plus+A_minus)+O((A_plus+A_minus)^2)].
```

This reproduces the moving protocol's unfitted free coefficient. Inserting
the exact sine factors reproduces its `d2`. At `c=t=0`,
`s_plus=s_minus=2 atan(R/alpha)`, giving the static interface with
`a=s_plus` and cylinder interval width `theta=2a`. More generally `ct=0`
also gives equal angles. Either time reversal or spatial reflection
interchanges the two angles, and uniform length rescaling leaves them
unchanged. The parent will implement the free numerical map, reflection,
and omitted-tilt tests; none was run in this sidecar.

## Frozen stress and scalar constraints

Define the exact beta moment

```text
J(p) = (1/2) integral_0^1 (1-x^2)^p dx
     = sqrt(pi) Gamma(p+1)/(4 Gamma(p+3/2)),
J(2)=4/15,                    J(3)=8/35,
ell = psi(4)-psi(9/2) = 2 log(2)-319/210.
```

The Ward coefficient per chirality is `2h^2/c_CFT`, with `h=3/4`.
Consequently the coefficient of G is

```text
F1_stress(z_plus,z_minus) = (4h^2/3)[k2(z_plus)+k2(z_minus)],
k2(z)=z^2 hypergeometric_2F1(2,2;4;z),
Q1_stress = (1/5)(A_plus^2+A_minus^2)
            +(6/35)(A_plus^3+A_minus^3)+O(A_plus^4+A_minus^4).
```

The first term is a sum of chiral fourth powers, not a product of chiral
squares. At equal angles this gives
`Q1_stress=theta^4/40+theta^6/840+O(theta^8)`. The `theta^6` coefficient
here belongs only to stress, not to the total interacting answer.

For the lowest scalar, the leading squared OPE coefficient is 2 and the
dimension is `2D+G K`. Spin zero gives equal weights `D+G K/2`. Therefore

```text
(2+G a1)(z_plus*z_minus)^(D+G K/2)
 = 2(z_plus*z_minus)^D
   +G (z_plus*z_minus)^D [a1+K log(z_plus*z_minus)] + ... .
```

In particular, the fixed input `K=-9/2` gives

```text
F1_scalar,log = -(9/2)(z_plus*z_minus)^(3/2) log(z_plus*z_minus),
F1_scalar,log(z,z) = -9 z^3 log(z).
```

Integrating just this leading OPE logarithm, with the exact angle factors,
gives the following unfitted prediction:

```text
Q1_scalar,log
 = K J(3) B^3 [log(A_plus*A_minus)+2 ell]
 = -(36/35) B^3 [log(A_plus*A_minus)+2 ell]
 = -(72/35) B^3 [log B+ell].
```

The `2 ell` is required because
`log(z_plus*z_minus)=log(A_plus*A_minus)+2 log(1-x^2)`.
The accompanying regular contribution from this leading scalar is
`(8/35) a1 B^3`, with `a1` not fixed by the binding shift. Descendants
give further terms. Thus the log moment above does not determine the
complete regular order-`R^6` coefficient.

For an explicit physical-radius statement put

```text
D_pm = (c+/-t)^2+alpha^2,       P=D_plus*D_minus,
Lsmall = 2 alpha R/sqrt(P),     B=Lsmall^2[1+O(R^2)].
```

At fixed `t,c,alpha`, the frozen leading contributions to `Q1` are

```text
Q1_stress,leading = (2 alpha R)^4/5 * (D_plus^(-4)+D_minus^(-4)),
Q1_scalar,log = -(144/35) Lsmall^6 log(Lsmall)
                -(72/35) ell Lsmall^6 + O(R^8(1+|log Lsmall|)).
```

The second line still refers only to the leading scalar logarithm. The
complete result contains analytic `R^6` terms from stress and `a1`.
The displayed remainder is a formal local expansion of the angle factors,
not a certified remainder for the full interacting entropy. `Lsmall` is
dimensionless; writing a bare `log R` without a reference scale hides
which regular `R^6` coefficient has been changed.

A useful coefficient-level diagnostic, conditional on the stated local
tree OPE, is

```text
lim_(R->0) [Q1-Q1_stress]/[B^3 log B] = -72/35.
```

This limit removes the unknown regular scalar coefficient without fitting
the logarithm. It does not prescribe finite-radius error tolerances.

## Signs, failure modes, and scope

For the affine mixture the vacuum modular energy is exactly linear in
epsilon within each fixed theory. Hence

```text
[Delta S]_(G epsilon^2) = -G epsilon^2 Q1.
```

Its leading stress term is negative. Since `log B<0` in this domain,
the leading scalar log enhances `Q1` for `K<0` and contributes negatively
to entropy at sufficiently small radius. At equal angles the coefficient
of `theta^6 log(theta)` is `-9/140` in `Q1` and `+9/140` in entropy.
A positive coefficient multiplying a negative logarithm is not a positive
entropy correction. No epsilon-squared boundary energy may be appended.

The implementation should explicitly reject these errors:

1. Doubling the Hessian kernel while still labeling its output Q.
2. Using `-9 log(z_plus*z_minus)` in F1; this doubles the scalar shift.
3. Keeping only one stress chirality, or using a product where its leading
   answer requires `A_plus^2+A_minus^2`.
4. Replacing both angles by their mean. Free leading normalization alone
   can obscure this mistake; the separate chiral corrections expose it.
5. Treating complex conjugation at nonzero modular time as the actual
   antiholomorphic continuation. The reduced cross-ratios accidentally
   conceal this error, so inspect the insertion coordinates themselves.
6. Replacing fixed physical D by fixed bare mass. The latter adds external
   dimension-derivative terms, including disconnected logarithms.
7. Importing `K=-9` from VMFT, inferring a regular scalar coefficient from
   K alone, or treating the stress block as the full exchange answer.

Exact symbolic algebra independently checked the Mobius cross-ratio from
the rational preparation points, `J(2)`, `J(3)`, the digamma difference,
the static stress series through `theta^6`, and the scalar static log
coefficient. No interacting correlator quadrature, new numerical dataset,
or float-based interval certificate was produced. Ordinary floating-point
parent checks must retain rounding qualifications.

The analytic prerequisites reviewed here pass. At this initial review the
independent G^0 numerical mapping check and protocol remained parent work;
the supplemental review below records their subsequent availability.
The positive
invariants and absence of cross-ratio branch crossings do not by themselves
prove convergence of a particular inverse-Mellin implementation, transfer
the static error bound to unequal chiral arguments, justify exchanging
the G expansion with endpoint integration, or establish an interacting
finite-epsilon remainder. The combined boundary Hessian must not receive
additional area or QES terms after the complete correlator calculation.

## Supplemental challenge of the frozen moving protocol

The parent subsequently supplied the
[moving four-point protocol](holographic_moving_fourpoint_protocol_20261001.md)
and [G^0 mapping report](../data/derived/holographic-moving-fourpoint-v2/report.json),
before interacting moving evaluation. This bounded supplement inspected
them and `scripts/holographic_moving_fourpoint.py` without running the
script or computing any interacting values. Reviewed SHA-256 snapshots:

```text
protocol: 9199b839b8eb40f5c3f75d3d363204c547b0a9fef5c00a6763b1fda4958a539f
script:   3a56b91b1b2d99b259ace34307844fc6fad767b9392dcbabf4c08f66a09fb2e0
report:   20343c13d8919282a92e8af41d003e4323446e4234e1a0b0359bcadb006ee2fb
```

The report records maximum relative difference `2.5290880500961066e-13`
against the old bulk calculations on nine settings, raw-coordinate
cross-ratio residual `7.549516567451064e-15`, and zero centered residual.
These are inspected parent results, not an independent numerical replay.
Its flags correctly say no interacting moving result and no bounded
floating-point roundoff.

The new protocol's state map, Appell expression, stress normalization,
scalar logarithm, and entropy sign agree with the independent derivation
above. The following implementation-check limitations remain in the
reviewed script snapshot:

1. Lines 125-133 compute raw-coordinate cross-ratios, but cannot detect
   changing `inverse=True` to `False` for the antiholomorphic boost.
   The equality under `lambda -> 1/lambda` is exact. An additional
   coordinate-level check of `eta_minus,3/eta_minus,1=-exp(-2 pi u)`
   and the corresponding plus ratio would challenge the prescribed
   continuation. The current formula is correct; the negative control
   is missing.
2. Lines 134-143 compute and record `centered_relative_error` without
   checking a tolerance before setting `free_state_map_controls_passed`.
   The current residual is zero, so this is an enforcement gap rather
   than evidence of a failed static regression. Subsequent inspection of
   `tests/test_holographic_moving_fourpoint.py:26` found explicit static
   checks at three angles. The gap is confined to the standalone report
   builder; it is not missing static coverage in the test suite.

### The normalized slope is -36/35

The apparent factor-two difference from the earlier `-72/35` diagnostic
is entirely the logarithm used on the horizontal axis. The new protocol
sets `W=A_plus*A_minus=B^2`, `L=log W=2 log B`, and

```text
Y(R) = [Q1(R)-Q1_stress(R)]/W(R)^(3/2).
```

The local scalar expansion gives

```text
Y(R) = -(36/35) L(R) -(72/35) ell +(8/35) a1
       +O(R^2(1+|log R|)),
L(R)-L(R/2) = 4 log(2)+O(R^2),
[Y(R)-Y(R/2)]/[L(R)-L(R/2)] -> -36/35.
```

Thus the protocol's normalized slope passes, including its sign. The
unknown leading regular coefficient cancels from the difference. The
local OPE does not require monotonic approach at the chosen finite radii.
The protocol's physical `R^6 log(R/alpha)` coefficient also agrees.

For future numerical assessment, if `e_R` bounds the absolute error in
the stress-subtracted numerator at radius R, the contribution of these
errors to the slope is at most

```text
[e_R/W(R)^(3/2) + e_(R/2)/W(R/2)^(3/2)] /
abs(log W(R)-log W(R/2)).
```

This assumes exact angle factors; their numerical errors require their
own propagation. Dividing by `W^(3/2)=O(R^6)` amplifies absolute errors,
and subtracting an `O(R^4)` stress contribution adds cancellation risk.
A small relative error on Q1 alone therefore does not establish a
resolved scalar slope. The protocol appropriately leaves unresolved
slopes unqualified rather than fitting K.

### Independent derivation of Phi(a,b)

Use `y=1-x^2`, `W=A_plus*A_minus`, and

```text
U=W y^2,
V=(1-A_plus y)(1-A_minus y),
Vmin=(1-A_plus)(1-A_minus),
0<Vmin<=V<=1.
```

Let `E(U,V)` denote one complete exchange pairing. The identical-real-
scalar correlator requires

```text
E(U,V) + (U/V)^D E(V,U) + U^D E(1/U,V/U).
```

On a shifted Mellin contour with real parts `a,b`, the one-channel
absolute-kernel bound is `Bker(a,b) U^(a+b) V^(-b)`. Apply the two
crossing prefactors explicitly. The three spatial factors are

```text
U^(a+b) V^(-b),
U^(D-b) V^(a+b-D),
U^(D-a) V^(-b).
```

The third exponent is `D-a`, not `D-b`; these agree only on the central
contour. Retain `0<a,b<1/2`, `D>1`. Then `a+b<D`, all three displayed
V powers are negative, and all y powers are positive. Bounding each V
power at `Vmin` and integrating the y powers with the coefficient
measure `dx/2` proves exactly

```text
Phi(a,b) = J(2a+2b) W^(a+b) Vmin^(-b)
           +J(2D-2b) W^(D-b) Vmin^(a+b-D)
           +J(2D-2a) W^(D-a) Vmin^(-b).
```

The protocol's Phi therefore passes. Substitution `A_plus=A_minus=A`
gives precisely the previously reviewed static Phi. This reduction and
`K J(3)=-36/35` were also checked with exact symbolic algebra. An initial
symbolic substitution check failed to rewrite an expanded square; the
check was reformulated using independent positive W and Vmin symbols
and passed. No numerical bound was inferred from that algebraic check.

The Gamma-moment, spectral-tail, mesh, and frequency-tail constants
depend on contour and theory parameters, not on the two external
angles. They remain valid because U,V are positive and their imaginary
Mellin powers have modulus one. The existing shifted-contour conditions
must still hold for every axis and corner in the mesh estimate. For
example `0<kappa-r<kappa+r<1/2` is sufficient for a mesh displacement r.

Accordingly the exact-arithmetic Mellin approximation bound becomes

```text
T_N Phi(kappa,kappa)
 +rho sum_axes Bker(a,b) Phi(a,b)
 +rho^2 sum_corners Bker(a,b) Phi(a,b)
 +Ltail Phi(kappa,kappa).
```

Here `T_N` retains its `D=3/2,N>=2` restriction. This comparison includes
exact explicit pole corrections on both sides. It does not bound their
numerical evaluation, the final x quadrature, or rounding. There is no
missing chiral factor of two in Phi or in its entropy measure.

### Moving endpoint control, including an explicit tail bound

The reviewed one-channel fixed-contour estimate has the form
`|E_fixed(U,V)|<=C(D,kappa) U^(2 kappa) V^(-kappa)` for
`0<kappa<1/2`, `D>1`. In the notation of the earlier Mellin review,

```text
g=min(4 kappa,2-4 kappa),
Wspectral=Gamma(2D)/Gamma(D+1)^2,
C0=2D^2 Gamma(2D-1)/Gamma(D)^4,
M0=Gamma(2 kappa)/2^(2 kappa),
M2=Gamma(2 kappa+2)/2^(2 kappa+2),
C(D,kappa)=Gamma(D-2 kappa)^2 *
 [8D^2 Wspectral M0 M2/(Gamma(D)^2 g)+C0 M0^2].
```

The three-channel fixed-contour contribution is therefore bounded by

```text
C(D,kappa) * [
 W^(2 kappa) Vmin^(-kappa) y^(4 kappa)
 +W^(D-kappa) (Vmin^(2 kappa-D)+Vmin^(-kappa)) y^(2D-2 kappa)].
```

Both powers are positive. No cancellation between diagrams is needed.
At H=1 the explicit pole is independent of its first argument and equals

```text
Ppole(v)=2D^2 [log(v) coth(log(v)/2)-2],
Ppole(1)=0,                    Ppole(v)=Ppole(1/v).
```

For real `l=log(v)`, elementary inequalities give

```text
0<=Ppole(v)<=2D^2 |l|,
0<=Ppole(v)<=(D^2/3) l^2.
```

For the first upper bound use `l/(exp(l)-1)<=1` for `l>=0` and evenness.
For the second put `r=|l|/2`: the power series of
`(1+r^2/3)sinh(r)-r cosh(r)` has coefficients
`4n(n-1)/(3(2n+1)!)>=0` at `r^(2n+1)`, proving
`r coth(r)-1<=r^2/3`.

Let `M=A_plus/(1-A_plus)+A_minus/(1-A_minus)`. Since
`-log V<=M y`, the direct pole is bounded by `(D^2/3) M^2 y^2`.
The crossed poles are `(U/V)^D Ppole(U)` and `U^D Ppole(V/U)`.
Together all explicit-pole terms satisfy

```text
|F1_poles| <= (D^2/3) M^2 y^2
 +2D^2 W^D y^(2D) * [
   (Vmin^(-D)+1)(|log W|+2|log y|)+|log Vmin|].
```

This proves an absolutely integrable majorant at x=1. At x=0 all
arguments are finite and positive with `V>=Vmin>0`, so that endpoint
is regular for every fixed pair `0<A_plus,A_minus<1`. The full tree
coefficient therefore exists on this moving contour. The conclusion
does not rely on the scalar OPE being used to predict the slope.

For a concrete omitted endpoint window `1-delta<x<1`, take
`0<delta<=1/2` and define, for `p>0`,

```text
H_p(delta)=2^(p-1) delta^(p+1)/(p+1),
L_p(delta)=2^(p-1) delta^(p+1) *
           [-log(delta)/(p+1)+1/(p+1)^2].
```

With `t=1-x`, `t<=y<=2t`, these respectively bound
`(1/2) integral y^p dx` and `(1/2) integral y^p |log y| dx` on that
window. Combining the estimates gives the explicit exact-arithmetic
tail certificate

```text
|(1/2) integral_(1-delta)^1 F1 dx| <=
 C(D,kappa) * [
  W^(2 kappa) Vmin^(-kappa) H_(4 kappa)
  +W^(D-kappa)(Vmin^(2 kappa-D)+Vmin^(-kappa)) H_(2D-2 kappa)]
 +(D^2/3) M^2 H_2
 +2D^2 W^D * [
  ((Vmin^(-D)+1)|log W|+|log Vmin|) H_(2D)
  +2(Vmin^(-D)+1) L_(2D)].
```

All H and L functions in this display are evaluated at delta. The
bound can be loose and has not been evaluated here. It supplies endpoint
control if an implementation explicitly excludes this window; it is
not a bound on quadrature over the remaining interior. Direct evaluation
at x=1 must use the limiting value zero rather than computing `log(0)`
or `1/U` there.

The earlier uniform H-limit argument also extends to fixed unequal
angles. Keep its contour separation and compact H range unchanged.
The direct pole has bounded `U^(H-1)` and remains `O(y^2)`; the second
has `O(y^(2D)(1+|log y|))`. For the third use the within-pair symmetry
to rewrite `C_H(1/U,V/U)=C_H(1/V,U/V)`: its first argument stays bounded,
and the same Euler-integral logarithmic majorant applies to the second.
Together with the fixed-contour domination this permits the dimensional
H limit through the moving tree integral. It is not a uniform statement
as either angle approaches pi/2 and does not control the physical G
expansion or the finite-epsilon remainder.

**Supplemental decision:** the normalized slope, Phi, and moving tree
endpoint integrability pass analytically. The two implementation-check
gaps above should be made explicit in the parent's verification claims.
No interacting moving values were calculated or used to choose any
coefficient, bound, or acceptance threshold in this review.

## Bounded implementation aftermath review

After the analytic constraints and supplement above were written, the
parent supplied an initial interacting report and authorized a read-only
implementation inspection. No interacting calculation or test was run by
this sidecar. Inspected snapshots:

```text
scripts/holographic_moving_interaction.py
  SHA-256 5a4b104e642fab96410f75a6a24b7a59411bd790edf19e6b84d3d64a5d89381b
data/derived/holographic-moving-interaction-v1/report.json
  SHA-256 181e78f386362f861e7a72f160a56cbe097391f9ef33a2c4711c534bb8f7f4be
```

The report and source support these bounded conclusions:

- `exchange`, line 19, uses the correct positive U,V invariants, the
  three transformations and their prefactors. Its H=1 explicit-pole
  replacement has the right normalization. Evaluating that expression
  at 50 digits mitigates internal cancellation but does not repair the
  already rounded input V or certify its error.
- `spatial_bound`, line 51, matches the proven Phi including the
  asymmetric third exponent `D-a`. `bounds`, line 59, retains the
  central contour, admissible shifts, full mesh axis/corner sums,
  actual cutoff `ceil(cutoff/step)*step`, and the reviewed pole constant.
- The stress subtraction and slope use `W^(3/2)` and `log W` consistently.
  `covered_mellin_slope_bound`, line 120, propagates the covered Mellin
  errors with the correct sum and logarithmic denominator. It does not
  include stress quadrature, final entropy quadrature, rounded angle
  factors, or cancellation/rounding errors. The report's false flags
  for total slope and quadrature error bounds correctly retain these
  exclusions.
- The source's absolute `1e-10` refinement check, line 112, is a diagnostic
  on Q1, not an absolute or relative slope certificate. It must not be
  interpreted as certifying the normalized residual.

One latent API issue is visible in `exchange`: arbitrary `**settings`
are forwarded to `mellin.single_exchange`, which accepts D and H, while
the crossing powers and replacement pole remain fixed to `D=1.5,H=1`.
A caller supplying a different D or H would silently combine inconsistent
pieces. The inspected report passes only count, step, and cutoff, so this
does not invalidate its values. The implementation should restrict those
theory overrides if this helper becomes a broader interface. No code was
changed here.

The inspected report gives the two successive slopes
`-1.0030191656972782, -1.018940790804679` at `(t,c)=(.5,.7)` and
`-1.014547129403701, -1.023806676785063` at `(1.5,.7)`, with matching
spatial-reflection results. These parent data are consistent with approach
to the independently frozen `-36/35`; they do not prove the limit.
The reported covered Mellin slope bounds grow from approximately
`3.71e-6` to `5.93e-5` and from `5.27e-5` to `8.49e-4`, respectively.
Their growth illustrates the normalization issue discussed above even
though the observed residuals from the predicted slope decrease. These
numbers were read from the report, not recomputed or used to fit anything.

Read-only inspection of the two moving test files found static regression,
chirality/crossing, asymmetric-contour spatial-bound, bound-precision,
and altered-report controls. These tests were not executed in this
sidecar because their build/replay tests evaluate interacting values.
The missing inverse-boost negative control remains relevant: equality
of reduced cross-ratios cannot verify that continuation sign.

No default-path crossing or coefficient defect was found in this bounded
inspection. The recent-primary overlap audit, including 2608.19305,
remains the parent's separate work; this review makes no new novelty or
literature-exclusion claim. The only file written by this sidecar is this
review document.

## Final code-check closure

The parent addressed all three concrete implementation findings. A final
read-only check confirms:

- `modular_positions` and `verify_modular_positions` separately enforce
  the plus and minus scale ratios. The mapping builder rejects the wrong
  antiholomorphic direction at every tested nonzero modular time. The
  dedicated test also demonstrates that the wrong direction is invisible
  to the reduced cross-ratio. This closes the continuation-control gap.
- The mapping builder now raises when the centered residual exceeds
  `1e-12`. A mutant test doubles the static reference and requires that
  failure. This closes the standalone static-gate gap.
- `exchange` now has explicit keyword-only `count`, `step`, `cutoff`, and
  `contour` parameters. D/H overrides fail at argument binding, and tests
  require those TypeErrors. This closes the latent theory-override issue.

Checked source hashes:

```text
mapping:     53aa82cc6864eb6a4ff34a3b6a229aa816847cdbdb7f70d9ef5c1cb9ce3708b9
interaction: 3f4ff141b85a0ee56707f1c095cd77e5e00fb2fe9005dd800112b511716d6964
```

The [mapping v3 report](../data/derived/holographic-moving-fourpoint-v3/report.json)
has SHA-256
`81015e1b3eed79630d67a837f863c2b0f7ae1aecc52cbdfbb6474665b725e9e8`.
The [interaction v2 report](../data/derived/holographic-moving-interaction-v2/report.json)
has SHA-256
`b8574ba91580113e1ca002969e124965ae530b1f774de01fa87303e737018fad`
and references that exact mapping hash. Their script hashes match the
inspected sources. Mapping v3 records zero centered residual and a maximum
position residual about `2.24e-16`; these remain parent-reported floats.

This closure is based on source, test-definition, and report-reference
inspection, not another test execution or interacting numerical replay.
No outstanding implementation finding remains from this bounded review.
Final entropy quadrature, rounding, and total slope error remain unbounded
as labeled. The analytic endpoint-tail bound above is available for a
later implementation batch; it has not been added to the current code or
error budget. Earlier findings and report snapshots are retained above
as the review record and are superseded by this closure where stated.

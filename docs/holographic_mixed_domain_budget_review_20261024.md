# Mixed-source disk and modular-tail budget: independent review

2026-10-24. The proposed exact Möbius disk identity is correct. Its
uniform phase gap is `1.193385758140043...`, compared with the previous
`0.262973128610630...`. Explicit source-mass, intrapair, compact-modular,
and modular-tail bounds follow below. The only unevaluated bound is the
parent-supplied fixed-inverse constant `K(a,b,eta)`; there are no unknown
suprema. In particular, at modular cutoff `L=1`, the absolute omitted
normalized tree coefficient is at most

```text
1.257820e-5 K(1/4,1/4,eta_*) + 8.03943e-7,
eta_* = 1.1933857581400432467247111569... .
```

This is an analytic bound, not an evaluation of F1 or Q1. Keep fixed
physical `D=3/2`, `alpha=pi/4`, `T>=1`, unit external two-point
normalization, and the existing zero-independent-finite-quartic
prescription. The complete all-channel primary amplitude already exists;
the reported complex-adapter status is 15 gates and 3 replays passed.
Those checks were not rerun here. This document is a bounded sidecar to
the parent's Gamma, Mellin-pole, frequency-window, and mesh work.

**Inputs and notation.** The mathematical inputs are the
[integration-next note](holographic_mixed_integration_next_20261024.md),
[interacting-contour review](holographic_mixed_interacting_contour_review_20261024.md),
[actual wavepacket argument](holographic_mixed_wavepacket_argument_20261024.md),
and [fixed-D global module](holographic_mixed_global_module_20261024.md).
The source geometry and channel conventions were also checked by reading
`scripts/holographic_mixed_wavepacket.py`,
`scripts/holographic_mixed_complex_exchange.py`, and
`scripts/holographic_mellin_inverse.py`; none was imported or executed.

Use the existing continued logs, with all four source labels independent:

```text
S = ell12+ell34,       A = ell13+ell24,       B = ell14+ell23,
LU = S-A,             LV = B-A,
N = d12 d34 > 0,      DA = |d13 d24|,        DB = |d14 d23|.

|U| = N/DA,           |V| = DB/DA,           |U/V| = N/DB.
```

The variable `eta_z` below is the Möbius coordinate; `eta_*` is a phase
gap. Neither denotes the modular rapidity `sigma=2pi|s|`.

**Exact source disk and phase margin.** Put `r=exp(-T)`,
`R=tan(alpha/2)`, `a0=R+i`, `b0=R-i`, and
`k=(R^2+1)(1-r^2)`. Here `b0` is only an algebraic coefficient, not the
primary source amplitude denoted by that symbol in the wavepacket note.
For

```text
eta_z = (a0 zeta+b0)/(b0 zeta+a0),
C = (b0^2-r^2 a0^2)/k = -cos(alpha)-i sin(alpha)coth(T),
rho = 4Rr/k = sin(alpha)csch(T),
```

direct expansion gives exactly

```text
|eta_z-C|^2-rho^2
 = |a0^2-b0^2|^2 (|zeta|^2-r^2)/(k |b0 zeta+a0|^2),
|C|^2-rho^2 = 1.
```

The denominator cannot vanish for `|zeta|<=r<1`, since `|a0|=|b0|`.
Thus the entire closed source disk maps to the displayed disk. The actual
source is an annulus inside it; using the disk is a support enclosure,
not a change to the source measure. Boundary extrema remain legitimate
uniform bounds although the smooth time weight vanishes at its endpoints.

Define

```text
gamma = atan2(sin(alpha)coth(T),cos(alpha)),
beta = atan(rho),
u_* = asinh(rho),
delta = pi/2-gamma-beta,       epsilon = gamma-beta.
```

The modulus extrema are
`sqrt(1+rho^2) +/- rho = exp(+/-u_*)`. Tangents from the origin subtend
angle `asin(rho/|C|)=atan(rho)`, giving

```text
|u| <= u_*,
pi/2+delta = pi-gamma-beta <= theta <= pi-gamma+beta = pi-epsilon.
```

The disk is strictly below the real axis because
`sin(alpha)coth(T)>rho`. For `0<alpha<pi/2`, it is strictly left of the
imaginary axis precisely when `rho<cos(alpha)`, equivalently
`sinh(T)>tan(alpha)`. Thus the proposed positive-`delta` condition is also
correct. The threshold agrees with the previous
`Tcrit=2 atanh(tan(alpha/2))`. Disk nesting as `T` increases justifies
using all constants at `T=1` uniformly for `T>=1`.

At `alpha=pi/4,T=1`, the evaluated exact expressions are:

| Quantity | Value (rounded for display) |
| --- | ---: |
| rho | 0.601689978712589 |
| gamma | 0.919916158771889 |
| beta | 0.541661205249294 |
| u_* | 0.570273503193099 |
| delta | 0.109218962773713 |
| epsilon | 0.378254953522595 |
| theta_min | 1.680015289568610 |
| theta_max | 2.763337700067198 |

Transfer these bounds through the same individual-denominator argument
as the contour review. The same-side arguments are bounded by
`theta_max-theta_min=2beta`. For positive modular time the two
opposite-side arguments have opposite signs, each bounded in magnitude
by `pi-2delta`; negative time conjugates them. Therefore

```text
|Im A| <= a_* = 4beta = pi-2delta-2epsilon
                         = 2.166644820997177...,
|Im B| <= b_* = pi-2delta = 2.923154728042367...,

max(|Im LU|,|Im LV|,|Im(LU-LV)|)
 <= a_*+b_* = 2pi-eta_*,
eta_* = 4delta+2epsilon = 1.193385758140043... > 0.
```

This is a guaranteed gap, not a claim that the simultaneous four-leg
phase extremum saturates it. It improves the old guaranteed gap by a
factor `4.538052098497963...`. The three channel transformations permute,
up to signs, the three imaginary quantities in this maximum; hence the
same gap applies to every channel.

For compatibility with the parent's tilt convention, if
`p=Im LU`, `q=Im(LU-LV)`, then
`max(0,p,q)-min(0,p,q)=max(|p|,|q|,|p-q|)<=2pi-eta_*`.
Its midpoint `lambda` consequently gives
`max(|p-lambda|,|q-lambda|,|lambda|)<=pi-eta_*/2`.
This verifies the geometric input to the proposed split. In the supplied
`K(a,b,eta)` formula, **eta is the full tube gap `eta_*`**, not its half;
the parent's associated `gamma=sin(eta/4)` uses that convention. No Gamma
integral or frequency estimate is derived or evaluated here.

**Source mass, intrapair factors, and the exact norm.** Write the source as

```text
dw = j(t)exp(-Dt)dt/I(D) * dphi/(2pi),    integral dw = 1,
j(t) = exp(-t-1/t-1/(2-t)),              0<t<2,
f(zeta) = 1-2cos(alpha)zeta+zeta^2,
dnu_T = [2sin(alpha)/|f(zeta)|]^D dw.
```

An improvement over the product bound `(1-r)^2` is available without any
source quadrature. On `zeta=r exp(i phi)`, putting `x=cos(phi)` gives

```text
|f|^2 = 4r^2 x^2-4r(1+r^2)cos(alpha)x
        +(1-r^2)^2+4r^2 cos(alpha)^2.
```

Its vertex is `x=cos(alpha)cosh(T)>1` for this `T>=1` domain, so its
minimum and maximum on the boundary occur at `x=1` and `x=-1`.
The roots of `f` are on the unit circle; the maximum-modulus principle
applied to `f` and `1/f` extends both bounds to the disk:

```text
f_-(T) = 1-2cos(alpha)e^(-T)+e^(-2T) <= |f|,
|f| <= f_+(T) = 1+2cos(alpha)e^(-T)+e^(-2T),

[2sin(alpha)/f_+(T)]^D <= integral dnu_T <= M_T,
M_T = [2sin(alpha)/f_-(T)]^D <= M_1 = 3.486423855066753... .
```

At `T=1`, `f_-=0.615075188213724...`,
`f_+=1.655595378259502...`; the lower mass bound is
`0.789480102280269...`. Positivity of `j` removes the need to bound
`I(D)` separately: `dw` is exactly a probability measure. No new angular
or time integration has been performed.

The intrapair factors obey

```text
d_- = 4sin^2(epsilon) <= d12,d34 <= d_+,
d_+ = 2[cosh(2u_*)+cos(2delta)],

d_- = 0.545528017553081...,
d_+ = 5.400597620890543...,
d_+^(-2D) <= N^(-D) <= d_-^(-2D) = 6.159547649844295... .
```

Indeed the angular sums lie in `[pi+2delta,2pi-2epsilon]`, on which
cosine is increasing. The lower bound uses `cosh(du)>=1` and the upper
bound uses `cosh(du)<=cosh(2u_*)`.

For later use all real modular times also satisfy

```text
|d13|,|d24| >= g_A = 2[1+cos(2beta)] = 2.936791084663681...,
|d14|,|d23| >= g_B = 4sin^2(delta) = 0.0475257010420784... .
```

One direct check of the required inequality is, for `c,C>=1` and
`x=cos(v)`,

```text
|c+cos(v+i sigma)|^2-(1+x)^2
 = (c-C)^2+2(1+x)(cC-1) >= 0,    C=cosh(sigma).
```

The exact fixed-D norm must still be retained:

```text
Zbar_T = integral dnu_i dnu_j d12^(-D)
       = sum_(n>=0) [(D)_n/n!]^2 e^(-4nT)
                       [I(D+2n)/I(D)]^2 >= 1.
```

An optional wholly analytic upper bound is
`Zbar_T <= (1-e^(-4T))^(-9/4) <= 1.042469330796927...`.
To see it, `I(D+2n)<=I(D)` and
`[(D)_n/n!]^2 <= (D^2)_n/n!`: the coefficient-ratio inequality reduces
to `(n+D)^2 <= (n+D^2)(n+1)`, whose difference is `n(D-1)^2`.
This is a bound on the known norm, not a new interacting state fit.

The raw four-measure prefactor bound is explicitly

```text
integral dnu_i dnu_j dnu_k dnu_l N^(-D)
 <= M_T^4 d_-^(-2D) <= 910.059017136489... .
```

In fact that integral is exactly `Zbar_T^2`. Both facts will be used
below; replacing the integrand by four normalized one-leg weights would
not preserve this identity or the observable.

**The sole inverse input, with all three channels retained.** Let
`Efix(L1,L2)` be the existing exact fixed-contour seed inverse, including
its full spectral sum, regular term, and Ward normalization, but excluding
its explicit leading pole. Consume the parent's bound

```text
|Efix(L1,L2)| <= K(a,b,eta_*)
                exp[(a+b)Re L1-b Re L2],    0<a,b<1/2.
```

The parent supplies the computable expression for K. No positive-real
budget is substituted for it. With `K=K(1/4,1/4,eta_*)`, the exact
decomposition being bounded is

```text
F1 = Efix(LU,LV)
     + exp[D(LU-LV)] Efix(LV,LU)
     + exp[D LU] Efix(-LU,LV-LU)
     + P(LV) + exp[D(LU-LV)] P(LU) + exp[D LU] P(LV-LU),

P(L) = 2D^2[L coth(L/2)-2].
```

All powers use the supplied continued logs. Bounds on their magnitudes
do not replace them by principal logarithms of cross-ratio products.
The residue at zero is removable; the other poles `L=2pi i n` are
excluded by the uniform phase gap.

**Explicit modular endpoint constants.** All constants in the remainder
of this document are evaluated from the `T=1` geometry above. Set

```text
h = 2cosh(2u_*) = 3.448123321932621...,
q0 = 1/4,
X = [h+sqrt(h^2+4q0)]/(2q0) = 14.076651769832899...,
sigma0 = log X = 2.644517522012885...,
L0 = sigma0/(2pi) = 0.420888035721481...,
ell = -log(1-q0) = log(4/3).
```

For `sigma=2pi|s|>=sigma0`, each crossed denominator has the exact form

```text
d_ab = exp(sigma+i phi_ab)(1+e_ab),
|e_ab| <= E(sigma) = h exp(-sigma)+exp(-2sigma)
                   <= q0 exp[-(sigma-sigma0)] <= q0.
```

For positive s, choose the leading phases

```text
phi13 = theta_i-theta_k,     phi24 = -theta_j+theta_l,
phi14 = theta_i+theta_l-2pi, phi23 = -theta_j-theta_k+2pi.
```

Both pair sums equal `psi=theta_i-theta_j-theta_k+theta_l` as real
continued phases, not only modulo `2pi`. The individual-log identities
follow by continuation in this nonvanishing tail from their large-s
limits and the established argument sectors. Thus the leading phases
cancel in `LV=B-A`. Negative time gives the conjugate identities.

Since `|log(1+e)|<=(-log(1-q0)/q0)|e|`, define

```text
U_+ = d_+^2/(1-q0)^2 = 51.851474956033046...,
U_- = d_-^2/(1+q0)^2 = 0.190464523478653...,
rL = 4ell = 1.150728289807124...,
vL = rL X = 16.198401417310234... .
```

Then uniformly on the complete source support,

```text
U_- exp(-2sigma) <= |U|, |U/V| <= U_+ exp(-2sigma),
9/25 <= |V| <= 25/9,
|LV| <= vL exp(-sigma) <= rL < 2pi.
```

Here the first line asserts the lower and upper bounds separately for
each of `|U|` and `|U/V|`. For the crossed residues also set

```text
S_* = 2 max(|log d_-|,|log d_+|) = 3.373019235963965...,
B_A = S_*+2ell+a_* = 6.115028201864703...,
B_B = S_*+2ell+b_* = 6.871538108909893...,
z0 = U_+/X^2 = 0.261675088991220... < 1,
C_coth = (1+z0)/(1-z0) = 1.708834511986576... .
```

These give

```text
|LU| <= 2sigma+B_A,       |LV-LU| <= 2sigma+B_B,
Re LU, Re(LU-LV) <= log z0 < 0,
|coth(LU/2)|, |coth((LV-LU)/2)| <= C_coth.
```

The last inequality follows from
`|coth(L/2)| <= (1+exp(-|Re L|))/(1-exp(-|Re L|))` away from
`Re L=0`; the displayed `z0` keeps both crossed arguments away from
that line throughout this tail.

**Pointwise complete-tree tail, including explicit poles.** The three
fixed-inverse magnitude factors are exactly

```text
N^(a+b) DA^(-a) DB^(-b),
N^(D-b) DA^(-a) DB^(-(D-a-b)),
N^(D-a) DA^(-(D-a-b)) DB^(-b).
```

Every displayed denominator exponent is positive in the stated contour
range. Bounding `DA,DB >= (1-q0)^2 exp(2sigma)` therefore gives, at
`a=b=1/4`,

```text
|F1_fixed| <= K[A1 exp(-sigma)+A25 exp(-5sigma/2)],
A1 = U_+^(1/2),          A25 = 2 U_+^(5/4).
```

The factor 2 retains both transformed channels; no channel has been
discarded because its decay is faster.

For the direct pole the elementary partial fraction identity

```text
P(L) = 8D^2 L^2 sum_(n>=1) 1/(L^2+4pi^2 n^2)
```

gives, for `|L|<=rL`,

```text
|P(L)| <= C_P |L|^2,
C_P = D^2/[3(1-rL^2/(4pi^2))] = 0.776029391372245... .
```

This controls the removable zero without a division by `|L|`. The
three explicit residues consequently obey

```text
|P(LV)| <= A2 exp(-2sigma),                  A2 = C_P vL^2,

|exp[D(LU-LV)]P(LU)| + |exp[D LU]P(LV-LU)|
 <= (A30+A31 sigma)exp(-3sigma),

A30 = 2D^2 U_+^D [C_coth(B_A+B_B)+4],
A31 = 8D^2 U_+^D C_coth.
```

Combining the fixed inverse and these poles gives the promised complete
pointwise majorant:

```text
|F1| <= K[A1 e^(-sigma)+A25 e^(-5sigma/2)]
        + A2 e^(-2sigma)+(A30+A31 sigma)e^(-3sigma),
sigma >= sigma0.
```

| Coefficient | Evaluated exact expression | Checked upward decimal bound |
| --- | ---: | ---: |
| A1 | 7.200796827854057... | 7.200797 |
| A25 | 278.279611963553299... | 278.279613 |
| A2 | 203.620961727130836... | 203.620963 |
| A30 | 44006.929634012460... | 44006.930 |
| A31 | 11484.555312572154... | 11484.556 |

**Normalized modular tail and an explicit raw-measure alternative.** The
quantity being bounded remains exactly

```text
Q1_tail(T,L) = 1/(2Zbar_T^2) integral_(|s|>L) ds w(s)
               integral dnu_i dnu_j dnu_k dnu_l N^(-D) F1,
w(s) = pi/[2cosh^2(pi s)].
```

The positive bilocal measure
`dmu_ij=dnu_i dnu_j d12^(-D)/Zbar_T` has total mass one. Hence a uniform
pointwise bound on F1 also bounds
`|integral dnu^4 N^(-D)F1|/Zbar_T^2`. This uses the exact norm and all
four measures and both intrapair factors. It neither factorizes F1 nor
reduces its four-source integration to a Wick contraction.

For `Sigma=2pi L>=sigma0`, define the explicit functional

```text
J_Sigma(c1,c25,c2,c30,c31)
 = K[(c1/2)e^(-2Sigma)+(2c25/7)e^(-7Sigma/2)]
   +(c2/3)e^(-3Sigma)
   +[c30/4+c31/16+(c31/4)Sigma]e^(-4Sigma).
```

The bound `w(s)<=2pi exp(-2pi|s|)` and `ds=d sigma/(2pi)` give

```text
|Q1_tail(T,L)| <= J_Sigma(A1,A25,A2,A30,A31).
```

There is no extra factor of two: the two modular half-lines cancel the
`1/2` in the definition of Q1. Conjugacy of F1 is not needed for this
absolute tail bound. A directly usable, outward-checked inequality is

```text
|Q1_tail(T,L)|
 <= K[3.600399 e^(-2Sigma)+79.508461 e^(-7Sigma/2)]
    +67.873655 e^(-3Sigma)
    +(11719.518+2871.139 Sigma)e^(-4Sigma),

T>=1,  L>=L0;  L>=0.420889 is a sufficient rounded threshold.
```

Evaluating the exact coefficient formulas and then rounding upward gives:

| L | Upper bound for absolute omitted Q1_tree |
| --- | --- |
| 1 | `1.257820e-5 K + 8.03943e-7` |
| 2 | `4.378646e-11 K + 2.88570e-15` |
| 3 | `1.526984e-16 K + 1.874691e-23` |

These entries leave K symbolic and do not imply that its value is small.
The leading tail is `exp(-4pi L)`, now with an explicit coefficient.

For a budget that explicitly keeps the one-leg mass upper bound, first
bound the complete prefactored function `N^(-D)F1`. Its coefficients in
the same five-term template are

```text
R1  = d_-^(-2)(1-q0)^(-1),
R25 = 2 d_-^(-1/2)(1-q0)^(-5/2),
R2  = d_-^(-3) A2,
R30 = 2D^2(1-q0)^(-3)[C_coth(B_A+B_B)+4],
R31 = 8D^2(1-q0)^(-3) C_coth.
```

Their evaluated values are respectively
`4.480274424591067...`, `5.558636912515447...`,
`1254.213016265384...`, `279.380188843241...`, and
`72.91027251142725...`. In the last two coefficients the intrapair
factor cancels the numerator of the crossed prefactors exactly, since
`N^(-D)|U/V|^D=DB^(-D)` and `N^(-D)|U|^D=DA^(-D)`.
The alternative full source estimate is therefore

```text
|Q1_tail(T,L)| <= (M_T^4/Zbar_T^2) J_Sigma(R1,R25,R2,R30,R31).
```

Take the smaller of this and the normalized-bilocal bound if useful.
`M_T` is the explicit source-mass bound above and `Zbar_T` is the exact
fixed-D norm, not a pointwise bilocal surrogate. The numerical R values
are display values; their defining formulas own this inequality.

**No hidden compact-domain supremum.** To make the remaining interval
explicit too, let `|sigma|<=sigma0` and set

```text
g = g_B,
H = h+X+X^(-1) = 17.595814712291124...,
Wc = (d_+/g)^2 = 12912.982961519288...,
Rc = 2log(H/g)+2pi-eta_* = 16.918090975092801...,
C_eta = D^2/[3(1-(1-eta_*/(2pi))^2)] = 2.181552598688240... .
```

All six denominator moduli are in `[g,H]`; the previously proved phase
bounds imply `|LU|,|LV|,|LU-LV|<=Rc`. For any real x and
`|y|<=2pi-eta_*`,

```text
|(x+i y)^2+4pi^2 n^2| >= 4pi^2 n^2-y^2
 >= 4pi^2 n^2[1-(1-eta_*/(2pi))^2].
```

The same residue partial fractions thus give
`|P(x+i y)|<=C_eta |x+i y|^2` on the entire strip. Bounding the fixed
channels with their positive denominator exponents gives the finite,
fully explicit compact bound

```text
|F1| <= K[Wc^(1/2)+2Wc^(5/4)]
        +C_eta Rc^2[1+2Wc^D],       |sigma|<=sigma0.
```

The coefficients here evaluate to approximately `2.75418077e5` times K
and `1.83247649e9` for the poles. They are deliberately loose compact
bounds, not proposed quadrature errors. Together with the source bounds
and the endpoint bound, they close absolute integrability without an
unspecified compact maximum.

**Verification scope and remaining obstruction.** In-memory Python
checks used `python -B`, SymPy exact algebra, and mpmath 1.2.1. SymPy
returned zero for both the disk-identity residual after clearing its
denominator and `|C|^2-rho^2-1`. Elementary constants were evaluated at
70 decimal digits; a separate `mpmath.iv` evaluation at 60 decimal digits
checked 24 outward inequalities: the phase gap, mass, intrapair endpoints,
tail threshold, two algebraic branch choices, `z0<1`, all five pointwise
tail coefficients, all five integrated coefficients, and both entries of
each of the three cutoff bounds. For example it enclosed

```text
eta_* in [1.1933857581400432467247111569556089224863215484512509885384086759,
          1.1933857581400432467247111569556089224863215484512509885384136543],
L0    in [0.42088803572148072244413507349895150062209145501470616033397681009,
          0.42088803572148072244413507349895150062209145501470616033397704345].
```

The explicitly labeled upward bounds are interval-checked; other decimal
tables illustrate the exact defining formulas. These checks certify only
the elementary calculations within the stated interval-arithmetic
implementation. They do not validate a numerical Mellin inverse, a
spectral truncation, source quadrature, or entropy coefficient. No F1
value, source integral, large quadrature, or external contact occurred.
Only this document was written; no frozen artifact was edited.

There is no remaining geometric obstruction to this modular-tail bound.
The smallest next budget test is to substitute the parent's validated
`K(1/4,1/4,eta_*)` into the displayed one-dimensional cutoff inequality
and test a chosen tail tolerance; no new F1 run is needed for that test.
A bounded four-leg source integration or compression still needs its
own deterministic error criterion. This review supplies neither that
criterion nor the parent's separate frequency/mesh/pole budgets.

Finally, the controlled object is the existing **boundary perturbative
tree benchmark**. Domination of its isolated tree coefficient does not
establish a finite-G normalized difference quotient, identify a bulk
regional algebra, or compute independent bulk entropy, gravitational
volume, or surface contributions. Those distinctions remain unchanged.

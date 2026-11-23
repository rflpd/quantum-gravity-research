# Independent stress-block completion review

Date: 2026-10-01. Analytic sidecar only; no implementation or numerical
fitting. External dimension is fixed at D=3/2, with the normalization of
the [finite-scalar argument](holographic_scalar_finite_argument_20261001.md).
The formulas below retain D symbolically where this clarifies factors.

The proposed diagonal coefficients and monodromy are correct for the
specified orbit and continuously transported branches. The orbit fails
Euclidean single-valuedness at generic off-diagonal basepoints. Its
agreement with two stipulated formal coefficients does not identify it
with the entire VMFT function or determine a unique completion.

## 1. Definition and Euclidean u-channel boundary values

Use b as an independent variable for analytic continuation, and restrict
to b=conj(z) along the Euclidean path. Define

```text
U=zb, V=(1-z)(1-b), Q=(U/V)^D,
k(w)=w^2 2F1(2,2;4;w)=6[(1-2/w)Log(1-w)-2],
T(z,b)=(D^2/3)[k(z)+k(b)],
S=T(z,b)+Q T(1-z,1-b)+U^D T(1/(1-z),1/(1-b)).
```

The elementary identity for k follows, initially for |w|<1, by evaluating
the Euler integral `6w^2 integral_0^1 t(1-t)/(1-wt)^2 dt`. Analytic
continuation then uses the same transported logarithm on both sides.
In particular `k(w)=w^2+w^3+O(w^4)` on the sheet regular at w=0.

For z=x+i0, b=x-i0, with 0<x<1, the map w=1/(1-z) sends the upper
boundary to w>1+i0. Consequently **1-w lies below the negative real
axis**, and the two u-channel logarithms are

```text
L_u(z)=Log(-z/(1-z))=log(x/(1-x))-i*pi,
L_u(b)=Log(-b/(1-b))=log(x/(1-x))+i*pi.
```

Thus assigning +i*pi to the upper z boundary would reverse the correct
initial sign. Taking both chiral logarithms on the same boundary would
give an unphysical imaginary diagonal term. The Euclidean diagonal is a
limit of conjugate points; it is not the evaluation of both functions on
one side of their cut. Reversing the approach swaps the signs and gives
the same diagonal value.

Since `1-2/w=2z-1` for this map, the exact diagonal formulas are

```text
T(x,x)=4D^2[(1-2/x)log(1-x)-2],
S_t(x,x)=4D^2 (x/(1-x))^(2D)
                  [-(1+x)/(1-x) log x-2],
S_u(x,x)=4D^2 x^(2D)
                  [(2x-1)log(x/(1-x))-2].
```

The imaginary terms cancel because the two rational coefficients coincide
on the diagonal. Off the diagonal those coefficients differ; one cannot
replace the two logarithms by a single real logarithm before continuation.

## 2. Lowest scalar data without fitting

The exact preceding expressions and `log(1-x)=-x+O(x^2)` give, separately
for each crossed block,

```text
S_t(x,x)=x^(2D)[-4D^2 log x-8D^2]
                         +O(x^(2D+1)|log x|),
S_u(x,x)=x^(2D)[-4D^2 log x-8D^2]
                         +O(x^(2D+1)|log x|).
```

These are ordinary endpoint expansions with controlled remainders, not
inferences from finite-x values. With the local convention

```text
F1(x,x)-T(x,x)=x^3[2K log x+a1]+o(x^3),
```

the orbit gives

```text
K_blocks=-4D^2=-9,
a_blocks=-16D^2=-36                       (D=3/2).
```

Each crossed block has K=-2D^2 and a=-8D^2. The direct block contributes
no scalar coefficient after its subtraction. In particular its expansion
is `(3/2)(x^2+x^3)+O(x^4)`: subtracting only the quadratic stress term
would incorrectly add 3/2 to the finite scalar datum. The summed remainder
after subtracting the exact direct block is O(x^4|log x|)=o(x^3).
The two extracted numbers match the stipulated formal two-chirality
target, subject to its existing interpretation; this is only two-data
agreement.

## 3. Loop, powers, and logarithmic winding

Take a closed z path avoiding 0 and 1 with winding numbers
`n_1(z)=+1, n_0(z)=0`, and b(t)=conj(z(t)). Its b windings are -1 and
0 respectively. A simple explicit choice is

```text
z(t)=1+r exp(i(theta_0+t)), b(t)=conj(z(t)),
0<r<1, 0<=t<=2*pi.
```

Choose a real angle theta_0 giving a nonreal basepoint, for example pi/2,
so z!=b there. Cuts crossed along the loop are bookkeeping cuts;
continue the existing branches across them rather than reselecting
principal values.

Throughout this Euclidean loop,

```text
U(t)=|z(t)|^2>0, V(t)=|1-z(t)|^2>0.
```

Their logarithms are continuous and have zero net increment. Hence both
`U^D` and `Q=exp(D(Log U-Log V))` return unchanged, also at noninteger
D=3/2. Equivalently, using chiral logarithms, the z and b increments in
`Log(1-z)+Log(1-b)` cancel. Individually the two factors
`(1-z)^(-D)` and `(1-b)^(-D)` acquire opposite phases; their product
has phase one. There is no omitted t-prefactor monodromy on this path.

The logarithmic increments can be obtained directly from winding numbers
or from integrating their logarithmic derivatives:

| Logarithm | z increment | b increment |
| --- | --- | --- |
| Log(1-z), Log(1-b) | +2*pi*i | -2*pi*i |
| Log z, Log b | 0 | 0 |
| Log(-z/(1-z)), Log(-b/(1-b)) | -2*pi*i | +2*pi*i |

For the last row, `d Log(-z/(1-z))=dz/z+dz/(1-z)`, whose contour
integral is `2*pi*i*(n_0-n_1)=-2*pi*i`. Multiplication by -1 does
not reverse a winding orientation. The initial +/-i*pi boundary
constants in section 1 also do not alter this increment.

The assumption of no winding around 0 is needed for the zero t-block
increment and the particular final formula. With a Euclidean loop also
winding around 0 the powers still have zero net increment, but Log z
and the u logarithm have different increments. A path with b held fixed
is a different, non-Euclidean continuation: at D=3/2 Q can change sign,
and the calculation below does not apply to that path.

## 4. Independent monodromy calculation

Let delta mean the final analytically continued value minus the initial
value at the same basepoint. Writing every block through its logarithm,
and using the invariant prefactors, gives

```text
delta S_s
 =4*pi*i*D^2[(1-2/z)-(1-2/b)]
 =8*pi*i*D^2 (z-b)/U,

delta S_t=0,

delta S_u
 =4*pi*i*D^2 U^D[-(2z-1)+(2b-1)]
 =-8*pi*i*D^2 U^D (z-b).
```

Therefore the claimed expression is exact:

```text
delta S=8*pi*i*D^2 (z-b)*(1/U-U^D).
```

Reversing the loop orientation reverses this sign. Adding fixed integer
branch shifts to the starting logarithms does not remove the increment.

At D=3/2 and b=conj(z), this is a real change,
`-36*pi*Im(z)*(U^(-1)-U^(3/2))`. A concrete nonzero witness is
`theta_0=pi/2`, so z=1+i*r and U=1+r^2:

```text
delta S=36*pi*r*[(1+r^2)^(3/2)-1/(1+r^2)]>0,
0<r<1.
```

The result vanishes at a diagonal basepoint z=b, and also at U=1. Thus
a loop evaluated only at its diagonal endpoint would miss the obstruction.
Single-valuedness must hold at every nonsingular basepoint; the explicit
off-diagonal example suffices to disprove it for S. The change of the
local germ is also nonzero near a diagonal point even where its value
happens to vanish.

Resetting to principal logarithms at each point can make endpoint values
agree by definition, but does not supply a smooth Euclidean correlator.
For example, locally near z=x+i*y with 0<x<1, the principal u logarithm
is `Log z-Log(1-z)-i*pi*sgn(y)`, and its conjugate has the opposite
constant. Their contribution to S_u includes
`8*pi*D^2 U^D |y|`. The remaining local terms are smooth across y=0;
the direct and t blocks cannot cancel this cusp. Transporting branches
instead removes this artificial resetting and exposes the monodromy.

## 5. Comparison with the established full Mellin data

The following full-exchange inputs come from the prior
[direct review](holographic_scalar_finite_direct_review_20261001.md),
[crossed review](holographic_scalar_finite_number_review_20261001.md),
and [results](holographic_scalar_finite_results_20261001.md). Their Mellin
derivations are not duplicated here:

```text
K_pair=0, a_pair=-3/8,
K_cross=-9/4, a_cross=9/4-18log2+72L/pi,
K_EFT=-9/2,
a_EFT=33/8-36log2+144L/pi.
```

Here L is the convergent Barnes integral, equivalently the positive-real
integral representation, defined in those reviews. Relative to the
specified block orbit, the direct remainder has (deltaK,deltaa)=(0,-3/8),
and each crossed remainder has

```text
deltaK_cross=+9/4,
deltaa_cross=81/4-18log2+72L/pi.
```

Adding the three differences gives the lowest diagonal data of
`R=F1_full-S`:

```text
deltaK=+9/2,
deltaa1=a_EFT+36=321/8-36log2+144L/pi
                    approximately 21.1717015.
```

The decimal is a diagnostic from the prior quadrature. The prior
rational certificate instead implies the outward enclosure
`21.1715536156 <= deltaa1 <= 21.1717396610`. Neither the decimal nor
the analytic comparison requires adopting the unproved suggestion
`L=pi/24`.

With the existing contact slope c=5-8log2, the contact-invariant
difference remains

```text
deltaI=deltaa1-c*deltaK=141/8+144L/pi,
23.6248521157 <= deltaI <= 23.6250381612.
```

The earlier analytic bound `505/24 < deltaI < 1383/56` already excludes
zero. Subtracting the block orbit reexpresses the same formal two-data
comparison; it does not eliminate the contact-invariant gap or establish
a new independent measurement of it.

## 6. What follows and what remains open

The explicit S cannot by itself be a physical single-valued Euclidean
four-point correlator. For the complete physical exchange correlator,
Euclidean single-valuedness is expected from its interpretation. This
review does not prove it globally for the full E representation, and
does not claim that finite-z numerical tests already proved it.

If F1_full is single-valued, its remainder relative to S must obey
`delta R=-delta S`. That is a necessary continuation constraint. It
does not uniquely fix R: arbitrary appropriate single-valued additions
leave this constraint unchanged, and two diagonal coefficients leave
further functional freedom. In particular, adding a single-valued
contact diagram to S alone cannot cancel its monodromy.

The established Mellin calculation supplies one specified comparison,
with the lowest data above. Identifying the complete VMFT object, its
operator interpretation, or a unique missing set of terms needs separate
information. Nothing here proves a publication error, a novelty claim,
or an equivalence between the full VMFT function and this orbit.

## 7. Addendum: positive-quadrant Mellin proof of zero monodromy

The stronger proposed argument is valid within the adopted fixed Mellin
representation. This addendum supersedes section 6's statement that
single-valuedness of the represented full exchange is only expected, and
removes the conditional from `delta R=-delta S` in this setting. It does
not change the qualifications about identifying VMFT or a physical UV
completion.

### Fixed contour and an integrable majorant

Use exactly the complete inverse from the
[Mellin argument](holographic_mellin_inverse_argument_20261001.md) and
[contour review](holographic_mellin_inverse_review_20261001.md), including
its explicit pole term and regular Mellin constant:

```text
E(U,V)=P(V)+ integral d alpha d beta/(2*pi*i)^2
 U^(alpha+beta) V^(-beta)
 Gamma(alpha)^2 Gamma(beta)^2 Gamma(D-alpha-beta)^2
 [B_D alpha beta S_D(2(alpha+beta))-C_0],

D=3/2, alpha=1/4+i*y, beta=1/4+i*w, y,w real,
B_D=8D^2/Gamma(D)^2=72/pi,
C_0=2D^2 Gamma(2D-1)/Gamma(D)^4=72/pi^2,
S_D(2q)=(1/2) sum_(m>=0) w_m/(q-m),
w_m=(1-D)_m^2/[m!(m+1)!],
P(V)=2D^2[log(V)coth(log(V)/2)-2].
```

Here q=alpha+beta has real part 1/2. No exchange pole lies on the
contour, and for every m and both frequencies,

```text
|q-m|>=|1/2-m|>=1/2,
|S_D(2q)| <= sum_m w_m = 32/(9*pi).
```

The weights are nonnegative and summable (indeed w_m=O(m^(-4))). The
factor 1/2 in S precisely cancels the coarse inverse-distance bound 2.
This estimate remains valid along y+w=0, where exponential decay of
the third Gamma factor alone would be insufficient.

The real parts of the three Gamma arguments are 1/4, 1/4, and 1.
Uniform bounds on vertical lines, including bounded frequencies, give

```text
|Gamma(alpha)^2 Gamma(beta)^2 Gamma(D-alpha-beta)^2|
 <= C (1+|y|)^(-1/2) (1+|w|)^(-1/2) (1+|y+w|)
        exp[-pi(|y|+|w|+|y+w|)].
```

Since the Mellin bracket is bounded by a polynomial of degree two in
|y|+|w|, the full frequency weight is bounded by

```text
C (1+|y|+|w|)^3 exp[-pi(|y|+|w|+|y+w|)].
```

This is integrable on R^2; dropping |y+w| from the exponent still gives
an integrable polynomial times exp[-pi(|y|+|w|)]. For positive U,V,

```text
|U^(alpha+beta) V^(-beta)|=U^(1/2) V^(-1/4).
```

It follows that the inverse is absolutely convergent at every positive
U,V and locally uniformly there. No upper bound such as U<1 or V<1
is required. The constants can depend on a compact positive set; there
is no assertion of a uniform bound on the entire unbounded quadrant
or at its boundary.

### All derivatives and the removable pole term

For any nonnegative integers j,k, differentiation of the power kernel
gives exactly

```text
partial_U^j partial_V^k [U^q V^(-beta)]
 = U^(q-j) V^(-beta-k)
   product_(h=0,...,j-1)(q-h)
   product_(h=0,...,k-1)(-beta-h).
```

Empty products equal one. On a compact subset of the positive quadrant,
the inverse powers of U and V are bounded, and the products add at most
j+k powers of the frequencies. The preceding majorant with degree
3+j+k is still integrable. Dominated differentiation therefore proves
that the inverse is C-infinity in U,V, with every derivative continuous.
This uses a bound for each finite derivative order, not a claim of one
majorant controlling all orders simultaneously.

For the explicit term, put t=log V. The apparent singularity at V=1
is removable analytically:

```text
t*coth(t/2)-2=t^2/6-t^4/360+O(t^6),
P(1)=0.
```

There are no other singularities for real t. Thus the complete E,
including P, is globally C-infinity on (0,infinity)^2. Conjugating the
frequency integrand corresponds to (y,w)->(-y,-w), so its absolutely
convergent integral is real for positive U,V as well.

### Local analytic continuation and branch check

Smoothness and an explicit global definition already ensure identical
endpoint evaluations. To identify this with the analytically transported
germ used for delta S, one can prove slightly more without claiming
arbitrary complex continuation. Write locally

```text
ell_U=Log U, ell_V=Log V,
U^q V^(-beta)=exp(q*ell_U-beta*ell_V).
```

In the logarithmic tube `|Im ell_U|<pi/2, |Im ell_V|<pi/2`, the extra
frequency growth is bounded by

```text
exp[|y+w| |Im ell_U|+|w| |Im ell_V|].
```

On compact subsets of this tube the Gamma exponential still dominates
this growth, with an integrable majorant for all finite derivatives.
The integral is consequently holomorphic there. The pole term is also
holomorphic there: ell_V*coth(ell_V/2) has a removable singularity at
zero and its other poles are at nonzero multiples of 2*pi*i, outside
the tube. In particular E is real analytic on the positive quadrant,
and these local holomorphic germs agree on overlaps because the same
fixed integral defines them.

No hypergeometric function of U or V appears in the fixed integral.
The spectral sum has fixed Mellin arguments and the uniform bound above.
Even the earlier hypergeometric residue poses no positive-V obstruction:
its argument is 1-V<1, and its Euler denominator is
`1-(1-V)t=(1-t)+V*t>0` for 0<=t<=1 and V>0. For V>1 the hypergeometric
Taylor series may fail to converge; its Euler integral and the fixed
Mellin representation remain valid. Introducing separate residue-series
representations can require continuation prescriptions, but it does not
restrict this absolutely convergent fixed inverse. The existing contour
review already permits all fixed positive U,V and locally uniform H->1
limits on their compact subsets.

### Three pairings and the Euclidean loop

The three positive-quadrant maps and their prefactors are smooth, real
analytic, and globally defined:

```text
F(U,V)=E(U,V)+(U/V)^D E(V,U)+U^D E(1/U,V/U),
U^D=exp(D log U), (U/V)^D=exp(D(log U-log V)).
```

They map compact positive sets into compact positive sets. Thus the full
F has the same smoothness and local analyticity. It is a single globally
defined function on the positive quadrant; no channel is continued onto
a different sheet when its arguments pass through one.

Any continuous closed Euclidean loop z(t) avoiding 0 and 1, with
b(t)=conj(z(t)), has compact image
`(U(t),V(t))=(|z(t)|^2,|1-z(t)|^2)` bounded away from both axes.
The globally defined F and its compatible local analytic germs therefore
return exactly to the starting value. Within this representation,

```text
delta F=0,
delta R=-delta S=-8*pi*i*D^2*(z-b)*(1/U-U^D),
R=F-S,
```

for the loop of sections 3-4, with the S branches transported as stated
there. Crossed arguments can become large, but remain in compact positive
ranges for each fixed loop. No full-loop numerical quadrature is needed
for this conclusion. Evaluating the same U,V at both endpoints would be
tautological and would not independently test analytic continuation.
A finite off-diagonal positive-U,V computation can check the implementation
or compare full and block values; it is not the proof of zero monodromy.

The result is a theorem about the adopted complete Mellin representation
at this perturbative order. It does not extend the domain to arbitrary
complex loops, assert uniform control as U or V tends to zero, certify
quadrature errors, prove a physical UV completion, or determine R uniquely.

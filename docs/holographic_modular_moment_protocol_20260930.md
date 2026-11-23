# Physical modular fourth moment and remainder envelope

September30,2026. Frozen before calculation. SAME Delta3/2 scalar,
reflecting quantization, local-quench state and orderG^0. This batch moves
from arbitrary two-mode tests to the physical continuum spectral kernel.
It does not assume a continuum relative-entropy convergence theorem.

## Finite matrix comparison

With the previous notation delta=rho-sigma, set

```text
W3=sigma^(-1/3) delta sigma^(-1/3),
A=sigma^(-1/2) delta sigma^(-1/2),
W4=sigma^(1/8) A sigma^(1/8), K4=Tr W4^4.
```

The prior resolvent quantity satisfies M3<=Tr|W3|^3/2. Proof: put
C_s=sigma^(1/3)(sigma+sI)^(-1/2), so B_s=C_s W3 C_s.
Schatten Holder with the polar decomposition of Hermitian W3 gives
Tr|C_s W3 C_s|^3<=Tr(C_s |W3| C_s)^3. The positive
Araki-Lieb-Thirring inequality with power3 then bounds this by
Tr(C_s^6 |W3|^3). Integrating C_s^6=sigma^2/(sigma+sI)^3 gives I/2.
The standard ALT statement is Theorem1 of
[Audenaert math/0701129v2](https://arxiv.org/pdf/math/0701129v2), not a
new inequality discovered here.

Also W3=sigma^(1/24) W4 sigma^(1/24). Holder with exponents24,4,24
and Tr sigma=1 implies ||W3||_3<=||W4||_4. Consequently the finite-state
bound becomes

```text
|D-D2| <= M3 <= (1/2) K4^(3/4).
```

This uses the general a=1 bound, not the small two-mode excitation norm.
No assumption of small relative-operator norm is reintroduced.

## Physical contractions

Use s_plus,s_minus,b,v and amplitude a=(sin(s_plus)sin(s_minus))^(d/2)
from the frozen moving protocol, d=3/2. Remove phases by its validated
thermal-mode unitary. With q=exp(-2pi w), L=b w+v k, and F from the source,

```text
Y=sigma^(-1/2) X sigma^(1/2)
 =integral dmu g(w,k)[exp(L)b^dagger+exp(-L)b],
g=a F(1-q)/sqrt(q), dmu=dw dk/(2pi)^2,
A=Y Y^dagger-1.
```

The last equality uses EXACT normalization, not a fixed-frequency
small-radius expansion. At a spectral cutoff the centered expression is
Y Y^dagger-<Y Y^dagger>; an independently traced complement supplies the
remaining state normalization. This formal cutoff relation does not by
itself construct a compatible net of continuum state restrictions.

Since K4=Tr(sigma^(1/4) A)^4, represent its four A blocks by modular
positions u=(3,2,1,0)/4 after moving sigma to the left. Each block consists
of Y (type eta=+1) followed by Y^dagger (eta=-1), with their internal
thermal contraction subtracted. Wick's rule therefore keeps precisely the
pairings of eight slots with no pair within a block:60 pairings.

For ordered distinct blocks separated by tau=(j-i)/4, and eta1,eta2,
define e=eta2-eta1. Their physical two-point contraction is

```text
C(tau,e)=a^2/[sin(pi tau-e s_plus/2)sin(pi tau-e s_minus/2)]^d.
```

Derivation: g^2/(1-q)=a^2 2^(2d-1) exp(pi w) f_d(w,k). The contraction
over w>0 is proportional to f_d times
exp([pi(1-2tau)+e b]w+e v k) plus its inverse. Extend to the full w,k
plane, set p=(w+k)/2,qvar=(w-k)/2 (Jacobian2), and factor the two gamma
integrals. The Fourier-Laplace identity

```text
integral_R |Gamma(d/2+i p)|^2 exp(lambda p) dp
 =2pi Gamma(d)/[2cos(lambda/2)]^d, |lambda|<pi
```

gives C including its normalization. Internal tau0,e=-2 gives C=1,
independently checking normalization. Cross contractions require
0<pi tau-e s_plus/minus/2<pi. All occur in that domain if
max(s_plus,s_minus)<pi/4. Do not analytically continue beyond this strip.

Thus the continuum MODULAR MOMENT integral is explicitly

```text
K4=a^8 S4(s_plus,s_minus),
S4=sum_(60 admissible pairings) product_(four pairs) C(tau,e)/a^2.
```

This expression retains high-frequency normalization through exact
centering. It is not a discretization with arbitrary spectral amplitudes.
Finite cross integrals do not alone define all unbounded products in a
typeIII algebra; keep that operator-domain issue explicit.

## Uniform radius envelope

Fix alpha=1,Rmax=.08 and D_plus/minus=(center+/-time)^2+1.
Let sstar=max(s_plus(Rmax),s_minus(Rmax))<pi/4. For0<R<=Rmax,
every normalized cross contraction is at most
sin(pi/4-sstar)^(-2d), while
sin(s_plus)sin(s_minus)<=4R^2/[(D_plus-Rmax^2)(D_minus-Rmax^2)].
Monotonicity of s_plus/minus follows by differentiating their atan forms.
It follows algebraically that

```text
(1/2)K4^(3/4) <= C_uniform(time,center) R^9,
C_uniform=(1/2)60^(3/4)
 *[4/((D_plus-Rmax^2)(D_minus-Rmax^2))]^(9/2)
 *sin(pi/4-sstar)^(-9).
```

This bounds the explicitly calculated modular moment expression. Calling
it a bound on FULL CONTINUUM D still needs a valid transfer of the
finite-matrix entropy inequality and identification of the continuum D2.
No novelty, empirical confirmation or final theory is claimed.

## Fixed independent checks

1. Enumerate all105 pairings and reject internal pairs; verify60 remain.
   Evaluate the zero-angle S4 limit independently by cycle topology:
   double-pair contribution516, four-cycle contribution1280, total1796.
2. Check all9 contractions (tau=.25,.5,.75 and e=-2,0,2) at t=.5,c=.7,R=.08
   against direct positive-frequency physical spectral quadrature. Grids
   (192,384,wmax40,kmax60) and(256,512,wmax48,kmax72); errors<1e-7.
   Check normalization tau0,e=-2 analytically and reject invalid strip.
3. Check K4 Wick algebra against direct thermal matrix traces using the
   old two-mode frequencies(.7,1.1),F(.3,.2),momenta(.3,-.4),t=.5,c=.7,R=.08,
   occupation8,12. These remain algebra controls, not field quadrature.
   Relative agreement and refinement<1e-6. Independently compare finite
   M3<=Tr|W3|^3/2<=K4^(3/4)/2.
4. Evaluate the physical K4 envelope at the three old geometries and
   radii.08,.04,.02. Check analytic uniform envelope. Report its ratio
   to existing D2 only as a CONDITIONAL entropy-error diagnostic.

Next: qualify the state/algebra domain and continuum transfer using
noncommutative Lp theory and compatible state restrictions. A finite
collection of spectral cutoffs is not that theorem.

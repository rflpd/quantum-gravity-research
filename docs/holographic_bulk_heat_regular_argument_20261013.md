# A finite-regulator regular representative

Scope: linearized Einstein equation on the finite-wall domain
M=[zeta,infinity) x R^2, zeta>0, with ell>0 fixed, the declared canonical
heat-source stress and fixed induced metric. This constructs an ordinary
tensor H1 representative. It does not identify the full quantum boundary
functional, prove regulator-uniform bounds, establish uniqueness, or
complete the physical state/modular/QES/entropy reconstruction.

## Actual-source estimates

Write the scalar leg as

    k(z,x)=sqrt(2pi*z)*(P_s*H_ell)(x), s=z-zeta,
    P_s(x)=s/[2pi*(s^2+|x|^2)^(3/2)].

H_ell is a normalized Gaussian of variance ell^2. The actual stress is
T(z)=J*tau(z), with tau the quadratic canonical minimal stress built from
this leg and its derivatives; J is the smooth compact actual preparation,
including both reflected supports. Hence ||T||_2 <= ||J||_1 ||tau||_2.
This is not the square of an integrated coherent field.

For z>=2zeta+1, s is comparable with z. The exact scaling
P_s=s^-2 P_1(x/s), its differentiated versions, and Young's convolution
inequality give

    ||k||_4=O(z^-1),
    ||partial_z k||_4+||grad_x k||_4+||k/z||_4=O(z^-2).

One further tangential derivative adds a factor O(z^-1). Applying Holder
to the quadratic stress yields, for the actual source,

    ||S(z)||_2=O(z^-4), ||grad_x S(z)||_2=O(z^-5),
    S_ij=16pi*(delta_ij tr_tangent T-T_ij).

Near the finite wall, all needed plane Sobolev norms are finite uniformly
on compact radial intervals. Indeed the Fourier multipliers for the
smoothed legs and their derivatives are polynomials in momentum and |k|
times exp[-s|k|-ell^2*k^2/2]. They are uniformly L1 and L2 for s>=0 in a
compact interval. Fourier inversion and Plancherel give L-infinity and
L2 control, hence L4 control by interpolation. Since z>=zeta>0, the
additional z prefactors are bounded. Products and convolution with J
preserve the necessary finite norms. These constants can diverge as ell
or zeta vanish; no uniform regulator-removal claim is made.

This establishes bounds for the smooth state-difference interior stress.
It does not erase independent radial coincidence or wall-local contacts
from the complete quantum source/reference functional.

## Decaying radial solution

Define

    R(z,x)=1/2 integral_z^infinity (t-z^2/t) S(t,x)dt.

Direct differentiation gives R'=-z integral_z^infinity S(t)/t dt and
R''-R'/z=S. By Minkowski and the estimates above,

    ||R||_2+||z R'||_2=O(z^-2), ||grad_x R||_2=O(z^-3).

The radial tensor h_R,ij=z^-2 R_ij, h_R,za=0 therefore has finite AdS
tensor H1 norm: its deep contribution is bounded by a constant times

    integral z^-3 [||R||_2^2+||zR'||_2^2+||z grad_x R||_2^2] dz
      = integral O(z^-7) dz.

Connection terms in covariant derivatives contribute additional algebraic
R terms, already included in this bound. Finite-wall plane Sobolev norms
control the remaining finite radial interval. Pointwise smoothness alone
would not have been sufficient.

The full bulk equation follows from the previously derived exact
decomposition h_original=h_R+Lie_xi g. The original radial metric obeys
both wall constraints and the tangential equation with conserved stress;
constraint propagation establishes its full open-bulk equation. The
Fourier decomposition holds as a distribution on the plane in the
declared decaying class, with no added delta-supported polynomial modes
at P=0. Gauge covariance gives E(Lie_xi g)=0 locally. Consequently
E(h_R)=8pi T, without claiming that xi is a globally proper gauge vector.
The radial remainder alone generally has nonzero induced wall metric.

## Restore the original wall data with the full Lie derivative

The outer vector has xi^z=z*sigma and
xi^i=epsilon_i-z^2 partial_i sigma/2. Its Fourier coefficients are
Gaussian-decaying up to powers at large momentum. At small momentum,
sigma is bounded and C0_LL+2sigma=O(|P|), so epsilon_i is bounded,
although direction-dependent at P=0. Multiplying by actual Jhat preserves
these properties. Plancherel then gives sigma,epsilon in every unweighted
plane H^s. The value at the single point P=0 does not affect these norms.
This is not a Schwartz, weighted-moment or smooth compactification claim.

Choose smooth chi(z)=1 on a wall collar and chi(z)=0 beyond a finite
radial interval. Set

    h_regular = h_R + Lie_(chi*xi) g.

Keep the FULL Lie derivative, not chi times only its tangential part:

    Lie_(chi*xi) g = chi Lie_xi g
                    +dchi tensor xi_flat+xi_flat tensor dchi,
    z^2 (Lie_(chi*xi)g)_zz=2z chi' sigma,
    z^2 (Lie_(chi*xi)g)_zi=chi'*(epsilon_i-z^2 partial_i sigma/2).

The new metric equals the original radial metric throughout the wall
collar, so it preserves the induced metric and every normal jet there.
It equals h_R deep in the bulk. In the transition interval, the plane
Sobolev estimates and bounded radial weights make the full Lie tensor H1;
sigma in H3 and epsilon in H2 suffice. Gauge covariance proves that it
solves the same smooth interior Einstein equation. Dropping its normal
components instead violates the constraint even for constant sigma.

Thus the specified finite-regulator smooth canonical source admits a
globally tensor-H1 linearized solution with these Dirichlet data. This is
a constructive existence statement, not a claim of equivalence through
a globally proper transformation of the original growing radial metric.
No exponentiation or completeness of that unbounded vector is required
for the linear construction. h_regular is not asserted to be TT, so the
earlier complete-H3 TT uniqueness theorem cannot simply be applied here.

## Actual-source asymptotic test

For x=z*w with bounded w and fixed regulators, expansion of the smoothed
Poisson legs and the compact source gives

    z^3 R(z,z*w)/Jtotal -> Q(w),
    Q(w)=1/2 integral_0^1 (v^2-v^4) S_unit(1,v*w)dv.

Gaussian moments and compact source moments bound the expansion uniformly
for w in compact sets; the denominator stays bounded after radial scaling.
At w=0, S_unit=6sqrt(2)*I and Q=2sqrt(2)*I/5. The code tests the actual
source directly with independent source, heat and radial refinements,
not a finite sample of Fourier modes. These ray tests support the formula;
the separate norm argument, not those samples, supplies the H1 claim.

## What this does not settle

Wall momentum is preserved because the construction agrees in a collar,
but charges at other ends require their own falloff/weighted analysis.
Ordinary H1 is weaker than a smooth conformal extension. A distributional
wall equation or variational principle additionally needs the chosen
normal-contact and source/reference boundary terms. Global physical
state selection and uniqueness remain open. Most importantly, the H1
constants need not survive regulator removal: the physically relevant
common weak limit must still match the scalar normal-jet contacts and
the full entropy state dictionary without adding fitted counterterms.

## Independent review

Reviewer Kepler checked the tensor H1 bound including connection terms,
the cutoff normal components, and the plane Sobolev argument despite the
direction-dependent infrared limit. Its initial review required the source
bounds to be established and cautioned against using unspecified decaying
constraint modes to prove the full equation. The explicit Poisson/Young/
Holder and Gaussian Fourier bounds above close that source hypothesis;
the exact original=R+Lie decomposition supplies the full equation instead.
The reviewer confirmed this closes finite-regulator linearized bulk PDE
existence on the stated domain, with the stated Dirichlet data. It does
not establish contact-inclusive boundary dynamics, uniform removal or
extension across an added asymptotic boundary. No numerical norm evaluation
is asserted or needed for this analytic bound. This is internal AI review,
not external expert validation.

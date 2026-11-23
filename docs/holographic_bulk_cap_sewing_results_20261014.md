# Scalar preparation across the time join

## Decision

The actual free minimally coupled scalar preparation has an explicit
source-to-join quadratic kernel and a finite-norm pure-state tangent.
Sewing its conditional cap fluctuations AND the changing conditional
mean with the fluctuating join reconstructs the full first-order bulk
covariance source. Omitting the mean response loses two cross terms.

This is the leading free matter state dictionary for the specified
Euclidean double-trace source, not the pure-primary state or an affine
primary/vacuum mixture. It does not identify the interacting gravitational
wavefunctional or complete the modular/QES calculation. Previous turn made
progress on a restricted log cancellation; this turn addresses the time
join rather than another radial charge test. Goal ACTIVE.

## Canonical free scalar sewing

For m^2=-3/4 and phi=sqrt(z)*psi, the bulk scalar action with its declared
boundary term has the flat canonical kinetic operator. On the spatial
half-plane z>0, take A=-partial_z^2-partial_x^2 with Dirichlet boundary
at z=0, and Omega=sqrt(A). The Euclidean covariance and join data are

    G(y,y')=exp(-Omega*|y-y'|)/(2*Omega),
    C_Sigma=1/(2*Omega), K_y=exp(-Omega*|y|),
    M=K*C_Sigma*K*, D=G-M.

D is block diagonal in the two time halves. On a common half it is the
Dirichlet image covariance; across the join it is zero. K extends a fixed
join value harmonically. Thus G=D+M is the conditional covariance plus
the covariance of the conditional mean. The continuous zero-energy end
is handled as a quadratic-form/smeared-operator statement, not by declaring
Omega^-1 bounded on the full unsmeared Hilbert space.

The normal-derivative source is unbounded before regulation. The Gaussian
identities can first be applied with radial smearing and finite spectral
cutoffs, then used for separated smooth legs and the gap-controlled join
map below. A finite-part boundary covariance is NOT being treated as an
ordinary positive Gaussian covariance, and coincidence contacts are not
removed by a matrix identity.

## Source variation: all four terms

With the source convention V=lambda*phi*S*phi/sqrt(2), fixed symmetric S
shifts the inverse covariance by sqrt(2)*lambda*S. Therefore

    delta G=-sqrt(2)*G*S*G.

Condition on the join and vary the corresponding Gaussian quantities:

    delta D=-sqrt(2)*D*S*D,
    delta K=-sqrt(2)*D*S*K,
    delta C_Sigma=-sqrt(2)*C_Sigma*K* *S*K*C_Sigma.

Here K* is the adjoint, not a second independent source leg. Combining
these changes gives

    delta(D+K*C_Sigma*K*)
      =-sqrt(2)*(D*S*D+D*S*M+M*S*D+M*S*M)
      =-sqrt(2)*G*S*G.

The two middle terms come from the conditional mean response. Computing
only the conditional covariance and the join covariance misses them.
After the original source normal derivatives and smearing are applied,
this reconstructs the actual separated-leg canonical source used in the
metric solver. It does not establish all coincident stress/reference
variations under changes in the gravitational join geometry.

## Actual source-to-join map

Let varphi=psi|_(y=0). For a ket source center b=(bx,by), by<0, define

    B_b varphi=integral f_b(x,y)*sqrt(2*pi)*partial_z
                   [exp(y*Omega)varphi](z=0,x) dx dy,
    Q=integral_ket J(b)*B_b* B_b d^2b.

Use normalized radial sine eigenfunctions sqrt(2/pi)*sin(kappa*z),
kappa>0, and plane waves exp(i*k*x) with dk/(2*pi). The energy is
E=sqrt(kappa^2+k^2). In this convention

    B_b(kappa,k)=2*kappa*exp(i*k*bx-ell^2*k^2/2)*L_b(E),
    L_b(E)=integral_(y<0) chi_-(y)*Gaussian_ell(y-by)*exp(E*y)dy.

L_b is exactly cap_leg in the frozen source helper. Q uses the existing
KET source weights, with no extra angular pi or reflected-cap factor.
The displayed kernel is represented using the Hermitian Fourier pairing;
the reality condition relates k and -k for the single real scalar.

## Normalized ket and bra

At fixed background, the conditional expectation of the quadratic source
is a quadratic form varphi*Q*varphi plus a scalar involving the conditional
covariance and the declared reference. Normalizing the ket cancels that
scalar at first order and yields

    Psi_lambda[varphi]=Psi_0[varphi]
       *[1-lambda/sqrt(2)*(varphi*Q*varphi-Tr(Q*C_Sigma))]+O(lambda^2),
    Psi_0[varphi] proportional to exp(-<varphi,Omega*varphi>/2).

This is a vacuum-to-two-particle pure-state tangent, not an incoherent
population change. With the reflected real bra, the field probability
has precision2*Omega+2*sqrt(2)*lambda*Q, giving

    delta C_Sigma=-2*sqrt(2)*C_Sigma*Q*C_Sigma.

The factor2 here is ket plus bra; it must not also be inserted into Q.
In the full source-sewing formula, K* S_full K=2Q, giving the same result.

## Continuum domain from the source gap

On the cap support y<=-d/2, d=GAP, so0<=L_b(E)<=exp(-d*E/2).
The spatial Gaussian factor has magnitude at most1. Hence
|B_b(kappa,k)|<=2*kappa*exp(-d*E/2). With ket mass M_ket,

    T=C_Sigma^(1/2)*Q*C_Sigma^(1/2)>=0,
    Tr T <=2*M_ket*integral_(kappa>0) d kappa dk/(2*pi)
                         kappa^2/E * exp(-d*E)
         =M_ket/d^3.

The half-plane polar angular integral is pi/2, and the radial integral
is2/d^3. This treats the infrared and ultraviolet ends together; it is
not inferred from the two sampled momenta. T is trace class and thus
Hilbert-Schmidt. Wick's real-Gaussian variance gives

    ||partial_lambda Psi|_0||^2=Tr(T^2)<=(M_ket/d^3)^2.

This supplies a genuine continuum tangent norm bound at fixed declared
preparation, not an operator-norm claim for the unsmeared boundary field.

## Evidence and failure record

The finite Gaussian sewing tests use two oscillator energies and actual
opposite-time blocks, not a continuum approximation to an entropy. Direct
inverse finite differences agree with the full tangent within3.12e-10.
Omitting conditional-mean terms gives43.4% and44.7% relative errors.
Five gates and two focused tests pass; a separate symbolic test checks
the gap trace-bound normalization.

Sewing report: data/derived/holographic-bulk-cap-sewing-v1/report.json.
SHA256: 4db923a7078d95d35104e2a6b23155bf0b9365287abec9fa58bb1ca472a643f4.
Full replay with five input hashes passes.

The actual continuum kernel sampled at(kappa,k)=(.7,.4),(1.3,.9), ell=.16,
is approximately

    Q = [[.0049094031683132, .0034485532746820],
         [.0034485532746820, .0030912761850748]].

Separate source and transition refinements change its combined norm by
at most5.35e-11. The two sampled eigenvalues are positive. These are
continuum kernel samples, NOT two normalized discrete oscillators or
evidence for a full spectral entropy value. Their covariance-tangent
samples follow the formula above.

Kernel report: data/derived/holographic-bulk-cap-join-kernel-v1/report.json.
SHA256: 70ae9cc6d3f372a41a404dc3ff1887f812fea62ad7f22297edbcdb35af871327.
All three gates and full replay with four input hashes pass. The first
launch failed only while serializing a NumPy boolean before opening the
output file. Gate values are now converted to native bool; source,
thresholds and integrations were not changed. No successful report was
overwritten and no scientific failure was relabeled.

Hume (01a13a2e-dba9-7763-8046-4c2c6db69017) independently checked
the conditional-mean terms, spectral measure, real-field counting,
ket/bra factor and continuum trace bound. The reviewer ran the two
original sewing tests and identified a high-energy numerical limitation:
the frozen cap_leg returns NaN at ell=.16,E=300,by=-GAP due to an
overflowing exponential times an underflowing CDF. Low-energy kernel
samples above are unaffected; the frozen helper and reports are unchanged.

The separate scripts/holographic_bulk_cap_moment_stable.py uses erfcx
for the positive complementary-error-function argument and a log-CDF
expression otherwise. Two regression tests reproduce the legacy failure,
check moderate-energy agreement and compare the repaired high-energy
moment with independently scaled direct quadrature. Both pass. Future
spectral integrations should use this helper with their own transition
quadrature refinements, not infer uniform high-energy accuracy from one test.
Three sewing-pattern tests pass, including the gap-bound normalization.
Both report replays pass; all owned processes are terminal and Hume closed.
Internal review only; no full-project suite or full entropy claim.

## Next gravitational step

At fixed geometry the conditional scalar normalization cancels from the
matter ket. Its dependence on gravitational join data must NOT be discarded
before varying the coupled wavefunctional. The next physical calculation
is the metric variation of BOTH the conditional covariance/reference
scalar and Q, including the join measure, lapse/shift and normal derivatives.
Reassemble these with the join covariance response, rather than identifying
the metric by reflection symmetry or using only the half-cap Dirichlet
stress. This free scalar sewing result does not select the gravity state
or supply the actual QES displacement. Full-order entropy remains open.

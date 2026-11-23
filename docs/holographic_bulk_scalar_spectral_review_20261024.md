# Independent free scalar spectral review — 2026-10-24

**Accept the displayed normalization, spectral covariance, Wightman and commutator signs, K0/Dirichlet formulas, cap-leg polar measure, initial-time Wick rotation, and composite Wick factor.** This acceptance concerns the original fixed radial profile and the free Dirichlet scalar in the Poincare vacuum. The required corrections are domain and prescription qualifications: a radial regulator does not make unsmeared point observables or all equal-time derivatives finite; Euclidean temporal heat does not automatically preserve reflection positivity; and the composite discontinuity needs a common distributional prescription.

Reviewed the [new argument](holographic_bulk_scalar_spectral_argument_20261024.md), [initial protocol](holographic_bulk_scalar_spectral_protocol_20261024.md), [positive-time protocol](holographic_bulk_scalar_realtime_protocol_20261024.md), and [prior Gaussian-ledger review](holographic_bulk_regulated_gaussian_ledger_review_20261024.md). Source inspection included the original collar, cap, normal cross-kernel, refined Euclidean preparation, and the parent's two new pilot scripts. The two completed reports were read as evidence, without rerunning their numerics. This review makes one exclusive final write, changes no parent file, and uses no production calculation, external contact, or agents.

**1. The background reduction needs its boundary condition and vacuum stated**

On unit-radius Poincare AdS3, take the standard scalar action with coefficient 1/2, minimal mass squared -3/4, and phi=sqrt(z) psi. The Euclidean quadratic action reduces to

    I_E = (1/2) integral dz d tau dx (partial psi)^2
          + integral dz d tau dx partial_z[psi^2/(4z)].

The prescribed boundary term/normalizable endpoint condition removes the endpoint contribution. The intended realization is the standard Delta_+=3/2 boundary condition: psi(0)=0, with the positive Dirichlet half-line Laplacian and the usual infinite-interior realization. In Lorentzian signature the AdS Klein-Gordon symplectic measure z^-1 dx dz becomes dx dz for psi. This supplies the usual flat-field normalization without another power of z.

These choices are substantive. Mass squared -3/4 alone does not choose between the admissible AdS boundary quantizations, a Robin realization, or states with different two-point functions. The formulas here select Dirichlet psi and the Poincare positive-frequency vacuum, not a global or thermal vacuum. R=.4 is the upper support of the smearing, not an additional reflecting wall. Epsilon=.04 is its width, not a displacement of the Dirichlet boundary.

The actual operator and mode basis are

    O_w = N integral_0^R dz w(z) partial_z psi,
    N=sqrt(2pi),  e_nu(z)=sqrt(2/pi) sin(nu z),
    integral_0^infinity dz e_nu(z)e_mu(z)=delta(nu-mu).

Thus the radial mode coefficient is exactly N nu wc(nu), where wc is the unitary cosine transform using dz. Neither the AdS volume factor z^-3 nor a radial Jacobian belongs in this transform. The original normalization is integral w dz=1; it is not ||w||_2=1.

The profile in [CollarWeight](../scripts/holographic_bulk_collar_smear_transport.py) is the normalized exponential times the fixed C2 quintic upper cutoff. It is not compactly supported away from z=0. In particular, with Z its normalization,

    w(0)=1/(epsilon Z),  w'(0)=-1/(epsilon^2 Z) != 0.

At R, w and its first two derivatives vanish. Integration by parts gives O_w=-N integral w' psi because of Dirichlet psi at zero and w(R)=0; it does not require w(0)=0. The fixed-background flattening does not change the minimally coupled stress tensor into an improved stress tensor under metric variation.

**2. Positive Stieltjes measure and reflection positivity can be proved**

Write s=omega_E^2+k^2 and use separate notation G_E for the Euclidean covariance and C for i times the commutator. The full covariance is

    K_w(s) = integral_0^infinity rho(dlambda)/(s+lambda),
    rho(dlambda) = pi sqrt(lambda) |wc(sqrt(lambda))|^2 dlambda,
    dmu(nu) = 2pi nu^2 |wc(nu)|^2 dnu.

The change lambda=nu^2 is essential: using 2pi lambda |wc(sqrt(lambda))|^2 as a density in dlambda would miss its Jacobian. The proposal, which integrates in dnu, has the correct measure.

For the actual profile, w is in H1 on the half-line. The sine transform of w' is -nu wc, so

    M := integral rho = integral dmu = 2pi ||w'||_2^2 < infinity,
    K_w(0) = 2pi ||w||_2^2,
    0 <= K_w(s) <= 2pi ||w||_2^2.

Also wc(0)=sqrt(2/pi), since integral w=1. Consequently dmu behaves as 4 nu^2 dnu near zero; there is no massless atom or hidden 1+1 dimensional massless zero-mode prescription. These facts give the required ultraviolet and infrared control for the stated test-function construction. The measure is positive and the covariance is Stieltjes, not merely positive at sampled momenta.

The old radial-contact representation is exactly the same operator:

    partial_z partial_s g_p(z,s)
      = delta(z-s) - (p/2)[exp(-p|z-s|)+exp(-p(z+s))],
    g_p(z,s)=[exp(-p|z-s|)-exp(-p(z+s))]/(2p).

Multiplication by N^2 and smearing recovers K_w. Its contact is 2pi ||w||_2^2 times the transverse identity. The spectral form includes the cancellation between that term and the remaining kernel at large momentum. It is not a contact-subtracted covariance.

For a smooth test f supported in positive Euclidean time, the reflection form is explicitly

    Q_OS(f) = integral dk/(2pi) integral dmu(nu)/(2E)
              |integral_0^infinity d tau exp(-E tau) fhat(tau,k)|^2 >= 0,
    E=sqrt(k^2+nu^2).

Reflection is antilinear: the reflected bra includes complex conjugation. Compact support strictly inside the positive-time half-space is a sufficient initial domain; the actual reflected capped Gaussian profiles extend to it by their decay and positive gap. Finite linear combinations therefore have positive reflection Gram matrices. This proves spectral reflection positivity under the selected scalar realization. Positivity of a general Euclidean Fourier multiplier alone would not prove it.

A fixed real, time-independent w, the full covariance, positive spectrum, and these test-function/domain choices should be explicit hypotheses. No gravitational positivity is used.

**3. Wightman normalization, causal support, and equal-time normalization**

The proposed W is the boundary value

    W_w(t,x) = lim_eta_down_0 integral dk/(2pi) integral dmu(nu)
               exp[-iE(t-i eta)+ikx]/(2E).

The positive-frequency sign and the regulator t-i eta agree with tau=i t. Reversing the Wightman order gives W_w(-t,-x). Hence

    C_w(t,x)=i[W_w(t,x)-W_w(-t,-x)]
            = integral dk/(2pi) integral dmu(nu) exp(ikx) sin(Et)/E.

For each nu, the 1+1 dimensional commutator integral is

    integral dk/(2pi) exp(ikx) sin(Et)/E
      = (1/2) sign(t) Theta(t^2-x^2)
          J0(nu sqrt(t^2-x^2)).

The coefficient pi in the proposal follows directly. A separate canonical normalization check is

    C_w(0,x)=0,
    partial_t C_w(0,x)=M delta(x)=2pi ||w'||_2^2 delta(x),

understood distributionally. This check fixes both the sign and the factor, without a sampled real-time calculation.

Because the actual dmu has finite total mass and |J0|<=1 on the real axis, the displayed timelike mass integral is absolutely convergent. Its zero extension to the spacelike region defines the commutator distribution. A convention for the value of Theta on the light cone does not affect this distribution; differentiating it must retain the resulting light-cone terms. The Wightman function itself has nonzero spacelike correlations.

The support conclusion is boundary-label causality, |t|>=|x|. O_w is extended over a radial segment; it is not a bulk field at a chosen radial point. For a bulk-to-O commutator, the appropriate support is the union of the bulk causal cones of that segment, including the Dirichlet image contribution. In Poincare coordinates the direct separations are t^2 >= x^2+(z-r)^2 and the image separations t^2 >= x^2+(z+r)^2. The projected boundary cone is a valid weaker bound.

Compactly supported spacetime smearings obey causality relative to their entire supports. Gaussian spatial or temporal smearings have noncompact support, so their labels cannot inherit a sharp point-local support statement. Gapped cap-prepared legs are analytic matrix elements; their nonzero values are not themselves commutators.

**4. The K0 and position-space covariance factors are correct**

The two-dimensional Fourier transform of 1/(p^2+nu^2) is K0(nu r)/(2pi). It cancels the N^2=2pi in dmu, giving

    G_E(r)=integral_0^infinity dnu nu^2 |wc(nu)|^2 K0(nu r), r>0.

The flat three-dimensional Dirichlet Green function is

    G_D = (1/(4pi))[
           1/sqrt(r^2+(z-s)^2)-1/sqrt(r^2+(z+s)^2)].

Using -N w' on each leg gives precisely the proposal's prefactor 1/2. The endpoint argument in section 1 applies on both legs. No radial contact has been deleted.

For nonzero real w the spectral formula is strictly positive for every r>0. This is an analytic statement independent of the three numerical checks. At small r the actual profile gives

    G_E(r) = -||w'||_2^2 log r + O(1).

The logarithmic spectral moment needed here is finite for this profile. Thus fixed radial smearing still leaves a point-coincidence divergence. The ordinary separated formula cannot be evaluated at r=0 to define a finite point Gaussian variable or a finite normal-ordering constant.

**5. Original cap leg, stable evaluation, and polar measure**

The original order of operations is retained: f_b(v,u)=chi_-(u) H_ell(v-b_x,u-b_y). The mask is on the integration variable, not just on the center. Since 0<=chi_-<=1 and its support has u<=-GAP/2,

    0 <= A_b(E) <= exp(-E GAP/2), E>=0.

A_b(0) is the masked Gaussian mass, generally less than one. No renormalization by that mass is authorized. The unrestricted heat transform exp(E b_y+ell^2 E^2/2) is not a replacement: it omits the mask and grows at large E.

The exact full-region contribution used by the legacy cap_leg is

    exp(E b_y+ell^2 E^2/2)
       Phi[(-GAP-b_y-ell^2 E)/ell],

plus the masked transition integral over [-GAP,-GAP/2]. Its direct floating-point product is unsafe at large E because the exponential can overflow while the CDF underflows. In particular this can occur within the protocol's range up to E=256 for centers near the cap edge. A stable equivalent is

    exp(E b_y+ell^2 E^2/2
        + log_ndtr[(-GAP-b_y-ell^2 E)/ell]).

The new [spectral pilot](../scripts/holographic_bulk_scalar_spectral.py) already uses this correction in cap_laplace. Therefore this is a qualification to direct reuse of the legacy helper, not a defect found in the completed pilot. The assertion that both routines represent the same original function is analytically correct.

In the leg, N e_nu(z)=2 sin(nu z). For nu=E cos(theta), k=E sin(theta), the half-plane nu>=0 has Jacobian E and theta in [-pi/2,pi/2]. Combining it with 1/(2E) leaves

    dE dtheta/(2pi)
      E cos(theta) wc(E cos(theta)) sin(E cos(theta) z).

There is no extra factor two or extra E. Folding the theta interval would instead require the corresponding symmetry factor. The x Gaussian remains exp(-ell^2 k^2/2). Individual legs contain no source quadrature weights; the original source measure is applied when forming the specified source sum.

The gap bound controls all finite observation derivatives at fixed z>0: each adds only powers of E, k, or nu. It also gives analyticity of the ket leg for Im(t)<GAP/2. It is not a statement uniform down to z=0, nor a certification of the finite E cutoff and angular/radial quadrature errors.

**6. Initial-time jets and positive-time position continuation**

For observations outside the ket cap, the Euclidean mode factor is exp[-E(tau-u)]. At tau=0 its observation derivative is -E. Consequently

    partial_t L|_0 = i partial_tau L_E|_0,
    partial_z L_phi = sqrt(z)[partial_z L_psi+L_psi/(2z)].

The proposed initial-time comparison has the correct sign and radial term. Field, z derivative, and x derivative are real at t=0 for each real profile; the time derivative is purely imaginary. For the reflected bra the time derivative has the opposite sign. Conjugation of the full reflected source is necessary if source coefficients are complex.

RefinedPreparation inherits the original Euclidean leg with k cutoff 48 and q cutoff 512. Its arrays contain the 128 ket centers followed by the 128 reflected centers. The new pilot selects the first 128 and converts the old y derivative by i. Its forbidden-part check acts on the complex spectral result before any real projection. These conventions are correct. The reference remains a finite numerical approximation; the agreement gate is not a bound on its own continuum error.

For the independent positive-time position reference, set

    D_-=(z-r)^2+(x-v)^2+(it-u)^2,
    D_+=(z+r)^2+(x-v)^2+(it-u)^2,
    F=D_-^(-1/2)-D_+^(-1/2).

On the original cap u<0. For real t>0, Im(D_+)=Im(D_-)=-2ut>0; at t=0 both arguments are positive. Thus the principal roots are precisely the branches continued from positive Euclidean separation. The gap prevents a zero or a crossing of the negative-real branch cut. For negative t the reflected continuation follows in the lower half-plane.

The derivative signs are

    partial_z F = -(z-r) D_-^(-3/2)+(z+r) D_+^(-3/2),
    partial_x F = (x-v)[D_+^(-3/2)-D_-^(-3/2)],
    partial_t F = i(it-u)[D_+^(-3/2)-D_-^(-3/2)].

The new [position-reference script](../scripts/holographic_bulk_scalar_realtime.py) uses these derivatives, the coefficient N/(4pi), the density -w', and the final sqrt(z) conversion correctly. Its stable difference 4zr/[sqrt(D_-)sqrt(D_+)(sqrt(D_-)+sqrt(D_+))] has the same branches and normalization.

These checks concern free Poincare-time continuation. They do not establish Rindler modular transport of the anchored radial operator. A change of chart must transport its original embedding, measure, and profile; imposing a new constant-width radial smear would define another operator.

**7. Wick factor: correct, with a necessary distributional prescription**

Define the symmetric minimal-scalar polarization, with derivatives at X and Lorentzian metric,

    S_ab(F,G)=partial_(a F partial_b) G
      -(1/2)g_ab[g^cd partial_c F partial_d G + m^2 F G].

Take W_+=<phi(X) O_w(Y)>, W_-=<O_w(Y) phi(X)>,
W_av=(W_++W_-)/2, and C_phiO=i(W_+-W_-). For vacuum Wick ordering and Q_w=:O_w^2:/sqrt(2), the connected physical stress correlation is

    <T_ab(X) Q_w(Y)>_connected = sqrt(2) S_ab(W_+,W_+).

With Disc explicitly meaning the first order minus the reversed order,

    i Disc<T_ab Q_w>
      = i sqrt(2)[S_ab(W_+,W_+)-S_ab(W_-,W_-)]
      = 2sqrt(2) S_ab(W_av,C_phiO).

Both factors are correct. If the Hadamard function is defined as W_++W_- without the half, its coefficient is instead sqrt(2). No product of two commutators reproduces this identity.

The last expression is shorthand for the difference of the two Wick boundary values. At light-cone singularities it must be defined with a common regulator before taking the difference and the limit. Independent multiplication of an averaged distribution and a commutator distribution is not automatically licensed, even when the insertion points are distinct. Away from their singular support the formula is an ordinary bilinear identity.

The old stress_from_jet and polarized source routines include the source-insertion coefficient -sqrt(2). That sign is not the sign of the physical correlator above. Reusing those routines for a physical Wightman stress kernel requires accounting for that convention and for Lorentzian index/derivative factors.

Also distinguish :[O_w(f_b)]^2: from a single smear of :O_w(Y)^2:. They are different observables. The original preparation squares the already smeared linear observable and therefore carries two original cap legs. The unsmeared Q formula is a useful free-field distributional identity, not an authorization to change that preparation.

**8. Temporal smearing is a real domain requirement for this w**

The fixed radial regulator does not yield an ordinary operator O_w(t,x) at a point. Section 4 already shows its logarithmically divergent variance. A single-time spatially smeared field O_w(t,g) is well defined on the usual free-field domain for smooth spatial g. That fact does not extend to every time derivative.

For this exact profile, integration by parts in the cosine transform gives

    wc(nu)=-sqrt(2/pi) w'(0)/nu^2 + o(nu^-2),
    dmu(nu) ~ 4 w'(0)^2 nu^-2 dnu.

The nonzero lower-end derivative is decisive. For a nonzero smooth spatial test g, the vacuum norm that would define an equal-time velocity is

    ||partial_t O_w(0,g)|0>||^2
      = integral dk/(2pi) |ghat(k)|^2
           integral dmu(nu) E/2.

Its high-nu integrand is 2 w'(0)^2/nu, so it diverges logarithmically. This obstruction persists after spatial Gaussian smearing. It is compatible with the distributional canonical derivative in section 3: a derivative of a commutator distribution is not a claim that the velocity creates a finite-norm vector from the vacuum.

A smooth compactly supported time test, or a Schwartz time test with sufficient decay, supplies the missing high-energy damping. Finite derivative order then gives powers of E multiplied by the decaying time transform. Keeping the original w and declaring such a temporal test is preferable to silently changing its endpoint behavior. A Gaussian time test has noncompact support, with the causal-label limitation already stated. The gapped cap matrix elements are separately safe because A_b(E) supplies exponential damping; the divergence above does not invalidate the parent's cap-jet pilot.

There is a second distinction: Euclidean temporal heat smoothing is not the same operation as taking admissible real-time test functions after reconstruction. Multiplying the Euclidean multiplier at fixed k by exp(-sigma^2 omega_E^2) preserves ordinary Fourier positivity but generally destroys its Stieltjes form in omega_E^2. Indeed a nonzero positive Stieltjes transform cannot decay faster than every inverse power, whereas this multiplier does. Equivalently, the temporally smoothed time covariance is even and smooth with negative second derivative at zero, incompatible near zero with a nonnegative-energy Laplace representation.

Therefore unrestricted Euclidean temporal Gaussian convolution cannot be assumed to preserve reflection positivity with respect to its center-time labels. The actual masked cap functions avoid this problem: their final supports lie strictly on one side of the reflection plane and their reflection norm is the positive expression in section 2. Positivity of real-time smeared vectors also remains valid, but it is not a justification for identifying the two different smoothing procedures.

“Unsmeared Q_w” should accordingly mean a vacuum Wick operator-valued distribution with its boundary-value/point-splitting prescription and admissible tests, not a finite point square. Any later coincidence, stress, or time-integrated use needs the corresponding domain rather than an appeal to the radial regulator alone.

**9. Protocol disposition and explicit corrections**

The [initial report](../data/derived/holographic-bulk-scalar-spectral-v1/report.json) records all ten gates passing. Its largest spectral/position covariance discrepancy is 9.679870824636864e-15 and its largest initial-jet discrepancy against the old Euclidean method is 3.272762660560452e-8 on the declared location scale. The source has all 128 ket centers, with no source-weight truncation inside that comparison.

The [positive-time report](../data/derived/holographic-bulk-scalar-realtime-v1/report.json) records all six gates passing. For the four declared centers at (z,x)=(.25,.1), the method differences at t=.3 and .7 are 1.7110755547916525e-8 and 1.1014028665008268e-8. These are normalized maxima over the declared four jets and four centers, not relative errors for each individual small component. The corresponding position-rule refinements are approximately 9.77e-7 and 2.74e-7, so the still smaller cross-method differences should not be promoted to certified accuracy.

These are report observations, not independent numerical replications. The prospective tolerances, all-center initial comparison, separate finite-time reference, and preserved inputs are appropriate for their bounded purpose. A common finite E cutoff, the old finite Fourier cutoffs, finite quadrature rules, and the positive-time Gaussian tail truncation are not certified by rule agreement. The stated scope already acknowledges this. Samples neither prove spectral positivity/causality nor establish an integrated state error.

The required corrections/qualifications are explicit:

- State standard Dirichlet Delta_+=3/2, the positive half-line realization, and the Poincare vacuum. Preserve the original dz measure and normalized w.
- Read point fields and Q as distributions. Declare temporal tests when needed; this w's unsmeared equal-time velocity is not a finite-norm vacuum observable.
- Prove reflection positivity using the positive spectral measure and reflection-supported tests. Do not infer it after unrestricted Euclidean temporal heat smoothing.
- Define Disc, W_av, and the shared Wick boundary-value prescription. Keep the physical stress sign distinct from the negative source-insertion convention.
- Use the stable cap Laplace expression. The new pilot already does; the legacy cap_leg is only an analytic identity at arbitrarily large E, not a numerically safe implementation there.
- Retain the sampled scope of both reports. The positive-time supplement tests free Poincare evolution, not Rindler modular transport.

No displayed coefficient, Fourier measure, initial-time sign, or composite Wick factor needs changing. Under the qualifications above the free scalar building block is analytically consistent with the original cap and radial normal operator. No gravity, dressing, modular covariance, interacting contact completion, or regulator removal is established or assumed.

**Reviewed immutable inputs**

SHA256 values identify the exact proposal, protocols, and reported evidence read:

    argument:
      ef16f18adaee0324675a0c17699366cfefd996a726518ae0f32f46f83d961dcf
    initial protocol:
      caf823323f309ab45278c674a2e1a36f5d9ba4879c318496d377b35045f189b8
    positive-time protocol:
      c662a4709d83632b157f92a9f83668ce6be7a2682c567a3fbe3f11c984afc0bf
    prior Gaussian-ledger review:
      d57cfea3c097f1ad4fab03862856e471259639bdda392474baf6e024825e08df
    initial pilot script:
      8d2c3d1ea1b9b9633d3fcd9a0feda08f1cb94f69003c67692b1f09d384289be4
    positive-time pilot script:
      4771d17287e8a5a57a7492721a51c09bf752987b0c31fd9eefbca97ee580f88b
    initial report:
      2fa56f6c5eb076b303ad639cc7a1973466746a9564c1c3d2edd1cd17baef8d74
    positive-time report:
      d2625bc8ef4b9c10746e31763327ec286d7830a401bac886babd64fd822123d2

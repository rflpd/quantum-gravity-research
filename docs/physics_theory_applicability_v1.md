# Initial Theory Applicability Cards

2026-09-14. Two families shortlisted for equation/code review, **zero fitted**.
This is the initial reach gate, not completion of steps 6-7. Sources below were
checked at the indicated equation/abstract level, not independently re-derived
in full. All local observational baselines remain subject to their open checks.

2026-09-15 follow-up: the [revision-3 review](physics_bridge_v3_theory_review.md)
adds the overtone-specific source arXiv:2409.04517v2 and its incomplete
higher-order error caveat. The older 2023 fundamental-mode accuracy estimate
below must not be applied to 221 without that additional verification.

## A. Parity-Even Cubic-Curvature EFT

Use one operator initially, not an arbitrary collection of fitted powers:

```text
S = (1/(16*pi*G)) integral sqrt(-g) [R + lambda_ev L^4 I_3] d^4x
I_3 = R_(mu nu)^(rho sigma) R_(rho sigma)^(alpha beta) R_(alpha beta)^(mu nu)
alpha_ev = lambda_ev [L / (G M_source/c^2)]^4
omega_obs = [c^3/(G M_detector)] [omega_hat_Kerr(chi) + alpha_ev delta_omega_hat(chi)]
M_detector = (1+z) M_source
```

The action is in `c=1` convention; restore units as in the observable expression.
Here `omega` is angular frequency, not Hz. Fix the time-dependence and imaginary
part sign convention when importing coefficients. `L` is nonnegative; the
signed coefficient is distinct. GR is recovered when `lambda_ev L^4 -> 0`.

[Maenaut et al.](https://arxiv.org/html/2411.17893v1) supply this action, source
mass scaling, polarization splitting and a pyRing implementation. Their GWTC-3
analysis reports a model-dependent 95% cubic signed-length interval
`[-32.2,+34.3] km`, not a universal bound on every correction. Their spin cap
0.93 is not a guarantee of uniform theoretical accuracy. Check coupling
truncation, growing-mode exclusions, high-spin error and prior dependence before
reuse. Their discussion also flags disputed causality/UV-completion arguments;
a classical parametrization is not automatically a consistent quantum theory.

Initial field-equation route: vary the specified local action, order-reduce on
the GR branch, then use the established spin-2 perturbation calculation.
Derivative order alone is not a reason to propagate spurious high-energy modes
outside EFT validity. Tensor boundary conditions, both relevant polarizations,
and coupling-dependent amplitude assumptions must be retained.

[Cano et al.](https://arxiv.org/html/2307.07431v2) provide spin-2 frequency-shift
polynomials and lower-order comparison errors. Around spin 0.7 their quoted
shift accuracy is a few percent; extrapolation toward 0.8 requires care. Our
development spin posterior extends above this range. Do not truncate the
posterior silently or equate a fit's spin ceiling with a validated error bound.

**Falsifier:** a single coupling, with propagated theory error, fails to predict
independent mode/event behavior after baseline and nuisance validation.
**Decision:** continue source/code review; no observational fit until spin-range
error and parameter identifiability are established. A signal could indicate
a classical interaction, not uniquely quantum gravity or string theory.

## B. Linear Massless Dilaton With Matter Couplings

The [Bernus et al. model](https://arxiv.org/html/2301.01186v1) has an Einstein-frame
action with `R_* - 2 (partial phi)^2` plus matter whose mass/couplings depend on
the scalar. Its weak-body description requires `m_A(phi)` and composition
charges, not just an extra sinusoid. Under its linear/grouped-composition
assumptions, the local implementation of Eq. 27 gives:

```text
gamma - 1 = -2 alpha0^2 / (1 + alpha0^2)
beta - 1 = 0
delta_A = alpha0 alpha_A / (1 + alpha0^2)
delta_AB = alpha_A alpha_B / (1 + alpha0^2)
```

These dimensionless couplings link equations of motion and light time. All zero
recovers the GR point; reversing all signs leaves this map unchanged. Full
prediction also needs mass rescaling, self-gravity, composition and nuisance
refitting. Existing INPOP constraints depend on these linked assumptions and
must not be imported as independent bounds on each derived parameter.

**Falsifier:** one consistent set of couplings cannot describe planetary motion,
light propagation and relevant composition-dependent tests.
**Decision:** retain as a weak-field model; Mercury's baseline currently cannot
provide a reliable new limit. No derived black-hole tensor-ringdown map is
available locally for this precise theory. Do not replace it with an unrelated
Einstein-dilaton-Gauss-Bonnet model under the same label. CERN likelihoods require
explicit matching to Standard Model interactions first. No collider acquisition.

## Attractive But Inapplicable Shortcuts

- [Van der Steen et al., revised 2026-09-09](https://arxiv.org/abs/2604.11755v3)
  compute scalar perturbations at high spin. That is valuable methodology,
  not the tensor waveform needed to fit these detector data. Abstract checked;
  no numerical package imported.
- [Cano, David and van der Velde](https://arxiv.org/abs/2509.08664)
  treat large-angular-momentum gravitational modes in a quartic model, including
  high rotation. Their eikonal result is not automatically accurate for `l=2`.
  An independently validated low-multipole error estimate is required.
- A black-hole correction and a planetary dilaton parameter cannot be joined
  by matching names. They need the same action, couplings, units and regime map.
- Quantum structure must supply an additional discriminating prediction.
  Neither of these classical data fits would, alone, demonstrate graviton
  quantization or select a unique underlying string construction.

## External Constraint Work Still Required

Make a source-specific likelihood/dependency matrix before combining evidence.
Track shared GW events, ephemeris inputs, calibration priors and cosmological
assumptions. Relevant pulsar, laboratory and equivalence-principle constraints
remain to be mapped to the chosen operator/couplings; this document is not an
exhaustive current exclusion review. No extra independent evidence has been
created by reusing published posteriors.

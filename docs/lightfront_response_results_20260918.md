# Integrated causal stress response: calibration branch closed

## Result

The positive-momentum light-front projection, full transverse Gaussian
integral and absolute retarded normalization now agree with the independently
calibrated flat spectral response and local quartic action. A finite delayed
metric source has been integrated. This reconstructs known plane-wave matter
response; it is not a discovery or a black-hole prediction.

See [the derivation](lightfront_response_derivation_20260918.md), frozen
[contract](lightfront_response_contract_20260918.md),
`config/discovery_lightfront_response_v1.json`, and
`data/index/lightfront_response_audit_v1.json` for conventions and provenance.
The commutator is formed before projection. Positive external momentum
selects one Wightman term by its Fourier support, not by an assumed
Feynman-to-retarded substitution. Wick, Fourier, momentum-Jacobian and
polarization factors are retained explicitly.

For U>0 before the source Rosen patch ends, the normalized kernel is

```
C_PQ = -omega^2 K_PQ sqrt(Delta) I(m^2 U/(2 omega))/(16 pi^2 U^3)
I(z) = sqrt(pi) exp(-4 i z) TricomiU(1/2,-2,4 i z)/32.
delta T_P = (1/2) integral C_PQ h_Q du'.
```

The spatially integrated massless kernel is nonzero. This is consistent
with the earlier strictly timelike point commutator vanishing: light-cone
distributions contribute to the spatial projection. No contradiction or
new massless effect is claimed.

## Verification

- 144 vertex settings: maximum high-precision scaled residual1.337e-51;
  independent rotated Gauss-Hermite residual1.800e-16.
- Eight mass-function settings: maximum contour/closed/damped-integral
  residual1.301e-50.
- Sixteen flat spectral settings: maximum closed-response and absorptive
  threshold error2.089e-53. Three direct rotated-Laplace checks:1.337e-51.
- The local phase is `(1,11) G h^2 omega^2/(4725 pi m^4)`, matching the
  separately varied scalar R4 action, with absolute errors<=1.727e-36.
- Six h/m pulse settings, both polarizations: maximum48/96 quadrature
  relative change1.454e-9 against the frozen1e-8 tolerance.
- Four omitted-factor controls are detected. Thirteen new tests pass2.513s;
  all335 main tests pass60.978s. Separate native/ringdown suites not rerun.

For the dimensionless h=1,m=1,omega=2 example, the source envelope has
U support(0.25,0.75). The curvature-minus-flat response per input amplitude is
`-3.314779e-6 + 2.443616e-6 i` for cross polarization and
`-3.648771e-5 + 2.690138e-5 i` for plus. These are complex driven stress
amplitudes, not absorption probabilities or observational sensitivities.
The spatial plane mode is not a finite-energy laboratory pulse.

Primary ledger:
`data/derived/lightfront-response-v1/response_20260918T201453246734Z.json`,
174,558 bytes, SHA256
`446b15f9359f85b7cfc407c75b6f134d5b846019b7b0789921124136fe65825a`.
Six actual processes, one numeric thread each,2.429114s. Replay2.443371s
matches every field except created time, elapsed time and worker timings.
No acquisition or scientific/test failure. Source total unchanged:
2,178,390,914 bytes. Source and code hashes are in the audit index.

## Limits and decision

The flat finite part has a specified subtraction prescription. Full curved
coincident contacts, a self-consistent metric solution, a global black-hole
state and QNM shifts remain null. U=0 in a light-front projection must not
be casually equated with four-dimensional coincidence. The local large-mass
matching is a formal asymptotic check, not a Taylor approximation integrated
through all caustics. Prior printed-source exclusions remain unchanged.

**Close this calibration branch.** Enlarging these known-formula grids would
not substantially advance the discovery goal. The next gate is a separate
strong-field charged-black-hole validity audit:
[plan and stop conditions](strong_field_love_next_gate_20260918.md).
The standing research goal remains ACTIVE.

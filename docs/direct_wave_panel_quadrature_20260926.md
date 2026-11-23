# Window-aware source quadrature

Date: 2026-09-26. Previous joined-radial batch was progress. This batch tests
quadrature separately from radial continuation. No waveform or new physics.

## Method and evidence

`scripts/direct_wave_panel_quadrature.py` places Gauss-Legendre panels on
segments separated at t=60 (initial window completion), r=1.9 (radial join),
and rstar=-20 (late rolloff start). It retains the same source, trajectory,
radial evaluator and raw normalization. Frequencies-.5 and.7; endpoints-50,-60;
three panel/order pairs yielding512,2048,4096 integrand evaluations each.
This changes quadrature, not the physical model or input data.

All12 subprocess cases completed under30second limits. Output:
`data/derived/direct-wave-panel-quadrature-v1/`. All saved array hashes verified.
Two new tests pass: quadrature of polynomials through degree15 and positive,
ordered, interior nodes/weights. No endpoint is evaluated as a zero-radicand
turning point. Scripts/tests executed in `.tools/pybhpt`; no installations.

## Results

At omega .7, latest sampling difference is9.16e-13 absolute,1.70e-11 relative.
Endpoint-50 to-60 difference is3.95e-11 absolute,7.33e-10 relative. This passes
the1e-8 working relative target for these tested changes, not a rigorous total
error bound. Finest value:.017347617854910263+.050966270919583875i.

At omega-.5, latest sampling difference is6.55e-12 absolute,4.73e-6 relative;
endpoint difference8.14e-12 absolute,5.88e-6 relative. Still fails1e-8 relative.
Finest value:9.64677459892871e-7-9.910003236834539e-7i. Sampled absolute
integrand norm is7.6778906063, about5.55million times the final coefficient
magnitude. This establishes strong cancellation in the tested integrand;
it does not establish the sole cause of its remaining error.

The512-point negative-frequency Gauss case is grossly unconverged
(-.5859+.1754i). It is retained, not accepted or described as a physical
effect. Merely choosing high-order quadrature is not sufficient; resolution
comparisons remain essential. Even the positive-frequency coarse result is
not the accepted fine-grid value.

## Decision

Keep the new .7 point only within its tested numerical scope. Do not promote
the negative point to precision-validated status. Next repeat its fine-panel
calculation with tighter trajectory tolerances, a shared trajectory endpoint
across integration cutoffs, and radial-ODE tolerance checks. These distinguish
dense-output/phase errors from quadrature errors without tuning the source.
Assess absolute errors alongside relative errors, but do not quietly redefine
the existing acceptance threshold. No broad spectrum yet.

Independent quadrature is not independent physics: these runs share the same
radial and geodesic inputs. All sessions terminal. Goal incomplete; no discovery.

# Cubic Axial Numerical Pilot

## Results

The omitted cubic operator now has a numerical axial ell=2 fundamental-mode
response, tested first against its exactly removable direction. At source
coupling steps +/-1e-5 and +/-3e-6:

| Unit source coefficient | d(M_BH*omega)/d epsilon, smaller step |
| --- | --- |
| d58 | -5.55e-10 - 2.29e-9 i |
| d9 | 7.8739571 - 4.2282899 i |
| d10 | 3.9369789 - 2.1141450 i |

The null-direction magnitude is at most 2.36e-9. The expected relation
`response_d10=response_d9/2-3*response_d58/2` has maximum residual 3.33e-6
over both steps. The largest step-change difference is 7.02e-6 for d9.
These are empirical numerical controls, not certified error estimates.

Separately normalizing the real/imaginary derivatives by the GR frequency
components gives d9 `(21.071859,47.529000)` and d10
`(10.535930,23.764500)`. They agree at the printed precision with Table 1
of the retained [de Rham et al. source](https://arxiv.org/abs/2005.13923v3):
`(21.07,47.53)` and `(10.54,23.76)`. The source table and definition were
read from the archived PDF text. The d58 null is a stronger internal
constraint than agreement with rounded nonzero coefficients alone.

This reproduces known cubic physics. It is not a discovery, observation,
full massive-scalar prediction, or resolution of the separate quartic
printed-coefficient mismatch.

## Scope And Numerics

M_BH=1 and rg=2. Epsilon is the source's dimensionless expansion parameter,
not the previously used quartic b1, and d9 or d10 is set to one for its
respective row. Do not combine these derivatives with heavy-particle masses
until action normalizations have been explicitly matched.

The same two-sided complex-contour integration was used with a sixth-order
horizon seed at offset 0.01, outer series order 16, contour length 60 and
angle 0.7, matching radius 3, and relative tolerance 2e-11. All twelve roots
and mismatch residuals are retained. Only one contour/boundary setting was
used, so broader convergence remains an explicit next requirement.

The generic boundary recurrence accepts the new cubic inverse-radius
polynomials. Tests verify that it also reproduces the previous quartic
outgoing and horizon coefficients, avoiding an untested solver replacement.
Finite-coupling roots contain unspecified higher-order completion terms;
only their derivative at zero coupling is being targeted.

## Reproduction

```
python3 scripts/cubic_axial_response_control.py
python3 -m unittest discover -s tests -p 'test_cubic_axial_*control.py' -v
```

Eight focused tests pass, including a numerical null-direction solve and
zero-coupling GR boundary recovery. The full repository suite was not rerun.
Source identity, code dependencies, thresholds, every root and comparison:
`data/derived/cubic-axial-response-control-v1/report.json`.
No new downloads, packages, observational fits or deletions occurred.

Next: vary contour/boundary settings for the physical cubic response, then
explicitly map the source coefficient to the retained heavy-scalar action.
Keep the successful cubic reproduction distinct from the still unresolved
quartic comparison. Neither justifies claiming a complete quantum-gravity
theory or a measurable astrophysical effect.

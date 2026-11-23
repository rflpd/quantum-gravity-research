# Stress-Product Aliasing Diagnosis

Preserve all original local Ward scripts and reports. Use identical source8,
odd grids129/257, box10, radial weight epsilon.04,R.4, radial order36 and
step5e-6 at z=.03,.16,.28. Replace ONLY the spatial derivative of the
quadratic stress by differentiation of its band-limited field legs before
multiplication. Do not use the scalar equation or the desired Ward identity
to generate the measured stress divergence. Retain original derivative
results from the same run for direct comparison.

Write u=(phi_z,phi_x,phi_y)/sqrt(z), psi=phi/sqrt(z). At fixed z,

    partial_j T_ja = z[(partial_j u_j)u_a+u_j partial_j u_a]
                    -delta_ja[z sum_l u_l partial_j u_l
                               +m^2 psi partial_j psi/z].

Sum j=x,y and source weights with connected coefficient -sqrt(2).
Calculate every field-leg derivative via its Fourier multiplier. This is
the exact product rule for the finite Fourier interpolant; it retains
product frequencies beyond the original grid's Nyquist frequency when
evaluated at original nodes. It is not a continuum-limit assertion.

An independent test uses an analytic off-shell field with resolved leg
frequencies but unresolved quadratic products. Compare the product-rule
derivative to Fourier differentiation of the stress on a triple-resolution
grid, then restrict to the original nodes. Require absolute agreement
within2e-11 and detect a substantial error from the aliased derivative.

Production gate set to1e-6 for every dealiased local component at all sampled
depths on both grids. Reports retain failures and refuse overwriting.
No physical amplitude/source/domain/regulator convergence follows from
passing this finite-dimensional conservation identity. The next substantive
task is the actual preparation tail tensor and its regular bulk domain,
not an indefinitely extended catalogue of Ward probes.

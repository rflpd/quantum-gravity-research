# Distributional source and window audit

## Scope and motivation

The preceding independent radial matrix passed. That is progress, but cannot
validate the particle source. This batch checks the source's distributional
derivatives, integration measure and window placement using a manufactured
test function. It does not produce a new waveform or a new-physics result.

Primary sources are the locally archived and hash-verified
[Su et al. v1](https://arxiv.org/html/2608.17943v1), equations 39-59, and
[Weller et al. v1](https://arxiv.org/html/2609.09531v1), source-window description.
Both HTML and PDF receipts were verified before execution. The latter specifies
multiplication of the source integrand by a window along the trajectory.

## Convention trace

At a fixed particle time, the radial distribution in Su equation 48 is

```text
T(r)/Delta(r)^2 = mu integral dt exp(i omega t - i m phi(t))
                 [A0 delta(r-rp(t))
                  + d_r(A1 delta(r-rp(t)))
                  + d_r^2(A2 delta(r-rp(t)))] .
```

The Green-function measure cancels Delta^2. Pairing this distribution with
the ingoing radial solution gives `A0 R - A1 R' + A2 R''` at the particle,
as in equation 49. The minus sign belongs to the first derivative; coefficients
inside those derivatives must not be treated as constant before integration.

The source integral is in coordinate time. In the equatorial trajectory,
`dt/dtau = T/r^2`; the local y integration therefore needs `dt/dy`, not
`dtau/dy`. Coefficients contain `1/T`. Replacing the time measure without
the corresponding Jacobian would change the source.

The local amplitude is per unit particle mass, corresponding to the explicit
mu in equation 56. This trace is not an independently calibrated absolute
emission amplitude. Source angular factors and the observer harmonic factor
in equations 57/59 are distinct; this batch does not newly validate them.

A trajectory window is a scalar at fixed particle time during the radial
pairing, even when its value is specified using the particle's tortoise radius.
It gives `w(t) * (A0 R - A1 R' + A2 R'')`. Multiplying the radial distribution
by a spatial function outside its radial derivatives instead gives derivatives
of `w(r)R(r)`, with extra w' and w'' terms. These are different prescriptions.
No new missing-window-term bug was found in the local implementation.
This artificial window is a numerical source prescription, not a demonstration
of a complete physical inspiral or conserved windowed stress-energy tensor.

## Executed check

`scripts/direct_wave_source_distribution_audit.py` directly transcribes the
unreduced coefficients (40)-(47), using high-precision differentiation for
the K/Delta derivative. It does not call the local reduced Q operator to
construct its reference. It compares with the existing local full operator.

At omega=+/-0.5 and r=2,2.5,3, a quadratic radial test polynomial uses the
independently checked Julia IN solution's value and first derivative. Its
second derivative comes from the homogeneous radial equation. This polynomial
is a manufactured test function, NOT the physical radial solution over a
finite neighborhood. That distinction is essential to interpreting the result.

Replace delta by a normalized Gaussian, differentiate A1*delta and A2*delta
before numerical integration, and compare the limiting pairing with the
analytic operator. Use 70-digit arithmetic, 96-point Gauss quadrature on
[-12,12] Gaussian coordinates, widths .002,.001,.0005, and Richardson removal
of the leading width-squared error. Thresholds were fixed before execution:
relative limiting error and extrapolation change <1e-9, local transcription
and time-measure errors <1e-10.

The trajectory-window control uses a scalar 0.37. The deliberately different
spatial-window control has local w'=0.1 and w''=0.1. It changes the operator
by 2.83%-24.66% across the six cases. This verifies sensitivity to placement;
those percentages are NOT differences in a physical waveform.

## Results and retained failure

Original artifact: `data/derived/direct-wave-source-distribution-v1/`.
Five cases passed. The omega=-0.5,r=2 extrapolation change was 1.09165e-9,
above the fixed 1e-9 threshold, although its limiting error was 7.27591e-11.
The original overall `gate_pass=false` is retained unchanged.

`scripts/direct_wave_source_distribution_refine.py` reran only that case with
widths .001,.0005,.00025 at both 96 and 128 quadrature nodes. Its separate
artifact is `data/derived/direct-wave-source-distribution-refinement-v1/`.
Both orders pass the unchanged gate:

- Limiting relative error: 4.54719e-12.
- Extrapolation change: 6.82119e-11.
- Maximum quadrature-order change: 1.95321e-36 at the selected precision.
- Across the original six cases, literal/local transcription difference
  <=6.77395e-16 and time-measure difference <=3.51315e-16.

These are measured numerical differences, not rigorous error bounds.
The earlier two source-operator regression tests also pass. All processes
are terminal. No existing production source code or completed artifact changed.

## Reproduction and limitations

```sh
timeout 180s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_source_distribution_audit.py
timeout 180s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_source_distribution_refine.py
```

Both scripts refuse existing output folders. Use new versioned paths for a
repeat. Reports hash scripts, inputs, parent results and retained paper files.
`source_extracts.json` stores selected MathML excerpts, not complete multiline
equations in every case: equation IDs can cover only the final row of an HTML
equation group. The archived HTML/PDF remains authoritative; the full enclosing
table for equation 48 was inspected for the distribution written above.

This tests the passage from the original distribution to the integrated
operator rather than repeating only the existing R'' elimination test. It is
still a local implementation test against published GR, not an independent
physical source solver or a quantum-gravity constraint.

## Next bounded action

Use a separately assembled finite trajectory integral with direct unreduced
coefficients and independent radial data to test the combined normalization
and source integration on a common, resolved exterior interval. Compare the
same trajectory, mass, angular inputs and window, not different plunge models.
Treat the omitted start/near-horizon portions explicitly as unvalidated rather
than calling a truncated-interval check full waveform validation. Extend to
those portions only after the interval control succeeds. Keep the finished
frequency-resolution sequence and heavy-field correction tests closed.
The broad research goal remains active and no discovery is claimed.

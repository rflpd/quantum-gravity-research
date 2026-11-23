# Regular Near-Horizon Source

## Question

Can the source be evaluated without separately forming divergent coefficients
and vanishing radial waves? This is numerical preparation for a GR plunge
waveform, not an observational or quantum-gravity result.

## Construction

Write the ingoing radial solution as
`R = Delta^2 exp(-i k_H rstar) H`, keeping `gap = r-r_plus`
explicit and evaluating `Delta = gap*(r_plus-r_minus+gap)`.
The reduced source `Q0 R + Q1 R'` is rearranged into coefficients
`Q0 Delta^2` and `Q1 Delta`, without inverse powers of the gap.
The derivative factor is
`[4(r-1)-i k_H(r^2+a^2)] H + Delta H'` for mass M=1.
Implementation: `scripts/direct_wave_regular_source.py`.

## Checks Executed

- Two unit tests pass: 60 resolved-radius algebra comparisons and an
  independent 80-digit direct-expression comparison at gap 1e-30.
  The latter uses prescribed H=1, H'=0; it does not validate a physical tail.
- `scripts/direct_wave_regular_overlap.py` checks physical MST ingoing
  solutions for spin 0.7, frequencies -0.5, 0.5, 0.7, and 13 gaps per
  frequency from 1e-5 to 1e-2. Negative frequency uses both m and frequency
  reversed, followed by complex conjugation, as previously validated.
- Maximum old/new source discrepancy: 7.01e-12 relative, passing the
  predeclared 1e-8 overlap threshold. Both expressions share radial input;
  this is an algebra/implementation check, not independent physical evidence.
- At the smallest gap, substituting H=1, H'=0 produces relative local
  source errors 2.237e-5, 1.797e-5, 2.683e-5 respectively. At gap 0.01,
  these errors are 0.02249, 0.01803, 0.02719. The leading approximation
  alone therefore does not meet the 1e-8 local target in this tested range.

## Reproduction And Provenance

Run from the project root:

```sh
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_regular_source.py
timeout 60s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_regular_overlap.py
```

The second command creates an immutable output directory and must not be
rerun against that same existing directory. Results and input/script SHA256
hashes are in `data/derived/direct-wave-regular-overlap-v1/report.json`.
The radial implementation and installation provenance remain those documented
in the earlier pybhpt and piecewise-radial checks. No new external data used.
Both executed commands exited successfully; no batch job remains running.

## Next Decision

Derive a corrected expansion for H from the radial equation and validate its
order and error against these physical overlap values. Then use the explicit
gap source to quantify the late integral with phase and trajectory controls.
Do not infer an integrated error bound from the local errors above: strong
cancellation makes the weak negative-frequency coefficient especially sensitive.
No broad spectrum, complete waveform, new physics, or independently checked
significant discovery has been established.

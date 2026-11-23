# Horizon Series Validation

## Derivation

Starting from the same spin -2 radial equation used by the checked exterior
solver, set `R=Delta^2 exp(-i k_H rstar) H`. Put
`A=2 Delta' - i k_H(r^2+a^2)` and `K=omega(r^2+a^2)-am`.
The resulting polynomial-coefficient equation is

```text
Delta^2 H'' + Delta(2A-Delta') H'
 + [Delta A' + A^2 - 2A Delta' + K^2 + 2i Delta' K
    - Delta(8i omega r + lambda)] H = 0.
```

All coefficients contain a factor `x=r-r_plus`. Divide that factor out.
For the resulting coefficients a(x), b(x), c(x), expand H=sum h_n x^n
with h_0=1. The coefficient multiplying the next unknown h_(n+1) is
`(n+1)[n a_1+b_0]`. Solve sequentially, rejecting a degenerate denominator.
This determines coefficients from the radial equation, not a fit to MST.
Implementation: `scripts/direct_wave_horizon_series.py`.

## Executed Evidence

`scripts/direct_wave_horizon_series_gate.py` evaluated 306 combinations:
spin 0.7; frequencies -0.5, 0.5, 0.7; 17 gaps from 1e-5 to 0.1;
orders 0, 1, 2, 4, 8, 12. Compared the regular source with the physical
MST solution and its derivative, using the previously checked negative
frequency symmetry. Worst relative source errors across this grid:

| Order | Maximum relative error |
| --- | --- |
| 0 | 0.3093 |
| 1 | 0.04369 |
| 2 | 0.004495 |
| 4 | 3.874e-5 |
| 8 | 2.175e-9 |
| 12 | 9.513e-14 |

Two unit tests pass, including direct substitution of reconstructed R, R',
R'' into the original radial equation (three frequencies, three gaps) and
normalization/domain checks. This checks the transformed-equation algebra
through a separately expressed original-equation residual.
Output `data/derived/direct-wave-horizon-series-v1/report.json` retains all
306 rows and script/input SHA256 hashes, independently rechecked after the run.
No downloads or new observational data. All commands exited successfully.

## Reproduction

```sh
.venv/bin/python -m unittest discover -s tests -p test_direct_wave_horizon_series.py
timeout 60s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_horizon_series_gate.py
```

The gate refuses to overwrite its existing output directory. Use a new output
version for subsequent experiments and retain this report.

## Decision And Limits

The 12-term expansion passes the 1e-8 local source threshold in this sampled
overlap. It is a candidate near-horizon evaluator for these three frequencies
and spin, not a universal error bound or a proof for all frequencies/spins.
Very small gaps cannot be validated against ordinary radius-based MST by this
test. No rigorous remainder bound or integrated-tail error follows from it.

Next integrate with explicit gaps and this expansion below a checked join;
vary expansion order and join location, extend through the late window, and
retain trajectory/phase tolerance controls for the highly cancelled negative
frequency coefficient. This advances numerical GR prediction, not evidence
for quantum gravity. No discovery or complete waveform established.

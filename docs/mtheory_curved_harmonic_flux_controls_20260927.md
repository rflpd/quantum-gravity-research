# Curved Harmonic-Flux Control

This batch combines the two next omitted sectors in one explicit local model:

```text
internal space = S4_K x T3
F4 = f vol(S4)
```

The top form is closed and co-closed:

```text
dF4 = 0
d(*7 F4) = 0
```

The test adds the `S4` sectional curvature directly to the 11D Riemann tensor,
keeps the `T3` factor flat, and evaluates the Einstein and Gauss--Bonnet
Lovelock tensors on the same nine warped Kerr scalar-jet points. The three
trace blocks are external 4D, `S4`, and `T3`. With `q=f^2/2`, the flux trace
coefficients are `(-2,+2,-3/2)` for those blocks.

At each fixed `K`, only one global `lambda` and one nonnegative global `q` are
fit across all 27 trace equations. A bounded normalized curvature scan
`0 <= K <= 1` is then used; no point-by-point parameters are introduced.

## Result

For the canonical `b=1/sqrt(63)` control, the best fit is at the flat boundary:

```text
K = 0
q_flux_fit = 0.01606079739431236
relative residual = 0.8811176090576139
maximum residual = 2.0607128453606833
```

Positive internal curvature does not repair the coupled external, `S4`, and
`T3` traces in this control. The result is deliberately narrower than a
compactification no-go theorem: the internal shape equation, localized source
actions, warp backreaction, flux quantization and complete higher-curvature
terms are still open.

No black-hole solution, new force law or new physics is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_curved_harmonic_flux_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_curved_harmonic_flux_controls.py --verify
```

The report records exact input hashes, the three block traces, the bounded
201-point scan, and the replay result. The canonical build gave the values
above; independent headline checks should require `K=0`, positive `q`, and a
relative residual above `0.8`.

SHA256:

```text
script 4d2b5a50f112f580eef9d8b394cfe2d3409d49edb88f9f4c9b9db6236eb1c4e7
protocol dd9e0a10ca126b2acc6c5f5155f7f8b200f5b320a984908432a01ae89f65d96b
report 3576c51da7a363b9b7a6fd82aa2da36af66dac6719a77fc573c8483087dd02c6
```

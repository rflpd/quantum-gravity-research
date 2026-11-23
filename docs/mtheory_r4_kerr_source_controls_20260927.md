# Named R4 Kerr-Source Shape Control

The local exact product audit already validates the named on-shell
field-redefinition representative

```text
P4 = 32 (4 I1 - I2)
```

against the coefficients `9216` for a 4D constant-curvature block and
`80640` for a 7D block. This batch evaluates the same contractions on the
actual external Kerr Riemann tensor at the nine saved spin-`0.85` probes.

For a constant radion, the external source shapes enter as

```text
7 lambda GB4 + 21 gamma P4 + C = 0
```

after dividing by the common warp factor. `C` is allowed to be an arbitrary
constant, so it over-approximates all spatially constant internal curvature
and flux contributions. Set `lambda=1`; only the ratios `gamma/lambda` and
`C/lambda` are identifiable.

## Result

The global two-parameter fit gives:

```text
gamma_fit = -0.05802686189514196
relative residual = 0.2216281665137811
maximum residual = 1.6341828817076642
```

The constant-only baseline has relative residual `0.8693781391...`. Thus the
named R4 shape improves the global cancellation substantially, but it does not
cancel the source pointwise across the nine probes. This is a useful shape
constraint, not evidence of a new theory: the complete R4 metric variation and
the F4-dependent terms still matter.

## Decision

One named quartic curvature shape is not enough to repair the current
Gauss--Bonnet source in this local control. The result motivates the next
operator-level check, but it does not justify fitting a full 11D model from
this representative alone.

No black-hole solution, new force law or new physics is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r4_kerr_source_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r4_kerr_source_controls.py --verify
```

Exact product checks, build, replay, and the nine-point fit are recorded in
the JSON report.

SHA256:

```text
script 8020e740f2e483873f467e9d15694648b01389a0a52edbfb03efb2c18aeb60e4
protocol c049c5c21f8d23f5a452c19d9a21a3174de451711c4506bf972ae61d7b2ad456
report 1a16a3c8af67e48d420bcc86f706118f0092fffafde4471bdc57d9d536694a1e
```

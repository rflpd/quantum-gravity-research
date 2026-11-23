# R3F2 Curvature And Flux Scaling

This batch performs fresh sparse tensor contractions at three saved Kerr
probes and nine combinations of internal `S4` curvature `K` and flux
amplitude `f`:

```text
K in {0.5, 1, 2}
f in {0.7, 1, 1.3}
```

The expected relations are

```text
B21[5]  = 48 K f^2 GB4
B21[29] = f^2 B21[29](K=0,f=1)
```

## Result

The direct replay gives:

```text
maximum relative B21[5] error  = 9.303821e-10
maximum relative B21[29] error = 1.196363e-15
```

The `B21[5]` relation therefore survives independent curvature and flux
amplitude changes; it is not an artifact of choosing unit curvature and unit
flux. The `B21[29]` flat-branch scaling is also reproduced. The outer-probe
`B21[5]` error is the measured sparse/double-precision tolerance.

## Meaning

This strengthens the tensor-shape alignment used by the radion and
shape-modulus gates. It still does not determine a physical coefficient,
quantize the flux, solve 11D backreaction or complete the `R3F2` action.
No new physics or black-hole solution is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_parameter_scaling.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_parameter_scaling.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_parameter_scaling.py
c11b6228a4d10a0c2274659345bbfbac393296e2bb8f094da9406ca4c2ad2907
docs/mtheory_r3f2_parameter_scaling_protocol.json
329e9bcb916ae9bb09da8de762f3be3aac1294d1bd322a737de31e42c1e77d5a
data/derived/mtheory-r3f2-parameter-scaling-v1/report.json
96666ad055ae042144a3fa21dfea8985eb414a2e26c04078b11a5821d0c5c957
```

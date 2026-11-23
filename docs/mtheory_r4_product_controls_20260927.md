# Named 11D (R^4) Product Control

This batch replaces the toy Gauss–Bonnet operator with a named Riemann-quartic
representative from the 11D effective-action literature. The source is
[Bakhtiarizadeh, arXiv:1711.11313v2, Eq. (2.2)](https://arxiv.org/abs/1711.11313),
whose displayed representative is an on-shell field-redefinition basis:

```text
e^-1 L_R4 = 32 (4 I1 - I2)
I1 = R_abce R^a_d^c_g R^b_f^d_h R^efgh
I2 = R_abce R^ab_df R^cd_gh R^efgh
```

## Exact product contraction

For a 4D and 7D constant-sectional-curvature product, exact integer tensor
contractions give:

| block | `I1` | `I2` | `32(4 I1-I2)` |
|---|---:|---:|---:|
| 4D only, curvature `X=1` | 84 | 48 | 9216 |
| 7D only, curvature `Y=1` | 672 | 168 | 80640 |
| both, `X=Y=1` | 756 | 216 | 89856 |

The `X=Y=1` value equals `9216+80640`, and the mixed `X=2,Y=3` check equals
`16*9216+81*80640`; no cross term survives for this direct product.

## Radion scaling

With

```text
G11 = exp(2a phi) g4 + exp(2b phi) h7
2a + 7b = 0
```

the reduced representative is

```text
L_R4 = gamma [9216 exp(21b phi) X^4
              + 80640 exp(-15b phi) Y^4]
```

The constant-radion source in this constant-curvature control is

```text
gamma*b [193536 X^4 - 1209600 Y^4]
```

The external exponent is `21b`, not `7b`: the named operator is quartic in
curvature, whereas the earlier toy Gauss–Bonnet term is quadratic. For a
general external reduced invariant `P(x)`, its pairwise source difference is

```text
21 b gamma [P(x_i)-P(x_j)]
```

so constant internal terms cannot cancel a spatially varying external
invariant pointwise.

## Decision

This confirms that the qualitative omitted-radion obstruction survives for one
explicit 11D (R^4) representative: internal curvature alone cannot remove a
varying external higher-curvature source everywhere. It is not a no-go theorem
for M-theory. The cited operator is fixed only in an on-shell
field-redefinition basis; the calculation omits the (F_4)-dependent
higher-derivative sectors, flux backreaction, shape moduli, localized sources,
and the full internal field equations. The formal external invariant `P` is
not identified with the saved Kerr Gauss–Bonnet samples.

The current 4D black-hole model remains phenomenological. No coupling or
horizon quantity is promoted to an 11D prediction.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r4_product_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r4_product_controls.py --verify
```

Both build and replay passed with NumPy 1.26.4 and SymPy 1.12.

SHA256:

```text
script 545f339306ac9b23d826424ef0c57351acddc141ed690ec6aa54b8fc3bb641a6
protocol ce5801b59a524c83059b67d1cb51581613757bb0a7b478feb0ed1bc765a6b610
report 7c69e8581ad084401ae5ae6c04f86074475af7d9f6f38d35dfe7761d1b6c7aa0
```

## Next gate

Add the cited operator’s (F_4)-dependent higher-derivative terms in a
restricted covariantly constant-flux control, then derive the flux, radion and
internal Einstein equations together. Do not use the (R^4)-only result as a
complete 11D compactification.

# R3F2 S2 x S2 Shape Gate

The Lorentzian `S2 x S2 x T3` Kerr control supports a direct internal-modulus
test. At the reference point `Y1=Y2=f=1`, the mixed term obeys

```text
B21[5]_a + B21[5]_b = 16 GB4
```

For uniform internal scaling, the external Gauss-Bonnet density has exponent
`+7`, while the mixed `R3F2` term has exponent `-3`. The conditional radion
match is therefore `c5/lambda=7/48`.

## Shape modes

The symmetric volume-preserving mode uses metric log-scales
`(1,1,-4/3)` for `(S2a,S2b,T3)`. Its exponents are:

```text
GB4            : 0
B21[5]_total   : -10
B21[29]       : -8
```

Fitting the resulting source with `8*B21[29] + constant` gives:

```text
relative residual = 0.12440324397500399
maximum residual  = 2.406647747815372
```

The antisymmetric mode `(1,-1,0)` has zero external source at the symmetric
reference point: the two sphere contributions cancel, the fixed-coordinate
flux norm is unchanged, and the external Gauss-Bonnet density is invariant.

## Meaning

The symmetric `12.44%` residual agrees with the earlier `S4 x T3` restricted
shape gate. This strengthens the conclusion that the residual is not specific
to the single-sphere product normalization. It remains a restricted product
test, not a no-go theorem or a new-physics result.

## Reproducibility

```bash
python3 scripts/mtheory_r3f2_s2s2_shape_gate.py
python3 scripts/mtheory_r3f2_s2s2_shape_gate.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_s2s2_shape_gate.py
ee56d8c142f54c2049a5b967b1fc2a6caea79e8abea84874c431748afeb17911
docs/mtheory_r3f2_s2s2_shape_protocol.json
79cc42ad79417a803907493a9500241814da72a40ae0f57a3daa58c8c52e4f5f
data/derived/mtheory-r3f2-s2s2-shape-v1/report.json
4029d81c864ef4c434d6fefc1138726eb794863e2980cf0b80a25dbfb7effc2a
```

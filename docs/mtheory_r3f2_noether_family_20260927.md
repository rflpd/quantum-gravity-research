# Sourced R3F2 Noether Family Gate

The local basis contains the 30 `B21` contraction patterns from Hyakutake's
linear-in-(F) Noether analysis. The source equation in section 4 does not
give a complete physical coefficient vector, but it does impose an affine
family of relations. The three relations relevant to the external Kerr shape
are:

```text
c5  = b5
c29 = -b30/2
c30 = b30
```

The extracted TeX source is recorded by hash in the protocol; the primary
source is <https://arxiv.org/abs/hep-th/0703154>, section 4, equation
`(result)`. The same paper states that cancellation at order `F^2` and the
`DF` sector must still be investigated, so these are provenance constraints,
not a completed action.

## Kerr shape consequence

On the nine verified Kerr probes:

```text
B21[29] = 2 B21[30]
```

Therefore the sourced combination

```text
-1/2 B21[29] + B21[30]
```

cancels to a maximum absolute value of `9.99e-16` on the flat branch and
`5.00e-16` on the curved branch after internal-only subtraction. The allowed
partial external family consequently has:

```text
flat Kerr x T7:       rank 0
curved Kerr x S4 x T3: rank 1, only b5*B21[5]
```

This rules out using an independently fitted `B21[29]` coefficient to repair
the shape residual within the sourced linear-in-(F) family. It strengthens the
case that the omitted completion or omitted fields must supply the remaining
source, but it does not rule out the completed M-theory action.

## Reproducibility

```bash
python3 scripts/mtheory_r3f2_noether_family_controls.py
python3 scripts/mtheory_r3f2_noether_family_controls.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_noether_family_controls.py
3eba8db6205ed3bb37a2622c5ec439d2dd5fde67ac23d4841250d44f4c83f5fc
docs/mtheory_r3f2_noether_family_protocol.json
954114fe250d27e8dd986fc45f2af57fb6aaa55d91b312ddb3a3ad38fff1b5f2
data/derived/mtheory-r3f2-noether-family-v1/report.json
d22677d1a457e7c561497646497538a8d30b2a2af318b0eb7e35b6f5759428a4
```

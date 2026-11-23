# Sourced R3F2 Shape Gate

The earlier shape gate allowed an over-permissive fit with
`8*B21[29] + constant`. The sourced linear-in-(F) Noether family instead
imposes

```text
c29 = -b30/2
c30 = b30
```

and the Kerr control obeys `B21[29]=2*B21[30]`. The allowed cubic direction
therefore cancels, leaving only a constant for the restricted shape fit.

## Result

With the radion-matching target `10*(7/144)*B21[5]`:

```text
sourced legal fit residual       = 0.8693781394354901
over-permissive diagnostic fit   = 0.124403243975004
```

The `86.94%` residual is the result after applying the published coefficient
relations, not after fitting an arbitrary (B_{21}[29]) coefficient. This is a
stronger rejection of the partial scalar rescue on this control.

## Meaning

The result does not reject M-theory or the completed action. It says that the
known linear-in-(F) Noether family cannot close the radion-matched shape
equation by itself. The missing `O(F^2)`, `DF` and metric-variation sectors are
not optional for a faithful dynamical test.

## Reproducibility

```bash
python3 scripts/mtheory_r3f2_noether_shape_gate.py
python3 scripts/mtheory_r3f2_noether_shape_gate.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_noether_shape_gate.py
0d329710d8f4718f0dbea61177a345093b8cc7ec906ff07c98a1128077b31fa4
docs/mtheory_r3f2_noether_shape_protocol.json
1479c05d1d9dfa6408957644eaa754f52c1647e2a0b1b744591d8db2314ca81e
data/derived/mtheory-r3f2-noether-shape-v1/report.json
2b78c19f240b6fb930ab8802a44ceadf8da366be69bfe0a89ce0e547727a2f04
```

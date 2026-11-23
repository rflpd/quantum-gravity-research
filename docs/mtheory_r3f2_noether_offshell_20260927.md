# Off-Shell Sourced R3F2 Density Control

The on-shell Kerr probes are Ricci-flat, so they can hide density directions
that reappear when Ricci curvature is turned on. This control evaluates the
full sourced linear-in-`F` Noether coefficient family on the local product

```text
M4 = S2(x1) x S2(x2),     internal = S4(y) x T3,
F4 = vol(S4),             y = 1.
```

The internal-only value at `(x1,x2)=(0,0)` is subtracted from every family
column. The exact four-dimensional Gauss--Bonnet density on this product is
`GB4 = 8*x1*x2`. The mixed published contraction has the distinct shape
`B21[5] - baseline = 192*(x1^2+x2^2)`.

## Result

Across ten saved curvature controls, the entire published linear-in-`F`
coefficient family has response-matrix rank `2`. Its least-squares fit to the
`GB4` cross-shape leaves the following relative residuals:

```text
sourced family only       = 0.5036722122936818
sourced family + constant = 0.5035088149780134
```

The control asserts both residuals remain above their declared rejection
thresholds. The direct shape identity explains the obstruction: the available
mixed term is a sum of squared factor curvatures, whereas `GB4` is their
cross-product.

## Meaning

This is a stronger off-shell density-shape boundary than the Ricci-flat Kerr
test, but it is not a no-go theorem for M-theory or for a completed action. It
does not vary the metric, include the missing `O(F^2)` or `DF` sectors, perform
field redefinitions, impose flux quantization, or solve a global
compactification. Those are the next legitimate completion routes. No new
physics claim is made.

## Reproducibility

```bash
python3 scripts/mtheory_r3f2_noether_offshell_controls.py
python3 scripts/mtheory_r3f2_noether_offshell_controls.py --verify
```

The JSON report stores the full control values, free-parameter basis, rank,
fits, software versions, and file hashes.

Verified hashes:

```text
scripts/mtheory_r3f2_noether_offshell_controls.py
f2350e330b260c87f593687fcdb0f2962c752ab4754f5b9d7fb458bb91cd15f6
docs/mtheory_r3f2_noether_offshell_protocol.json
3e1721aeca15df30c2a470339bf68a36560268166cdc2c001300de0e881f4e7f
docs/mtheory_r3f2_noether_family_protocol.json
954114fe250d27e8dd986fc45f2af57fb6aaa55d91b312ddb3a3ad38fff1b5f2
data/derived/mtheory-r3f2-noether-offshell-v1/report.json
5fb6d481c9bcf75131b70cfdba045589b7648c90d44a88d6d0659edb623ddfb1
```

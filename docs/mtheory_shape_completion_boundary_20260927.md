# Curved-Flux Completion Boundary

Three independently verified controls now delimit the current curved-flux
route:

1. On harmonic `S4 x T3` flux, the known `(DF)^2 R^2` and `(DF)^4` sectors
   vanish because `DF4=0`.
2. In the named pure-curvature `R4` product representative, the external
   term is independent of a volume-preserving internal `S4/T3` shape and
   supplies no varying shape source.
3. The partial no-derivative `R3F2` sector can match the radion source through
   `B21[5]`, but its shape-modulus gate leaves a `12.44%` residual even with
   the remaining cubic shape and an arbitrary constant.

## Boundary

The scalar-only curved-flux rescue is therefore not closed by the currently
known sectors. A successful continuation must derive or source the
form-dependent no-derivative completion and/or include the omitted moduli and
flux backreaction, then vary the full flux, shape and metric equations
together.

This is a route-selection result, not a no-go theorem for M-theory. The pure
`R4` statement is tied to one on-shell product representative, and the shape
gate uses one homogeneous `S4/T3` control rather than the full 27-modulus
compactification. No coefficient was guessed and no new physics was claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_shape_completion_boundary.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_shape_completion_boundary.py --verify
```

Verified hashes:

```text
scripts/mtheory_shape_completion_boundary.py
2cf967c89a48fde8576b48489068be7553ec5709c50a3b9bd03ecbee76ae36a0
docs/mtheory_shape_completion_boundary_protocol.json
f67d5c00b72819a1e420fd22bc11a58bbf6348655628e35ff3d77ce0a32480d5
data/derived/mtheory-shape-completion-boundary-v1/report.json
8505308b7bd25bbde4cf6e1e5e4fd6e731f36e3f5f07d7b76526b2a80ee43226
```

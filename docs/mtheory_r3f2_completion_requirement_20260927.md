# R3F2 Completion Requirement

The partial `R3F2` shape gate does not identify a missing operator. It does,
however, let us state the requirement any omitted completion must satisfy.

At unit internal curvature and flux, the radion gate fixes
`c5/lambda = 7/144`. On the nine saved Kerr probes, the target internal-shape
source is therefore:

```text
target = 10*(7/144)*B21[5]
```

The currently available cubic shape is projected as `8*B21[29] + constant`.
`B21[30]` is proportional to `B21[29]` on this product, so it adds no new
shape direction. The minimum omitted contribution is retained with the sign
convention:

```text
required_completion = target - known_projection
```

## Result

```text
relative L2 requirement       = 0.124403243975004
relative maximum requirement  = 0.09812583165171669
maximum absolute requirement  = 2.406647747815942
```

The residual is orthogonal to both fitted known-basis columns to floating-point
precision. It is therefore the part that cannot be removed by retuning the
remaining cubic shape or an arbitrary constant on this control.

## Meaning

This is a falsifiable target for a future sourced or derived completion: after
the same reduction and metric variation, its omitted sectors must reproduce the
recorded signed probe pattern, subject to the conventions and truncation stated
in the protocol. It is not evidence that such a completion exists, and it does
not determine an operator or coefficient. The full compactification, flux
backreaction and complete supersymmetric action remain open.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_completion_requirement.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_completion_requirement.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_completion_requirement.py
c58875e012ca297142f6982b3594d2580e4fb32cac6fa4e9b217310d51599bdc
docs/mtheory_r3f2_completion_requirement_protocol.json
517954999609c849a720bbf722351c5d9af2d5f66affcfa8d97b9e8c6f689bab
data/derived/mtheory-r3f2-completion-requirement-v1/report.json
5a95d44d3951bd3ebccb40ed191131edeeffae2d408be58b5676fcd37b3dfeec
```

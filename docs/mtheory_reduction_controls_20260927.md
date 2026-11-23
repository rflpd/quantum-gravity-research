# 11D Reduction Controls

This is the first bounded batch of the String/M-theory branch. The current
4D scalar-Gauss-Bonnet model remains the numerical branch; this work tests
whether its field content could arise from an 11D parent. It does not derive
the current curvature coupling or claim a consistent 4D truncation.

## Circle Reduction

For the 11D metric ansatz

```text
ds11^2 = exp(-2 phi/3) ds10,string^2
         + exp(4 phi/3) (dz + C1)^2
```

a direct symbolic Ricci calculation with a varying phi and zero KK vector
gives

```text
sqrt(|G11|) = exp(-8 phi/3) sqrt(|g10|)
R11 = exp(2 phi/3) [14/3 box(phi) - 16/3 (d phi)^2]
```

After integrating the box term by parts, the scalar sector becomes

```text
sqrt(|g10|) exp(-2 phi) [R10 + 4 (d phi)^2]
```

up to a boundary term. This is an exact symbolic control for the restricted
metric sector, not a full reduction of the 11D three-form or Chern-Simons
term. The result identifies the circle scalar as a radion/dilaton candidate,
not automatically as the current 4D scalar `theta`.

## Four-Dimensional Inventory

For a simple T7 product inventory, before fluxes, gauging or consistent
truncation:

| Source | 4D content |
| --- | --- |
| 11D metric | 4D metric, 7 KK vectors, 28 internal metric components |
| Internal metric split | 1 breathing scalar plus 27 shape moduli |
| 11D C3 | 1 three-form, 7 two-forms, 21 vectors, 35 scalars |

The scalar-only candidate keeps only the 4D metric and one breathing scalar.
That truncation is not established. It requires zero or consistently
constrained fluxes, stabilized/constant shape moduli, no sources for omitted
fields, a compactification geometry that admits the truncation, and preservation
under higher-derivative corrections.

The component count is a T7 ledger, not a claim that T7 is the desired compact
space. Sphere reductions and other geometries can be consistent in special
gauged-supergravity sectors, but their retained fields and potentials differ.

## Decision

The current scalar model can continue as a phenomenological 4D EFT, but it
cannot yet be called an 11D-derived model. The next theoretical gate is to
derive the curvature-correction operator matching and test whether setting the
omitted fields to zero solves their equations. In particular, a term named
`theta*Gauss-Bonnet` is not enough: we must match the reduced equations,
normalization, boundary terms, and source conservation identity.

If omitted fields are sourced, the current scalar-only model becomes a proxy
rather than a controlled compactification. That would be a useful falsification,
not a failure of the broader research goal.

## Verification

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/mtheory_reduction_controls.py --verify
```

Build and replay passed with SymPy1.12. SHA256:

```text
script cc4f48059cd926bd339ad9ce05e2e628017ccd643463b2f46b43665542843871
protocol 0f2d4b55737ca9e50010287d7b65b4871fdaeeb9f1b11ff884a0594580345d19
report e051a71c2934d7019cead027b1f3dffed040a8395d9662717101d69754840c25
```

No new physics, black-hole observable, quantum-gravity solution or GR/quantum
bridge was established.

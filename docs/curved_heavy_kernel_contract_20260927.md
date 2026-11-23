# Curved Heavy-Field Kernel Source Gate

This batch tests whether published massive-field calculations supply the
missing input between the completed flat-space heavy-field audit and a
black-hole perturbation calculation.

## Target

The desired object is a renormalized, causal, finite-mass stress response

```text
delta<T_ab(x)> / delta g_cd(x')
```

for a specified quantum state on a black-hole background, including contact
terms, conservation/gauge identities, horizon and infinity conditions, and a
controlled large-mass limit. A static expectation value `<T_ab[g]>` is useful
for semiclassical background backreaction but is not this retarded kernel.

## Frozen Reading Set

1. Matyjasek--Tryniecki, arXiv:0901.2746v1: next-to-leading DeWitt--Schwinger
   stress tensor in Schwarzschild, including `a3` and `a4` contributions and a
   local backreaction construction.
2. Belokogne--Folacci, arXiv:1404.7422v3: analytic large-mass stress tensors
   for scalar, Dirac and Proca fields in Kerr--Newman, with Schwarzschild,
   Reissner--Nordstrom and Kerr limits.
3. Taylor--Hiscock--Anderson, arXiv:gr-qc/9911119v1: first-order
   semiclassical Reissner--Nordstrom backreaction sourced by a massive scalar
   in the DeWitt--Schwinger approximation.

The PDFs are retained only for source verification. Their presence does not
mean that their approximations are exact or that a QNM result is available.

## Gates

- Record the source equations and field/state/large-mass assumptions.
- Separate local expectation values and reduced-order background corrections
  from retarded two-point response.
- Check whether any paper supplies a physical gravitational perturbation
  kernel, rather than a test-field QNM on an already modified metric.
- Only if the answer is positive may a later batch implement a response
  projection. Otherwise retain the papers as a validated local-background
  branch and keep the physical QNM shift null.

No coefficients will be guessed, no arbitrary frequency shift will be fitted,
and no static stress tensor will be relabeled as a discovery or a dynamical
black-hole prediction.

## Reproducibility

```bash
python3 scripts/audit_curved_heavy_kernel_sources.py --fetch-sources
python3 scripts/audit_curved_heavy_kernel_sources.py
```

The acquisition ledger stores URLs, versions, byte counts, hashes and local
limitations. A later formula audit must cite the local PDF hash and equation
location.

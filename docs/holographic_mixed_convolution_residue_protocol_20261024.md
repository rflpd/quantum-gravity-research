# Supplemental common-residue accuracy check

2026-10-24, after the convolution pilot passed all7gates and before
evaluating this supplemental check. The FFT and tiled references reuse
the same binary64 explicit residue and crossing prefactors. Their
agreement cannot detect a shared error in those components. The two
synthetic cases can have large channel values, so small normalized
differences alone do not establish absolute accuracy.

For each of the8saved large-grid log pairs, independently evaluate the
three explicit residue contributions at60and90digits:

```
P(LV), exp[D(LU-LV)] P(LU), exp[D LU] P(LV-LU),
P(L)=2D^2[L coth(L/2)-2], D=3/2, P(0)=0.
```

Start from the exact represented binary64 input logs, then perform all
transformations at the specified precision. Compare the finite binary64
contributions used by the existing adapter against these values. Save
absolute and normalized discrepancies for individual contributions and
their compensated total. Require60/90digit relative agreement below1e-40
with scale1+|value|. Flag absolute discrepancy above1e-8 as a limitation
of that component; it is not by itself a bound on total F1 error or a
failed original normalized gate.

This is a measured higher-precision comparison, not outward interval
certification. It neither changes the original pilot nor computes an
independent complete high-precision large-lattice value. Preserve the
common-mode limitation even if all sampled residues agree closely.
Write residue-audit.json beside the retained convolution outputs, with
source/script/protocol hashes; refuse overwrite. No F1 quadrature runs.

# Sourced Scalar WKB Response Control

This bounded calculation propagates the pinned Matyjasek--Tryniecki static
Schwarzschild background through a massless, minimally coupled scalar
test-field potential. It is a finite-`ell` response control, not a
gravitational perturbation calculation.

## Source And Metric

The source is arXiv:0901.2746v1, Eqs. (28)--(32), with the published period
check from Eq. (37). Set `M=1`, `eta=xi-1/6`, and use the previously pinned
`m^-2` and `m^-4` metric corrections:

```text
F = f + a f1,       N = f + a n1,       f=1-2/r
```

where `a=e=epsilon/(pi*m^2)` for the `m^-2` branch and
`a=u=epsilon/(pi*m^4)` for the `m^-4` branch. The correction functions are
transcribed in the executable and are hash-linked to the source and earlier
geometric controls.

## Scalar Probe

For `ds^2=-N dt^2+dr^2/F+r^2 dOmega^2`, define
`dr/dr*=sqrt(NF)`. The massless scalar radial potential is

```text
V(r) = N*ell*(ell+1)/r^2 + (1/(2r))*d(NF)/dr.
```

At the unperturbed peak `r0`, the script computes the first-order peak shift
and applies the standard first-barrier WKB relation

```text
omega^2 = V_peak - i*(n+1/2)*sqrt(-2*d^2V/dr*^2 at the peak).
```

All quantities are expanded linearly in the symbolic source parameter. The
report compares the finite-`ell` WKB coefficient with the independent
photon-orbit/eikonal coefficient already saved for each heavy-field order.

## Boundary

This is a scalar test-field proxy. It does not include metric perturbations,
the retarded stress-tensor kernel, state dependence, particle creation,
gravitational gauge constraints, or global ingoing/outgoing boundary
integration. Therefore `physical_gravitational_QNM_shift` remains null and no
new-physics claim is made. The WKB baseline is a method control, not an
observational prediction.

## Reproducibility

```bash
python3 scripts/matyjasek_scalar_wkb_controls.py --run
python3 scripts/matyjasek_scalar_wkb_controls.py --verify
python3 -m unittest discover -s tests -p 'test_matyjasek_scalar_wkb_controls.py' -v
```

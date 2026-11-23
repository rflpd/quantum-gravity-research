# Schwarzschild RSET Local Control

This bounded calculation transcribes the first-order (`m^-2`) Schwarzschild
renormalized stress tensor in Matyjasek--Tryniecki, arXiv:0901.2746v1,
Eqs. (7)--(9), and checks identities that can be verified without solving a
new semiclassical geometry.

Set `z=r/M` and `eta=xi-1/6`. After removing the common positive factor
`M^2/(32*pi^2*m^2*r^8)`, the three mixed components are transcribed exactly
from the source as `A=T^t_t`, `B=T^r_r`, and `C=T^theta_theta=T^phi_phi`.

For Schwarzschild `f=1-2/z`, the mixed-tensor conservation identity is

```text
B' + f'/(2f) (B-A) + 2/z (B-C) = 0.
```

Regularity at the horizon requires `A(2)=B(2)`. Both checks are performed
symbolically for arbitrary `eta`. The source's published surface-gravity
correction is also evaluated at minimal coupling `xi=0` and conformal
coupling `xi=1/6`.

## Scope Boundary

Passing these identities validates the local source transcription and its
background stress-tensor structure. It does not derive a retarded
stress-response kernel, vary the tensor around a time-dependent perturbation,
or compute a gravitational QNM shift. The DeWitt--Schwinger branch remains a
large-mass/local approximation and omits nonlocal particle creation.

## Reproducibility

```bash
python3 scripts/matyjasek_schwarzschild_rset_controls.py --run
python3 scripts/matyjasek_schwarzschild_rset_controls.py --verify
```

The report records the source PDF hash, equation mapping, exact symbolic
residuals, coupling signs, and software version.

Result: the conservation residual and horizon mismatch are both exactly zero.
The report status is `SOURCED_SCHWARZSCHILD_RSET_IDENTITIES_PASS`.

The executable control and saved JSON report carry the pinned hashes for the
contract, source PDF, upstream evidence, configuration, and script. The
contract intentionally does not reproduce its own hash, avoiding a circular
metadata dependency.

# Source-Supported Flux Profile Control

This batch tests the next escape route after the flat-
`T7` source-free Fourier obstruction: allow an explicit source current for a
nonconstant internal 4-form profile.

The control is

```text
F4=(f0+f1 sin(k y0)) dy0^dy1^dy2^dy3
```

It obeys Bianchi because the varying leg is already present in `F4`, while
the Maxwell equation has the explicit source

```text
J7=d(*7 F4)=f1 k cos(k y0) dy0^dy4^dy5^dy6.
```

The exact torus averages are

```text
<f^2> = f0^2 + f1^2/2
<J7> = 0
<|J7|^2> = f1^2 k^2/2.
```

Thus `f1 != 0` is a genuinely source-supported profile, while its integrated
four-dimensional stress enters this product truncation only through one global
nonnegative amplitude `q=<f^2>`. It cannot be made to vary with the Kerr
radius without adding external-coordinate dependence and the corresponding
fields.

## Trace Result

Using the same nine Kerr radion-jet points as the EH+GB control, fit only
`lambda` and one global nonnegative internal-flux amplitude `q` to both block
traces. The canonical `b=1/sqrt(63)` control gives:

```text
q_fit = 0.13467540294725205 > 0
relative residual = 0.7769938189827587
maximum residual = 2.793748081371079
```

The fitted positive `q` can be represented by a nonconstant profile, for
example `f0=0`, `f1=sqrt(2q)`, `k=1`. That profile therefore does not fail
because the source sector was artificially restricted to constant flux; the
global source-supported zero mode still fails the coupled traces.

## Decision

This rejects one explicit source-supported product profile as a repair of the
warped Kerr jet. It does not reject localized branes, curved compact spaces,
warp backreaction, shape modes or the full 11D equations. The next meaningful
gate is to construct one of those sectors explicitly and include its metric
and source stress together, rather than adding an unconstrained stress term.

No black-hole solution, new force law or new physics is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_flux_source_profile_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_flux_source_profile_controls.py --verify
```

The build and replay use SymPy for the exact profile averages and NumPy for
the global trace fit. An independent JSON headline check also confirmed the
zero-mean current, positive canonical `q`, and residual threshold. Hashes are
recorded in the JSON report.

SHA256:

```text
script f6e56da9e8574663e89562a4b3c22f96401c855969ea968d85c6e79b42ccbd8d
protocol 97ce82ccb6434d300c9a803b21660d77bc8f49784f8e4f53fadf21698383addf
report 90aa62ae9863a26a4c59e5f25c20fdc55764b8956ca81fc7232bebe578bea65e
```

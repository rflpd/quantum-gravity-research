# Support-Restricted Unprojected Spectral Refinement

October4,2026, after the preserved v1 failure. The physical source, fold
points, sign, tensor identity, accuracy thresholds and claim ceiling are
unchanged. V1 resolves low moments but fails the field, modal and FFT
refinements. Source differentiation amplifies high-frequency truncation.
The initial2048-grid unit test passes; its1024 predecessor failed the
1e-7 moment tolerance with1.2693e-7. That was a pre-report development test.

## Independent Moment Representation

Restrict the chiral integral to its actual bounding rectangle:
u in[atan2.4,atan3.6],v in[atan(-1.6),atan(-.4)]. The compact bump and all
derivatives vanish at these limits. Uniform trapezoids can therefore be
evaluated without integrating almost-empty full tori. Keep the exact
same f=4cosu cosv jP exp(3i(u+v)). Evaluate positive-frequency moments
through a long-double Bluestein convolution in each coordinate:

```text
sum_j f_j exp(2ik(a+h j))
=exp(2ika+i h k^2) sum_j [f_j exp(i h j^2)] exp(-i h(j-k)^2).
```

Transpose to B[P,Q], including each start-coordinate phase, and multiply
by du dv. This is quadrature of the same Fourier moments, not a window,
angular average, extrapolation or changed source. Test the convolution
against direct finite discrete sums before relying on it.

Use grid pairs2048x4096 and4096x8192, square cutoffs1024,2048,3072,4096.
Retain long-double input/FFT/sums and28FFTworkers/atmost5fieldworkers.
Check original low/mid direct moments and selected higher moments with
separately refined plane quadrature where needed. All original1e-5
nonzero,1e-8zero and1e-10shell thresholds remain. An unresolved refinement
is a failed gate, not evidence for a physical anomaly. Preserve failures.

Supplement the local tensor comparison with initial ADM constraints in
the conformal representative h=-kqg, k=3/sqrt2 (perG). At t=0,

```text
Ett/k=A/2[A qrr+(1/r+2r)qr+qphiphi/r^2-2q], A=1+r^2,
Etr/k=(qtr-r qt/A)/2, Etphi/k=qtphi/2.
```

These require q and its first time derivative only; qtt is eliminated
using the scalar equation. Compare to kH_tmu/2, with an independently
derived spatial curvature/momentum expression. This identifies missing
initial constraint data, not the unique metric, full cut or entropy.

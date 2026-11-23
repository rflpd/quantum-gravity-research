# Sourced weak pairing: finite boundary term retained

## Reproducible evidence

Report: `../data/derived/holographic-bulk-sourced-weak-v1/report.json`.
SHA256: `62512404838adb3b696bcc754f17e0c513d30695eec0c0f50a7568c958159bb2`.
All 10 preregistered gates pass; a fresh complete replay matches; all nine
input hashes match. Six focused tests pass, including the supplemental
exact angular/radial UV moments. All production/replay/test sessions exited
normally; both internal review agents completed and were closed.
No full-suite run is claimed.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_sourced_weak.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_sourced*.py' -v
```

Protocol: `holographic_bulk_sourced_weak_protocol_20261013.md`.
Derivation and analytic reviews: `holographic_bulk_sourced_weak_argument_20261013.md`.

## What changed

The decaying SOURCED metric now has a checked action pairing with a
trace-free Dirichlet probe, not merely a pure-gauge cancellation check.
At finite heat width it equals the independently calculated scalar
response with normalization Gbar=G/(sqrt(2)*pi). Differentiation of the
metric tail and radial quadrature give errors <=5.384e-10 and2.114e-13
respectively in the tested cases.

The canonical radial-cutoff derivative pairing differs from the scalar
radial prescription by a surviving Green endpoint:

    H_epsilon ->3*p^2/(64*pi).

Restoring it gives the already derived scalar heat/radial finite conversion
B_TF=(6L-5)*p^2/(128*pi), L=log(2)+EulerGamma/2. Omitting it gives
(6L+1)*p^2/(128*pi). Both predictions were fixed before production.
This is a boundary-accounting result, not evidence for new physical laws.

Max errors normalized by p^2:

- Finite-cutoff gravitational Green identity: 1.552e-10.
- Heat gravity/scalar agreement: 2.776e-17.
- Finest endpoint-limit prediction: 2.942e-8.
- Finest raw finite-part prediction: 1.874e-8.
- Finest endpoint-restored finite-part prediction: 1.068e-8.

Actual preparation Fourier weights at three momenta agree between source
grids to relative error <=5.052e-13. This grid check alone does not prove
an inverse-transform limit. The companion analytic uniform bound
|H_epsilon(p)|<=constant*p^2 does: for the EXACT compact smooth source,
the endpoint converges in polynomially weighted Fourier L1/L2, hence all
finite C^k/H^k norms. For fixed symmetric trace-free polarization E,
its gravity-normalized real-space density is

    -3*sqrt(2)/64 * E_ij * partial_i partial_j J.

The mode-aligned polarization instead gives the corresponding Laplacian.
Neither is a proof of convergence of the entire sourced gravitational
functional. No finite-mode quadrature is being used as a smooth source
in the analytic domination argument.

## Reviews and limits

Mill (01a13537-8e15-7300-81dd-4dc191a7715e) checked signs and normalization;
Parfit (01a1353b-d8f8-7211-9013-c5cd2671688b) checked uniform domination and
source/polarization scope. These are internal analytic AI reviews only.

The truncated REMAINDER action is not automatically the physical action
at a new Dirichlet wall. Intrinsic slice curvature drops only from the
integrated unweighted gravitational action with proper tangential support.
The source/reference action cannot inherit that simplification by fiat.

Next: trace-sector sourced action and its endpoint/normal-jet contributions
at fixed wall; then assemble the common renormalized weak functional with
one declared regulator order. Full state matching, actual published
modular/QES surface contribution and full order-G entropy remain open.

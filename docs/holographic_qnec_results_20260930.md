# Holographic entropy response and finite shell width

September 30, 2026. The first-order calculation is complete and replayed
exactly. It reproduces a published thin-shell benchmark and independently
checks a locally derived smoothing relation and edge scaling. This is a
consistency result within leading large-c holography, not established new
physics, a complete string model, or evidence for many-worlds.

## Result

For the conventions in [the frozen protocol](holographic_qnec_protocol_20260930.md),
q is the zero-amplitude derivative of the normalized QNEC gap. Linearity
in the ingoing mass profile M(v) predicts

```text
q_M(t,l) = integral M'(u) F_s((t-u)/l) du.
```

F_s is the positive sharp-shell kernel, with s selecting the inward or
outward null displacement of the left interval endpoint. Hence positive
shell density implies nonnegative q at this order. Direct differentiation
of the bulk geodesic first variation agrees with this independent
convolution to at most 1.81e-14 in error divided by 1+abs(q).

For M(v)=[1+tanh(a v)]/2, A=a*l and z=a*(t-l/2), the edge predictions are

```text
q_in/sqrt(A) -> (1/2) integral_0^infinity sech^2(z+w^2) dw,
A^(3/2) q_out -> (1/2) integral_0^infinity w^4 sech^2(z+w^2) dw.
```

Neither powers nor coefficients were fitted. At A=1024 the largest leading
relative error over z=-1,0,1 and both directions is 0.810%. The derived
first inward correction improves all three inward cases. At z=0 the
leading coefficients are 0.476390735305376 and 0.179806796828984;
independent 60-digit quadrature confirms them within 1.94e-16 relative.

## Controls and provenance

The independent moving-boundary thin-shell calculation agrees with the
published kernel within 8.33e-10 in double precision and 3.12e-61 using
the elementary primitive and 60-digit differentiation. Thermal and vacuum
saturation, Fefferman-Graham stress normalization, wrong-sign controls,
quadrature refinement and independent finite differences pass. There are
13 frozen gates; 17 selected holographic tests passed in the original run.
Exact whole-report replay was repeated successfully on resumption.

Pinned primary sources: [1901.04499v2](https://arxiv.org/pdf/1901.04499v2)
and [2412.13256v2](https://arxiv.org/pdf/2412.13256v2), totaling 2,806,374
PDF bytes. Their established subject is holographic entropy-energy
relations; our calculations do not establish priority. Locally inspected
PDF equations contain a sign/normalization inconsistency with the checked
conventions, as recorded in the protocol. These are not author-confirmed
errata or refutations of the papers.

Authoritative report: `data/derived/holographic-qnec-v1/report.json`.
SHA256: `1e0936d8cb7ca55832a38d468401cf136428fabf75b1161104c8f129fe623c8d`.
It pins scripts, protocol, source receipts and inspected equation images.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_qnec_control.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
```

## Remaining scientific work

The derivative at zero shell amplitude is not a uniform finite-energy
prediction. Next test finite-amplitude extremal geodesics, including the
quadratic entropy derivative term, and challenge the edge approximation.
Bulk quantum entropy, a specific microscopic CFT and finite-c/string
corrections remain uncomputed. Prior-art qualification remains open.
No universal QNEC violation, entanglement witness or discovery is claimed.

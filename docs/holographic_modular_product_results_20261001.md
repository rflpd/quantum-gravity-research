# Continuum modular norm result

October1,2026 London. The preceding goal turn was progress: finite-cutoff
L4 membership and the conditional mixed-tail estimate. This batch supplies
the missing operator identity in a working mathematical proof. The original
quantum extension goal remains ACTIVE; Q=D2 and novelty are not established.

## Mathematical advance

The [argument](holographic_modular_product_argument_20261001.md) first proves
the bounded modular product identity using Jencova's inverse-free modular
domain criterion. For an unbounded observable, spectral truncations converge
in L4. A finite sixth moment controls their growing operator norms, allowing
closedness of Delta^1/8 to identify the product with its modular L2 vector.
Both coordinates of the operator graph converge explicitly.

The physical finite-frequency quadratic observables satisfy the required
moment and domain conditions. Positive closed-form sums and a quartic
polynomial identity extend the result to differences of cutoffs, without
assuming that an unbounded difference is self-adjoint. Thus the mixed
444-term Wick estimate now applies to the actual L4 norm. Together with
the established L1 limit, it gives

```text
delta=psi-phi belongs to L4(M,phi),
||delta||_(4,phi)^4=K4.
```

The previously conditional continuum transfer lemma now supplies a genuine
continuum quadratic coefficient Q and the working bound

```text
|D(phi+epsilon delta || phi)-epsilon^2 Q|
 <= (epsilon^3/2) K4^(3/4), 0<=epsilon<=1.
```

The prior uniform R^9 envelope therefore applies around Q in its stated
small-radius range. **Q has not yet been identified with the previously
computed spectral D2.** The old D2-relative-error ratios must still NOT
be presented as certified full entropy errors. The proof is an analytic
derivation, not a formally verified theorem or an externally reviewed result.

## Challenge results

All11checks pass under the pre-run
[protocol](holographic_modular_product_protocol_20261001.md).
The new challenge uses an explicitly unbounded infinite direct sum
A_j=jB with faithful density blocks2^(-j)diag(.7,.3). It is not another
finite-oscillator scan. Spectral clipping leaves finitely many nonzero
blocks; omitted errors are summed with exact geometric tail polynomials.
Its modular action is bounded on the block-diagonal subspace, like the
fixed-frequency situation addressed by the proof. It is not itself a
typeIII physical field model or a numerical proof for one.

The largest sixth-moment bound ratio is.396395, and the largest product
Holder ratio is.786708, both below1. The squared operator-graph error
decreases from282.3976 at m2 to.04888495 at m32. Two calculations of the
modular product error agree under the fixed tolerance. The largest bounded
block identity error is1.14e-13. High-precision direct geometric sums agree
with the exact tail polynomials at65decimal precision.

The positive-coefficient polarization test evaluates the mixed fourth
moment at minus1 to absolute error1.34e-13. An incorrect sign pattern is
rejected. All9physical K4 values remain unchanged, and their certified
remainder envelopes around Q lie below the prior uniform R^9 bounds.
For example, at (t,c,R)=(.5,.7,.08), K4=2.299411883e-9 and
K4^(3/4)/2=1.660284765e-7. This is a bound around Q, not a measured error.

48entropy tests (8new) and the separate65holographic tests pass:113total.
The new report and the prior cutoff-L4 report pass canonical numerical
replay. The previous modular-moment audit retains exact receipt replay
and passing canonical numerical replay. No bitwise floating equality or
external replication is claimed. All batch processes exited.

## Source audit

The decisive source was already archived:
[Jencova1609.08462v4](https://arxiv.org/abs/1609.08462v4), AppendixA.1,
EqA.3 and its preceding domain characterization. The versioned HTML was
checked against the local text; this is the mathematical input actually
used in the new proof.

One foundational PDF was newly archived:
[Araki and Masuda1982](https://doi.org/10.2977/prims/1195183577),
5702216bytes, PDF SHA256
`e4cb37b51189b2db04634e9c08aa0c93818a9e3c27da068e1a53142b5d4cbac4`.
Its printed pagination339-411 differs from bibliographic759-831; both
refer to the same paper. PDF extraction emits no warning, but mathematical
OCR is incomplete, so malformed extracted equations were not used as proof.
The source was read for product construction and analytic-vector background.

The browser could not fetch the Terp1981 mirror. A direct request and
redirect check confirmed HTTP404. The initial source acquisition command
therefore failed before attempting the other source. No Terp PDF or
receipt exists, and the report explicitly records the failure. The source
script gained an explicit `--only` selector, after which Araki-Masuda
acquisition succeeded. No unavailable source is claimed to have been read.

## Reproduce

Report: `data/derived/holographic-modular-product-v1/report.json`.
SHA256: `6cb58a935ec647cbddd308b476c8dc8e72e4368bf6714058514a5a4371d5b86e`.
Argument SHA256:
`c379940f0bb7fff8d5971ad74ff4f14c2e03ab3f3dcd540e27814bd378ea4806`.
The report pins source records, code, protocol, argument and relevant prior
artifacts. All earlier frozen files and known replay failures are retained.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_modular_product.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_cutoff_lp.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_modular_moment_replay.py --verify
python3 scripts/holographic_modular_product_sources.py --only araki-masuda1982
```

## Next step

Audit the [Hessian identification route](holographic_hessian_identification_route_20261001.md):
use increasing Tomita form subspaces and a positive resolvent integral to
identify Q, then evaluate its bounded modular kernel on the actual scalar
two-particle vector. The route is saved as a candidate, NOT as an achieved
Q=D2 result. After this, perform the same-order physics synthesis and
targeted novelty/review audit. No final theory or empirical confirmation
has been obtained.

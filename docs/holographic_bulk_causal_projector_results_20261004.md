# Causal Projector and Initial Contact Results

October 4, 2026. This batch establishes a finite separated boundary
identity and a conditional mechanism for the missing initial constraint
source. It does not establish the complete physical kernel, selected
diagram, entropy correction, or new physics. The full goal stays active.

## Finite Original Fold Test

The [protocol](holographic_bulk_causal_projector_protocol_20261004.md),
[implementation](../scripts/holographic_bulk_causal_projector.py), and
[frozen report](../data/derived/holographic-bulk-causal-projector-v1/report.json)
test the actual source with observation X=(0,1.95,.5) and source box
T=[.06,.12], rho=[1.93,1.97], Y=[.49,.51]. This is the original Rindler
chart, not a replacement full-Poincare integration region. The sampled
invariant interval is [0.9796250735621319,0.9952650664548703], strictly
inside the first timelike branch. There is no coincident or null contact.

With L=-Box-2, L U=P2, and E=L/2 on TT tensors, the separated relations
are E_X P2=H_X H_Y G3/4 and E_X E_Y U=H_X H_Y G3/8. Here
G3=exp(-2d)/(4pi sinh d), and the earlier-observation causal branch is
C3=-(2Z^2-1)/(2pi sqrt(1-Z^2)). The actual source is
tau=alpha H[q], alpha=3/(16pi sqrt(2)).

Conservation and tracefreeness equate the volume integral of
H[q]^(cd)(H_X H_Y C3)_ab,cd to all six directed source faces of
H[q]^(cd)(H_X partial_Yd C3)_ab. No face is silently discarded.

| Check | Result |
| --- | --- |
| All eight frozen gates | Pass |
| Full deterministic replay | Pass |
| Fine volume versus six-face sum, relative | 2.9061361688600724e-12 |
| Spatial quadrature 20 to 28, relative | 7.940895784424553e-11 |
| Source order 384 to 512, relative | 3.78896002930727e-12 |
| Independent 55-digit coordinate derivatives, maximum relative | 1.971756091734278e-13 |
| Omit four spatial faces, relative discrepancy | 0.42418397292005405 |
| Omit lower time face, relative discrepancy | 1.3090832492495994 |

The report's `negative_controls.no_initial_face` means the box's T=.06
face, NOT the original T=0 initial contact. Those are different tests.
The six fine paired Einstein-projector components, ordered
(TT,Trho,TY,rhorho,rhoY,YY), are

```text
(50.60757717037156, 11.481201291260678, -18.482306757212402,
 3.5096177746750463, -1.2588352994921994, 31.26532489860595).
```

The unit-U double-Einstein components are half these numbers. Neither
vector is a physical diagram or entropy value.

## Conditional Initial Contact

The separate [protocol](holographic_bulk_projector_contact_protocol_20261004.md),
[implementation](../scripts/holographic_bulk_projector_contact.py), and
[report](../data/derived/holographic-bulk-projector-contact-v1/report.json)
check the isolated lower-window contact in a common reflecting causal
domain. Retarded and advanced inverses must use that same domain.

Let rho=T_nn and j_i=T_ni at a time-symmetric initial slice. The complete
scalar/vector York projector contact in an orthonormal basis is

```text
(P_C J)_ab = [[-rho, -j1, -j2],
              [-j1, -rho/2, 0],
              [-j2, 0, -rho/2]].
```

The vector term is essential: dropping it gives normal row (rho,0,0).
Dropping its longitudinal scalar correction instead gives
(-3rho,-j1,-j2). The covector intertwiner
(-Box+2)_vector grad = grad(-Box+4)_scalar is checked directly on two
nonhomogeneous AdS scalar functions. Scalar causal jets are independently
checked using oscillator kernels. All seven gates and full replay pass.

At the three actual probe points, source order 512 to 768 changes the
stress by at most 1.5959400275266833e-11 relative. With
E U_C=P_C/2, the advanced-oriented choice -16piG U_C J has isolated
normal Einstein source +8piG T_nmu. This is a conditional sign/domain
statement, not a fit and not a completed identification of the paper's
vertex, kernel, or gravitational cutting form.

## Independent Challenge and Limits

The [completed analytic review](holographic_bulk_causal_projector_review_20261004.md)
establishes the common-domain York algebra, finite-face signs, and lower
contact including vector pieces. The reviewer inspected the reports but
did not independently rerun the parent's numerical calculations.
AI-agent review is not external specialist review.

The stronger proposed full-window no-go is explicitly UNESTABLISHED.
Matching normal initial constraints does not require a guessed full
off-slice source identity. Applying an additional Einstein operator
cannot be used to impose that stronger assumption without a physical
field dictionary.

The actual smeared probe has insertion-dependent upper windows. A common
sharp time window multiplied by a global commutator is not automatically
the same source. Upper, spatial, and conformal-source-boundary terms still
need a common distributional prescription. The prepared Euclidean leg
also has nonzero RT data, unlike the causal probe; its finite scalar and
vector boundary currents cannot be dropped or called entropy charges
without the missing physical identification.

## Verification and Provenance

Seven new unit tests pass. The full bulk regression ran 406 tests in
144.585 seconds: 405 pass and one preserved prior failure remains in
`UnprojectedWardTests.test_finite_actual_pairing`. Its frozen 64-point
relative error is 2.111996489884138e-05 against a 1e-7 threshold. The
separate refined Ward report passes. No all-pass regression is claimed.

Both new reports fully replayed. Twenty-three hash entries across their
input manifests and the review were checked at closeout. During initial
development, NumPy boolean serialization and tuple/list roundtrip errors
were fixed before the finite-face report was frozen; these were not
physics failures. No prior failed scientific report was overwritten.

```text
data/derived/holographic-bulk-causal-projector-v1/report.json
8112a38c28eea4c8df79c9b3fd5081ca6023bf9abbbe26ee30dcdc299a84c2ed
data/derived/holographic-bulk-projector-contact-v1/report.json
3e81006585e1ebeb9c63b51cc05ad3725dc2cda4d22b7a2ec239707a35169405
docs/holographic_bulk_causal_projector_review_20261004.md
cac79d8abbdce175511091c4f4819a316d3e5219553252d9abfcdaef952afc46
```

Reproduction commands from the project root:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_causal_projector.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_projector_contact.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py'
```

The [next decision](holographic_bulk_full_window_next_20261004.md) is the
full-window normal Ward identity and physical two-leg kernel dictionary,
not another separated-kernel precision study. All computation is terminal
and the reviewer has been closed. The full reconstruction remains active.

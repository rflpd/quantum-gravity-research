# Source-Contraction and Bare-Charge Results

October 4, 2026. The unchanged
[bulk-reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md)
remains **ACTIVE**. This batch evaluates a previously missing bare EH
surface charge and its matching gravitational current, and checks the
actual source-contracted propagator on a regulated finite region.
It does not reproduce the selected modular diagram or full entropy.

## Evaluated Bare Charge

For the fixed smooth compact source and interval |phi|<pi/4,

```text
integral_(X,+dY) chi_[xi,V](h) / G = -1.3557037226122422e-5,
Omega_P,full-bare / G             = +1.3557037226122422e-5.
```

The charge uses the fixed-vector variation of the standard bulk EH
Noether charge. The current is explicitly
omega_P(A,B)=delta_B theta(A)-delta_A theta(B), opposite to the ordered
HW2012 convention. The slice's inner boundary has orientation -dY.
These are bilinears of the first source variation, with no lambda^2/2
factor included, not entropy coefficients or astronomical measurements.

The [independent review](holographic_bulk_ward_review_20261004.md) proves
that the two scalar-descendant arguments make the bare Einstein current
an exact divergence. Its uniform smooth-source bounds justify the inner,
outer and Y-edge limits. Thus the full-bare-current equality is analytic;
its decimal comes from the charge quadrature, not a separate full-wedge
volume integration or a certified rounding interval.

The increasing-Y charge changes by only 3.168e-9 relative between the
last two source/Y grids. Separate Y-limit6,8,10 checks at the finest
source grid agree to about1.6e-14 relative. Direct high-precision
differentiation of the regular source kernel checks its surface jets to
5.38e-16 relative. The full-source integrals are formed BEFORE squaring;
cross terms between different source points are retained.

An independent volume calculation uses all five P-tensor terms and
source derivatives through fourth time order on a finite shell. It
does not define the integrand by differentiating the surface answer:

| Shell Gauss order | Volume/G | Four-face charge/G | Relative discrepancy |
| --- | ---: | ---: | ---: |
| 16 | 7.359659853049932e-7 | 7.360586303377273e-7 | 1.25883e-4 |
| 24 | 7.360549346084446e-7 | 7.360551382522780e-7 | 2.76670e-7 |
| 36 | 7.360551382141437e-7 | 7.360551382375249e-7 | 3.17656e-11 |

The shell is r in[1.05,2.5], Y in[-2,2]. Its outer and transverse faces
are nonzero and retained. Sampled inner-limit errors decrease from
65.34% to8.00% to0.813% at r-1=1e-2,1e-4,1e-6. This numerical approach
is not machine-precision horizon evaluation; the uniform-limit proof
is separate. Outer norms decrease approximately64-fold per doubling
of r, as the analytic r^-6 charge bound predicts.

## Regulated Source Ward Pairing

The actual complete continued TT inverse contracted with H[c_f] agrees
with all six Rindler slab fluxes. Keeping both time faces is essential:

| Regulator pair | Bulk integral | Six-face flux | Relative error | Error omitting time faces |
| --- | ---: | ---: | ---: | ---: |
| (.4,.3) | -.3816278655654647 | -.3816278655654646 | 2.91e-16 | 39.33% |
| (.2,.15) | .5222144379773075 | .5222144660659470 | 5.38e-8 | 88.01% |

The domain and external/source points are fixed in the
[protocol](holographic_bulk_ward_protocol_20261004.md). Local comparisons
against independently differentiated high-precision bitensors, trace,
transversality and scalar-equation checks pass. The formal canonical
coefficient is -3G times this boundary functional. Equality with the
external mixed response is NOT inferred from the finite Ward identity.

## Failure and Route Decision

A direct double-precision hypergeometric evaluation failed the archived
Euclidean x=5 coefficient check at1.78226e-8 relative error. An exact
Pfaff transformation reduces the error to2.31775e-13. The original
branch and frozen1e-9 threshold remain in the report and tests. This
was an evaluation failure, not a physical failure or fitted correction.

The review also assessed bypassing the obstructed homogeneous-mode cut
with a direct Euclidean exchange. It finds conditional support for a
disjoint-source boundary pairing, but rejects a further shortcut:
continuing the fully integrated, unsplit Euclidean topology does not
isolate Figure4(a). The paper's vertex-region labels must survive.
Point-source exchange is not absolutely convergent, so a raw interchange
of its integrals is also inadmissible. The conditional Euclidean
coefficient is not a completed diagram or anomalous dimension.

The next concrete route is a disjoint-smeared, common-cutoff Euclidean
exchange control followed by the explicitly region-labelled contour
contribution, using the qualified source Ward identity and bare current/
charge as fixed checks. The canonical constraint/junction derivation
remains an alternative. Neither may silently import a homogeneous Fock
representation already ruled out for the same uncontracted kernel.

## Reproducibility

The [argument](holographic_bulk_ward_argument_20261004.md),
[kernel/current script](../scripts/holographic_bulk_ward.py),
[compact-source charge script](../scripts/holographic_bulk_surface.py),
[Ward tests](../tests/test_holographic_bulk_ward.py),
[surface tests](../tests/test_holographic_bulk_surface.py), and
[report](../data/derived/holographic-bulk-ward-v1/report.json) preserve
derivations, failures, source receipts and results.

Regression passed **430 distinct tests = 353 holographic + 67 entropy
+ 10 citation**. This batch adds34 tests, included in that total; the
115-test focused bulk run is also included, not added again. All26
computational report gates pass. The final independent reviewer was
closed. Its algebra, symbolic checks and source/hash audit are independent;
it did not rerun the parent's quadratures. Earlier metric, inverse,
causal and replica reports remain unchanged.

Report SHA256:
`e71bb01acc042904c15d19ba9bf4424889c875e6787c738217ec01d81dfabf99`.
Final review SHA256:
`2e7a164d2ef67ed9b6192bb16aebbfe42fffe210206193c8d93089940acb305f`.
The saved-report replay passes. All parent command sessions are terminal,
the reviewer is closed, and local links plus report/source hashes were
verified. The goal remains ACTIVE, not complete or blocked.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_ward.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_entropy*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_citation*.py'
```

New primary sign-convention archives, retrieved October4,2026:
[Hollands-Wald 1201.0463v4](https://arxiv.org/pdf/1201.0463v4) and
[Iyer-Wald gr-qc/9403028v1](https://arxiv.org/pdf/gr-qc/9403028v1).
Their local PDFs and extracted texts have four pinned SHA256 receipts
in the script, report and independent review. No renormalized surface
term, physical SK fold, complete same-order ledger, state equivalence,
selected diagram, new physics or unification claim follows yet.

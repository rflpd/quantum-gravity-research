# Radial Moments Resolve the High-Energy Boundary Layer

The previous turn exposed a6.47% high-energy error in fixed radial
Gauss192. This turn implements a hybrid moment evaluator, preserving
the old failure as a negative control rather than editing frozen reports.

For n=2,4 and S>=32, use the nine-term expansion

    P8 = sum_{j=0}^8 (-1)^j (n+2j)!/[j! S^(n+2j+1)].

Taylor's theorem for exp(-z^2) gives the exact-arithmetic enclosure

    0 <= P8-I_n(S) <= (n+18)!/[9! S^(n+19)].

At S32 the absolute remainders are below1.653e-19 for I2 and7.457e-20
for I4, decreasing thereafter. These are series truncation bounds, NOT
floating-point error bounds. Relative kernel error can be amplified by
cancellation. For the reduced kernel A(I4-c I2), a conservative moment
truncation bound is |A|(B4+c B2), c=2+k^2+(q-q')^2/4.

For S<32 retain Gauss192 on[0,10]. Gaussian tail recurrences bound
the omitted tails by1.870e-43 for I2 and1.889e-41 for I4 uniformly
over S>=0. Numerical quadrature error remains separately tested, not
certified by those bounds. In the coupled kernel only indices E<32
need direct matrix products; the pairwise S<32 mask preserves all
off-diagonal terms, with the expansion used at equality.

## Numerical Verification

Samples span S0 through4096, including both sides of32. Maximum
relative discrepancy against independently scaled adaptive integration
is1.020e-13. At S2048, I2=2.3282997752243713e-10 agrees to floating
precision, whereas old Gauss192 differs by6.4678%. I4 likewise resolves
the old5.8458% discrepancy.

The original Q48 base and split-fine responses are reproduced within
4.046e-12 relative. Four new focused tests pass: sampled values/switch,
80-digit checks of the analytic remainder, mixed-energy kernel assembly,
and the old high-energy negative control. The mixed-energy test checks
moment assembly against the same A matrix, NOT high-frequency accuracy
of the separate perturbation transform. No full-suite claim.

Independent Tesla review confirmed expansion indexing, recurrence,
remainder, low-energy tail and restricted matrix-product construction.
Implementation/response tests were run by the parent, not the reviewer.
Production and full replay exit0 with all three gates passing and31
provenance entries matching. All owned jobs terminal; reviewer closed.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_radial_moments.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_radial_moments.py
```

Report: data/derived/holographic-bulk-cap-radial-moments-v1/report.json
SHA256: f3122ac37b2b9ea253e6b861b253b2d9fbcf2c9ef0d04205dc21750a4e288790

## Additional High-Range Obstruction

Before assembling the future Q1024 response, a separate diagnostic
compared eta_hat(d) from old Gauss192 with adaptive cosine-weighted
integration. At d96 and256 discrepancies were below2.3e-16. At d1024,
the old value was0.00793719663666 versus reference about-3.073e-13;
at d2048 it was0.101638713201 versus reference about-2.20e-17.
The adaptive values are diagnostics, not certified tiny relative errors,
but the old fixed quadrature plainly aliases in this enlarged range.

NEXT implement/refine a high-frequency perturbation transform before
combining it with the stable source and radial moment evaluators.
Do not assume passing moment tests certifies the whole large-q kernel.
Then integrate momentum bands with independent resolution checks and
combine the separate tail/error budgets. No Q1024 response is computed
here, and no controlled full entropy/state/modular/QES result is claimed.
Goal ACTIVE.

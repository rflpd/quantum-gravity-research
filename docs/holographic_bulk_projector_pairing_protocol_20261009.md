# Finite Original Cap Fold Projector Accounting

October 9, 2026. Execute equation (6) of the prepared-pairing review on
finite original-coordinate regions, not merely on its limiting initial
descendant representatives. The full entropy objective remains unchanged.

## Fixed Integrands and Regions

Use the original finite cap `holographic_bulk_fold.CAP`, with its frozen
time panels and actual compact reflected preparation. The Lorentzian
fold is `holographic_bulk_compact_pair.BOX`: T in [0,.12], r in [1.8,2.1],
Y in [.4,.6]. Use its unchanged actual compact probe q_A. These are
already-used finite subregions, not the exhausted physical contour.

At each Lorentzian observation construct A0=int_cap U_W:H[F], using
the complete corrected frozen TT inverse and the existing cap TT Stokes
formula with all SIX cap faces. Keep complex endpoint gradients and the
extra i on cap-time faces. Check this cap-boundary representation against
the independent cap-volume integration at three separated observations.
Do not substitute H[F] for A0 or omit its cap join.

Compute Q0=L A0 independently, with L=-Box_tensor-2. Use five-point
fourth-order centered ordinary first and diagonal second derivatives of
the cap-convolved tensor. Convert to covariant derivatives with the
Rindler connection, including connection derivatives and derivative-index
connections. Q0 must not be defined as an integral residual. Use steps
.002 and .001 in coordinate units, plus .004 in local controls.
Verify this operator on the metric and the known actual H[F] eigenfield;
check actual A0/Q0 step convergence, A0 trace and divergence.

Probe H[q_A] and its first covariant derivative come from the existing
analytic Poincare scalar jets through third order, transformed as tensors
with the exact Poincare/Rindler Jacobian. Compare H to the older
`rindler_jet` and use TT/Codazzi residuals as implementation controls.

## Three Independently Computed Quantities

With W(A0,Hq)=32piG omega_P(A0,Hq), excluding field multipliers:

```text
I_volume = integral_fold A0:Hq,
I_Uface = integral_boundary(fold) A0^{ab} partial_b q_A dSigma_a,
I_Wface = integral_boundary(fold) W^a(A0,Hq) dSigma_a,
I_Qface = integral_boundary(fold) Q0^{ab} partial_b q_A dSigma_a.
I_volume = I_Uface = I_Wface + I_Qface.
```

Compute the full five-term P current, not a derivative of the desired
boundary flux. Retain all six directed fold faces separately for each
quantity. The unit-composite selected insertion placement on these finite
regions is D_EL/G=-9/(64pi)*I_volume; the prepared state-variation sign
is opposite. No entropy modular weight is applied.

## Prospective Controls

Production configurations (fold order, cap spatial order, cap panel
order, probe order, prepared order, derivative step):

```text
(12, 8, 14, 256, 64, .002)
(20, 8, 14, 256, 64, .002)
(28, 8, 14, 256, 64, .002)
(28,10, 18, 256, 64, .002)
(28,10, 18, 384, 96, .002)
(28,10, 18, 384, 96, .001)
```

Require finest volume/U-face and U-face/(W+Q)-face discrepancies <1e-4,
with common scale max(abs(I_volume),abs(I_Uface),1e-20). Require separate
fold, cap and source refinements of all four aggregate quantities <1e-4
on this same scale. Derivative-step refinement must be <1e-5. Record
coarse failures rather than changing their thresholds. A nonzero projector
effect must exceed the demonstrated error scale and omitting it must
change the balance by >1e-4 before calling that omission resolved.

Local operator eigenfield controls require <1e-5; actual derivative and
cap-volume/boundary controls require <1e-4. Pointwise trace/divergence
and analytic probe checks require <1e-5. These local controls do not
certify integrated digits. Parallelize independent fold-point blocks
across up to 32 workers with single-threaded BLAS and deterministic
ordered accumulation. Freeze reports/provenance and replay complete
reports; preserve any failure and its original scope.

## Claim Ceiling

This can close a finite original two-leg identity and measure the
projector flux. It does not remove cutoffs, evaluate the other advanced
projector defect, prove a homogeneous physical covariance, extend to the
actual noncompact modular probe, calculate the physical surface term,
or complete the matter/counterterm/reference/state-map ledger. Independent
internal analytic review must challenge the operator and source factors.

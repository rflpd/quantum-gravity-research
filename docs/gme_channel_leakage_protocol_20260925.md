# Population Leakage CP Extension

Bounded mathematical benchmark, not an experimental or novelty claim. Keep
the fixed baseline geometry, CP/TP assumption and ideal |++> preparation.
No acquisition, solver or parameter search. Freeze amplitude damping, bit flip
and coherent rotation controls at p = 0, 1e-6, 1e-4, .01, 1, plus complete
depolarization. Use a 1e-12 numerical comparison tolerance.

## Derivation

Let K_a be Kraus matrices and l_i = sum_(a,k!=i) |K_a[k,i]|^2.
Set delta=max_i l_i, and write K_a=D_a+R_a with D_a diagonal.
The diagonal Kraus map has Gram matrix C_ij=sum_a K_a[ii]conj(K_a[jj])
and C_ii=1-l_i. Complete it with extra Kraus sqrt(l_i)|i><i|.
Its correlation C'=C+diag(l) is PSD with unit diagonal and hence CP/TP.
For i!=j, C'_ij=<i|Phi(|i><j|)|j>, the matched transfer coefficient
of the actual channel. Thus simultaneous complex edge error bounds apply
to C' without assuming the full channel is diagonal.

Embed the actual and completed channels' Stinespring isometries V,W in
the same environment, padding V with zero on the new Kraus labels. Then

    ||V-W||_F^2 = sum_a ||R_a||_F^2 + sum_i l_i
                = 2 sum_i l_i <= 8 delta.

For any normalized pure input, the output trace norm difference is at most
2||V-W||_op <= 4 sqrt(2 delta). This follows from the trace norm distance
of normalized pure states and contraction under partial trace. Frobenius
norm is bounded by trace norm and invariant under partial transpose. Adding
the preceding Schur-channel bound gives the conservative certificate

    lambda_min(actual_PT) <= -N_ideal + B(epsilon) + 4 sqrt(2 delta).

A strictly negative upper bound certifies output entanglement under these
assumptions. Nonnegative means inconclusive, not separable. No tightness or
novelty claimed. Controls test the implementation, not the universal proof.

## Experimental Gate

Need calibrated simultaneous upper bounds on each basis-input leakage and
the complex matched edge transfer coefficients. Visibility alone is not
such a bound. Preparation/readout uncertainty and the physical assumptions
transferring a measured channel to a gravity-only mediator remain unresolved.
Do not promote this benchmark to evidence for quantum gravity.

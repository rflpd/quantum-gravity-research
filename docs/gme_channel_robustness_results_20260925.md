# Finite-Error CP Robustness Benchmark

## Conditional Result

For the fixed exact-baseline geometry, a sufficient complex single-system
coherence error threshold is epsilon<.03682931998321976, provided the channel
is CP/trace-preserving, preserves all four basis populations exactly, and acts
on the stated |++> input with known ideal phases. This is an elementary
robustness bound within a specified channel model, not a new gravitational
theorem, an experimental precision result or a quantization claim.

In particular, .0368 is a dimensionless complex channel-coefficient error;
it is not automatically a fringe-visibility error, phase error, experimental
confidence interval or bound on gravitational decoherence alone.

## Analytic Bound

Removing ideal diagonal-unitary phases gives a unit-diagonal PSD correlation
matrix D. On each single-bit-flip edge suppose |D_ij-1|<=epsilon. For opposite
vertices i,j and a common neighbor k, the Gram-vector identity is

    D_ij-1 = (D_ik-1)+(D_kj-1)+<v_i-v_k,v_j-v_k>.

The two difference-vector norms are at most sqrt(2epsilon), so the opposite
error is at most4epsilon, capped by2. The |++> output entries each have factor1/4;
eight directed edges and four directed opposite entries give Frobenius bound

    B = sqrt((8*epsilon^2 + 4*min(2,4*epsilon)^2)/16).

Partial transpose preserves this norm. Eigenvalue perturbation then gives
lambda_min(actual_PT)<=-N_ideal+B. For epsilon<=.5, B=3epsilon/sqrt(2), yielding
the threshold above with N_ideal=.07812678571987175. The finite controls below
test implementations; the inequalities, not those controls, justify the bound.
Nothing here proves optimality, novelty or applicability to merely positive maps.

## Controls

Nine fixed control channels pass PSD/normalization, unmeasured-coherence,
Frobenius and eigenvalue inequalities. The dephasing family has exact minimum
PPT eigenvalue -(1-p)N_ideal+p/4, independently checked.

| Dephasing p | Actual PPT minimum | Certified upper bound | Decision |
|---|---:|---:|---|
|0|-.07812679|-.07812679|certified under assumptions|
|.0005|-.07796272|-.07706613|certified under assumptions|
|.03|-.06828298|-.01448718|certified under assumptions|
|.05|-.06172045|+.02793923|inconclusive, despite actual entanglement|
|1|+.25|+1.14661809|not certified; actual state I/4separable|

Four planar Gram-vector channels also pass; at the largest tested angle .5rad,
the bound is inconclusive while the actual PPT minimum remains negative.
Complex Gram-vector unit tests check that the argument does not silently
assume real-only coherence errors.

An amplitude deficit bound a and phase error bound b<=pi can conservatively
give epsilon<=a+2sin(b/2), capped by2. Experimental use would require simultaneous
calibrated intervals with stated coverage. Independent marginal error bars,
uncertain state preparation or arbitrary readout phases cannot be silently
inserted as if they satisfy that condition.

## Verification And Next Gate

All seven focused channel tests pass, including four new robustness tests.
Source/input hashes verified after execution; original author artifacts unchanged.
`data/derived/gme-channel-robustness-v1/` contains design, all nine control
correlation matrices, eigenvalues/bounds and archive SHA256. Runner and protocol
are the matching `gme_channel_robustness` files. No solver, data acquisition,
parameter fitting, external review or long-running process.

The next essential assumption audit is NONZERO population leakage. Exact
population preservation was required to reduce the channel to a Schur map.
Derive a conservative CP extension with independently bounded leakage, or record
that this certificate cannot be applied with current measurement guarantees.
Do not set leakage to zero by convenience, confuse a visibility constraint with
full channel tomography, or apply this fixture's threshold to the publication's
different quantitative setup. Keep the physical transfer/mediator assumptions
separate from the channel certificate even if the mathematics succeeds.

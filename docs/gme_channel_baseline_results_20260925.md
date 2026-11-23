# Exact CP Channel Baseline

## Result And Scope

Independent NumPy matrix calculations reproduce the pinned notebook's fixed
exact-coherence example. No author notebook or SDP solver was executed.
The result is a check of known channel mathematics, not a new theorem,
measured gravitational entanglement, or independently reviewed discovery.

Four population constraints, eight one-system coherence constraints and trace
preservation pass. All16matrix-unit actions agree with direct U*rho*U^dagger
and an independent explicit-index contraction. The largest constraint error is
1.15e-16. The unnormalized Choi trace is4; its minimum eigenvalue is-3.02e-16,
consistent with floating-point error around a positive rank-one matrix.

Final-state partial-transpose eigenvalues:

    [-0.07812678571987172, 0.006141512826719508,
      0.07812678571987176, 0.9938584871732803]

Analytic diagonal-phase negativity is .07812678571987175. The independent
Schmidt-spectrum formula agrees within1.07e-15. The saved notebook objective
is-.07812678571996255, differing by9.08e-14. This agreement is not a replay of
its solver or validation of its solver tolerances/dual certificate.

## Why The Exact Constraints Fix The CP Channel

For a completely positive trace-preserving map with Kraus operators K_a,
preservation of each pure basis projector requires K_a|i> to be proportional
to |i> for every a. Otherwise their positive outer products would put positive
population outside that one-dimensional output support. Hence every K_a is
diagonal, and the channel multiplies matrix entries by a correlation matrix
C_ij=sum_a k_ai*conj(k_aj), with C>=0 and C_ii=1.

Remove the specified unitary phases u_i from the Kraus vectors. The exact
single-bit-flip constraints imply unit overlap between the normalized vectors
at adjacent vertices of the four-vertex square. Equality in Cauchy-Schwarz,
with this phase fixed, makes each adjacent pair identical. The graph is
connected, so all four vectors coincide. Consequently every remaining
coherence coefficient is fixed too: C_ij=u_i*conj(u_j). The unique CP channel
is the stated unitary channel. Its output PPT minimum therefore is also the
exact SDP optimum under these constraints, not merely a feasible value.

This elementary argument applies only to CP maps, exact pure-population
preservation and exact coherence constraints. It does not prove the analogous
claim for merely positive maps, approximate measurements, population leakage,
unknown frame/readout phases or arbitrary gravitational models.

## Negative Controls

Omitting the input transpose in the Choi action gives error1for an off-diagonal
matrix unit. This checks the source's output-first/input-second convention.
A complete-dephasing channel is CP, trace-preserving and preserves all four
populations, yet its coherence mismatch is1. Its |++> output is I/4with PPT
minimum .25, hence not entangled. Population preservation alone is insufficient.

Unit tests also use a general complex nondiagonal unitary, not just this diagonal
example, to catch index/order errors. Bell and product-state PPT spectra,
transpose involution and dephasing controls pass. Three focused tests passed;
no unrelated research suite rerun. All jobs finished, no installs/downloads.

## Reproducibility

Protocol: `gme_channel_baseline_protocol_20260925.md`.
Runner: `scripts/gme_channel_baseline.py`.
Results: `data/derived/gme-channel-baseline-v1/checks.json` and `matrices.npz`.
The design pins notebook, receipt, protocol and runner SHA256 values, checked
after calculation; the result records the matrix archive hash. Notebook cell18
contains constraints, cells3/4parameters and cell22the saved objective.
The immutable author source and random-state fixtures were not modified.

## Next Bounded Question

Determine a conservative finite-error CP entanglement certificate for this same
fixed geometry and separate its assumptions from measured inputs. In the Schur
case, Gram-vector distances bound unmeasured coherences using measured edge
errors; propagate that bound to a perturbation of the output PPT eigenvalue.
Check both a noise-tolerant entangling channel and the nonentangling dephasing
control. State exact-population preservation explicitly; experimental leakage
invalidates that reduction unless separately bounded.

This would be a robustness benchmark, not a reproduction of the publication's
different quantitative noise-curve configuration or a new gravity theorem.
Before any empirical application, require simultaneous calibrated coherence,
phase, population and readout intervals, plus the physical transfer assumptions.
Do not infer gravitational-field quantization from numerical entanglement alone.

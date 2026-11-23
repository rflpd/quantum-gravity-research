# NS5 Field Content Audit Protocol

September30,2026. Frozen before implementation/execution of the
[field-content plan](ns5_field_content_next_20260930.md). This batch
tests the leading toroidal NS-NS scalar contribution, not full quantum
closure of the classical truncation or a new string spectrum.

## Fixed Derivations

Use the pinned Maharana-Schwarz action, equations2.5-2.6,2.17-2.18.
Construct10 symmetric off-diagonal generators Eij+Eji, four diagonal
traceless generators sqrt(2/[k(k+1)]) diag(1,...,1,-k,0,...), and
the volume generator sqrt(2/5) I5. The10 antisymmetric generators are
Eij-Eji. Check symmetry, traces, completeness/rank and signed Gram metrics
exactly with SymPy. Expand the action around G=I5,B=0, with shifted
phi=Phi-3sigma/2-log(det G)/4. Recover the old diag(1,-1) tensor and
q_volume=sqrt(10)*lambda for G=exp(2lambda)I5.

Derive the joint base metric/dilaton source at quadratic order. Use two
arbitrary spacetime fields on an arbitrary conformal base as a termwise
Ward identity check, including a mass term on one field. Check cancellation
of the moduli potential from the trace-combined curvature equation.
The observable uses the shifted dilaton; do not identify it with the
original ten-dimensional dilaton once the torus volume fluctuates.

## Fixed Numerical Challenges

One noncommuting matrix fixture uses S=H1+.3 S01,
D=.7 H2+.2 S12 and antisymmetric derivative A01+.4 A23 (zero-based
indices; H1 is the first diagonal traceless generator). For h=.002,.001,.0005,
evaluate the full matrix action with G=exp(h S), dG=D exp(h S)[h D],
dB=h A, using an independent matrix-exponential Frechet derivative.
After dividing by h^2, predict the quadratic term and the linear correction
-h Tr(S A^2)/2. The residual after both terms must be<1e-4 and decrease
by more than a factor3 on each halving; no fit of coefficients.

Gaussian moment fixtures have species covariance matrices
I2, diag(1,2), [[1,.4],[.4,1]], and the all-ones2x2 matrix. Event covariance
is [[1,.3],[.3,1]]. Independently integrate the centered sum-of-squares
cross covariance using tensor-product Hermite orders3/4. Compare with
2*(.3)^2 Tr(K K^T) to1e-12 absolute. Independent copies must scale as N,
fully correlated copies as N^2, and the unequal/correlated cases must fail
simple independent-identical counting by>1e-3. These are algebra fixtures,
not measurements of quantum fields or evidence for those correlated states.

Apply conditional copy counts N=1,14,15,25 to all five pinned resolvent
M values and their pinned spectral partial local noises. Verify unchanged
ratio and linear scaling of the leading partial-transpose eigenvalue to
1e-12 relative. Do not generate new detector settings or compute new modes.

## Omitted Field Gate

Expand the already reduced sphere potential in chi=sqrt(6)*sigma to
recover its classical mass squared8/L^2. Derive its canonical radial
potential V_chi=2f-f^2+8f; inspect both asymptotic limits rather than
mistaking the infinity threshold for a gap of the full exterior spectrum.
Evaluate m times the central proper switching half-duration at the two
fixed receivers: sqrt(8)*.12*sqrt(f(center)). The cancellation of k in
this ratio must be explicit; large k by itself cannot establish decoupling.

Inventory sphere nonsinglets, spectator momenta, RR fields, fermions,
two-dimensional constrained fields and interactions, with separate labels
for excluded by the classical ansatz, uncomputed, and genuinely suppressed
by a demonstrated parameter. Do not replace unknown spectra with invented
counts or infer zero quantum fluctuations from a zero classical field.

No large worker pool is appropriate for these small algebra checks.
Use existing software, one numerical thread, exclusive-create reports,
exact replay and focused tests. Preserve failures and prior artifacts.
End with a scope decision and one next physical acceptance gate, not an
indefinite series of mode additions or accuracy refinements.

# Exact Channel Baseline Protocol

Reproduce only the fixed exact-coherence CP notebook at pinned author commit
c2ef26de71e28838f26387174a57330fb90795a6. Constants from cells3/4:
G=6.674e-11,hbar=1.055e-34,m=1e-14,d=4.5e-4,dx=2.5e-4,t=2.5(SI).
Initial state |++>. No solver, author code execution, noise scan or data inference.

Use output-first Choi indexing J_(a,i),(b,j)=U_ai*conj(U_bj), with unnormalized
maximally entangled vector convention (traceJ=4). Action is
Tr_input[J*(I tensor rho^T)]. Verify trace_output J=I, positivity, four population
constraints and eight one-system coherence constraints transcribed from cell18.
Independently verify all16matrix-unit actions by explicit index contraction.
Negative control: omitting input transpose must fail for an off-diagonal matrix
unit. Check complete dephasing: valid channel, same population constraints, but
fails exact coherence constraints and does not entangle |++>.

Compute output partial transpose on first qubit by explicit index loops and
independent reshape/transpose. Crosscheck its four eigenvalues with the pure-state
two-Schmidt-coefficient formula, and with the analytic diagonal-phase negativity
|sin((phi00+phi11-phi01-phi10)/2)|/2. Unit/gate tolerances1e-12; compare the
notebook's saved objective -0.07812678571996255 to analytic minimum within1e-6,
without treating saved output as independent solver replay or certified accuracy.

State the CP uniqueness argument separately: preservation of all four pure basis
states makes every Kraus operator diagonal. The resulting Schur correlation
matrix is positive semidefinite with unit diagonal. Exact unit-modulus coherence
constraints on the connected single-bit-flip graph force its Gram vectors to
be collinear, fixing the remaining double-coherence entries. This argument
requires CP and exact constraints; do not extend it to merely positive maps or
finite experimental errors. No new theorem or quantized-gravity conclusion.

Save all matrices, checks, source hashes and controls; do not overwrite fixtures.

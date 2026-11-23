# Generator Consistency Findings

## Scope

Two locally verified consistency issues in the literal equations of
https://arxiv.org/pdf/2502.03489v2, AppendixB, page9. PDF rendered and visually
checked; not an HTML-only conversion problem. No independent external review,
author confirmation or novelty claim. This is NOT a quantum-gravity discovery.
The original Tilloy-Diosi model was not tested or invalidated by this batch.
Its source audit is deferred pending separation from this added example.

## Complex-To-Real Sign

For dc/dt=a c+b conjugate(c), c=x+iy, direct expansion gives

    d[x,y]/dt = [[Re(a+b), -Im(a-b)],
                 [Im(a+b),  Re(a-b)]] [x,y].

PDF(B11), corresponding to HTML(35), instead has+Im(a-b) in the upper right.
At a=-1+i,b=0,c=i the complex equation gives-1-i; the printed matrix gives1-i.
The correct matrix has zero discrepancy and the printed matrix error is2.
This is an algebraic mismatch under the definitions stated on the same page.
It can change stability and oscillation conclusions, so do not reuse(B11)
without rederiving it. General complex coefficients tested as well.

## Positivity Restriction

The text's additional population-transfer example uses

    dc/dt=(-lambda+i omega)c,
    dp/dt=2(mu1 Re(c)-mu2 Im(c)), rho=[[p,c],[conj(c),1-p]].

It fixes both basis states. Under an EXACT linear positive evolution defined
on every qubit density matrix, nonzero mu is incompatible with that fixing.
An elementary counterexample makes the restriction explicit: take

    p=1-epsilon^2,
    c=epsilon sqrt(1-epsilon^2)*(mu1-i mu2)/sqrt(mu1^2+mu2^2).

This initial state is pure and normalized, with determinant0. Its determinant
derivative is

    (1-2p)*2|mu| epsilon sqrt(1-epsilon^2)
      +2lambda epsilon^2(1-epsilon^2).

For any nonzero finite mu and finite lambda, the negative linear term dominates
as epsilon approaches0. Thus the state leaves the positive cone at positive
small time. Coherence damping and bounded solutions cannot cure this violation.

Numerical checks at epsilon=.01, lambda=omega=1/s, t=.001s:

| mu1,mu2 (1/s) | Smallest output eigenvalue | 80-digit determinant (rounded) |
|---|---:|---:|
|.1,0|-1.7987208747e-6|-1.7987241100062171e-6|
|0,.1|-1.7987208747e-6|-1.7987241100062171e-6|
|.1,.1|-2.6265271223e-6|-2.6265340208778977e-6|

The real3x3 matrix exponential and independent closed-form complex solution
agree within9e-19. High precision excludes a roundoff explanation. The mu=0
dephasing control remains positive; both basis inputs remain fixed even for
the invalid extension, showing why checking only basis states is insufficient.
Thirteen focused asymmetric tests pass, including all earlier ten tests.

These statements concern exact all-state dynamics. A restricted domain or
approximate model with omitted population leakage requires its own positivity
analysis. The diagnostic parameters are not measured or attributed to an actual
instrument. This check does not invalidate the proposal's standard phase
prediction or its broader experimental motivation.

## Provenance And Decision

PDF567343bytes, SHA256a710a9166e101149b8cc4244dd81eb5580cebe72c90ac6122d30c8a2cb4ff6e2.
Source URL, UTC and runner hash in data/raw/asymmetric-generator-source-v1/.
Checks/design/hashes in data/derived/asymmetric-generator-check-v1/; derivation
in matching protocol. Inputs, script, tests and protocol hashes verified after
execution. No unrelated tests, solver, empirical fit or external contact.

Do not fit the nonzero-mu extension as a valid exact quantum channel. Preserve
it as a failed consistency check rather than silently repairing the source.
Next bounded check is an independent finite-map proof of the exact positivity
restriction (Bloch-ball geometry, not the same ODE), with explicit limits when
basis leakage is allowed; then make a compact unsent review note if it holds.
Return to original-model phase/dephasing only with a source-pinned, admissible
generator. No discovery or goal completion; all jobs finished.

# Continuum Hessian result

October1,2026 London. The approved quantum-extension goal remains ACTIVE
and unchanged. This batch addresses the last explicitly identified gap in
the continuum remainder argument, not the entire unification ambition.

## Result and qualification

The [working argument](holographic_hessian_argument_20261001.md) identifies
the limiting finite-algebra Hessian Q with the exact physical spectral D2.
It uses a Tomita graph core, increasing positive variational resolvents,
L2 continuity of a bounded modular kernel, and the scalar two-particle
vector. It never assumes the subalgebras are modular invariant or that an
uncut ordinary Riesz vector exists. All physical normalization factors are
derived; none is fitted.

Combining this with the previous continuum L4 argument gives

```text
|D(phi+epsilon delta || phi)-epsilon^2 D2|
 <= (epsilon^3/2) K4^(3/4), 0<=epsilon<=1,
delta=psi-phi, K4=||delta||_(4,phi)^4.
```

The previously derived uniform envelope is O(R^9), in the stated physical
strip and radius range. Thus the earlier R^6 and R^8 terms of exact D2
also describe full relative entropy through that order. Full D has NOT
been calculated to all orders. This is a working written proof, not formal
verification, independent expert review, or evidence of new physics.

The bound surrounds EXACT D2. The archived floating D2 quadratures do not
have rigorous numerical-error enclosures. The nine reused numerical rows
therefore retain explicit false flags for certified numerical intervals.
For illustration, (t,c,R)=(.5,.7,.02) has D2 approximately1.14610606e-10
and analytic-bound evaluation approximately5.52119829e-13, a ratio about
0.482%. This is neither an observed error nor a certified floating-point
relative-error interval. The distinction survives in the machine report.

## Challenges

All17protocol checks pass. The faithful6x6 reference and complex tangent
are restricted along five nested algebras, including three intermediate
algebras that demonstrably fail modular invariance. Direct restricted
density matrices, Tomita-form functional calculus and a positive resolvent
integral agree. Maximum absolute errors are6.25e-17 for the density
comparison,2.78e-17 for the integral, and9.02e-15 for the Tomita form.

All five tested resolvents increase along every inclusion; the smallest
increment is9.40681e-5. Quadratic coefficients increase from effectively
zero to.005586969,.009891837,.019654794,.046944237. Deliberately wrong
Riesz orientation, functional-calculus compression and antilinear-adjoint
orientation are rejected with resolved maximum errors.0196281,.00558496
and15.4015 respectively.

The direct doubled-Fock symmetric-pair evaluation agrees with the previous
momentum-reduced formula in all three fixed-grid cases, maximum relative
error7.78e-16. Removing the bosonic normalization produces a factor-two
error. This8x12grid is an algebra test, NOT a precision assessment of the
continuum integral. Symbolic sector counts, measure prefactor and the
positive-integral change of variable also pass exactly.

59entropy tests (11new) and65previous holographic tests pass:124total.
The new report passes canonical numerical replay (absolute/relative2e-10,
not bitwise equality). Previous modular-product and cutoff reports replay;
the older modular-moment audit has exact receipt replay and passing
canonical numerical replay. No frozen artifacts or old failures changed.
All processes launched for this batch exited successfully.

## Source and provenance

Archived [Kaplansky1951, A theorem on rings of operators](https://msp.org/pjm/1951/1-2/pjm-v1-n2-p06-p.pdf),
694748bytes. Theorem1's self-adjoint and2x2 proof on printed pages230-231
provides the simultaneous strong approximation needed for the graph core.
PDF SHA256:`d4c2be14b29d2903fec76bf855ca40e2615dc2d686a897069727bbff02896d8c`.
Text extraction emitted no warnings; historical mathematical OCR remains
imperfect. Existing Jencova, Hiai and physical-mode sources are reused.

Machine report:
`data/derived/holographic-hessian-identification-v1/report.json`
SHA256:`b5188bd4b03acd8546804a3b564608ca48a015be7e331164bdb1ed04bd1e2a4f`.
It pins the argument, pre-run protocol, code, tests and dependencies.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 scripts/holographic_hessian_identification.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
OPENBLAS_NUM_THREADS=1 python3 scripts/holographic_modular_product.py --verify
OPENBLAS_NUM_THREADS=1 python3 scripts/holographic_cutoff_lp.py --verify
OPENBLAS_NUM_THREADS=1 python3 scripts/audit_modular_moment_replay.py --verify
```

Use system python3; the old astronomy venv lacks SymPy. No further source
download is required to replay this batch.

## Next bounded batch

1. Assemble one same-order physical statement from the existing geometric
   modular identity and this full-entropy remainder. Explicitly separate
   the expansion in Newton's constant, state mixture epsilon, and region
   radius R. Do not treat their remainders as interchangeable.
2. Attempt to invalidate that statement: audit the common state, surface,
   subtraction, mode normalization, and every operator-domain hypothesis
   across the continuum proof chain. Record unresolved steps, if any.
3. Qualify the precise question against the existing modular-perturbation,
   local-quench and noncommutative remainder sources, including previously
   uncompleted leads. Ask whether this explicit uniform bound or equivalent
   result is already supplied. An absent search hit is not novelty evidence.
4. Update the unchanged-goal requirement audit and external-review decision.
   If novelty remains unestablished, say so; do not invent a discovery or
   substitute another easy coefficient calculation for that requirement.

No new telescope search, broad quadrature refinement, string-theory model,
many-worlds inference, external submission or new persistent goal is
authorized or needed by this batch. The next work is physics synthesis
and evidence qualification, not filling all32threads.

# Worldsheet Bootstrap Protocol

Frozen before numerical execution on September 30, 2026. Follow the
[reconstruction gate](worldsheet_reconstruction_gate_20260930.md), which
demonstrated nonuniqueness under screening poles and one shift relation.
The preceding goal batch made progress: executed counterexample, tests,
source reading and local handover. No live job is being resumed.

## Question and Source

Do both crossing-derived degenerate-field relations constrain an otherwise
free periodic modification of a three-point coefficient? Use Teschner,
hep-th/9712256v2, sections 4.5-4.6. Archive the exact PDF with URL, retrieval
time, byte count and hash before execution. This is a known CFT benchmark
and a consistency challenge, not a new quantum-gravity theory.

Let Q=b+1/b, gamma(x)=Gamma(x)/Gamma(1-x), S=a+c+d. In the literal integral
normalization of Upsilon from section 4.5.1, define the coefficient with
the explicit overall/cosmological constants set to one:

```text
C(a,c,d)=U(2a)U(2c)U(2d)/[U(S-b)U(a+c-d)U(a+d-c)U(c+d-a)]
G_h=gamma(2ha)gamma(h(2a+h))gamma(h(c+d-a-h)) /
    [gamma(h(a+c-d))gamma(h(a+d-c))gamma(h(S-b))].
```

For h=b and h=1/b the printed relations use coupling constants multiplying
G_h. Algebra using the printed Upsilon identities gives, in the integral
normalization above, C(a+b)/C(a)=b^(-2b^2)*G_b and
C(a+1/b)/C(a)=b^2*G_(1/b). Preserve these constants; do not fit them from
the data or silently identify every printed normalization symbol. Also test
ratios between two external-momentum triples, in which the constant cancels.
A literal unit-coupling comparison to G_h alone is a deliberate negative
control. Full reconciliation of the paper's coupling conventions, if not
established, must remain an explicit gap.

## Independent Evaluation

Do not compute Upsilon by recursively applying the shift equations being
tested. Instead evaluate its defining integral, continued with a finite
subtraction of its double-lattice expansion. Set D=Q/2-x and
A_mn=Q/2+m*b+n/b. Remove a finite set L for which A is below
|Re(D)|+a positive safety margin. Then

```text
log U(x) = integral_0^infinity dt/t *
    [D^2 exp(-t) - (2 cosh(D*t)-2) sum_(m,n outside L) exp(-A_mn*t)]
    + sum_(m,n in L) log(1-D^2/A_mn^2).
```

Sum the remaining lattice geometrically in rows, avoiding subtraction of
nearly equal exponentials. This continuation is derived from the integral
inside its convergence strip, then analytically continued; it does not use
the shifts. Exponentiate the final answer, avoiding claims that its log is
globally single-valued. Test at safety margins 0.5/1.0 for selected points.
At t<1e-18 replace the regular integrand by its limit -D^2; the resulting
integral error is O(1e-36) for the bounded fixtures, below required accuracy.

## Frozen Settings and Challenges

Run mpmath at 30 and 45 decimal digits; require relative shift, refinement,
symmetry and continuation errors below 1e-16. Use b=0.8 and b=2^(-1/4).
Momentum triples are b times (0.31+0.08i,0.43-0.04i,0.52+0.06i) and
b times (0.38+0.06i,0.51-0.03i,0.63+0.05i). Test each triple shifted in
its first argument by b and 1/b. Test U(Q/2)=1, U(Q-x)=U(x), and b -> 1/b
symmetry, including one point beyond the convergence strip. Preserve bare
coefficient ratios and normalization-independent comparisons.

Challenge with the symmetric, nonfactorized multiplier

```text
D(a,c,d)=exp(0.1*sin(2*pi*a/b)*sin(2*pi*c/b)*sin(2*pi*d/b)).
```

It is b-periodic in each leg. Require first-shift error below 1e-16 and
second-shift violation above 1e-4 at both generic fixtures. Also use
b=1/sqrt(3), where 1/b=3b; both shifts must leave it unchanged. This
rational exception must not be misreported as physical consistency.
Two incommensurate real periods constrain analytic ambiguity factors;
commensurate shifts alone do not. The relevant ratio is b^2, not b.

No full four-point crossing integral, BRST cohomology, physical detector,
or Lorentzian state map is established by these tests. In particular,
bootstrap constraints fix theory data in a chosen operator normalization;
they do NOT forbid all phase-deformed TFD states of that same theory.
Mapping a reflection phase to a state phase remains a separate obligation.

## Resource and Exit Criteria

One versioned PDF below 5 MiB, no installation or paid service. Small
single-process high-precision quadrature; use existing tools. Retain failed
receipts, do not adjust thresholds after seeing results. Finish with a
source- and convention-explicit outcome and a physical next calculation,
not a proposal to refine already adequate precision. The active goal is
not completed merely by passing these known benchmark identities.

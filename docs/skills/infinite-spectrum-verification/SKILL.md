---
name: infinite-spectrum-verification
description: Assess infinite spectral constructions, truncations and limit claims in Project Einstein, including cone closure, endpoint loss and convergence checks for modular crossing.
---

Follow AGENTS.md before research. For an isolated challenge use only
the assigned neutral inputs. Give a first verdict before feedback.

Specify the measure, positivity, spin lattice, gap, equality boundaries,
vacuum and notion of convergence. Show that a proposed limit retains
local finiteness and integer multiplicities. Allow collisions. Check
whether mass can escape to infinity or reach an excluded boundary.
Prove a uniform tail bound on every domain where a limit, derivative or
sum is interchanged. For oscillating phases bound absolute values first.
Check both a point and its modular image. Include omitted vacuum terms
only if they were actually truncated.

For an exclusion test the entire domain and all spins. A sign for an
append-only tail says nothing about moving lower levels unless proved
separately. For existence distinguish a finite solution, compatible
extensions, and convergence of a subsequence of increasingly accurate
solutions. State the quantifiers over cutoffs and errors. Test the
argument on a positive control and a sequence losing mass. Name the
first unjustified inequality if an argument fails.

## Can one tail cancel both residuals?

Write the exact identities as a + ∫f dμ = b + ∫g dμ = 0 with the
same missing measure μ ≥ 0. Include all fixed contributions in a,b.
Check convergence and prove f ≥ 0 and g − r f ≥ 0 everywhere additions
are allowed, including every spin. Then a ≤ 0 and b − r a ≤ 0 are
necessary. If using g/f to find r, handle zeros of f separately.
For interval data only a strictly positive lower bound proves a
violation. Equality forces the corresponding nonnegative integrand
to vanish almost everywhere for μ. Check whether that support is allowed.

For f = 1, g = t on t ≥ 3, residuals (−2,−5) pass both individual
sign checks. The missing mass would have mean 5/2, which is impossible.
At (−2,−6) the boundary atom works if t = 3 is allowed. Moving a
fixed level or allowing smaller t changes the question. A pass leaves
other constraints open. Never transfer a rejection of one prefix to
a limiting sequence allowed to replace that prefix.

Replay with
`python -m unittest discover -s tests -p 'test_einstein_extension_controls.py'`.

## Testing a proposed repair

When varying a spectrum to satisfy a failed linear test, separate
the direction of the change from its amplitude. With a protected
linear constraint, project responses onto its null space first.
For a positive test with response b+sα and allowed error δ, intersect
the necessary half-lines b+sα≥−δ across tests. If one deficit
requires α>0 while another already fails and has s≤0, retire that
whole direction. Keep the other directions open. A slope interval
containing zero cannot justify division.

Before another large solve, check whether saved response
coefficients give the new test by linearity. Combine weights on
the same input before maximizing. Keep one challenge separate
from optimization. For scalar temperature comparisons a useful
family is X^m(1−X)^k on 0≤X≤1. Check the exact polynomial after
adding the term that cancels the S image. A raw positive test can
diagnose a signed density without constraining its modular repair.
The example and controls are in tests/test_einstein_anchor.py.

## At a critical growth rate

Retain powers of the cutoff after exponential terms cancel. Track the
residual and the absolute tail separately for each test degree. A bound
on the Nth weighted moment controls lower moments at infinity. At order
N try unit copies at t→∞ with count floor(exp(pt)/t^N) for weight
exp(−pt), p>0. This sequence tests uniform integrability. To claim
endpoint loss for exact solutions, verify their other equations too.

For different sequences at different orders, write the diagonal selection
with all constants and cutoffs. Pass every fixed test on the same local
limit. Distinguish one construction that works at every order from
separate constructions admitting a common subsequential limit.

## When every separating inequality passes

For finitely many rows, let C be the cone of finite nonnegative
combinations of allowed columns. If every linear functional nonnegative
on C is nonnegative on the target, the target belongs to the **closure**
of C. An exact finite representation needs another argument. Searching
a sample of functionals establishes even less.

For columns (1,t) with t ≥ 1, weight 1/n at n approaches (0,1).
Zero mass makes a first moment of one impossible. A uniform second
moment bound M would prevent this escape by m₁² ≤ m₀ M. Also try a
unit atom at 1+1/n on the open ray t > 1. Every fixed moment stays
bounded, yet the limiting mean is attainable only if the endpoint is
allowed. State who owns the endpoint when lower levels are frozen.

For growing systems choose approximants controlling the extra moments
as well as the fitted rows. Show local compactness and bound each fixed
row's tail uniformly along the chosen subsequence. Check that its limit
retains the required support. Prove integrality separately if the cone
used real weights. Check any [required reserve](../physics-certificate-review/SKILL.md#does-the-same-reserve-survive-every-order)
before passing to the limit.

Replay with
`python -m unittest discover -s tests -p 'test_einstein_limit_controls.py'`.

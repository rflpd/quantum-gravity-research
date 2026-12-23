# Can tiny shifts restore whole-number counts?

23 December 2026 · Internal computer-assisted result

**Yes, for the 122 specified equations.** The old fixed dimensions
forced fractional state counts. Moving each dimension by less than
7.38 × 10⁻²¹ allows strictly positive integer counts at every level.
The lightest dimension is approximately 8.08333333333333333333316.
The two thermal checks withheld from the search both reject this
particular spectrum. The existence of a complete model remains open.

## Scope and inputs

The [plan](integer_pilot_plan_20261223.md) was frozen at 9910662.
The [candidate](../data/derived/integer-pilot/case.json) was frozen
at 72caa07 before either diagnostic was evaluated. SHA256 is
`a027ff4f6581a16f40084aa0b1c44eccd7fc85cbe7e1dccbbc4226068025acb5`.

We use the [previous 122 rows](gap_consistency_20261223.md#derivation-at-finite-central-charge)
for a compact unitary bosonic two-dimensional theory at cL=cR=64,
unique vacuum, Virasoro only, Δ≥8 for all other primaries and |J|<Δ.
These are 80 odd thermal and 39 angular Laguerre rows, one S relation
at b=3/4 and two ST derivatives. Each entry in the packet gives a
decimal center, an integer spin and a positive integer multiplicity.
Each dimension varies independently within its closed interval. All
rows are even in spin. Keep the listed sign for each atom. No parity
symmetry or pairing of opposite spins is imposed. Odd-in-spin
constraints are outside this test.

## Search and controls

The prior 122-point square solve and all ten previous regression tests
passed again. At fixed dimensions the scalar at 97/12 would need
171912869450541774261.4858… states. Recover the real multiplicities as
w exp(2πΔ) and round to the nearest integer using ball arithmetic. This
scalar gets 171912869450541774261. The smallest rounded count anywhere
is 26757572544302353140. A change of one is a very small relative
change on this scale.

Let f(d,J) denote the unweighted row vector in the previous report.
With signed vacuum vector v and p=2π, solve for the dimension vector x

    F(x) = v + Σ nᵢ exp(−p xᵢ) f(xᵢ,Jᵢ) = 0.
    DF(x)[:,i] = nᵢ exp(−p xᵢ) [∂d f(xᵢ,Jᵢ) − p f(xᵢ,Jᵢ)].

The search differentiates the three-term recurrence, keeps all counts
and spins fixed and takes Newton steps at 700 decimal digits. Maximum
corrections were approximately 7.38e−21, 1.55e−40, 9.99e−80, 4.67e−158,
9.33e−315 and 1.38e−626. No step reached the 1/24 trust boundary.
The first proposal certified. Level splitting was unnecessary. No
rejected search candidates or alternative selections preceded it.

## Why an exact zero exists

For center c and radius r=10⁻³³⁰ take the closed infinity-norm box X.
The checker uses the explicit Laguerre polynomials, differential rows
with independent constant rescalings, and four signed vacuum terms.
An approximate inverse B of the midpoint Jacobian is frozen as dyadic
numbers. Validated Arb arithmetic at 820 decimal digits gives

    q = sup over X of ‖I − B DF(x)‖∞ < 3 × 10⁻²⁵³
    e = ‖B F(c)‖∞ < 5 × 10⁻⁴³⁹.

Indeed the interval enclosure bounds the absolute row sums on the
entire box. Since q<1, B is invertible. Since e+qr<r, x ↦ x−BF(x)
is a contraction mapping X into its interior. Its unique fixed point
in X is a simultaneous root. The decimal centers encode the box and
need not themselves solve the equations. The checker validates the
gap, spins and integer types over the box. Uniqueness applies only
there with these fixed counts and spins.

The lightest level has spin 1. In this example the nonzero-spin
multiplicity in [8,9) is 468817553474184877138 and the corresponding
weighted sum is approximately 0.030066774429740025. Neither value
improves the [universal conditional bound](finite_spin_pilot_20261223.md).
Adding one state to the first scalar without moving the box causes
the contraction test to fail. This is a negative control for this
certificate only.

## Held-out tests

Define T(b) as the reduced thermal trace including the two vacuum
null factors, multiplied by exp(−2π × 21/4). The signed residual
is A−C with A=T(b), C=T(1/b)/b. Relative residuals use (A−C)/(A+C).
The following values are rounded. Each sign was certified throughout
the box by summing traces, then independently replayed by summing the
differences per atom with four signed vacuum terms.

| b | Signed residual | Relative residual |
|---|---:|---:|
| 2/3 | −4.06158744 × 10⁻⁴⁵ | −9.30398053 × 10⁻⁵³ |
| 4/5 | +1.60503700 × 10⁻⁸⁷ | +1.68420226 × 10⁻⁹¹ |

The mismatch is real despite its size. These equations are linked
analytically to the fitted thermal derivatives, so tiny residuals
are not independent statistical evidence for a physical theory.
No spectrum inside this box with these counts passes even one of
the two additional tests. This does not exclude a different support.
A finite character sum also fails full S invariance at extreme
temperatures as explained in the prior report.

## Challenge and priority

The fresh internal referee received the conventions and raw packet,
with no solver output, verdict or project history. First verdict was
yes, a unique root inside this box. Their 2304-bit checker used a
differentiated recurrence, Taylor-series and explicit polynomial
checks, and a vacuum product audit. It found q < 1.750 × 10⁻²²¹,
e < 4.969 × 10⁻⁴³⁹ and Δ−|J| > 1.33333 throughout the box. Both
implementations use Arb, so these are separate derivations with a
shared arithmetic dependency. The lead replayed the standalone checker
and audit. There was no disagreement. This is internal validation.

The independent literature search found substantial precedent.

* [Benjamin et al.](https://arxiv.org/pdf/2611.07011#page=3) vary
  dimensions with integer degeneracies in a numerical search near
  c=1. They compare approximate residuals against a truncation scale.
  Here the exact root is for a particular finite set of rows at 64.
* [Fitzpatrick and Li](https://arxiv.org/pdf/2308.08725#page=7)
  use two-sided bounds to exclude non-integer counts. That approach
  would require bounds that remain valid as levels move.
* [Peled §2.1](https://arxiv.org/pdf/0903.4625#page=13) discusses
  perturbing quadrature nodes to meet moment constraints after changes
  to weights. Our spin-dependent exponential rows need their own check.
* [Chang, Liu and Ma, Proposition 4.1](https://arxiv.org/pdf/2609.39930#page=25)
  match moments with unit weights. Their [Theorem 2.2](https://arxiv.org/pdf/2609.39930#page=9)
  supplies a much stronger genus-one construction for sufficiently
  large charge. We have no verified threshold covering a=21/4 with
  shift 11/4. See also the [earlier assessment](gap_consistency_20261223.md#priority-and-limitations)
  of proposed exclusions.

No matching result was located in the bounded review. Priority remains
unestablished. Moving nodes after rounding is an existing idea.

## Replay and decision

Use Python 3.14 and python-flint 0.9.0 as in the previous pilot.
Follow the live weekly guard before and during work. For the optional
search use a new output path. Verification reads the committed box.

```sh
python scripts/research_quota_guard.py
python tests/test_modular_spin_pilot.py
python tests/test_modular_gap.py
python scripts/modular_gap_referee.py
python scripts/modular_integer_verify.py
python scripts/modular_integer_referee.py data/derived/integer-pilot/case.json --audit
python tests/test_modular_integer.py -v
python scripts/modular_integer_diagnostics.py
work=$(mktemp -d)
python scripts/modular_integer_search.py "$work/replay.json"
python scripts/modular_integer_verify.py "$work/replay.json"
```

All 15 relevant tests passed. Cumulative solver and validation work
including referee work was under three minutes of the 30-minute cap.
No paid or remote compute or outside review. The original candidate
was retained after testing.

**Stop the integer pilot.** Retire the fixed-support fractional count
as an objection to feasibility for these 122 equations. Keep the spin
bound conditional. A useful next decision is whether to pursue a
construction with a controlled infinite tail or a bound over all
supports. Adding the two failed rows to this one fit alone would leave
the same physical uncertainty. No full modular spectrum, CFT, gravity
dual or new physical law follows.

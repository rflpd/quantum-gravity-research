# Must low-lying primary states carry spin?

23 December 2026. Internal computational result, pending outside review.
The [registered question](proposed_goal_finite_spin_20261223.md) was
committed in 4652258. The search stopped on the first verified bound.

## Conditional answer

**Yes, subject to the assumptions below.** If such a spectrum exists,
its nonzero-spin primaries in 8 ≤ Δ < 9 have

    W = Σ d exp(−2πΔ) > 0.0000227.

This implies **more than 153,000,000,000,000,000 primary states counting
multiplicities** in the band. It does not count distinct dimensions,
assign a spin to the very first primary, or identify any observed object.

Assume a compact unitary 2D conformal field theory with c_L = c_R = 64,
a unique vacuum, no extra chiral currents, the ordinary reduced Virasoro
character expansion, modular S invariance, and no primary other than the
vacuum with Δ < 8. The proof uses nonnegative degeneracies, unitarity
|J| ≤ Δ, and convergence near the self-dual temperature so the indicated
finite derivatives can be taken. The strongest certificate even allows
real spins. Integer multiplicities are needed to interpret d as counts.
A holographic interpretation is additional physics.

**The premise remains open.** A normalized positive spectrum exists for
our finite test set allowing spin. Thus these tests do not exclude the
gap premise itself. The finite example has real weights. We do not
establish full modular invariance, locality, integral multiplicities,
a realizable CFT or a gravitational dual.

## Proof for reviewers

Use Δ = h + hbar, J = h − hbar, t = Δ − 21/4. Strip both descendant
factors. For left and right inverse temperatures β_L,R, the non-vacuum
terms before the self-dual normalization are

    d exp[−2π(β_L u + β_R v)],     u = h−21/8,  v = hbar−21/8.

The vacuum has u = v = −21/8 with additional factors
(1−exp(−2πβ_L))(1−exp(−2πβ_R)). Temperatures may be varied independently
by analytic continuation near 1. Under joint inversion the reduced
partition function Z satisfies Z(β) = (β_L β_R)^(−1/2) Z(1/β).
Set β = (1+z)/(1−z) on each side. Multiplying Z by
[(1−z_L)(1−z_R)]^(−1/2) makes it invariant under simultaneous sign
reversal. The Laguerre generating function gives a vanishing sum for
each L_i^(−1/2)(4πu) L_j^(−1/2)(4πv) of odd total index.

Our witness F uses the 119 signed decimal coefficients in
[band-80-12-dense4.json](../data/derived/spin-pilot/band-80-12-dense4.json)
as exact numbers. SHA256 is
`61434a615e473341197aa42617d1c41c75d67a89a629a79828f619063eaccd00`.

    F(Δ,J) = Σ a_k L_k(4πt) + (2J²−t²) Σ b_m L_m^(4)(4πt).

The first 80 coefficients multiply k = 1,3,...,159. The rest multiply
m = 1,3,...,77. The thermal terms follow by setting the two z equal.
For X = 4πu and Y = 4πv the angular prefactor times (4π)² equals
X²−6XY+Y². Each product with L_m^(4)(X+Y) expands in the two chiral
bases at total index m+2. The tests compare every monomial coefficient
of all 39 identities using rational arithmetic. See also the
[analytic basis argument](modular_bootstrap_december_20261223.md#can-these-fixed-nodes-and-weights-carry-spin).

Divide the sum by the vacuum exponential. With q = exp(−2π),

    0 = V + Σ d exp(−2πΔ) F(Δ,J),
    V = F(0,0) − 2q F(1,1) + q² F(2,0).

The two negative terms coincide by spin reversal. The vacuum is
0.000843089238276887 to the displayed precision. We verify

* F(Δ,0) > 0 for Δ ≥ 8.
* F(Δ,Δ) > −37 on [8,9] and F(Δ,Δ) > 0 for Δ ≥ 9.

Affinity in J² covers all intermediate spins. In particular the outside
condition holds at 9. Dividing F by 37 supplies the registered normalization.
Consequently W ≥ V/37 > 0.0000227. Each state contributes at most
exp(−16π), so the stated count follows. The large number reflects
the small Boltzmann factor. It is a conservative bound.

## How the signs were checked

The search used scaled trial features, Gram preconditioning and a
floating-point linear program on discrete candidate locations. Solver
status supplied no proof. The explicit-power checker reconstructed the
Laguerre polynomials with Arb enclosures, tested scalar and integer-spin
endpoints by interval transformations and covered the infinite tail.
Its first conservative normalization gave W > 4.8e−6.

The standalone checker uses the three-term recurrence at 1100 decimal
digits and sums the four vacuum terms separately. In y = 256Δ − 1344 ≥ 0
write F = f(y)+J²g(y). For f and g separately take a lower enclosure
of every coefficient times 10^810 and round downward to an integer.
This bounds the scaled polynomial from below on the entire domain.
All subsequent interval-cover arithmetic uses exact integers.

On each interval of integer y endpoints, translate to an integer
midpoint and check that the constant term exceeds the sum of absolute
higher terms times powers of the maximum radius. Otherwise subdivide
or fail. The scalar and integer checks took 813 pieces. An independent
review suggested checking the stronger endpoint J = Δ. The lead verified
that version on another 457 pieces after clearing the denominator 256².
Beyond Δ = 128 every coefficient translated to that boundary is positive
for both endpoints. The result depends on the mathematical reduction and
the arithmetic libraries. This is a computer-assisted argument, with
no formal proof assistant or external peer review.

## Controls, failed attempts and exposure

| Thermal order P | Unrestricted finite control | Only scalars in [8,9) |
|---:|---|---|
| 20 | 29 positive atoms | 29 positive atoms |
| 40 | 59 positive atoms | 59 positive atoms |
| 80 | 119 positive atoms | Excluded by the refined certificate |

The finite controls solve the normalized equations with strictly positive
weights by a validated square linear solve. Spins are integers with
|J| < Δ. The P = 80 control has W about 0.000485. It also shows that
the angular exclusion depends on the band restriction at this order.

* The first preconditioner produced a non-finite ball at Δ = 10.5
  when a zero-containing interval was exponentiated by a generic power.
  Direct multiplication fixed the evaluation before any candidate.
* The initial P = 80 mesh of spacing 1/12 suggested a separation but
  failed the full check. One reviewer independently found F(10.04,10)
  below −0.0055. The stored interval check caught failures for spins
  10, 11 and 12. The search added maximal allowed integer-spin samples
  at spacing 1/48 from 9 to 20. The refined primal optimizer status
  was unknown. The separate polynomial proof resolves the question.
* The integer checker initially used an unsupported polynomial division
  operator. Multiplying by the interval reciprocal corrected the code.
* Fresh internal reviewers saw their assigned coefficients and conventions
  without the lead's verdict. The files exposed solver metadata. The
  second reviewer independently evaluated the vacuum and continuous
  endpoints. The lead replayed a conservative normalization of 37
  to avoid relying on the reviewer's sharper decimal. See the
  [review record](REVIEW_LESSONS.md) for the subsequent anonymous trial.

## Comparison with prior work

| Primary source | What it does and why it does not settle this calculation |
| --- | --- |
| [Collier, Lin and Yin §2.4](https://arxiv.org/pdf/1608.06241#page=12) | Spin-sensitive gap bounds. Our observable is a weighted count conditional on a specified gap. |
| [Gliozzi](https://arxiv.org/pdf/1908.00029#page=4) and [follow-up](https://arxiv.org/pdf/2007.00684#page=4) | Odd-spin constraints from ST. An odd spin somewhere is insufficient. Large-c or truncated estimates require additional justification at 64. |
| [Tierz, Theorem 3.6](https://arxiv.org/pdf/2512.00361#page=9) | Claims an exclusion above (c−1)/12, which would raise a serious issue for the premise. PG1 specifies a discrete non-degenerate spectrum. More importantly, the [§4.4 discussion](https://arxiv.org/pdf/2512.00361#page=12) uses an order-three phase to separate parity. J = 0 and J = 3 have the same stated phase and opposite parity. That argument alone does not justify the projection. We leave the stronger claim unsettled. |
| [Lewis §5.4](https://hexagonmath.org/pdf/2612.00849v1#page=24) | An asymptotic spin distribution under a near-extremality hypothesis. It provides no direct finite c = 64 constant for this unit band. |
| [Ferragatta et al.](https://arxiv.org/abs/2612.22731) | Separates scalar and twist gaps and discusses vacuumless solutions. Our finite controls require a unit vacuum, and the counted band is in dimension. |
| [McMorrow Table 1](https://zenodo.org/records/24628268) | A finite thermal gap ceiling above 8 at 64. It has no spin-count conclusion. |

**Decision.** Stop the pilot on the conditional certificate. Proceed to
independent expert scrutiny and a deeper priority check before any
publication claim. The targeted search did not establish novelty.
Whether the premise is realized or already impossible by other
constraints remains the decisive physical uncertainty. Do not infer that
the absence of a finite-order contradiction resolves it. No outside
jobs, contacts or spending occurred.

## Reproduction

Use Python 3.14 and the pinned packages. Follow the project's live
allowance rules. The first two commands after installation need only
python-flint and the stored coefficients. The tests also replay all
39 angular identities and five finite controls.

```sh
python -m venv .venv-spin
. .venv-spin/bin/activate
python -m pip install -r requirements-spin-pilot.txt
python scripts/modular_spin_integer.py band-80-12-dense4
python scripts/modular_spin_bound.py band-80-12-dense4
python tests/test_modular_spin_pilot.py -v
```

The original search used the local Python 3.14 environment with system
NumPy and SciPy and the bootstrap environment's python-flint. For a
separate search replay, use a scratch directory to preserve first outputs.
The floating-point search can vary across installations. The exact input
for the verification is the committed coefficient list.

```sh
work=$(mktemp -d)
mkdir -p "$work/data/derived"
cp -r scripts "$work/"
cd "$work"
export OPENBLAS_NUM_THREADS=1
for p in 20 40 80; do
  python scripts/modular_spin_pilot.py "$p" 12 control
  python scripts/modular_spin_pilot.py "$p" 12 band
done
python scripts/modular_spin_verify.py control-20-12 band-20-12 control-40-12 band-40-12 control-80-12
python scripts/modular_spin_bound.py band-80-12
python scripts/modular_spin_pilot.py 80 12 band --dense 4
python scripts/modular_spin_bound.py band-80-12-dense4
python scripts/modular_spin_integer.py band-80-12-dense4
```

The search began about 15:26 UTC and stopped on the first verified
exclusion about 15:29 UTC on 23 December. Validation and internal
reviews followed. The run stayed under the approved 30-minute limit.

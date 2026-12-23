# E38–40. Can one change of the anchor fix the protected step?

**Decision, 23 December 2026.** Retire the entire threshold-preserving
direction that most efficiently repairs the first scalar test in L².
A fifth-order positive test fails for every positive amplitude, even
with any retained band allowed by E15 and all 31 starting spin rows
changed together. Other directions and the milestone remain open.

Use [E28](einstein_repair_20261223.md) and
[E31–37](einstein_wide_20261223.md), including their continuation
assumptions. Keep t=Δ−21/4, the CLM clearing at 3, the normalized
anchor and the protected step with cutoff 6148. Allow an additional
signed scalar seed f(u) du/u on [6,9] with ⟨ζ,f⟩=0. Apply its
band inverse too. This preserves the low band and zero threshold.
All norms below use du/u. Fix any V in [3072,3073] for the scalar
cell. All bounds are uniform in V.

## E38. Optimal direction for one test

Put X=exp(−2π(t−3)), v=exp(−6π). For k=1,3,5 and m=12+k use

    Wₖ = X¹² (1−X)ᵏ + ηₖ Xᵐ⁺¹,
    ηₖ = −Σ_{i=0}^k (−1)^i binom(k,i) v^(k+1−i) √((m+1)/(12+i)).

ηₖ is positive by interval evaluation. This also corrects a typo
in the E34 factorization. Its code used the correct powers.
Let bᵧ(u) be the cell integral of Xʸ for a unit exterior seed
and its inverse. Include the direct X(u)ʸ. Let P be orthogonal
projection off ζ. For response matrix Gᵢⱼ=⟨bᵢ,bⱼ⟩ with index 0
reserved for ζ, the projected matrix is

    Hᵢⱼ = Gᵢⱼ − Gᵢ₀ G₀ⱼ/G₀₀.

The E28 baseline for each probe is raw+h b(g)+(6−t₀−hζ(g))Gᵢ₀/G₀₀
for h=166·10¹⁸ copies at g=11/4. For this inserted atom omit the
direct term outside the cell. At 3⁺ the exterior limits equal
+l and +L of E28 since (I+R)l=M and (I+R)L=R(·,u).
These limits cover spins 0,1,2, with no direct seed at the edge.

For Wₖ coefficient rows A let D=AHAᵀ. Let r be the projected
W₁ response. Then ‖r‖²=D₁₁≈1.39027925·10⁻¹⁰. The original W₁
integral is about −1.46877908·10²¹. Cauchy–Schwarz gives minimum
norm 1.24567704·10²⁶ to reach zero, attained along r. At 110%
of this minimum, W₁ gives +1.469·10²⁰, W₃ gives −1.556·10²⁰,
W₅ gives −1.100·10¹⁹ and the spin-one edge is below −3·10²⁴.
The edge alone is diagnostic. At previously unused heights 21–24
both adjusted first differences passed before and after, while
both raw second differences went from negative to positive.
The raw tests lack the S cancellation. The held-out data are now
exposed. Passing them missed the failure.

### Error budget

The saved table contains the unsummed polynomials from E28 in
s=√(u/9), powers 0,1,2,4,...,448. Use 10⁻⁵⁰ uniform threshold
error and 10⁻²⁷ per observation including raw and point terms.
These cover E28's weighted supremum error at 3 and E34's kernel
integration error below 10⁻²⁸. The omitted direct term per unit
seed is ≤exp(−72π)<10⁻⁹⁸. For each raw or unit column before
projection, E31 gives seed variation below 10¹⁹⁰. The E34 tail
majorant 10²⁰⁰ t exp(t) on t≥3072 thus costs below 10⁻¹⁰⁰
per column. Apply these allowances **before** changing the anchor.
Since log(9/6)<1, enlarge every Gram entry by
eᵢ‖bⱼ‖+eⱼ‖bᵢ‖+eᵢeⱼ using truncated norms and uniform errors e.
Divide only after checking the enclosed threshold norm squared.

For a degree 448 polynomial on [√(2/3),1], the sup norm is at
most 449 times its ordinary L² norm divided by the square root
of the interval length. Expand in shifted Legendre polynomials
and use Cauchy–Schwarz and Σ(2i+1)=449². Since du/u=2 ds/s,
the code converts from the weighted norm and adds truncation
error both inside and outside this estimate. Thus ‖r‖∞<0.009.
Even across all E15 bands the required seed variation to close
W₁ exceeds 4·10²². The earlier direct interval evaluation of the
polynomial was too loose to be useful.

## E39. Excluding every amplitude for every allowed band

The simple count cap was inconclusive for W₅. Use the positive
[E15](einstein_clear_20261223.md) weight h(t) with total below
2.381·10²⁰ instead. Combine E34 response polynomials at the same
input before taking their ratios to h. On each of eight equal
band intervals use h at the right endpoint as lower bound by
monotonicity. Equal subdivisions in √t reach no farther than
the corresponding linear ones by convexity. Cover each by 32
closed balls and include spin three at 3. Conservative maxima
of the positive ratios are 0.276 and 0.01934 for W₃ and W₅.
Charge 10¹⁵ for direct anchor and extension errors of the
baseline, covering the absolute binomial sums times E34's
per-height allowance. The respective upper totals are below
−1.5·10²⁰ and −6·10¹⁸.

For f=αr and α≤0, W₁ starts below −4·10²⁰ and cannot increase.
For α>0, W₅ decreases since D₅₁<−10⁻¹³. This argument also
allows defining r with the infinite upper endpoint since the
per-column tail estimate covers either choice in every product.

## E40. Can the other spin rows absorb the discrepancy?

Use the E36 equations with yᵢ=18−i/4, qℓ=18+(27ℓ+5)/1031.
The upper row right sides are the Wₖ coefficients at y multiplied
by v^(m−y)√(m/y). They sum to zero by construction. Scale the
resulting comparison by exp(6πm)/√m. The two 511-dimensional
interval solves give absolute weight sums below 10⁷⁴. All original
equations were checked by substitution. Even using 10¹⁴⁰ the
E33 bound 10·10¹⁴⁰ exp(6π·17) tail(1/19,6148) is below 10⁻⁵⁰.
E36 gives an even smaller bound for W₁. Thus a protected positive
replacement with total exterior error coefficient ≤1/8 cannot
hide either deficit. This excludes the line for that schedule.

For arbitrary f, W₁+20W₃ has deficit above 3.4·10²¹ and projected
norm below 2.6·10⁻⁵. Any viable f must have norm above 1.3·10²⁶.
There is no demonstrated upper bound on admissible norms from
CLM (5.4), which concerns energies ≥15. This is a necessary cost,
not an exclusion of alternative anchors. A diagnostic two-probe
fit also failed at other heights. No wider fit is justified yet.

## Replay and review

Use the environment, upstream Niebur input and guard procedure
from E34. The generator takes a fresh output path. The compact
checker consumes the saved table and assumes the full angular
bounds verified separately.

```sh
work=$(mktemp -d)
python scripts/einstein_anchor_data.py data/derived/einstein/niebur-94.json "$work/anchor.json"
cmp "$work/anchor.json" data/derived/einstein/anchor-12-24.json
python scripts/einstein_anchor.py
python scripts/einstein_angles.py 15 240 1031 3
python scripts/einstein_angles.py 15 240 1031 5
python -m unittest tests/test_einstein_{anchor,wide,repair}.py
```

Internal static review conditionally passed the projection and
edge signs and flagged the E34 typo and need for per-column
tail control. The reviewer did not reproduce the interval solves.
The E39–40 generalization still needs independent challenge.
No independent external replication or novelty claim.

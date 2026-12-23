# The exterior scalar response of a cleared band at c=64

23 December 2026. E27–E30. This tests a specific initialization
from [Chang, Liu and Ma v2](https://arxiv.org/pdf/2609.39930v2)
(CLM), equations 2.19 and 2.22. The same PDF as in
[E14–16](einstein_clear_20261223.md) was checked by SHA256.
Use a=(c−1)/12=21/4, shifted energy t=Δ−a, and the assumptions of
[Project Einstein](project_einstein.md). Clear 0<t≤3, cancel the
scalar threshold, then insert h copies of one scalar at g=11/4.
Here h denotes a count. If a positive spectrum preserves this band,
E15 requires 143515137983883399729 ≤ h ≤ 238092118394845613385.
We probe the exterior at scalar t=61/20 (Δ=8.30). No conclusion about
the infinite recursion follows solely from the sign at a point.

## E27. Computing the arithmetic contribution

Use CLM's densities relative to dω_j=dt/√(t²−j²), separately for
each signed spin. The input and kernel are even under joint reversal
of all spins. Work with j≥0, averaging the kernel over the two signs
of a nonzero input k and using integration multiplicity 2 for k>0
and 1 at k=0. Write Q for the averaged canonical kernel and
R=Q+12√(tu) on scalar-scalar entries only. The square-root addition
is for repair seeds only. The vacuum induces

    M_j(t)=Q_{j0}(t,−a)+Q_{j0}(t,2−a)−2Q_{j1}(t,1−a)

and a separate threshold of −6. Each scalar input has threshold
coefficient −1 and a signed nonzero spin k has coefficient twice
the number of divisors of k.

### Diagonal expansions

Use basis b_{j,n}(t)=T_n(t/j) for j>0 (Chebyshev first kind).
For j=0 take b_{0,n}=t^n at n≥1, b_{0,0}=√t on positive energies
and zero on the negative vacuum inputs. Write the averaged R
as Σ_n d_{jk,n} b_{j,n}(t)b_{k,n}(u). At n=0 use 12 on the
scalar pair and zero on mixed pairs. For n≥1 these entries are

    d_{00,n}=(−16π²)^n ζ(2n)/[(2n)! ζ(2n+1)],
    d_{j0,n}=d_{0j,n}=2(−8π²j)^n σ_{−2n}(j)/[(2n)! ζ(2n+1)].

These follow by the cosine product formula in CLM (3.7) and the
Ramanujan sum Dirichlet series. For the scalar pair the 2 cancels
by 2(cos²x−1)=cos(2x)−1. With one spin j>0, the mean of
(√(t+j)±√(t−j))^(2n) is (2j)^n T_n(t/j).

For j,k>0 put z=4π√(jk)/m, S±=S(j,±k;m) as in CLM (3.6).
For n≥1 define

    B_n(j,k)=2 Σ_{m≥1} [S+ J_{2n}(z)+S− I_{2n}(z)]/m.

Here J and I are Bessel functions. For n=0 subtract 1 from each
Bessel function inside the sum and add
2[Z_{j,k}(1/2)+Z_{j,−k}(1/2)] with the continued zetas of CLM.
Then d_{jk,0}=B_0(j,k)/2 and d_{jk,n}=(−1)^n B_n(j,k) for n≥1.

To derive this take t/j=cos α, u/k=cos β. The two cosine products
in the unaveraged kernel reduce to the mean over ± of
cos(z cos((α±β)/2)) for equal signs and cosh(z sin((α±β)/2))
for opposite signs. The even Fourier series of each has the sign
(−1)^n. Average over the spin signs and continue in both energies.
The bounds below ensure locally uniform convergence. CLM (A.17)
and the finite Selberg identity give

    B_n(j,k)=Σ_{d|gcd(j,k)} B_n(jk/d²,1).

Indeed after writing m=dl the divisor factor cancels with m and
the Bessel argument rescales accordingly.

### Recovery using modularity

Use the [Niebur series in Cogdell, Jorgenson and Smajlović,
equations 15–17](https://people.math.osu.edu/cogdell.1/CJS3-www.pdf#page=9)
at order s=n+1/2, averaged over source spins ±1. Its expansion is

    F_n(x,y)=D_n(x,y)+Σ_{k≥1} B_n(k,1) √y K_n(2πky) cos(2πkx),
    D_n=√y [I_n(2πy) cos(2πx)+c_n y^(−n)],
    c_0=2,   c_n=π^(n+1/2)/(n Γ(n+1/2) ζ(2n+1))  (n≥1).

In the K argument the frequency is the output k by the Fourier
mode differential equation and (17), despite the printed source
index in the line after (16). At n=0 the scalar is obtained from
1/[(2s−1)ζ(2s)]→1. The nonconstant terms follow by subtracting
(z/2)^(2s−1)/Γ(2s) from both Bessel functions before continuation.
The remainder converges normally near s=1/2 by |S|≤m. Regularity
of the continued part uses CLM Appendix A. Equivalently, at n=0
the direct seed differs from the canonical spin-one seed at t=1
by O(y^(3/2)) as y→0, giving an absolutely convergent difference
of Poincaré sums. This avoids assuming the uncontinued sum at
s=1/2 converges. The continued Fourier expansion has bounded
coefficients at any fixed positive height after multiplication by
√y K_n, by periodicity and smoothness.

### Error budget of the enclosed run

For n=0,…,35 write a_k=B_n(k,1)√y K_n(2πky) at y=1/2.
On −1/2≤x≤1/2 the S image has height Y in [1,2]. The integral
K_n(z)=∫₀^∞ exp(−z cosh v) cosh(nv) dv shows that the ratio
of the transformed K term to its base is at most √2 exp(−πk).
Taking true cosine coefficients of F_n(x,y)=F_n(−x/(x²+y²),Y)
therefore bounds A=sup_k |a_k| by

    A ≤ 2 sup |D_n(image)−D_n(base)| + 2√2 A Σ_{k≥1} exp(−πk).

The multiplier is less than .13. For y in [1/2,2] the source
is below 10⁸ using I_n(v)≤exp(v) and c_n 2^n<10⁴ (by the
factorial expression, with the ratio decreasing after n=6).
Thus A<10¹⁰. At height 1/4 the fundamental-domain representative
has height between √3/2 and 4. The source bound there is below
10¹² and the sum is bounded by √8 A Σ exp(−2πk(√3/2−1/2)).
Taking cosine coefficients at 1/4 and using the K integral again
gives |a_k|≤10¹⁶ exp(−πk/2).

The code projects at x_i=(i+1/2)/(2m), i=0,…,m−1, m=188,
with weights 2 cos(2πkx_i)/m, retaining k=1,…,94. Orthogonality
is exact for retained modes. Higher base modes can alias only at
indices ≥2m−94=282. Omitted image modes start at 95. Thus the
absolute residual in each discrete equation is at most

    2·10¹⁶ [Σ_{k≥282} exp(−πk/2)+√2 Σ_{k≥95} exp(−3πk/2)] < 10⁻¹⁷⁰.

The enclosed run adds this radius to each right hand side before
solving by Arb. The ordinary midpoint runs have no such guarantee.

For K₀ and K₁ use the even trapezoidal rule with mesh 1/115,
through v=6.4. For real z≥π, on the lines Im v=±1.2 the absolute
integrand is bounded by cosh(Re v) exp(−π cos(1.2) cosh(Re v)).
Its full integral is below 2 by substitution t=sinh(Re v) and
cosh(Re v)≥|t|. Shifting each Fourier integral gives an alias
bound 4/(exp(2π·1.2·115)−1). The real tail is decreasing
and bounded after substitution by exp(−π sinh(6.4))/π.
Their sum is below 10⁻³⁵⁵. Higher K orders follow by the positive
three-term recurrence inside the interval arithmetic.

For n≥36 the code computes the Bessel sums directly. Put A=4π²j
for B_n(j,1). Using |S|≤m and the absolute Bessel series, the
omitted moduli above M cost at most

    4 A^n exp(A/((2n+1)(M+1)²)) M^(1−2n) / [(2n)! (2n−1)].

This bound is added to each computed coefficient. Small-order
checks against direct sums must use the corresponding tail bound.

## E28. Complete response including the threshold

Write P=I+R_band on band densities with support in 0<t≤3 and
|j|≤t. There are three open rows 0,1,2 after parity reduction.
Spin three has no open band interval. There is no inserted edge
atom. Let c(f) denote the threshold functional integrated against
the band density with coefficients −1,2,4 per sign. Define

    l=P⁻¹ M_band,       L(u)=P⁻¹ R_band(·,u)  (scalar input u),
    t₀=−c(l),           ζ(u)=−1−c(L(u)).

The clearing seed has density −l. The unit scalar seed is a direct
atom minus L(u) dω, including the threshold coefficient −1 of its
atom. This explains the minus sign on the positive inverse L.
For an exterior scalar linear observation O below 6, let

    raw = O[M−R l],     b(u)=O[R(·,u)−R L(u)].

Here R applied to a density includes integration with the row weights.
The anchor is built from u∈[6,9] with inner product using du/u.
It has normalization N=⟨ζ,ζ⟩ and response ⟨ζ,b⟩/N. The direct
anchor density ζ/N is zero on the observation region. It must be
added for a probe inside the anchor interval. The full response is

    raw + h b(g) + [6−t₀−h ζ(g)] ⟨ζ,b⟩/N.                         (1)

This follows by superposing CLM (2.19), (2.22) and (3.29). No term
is inferred from a size estimate for the repair.

### Finite rank and exact moments

Keep n=0,…,224 per spin. Normalize the basis on each band row by
its value at 3 and on the external scalar inputs by its value at 9.
Write Φ for synthesis on the band. The truncated kernel is Φ D Φ*,
with D containing the scaled diagonal coefficients. Write
G=Φ*Φ and A=I+DG. Then

    P_N⁻¹=I−Φ A⁻¹ D Φ*.

The script uses the inverse of this 675 by 675 matrix also to
compute the coefficient columns for l and L(u). All entries in G
are integrated by moments. For j>0 put t=j cosh v and integrate
2 cosh(nv) cosh(mv) from zero to acosh(3/j) before normalization.
For scalar terms integrate powers of √t with dt/t, including a log
when the exponent is zero on [6,9]. This also gives the anchor
inner products and the integrated exterior observations directly.
No energy quadrature enters this certificate.

### Why the bounds apply to the infinite operator

Use the weighted supremum norm with z₀(t)=√(t/3), z₁=z₂=1,
so |f|≤z ‖f‖. The normalized basis is bounded by z. Including both
signs, ∫z dω=2+2 acosh(3)+2 acosh(3/2)<8, and the norm of c is
below 17. This avoids the infinite reference measure at scalar zero.
The bounded weighted solutions are in the CLM Hilbert space, so
uniqueness there identifies them with the prescribed solutions.

For n≥225 and positive spins, the absolute Bessel series and
|S|≤m give |B_n(j,k)|≤4 ζ(2n) (4π²jk)^n exp(4π²jk/(2n+1))/(2n)!.
Apply |T_n(x)|≤(2|x|)^n for |x|≥1. For mixed and scalar blocks use
the displayed diagonal coefficients. All energy products in the
calculation are ≤3.08·9, including the negative vacuum seeds.
Division by the scalar band weight in either argument leaves a
positive power, so the same bound at the upper endpoint works.
With Z=16π²·3.08·9, the uniform omitted kernel and combined vacuum
tails are each bounded by

    1000 Z^225 / [450! (1−Z/(451·452))] < 10⁻¹⁷⁵ = δ.

The prefactor covers the four vacuum terms, ζ(2n)<2, at most two
divisors for mixed band spins and exp(16π²/451)<2. The same
estimate works for the probes below since their absolute weights
integrate to less than one. Hence ‖P−P_N‖≤8δ. The script verifies

    ‖P_N⁻¹‖ ≤ 1+8 Σ |(A⁻¹ D)_{ij}| < 10⁴⁵.

For each right hand side used in l,L, the truncated solution has
norm below 10⁷² by the checked absolute coefficient sums, uniformly
over scalar inputs since the normalized powers are ≤1. The Neumann
bound for the solution error is at most

    2·10⁴⁵ (δ+8δ·10⁷²) < 2·10⁻⁵⁷.

Thus t₀ and ζ need less than 10⁻⁵⁰ additional radius. The observation
row has truncated coefficient sum below 10²¹, so direct tail,
kernel error on the truncated solution and propagated solution error
together need less than 10⁻²⁸ radius in raw and b. For the finite
polynomials the code checks 2·10⁻³²<N<3·10⁻³² and ⟨b,b⟩<10²⁶.
Since log(9/6)<1, Cauchy–Schwarz bounds the additional radii for N
and ⟨ζ,b⟩ by 10⁻⁶⁴ and 10⁻³⁶ respectively. The full denominator
therefore stays positive. Insert these radii before evaluating (1)
with h at the endpoints. Affinity covers every intermediate count.

## E29. Point and integrated results with an isolated first scalar

For an upper endpoint v the mass probe integrates dμ₀=ρ₀(t) dt/t
over (3,v]. The first moment uses the nonnegative factor √t−√3.
Rescaling this factor to the interval [0,1] does not change the
sign. The numbers below are conservative upper bounds for all h
in E15, rounded toward zero after checking the two endpoint balls.

| Probe | Upper bound |
|---|---:|
| Density relative to dt/t at 3.05 | −2.77 × 10²⁵ |
| Mass through 3.05 | −1.05 × 10²³ |
| First moment through 3.05 | −2.62 × 10²¹ |
| Mass through 3.08 | −2.54 × 10²³ |
| First moment through 3.08 | −5.20 × 10²¹ |

The finite inverse bound is below 2.16 × 10⁴⁴. The enclosed N is
about 2.81011015 × 10⁻³². At 3.05 the response including the
anchor is approximately −3.63389460 × 10²⁵ + 36178.16546 h.
Endpoint signs also hold over the real relaxation of the count.
The small anchor normalization makes its contribution important.

**Scope.** Positive atoms cannot reproduce a negative cell mass,
even allowing arbitrary real weights ≥0. If either chosen endpoint
is the left edge of an endpoint-selection window, CLM (4.3) fails
its initial mass condition there. This is stronger than detecting
a negative patch inside a signed cell. CLM explicitly permits such
patches. The actual fixed-cutoff prescription in Table 1 and (4.18)
starts the scalar row with endpoint in [3072,3073] when B=3. The
tests above do not cover that schedule, changes of the initial seed
or later shifts by other repairs. They do not refute the published
large-charge result. A signed auxiliary continuum is not itself a
physical state count.

### E30. Varying the inserted spins and energies

For a band atom at (u,j), write v for its vector of normalized basis
values on the j block and zeros elsewhere. Put U=A⁻¹D, Y for the
row of the direct truncated scalar probe on the normalized band
basis, and c for the row of threshold moments. Then the unanchored
response and the threshold are respectively

    (Y−Y G U)v,       c_j−c U v.

Subtract the threshold times the anchor response in (1). There is
no need to pair spins in the physical input. Reflection commutes with
the kernel and inverse. An odd seed has zero scalar output and zero
threshold, so the scalar response to a single signed atom equals
that to its even projection with half the weight on each sign.

For spin three the only allowed band point is u=3. Form its
unintegrated column directly with k=3 in the kernel and apply A⁻¹
to that column as for an exterior scalar input. Its threshold before
correction is four. The maximum spin product is now six, covered
by the arithmetic table and the same tail estimates. For the
interior blocks ‖Uv‖ in coefficient sum is below 10⁴⁵ by the
bound on U. For the spin-three column the script checks 10⁷².
Thus the same absolute allowances for each threshold and raw probe
remain valid.

The script evaluates the band polynomial in a variable normalized
to [−1,1], affine in √u for scalar inputs and u for spinning inputs.
It evaluates the lower endpoint exactly and also covers the interval
by 256 closed Arb balls. This second test gives a conservative upper
bound on the response for moving a single atom anywhere in the band.

**Result for arbitrary retained band data.** Suppose the entire
positive band input is supported at 11/4≤u≤3 and could be preserved
in a full positive completion. By E15 the total count is at most
1,027,686,414,889,880,877,018 including u=3. The upper test there
counts the right endpoint with weight one. The spin-averaged
calculation includes arbitrary asymmetric populations and all
possible spins, including the two signs at the edge.

| Scalar probe | Upper response per added copy anywhere in the band | Upper total after all insertions |
|---|---:|---:|
| Mass through 3.05 | 58 | −4.5 × 10²² |
| First moment through 3.05 | 2.5 | −6 × 10²⁰ |
| Mass through 3.08 | 272 | −3.9 × 10²² |

These upper totals include the cleared-band intercept. For example
the 3.05 mass before insertions is below −1.0566 × 10²³. Even
adding 58 times the full count bound leaves it negative. This
excludes starting the specified scalar replacement with either
of those two **fixed** endpoints for any such band population.
It does not exclude starting elsewhere. At the isolated first
energy the stricter E15 count applies. All five signs in E29 stay
negative for arbitrary mixtures of the allowed spins at Δ=8.
The coarser full-band estimates alone did not decide the point
density or first moment through 3.08 for freely moving inputs.

## Review and replay

**Prior exposure and failures.** The first direct attempt at
collocation lost accuracy in library evaluations of K at large
arguments and failed in the solve. The bounded trapezoidal rule
replaced that route. Two diagnostic sizes, 38 modes at height .5
and 62 at .53, agreed to better than 10⁻⁶⁷ absolute on the first
20 orders and six frequencies. Direct convergent Bessel sums were
checked at n=3,10,19 with 32 moduli and their analytic tails.
These checks alone cannot validate continuation at n=0.

The initial implementation had an extra factor two on the
scalar-scalar kernel. The corrected quadrature still gave a different
anchor normalization from the exact moment method. Its seed columns
already included the inverse minus sign, so the threshold needed
−1 plus the signed column threshold. Correcting this gave agreement
including N and the probe at 3.05. The diagnostic discarded values
are not evidence. Tests now cover these failure modes, negative
vacuum seeds, divisor weights, Chebyshev interpolation, analytic
tails and the independent band quadrature. The latter shares the
kernel with the finite rank calculation.

Five isolated internal reviews were conducted. The first four covered the arithmetic
identity, complete response, Niebur enclosure and finite-rank
normalization. The first two derived the separate scalar factor
and threshold sign. The arithmetic audit passed the proposed
truncation bounds assuming regular Fourier continuation. The inverse
review confirmed the finite equations, flagged the diagnostic sign
and required a full perturbation analysis. The error propagation
and numerical solve above are the lead's checks. The two latter
reviews were static. The fifth review independently checked the E30
extension and totals given the inverse, error allowances and threshold
weights. In particular the spin-three weight is 2d(3)=4 by CLM (3.5).
No external replication or priority claim.

**Replay.** From the repository root, with python-flint 0.9.0, after
the live quota check and with the monitor running for long work:

```sh
export PYTHONPATH="$PWD/.venv-bootstrap/lib/python3.14/site-packages:$PWD/scripts"
export OPENBLAS_NUM_THREADS=1
work=$(mktemp -d)
python scripts/einstein_niebur.py "$work/coeff.json" --size 94 --count 36 --dps 230 --enclose
cmp "$work/coeff.json" data/derived/einstein/niebur-94.json
python scripts/einstein_band_response.py "$work/coeff.json" 225 > "$work/repair.txt"
python scripts/einstein_cell_check.py "$work/repair.txt"
python tests/test_einstein_repair.py -v
```

Use the table generated in this replay. The second script assumes
the input enclosures were computed by that procedure. Assertions
must be enabled. The retained JSON SHA256 is
`87a3cab4795572525b8ce6bb8f8af69e545862745d853a70e05a2f7dfbd141f7`.
For additional diagnostic points below the direct anchor run
`python scripts/einstein_repair.py "$work/coeff.json"`. That program
uses quadrature and midpoint solves, with no certificate.

The [saved run](../data/derived/einstein/repair-225.txt) allows a
quick check of the arithmetic conclusion. The checker assumes those
printed intervals came from the full calculation. The Niebur table
was regenerated identically. Eight new regression tests and 54
earlier ones passed. The full matrix replay is separate.

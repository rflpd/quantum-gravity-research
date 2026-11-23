**Independent model scrutiny of the phase-balanced Mellin convolution**

2026-10-24. The proposed H=1 convolution is exactly the same finite
square-lattice reduced inverse as the existing adapter. The inspected
implementation has the correct amplitude, frequency indexing, Gamma
factors, phase split, crossing factors and explicit residues. The retained
pilot supports useful finite-case FFT evaluation on the tested large grid.
It does not establish uniform floating-point accuracy, or an absolute
1e-8 numerical implementation bound. The supplemental residue audit
exhibits a shared component discrepancy above 1e-8 that the original
comparison cannot detect. This is model scrutiny, not human peer review;
the broader scientific goal remains incomplete.

I read the [proposal](holographic_mixed_mellin_convolution_next_20261024.md),
[protocol](holographic_mixed_mellin_convolution_protocol_20261024.md),
[implementation](../scripts/holographic_mixed_mellin_convolution.py), existing
[complex adapter](../scripts/holographic_mixed_complex_exchange.py), its
retained results, the original inverse, and the
[Mellin budget review](holographic_mixed_mellin_budget_review_20261024.md).
I subsequently inspected the parent's retained pilot and supplemental
residue evidence. I performed no new F1 evaluations, quadratures, or
pilot runs. Read-only checks below comprise artifact hashes and arithmetic
on saved results. Only this review file was written.

The algebra assumes physical D=3/2, H=1, unit two-point normalization,
the previously fixed contact prescription, and the coefficient of G.
Let alpha=c+ix, beta=c+iy, s=-2alpha and t=2(alpha+beta). Then

```text
M_N/G = -2D^2/Gamma(D)^2 s(s+t) S_N(t) - C0
      = cP alpha beta S_N(t) - C0,
cP = 8D^2/Gamma(D)^2 = 72/pi,
C0 = 2D^2 Gamma(2D-1)/Gamma(D)^4 = 72/pi^2,
S_N(t) = sum_(m=0)^(N-1) w_m/(t-2m),
w_0 = 1,
w_m/w_(m-1) = (m-D)^2/[m(m+1)]  (m>=1).
```

In particular w_1=1/8, w_2=1/192 and w_3=1/1024. The positive exchange
coefficient follows from s(s+t)=-4alpha beta. The negative regular
constant is exact, independent of N. Truncating raw residues before the
infinite-sum cancellation instead leaves an extra linear term, as the
budget review demonstrated; that is a different approximation. Neither
the m=0 spectral term nor C0 is removed by adding the leading-pole
correction. An additional G would change the target.

For p=Im LU, q=Im(LU-LV), use the stated A_i, B_j, C_k and lambda.
Expanding V=(alpha A)*(alpha B) and W=A*B gives, for k=i+j,

```text
A_i B_j C_(i+j)
 = Gamma(alpha_i)^2 Gamma(alpha_j)^2
   Gamma(D-alpha_i-alpha_j)^2
   exp[i x_i LU + i x_j(LU-LV)].
```

Indeed the three real exponents add to
`-(p-lambda)x_i-(q-lambda)x_j-lambda(x_i+x_j)=-p x_i-q x_j`.
The remaining oscillatory phases supply the real parts of the two logs.
Thus the fixed-contour contribution is exactly

```text
I(LU,LV) = exp[c(2LU-LV)] h^2/(2pi)^2
           sum_k C_k [cP S_k V_k - C0 W_k].
```

There is no missing Jacobian, convolution quadrature weight, or FFT-size
factor. These are complex Gamma squares, not squared moduli. The
recurrence `alpha Gamma(alpha)^2 = Gamma(alpha+1)Gamma(alpha)` supplies
one alpha, whereas `Gamma(alpha+1)^2` would supply alpha squared.
The implementation correctly multiplies A and B by alpha once each.
In bounds, `|alpha|^2 |Gamma(alpha)|^2` is instead
`|Gamma(alpha+1)|^2`; confusing that modulus identity with the complex
inverse changes its phase and amplitude. The argument here concerns H=1;
it does not validate dropping the additional general-H polynomial terms.

For input array positions a,b=0,...,2n, the mathematical indices are
i=a-n, j=b-n. Output position r=a+b represents k=r-2n. Consequently

```text
input length = 2n+1; linear output length = 4n+1;
z[r] = (r-2n)h;
central output position = 2n;
S[r] denominator = 4c + 2i z[r] - 2m.
```

All output entries, including both endpoints, are retained. Padding each
input to an FFT length at least 4n+1, multiplying transforms without
conjugation, applying the default inverse transform and retaining the
first 4n+1 entries implements this convolution. No fftshift, correlation,
central crop, real projection, or additional normalization belongs here.
The inspected `linear`, `grid`, and `seed` follow these rules. The actual
large grid has n=5334, input length 10669, output length 21337 and FFT
length 21384. The actual window is nh, not the nominal cutoff160.

An elementary index countercontrol needs no F1 value: for n=1, impulses
at input positions (0,0), (0,2), and (2,2) must land at output positions
0,2,4, representing k=-2,0,2. Padding to length3 wraps the last into
position1. Complex impulse amplitudes distinguish multiplication from
conjugating one transform. This isolates indexing more sharply than a
single final scalar comparison.

The finite sum identity requires common spacing and the stated centered
square; the reviewed budget additionally requires finite continued logs,
N>=2, h>0, positive finite cutoff, 0<c<1/2 and
`eta=2pi-max(|p|,|q|,|p-q|)>0`. The code enforces these ordinary input
conditions. A positive gap alone does not bound proximity of c to an
exchange/Gamma pole, or bound arbitrarily large real logs. The c=.30
test shifts both contours equally; it does not test asymmetric a,b
contours, whose external factor would be `exp[(a+b)LU-b LV]`.
No asymmetric implementation is needed to consume the existing analytic
mesh bound.

The midpoint lambda minimizes the largest of the three tilt magnitudes,
and each is at most pi-eta/2. Tilted squared Gamma magnitudes have
exponential decay with rate at least eta/2, up to polynomial factors.
Combining logGamma and tilt before exponentiation avoids first losing
a Gamma factor to underflow and then multiplying by a huge exponential.
This is a range-management improvement, not a rounding-error theorem.

For the three channels the phase pairs are respectively
`(p,q)`, `(p-q,-q)` and `(-p,q-p)`. Their eta agrees, but their midpoint
tilts generally differ. With p=q=4.8, the direct lambda is 2.4 and both
crossed midpoint tilts are -2.4. Reusing +2.4 would produce a tilt -7.2
in a crossed channel, outside the Gamma strip. Crucially, using any one
lambda consistently in all three factors STILL preserves the exact
finite sum. Therefore a small exact-value comparison need not detect
failure to rebalance a channel; it is the decay/range argument that fails.
The implementation recomputes lambda inside every seed and checks all
three tilt magnitudes. This directly addresses that countercontrol.

The complete seed and reduced three-channel function are

```text
E(LU,LV) = I(LU,LV) + P(LV),
P(L) = 2D^2 [L coth(L/2)-2],  P(0)=0,
F1 = E(LU,LV) + exp[D(LU-LV)] E(LV,LU)
                  + exp[D LU] E(-LU,LV-LU).
```

The residue has a positive prefactor and lies outside the fixed-contour
external factor and lattice measure. It receives the same crossing
factor as its seed. Its small-L series is
`2D^2[L^2/6-L^4/360+L^6/15120-L^8/604800+...]`; it is even, and zero
is removable. The remaining nonzero residue poles occur at 2pi i times
nonzero integers, on or beyond the phase-domain boundary. A useful exact
normalization check is P(i pi)=-4D^2. Continued logs must remain those
supplied by the source calculation: exponentiating and taking fresh
principal logs changes these formulas. The thermal intrapair factors
remain outside this reduced F1. The inspected code preserves these
conventions and retains complex values throughout.

I checked the retained [report](../data/derived/holographic-mixed-mellin-convolution-v1/report.json)
against all its input and artifact hashes; they match. The report records
seven passing gates and 36 cases: 10 small references, 18 retained-case
replays, and eight large probes. Arithmetic on the saved records confirms
the maximum small normalized discrepancy 1.01992e-14 and maximum retained
channel absolute discrepancy 1.28795e-14. The wrong circular and omitted
third-tilt controls change the seed by 1.72731 and .771507 respectively.
These are parent-produced evaluations inspected here, not independent
reruns.

The small reference independently builds its recurrence, spectral sum,
Gamma products, external phases and residues at 80 digits, with no
balanced factors or FFT helper. It evaluates the exact represented
binary64 logs and grid parameters at higher precision. That is a useful
independent formula/reference route for those small lattices; conversion
of its result to binary64 for comparison does not certify 80-digit
accuracy of the FFT. The tiled large reference independently contracts
the balanced double sum, but shares the binary64 sequences, spectral
array, special functions, explicit residue and crossing factors. It uses
NumPy row sums and compensated outer summation, not compensated summation
of every individual lattice term. Its independence is specifically from
FFT convolution, not from the rest of the evaluator.

There are two qualifications to the protocol controls:

- Step6 says compare every seed. `large_case` actually compares channels
  after their crossing prefactors. For a factor f the tested quantity is
  `|f delta E|/(1+|f E_ref|)`, not `|delta E|/(1+|E_ref|)`; a small
  |f| can hide a seed discrepancy. No separate large total-discrepancy
  gate is implemented either. These observations do not reveal an
  algebra error or invalidate the recorded channel gates. A later
  qualification should retain the unweighted seeds, fixed-contour pieces,
  residues, weighted channels and total separately, with explicit scales.
- The deliberately wrong circular path uses `np.resize` to repeat its
  short cyclic result across the long output. Its failed scalar gate
  detects that deliberately wrong composite construction. It is not an
  exhaustive test of every underpadding or output-alignment error. The
  impulse controls above provide an unambiguous complementary check.

The eight [large records](../data/derived/holographic-mixed-mellin-convolution-v1/large.json)
give maximum normalized padding/tiled discrepancies about 2.75e-16.
Direct subtraction of their saved channel arrays gives at most
6.36e-14 absolute discrepancy; the very large second synthetic-LU
channel is identical between the compared routes. The total magnitude
there is about 4.75e7, so a normalized threshold5e-11 would in general
permit an absolute difference of order .0024. Small normalized differences,
even the much smaller observed absolute differences, do not measure a
shared error. Identical rounded totals also can conceal differences in
their much smaller constituent channels.

The parent's subsequent
[residue protocol](holographic_mixed_convolution_residue_protocol_20261024.md),
[audit script](../scripts/holographic_mixed_convolution_residue_audit.py), and
[retained audit](../data/derived/holographic-mixed-mellin-convolution-v1/residue-audit.json)
make this limitation concrete. I inspected the formulas and verified its
input hashes. Starting from the same represented binary64 input logs,
the reference transforms logs and evaluates all three residue/crossing
contributions at 60 and 90 digits; their normalized changes are below
6.1e-61. For synthetic-lu-phase the second residue contribution differs
from its binary64 assembly by 6.35476e-8, and the sum of the three
residues by 6.61237e-8. The corresponding synthetic-LV maximum is about
2.83e-9. The six physical probes have much smaller discrepancies.

These observations establish a component accuracy limitation that the
shared FFT/tiled calculation cannot see. They do not prove the full F1
error exceeds 1e-8: the fixed part could have an error with either sign,
and separately assembling residues is not bitwise identical to assembling
whole seeds and then multiplying. Precision agreement is not an outward
interval enclosure. The result is neither a physics anomaly nor a new
failure of the exact factorization, and it does not retroactively fail
the original normalized gates. It does rule out presenting those gates
as a complete absolute1e-8 numerical certificate. Evaluating only the
residue at higher precision and immediately rounding it before large
crossing factors is not sufficient; transformations, powers, component
assembly and final rounding need a consistent precision/error treatment.

Other numerical premises remain open even if that shared component is
improved. FFT convolution can have small absolute error yet large relative
error in a cancellation-dominated output coefficient; noise from large
coefficients can dominate tiny true coefficients. There is also
cancellation between exchange and regular terms, across frequency bins,
between fixed integral and residue, and between channels. `math.fsum`
only improves the addition of its supplied rounded terms; it cannot
repair prior products, FFTs or special-function errors. Neither doubling
FFT padding nor repeating the same transform bounds these common errors.

For example, the saved ratio `sum_abs_final_terms/abs(fixed)` is about
2852 in the second synthetic-LV seed. That is a useful final-summation
cancellation diagnostic, not a bound on convolution conditioning, and
the complete seed is dominated by its residue. Residue-inclusive
agreement can therefore conceal poor accuracy of a small fixed part.
Factor maxima likewise indicate finite range, not accurate small tails.
The present code permits underflow; a future numerical bound must account
for discarded subnormal/zero sequence values, exponent/phase reduction,
Gamma evaluation, weight recurrence and spectral accumulation, rather
than assuming their errors vanish. Floating `x_i+x_j` and `z_(i+j)`
also need not be bitwise identical although the exact lattice identity
holds. Finite checks should include final weighted channels as well as
the factors and seeds when expanding the input range.

One precise way to organize a future error analysis is to freeze exact
input factors and propagate convolution perturbations through

```text
|delta I| <= |exp[c(2LU-LV)]| h^2/(2pi)^2
            sum_k |C_k| [cP |S_k| |delta V_k| + C0 |delta W_k|].
```

This elementary inequality is only the convolution-error contribution.
It requires actual bounds on delta V and delta W; padding agreement is
not such a bound. Errors in C, S, alpha, logGamma, exponentials, the
outside factor and final arithmetic require additional terms, followed
by residue/crossing and supplied-log errors. Bounds for a particular
case, with controlled fallbacks when cancellation or range is excessive,
can be useful before a full uniform theorem. For an all-source claim
the same numerical accounting must be uniform on the relevant source
and modular domain. The synthetic bounding real-log pair is justified
as a spatial envelope in the prior exact-arithmetic argument, not as a
worst-case input for oscillatory numerical conditioning. Sampling it
does not exhaust that domain.

Useful additional countercontrols, for a separately declared future
qualification rather than changes to the frozen pilot, are direct
per-channel tilt assertions; impulse/end-bin convolution tests; isolated
recurrence and Gamma-product checks; and separate fixed-part,
residue/crossing, channel and total comparisons. Independent high-precision
or enclosed evaluation of difficult components addresses errors shared
by the existing two paths. Larger precision or compensated direct
contraction can be a fallback; higher precision only in the final sum
cannot restore information already lost upstream. Tightening a normalized
threshold alone does not repair a missing absolute error allocation.

The resource claim is useful within these limits. The inspected grid
build loops over poles on 4n+1 spectral arguments and does not allocate
an N by n spectral matrix. Its spectral work remains O(N n), as in the
old kernel. The convolution replaces the remaining quadratic contraction
with O(n log n) work and linear workspace per evaluation; fixed-grid
caching does not reduce the number of four-source tuples. The recorded
warm three-channel FFT takes about .102 seconds, versus8.76--9.81 seconds
for this tiled comparison using the same cached grid. This is a measured
comparison with that implementation, not a measured speedup against the
old dense implementation or an N-fold spectral improvement. Concurrent
worker scheduling and warm caches are part of those timings.

The roughly3.34MB traced grid-plus-FFT peak and58MB process RSS are
distinct measurements. RSS includes interpreter/inherited state and is
a process high-water mark; tracing may not cover every native allocation.
Neither number is aggregate memory for all workers. The1.821GB figure
is the hypothetical storage of one10669-square complex128 matrix,
not measured old-process memory. The code's untraced warm FFT timing is
separate from the traced run; the reported grid-build timing is traced.
These distinctions support a credible finite-grid feasibility observation
without a portable memory or performance theorem.

The appropriate conclusion is GO for bounded pointwise use and further
numerical qualification of this exact algebraic optimization. A uniform
roundoff theorem is not a prerequisite to learning from the existing
large-phase pilot. It is, however, incorrect to attach the exact-arithmetic
pole+mesh+window budget to the computed floating value without its
additional numerical error. Source quadrature/compression, compact
modular quadrature, numerical normalization, finite-G derivative control
and independent bulk reconstruction remain separate outstanding work.
No source integral or entropy completion follows from these gates.

Read-snapshot receipts:

```text
docs/holographic_mixed_mellin_convolution_next_20261024.md
  ec715a71ec10c308ad5b9707f239bf3cf5f414d6fdaadf380661ace246dd8219
docs/holographic_mixed_mellin_convolution_protocol_20261024.md
  74f9bdaf64d54b13e5f19d32c34ff7d18438361c71f960c0a6710d874a3de2ce
scripts/holographic_mixed_mellin_convolution.py
  0230110870c60e904181b52b8500ce6cfad893a1d5903e3189d0d4f540eef006
docs/holographic_mixed_mellin_budget_review_20261024.md
  f8b4e6736ba1874cd2b846ab86b12e22a26d2706551b22777b96b752752ab1b0
scripts/holographic_mixed_complex_exchange.py
  a88f299e8d24e4db52d1e314b448d5d51e818da00d1519ff1fd6e35cbfbf82f4
scripts/holographic_mellin_inverse.py
  8f3f2bfa65363efa8890c122de1d031514c627c6d6d410deb9e9b7dbeb297d80
data/derived/holographic-mixed-mellin-convolution-v1/report.json
  7afe67f979a70c99427c82a4a378bdcc57a4fed93aa7642c43e5f17b2425cb15
data/derived/holographic-mixed-mellin-convolution-v1/large.json
  b74a3a513c952751b2d5e5587fe1bd3ae422f84ce2cfcfb5c0220c53f908046c
docs/holographic_mixed_convolution_residue_protocol_20261024.md
  9032538518f602368503852219c1eddde0fb9ff6df2a4f28348657e5074aeed9
scripts/holographic_mixed_convolution_residue_audit.py
  8490aa99f2c7747a33943b742b41921f55dbe468cfbfeb0c1609dfbcac558efc
data/derived/holographic-mixed-mellin-convolution-v1/residue-audit.json
  988997f93a3c410e31acfdcdd75f07510d4c8833a37f6e73bdaab92d57242dc8
```

**Bounded addendum: retained precise-assembly correction, 2026-10-24.**

I inspected the separate
[adapter](../scripts/holographic_mixed_precise_assembly.py),
[protocol](holographic_mixed_precise_assembly_protocol_20261024.md) and
[retained report](../data/derived/holographic-mixed-precise-assembly-v1/report.json),
including its small and large records. Its input and artifact hashes
match. This is a code/formula and saved-evidence review only: no numerical
evaluation or test was rerun. The original review and v1 gates above
remain unchanged.

The correction preserves the analytic prescription. `raw_sum` retains
`sum C*(cP*S*V-C0*W)` with the inherited binary64 constants, spectral
truncation and negative contact constant. It contains neither the seed's
external exponential nor its step measure nor its explicit residue.
For each channel the adapter then computes

```text
fixed_channel = crossing * exp[c(2a-b)] * h^2/(4pi^2) * raw_sum,
residue_channel = crossing * 2D^2[b coth(b/2)-2],
channel = fixed_channel + residue_channel,
```

at the requested assembly precision, taking the residue to be zero at
b=0. The log pairs are `(u,v)`, `(v,u)`, `(-u,v-u)` and the crossing
factors are `1`, `exp[D(u-v)]`, `exp[Du]`. Thus the measure occurs once,
the residue stays outside the fixed-contour factor, and crossing
multiplies both pieces. No contact term, m=0 pole, physical G factor or
channel convention is changed. The supplied binary64 c and h are imported
as represented values before the higher-precision outer calculation.

The protocol correctly calls this mixed precision. Python forms the FFT
channel pairs first, including rounded `lv-lu`; `conv.sequences` also
forms channel-log differences in binary64. Gamma values, phases, weights,
cP, C0, FFTs and the compensated raw sum remain binary64. Inside mpmath,
the original represented log components are imported and transformed
anew at 50/80 digits for outer assembly. These transformations therefore
need not equal the rounded channel logs used inside the FFT. Importing
the raw sum at high precision does not recover its lost information.
The result is a hybrid approximation to the same analytic target, not
an 80-digit evaluation of that entire finite lattice. The rounded-log
mismatch is an additional error contribution, correctly left unbounded
alongside Gamma/FFT and input errors. Serialized decimal output does
not change this accuracy status.

The retained evidence records three passing gates, ten small cases and
eight large cases in1.6601seconds. The maximum small-reference normalized
discrepancy is9.73e-15. All repeated raw sums agree exactly, and the
largest normalized 50/80-digit channel change is1.39e-50. That precision
gate conditions on the same raw binary64 result; it neither tests its
accuracy nor independently gates the total. The maximum residue-channel
discrepancy is2.84e-63 against the stored reference from the independent
90-digit residue audit. That reference was serialized to70 significant
digits, which limits interpretation of this tiny difference. The maximum
old/new complete-channel shift is6.95061e-8, not a bound on the remaining
channel error. These are inspected parent-produced results.

This addresses the observed shared residue/crossing assembly limitation
on these samples and avoids rounding those components back to binary64
before combining them. It supplies no uniform absolute1e-8 qualification,
outward enclosure, source integral or full F1 error proof. The false
qualification flags in the new report accurately preserve that scope.
The separately planned raw/fixed/unweighted-seed/channel/total comparisons
and impulse tests were not inspected in this addendum; the earlier Step6
qualification is therefore not marked closed here. This completes the
requested bounded model-review addendum. The broader goal remains
incomplete.

Addendum read-snapshot receipts:

```text
scripts/holographic_mixed_precise_assembly.py
  2126ee1f524a3eae09f64fbecddfb036083fc926a38ef8f6ff3e50fe338be835
docs/holographic_mixed_precise_assembly_protocol_20261024.md
  7d99679bb3137eeb691689fa5ee7f48f7da1708afbee8a28ef6c0b4218fc59a1
data/derived/holographic-mixed-precise-assembly-v1/report.json
  0a4a3014f4a8d29f67c182eb44d352f35f7e7b14f4a9c267d0659cbdd2db6a0f
data/derived/holographic-mixed-precise-assembly-v1/large.json
  dedc2849eaa8373b4a158552854b30208fbfb823a327b3a21125a31d2f6e12d3
```

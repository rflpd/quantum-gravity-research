# Fixed-wall Euclidean external inversion is well defined

## Tensor bounds and existence

For the prescribed cap-source radial family at fixed w>0, z>=w,
G=1, the external inverse Fourier transform exists absolutely. It is
smooth at finite bulk depth and decays in the boundary spatial variables.
This is an existence/regularity result for that finite-wall family,
not a numerical position-space value or physical state-selected inverse.

Let M be the absolute mass of BOTH source caps, C=16*pi^2/sqrt(2),
p=|P|, rho=|u|, Q=|u+P/2|+|u-P/2|. Since Q>=max(p,2rho),

```text
exp(-wQ) <= exp(-wp/2)*exp(-w*rho).
```

The preceding full tensor kernel bounds therefore imply

```text
||C2(P)||_F <= 3*C*M*p^2/(8*pi*w)*exp(-wp/2)
||R(t,P)||_F <= C*M*(3+sqrt(2))/(4*pi*t)*exp(-tp/2), t>=w
||C0(P)||_F <= C*M/(8*pi*w)*exp(-wp/2)*[
                  3*w^2*p^2+2*(3+sqrt(2))].
```

For q=z^2*C2+C0+R(z), a convenient conservative combined bound is

```text
||q(z,P)||_F <= C*M/(8*pi*w)*exp(-wp/2)*(A*p^2+B)
A=3*(z^2+w^2), B=2*(3+sqrt(2))*(1+w/z).
```

The bound is integrable against d^2P/(2*pi)^2 and remains integrable
after any finite polynomial momentum factor. The internal rho^-1
singularity is integrable in two dimensions, so the joint internal and
external integrals are absolutely convergent as well. Fubini is allowed.
Tangential derivatives may be passed through the inverse transform.
Every such derivative decays as |X| tends to infinity by the
Riemann-Lebesgue lemma; this argument supplies no quantitative decay rate.

The inverse is holomorphic for ||Im X||_2<w/2, uniformly on compact
subtubes. This small fixed-wall tube does NOT prove continuation to an
arbitrary real Lorentzian horizon. It collapses as w goes to zero.

For n>=1 direct differentiation of the exact radial remainder gives

```text
||partial_z^n R_integrand(z)||_F
 <= C*M*exp(-zQ)*[z*Q^n+(n+1+sqrt(2))*Q^(n-1)].
```

On w<=z<=Z<infinity, use Q<=2rho+p and the same exponential split
to dominate every mixed radial/tangential derivative. Thus the
prescribed Euclidean response is smooth on these closed finite-depth
collars. The wall data and linear bulk equations survive inversion.
No outer-end regularity, uniform zero-wall limit or causal prescription
is implied by this result.

## Exact mass envelopes

The actual source map has r=exp(-s-.5), 0<s<2,
j(s)=exp(-s-1/s-1/(2-s)). Angular integration gives

```text
M=16*integral_0^2 j(s)*r^3*(1+4*r^2+r^4)/(1-r^2)^5 ds.
```

This includes both caps. The angular identity follows by differentiating
the elementary integral of 1/(a+b*cos(phi)) twice in a; here
a=1+r^2, b=2r. The remaining positive rational factor increases with r
and therefore decreases with s. On [lo,hi] the source bump satisfies

```text
exp(-hi-1/lo-1/(2-hi)) <= j(s)
 <= exp(-lo-1/hi-1/(2-lo)),
```

with a zero lower bound on intervals touching either endpoint. Product
endpoint envelopes integrate to rigorous analytic upper/lower sums.
The script evaluates these sums using 35-digit mpmath interval
arithmetic and rounds exported floating endpoints outward.

With 2048 subdivisions, the resulting enclosure is

```text
0.06313152710130387 <= M <= 0.06400319043077128.
```

Both independent source-grid estimates, approximately 0.0635657083808,
lie inside the coarser and finer enclosures. This replaces an estimated
mass by a conservative interval envelope for the new truncation budget.
It relies on the interval arithmetic backend and the stated source
formula, not formal verification of that backend or of the whole model.

## External truncation budget

Uniformly in real X, omission of |P|>Lambda gives

```text
||Delta q(z,X)||_F <= C*M/(16*pi^2*w)
                    *integral_Lambda^infinity p*exp(-wp/2)*(A*p^2+B)dp.
```

For h=q/z^2 divide by z^2. Exponential moments are evaluated exactly as

```text
integral_Lambda^infinity p^n exp(-a*p)dp
 = exp(-a*Lambda)*sum_(k=0)^n n!/k!*Lambda^k/a^(n-k+1).
```

Interval evaluation with the upper mass envelope gives metric tails
below 1e-6 at w=.08 for integer cutoffs Lambda=960 at z=.2 and
Lambda=957 at z=.6. Upper bounds are respectively 9.918e-7 and
9.722e-7. These cutoffs are sufficient, not necessary: using only M
throws away substantial source cancellation and momentum decay.
The bound covers the external truncation error ONLY, not inner-loop
quadrature, external quadrature, or source-discretization error.

Closed moments agree with independent numerical quadrature to relative
1.653e-16 at the checked cutoffs. Four protocol gates and three focused
tests pass. No actual position-space metric value was computed here.

Report: data/derived/holographic-bulk-cap-external-v1/report.json
SHA256 9219a85fbbfd21db97f586056a4e4a6ff63d72af5dcd672097506d7083a14052.
Full replay matches including four input hashes. All jobs finished;
no thresholds changed after running.

## Reproduction and internal challenge

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_external.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_external.py
```

Harvey (01a13608-335e-75f3-8b50-01f1b00bcf2c) independently reviewed
the tensor constants, external normalization, convergence scope and
radial derivative bound without editing. The review confirmed the
fixed-wall theorem and required a true upper mass bound for a certified
tail budget; the envelope construction above supplies that input.
The review did not independently certify the interval implementation.
This is internal review, not external expert validation or novelty proof.

Next evaluate the position-space metric with a controlled integration
strategy that uses more source structure than this deliberately loose
bound, while preserving the growing radial term and all shear. The
global gauge, boundary-reference/state choice, actual modular surface
term and full entropy remain separate unfinished requirements.

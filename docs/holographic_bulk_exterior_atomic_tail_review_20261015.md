# Exterior Atomic Radial Tail Transfer Review

2026-10-15. Independent narrow audit in `/home/rfl/jwst`. Only this document
was written. No production job, integration, report generation, frozen-input
edit, or process control was performed. Cheap in-memory checks used Python
with bytecode disabled and numerical library threads limited to one.

## Finding

Yes: the existing radial and direction-aware exterior tail majorants transfer
to the frozen positive radial36 atomic measure, with exact continuous capped
Gaussian boundary legs and the original source64 center weights. The proposed
mass, support, positivity, and three moment conditions are sufficient. They
hold in the local 60-digit interval check below. A supplementary certificate
should bind these checks to the actual production arrays and explicitly state
which scalar coefficient convention it certifies.

This is a bound on the omitted ideal-source exterior response. It does not
certify the finite Fourier/cap implementation, continuous radial equivalence,
finite-ball integration, the full exterior response, collar response, full
metric, or entropy. Existing reports explicitly describing a continuous
`raw/Q` target remain reports about that target; this review does not rewrite
their scope or provenance.

Inspected sources: the source-bound review, radial-tail derivation, spatial-tail
review, Fourier-ring review (including its interface follow-up), and exterior
tail feasibility note dated 20261015; the corresponding source/radial/spatial
bound scripts; `holographic_bulk_exterior_fourier_ring.py`,
`holographic_bulk_continuum_collar.py`, `holographic_bulk_continuum_exterior.py`,
`holographic_bulk_collar_smear_transport.py`,
`holographic_bulk_regulated_quantum_ward.py`, and `source_grid` in
`holographic_bulk_metric.py`. Script paths are relative to `scripts/`.

## Precise Transfer Statement

Treat stored binary R=float(.4), epsilon=float(.04), ell=float(.16), GAP,
Q=CollarWeight(.04,.4,36).normalization, and center coordinates as exact real
numbers. Freeze the output array of the actual expression

    a = weight.measure * weight.base(weight.z)[0]
    r = weight.z

Each a_j is the resulting binary float, not an exact recomputation of
measure_j*raw(r_j)/Q. Radial order36 has 72 atoms: 36 in each half interval.
Let N=sqrt(2*pi) be exact and define

    mu = sum_j a_j delta_(r_j),
    q_b(s,Y) = (N/2) sum_j a_j [(P_(s-r_j)*f_b)(Y)
                                      +(P_(s+r_j)*f_b)(Y)],
    P_h(Y) = h/[2*pi*(h*h+|Y|^2)^(3/2)],
    f_b(U) = exp(-|U-b|^2/(2*ell^2))/(2*pi*ell^2)*cap_sigma(U_2).

The Gaussian/cap integral is exact and untruncated. Assume finite a_j>=0,
0<=r_j<R, positive Q, and

    mu0 = sum_j a_j <= 1/Q,
    Jk_atomic = sum_j a_j/(R-r_j)^k <= Jk_bar, k=1,2,3,
    Jk_bar = (2/R)^k/Q
       +80*exp(-R/(2*epsilon))/(epsilon*Q*R^3)*(R/2)^(4-k)/(4-k).

The strict support condition avoids endpoint denominators; a positive atom
at R cannot satisfy these moment conditions. No derivative of mu, integration
by parts against mu, or atomic analogue of cubic endpoint vanishing is needed.
The continuous cutoff argument supplies candidate numerical majorants only;
it does not prove the atomic inequalities. Those require separate checking.

Minkowski applied to the finite positive sum gives exactly the existing bounds

    q_inf <= N*J2_bar/(2*pi),       q_L2 <= N*J1_bar/sqrt(8*pi),
    grad3_q_inf <= sqrt(2)*N*J3_bar/pi,
    grad3_q_L2 <= N*sqrt(3/(8*pi))*J2_bar.

Both image depths are at least R-r_j for s>=R; their half weights sum to one.
Finite support strictly below R also justifies all needed differentiation.
The slab constants F, A, M in the radial `source_norm_bound` follow unchanged.
For s>=2R, s-r_j>=s/2 and mu0<=1/Q give the same deep constants and H.
Consequently the global radial source L2 bound transfers as well.

The spatial proof uses the same facts. Near the boundary center, the kernel
estimates use only 0<h=s+/-r_j<=s+R and mass<=1/Q. The far Gaussian part uses
the exact capped Gaussian tail mass and the J2/J3 estimates above. The near/far
gradient pieces must remain restricted integrals of derivative kernels, not
derivatives of moving-domain split fields. Stress cross terms, the slab L2
triangle inequality, deep integration, and Cauchy-Schwarz against the kernel
therefore remain unchanged. J1 is needed for the global bound; the spatial
`row` itself only needs J2, J3, and mass.

Thus `holographic_bulk_exterior_spatial_tail_bound.row` is valid with its
existing constants, provided its geometry and Gaussian-exponent checks hold,
the original centers satisfy its center enclosure, and the kernel cutoff
condition D>=max(4,log(z0/R)) holds. The latter is satisfied at the reviewed
observers (.8,.3,.4) and (1,0,0) with D>=8, but is not an explicit check in
`row` for arbitrary supplied observers. Retain the positive exp(-1000) far-tail
substitute; underflow to zero is not a bound. Covariant response bounds divide
by z0^2, and all response bounds are per unit |G_N|.

The source is a sum of individual leg stresses with original weights, after
each leg's radial sum is squared. Radial cross terms are retained. Use
W=2*sum(original source_grid(64,128) one-cap weights), with positivity checked
(otherwise total variation). W multiplies the stress norm once. Do not square
W, normalize it to one, square a sum of source legs, or multiply by 1/Q again.
The existing spatial evaluator independently encloses the binary centers by
|b|<102/25<coth(.25); production identity with those centers remains necessary.

## Fourier Coefficients and Arithmetic

With inverse measure d^2k/(2*pi)^2, the exact Fourier transform of this target is

    P_mu(s,p) = (N/2) sum_j a_j [exp(-p*(s-r_j))+exp(-p*(s+r_j))],
    partial_s P_mu = -p*P_mu.

There is no extra p, reciprocal p, or image factor. Positive-quadrant pairing
in `jets` changes the two Fourier measures to wk/pi and wq/pi; it does not
change N*a_j/2. Reflection conjugates the capped y transform and duplicates
the original center weights once. The current `legs` and `stress` overrides
delegate to the same image-multiplier path; the initial interface concern in
the historical Fourier review has been addressed.

Three coefficient conventions must be distinguished:

1. Exact N*a_j/2: this is precisely the theorem above.
2. Exact multiplication of the stored NORMAL by a_j/2: NORMAL is a binary
   approximation to N. Either enclose NORMAL/N<=1 or check moments of
   (NORMAL/N)*a_j. The local interval check proves NORMAL/N<1.
3. Frozen c_j=float(NORMAL*a_j/2), using the same scalar evaluation order as
   `multipliers`: define effective a'_j=2*c_j/N. Checking its mass and moments
   proves the same bound for the ideal continuous transform with these frozen
   coefficients. This check also passes locally. It avoids assuming that
   each rounded c_j is bounded by N*a_j/2 merely because NORMAL<N.

The third statement still idealizes all subsequent exponentials, depth
subtractions, momentum values, sums, boundary transforms, derivatives, and
stress arithmetic. Actual `multipliers` evaluates and accumulates floats;
`cap_transform` uses finite transition quadrature; `jets` uses finite momentum
nodes and cutoffs. Their errors are not bounded here. In particular finite
Fourier sums need not inherit the ideal transform's lateral decay. One cannot
attach this tail to finite-ball output as a complete error certificate without
also controlling the finite-ball computation's error relative to this target.

## Cheap Interval Evidence

At 60 decimal interval digits, `exact_float` imported each frozen binary number
through its integer ratio. The check summed intervals for a_j/(R-r_j)^k and
compared their upper endpoints with the LOWER endpoints of the interval
expressions returned by `radial_moment_bounds`. Mass was checked the same way
against 1/Q. All eight comparisons (four for a, four for a') were strictly
true. All 72 a_j were positive and 0<r_j<R. All source64 weights were
nonnegative. No Fourier object or production response was evaluated.

The following are rounded descriptions, not serialized certified endpoints:

| Quantity | Frozen a measure | Existing majorant |
|---|---:|---:|
| Mass | 1.00000000000000029537 | 1.00084789592547038679 |
| J1 | 2.82138918263931786 | 5.56621115270168714 |
| J2 | 8.15748807028483054 | 29.2359849461942728 |
| J3 | 24.6628163938686168 | 167.253862471258934 |

Q=0.9991528223929708; W approximately 0.06356570838083162752.
NORMAL/N is approximately 0.99999999999999989595. Effective a' mass is
approximately 1.00000000000000018258, with J1,J2,J3 approximately
2.82138918263931754, 8.15748807028482963, 24.6628163938686140.
In particular exact unit atomic mass is false on this runtime, and unnecessary.

Local SHA256 receipts of array `.tobytes()` outputs:

```text
r: 61b5d63e46ae078a2fddf4a028eddc458c85ebb7b0ed6e26d61ffc8f83832b40
a: f99e31f3862c4500f7bbdf48eeeddbb6c33a0a3ee76b6936a42df914d9e6b1a4
c: 3e4ccf3b1b326ef8bf9d42adc7b7199361b325ae77f83bb62fca7a77b241ef07
bx: 0998c6f252a7685ca6c977fb06c82d4346623680a2e65adf4e8c2a23353ecdfc
by: d7bf258be858f8323020e646a072a87855ac8522afdbf4791c24d7e161f67cb1
weights: fbdb7324677074b1b0c7daf1bb2a1afbee8fcf58be4dba28b27be148655744b7
```

## Remaining Certificate Conditions

A parent supplementary certificate should record exact binary inputs (or
replayable arrays with hashes, shape, dtype and runtime), exact interval
endpoints, positivity/support checks, and the four strict endpoint comparisons.
Freeze a before interval conversion; recomputing raw with interval exp would
certify a different measure. Record Q explicitly and preserve the constructor's
fixed Q36 override. If literal rounded scalar coefficients are included, freeze
c in the same operation order and certify a' separately.

Bind source64 arrays, reflection, and W to production, rerun the stored-center
enclosure, and retain the geometry/kernel checks for every reported row. Reuse
certified upper endpoints of the existing majorants only with matching inputs;
their lower endpoints are not lower bounds on actual source norms or moments.
The local receipts above identify regenerated inputs, not an independent
comparison with a running process's memory or a full replay of frozen reports.

No analytic obstruction to the proposed transfer was found. The remaining
work is a small provenance-bound interval certificate and, separately, any
numerical approximation control needed to compare production output with the
ideal continuous boundary transform of these frozen radial atoms.

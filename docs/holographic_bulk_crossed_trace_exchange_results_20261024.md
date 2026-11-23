# Crossed trace response: numerical result and physical limits

2026-10-24. This closes the numerical portion of the bounded trace-response
pilot following the actual-source two-stress ledger. It calculates a specified
scalar trace representative, including a finite conformal-boundary term.
It does not calculate the full physical metric exchange or quantum entropy.
The [separate analytic model review](holographic_bulk_crossed_trace_exchange_review_20261024.md)
is now complete. It accepts the separated-source scalar construction and
constants, and identifies the regulator qualification below. This is a
separately prompted model check, not human peer review.

## What the calculation establishes

The [prospective argument](holographic_bulk_crossed_trace_exchange_argument_20261024.md)
keeps the minimally coupled real scalar with mass squared -3/4 in unit-radius
Euclidean AdS3. For distinct boundary points b,c, put F=B_b B_c and
R=|b-c|. The canonical stress trace satisfies

```
tau_bc = -(Box-3)F/4,
psi = -pi G F,
h_conf = 2 psi g.
```

The argument supplies a fixed-interior scalar Green construction for this
representative. Point-boundary F is not in L2; the older regulated Hilbert-space
inverse theorem cannot simply be applied. The completed review proves the
convolution using bounded F and its gradient, the integrable positive scalar
Green kernel, and a vanishing geodesic-sphere boundary form.

For the cutoff z>=epsilon, define H=integral F^2 dvol and
Phi=integral_(z=epsilon) n.grad(F^2) dSigma. The finite identity is

```
B_conf = integral S_bc:h_conf = -3 pi G H + (pi G/8) Phi.
R^6 B_conf/G = -(3/4) log(R/epsilon) + 1/8 + o(1).
(pi G/8) Phi -> -G/(16 R^6).
```

The last term survives cutoff removal. Replacing this trace response by its
local quartic representation while dropping the integration-by-parts boundary
would therefore change this partial calculation. This is a contribution at
the conformal boundary, not the still-missing quantum extremal surface charge.
The finite pieces depend on the representative and boundary prescription;
they are not separately invariant observables.

For the previously fixed compact ket/bra source, the crossed normalization
term is W_cross,conf=2 B_conf, integrated over the two sources. Its coefficients
are fixed by the existing norm N and a logarithmic separation moment L:

```
W_cross,conf/G = (3/2) N log(epsilon) - (3/2) L + N/4 + o(1),
W_cross,conf - W_local_contact -> -G N/8.
```

This is a regulated normalization contribution, not an entropy coefficient.
Its local quartic form represents part of the same gravitational exchange;
adding it to the already complete minimal boundary amplitude would double count.

## Numerical checks

The [frozen protocol](holographic_bulk_crossed_trace_exchange_protocol_20261024.md)
and [mapped surface mesh](holographic_bulk_crossed_trace_mesh_20261024.md)
precede the numerical output. Seven independent parameter jobs, with one
scientific-library thread each, completed in 1.912 seconds. The saved
[report](../data/derived/holographic-bulk-crossed-trace-exchange-v1/report.json)
passes all ten declared report gates.

| Check | Recorded result |
| --- | --- |
| Parameter integral versus derivatives of closed J(s) | Maximum relative discrepancy 7.638e-44 |
| 50 versus 80 digit parameter evaluation | Maximum relative discrepancy 7.638e-44 |
| Original planar boundary flux versus reduced formula | Maximum relative discrepancy 1.555e-15 |
| Independent geodesic scalar inverse integral | (G3 tau)/F = 1/4 |
| Finite boundary conversion at epsilon/R=1e-5 | -0.062500000075, approaching -1/16 |
| Log-subtracted B at epsilon/R=1e-5 | 0.125000000150, approaching 1/8 |
| Compact norm versus frozen earlier result | Relative discrepancy 3.280e-13 |
| Last source norm and log-moment refinement | Relative changes 1.119e-10 and 1.005e-10 |
| Direct full Cayley source pairs versus reduced log moment, same grid | Relative discrepancy 9.799e-13 |

These are scoped checks and refinement comparisons, not a total physical
error certificate. In particular, the one-dimensional inverse test at a
symmetric observation point does not replace the general domain proof.

The finest source projection gives

```
N = 1.7952953881574804e-6,
L = 1.1649741700941712e-6,
coefficient of log(1/epsilon), G stripped = -2.6929430822362204e-6,
finite part in the declared plane, G stripped = -1.2986374081018865e-6,
trace-minus-local-contact limit, G stripped = -2.2441192351968504e-7.
```

No coefficient was fitted to a replica or boundary entropy target.

## Open issues and a limiting-case warning

The review identifies a material regulator limitation: B_epsilon integrates
X over z>=epsilon while the response at X includes sources Y on all H3.
Restricting both X and Y instead omits a positive scalar-kernel cross-region
integral with a nonvanishing contribution as epsilon tends to zero. The
reported finite part must therefore not be assigned to a symmetric
double-cutoff covariance without explicit exterior/boundary completion.
This changes the physical interpretation, not any saved value of B,H,Phi.

The formula for distinct b,c must not be silently continued to b=c. The
crossed trace tends to zero pointwise as the points coincide, while boundary
concentration can survive. Choosing the homogeneous scalar psi=-pi G B_b^2
does not follow from applying a scalar inverse to a zero trace. Any such
diagonal extension needs its own tensor and boundary compensation.

The full metric, source-metric vertices, contact and one-body prescription,
composite normalization, original modular contour and volume/surface terms,
and complete gravitational entropy remain unfinished. The finite boundary
conversion does not settle any of those by itself. No novelty finding,
empirical evidence, human peer review or unification is claimed.

## Reproducibility checkpoint

The numerical command completed with exit 0. The four retained JSON files
total 14076 bytes. On the subsequent status audit all seven recorded input
hashes and all three output hashes matched their files. No numerical rerun
was needed; this audit was of provenance and saved gates.

```
report.json                 7fb7d83bd183b8377398faa39f14c4633e4ef93636bf1ae7d1f9aa496e61131d
parameter-cases.json        875a82bbaf61775111ca7b8d3609788b5e603f8b12d8c3b1b1777c491eeda461
source-projection.json      47a1a2e4edec387d4b84dd1219a2ef8a788b416998b66405fa65c696d190bfe9
surface-inverse-checks.json b1a29c96149e56b7a1b4d66042d9fe0994de901134c356f57ea7c95209fd6e28
```

The completed analytic reviewer is Chandrasekhar,
01a16df4-ec5c-7fb2-9759-ecb12ec10a92; its next full-metric assignment is
separate. Acceptance is limited to the scope in its review. The full original
application goal remains active and incomplete. The approved broader
research-direction decision also remains incomplete; consult the
[next decision](holographic_bulk_crossed_trace_exchange_decision_20261024.md).

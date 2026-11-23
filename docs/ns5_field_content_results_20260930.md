# NS5 Field Content and Limits of the Probe Result

September30,2026. The toroidal NS-NS scalar action contains25 canonically
normalized massless directions at quadratic order. Their leading independent
Gaussian contributions multiply both probe noise and cross correlation by25,
leaving the entanglement ratio unchanged. Eight new tests, all94 selected
NS5 tests and exact report replay pass. This is a verified sector-consistency
result, not a discovery or a full string-theory entanglement exclusion.

The quantum-completeness gate remains UNQUALIFIED: the massive breathing
mode has not been shown to decouple; additional string sectors and interactions
are not bounded. Consequently no further detector or radial-accuracy scan
is authorized by this batch's scientific decision. The next bounded step
returns to an explicit holographic quantum-information/geometry dictionary.

The previous goal turn made progress by implementing the full spacelike
resolvent calculation. This batch executed the approved next field-content
plan and changes the route decision, rather than restating its status.

## Derivation and Observable

The [frozen protocol](ns5_field_content_protocol_20260930.md) uses the
already pinned [Maharana-Schwarz reduction](https://arxiv.org/abs/hep-th/9207016v1),
equations2.5-2.6 and2.17-2.18. Its scalar matrix kinetic term, expanded
around G=I5 and B=0, gives15 symmetric metric and10 antisymmetric tensor
directions. This count is NOT the full string spectrum. Our exact basis
has Tr(T_I T_J)=2 delta_IJ and Tr(A_I A_J)=-2 delta_IJ, reducing the
quadratic action to -sum_I (dq_I)^2/2 with the same shifted-dilaton weight.
Both ranks and signed Gram matrices are checked; tests independently
reconstruct generic symmetric and antisymmetric matrices in dimensions2,3,5.

The14 traceless metric directions include the old diag(1,-1,0,0,0)
polarization. The fifteenth is the volume field q_volume=sqrt(10)*lambda.
The shifted field is phi=Phi-3sigma/2-log(det G)/4; the measure cancellation
is explicit. No flux-induced toroidal scalar potential appears in this
restricted two-derivative ansatz. The source conventions use twice our phi.

Varying the metric and dilaton equations at this order, rather than simply
counting fields, gives

```text
R_2+2 box(phi) = (1/2) sum_I (dq_I)^2.
```

The potential cancels between the dilaton equation and metric trace.
The joint source identity
nabla_a T^a_b - J_phi partial_b phi = sum_I E_I partial_b q_I
is checked termwise for arbitrary functions on a general conformal base,
including a massive field and its potential-dependent dilaton source.
This is a classical identity and leading source derivation, not an all-loop
Ward identity with renormalized contact terms.

Importantly, when internal sizes fluctuate the same observable is

```text
A_phi = R_2+2 box(Phi)-3 box(sigma)-5 box(lambda).
```

It must not be identified with R_2+2 box(Phi) alone. That latter observable
can have linear internal-size contributions absent from the retained-field
A_phi calculation. Specifying which geometric/dilaton combination a probe
measures is part of the physical dictionary, not just notation.

## Conditional Multiplicity Constraint

In the product Gaussian ground state, different canonical fields have
zero cross contractions. For A=sum_I A_I with each A_I centered, Wick
contractions give

```text
<A_A A_B>_connected = N <A_1,A A_1,B>_connected,
(P_A,P_B,M)_N = N (P_A,P_B,M)_1,
abs(M_N)/sqrt(P_A,N P_B,N) = abs(M_1)/sqrt(P_A,1 P_B,1).
```

The relevant leading partial-transpose eigenvalue also scales by N.
This result includes disconnected mean subtraction; retaining uncentered
means would incorrectly introduce cross-species N^2 terms. It assumes
identical kernels, independent Gaussian fields and equal source weights.
It is a standard Gaussian consequence derived for this action, not a new law.

An independent four-dimensional Gaussian integral, evaluated with Hermite
orders3/4, challenges these assumptions. For event correlation.3 and species
covariance K, the sum-of-squares covariance is2(.3)^2 Tr(K K^T):

| Species covariance | Predicted and independently integrated covariance |
| --- | ---: |
| Independent identical fields, K=I2 | 0.36 |
| Unequal variances, K=diag(1,2) | 0.90 |
| Off-diagonal species correlation.4 | 0.4176 |
| Fully correlated fields, K=all-ones | 0.72 |

Maximum absolute integration discrepancy2.27e-14. The last fixture really
does give N^2 scaling; the unequal and correlated controls reject the naive
independent-identical count. These finite Gaussian examples are algebra
checks, not realizations of a new physical NS5 state.

The counts N=1,14,15,25 were applied to all five pinned probe results.
Largest relative ratio/eigenvalue scaling error2.23e-16. The maximum ratio
remains0.001925098239, versus threshold1; every leading eigenvalue stays
positive. The local noises remain positive finite spectral partial integrals,
and the earlier numerical-error qualifications still apply. This does not
exclude other probes, states, interactions or fields with different kernels.

## Interactions and a Demonstrably Missing Mode

The independent matrix-exponential/Frechet check evaluates the nonlinear
matrix action at h=.002,.001,.0005. Its residual after the specified expansion
falls7.27e-9,1.82e-9,4.54e-10. The selected fixture's cubic coefficient is
zero: it checks the expansion but does not demonstrate a nonzero vertex.
A separate exact volume/B slice supplies that challenge:

```text
L_B = -(1/2) exp[-2 sqrt(2/5) q_volume] (db)^2,
L_B,cubic = sqrt(2/5) q_volume (db)^2.
```

Thus independent free copies are not the full interacting theory. No
interacting quantum correction is computed or assigned an error bound here.

The known reduced sphere potential yields chi=sqrt(6)*sigma and
m_chi^2=8/L^2. Its canonical radial potential is

```text
V_chi(x)=2f-f^2+8f,  V_chi(-infinity)=0, V_chi(+infinity)=9.
```

The positive full-line exterior operator therefore has horizon-channel
continuum beginning at E=0; E=3 is the infinity-channel threshold, not a
gap of the full field. This follows from the asymptotic operator and
nonnegative potential, not a newly calculated string spectrum.

At the fixed probe centers, m_chi times proper switching HALF-duration is
0.2302212 and0.2917456. Since m_chi=sqrt(8)/L and the duration is
.12 L sqrt(f), k cancels using L^2=k alpha'. Large k does not provide
massive-mode decoupling at these fixed dimensionless receiver settings.
This does not compute the size of the missing contribution, but it rules
out that particular parametric justification for omitting it. A zero
classical breathing field is not zero quantum vacuum fluctuation.

## Omitted Content Inventory

| Content | What is established | Remaining limitation |
| --- | --- | --- |
| 25 toroidal NS-NS scalar zero modes | Common quadratic action and conditional Gaussian source factor | Interactions, state dependence and total quantum closure unbounded |
| Sphere breathing scalar | Classical mass8/L^2, radial potential and failed decoupling rationale | Actual kernel/noise contribution not calculated |
| Sphere nonsinglets | Removed by the classical invariant-field ansatz | A quantum singlet observable can receive invariant pairs; no loop/threshold bound supplied |
| Nonzero spectator momentum and winding | Excluded by the zero-mode ansatz | No physical compactification radii or decoupling hierarchy chosen |
| RR fields and fermions | Not present in the audited NS-NS bosonic action | No complete IIA/IIB spectrum, state or contribution computed |
| Base metric/dilaton and constrained gauge fields | Classical source/constraint identities retained | Gauge dressing, boundary sectors, contact terms and quantum measure unresolved |
| Higher derivatives and string loops | Large-k/weak-coupling conditions previously identified | No observable-specific full remainder certificate |

Classical symmetry truncation does not by itself imply a quantum effective
theory with all other fields decoupled. In particular, observing no source
linear in an omitted field does not remove its quadratic vacuum contribution.
This inventory is not a claim that every listed contribution is numerically
large, only that the required smallness has not been demonstrated.

## Verification and Decision

The main report and exact replay exit0; all14 new checks pass. All94 selected
tests pass in39.289s, including8 new ones. The prior integration warning in
ns5_quantum_response_map.py:94 remains visible. Source/protocol/script/parent
receipts were verified after the replay. These small matrix and algebra
checks use one numerical thread; a32-process pool would add no useful work.
No modes, astronomical data, PDFs or packages were downloaded for this audit.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_field_content.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_field_content.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py'
```

Report: data/derived/ns5-field-content-v1/report.json,27711bytes,
SHA256:73ed5f6ee462afe00438c22ecd75e328765cf5ca04ab5c32acf52e962249d205.
Script SHA256:e1fd0dfacd96bf4aeef31e015ce60c7b02b1dce1c025f8225aebe6f86394be31.
Protocol SHA256:2d92678ea6e07aa280081ae7c7699cf11980e7468b0cedf38eae8964b999f20b.
All processes terminal. No prior artifacts deleted or overwritten.

Decision: retain the NS5 sector results but stop automatic detector scans,
one-more-field numerical additions and precision grids. The current obstacle
is the complete quantum state/observable/field dictionary, not CPU throughput.
The full goal remains active, with the [next holographic source and benchmark
gate](holographic_qnec_next_20260930.md) chosen to address that obstacle.
This does not refute string theory or establish a universal absence of
gravitational entanglement; it limits what our current calculation can claim.

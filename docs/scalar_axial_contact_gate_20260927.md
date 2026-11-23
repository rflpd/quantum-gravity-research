# Axial Contact And Metric-Variation Gate

## Decision

The preceding turn verified separated conservation. This batch establishes
why that is insufficient for a metric response, calculates two limited
missing pieces and keeps the full renormalized contact explicitly unset.
Do not promote the filtered susceptibility to a gravitational kernel by
adding an arbitrary local term or tuning it until a Ward identity passes.

## Source Audit

Re-read the retained Anderson, Molina-Paris and Mottola paper,
[gr-qc/0209075v1](https://arxiv.org/abs/gr-qc/0209075v1), Eqs. 3.4, 3.6,
3.9 and 3.10 and their adjoining discussion. Its response contains a local
metric variation as well as a retarded stress commutator. Their joint
covariant renormalization uses the effective-action counterterms; separated
conservation alone does not specify the coincident completion. The source
also retains finite curvature-squared coupling choices.

PDF SHA256:
`4e26dc86db024faff92108bf732c33fe4877a7cd4238a320e51a792234cf2a78`.
No new download. These are source conclusions, not a newly discovered
obstruction or an exhaustive statement about all computational methods.

## Bare Explicit Variation

For the minimal scalar, signature (-,+,+,+), define

```
B = g^cd*partial_c(phi)*partial_d(phi) + m^2*phi^2
T_ab = partial_a(phi)*partial_b(phi) - g_ab*B/2.
```

Hold the scalar field fixed and vary the covariant metric by h_ab. Then

```
delta T_ab |_phi = -h_ab*B/2
                 +g_ab*h^cd*partial_c(phi)*partial_d(phi)/2.
```

On a diagonal spherical background, for a=t,r and angular A,
delta T_aA|_phi=-h_aA*B/2. Direct symbolic inverse-metric differentiation
checks the tphi and rphi variations with zero residual. Two focused unit
tests also include independent finite differences of a perturbed 4x4 metric.
This is a bare operator identity, NOT the complete effective-action contact:
metric-density/index variations, renormalized expectation values and state
response have not been assembled. It is not equated to the source's M tensor.

## Equal-Time Term

With the previous convention chi_aB=i*theta(t)*<[T_a(t),T_B(0)]>,
the separated axial Ward identity acquires

```
-partial_t chi_tB/f + (r^2*f*chi_rB)'/r^2 - 2*chi_tensor,B/r^2
    = -i*delta(t)*<[T_t(0),T_B(0)]>/f.
```

This is the step-function derivative in the defined filtered observable,
not a complete distributional local stress identity. At B=r, r_x=r_y=3,
using the same ell1/2 and omegaM=.12-.32 filter, the finer quadrature gives

| State | Equal-time commutator | Delta coefficient, -i*C/f |
| --- | --- | --- |
| Vacuum horizon sector | -3.734833743278e-10 i | -1.120450122983e-9 |
| Unruh horizon occupations | -3.960881707464e-10 i | -1.188264512239e-9 |

The 8-to-12-node change is below 5.975e-17 absolute. Both pass the declared
1e-15+1e-4*abs(value) tolerance. These are M=1 filtered numbers, not a
local distribution, gravitational response or measured effect. The
calculation reuses the checked Bose algebra and saved radial data and
therefore is not an independent commutator derivation.

## Why The Filter Cannot Be Promoted Automatically

Our own inference: selecting frequencies, horizon channels and spherical
harmonics uses the background geometry. A metric-dependent projector P_g
has a variation delta(P_g*phi)=(delta P_g)*phi+P_g*delta phi. Holding the
filter fixed defines a useful diagnostic but not automatically a covariant
metric variation. Neither those projector terms nor an appropriate local
UV subtraction can be inferred from the saved band alone.

Close this filtered construction as a validated diagnostic branch. It has
not become a black-hole gravitational susceptibility, and additional decimal
refinement would not fix the missing physics.

## Next Research Question

Audit a state-difference response on the same geometry and renormalization
prescription, rather than attempt to infer the absolute UV completion from
a narrow band. Shared geometric counterterms may cancel in such a
difference, but this must be established for the full response, including
explicit stress variation and initial-state specification. Review the
existing source inventory for Hadamard-state differences and distinguish
smooth two-point differences from products involving singular correlators.
Do not claim the whole stress-response difference is smooth merely because
the field two-point difference is smooth. No larger run is warranted until
that scope and the remaining mode coverage are specified.

## Reproduction

```
python3 scripts/scalar_axial_contact_gate.py
python3 -m unittest discover -s tests -p test_scalar_axial_contact_gate.py -v
```

Report: `data/derived/scalar-axial-contact-v1/report.json`.
Saved radial input remains pinned to SHA256
`caddee067c5cce05905b30b6a1a97c64fb303f2dfeb806a206dc17725be86ddd`.
Source and script hashes, exact variation residuals and both quadratures
are retained. No full-suite claim, observation, new radial solve, package
installation, contact-completed kernel or discovery.

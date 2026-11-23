# Modular transport required by the new boundary-mode representative

2026-10-24. Parent derivation, not independently reviewed yet. This is a
supporting step for the SAME physical-prescription candidate, not a new
programme or a new scalar pilot. No source integration has used it.

The [regular boundary modes](holographic_bulk_boundary_mode_completion_20261024.md)
are h_f=Lie_(V_chi[f]) g, with the momentum-dependent radial extension
V_chi and h_uu=-f'''/2 at the boundary. Their auxiliary variable
sigma=-f'/(2sqrt(kappa)) has a canonical mode norm. That fact does not
make sigma a local weight-zero scalar under the physical modular action.

For a boundary null coordinate u=t+x (or the other chirality), the
interval Killing vector has component

```
k(u)=(a^2-u^2)/(2a),
K|boundary=k(u) partial_u + k(v) partial_v.
```

The Lie bracket of boundary vectors is

```
delta_K f = k f'-k' f.                                     (1)
```

Since k'''=0, differentiating three times gives the expected weight-two
law for the normalizable metric coefficient,

```
delta_K h_uu = k partial_u h_uu+2k' h_uu.                   (2)
```

But differentiating (1) only once instead gives

```
delta_K sigma = k sigma' + k'' f/(2sqrt(kappa))
              = k sigma' - f/(2a sqrt(kappa)).              (3)
```

On the nonzero-frequency domain this is
`k sigma'+(1/a) partial_u^(-1) sigma`, with the boundary vector's
integration constants fixed. It is not just `k sigma'`. A naive scalar
modular transport would generate an extra k'' sigma' in the second
derivative and would fail (2). No additional physical field is introduced.
The inverse derivative and the excluded vacuum-isometry modes cannot be
reassigned without specifying the boundary domain.

There is also an explicit proper-gauge difference between transporting
the complete bulk metric and rebuilding its chosen radial representative:

```
Lie_K h_f = Lie_[K,V_chi[f]] g
         = h_(delta_K f) + Lie_(v_K[f]) g,
v_K[f]=[K,V_chi[f]]-V_chi[k f'-k'f].                        (4)
```

The first equality uses Lie_K g=0. The two vectors on the right have the
same asymptotic boundary conformal data, so their difference has no
leading boundary symmetry parameter. This is an asymptotic statement;
its precise weak domain and all required endpoints still need checking.
In particular, the multiplier chi(|D_x|z) must be commuted through the
full k(u), not treated as a constant under the transformation.

For finite transport, define the full pullback/pushforward of V_chi under
the AdS Killing flow and subtract the representative reconstructed from
the correspondingly transported boundary vector. This is the finite
version of (4). Both the scalar source's geodesic embedding and its
heat/cap functions must use the same transformation. Resetting their
widths or simply treating the finite-collar observable as a boundary
primary changes the preparation.

The vector v_K generally need not vanish at the RT surface. Therefore,
even if it is proper at conformal infinity, the established sourced
current identity retains

```
Omega_R(h,Lie_v g) = -integral_RT chi_v(h)
                    -integral_R v^a tau_ab epsilon^b
```

in the previously declared paper-current convention, with any other
faces retained before their limit. In (4) the vector is now specified
by the candidate, rather than an arbitrary unknown compensator. The
formula's value for the actual prepared b leg and transported c leg is
not computed. The half-factor/orientation correction from the canonical
current calculation must be applied consistently when implementing it.

The next source-level task is to use this transported representative and
the original branch derivatives of the scalar covariance, alongside the
radial/ordering constraint contacts. It must deliver the selected mean
cap/fold remainder with the RT and stress-volume terms present. Equations
(1)-(4) alone do not establish that remainder, a wedge-algebra assignment
for the finite regulator, or the full entropy result.

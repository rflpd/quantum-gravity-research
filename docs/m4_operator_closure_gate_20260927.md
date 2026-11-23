# Heavy-Field `m^-4` Operator Closure Gate

This batch isolates the next omitted heavy-field correction rather than
repeating the static photon-sphere or scalar-WKB controls.

## What The Sources Establish

Matyjasek--Tryniecki define the local heavy-field stress tensor through the
metric variation of the integrated heat-kernel coefficients `a3` and `a4`.
Their displayed Schwarzschild expressions provide the `m^-2` and `m^-4`
static tensors, and the paper states that the general `a4` variation is much
larger than the displayed specialization. The approximation is local and
does not include nonlocal particle creation.

Cano et al. give a vacuum EFT basis through eight derivatives and a QNM
calculation for the quartic curvature operators. Their basis and perturbative
QNM machinery are therefore a possible downstream target for the heavy scalar
`m^-4` term.

Avramidi gives the covariant algorithm for the coincident `a4` coefficient and
the `B4` term in the massive-field effective-action expansion. His Table 1
also gives the scalar `a3` coefficients. As an independent source check,
`c9 + c10/2 = 1/2520`; after the common effective-action normalization this
is exactly the real-scalar cubic coefficient already matched from the retained
Goon and Matyjasek sources. This validates the lower-order convention bridge,
not the unexecuted `a4` map.

van de Ven gives an independent index-free organization. In the scalar
Ricci-flat case, the source lists nine surviving `a4` structures in its
compact notation, including curvature-derivative terms. This makes the next
reduction target more precise: the nine local structures must be reduced,
under integration by parts, Bianchi identities and allowed field
redefinitions, before they can be compared with the smaller on-shell vacuum
quartic basis. The count is not itself a count of independent observables.

Two string-inspired sources sharpen, but do not close, this boundary. Fliegner
et al. provide a minimal-basis inverse-mass expansion for massive scalars with
scalar and non-Abelian gauge backgrounds; the construction is not a curved
gravitational `a4` functional. Dunbar--Norridge provide string-organized
one-loop four-graviton amplitudes with scalar and other internal particles; the
result is an on-shell amplitude route, not the off-shell metric Hessian or a
heavy-mass expansion for the curved Schwarzschild state. These are useful
independent matching routes, but “string-inspired” is not evidence that the
11-dimensional/string completion has been derived.

The repository also retains a separate replayed Bern--Kosmopoulos--Zhiboedov
batch. In its declared normalization it matches the leading local scalar-loop
phase to the canonical `R4` coefficients
`11/(9676800 pi^2 m^4)` and `1/(9676800 pi^2 m^4)` for the two parity-even
combinations. The tensor contractions, screen rotations, amplitude scaling and
normalization negative controls pass. This is useful on-shell/principal-symbol
data, but the batch explicitly leaves contact terms, the full curved Ward
identity, subleading curvature matching and the physical QNM shift null; it
cannot be promoted to the full integrated scalar `a4` functional.

## Exact Missing Link

The current repository has not yet established the map

```text
massive-scalar integrated [a4](g; xi)
  -> canonical parity-even quartic Weyl coefficients
  -> linearized axial master operator and corrected tortoise coordinate
  -> regulated physical gravitational QNM shift
```

The saved `m^-4` result is only a static geometric benchmark. A Schwarzschild
background samples too few independent operator directions to infer the full
quartic functional from the three displayed stress components. Importing a
quartic QNM coefficient without this map would silently assume the missing
operator matching.

## Decision

```text
local m^-4 functional-definition evidence:     available
covariant `a4` derivation algorithm:            available
independent `a3` coefficient cross-check:       passed
Ricci-flat scalar `a4` structure inventory:      available (9 compact terms)
string-inspired scalar/gauge minimal-basis route: available
string-based on-shell graviton-amplitude route:   available
canonical scalar-loop `R4` coefficients:            available
leading plane-wave `R4` phase replay:               passed
heat-kernel `a4` to canonical `R4` match:           missing
direct heavy-scalar curved `a4` closure from them: unavailable
canonical quartic-operator map:                missing
linearized metric Hessian/master equation:     missing
causal/state-dependent response:                missing
physical m^-4 gravitational QNM shift:         not computed
new physics claim:                              false
```

This is a narrower and actionable continuation of the current model. The next
calculation should either derive the `a4` quartic-basis matching and its axial
Hessian independently, or perform an explicit heavy-mass on-shell amplitude
match and compare it with the off-shell result. Static `m^-4` controls and
scalar probes remain useful negative controls but cannot fill this functional
gap.

## Reproducibility

```bash
python3 scripts/audit_m4_operator_closure.py --run
python3 scripts/audit_m4_operator_closure.py --verify
python3 -m unittest discover -s tests -p 'test_m4_operator_closure.py' -v
```

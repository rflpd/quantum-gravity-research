# Holographic expansion comparison

Date: 2026-10-01. Target, in the free scalar AdS3 wedge under the stipulated strict angular strip:

```text
|D(phi + eps delta || phi) - eps^2 D2| <= eps^3 ||delta||_(4,phi)^3 / 2.
```

Scope: selected sections of the two archived versions below, with
[the next-order report](holographic_next_order_results_20261001.md) as context.
This is neither entire-paper proof validation nor verification of our theorem.
No downloads, ADM calculations, or energy work. References give section,
equation, and archived-text line ranges; local links open the first cited line.

## 1812.01135v1

Ugajin, [*Perturbative expansions of Renyi relative divergences and holography*](https://arxiv.org/abs/1812.01135v1).
Inspected: Secs. 1-2, 4-6 (selected formulas).

- Hypotheses: sufficiently close density matrices; the resolvent contour excludes zero. QFT treatment assumes a UV regulator producing a smallest eigenvalue (Sec. 2, (6)-(8), [lines 195-231](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1812.01135v1.txt:195)). This is not a demonstrated uniform continuum convergence condition.
- Preparation: ball reductions of operator-created cylinder states, expanded through OPE blocks in the small-subsystem limit (Sec. 5.1, (48)-(52), [677-708](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1812.01135v1.txt:677)).
- Overlap: arbitrary-order modular kernels ((28),(34),(67)); higher Petz coefficients require `0 < gamma < 1` for the stated contours (Sec. 6, [803-854](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1812.01135v1.txt:803)). Strip holomorphy in (40) concerns modular time, not perturbation-amplitude analyticity (Sec. 4.2, [601-608](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1812.01135v1.txt:601)).
- Orientation matters: (4) gives forward relative entropy, whereas (71) gives twice reversed relative entropy ([152-159](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1812.01135v1.txt:152), [869-876](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1812.01135v1.txt:869)). Bulk scalar rewriting concerns quadratic quantities (Sec. 6.2, (80)-(87), [960-1011](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1812.01135v1.txt:960)).
- Not found in inspected sections: cutoff-uniform summability, a finite-remainder estimate, the relative-L4 constant `1/2`, or an explicit nonanalytic counterexample. Coefficient formulas alone establish none of these.

## 1904.01584v2

Haehl et al., [*Nonlocal multi-trace sources and bulk entanglement in holographic conformal field theories*](https://arxiv.org/abs/1904.01584v2).
Inspected: Secs. 2.1, 5.2-5.3, 6.1-6.2; Appendices B.2 (selected results), C.

- Preparation: sources vanish at preparation time; suppressing coincident insertions is an additional prescription. Single-trace sources yield coherent free-bulk states; double-trace sources allow Gaussian states (Sec. 2.1, (2.1)-(2.3), [389-469](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:389)).
- Counterexamples: mixed full-CFT states around a pure vacuum produce `lambda log(lambda)` ((5.1)-(5.7), [1434-1504](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:1434)). A hotter-oscillator admixture has `p_n ~ exp(-beta n)`, `q_n ~ exp(-(beta-a)n)`; its integral model gives fractional powers, or `lambda^2 log(lambda)` at `a=beta/2` ((5.18)-(5.22), [1664-1715](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:1664)).
- Full rank does not ensure convergence (5.17, [1634-1662](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:1634)); normalized source preparations include nonlinear corrections ((6.6), [1830-1845](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:1830)).
- Factorized thermal-CFT coefficients diverge at separation `a -> beta/k`; fixed positive separation obstructs all-orders convergence ((6.20)-(6.22), [2044-2094](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:2044)). Spatial separation does not remove the quadratic singularity (B.2, [3512-3516](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:3512)).
- Formula (C.7) explicitly needs time-ordered contours ([3606-3620](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:3606)). Local-source fourth-order divergences require connected four-point contributions ((6.23), footnote 28, [2100-2138](/home/rfl/jwst/data/derived/holographic-expansion-audit-v1/1904.01584v2.txt:2100)).
- Not found in inspected sections: the target relative-L4 cubic remainder or constant `1/2`.

## Exclusion and novelty assessment

The overlap is substantive: modular perturbation coefficients, quadratic bulk
rewritings, and restrictions on Euclidean preparations. Neither inspection
establishes novelty or excludes either paper as relevant prior art.

Our inference: existence of all-order coefficient expressions does not supply
convergence, justified exchanges of limits/integrals, or a quantitative remainder.
Conversely, a cubic remainder after the quadratic term does not require an
analytic expansion at every order. A strict strip adequate at one order need
not accommodate arbitrarily many insertions.

Independent check in the commuting oscillator analogue: normalize `p,q`, take
`delta=q-p`, and use the classical relative-L4 fourth moment. For `0<a<beta`,

```text
||delta||_(4,p)^4 = sum_n p_n |q_n/p_n - 1|^4
has tail proportional to sum_n exp((4a-beta)n).
```

It is finite exactly when `4a<beta`. Thus the displayed `a=beta/2` example
is excluded by this norm condition in the commuting analogue. This calculation
does not transfer that exclusion to the CFT examples. A pure full-system
reference likewise cannot be identified with the vacuum wedge restriction.

The target follows the fixed affine direction `phi + eps delta`; comparison
with a source-parametrized family requires accounting for its higher state
derivatives. These are domain and parametrization checks, not claims of a
convergent series.

No identification of either paper's insertion separation with our angular
parameter, or proof that its problematic CFT states satisfy our norm hypothesis,
was established here. Those are outstanding comparison checks, not grounds
for declaring exclusion or novelty.

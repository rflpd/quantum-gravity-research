# Leading Entropy Shape and the Retained Charge

October 4, 2026. Independent canonical matter calculations now reproduce
the candidate leading entropy shape response and its retained boundary
charge. A separate first-law calculation, changing the region while
keeping the state fixed, agrees with the integrated horizon response.
This qualifies a leading fixed-background contribution, not the complete
order-G entropy or a cancellation in the subregion matter/surface form.
The full reconstruction goal remains active and incomplete.

## Fixed State and Order

The state is the unchanged normalized compact double-trace preparation,
with its canonical scalar vacuum-to-pair tangent. The scalar is real and
minimally coupled, Delta=3/2 and m^2=-3/4, in unit-radius AdS3. Every
angular pair is retained. The source, reference vacuum, normal ordering
and ball radius a=tan(pi/8) are those of the preceding reconstruction.

Write s_a for the entropy shape derivative per unit Y length, a normal
index. This batch computes partial_lambda s_a at lambda=0 and leading
G^0. With k=-3G/sqrt(2), the candidate equality is

```text
delta s_p = -2pi integral_0^infinity delta T_pp dp = k F_p/(8G),
delta s_m = -2pi integral_0^infinity delta T_mm dm = k F_m/(8G).
```

Here p=x+t and m=x-t are BOTH positive into the respective right-wedge
horizons. The minus sign on the m flux is consistent with changing from
the conventional x^-=t-x to m=-x^-. It is not chosen to fit the charge.
Reflection of the actual state makes the two responses equal; the code
also constructs and compares the two horizon mode derivatives.

The leading shape term multiplied by the O(G) vector V contributes at
quadratic source order and O(G). That does not license ignoring the other
state, metric, surface or counterterm terms in the complete expression.

## Independent Matter Route

The new helper evolves the canonical global Jacobi modes explicitly along
the full horizon. It does not extend the old collar-limited source branch
or change any frozen script. For each mode pair it computes

```text
delta T_vv = 2 Re sum_ordered K_ab (partial_v u_a)(partial_v u_b).
```

The metric trace part drops because the coordinate tangent is null, which
is independently checked. No H[F] input generates this stress. A separate
source-integrated kernel supplies the comparison. At four Y positions
and four horizon parameters, the largest relative stress discrepancy is
8.99e-13; shell24-to32 changes at most8.08e-12. Removing the bra gives
50% error; keeping only individually zero-angular-momentum modes gives
56.1%-66.5% error. Total angular momentum zero does not mean each member
of a scalar pair has zero angular momentum.

The horizon integrals match k F_a/(8G) to4.91e-13 relative at the tested
positions. The large-p tail is included by an infinite-interval map,
not by assigning a finite late-time endpoint value. The source gap and
compact support keep Im C bounded away from zero in
F=2 Re integral w a^3/(A+pC)^3. Uniformly over the source,
|A+pC| has a positive lower bound proportional to cosh(Y)+p.
Consequently T_pp has an integrable (cosh(Y)+p)^-5 bound and the flux
decays as sech^4(Y). The endpoint F_p at infinity vanishes. These bounds
justify the smooth source/flux integrations, not a singular modular limit.

## Direct Entropy Derivative

The leading state first law for a vacuum AdS wedge gives
delta S_bulk(a)=delta<K_vac(a)>. On Poincare time0 the boost is
xi^t=pi(a^2-x^2-z^2)/a. Keeping the global state fixed and differentiating
the region radius gives the independent volume expression

```text
d delta S_bulk/da = pi integral_(x^2+z^2<a^2,z>0)
                    dx dz/z [1+(x^2+z^2)/a^2] delta T_tt.
```

The moving hemisphere term is zero because its boost weight vanishes.
The gapped state has delta T_tt=O(z) near the boundary, so this integral
and the endpoint limits are finite after vacuum subtraction at this
leading order. The implementation constructs the stress from the canonical
global pairs at time0 and transforms its covariant time indices.

The same radius variation has delta p=delta m=-cosh(Y)delta a/a at X.
Thus the horizon candidate predicts -integral cosh(Y)(delta s_p+
delta s_m)dY/a. The two numerical answers are

| Quantity | Value |
| --- | ---: |
| Leading delta S_bulk from the spatial modular energy | -0.0006034558634651201 |
| Radius derivative from the spatial modular energy | -0.002007248086001023 |
| Radius derivative from independent horizon pair flux | -0.0020072480859990266 |
| Relative difference | 9.95e-13 |

These are linear coefficients in preparation strength, not negative total
entropies or negative relative entropies. Central finite differences of
the modular energy at radius steps1e-3 and5e-4 give relative errors
1.745e-6 and4.362e-7, respectively, consistent with second-order truncation.

This is a genuine independent entropy derivative for an isometry-related
family of regions. Agreement for this one displacement profile alone
does not prove the local arbitrary-profile shape identity. The
[independent review](holographic_bulk_entropy_shape_review_20261004.md)
retains the curved-space, regulator and algebra qualifications of
that identity separately from the numerical evidence. Its completed
derivation maps this fixed-background scalar algebra to a flat Dirichlet
scalar, keeps the pullback commutators, and bounds the canonical
state-dependent near-cut term by O(epsilon log(1/epsilon)). This supports
the local compact-profile formula in the stated continuum point-split
prescription. It is not a bound for arbitrary brick-wall boundary layers
or a license to change finite scalar cut counterterms.

## Relation to the Second Charge

Using V^p=-k F_m and V^m=-k F_p at X, the shape interpretation is

```text
V^a delta s_a = -k^2 F_p F_m/(4G) = chi_V(Lie_xi gamma)_Y,
gamma=-kgF.
```

Integrating the independently constructed matter flux against this vector
gives -6.544271953976823e-7 after division by G. The preceding bare EH
charge was -6.544271953977179e-7. This agreement supplies the leading
matter-shape interpretation of a nonzero charge; it does NOT demonstrate
that it cancels, or where it is counted, in the complete entropy formula.

The two effects of a gauge change must be distinguished. At the order
computed here the leading fixed-background shape response suffices for
V.delta s. But an O(G) change of the quantum state can pair with the
leading source tangent in the matter form and contribute at O(G).
It cannot be dropped from that next calculation on the strength of this
leading shape match.

## Independent Refinements and Stress Representation

The main report's last transverse refinement changed both order and
cutoff. The [supplement](holographic_bulk_entropy_shape_refinement_20261004.md)
holds the other inputs fixed while separately varying Y quadrature,
Y cutoff, horizon quadrature, pair shells and source quadrature. Both
the radius derivative and charge projection are checked. The largest
change is3.82e-10 from the radius-derivative transverse tail; all other
integrated changes are below1.08e-13. These are refinement diagnostics,
not rigorous roundoff certificates.

The same fixed-background wave equation could be represented with a
conformal curvature coupling xi=1/8, but that is NOT the chosen gravity
action. As a stress-representation control only, write

```text
T_improved,vv = T_minimal,vv - xi partial_v^2 phi^2.
K_minimal = 2pi integral_cut^infinity (v-cut) T_improved,vv dv
            + 2pi xi phi^2(cut).
```

The endpoint term follows by integration by parts with the actual decay.
Its shape derivative is +2pi xi partial_v phi^2(cut). We compute this
composite derivative from the canonical pairs independently of F. For
this state, the improved flux alone gives one-third of the minimal
response; the boundary derivative supplies the other two-thirds.
The fractions agree within3.5e-14. The restoration check is a bookkeeping
identity; its nontrivial checks are the independently constructed composite
derivative and the predicted fractions. No nonminimal entropy term is
silently added to the actual minimally coupled theory.

## Verification and Claim Ceiling

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_entropy_shape.py --workers 28 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_entropy_shape_refinement.py --workers 28 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py' -q
```

The main12gates and supplement6gates pass fresh full replays. The full
suite passes355tests in127.297s, including7new tests (not additive).
Main report SHA256:
31bb79fc58ec087c6696a00ef56349939cac8e8bfc902de46aaadca3a8131257.
Supplement SHA256:
402a3ee6de9f9cf02e0412d2877fe7fda2d5ac33fdb91024b6e8d620aaaddadc.

This is known-identity reproduction and actual-state implementation, not
certified novelty. The full subregion matter/surface form, its infinite
cocycle limit, the original unprojected contour and physical selected
diagram, interacting state map, common renormalization scheme, remaining
matter diagrams and unfitted full bulk sum are still incomplete.

## Feasibility Decision and Next Calculation

The internal review identifies a separate finite-regulator obstruction:
a pure bipartite state cannot have an arbitrary actual right marginal
and a vacuum left marginal unless their nonzero spectra match. A left-only
unitary preserves those spectra. Our nonzero leading entropy coefficient
excludes that construction at sufficiently fine fixed factorizing
regulators IF their first-law coefficient converges to this canonical
value. A weak local-algebra/type-III limit is not excluded; it is a
different limit and does not automatically justify derivatives of a Berry
connection. This is not a refutation of the paper's weak-state proposal.

Do not implement a finite pure-state purification pretending to meet
both marginal conditions. The [next calculation](holographic_bulk_finite_shape_next_20261004.md)
keeps a finite variational area/matter-shape ledger, including the full
AdS normal Jacobi operator and second-order coordinate pullback, while
isolating exactly what the cocycle-limit route would still need. This
retains the physical target rather than redefining completion as a
leading shape match. No full missing-matter extension is licensed yet.

The review SHA256 is
50e08cd6289bd8b1ab726956727f6ef7a16712714956859f55cf955b1dbff377.
Its primary Ref.[30] archive is version1605.08072v1; the arXiv version
listing was checked on October4. The parent read the review and relevant
primary passages; its agent is closed and all calculation sessions terminal.
The21unique input hashes across the two new and two preceding gauge
reports were rechecked with no mismatches. All local links in the new
results, review and next-decision documents resolve. The persistent goal
was re-read and remains ACTIVE with its original complete objective.

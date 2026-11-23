# Canonical scalar transmission and a controlled cone response

2026-10-30. Final scoped result. Previous goal turn: PROGRESS, completing
the original half-horizon stress-domain review and local contact transfer.
This turn removes a specific scalar root ambiguity and establishes a
fixed-background replica-kernel derivative. The full objective remains
ACTIVE and incomplete; no entropy number or new physics is claimed.

## Scalar transmission: an actual cancellation, with its scope

For a simultaneous proper pullback delta g=Lie_v g, delta phi=v.dphi,
suppose v vanishes on the entire initial slice Sigma0. Its normal
derivative a=nabla_n v need not vanish. The induced metric variation is
zero, while orthogonality and unit normalization give delta n=-a.
Consequently

 delta phi|Sigma0=0, delta(n.dphi)|Sigma0=0,
 delta sqrt(gamma)=0, delta pi_phi=0.

The a.dphi term from differentiating the field cancels that from the
normal variation. With this transported normal and matching scalar data,
the canonical scalar boundary one-form CG3 at the actual matched root
v_eta|Sigma0=0 vanishes. Keeping a fixed normal would create a spurious
term. This is the canonical SCALAR transmission statement, not a zero
gravitational joint, gauge, regulator or lateral contribution.

The original source's two normal-geodesic ends transform together; the
conditional insertion retains BOTH mean square and covariance,
(||m_Gamma||^2+Tr C_D-Cref)/sqrt(2), with fixed Cref. Their shared-trace
integral recovers the whole covariance. This uses established S33--34;
it does not count a new Schur identity as progress or add a cut coupling.

A temporal deformation of the entire slice can expose nabla_n v through
the material restriction dot v+nabla_chi v. The spatial RT normal m,
however, is TANGENT to Sigma0: nabla_m v=0 for the matched root. A spatial
curve deformation inside that slice does not expose the normal jet.
The reflected source already has k_n=0. These qualifications prevent
both an unjustified general zero and a spurious temporal force claim.

For G0 canonical matter the original free scalar region is specified.
Keep its two right-bank fields distinct after closing the complement;
closing every trace merely gives normalization and cannot determine its
half-modular entropy response. An all-orders gravitational right-factor
construction is not needed just to define this canonical scalar problem.

## A concrete kernel derivative on the fixed-background scalar cone

Use the MINIMAL Friedrichs scalar on
g_n=dr^2+n^2 sinh(r)^2 dtheta^2+cosh(r)^2 d ell^2, theta period2pi.
This is the fixed-background scalar cone, not the smooth gravitational
replica saddle. No curvature-delta phi^2 term or physical wall is added.
Under the constant unitary density conversion to L2(dV_1),

 K_n=K_1+(n^-2-1)A_theta, A_theta=-sinh(r)^-2 partial_theta^2.

With w=sinh(r)cosh(r), u=sech(r), the exact ground-state transform gives
the radial lower bound1+sech(r)^2. The angular/longitudinal energies
are nonnegative, so K_n>=1/4 for every n>0 at mass squared-3/4.
Positive coefficient equivalence gives common Friedrichs FORM domains,
without asserting equal operator domains or pointwise axis traces.

The bounded form B=K_1^-1/2 A_theta K_1^-1/2 has norm<=4. Therefore

 G_n=K_1^-1/2[I+(n^-2-1)B]^-1K_1^-1/2,
 dot G_1=2G_1 A_theta G_1.

The independent review accepts this derivative in the declared form
domain. It provides a controlled kernel response instead of assuming
one exists on the changing cone. For fixed L2 source rows it contributes
2<A_theta^1/2 L_b,A_theta^1/2 L_c> to the covariance derivative.

Normalization is essential. The physical Green kernel relative to
dV_n=n dV_1 is Gphys_n=G_n/n. A fixed coordinate-density source mu has
L2 row s_n=n^-1/2 mu/dV_1. For those fixed densities the derivative is

 -C_1+2<A_theta^1/2 L_b,A_theta^1/2 L_c>.

The actual angular/geodesic row derivatives ADD to this expression.
Equivalently use FC2's general two-row chain rule once; do not add -C_1
again if the half-density variation is already in dot s. Fixed C0 does
not vary. The positive inverse-only term is not a positivity theorem
for the actual covariance variation or entropy.

## Next physical comparison and full goal

Use the existing near-one source variations and OW5 canonical ordered
replica word to assemble the ORIGINAL open-right-bank row and contact
derivative with the cone response. Preserve both scalar endpoint angles,
normal paths, half-density factors, fixed C0 and the partial trace. Show
that this coefficient matches the canonical half-horizon entropy force,
including the original regulator response. Do not substitute the smooth
n=2 metric or keep a newly transformed source array fixed.

The available cone form estimate does not yet control the simultaneous
shape/contact coefficient or its original angular-word continuation.
The full gravitational WN5 remainder, selected volume PLUS surface,
state/reference dictionary, missing real-scalar matter/counterterms and
unfitted bulk sum remain required. Differentiate at the original smooth
regulator first and remove it at the requested perturbative order;
nonlinear unregulated entropy differentiability is not an added gate.

## Receipts and reproducible algebra control

Candidate:8f3bf3d4aaa3e66b8f896ade01147f7c64ed887094db4588ee77e73840f8be5f.
Independent internal review:
df35e7b301bd3bee69254575818c28a7ba7738f024719e60f382ac2f06d324dd.
Both were read, including the final density and spatial/temporal scope
qualifications. This is model-assisted internal review, not external
peer review. The frozen candidate remains unchanged.

Parent ran these two exact SymPy controls at12:20:50UTC; both residuals
were zero. They check algebra, not domain closure or physical matching:

```python
import sympy as s
r=s.symbols('r',positive=True)
f=s.Function('f')(r)
u=1/s.cosh(r); w=s.sinh(r)*s.cosh(r); V=1+1/s.cosh(r)**2
assert s.simplify(-(s.diff(u,r,2)+(1/s.tanh(r)+s.tanh(r))*s.diff(u,r))/u-V)==0
assert s.simplify(w*(s.diff(f,r)**2-V*f**2)-w*u**2*s.diff(f/u,r)**2-s.diff(w*s.diff(u,r)/u*f**2,r))==0
```

No new numerical campaign, source download, external message or fitted
coefficient. Parent direct guards12:14:16,12:15:14,12:16:26,12:16:49,
12:18:08,12:19:21,12:20:09,12:20:51,12:21:36,12:22:25,12:23:26UTC
all stayed within120s. The reviewer records a145.844s direct lapse and
22s scientific-deadline closeout overrun; its watcher does not excuse
either. Reviewer closed and all owned monitors stopped: parent19588
exit130 after inspecting through12:22:55UTC. Latest direct12:23:26UTC
37% weekly remaining. Preserve30%, stop35% or unknown and check before
continuation. The provenance audit does not certify mathematical truth,
physical equality, novelty or full-goal completion.

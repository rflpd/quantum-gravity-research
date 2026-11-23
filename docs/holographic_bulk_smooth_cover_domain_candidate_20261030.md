# Finite-energy transmission on the actual smooth integer cover

2026-10-30. Candidate SC1--4 for independent challenge. This concerns the
auxiliary quadratic tensor/vector/scalar forms on the ACTUAL smooth RS5
replica cover. It does not glue unchanged n=1 sheets into an excess cone.

## SC1. The domain to identify

Fix integer n and the smooth cover (M_n,g_n) with period2pi n and
F_n:(rho,theta,u)->(n rho,theta/n,u/n), g_n=F_n^*g_1. Transport the
proper complete-H3 tensor form domain and its positive gap by this isometry.
Cut M_n into its actual fundamental cells, whose physical normal opening
at RT is2pi/n. At open faces, match all tensor components by the original
right-bank cyclic identification and complement identity, including the
normal-frame transport inherited from the smooth cover. The geometric
identification is part of the domain; it is not a constant componentwise
permutation in unrelated singular polar frames.

Let V_sewn consist of piecewise H1 sections with finite SUM of their H1
norms on all cells, matching traces on every open identified face away
from RT, and the inherited proper condition at infinity. Claim:

 V_sewn = restriction-to-cells of H1_proper(M_n).       (SC1)

This claim uses the correct cells and frame transition functions. It says
nothing about an unrestricted H^(1/2) partial permutation on a g_1 seam.

## SC2. Why the codimension-two locus adds no independent H1 wall

Away from RT, matched traces cancel the codimension-one distributional
jumps, so the identified piecewise section u lies in H1(M_n minus RT).
On a compact regular chart along RT, use smooth normal coordinates with
radial distance r. Volume is bounded above/below by a constant times
r dr dphi ds. Choose chi_e=0 for r<=e^2, chi_e=1 for r>=e, and
chi_e=log(r/e^2)/|log e| in between, with endpoint smoothing if needed.
Then the normal-gradient energy on a fixed compact RT segment is

 int |d chi_e|^2 dV <= C/|log e| ->0.               (SC2)

Finite piecewise energy gives u and its existing weak covariant derivative
in L2 across this chart. For each compact smooth test, the error from
inserting chi_e is bounded by C||u||_L2 ||d chi_e||_L2 ->0. The ordinary
terms converge by dominated convergence. Thus the derivative identity
extends across RT, with no delta there, and u is H1 on the smooth chart.
Use smooth bundle frames, whose connection coefficients are locally
bounded; no conclusion relies on a singular polar component derivative.
Local compact charts cover the noncompact RT curve. The assumed global
finite norms supply global H1 membership; no uniform estimate at the
conformal endpoints is inferred. The reverse inclusion follows by H1
restriction and matching traces. Proper smooth approximation is inherited
from the complete smooth-cover form domain, not an extra RT boundary rule.

## SC3. Forms, sources and inverse

The local form integrals on the cells sum to the complete-cover form:
faces/RT have measure zero and the weak matching above excludes jump
derivatives. Thus the sewn auxiliary form is the transported proper form,
including its coercive bound. Its self-adjoint realization has the same
inverse by uniqueness. Outward conormal transmission follows weakly from
the operator domain; it is not imposed as extra independent Dirichlet data.

The argument applies to the full tensor P0, the proper vector ghost
operator A_v, and the admitted scalar form with its original boundary
domain. Tensor trace rotation J_n commutes with isometric transport, so
the sewn metric bilinear covariance is F_n^* D_H. For an admitted original
source K_n, its half-vertex response is D_n K_n/2, provided its sewn dual
is exactly the restriction of that same global source. Original preparation,
normal-geodesic metric derivative, both source ends and fixed reference
prescription must accompany the transport. This is not proof that a finite
geodesic source is already the paper's point-local double trace.

## SC4. Limits of this conclusion

SC1 identifies a quadratic smooth-cover transmission domain, not a
positive physical gravitational density matrix or a nonlinear BRST
construction. Ghost determinants/Berezin orientation, the actual dressed
observable dictionary, noninteger replica differentiation, endpoint limits,
and source-dependent same-order terms still need their own construction.
For momentum insertions use the SP/CM phase-source completion, retaining
its single A delta contact; configuration derivatives alone omit it.

Zero local H1 capacity of RT does NOT imply a zero entropy surface term.
The saddle's angle/reference, original joint action and replica variation
are separate operations; the derivation takes fixed n and fixed background.
No arbitrary self-adjoint extension at RT, fitted edge state, deleted
constraint contribution or complete entropy value is licensed here.

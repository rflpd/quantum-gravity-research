# Gauge Source Identity and Surface Derivative Test

October 4, 2026. Prospective protocol. The preceding turn only confirmed
the strategy (no research progress). This batch tests the original-region
boundary matching requirement, not a replacement entropy observable.

## Question

For the existing EH potential and fixed-vector charge, what source term
accompanies a metric gauge transformation? Does the actual gradient vector
used in the descendant calculation justify dropping the second charge in
equation 3.42 of the archived modular-Witten paper?

Use omega_P(A,B)=delta_B theta(A)-delta_A theta(B), theta=(div h-grad tr h)
/(16piG), Q_zeta=-epsilon_ab c nabla^a zeta^b/(16piG), and
chi_zeta=delta_h Q_zeta-i_zeta theta(h). Keep vectors fixed during the
metric variation. All new computations are separate from frozen inputs.

## Checks and Failure Criteria

1. Direct symbolic differentiation in Poincare AdS3, with a nontrivial
   on-shell scalar descendant A and a general, non-gradient vector zeta.
   Independently construct the full five-term P current, the variation
   of Q (including volume and inverse metric variations), theta and dchi.
   Test the proposed identity omega_P(A,Lie_zeta g)=-dchi-zeta.T_A.
   Require exact zero residual for all three current components. A nonzero
   residual reopens the convention/source derivation, not a fitted sign.
2. Test conformal variations separately, including nonzero traces and
   i_zeta theta. Derive the charge at the bifurcation surface for
   h'=h+Lie_V g=-k gF, V=-k grad F/2, q=Lie_xi F. In particular, zero
   Lie_xi h' at the surface does not by itself imply zero derivatives.
3. Evaluate any surviving second charge on the unchanged compact prepared
   source. Use independent source and transverse refinements and preserve
   the positive-cross-section versus induced-inner-boundary distinction.
   Require source and transverse changes below 1e-6 relative and nonzero
   magnitude above 1e-12 if a nonzero-charge claim is made. Check regular
   chart derivatives directly, not only the simplified charge formula.
4. Obtain a separate derivation and challenge the physical interpretation.
   Distinguish bare EH from the semiclassical symplectic form, and local
   HW conditions from any extra classical-extremality requirement.

## Decision

A nonzero second charge would invalidate dropping it for this bare metric
and vector on the strength of surface boost invariance alone. It would
not, without a full matter-state transformation, refute the published
physical result. Preserve the existing printed-sign warning and do not
repair it by silently changing surface orientation. Resolve this issue
before declaring a selected-diagram surface completion or adding matter
terms. The complete state map, ledger and unfitted bulk sum remain required.

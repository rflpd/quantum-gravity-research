# Quadratic Area and Generalized Shape Protocol

October 4, 2026. Prospective calculation after the verified leading matter
shape match. The previous turn was progress. All prior frozen artifacts
remain unchanged and the complete reconstruction objective remains active.

## Convention and Required Identity

Use g(lambda)=g0+lambda h+lambda^2 g2/2 and X(lambda)=X0+lambda v+... .
Report second derivatives separately from quadratic coefficients. In the
regular (p,m,Y) chart use the existing exact AdS metric, in particular
g_YY=1+pm and g_pm=1/2 at X. For a normal graph, direct expansion gives

```text
A''_background[v,v] = integral dY (v^p v^m + v'^p v'^m).
```

Derive rather than assume its Jacobi operator. For a fixed ambient flow V,
retain its second-order coordinate acceleration V.partial V, its tangent
Jacobian, and g2'=g2+2Lie_Vh+Lie_V^2g0. At finite Y endpoints retain the
tangential reparametrization/acceleration boundary contribution. An actual
metric h is not enough without these pieces in a quadratic area comparison.

## Independent Checks

1. Symbolically expand the exact induced line element for generic normal
   profiles and a general manufactured h,V. Compare the moving-flow area
   expansion with the second-order pullback at fixed X. Require exact
   zero residual; omitting either curvature or the second pullback must
   produce a nonzero control. No equation of motion is imposed for this
   geometric identity.
2. Use the ACTUAL prepared h=kH[F], k=-3G/sqrt2, and V=-k grad F/2.
   Evaluate regular source jets directly. Test the pointwise quadratic
   identity including finite-endpoint derivative terms. Independently
   integrate the ambient flow and its tangent Jacobian at Y=0,.4,.9,2,
   at signed lambda=1,.5,.25, with G=1 as a normalization convention.
   Evaluate the original g0+lambda h on that moving curve. Require final
   central second-derivative error below1e-5, compared with the complete
   pullback coefficient. These are auxiliary paths with g2=0; an unknown
   physical common g2 cancels from the difference, not from full entropy.
3. Integrate finite source-vector shape terms on Y in[-2,2] and preserve
   each endpoint term. Then compare cutoffs6,8,10 and independent source
   grids40x80,64x128; use Y orders96/128/192. Require source and transverse
   refinements below1e-6 for every nonzero aggregate and final integral
   gauge residual below1e-8. Bound tails analytically for the actual gap.
4. Combine the geometric force with the independently verified leading
   matter gradient s_a=kF_a/(8G). Test linearized stationarity for normal
   v^p=-kF_m, v^m=-kF_p with the full Jacobi operator. Evaluate separately
   twice the mixed area term, the background surface Hessian and twice
   v.s. Compare their sum with the on-shell stationary-shape expression.
   Require1e-8 relative agreement and record how omission/double-counting
   changes it. This is the shape-dependent correction relative to a fixed
   surface, not the complete order-G entropy coefficient.
5. Obtain independent analytic review of factors, curvature, endpoints,
   source state and relation to the two-charge EH balance. Preserve all
   failures and assess the next physical equality before missing-matter
   work. No finite impossible purification is used.

Up to28independent numerical jobs, at most4review workers, BLAS1. Numerical
refinement is not a rigorous roundoff certificate or a substitute for the
full contour/state/renormalization and unfitted sum requirements.

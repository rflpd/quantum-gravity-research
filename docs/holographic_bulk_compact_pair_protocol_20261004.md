# Exact Compact Advanced Probe

October 4, 2026. New bounded test of the
[prospective paired fold](holographic_bulk_compact_fold_next_20261004.md).
The prepared Euclidean source and all frozen earlier artifacts are unchanged.

## Question and Prescription

Test the Lorentzian integration-by-parts identity with an EXACT advanced
response to a compact smooth external source, not a finite imaginary-time
approximation truncated to positive time. Use the full Wightman TT kernel
with observation on the positive-width Euclidean cap. Do not replace it
by its imaginary part or the causal tensor kernel.

In Poincare coordinates `(t,z,x)`, choose

```text
b(u)=exp(1-1/(1-u^2)) for |u|<1, zero otherwise,
j_P(s,b)=b((s-1)/.3) b((b-2)/.3).
```

This C-infinity source is supported inside the original right boundary
wedge, with positive-time gap .7 and `b-s>=.4`. Its Rindler source is
`j_R(T,Y)=exp(-Y) j_P(exp(Y)sinh(T),exp(Y)cosh(T))`.
It is an external probe only, not a replacement of the prepared state.

For `R=sqrt(z^2+(x-b)^2)` and `j_n=partial_s^n j_P(t+R,b)`, the exact
advanced response to `K_P=z^3/[z^2+(x-b)^2-(t-s-i0)^2]^3` is

```text
q_A(t,z,x) = -pi*z^3/8 integral db
                    [j_2/R^3-3*j_1/R^4+3*j_0/R^5].
```

Derivation: on the advanced sheet `-2 Im K_P=-pi z^3 delta''(D)`;
integrate the future root in s to get `j_P(t+R,b)/(2R)`, then take two
derivatives with respect to z^2 at fixed t,x,b. Differentiation is
legitimate at fixed positive z and compact smooth j. Thus there is no
scalar contour-width parameter in this test.

Compute the gradient and Hessian analytically, form `H[q]=nabla nabla q-g q`,
then transform the covariant jet using the exact Rindler-to-Poincare map.
Use source quadrature refinement independently of vertex quadrature.

## Verification and Fixed Gates

1. Check compact support, source derivative implementation, exact coordinate
   metric pullback, scalar trace `(Box-3)q`, and gradient/Hessian derivatives.
2. Independently evaluate the delta-root formula by numerical differentiation
   of `j(t+sqrt(u+(x-b)^2),b)/(2sqrt(u+(x-b)^2))` at higher precision.
   Agreement target 1e-8 relative for nonzero scalar values.
3. Check the boundary coefficient `z q_A -> -pi j_P/2` at shrinking z;
   compare the subleading `pi*z*(partial_t^2-partial_x^2)j_P/8` term too.
   This is a numerical control, not a uniform boundary proof.
4. At declared fixed cap observations and a finite original-coordinate
   Lorentzian box, compare direct volume with ALL six directed faces,
   in all six symmetric tensor components. Target relative 1e-4, with
   independent source and vertex refinements below 1e-4. Preserve failed
   coarse cases. Check that omitting initial/other faces changes the result.
5. Derive signs analytically and have the joint cap/initial-face issue
   challenged separately. Finite-box agreement alone does not justify
   spatial exhaustion or removal of the cap width.

No fitting to the replica target, novelty or empirical claim, full modular
integral, selected graviton diagram, surface matching, state map, matter
completion or renormalized entropy result follows from this control.
The full active goal and its completion criteria remain unchanged.

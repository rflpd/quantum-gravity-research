# Inner charge from a regular inverted boundary chart

Derive the linear spatial Hamiltonian flux on H2 with lapse N=1/z
without imposing radial gauge. With lower-index spatial perturbation h,
verify the current

    V^i=N*(nabla_j h^ij-nabla^i trh)-h^ij*nabla_j N+trh*nabla^i N,
    div V=N*delta R,
    -V^z/z^2=hzz+2*hxx+z*partial_z hxx-z*partial_x hzx.

Check the FG reduction and inversion isometry explicitly. For
U=z/(z^2+x^2), V=x/(z^2+x^2), assume a primed radial-FG perturbation
h'_UU=h'_UV=0, h'_VV=H(U,V), with |H|<=M and both first derivatives
<=M1 in a neighborhood of the inverted boundary point. Derive a
uniform ALL-x bound, not just fixed-x falloff, on the original-chart
inner flux. Do not assume a regular gauge transform from the pilot.

Use smooth H=1 and H=1+U as kinematic tests, not Einstein solutions.
Compare numerical full-line flux with analytic constant cancellation and
z^-4 scaling of the U term at z=2,4,8. Require constant integral absolute
<1e-11 and scaling relative<1e-9. Check each numerical charge below
[27*pi*M/(2*z^3)+16*M1/(3*z^4)]/(16*pi*G), with M=2,M1=1,G=1.
Check the old homogeneous mass direction produces an inverted boundary
component proportional to B/V^4. This tests the proposed regularity
criterion, not proof that the prepared metric satisfies it.

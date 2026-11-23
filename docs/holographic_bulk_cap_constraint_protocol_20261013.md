# Cap scalar constraint protocol

For canonical S_ell=-sqrt(2) integral_caps J L_ell^2, test
tr T=-(Box-3)S_ell/4 and psi_delta=-pi*(S_ell-S_0), G=1.
Subtract the exact zero-heat square before source summation. Use actual
source24x48 and Hermite24. Refine independently to source32x64 and
Hermite32; relative field changes must be below 1e-4.

At (t,z,x)=(0,.2,.1),(.15,.2,.1), ell=.02, use central differences
for Box=z^2*(-partial_t^2+partial_z^2+partial_x^2)-z*partial_z.
Steps .0004 and .0002 must give relative residual below .001 and
improve against 4*pi*trT from the independent canonical trace script.
Record field values at ell=.04,.02,.01; finest must be smaller in
absolute value than coarsest. Verify zero-heat subtraction exactly.

This is a particular scalar constraint response only. No homogeneous
solution, global gauge, metric boundary condition, TT remainder or
physical modular surface term is selected by passing these gates.

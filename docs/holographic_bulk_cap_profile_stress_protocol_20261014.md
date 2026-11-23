# Actual Nonzero-Join Profile Stress Protocol

Use physical scalar u_phi=sqrt(z)u_psi, where

    u_psi=[1/sqrt((z-a)^2+x^2+(y-t)^2)
           -1/sqrt((z+a)^2+x^2+(y-t)^2)]/(4pi), a=.7,t=.8.

The poles are outside the ket y<0. The field is harmonic there, odd in z,
smooth at the join, and its join restriction decays as inverse distance
squared, hence is square-integrable in the flat canonical spatial measure.
The physical field solves minimal AdS KG at m^2=-3/4. This is a chosen
admissible scalar boundary profile, not a proposed gravitational state.

Compute actual ket source weights from source_grid(ns,2ns). Fix ell=.16,
the established cap_filter, and boundary O=sqrt(2pi) partial_z psi.
The source mean is the smeared boundary derivative of u_psi. The conditional
physical leg is the difference between the original and y-reflected
boundary-to-bulk legs z^(3/2)/(sqrt(2pi)*(z^2+dx^2+dy^2)^(3/2)).
Compute analytic first derivatives before smearing and then form the
minimal polarized stress B, including mass -3/4, after smearing each leg.

Evaluate -sqrt(2) integral_ket J[B(L_D,L_D)+2 a_b B(L_D,u_phi)]
at(z,x,y)=(.4,.2,-.3) and(.4,.2,0). No reflected-bra factor.
Use x Gauss-Hermite and y split plateau/transition Gauss-Legendre.
The plateau standardized Gaussian is truncated to[-10,min(10,(-GAP-by)/ell)].
This discards at most two standard Gaussian tails beyond ten sigma in
source integration; it is not the removal of a bulk radial regulator.

Run(ns,quadrature)=(32,48),(48,48),(48,72). Require relative total-tensor
changes<1e-4, omitted-mean relative error>.01, join Dirichlet residual<1e-13,
and absolute mean-cross T_yx at the join>1e-6. These are local numerical
refinement gates, not uniform continuum stress or total error bounds.
Tests independently finite-difference the profile/leg gradients, check KG,
and check boundary derivative normalization. Preserve any failed report.

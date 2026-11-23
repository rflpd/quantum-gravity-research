# Uniform geometric exhaustion, without preparation-regulator interchange

The exact smooth source and all needed derivatives are separated from
the time-zero slice by delta=tanh(.25)>0. On the CLOSED interval
|x|<=R, the source kernels have uniformly positive spatial denominators.
Their small-z expansion can therefore be differentiated to any fixed
needed order, uniformly in x, including x=+/-R. In a smaller common
time neighborhood the reflected analytic kernel continuation has the
same uniform control. This is stronger than compact-interior convergence.

Use F=z^3 f(t,x)+O(z^5), I=z^3 f/3+O(z^5), D=2z^5 f/15+O(z^7),
with controlled differentiated remainders. The fixed source is even
under time reflection. At t=0 the finite-map formulas give

    gamma^z=4C z^4 f/3+O(z^6)
    gamma^a=8C z^5 partial^a f/15+O(z^7), a=t,x
    h_tt=-4Czf+O(z^3), h_zz=-8Czf+O(z^3), h_xx=4Czf+O(z^3)
    H_tt=-4Czf/3+O(z^3), H_xx=4Czf/3+O(z^3), H_zmu=0.

Here h=h_part, H=h_comp, C=3/sqrt2, with coordinates(t,z,x).
In particular h_tt+h_xx and H_tt+H_xx are O(z^3), not merely O(z).
These cancellations matter. For A=Lie_K h, B=Lie_K H, zeta=[K,gamma],

    h_zx=O(z^2), h_ti=H_ti=0
    A_tz,B_tz=O(z^2); A_tx,B_tx=O(z^3)
    A_tt,A_ij,B_tt,B_ij=0, i,j=z,x
    partial_t A_tt, partial_t A_ij, partial_t B_tt, partial_t B_ij=O(z)
    zeta^t=O(z^5), zeta^z=zeta^x=0
    partial_t zeta^z=O(z^4), partial_t zeta^x=O(z^5).

The zero statements apply on the slice, not in a spacetime neighborhood;
keep the displayed nonzero time jets when constructing the charges.

## Each term converges separately

With epsilon_tzx=-z^-3, the source components reduce to

    M_zeta[h]_zx=zeta^t h_tt/(16pi z)
    M_gamma[B]_zx=(gamma^z A_tz+gamma^x A_tx)/(16pi z).

Both are O(z^5). The second uses T_B=A/(16pi), not B/(16pi).
Termwise use of the full deltaQ-i_v theta formula and the component
orders above gives the following uniform bounds. They hold for each
listed object separately, not only for a cancelling difference.

| Object U | U | partial_z U | partial_x U |
| --- | --- | --- | --- |
| Either ordered source component M_zx | O(z^5) | O(z^4) | O(z^5) |
| Either charge component k_x | O(z^6) | O(z^5) | O(z^6) |
| Either charge component k_z | O(z^7) | O(z^6) | O(z^7) |
| Either current omega_P(h,A)_zx or omega_P(H,B)_zx | O(z^5) | O(z^4) | O(z^5) |

First time derivatives of these coordinate components vanish on the
reflection slice. For the currents, varying theta supplies schematic
coordinate weights z^3 u*partial(v) and z^2 u*v. Reflection and the
enhanced orders of the ti components give O(z^5) for EACH current.
Its convergence thus does not require using the sourced identity to
replace a potentially divergent volume difference by a finite boundary.

On RT, dz/dY=-zx/R and dx/dY=z^2/R. Each charge density is therefore
O(z^8), and so is its Y derivative. Its omitted endpoint tail is O(w^8).
Each bottom charge integral is O(w^6). Each source/current volume has
an absolutely convergent improper integral, with excision error bounded
by a constant times integral_0^w 2sqrt(R^2-z^2) z^5 dz=O(w^6).
There is no division by R^2-x^2, so endpoint uniformity is not lost.

## Exhausted identity and limits of the conclusion

For D0={z>0,z^2+x^2<=R^2}, geometric exhaustion gives

    -integral_D0 omega_diff,zx dz dx
      =integral_R [k_zeta(h)-k_gamma(B)]_Y dY
        +integral_D0 [M_zeta[h]-M_gamma[B]]_zx dz dx.

The bottom term has vanished, not the bulk source sum. Every constituent
has its own absolute improper limit. Interior-node zero-cutoff quadrature
is therefore a legitimate independent numerical route without evaluating
the metric at z=0. Big-O bounds alone do not supply a numerical error bar.

Internal read-only reviewer Pasteur,01a1358d-4868-7382-a2a9-33811431b0a1,
independently checked all component powers, first-derivative bounds,
endpoint uniformity and separate current convergence. No reviewer
numerics or external review is claimed.

This proof concerns the FIXED limiting metric family and a geometric
cutoff w. It neither interchanges the preparation wall/heat limits nor
settles Euclidean source/reference contacts. It is not physical inverse
selection, a vanishing-stress theorem, or a complete entropy result.

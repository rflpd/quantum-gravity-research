# RT frame conversion of the canonical face generator

2026-10-28. Parent candidate. Fixed initial cut and background normal frame;
no moving-QES or physical quantum sewing theorem is asserted. This compares
CM7 with the ORIGINAL J6/J10--14 action-current convention, not a new corner.

## RT1. Coordinate one-form in the physical surface frame

CM7 is, in the spatial coordinate plane i,j=z,x,

    b_E=int_edge ds_flat a0 n_i[(q00+tr2 q)delta_ij-2qij]delta beta_j,
    a0=1/(4kappa z), beta_i=q0i.

The physical unit normal and tangent have the same orthonormal-component
directions as their coordinate-plane unit vectors. The line element is
ds_gamma=ds_flat/z, so a0 ds_flat=ds_gamma/(4kappa). Decompose beta into
the outward-normal m and Stokes-tangent e components. Then exactly

    b_E=int_edge ds_gamma/(4kappa)
              [(qnn,E-qmm+qee)delta qnm,E-2qme delta qne,E]. (RT1)

This uses all tensor indices and the density conversion once. It holds
on the RT semicircle and on other smooth spatial edges in this slice;
no special coordinate choice that sets qme or qne to zero is made.

## RT2. Wick orientation and the fixed-face symplectic correction

For tau=iT and future n, qnn,E=-hnn, qnm,E=-i hnm and qne,E=-i hne.
Spatial components agree. The mechanical Lorentzian momenta obey p_L=i p_E,
so the continued one-form is b_L=i b_E:

    b_L=-int_edge ds_gamma/(4kappa)
                 [(hnn+hmm-hee)delta hnm+2hme delta hne]. (RT2)

Use the project's ordered field-space derivative
d_P b(1,2)=delta_2 b[h1]-delta_1 b[h2]. Since
delta B_Sigma=int Cq:delta q+b_edge and its second variation commutes,
the interior momentum conversion contributes -d_P b_L. Thus

    Delta Omega_face(1,2)=int_edge ds_gamma/(4kappa) {
      h1_nm(h2_nn+h2_mm-h2_ee)-h2_nm(h1_nn+h1_mm-h1_ee)
       +2(h1_ne h2_me-h2_ne h1_me)}.                   (RT3)

This is the WITHOUT-JOINT correction. At the fixed orthogonal faces the
original corner has delta A=A h_ee/2 and delta eta=-h_nm. Its J4 form is

    Omega_J=int_edge ds_gamma/(2kappa)
                           (h1_nm h2_ee-h2_nm h1_ee). (RT4)

Adding it ONCE to RT3 gives

    Delta Omega_action(1,2)=int_edge ds_gamma/(4kappa) {
      h1_nm(h2_nn+h2_mm+h2_ee)-h2_nm(h1_nn+h1_mm+h1_ee)
       +2(h1_ne h2_me-h2_ne h1_me)},                   (RT5)

which is exactly J13. Equivalently RT3 equals Upsilon-B_Sigma and RT5
equals Upsilon-B_Sigma+omega_J in the inherited notation. The CM face
functional B_Sigma is a generating functional; the J10 symbol B_Sigma
denotes a two-form. Their names do not identify these different objects.
The equality is at quadratic perturbative order on the fixed background,
so its line measure and component frames in RT3--5 are the background ones.

This explicitly reconciles the canonical momentum calculation with the
covariant/minimal/ADM current conversion. Adding a fresh corner to J13
would double count RT4. Omitting RT4 would retain the wrong h_ee sign.

## RT3. What cancels on a transmitted artificial seam

For the two pieces of ONE smooth initial slice, impose E11's actual
transmission: common pulled-back metric and scalar traces, common frame,
opposite outward spatial normals and matched outward conormal momenta.
The future Cauchy momentum is shared, NOT negated on the left.

In the coordinate RT1 expression reversal of the outward normal changes
the sign of b_edge. Therefore b_r+b_l=0 on matched data and variations.
The same is true of its ordered field-space derivative. In the physical
Stokes frame m_l=-m_r and e_l=-e_r, the hnm and hne slots change sign
while hme does not; RT3 and RT5 have the same opposite-orientation property.
For the shared future joint eta_l=-eta_r and A_l=A_r, the original joint
potentials eta delta A/kappa cancel as specified in E11. No condition
A_r+A_l=0 is introduced.

The interior integrals of the CM generator add to its whole-slice
integral; its internal edge terms cancel. This is the explicit local
polarization compatibility needed by classical smooth transmission. It
does NOT remove a physical outer boundary term, a nonmatched edge datum,
the scalar flux obstruction of E10 on a single side, or an independently
varied normal embedding/frame. Such data require the original extended
potential, not substitution into RT5 alone.

At a finite integer-replica regulator, endpoint changes of polarization
cancel only when the SAME generator is used on each matched variable and
the sum is invariant under the prescribed sheet permutation. The algebra
sum_k[B(y_(k+1))-B(y_k)]=0 is necessary bookkeeping, not a construction of
the actual gravity/ghost/corner measure or a proof that RT fixed-point
terms vanish. Smooth-cover regularity, the replica-selected right algebra,
induced constraint sources and the fixed joint reference remain required.
The classical cancellation above is not upgraded to full quantum sewing.

## RT4. Consequence for the remaining comparison

The explicit full action-momentum kernel of CM8 and its fixed-face RT
conversion now use the SAME action current as the target PC3. A finite
cut comparison must use that tuple, its A delta contact, RT3 and the
original corner once. It cannot be simplified to a bare homogeneous-mode
cut or a momentum-free configuration Schur kernel.

Next construct the constrained source map and the corresponding replica
sewing in that polarization, including BRST/ghost domain and the conformal
integration cycle. Keep source/bank defects and original ordered labels.
Even when a cap has sufficient RT traces, no product of actual continued
c-leg surface distributions is licensed without its own domain. No
numerical surface value, selected physical E/L coefficient, entropy or
new-physics claim is made by this fixed-face identity.

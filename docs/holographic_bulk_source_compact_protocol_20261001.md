# Compact source and half space preparation control

October 1, 2026. Additional protocol frozen AFTER the original smooth
cylinder-source checks and BEFORE evaluating this compact-source variant.
The original profile and its checks are retained, not silently replaced.

## Reason for the additional source

The original j=exp(-a s-1/s) is smooth on the noncompact cylinder and
prepares a finite-norm leading ket. Under z=exp(tau+i phi), its tail at
tau=-infinity reaches z=0. For a=1 the plane source behaves like r^2
times inverse-log corrections and need not be C-infinity at that added
point. This does not refute the cylinder calculation, but it prevents an
unqualified claim that its mapped source is globally smooth in the paper's
Euclidean plane. Use an explicitly compact alternative for that purpose.

Keep a=1, gap=1/2 and set L=2. With s=-tau-gap, choose

```text
j_c(tau)=exp(-a s-1/s-1/(L-s)) for 0<s<L, and zero otherwise.
J_cyl=j_c/(2pi), T2=:O^2:/sqrt(2), Delta_T2=3 at G=0.
```

This profile is flat at both support endpoints. Its moment is the positive
integral M_c(E)=exp(-E gap) integral_0^L exp(-(a+E)s-1/s-1/(L-s)) ds.
It obeys 0<M_c(E)<=M(E), so the original norm tail bound applies unchanged.
The Fourier selection rule, pair factorials and range constraint also remain.

## Explicit plane source

Use z=exp(tau+i phi), w=-i(1+z)/(1-z), w=x+i t_E. The disk maps to
the lower half-plane and tau=0 to the preparation line t_E=0. The pulled
back plane metric is Omega^2(d tau^2+d phi^2), with
Omega=2|z|/|1-z|^2. Since T2 is a normalized generalized-free primary,
T2_plane=Omega^(-3) T2_cyl; invariance of integral J T2 gives

```text
J_plane(w)=Omega^(3-2) J_cyl(tau,phi)=Omega J_cyl(tau,phi).
```

The support annulus excludes z=0 and z=1. It maps to compact support
strictly below the preparation line:
|t_E| >= (1-exp(-gap))/(1+exp(-gap)) = tanh(gap/2),
|w| <= coth(gap/2). Hence the transformed profile, extended by zero, is
smooth and has no cut-adjacent or compactification singularity. Reflect
and conjugate it for the bra. The positive boundary half-line corresponds
to the cylinder semicircle 0<phi<pi. This is the paper's allowed half-space
state class, not an identification with the previous affine mixture.

This source transformation is at leading generalized-free order. The
order-G composite dimension, mixing and counterterms still need treatment.
Any normalization difference from the paper's symbol O^(2) must be carried
into J explicitly rather than changing the computed amplitudes.

## Numerical controls

Compute M_c and shell norms through k=32 at 50 digits, using positive
quadrature on [0,L/4,L/2,3L/4,L]. Check M_c(E)<M(E) at E=3,5,7,11,25.
Report partial sums and the inherited analytic tail at N=4,8,16,32.
Integrate the reflected-source boundary two-point kernel over [0,L]^2
with Gauss-Legendre orders 64,96,128. Require finest relative agreement
and last-grid change <1e-8; there is no omitted temporal domain for the
compact case. This is still numerical convergence, not outward rounding.

Check the Cayley source weight numerically at tau=-0.75,-1.25,-2 and
phi=0.2,1.3,3.0,5.0. Evaluate the derivative dw/d(tau+i phi), the source
weight identity Omega^2 J_plane Omega^(-3)=J_cyl and the support-distance
inequalities. Require scaled residual <1e-12. Deliberately using the
inverse source weight must fail at a fixed point.

These checks qualify the source family and leading ket only. They do not
compute a reduced density operator in the interval, a physical order-G
correction, the selected graviton diagram or the full interacting source.

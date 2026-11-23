# Opposite-cap mean response: finite-window diagnostic protocol

2026-10-24. Target: raw B(T_minus,T_plus) at G=1 for the original fixed
regulated scalar source. The current numerical pilot retains source order8,
all128 ket modes and the reflected bra. The all-mode basis is exact for
that finite center quadrature. It does not certify the center integral.

Use the qualified symmetric radial response. This is a finite-window
diagnostic approaching that target, not a certified full response value.
The Fourier calculation approximates fields only in the finite window;
its periodic continuation is never supplied as a global Hilbert source.
Likewise multiplying sampled spatial stresses by a window is a numerical
integration device, not a claim that the cut tensor is conserved.

## Source and finite Fourier representation

Use the continuous Fourier source
fhat_b(k,q)=exp(-ell^2 k^2/2-ik b_x) cap_transform(q,b_y), ell=.16,
with cap transition order64. Combine complete weighted source modes with
the saved coefficients. Sample p_i=2pi n_i/L for (L,N)=(32,512),(48,768),
both mesh1/16. Drop the two Nyquist lines explicitly; all remaining paired
modes have their conjugate partner. Include the ordinary zero mode only
as a finite-box quadrature node, not an independent physical global mode.

Scalar multipliers are the original P(z,p),P_z with normalized radial
profile width.04, upper support.4, kernel order36. For z>.4 use the exact
homogeneous continuation from P(.4,p). The inverse discrete transform is
multiplied by N^2/L^2, and fields are centered on [-L/2,L/2). Every source
mode belongs to the same scalar field; covariance need not diagonalize
in this spatial L2 basis.

Before integration compare all three spatial stress components at
(z,x,y)=(.06,.125,-.375),(.6,.1875,-.375) to the existing nonperiodic
continuous-Fourier calculation, source8, x order12/cut48, y order16/cut512,
same radial kernel. Require relative tensor discrepancy below5e-3 for
each box and point. Require source Fourier conjugacy below1e-12 and
imaginary scalar/derivative leakage below1e-10 relative to real fields.
These are finite diagnostics, not bounds on all points or derivatives.
Retain observed box changes and failed controls unchanged.

## Integration diagnostic after preflight

Take radial panels [0,.04,.1,.2,.4,.8,1.6,3.2,4], Gauss-Legendre order8
and12 independently. No endpoint z=0 is evaluated. Evaluate all modes,
sum canonical spatial stress with coefficient -sqrt(2), and retain the
original normal preparation implicitly through the proved response formula.
The bra is reflection y->-y, with the xy component changing sign.

On the plane use a C-infinity radial window chi equal to one for r<=4,
zero for r>=6, and chi=expit(1/t-1/(1-t)), t=(r-4)/2 in between. Apply
chi to each source's spatial stress in the symmetric form. Use mesh1/16
and the centered closed square [-6,6]^2; the window vanishes on its edge.
The radial contribution uses the full discrete min/max kernel through
the previously checked cumulative algorithm, retaining the diagonal once.
This product quadrature samples a kernel with a diagonal cusp; its radial
order change is diagnostic, not a high-order error theorem.

Form Q_chi=kappa sum_z w_z z P(chi T_spatial), kappa=8pi. Evaluate its
transverse Fourier boundary pairing with zero padding to periods32,48,64
at the same mesh, independently of the scalar field box. Include the
measure1/L_boundary^2 and both mixed-component contractions. The weighted
p=0 boundary contribution is zero. Report the radial contribution,
each boundary contribution, completed sums, imaginary residuals and the
result obtained by deliberately omitting the boundary contribution.

Keep all four scalar-box/radial-order combinations. The diagnostic checks
are finiteness, reflection/Hermitian consistency below1e-10, original input
hashes, and independent dense-kernel replay of the cumulative radial sum
at four declared grid positions (0,0),(1,0),(0,1),(2,2), below1e-11.
Report every spatial/radial/box change without imposing a post-hoc accuracy
threshold. No continuum precision or complete-source result is declared.

Fourier packs and stress arrays are saved with configuration and hashes;
outputs refuse overwrite. Use at most32 one-thread workers over independent
radial slices. Build stages may use16 BLAS threads separately, before any
worker pool. Artifact roots are holographic-bulk-mean-pack-L32-v1,
holographic-bulk-mean-pack-L48-v1, holographic-bulk-mean-preflight-v1, and
holographic-bulk-mean-window-v1 under data/derived.

Remaining errors include center quadrature, scalar Fourier truncation and
periodic images, spatial/radial omissions and window derivatives, boundary
Fourier quadrature, and floating arithmetic. This diagnostic does not
implement a regulator limit, selected modular cap/fold placement, C2
contacts, matter entropy or the full unfitted reconstruction.

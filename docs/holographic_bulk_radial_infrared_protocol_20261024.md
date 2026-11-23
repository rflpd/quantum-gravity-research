# Anisotropic infrared and global packet control

2026-10-24. This is a separately frozen supplement to the passing conformal
mode controls. Those modes have epsilon=O(p) and do not exercise the
candidate construction's potentially singular epsilon=O(1/p). The following
manufactured conserved source does. It is not the original prepared scalar
source and is not used to replace that source.

Take a fixed spatial tensor A=diag(1,-1), and q_a=(1+az)exp(-az). In a
frame aligned with p at angle theta, set C=cos(2theta), S=sin(2theta) and
Q=[[C,-S],[-S,-C]]. The bare radial metric is R_a=q_a Q, normal components
zero. Set T_a=E[z^-2 R_a]/kappa with kappa=8pi and G=1. Then

```
kappa Tzz = p^2 C q_a/2,
kappa Tzx = i p C q_a'/2,  kappa Tzy = -i p S q_a'/2,
kappa Txx = -C a^3 z exp(-az)/2,
kappa Txy =  S a^3 z exp(-az)/2,
kappa Tyy =  C a^3 z exp(-az)/2.
```

The boundary data are sigma=-C/2, epsilon=i(C,-S)/p,
t0=p^2 C/(2kappa), u=-i p a^2(C,-S)/(2kappa).
Thus the candidate form predicts, per Hermitian mode density,

```
bare_ab = -a^3(a+2b)/[kappa(a+b)^2],
boundary_ab = [a^2+p^2 cos(2theta)^2/2]/kappa,
B_ab = [a^2 b^2/(a+b)^2+p^2 cos(2theta)^2/2]/kappa.
```

Multiplying the fixed global tensor A by Qhat_w(p)=exp(-w^2 p^2/2)
gives real Gaussian spatial packets, with the Fourier measure
d^2p/(2pi)^2. For beta=(w1^2+w2^2)/2 the predicted full pairing is

```
B_packet = [a^2 b^2/(a+b)^2/(4pi beta)+1/(16pi beta^2)]/kappa.
```

These formulas are subject to the separate boundary review. The packet
source is globally L2: its spatial factors are Gaussian derivatives;
near zero its normal components are O(1), O(z), its spatial components
O(z); at large z all decay exponentially. The proposed completed metric's
global regularity still requires the separately assigned Hilbert proof.

Use (a,b)=(1,1.7), p={0.002,0.02,0.2,1}, theta={0,pi/8,pi/4}.
Test both chi profiles m=2,3 from the parent protocol, retaining all12
cases. The same generic connection-variation operator must return exactly
the stated source and annihilate both full gauge corrections symbolically.
Integrate the radial bare, full and gauge-only pairings with adaptive
quadrature epsabs=epsrel=2e-11, limit250. Require relative error
|x-y|/(1+|x|+|y|)<2e-9 in every comparison and profile difference.

For the packet use (w1,w2)=(0.7,1.2) and (0.3,0.4). Independently integrate
the exact mode density in p and theta and compare with the closed packet
formula below2e-10. This checks measure/angle normalization, not the global
Hilbert theorem. Require the lower-p epsilon magnitude to increase by
exactly the momentum ratio within1e-12 and all finite observables to remain
finite. Frozen inputs must remain unchanged. Write exclusively to
data/derived/holographic-bulk-radial-infrared-v1; no fitting or overwrite.

# Stable Radial Moments

For n=2,4 compute I_n(S)=integral_0^infinity z^n exp(-z^2-Sz)dz.
For S>=32 use terms j=0..8 of
sum(-1)^j (n+2j)!/[j! S^(n+2j+1)]. The Taylor remainder is bounded
by(n+18)!/[9! S^(n+19)]. This is an exact-arithmetic truncation bound,
NOT a floating-point or quadrature certificate.

For S<32 use Gauss192 on[0,10]. Its omitted tail is bounded uniformly
for S>=0 by the corresponding Gaussian moment tail. The optimized
coupled kernel computes low-S moments with matrix products on indices
E<32 then keeps only entries E+E'<32. Retain all q,q' couplings.

Compare both moments against independently scaled adaptive quadrature
at S=0,1,8,16,31.999999,32,32.000001,64,128,512,2048,4096.
Require relative discrepancies<1e-10. Compare original Q48 base and
split-fine responses against frozen plane-control values within1e-8.
Preserve the old Gauss192 high-S failure as a negative control.
Do not infer that a Q1024 response or total error budget has been verified.

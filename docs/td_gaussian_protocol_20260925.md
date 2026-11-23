# Gaussian Least-Decoherence Convention

Conditional derivation from TD2016v2 and PLD2017v1, not a universal TD prediction.
Fix each mass density mollifier to normalized3D Gaussian with coordinate standard
deviation sigma: g=(2pi sigma^2)^(-3/2)exp(-r^2/(2sigma^2)). Two such smearings
give Coulomb kernel F_sigma(r)=erf(r/(2sigma))/r, F_sigma(0)=1/(sqrt(pi)sigma).
For the2017least-decoherence choice, SI master dissipator is
-G/(2hbar) integral dxdy [mu_sigma(x),[mu_sigma(y),rho]]/|x-y|.

For a pointlike probe of mass m in two narrow positions separated by L, with
unchanged external-source density in both branches, the coherence decay rate is
lambda=Gm^2/hbar * [F_sigma(0)-F_sigma(L)]. The external unchanged density
cancels from the branch-density difference. Units:Gm^2/hbar is length/time,
F is1/length. Do not multiply by source mass for this single-probe decoherence.
Mass granularity and finite wavepackets require additional form factors.

Independent spectral check of dimensionless rate kernel at x=L/sigma:
f(x)=1/sqrt(pi)-erf(x/2)/x
    =(2/pi) integral_0^infinity exp(-q^2)[1-sin(qx)/(qx)]dq.
Freeze x=.01,.1,1,10; compare relative1e-8, validate positivity and small-x
limit f=x^2/(12sqrt(pi))+O(x^4). No physical sigma bounds or parameter fit.
Potential for two POINT mass distributions is -GmM F_sigma(r); extended
tungsten requires convolution with its actual density, not its center alone.

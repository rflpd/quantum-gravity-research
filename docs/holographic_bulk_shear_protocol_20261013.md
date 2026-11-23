# Constant physical shear: prospective protocol

This tests an independent, zero-momentum boundary polarization, not the
nonzero-momentum transverse response or full physical metric selection.
Keep the fixed scalar source and coordinate cap filter of the existing
preparation. Use pure AdS with g0=diag(exp(2s),exp(-2s)), fixed radial wall,
normal-smear prescription and heat length. Volume determinant is one.

For a source at distance b from the cap, q_s(y)=chi(y-b) times the
normalized Gaussian of width ell*exp(s). With S,Y from cap_source.transverse,

    F_s = exp(s) integral |qhat_s(k)|^2 S(exp(s)*|k|,ell) dk/(2pi).
    F'_0 = integral [(S+Y)|qhat|^2
                    +2*S*Re(conj(qhat)*FFT((y^2/ell^2-1)*q))] dk/(2pi).

The x momentum change of variable gives exp(+s), not exp(-s).
a*dS/da=Y. Fixed determinant does not mean fixed heat operator.
The finite-part source derivative is sqrt(2)*pi*F'_0, before any
geometry-dependent finite reference term. Radial contact is canceled by
its declared primitive; its trace still varies with the heat operator.
The area UV subtraction has zero shear derivative for fixed scalar J.

Freeze ell=.16,.08,.04, length64, even n32768, 513 source-distance points,
source128/256. Compare length128/n65536, n65536 at fixed length, 257
distance points, source96/192. Preserve absolute errors for cancellation.
Finite-s profile controls: distances GAP,.3,.7; steps .001,.0005; compare
central differences with analytic derivative, error divided by max(1,F0).
Require finest error<1e-5 and finer-step error no larger than coarse plus
1e-10. Analytic versus finite-s control is independent differentiation,
not independent continuum discretization. Unfiltered cylinder residual
must be reported: it need not vanish at finite box size.
Actual source/position/spacing refinements must be <1e-5 times max(1,F0).
No gate declares the small total response resolved relative to box error.
No full-suite claim, no fitted coefficients, no primary-scheme inference.

Background special-function identities: NIST DLMF sections10.29 and10.31.
https://dlmf.nist.gov/10.29 ; https://dlmf.nist.gov/10.31
The cap_source code already implements the required Bessel moments.

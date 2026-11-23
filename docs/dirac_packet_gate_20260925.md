# Positive-Energy Packet Covariance Check

## Result

The previous turn made progress through an exact kernel identity. This batch
removes its fixed-momentum/localization caveat: ordinary spatial translation
noncovariance persists for a normalized localized wavepacket supported entirely
on the positive spectrum of the free Dirac Hamiltonian. This remains a technical
model-consistency issue, not new physics, an observational result, or independent
external confirmation. Frame interpretation has not yet been resolved.

## Continuum Construction

In the spin-up invariant subspace and units hbar=c=m=1, use

    E(p)=sqrt(1+p^2)
    u(p)=(sqrt((E+1)/(2E)), p/sqrt(2E(E+1)))
    psi_tilde(p)=f(p)*u(p), integral |f(p)|^2 dp=1.

The full four-spinor has these entries at indices 0 and 2. The momentum
probability density is Gaussian with mean 1 and standard deviation 0.3.
Since H_free(p)u(p)=E(p)u(p) at every momentum, its negative-free-energy
projection vanishes exactly in the continuum. Its Fourier transform is a
normalizable localized packet, not a plane wave or compact-support assumption.

Let Pplus=integral |f(p)|^2*(1+1/E(p))/2 dp, Pminus=1-Pplus.
For U=exp(-i*beta*z/ell), translated U_a=exp(-i*beta*a/ell)U, the
covariance residual for the pure density operator is

    Delta=lambda*(|U_a psi><U_a psi|-|U psi><U psi|).

The subtracted -lambda*rho terms cancel. The overlap of the two unit vectors
is Pplus*exp(-ia/ell)+Pminus*exp(ia/ell). Therefore

    ||Delta||_HS = lambda*sqrt(8*Pplus*Pminus)*|sin(a/ell)|.

This is a Hilbert-Schmidt norm, not a trace distance, significance or measured
rate. Ordinary translation of the complete generator has the same residual
because its free Hamiltonian commutes with spatial translations. The argument
does not require a spatial derivative or a grid representation of momentum.

## Numerical Cross-Checks

`scripts/dirac_packet_gate.py` uses ell=lambda=1 and a=0.37. Continuum quadrature
gives Pplus=0.8566320337806519 and residual 0.3584389256164986.
Four Fourier representations (N,L)=(128,80),(512,80),(1024,80),(1024,120)
agree within 2e-15. The grid includes normalized momentum weights rather than
unweighted samples of a continuum density. Parseval normalization is checked.

Negative-free-energy weight is below 4.3e-33; probability in the outer 20%
of each spatial box is below 5.6e-31. A direct 256-by-256 density-matrix
subtraction for the coarse grid gives 0.35843892561649865, agreeing with both
the overlap formula and continuum integral. These are different numerical
implementations of one calculation, not independent research-group review.
No eigenstate of an interacting gravitational Hamiltonian was constructed.

Output: `data/derived/dirac-packet-gate-v1/checks.json`.
Tests: `tests/test_dirac_packet_gate.py`; three new controls plus four prior
translation tests pass. Parameters were chosen for a clear equation-level
test, not experimental realism. No observational noise or limits are inferred.

## Remaining Qualifications And Next Step

Positive-free-energy initial data do not prove that the dissipator preserves
that spectral subspace throughout evolution. The result only needs a permitted
initial state for a covariance identity. It does not assume that beta and
energy sectors are the same. A projection/Foldy-Wouthysen transformation of
the full dynamics is a different model unless all operators are transformed.

Next inspect the actual Rindler/tetrad conventions and approximations leading
to the source's Eq.4.19, and ask whether a specified simultaneous frame change
changes the symmetry being claimed. Check covariance of the entire generator,
not merely the jump. Do not conflate a preferred-origin effect under ordinary
translations with violation of the full equivalence principle, or claim an
erratum before this domain audit. No external communication is warranted yet.
The overarching discovery objective remains open.

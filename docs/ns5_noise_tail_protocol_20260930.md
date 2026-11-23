# NS5 Geometric Noise Continuum Tail Audit

Frozen before numerical execution, September30,2026. Audit the failed
Omega>160 tail for the SAME geometric receiver in ns5-geometric-noise-v1.
Keep that report and its0.1% acceptance failure unchanged. No box rescan,
new receiver, or threshold increase. The preceding turn made progress by
finding and documenting the unresolved high-frequency contribution.

## Analytic Target

Derive both incoming continuum channels for H=-d_x^2+2f-f^2, f=expit(2x).
For E>1, p=sqrt(E^2-1), take y~exp(-iEx) at the horizon and extract
y=Ain exp(-ipx)+Aout exp(ipx) at infinity. Then
psi_I=y/Ain, psi_H=y*-(Aout*/Ain)y. Normalize q modes per dE by
psi_I/sqrt(4pi p X), psi_H/sqrt(4pi E X). Check flux and reconstruct
the four channel-pair spatial vertices of the previous geometric operator.

At leading high energy, opposite-moving channels give
K(Omega,delta)=(Omega^2-delta^2)|bX_hat(delta)|^2/(32pi^2 Z^2),
bX=b/X, with Omega=E+E',delta=E-E'. The density is |a_hat(Omega)|^2 K.
Derive the factor from two Wick contractions, two opposite directions and
Jacobian1/2, not by fitting the box result. This is a leading high-energy
approximation, not the exact field covariance at small constituent energy.

Let M0=2pi integral bX^2 and M2=2pi integral (bX')^2. The inner delta
integral S satisfies max(0,Omega^2 M0-M2)<=S<=Omega^2 M0.
Use temporal Parseval integrals to bracket the leading tail from160 to
infinity. Independently integrate to3200; above3200 use
M0*||a''''||_2^2/(32pi Z^2*3200^6) as a Sobolev upper bound on the
LEADING approximation's remainder. Evaluate derivative norms at two
quadrature orders; these are numerical evaluations of analytic inequalities,
not an interval-arithmetic certification or a bound on WKB/string errors.

## Frozen Runs and Gates

Exact radial fixtures: Omega in{160,224,320}, delta in{0,16,40}; constituent
energies are their sum/difference halves. All15 unique energies, B12/16:
30 independent DOP853 jobs, up to32workers, one numerical thread each.
rtol1e-11,atol1e-13,maxstep.05,dense evaluation on spatial Gauss64/96.
Archive compact local mode samples/diagnostics, not full trajectories.
Flux error<1e-7; B12/16 pair-density relative difference<1e-6;
spatial64/96 relative difference<1e-6. Compare exact channel-summed density
with leading K, absolute difference divided by K(Omega,0)<0.5%.
Also record individual channels and relative errors without hiding zeros.

Leading integral bands[160,256],[256,400],[400,800],[800,1600],[1600,3200].
Composite Omega panels length<=32, Gauss24/32; delta Gauss192/256.
Tabulate a_hat and |bX_hat|^2 with spacing.125, Fourier Gauss384/512,
and check257 off-grid values; temporal absolute error<1e-10, spatial
power absolute error<1e-10, interpolation absolute error<1e-9.
Leading integral refinement<0.01%; analytic bracket must contain result
within1e-7 relative numerical allowance. Sobolev remainder bound divided
by computed leading tail<0.1%. Norm quadrature384/512 relative difference
<1e-6. Record leading small-energy corners min(E,E')<16 separately; do
not assert their exact size or omit them from the uncertainty discussion.

Re-use pinned upstream sources; no new PDF download needed. Add focused
tests, exact whole-report replay, written scope and local restart update.
No claim of a full-spectrum remainder bound, novelty, entanglement, global
state qualification or goal completion from this ultraviolet audit alone.

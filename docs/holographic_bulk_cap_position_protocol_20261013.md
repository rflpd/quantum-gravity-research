# Position-space cap metric pilot

At ell=.16, wall=.08 and observation depth z=.2, reconstruct the FULL
canonical-source metric by FFT wall constraints and direct finite radial
integration. Points X=(0,0),(.375,.375). Scalar cap profiles are sampled
on a centered periodic square; suppress Nyquist rows/columns before
differentiation. Include both reflected caps with odd y-index components
reflected with minus signs. Use independent spectral zero-wall-slope
formula, not an arbitrary zero Fourier coefficient.

Configurations (N,halfwidth,source order,radial order):
(128,6,16,12), (192,6,16,12), (192,6,24,12),
(256,8,16,12), (192,6,16,8). Use three independent worker processes.
Require relative Frobenius changes <.01 for grid, box and source;
radial change <1e-4. Require Fourier wall constraint residual and
zero-slope trace consistency <1e-10. Preserve failed outputs unchanged.

This is a periodic-box pilot and empirical convergence test, not a
certified whole-plane answer or physical mixed inverse. Report wall
constraints as an algebraic construction check, not independent bulk
Einstein validation. Track grid, periodization and source errors separately.

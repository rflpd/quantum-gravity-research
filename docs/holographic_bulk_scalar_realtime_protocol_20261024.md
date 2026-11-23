# Positive-time check of the prepared free scalar leg

2026-10-24. The initial-slice spectral pilot passed all ten gates. Its
comparison at t=0 does not independently test finite-time continuation.
This supplement addresses that specific remaining question without changing
the source, original thresholds, or earlier script.

Use the same fixed radial/heat/cap prescription and source8 centers with
indices 0,47,83,127, explicitly a sampled subset. At (z,x)=(.25,.1) and
t=0,.3,.7, compare the four spectral jets from the
[derivation](holographic_bulk_scalar_spectral_argument_20261024.md) with a
direct complex-time Dirichlet position integral:

```
q_b=N/(4pi) integral dr du dv [-w'(r)] f_b(v,u)
     {[(z-r)^2+(x-v)^2+(it-u)^2]^-1/2
      -[(z+r)^2+(x-v)^2+(it-u)^2]^-1/2}.
```

Use principal square roots continued from positive Euclidean separation.
The strictly negative cap time u provides the continuation prescription;
no real light-cone singularity is crossed. Differentiate this formula
analytically in z,x,t, then multiply by sqrt(z) for phi and retain its
radial derivative. This reference does not use Fourier cap transforms.

Spectral rules: E in [0,256], width2 panels with orders18/24, theta160/224,
cap96. Position rules: radial32/48 per fixed radial panel, Gaussian Hermite
32/48 in v, and order12/18 per at-most-ell panel in u. Integrate u from
b_y-10ell to -GAP/2, splitting at -GAP. The omitted Gaussian tail is not
claimed as a complete numerical error certificate.

Prospective gates: finite jets; spectral refinement and position refinement
each <5e-6; method agreement <5e-6, all normalized per time by maximum
absolute fine reference-jet magnitude; nontrivial imaginary field at t=.3
or .7; original inputs unchanged. Save all arrays and failed reports using
exclusive creation. One process with BLAS1. No real-time gravity, modular
integral, regulator removal or full state/entropy claim follows.

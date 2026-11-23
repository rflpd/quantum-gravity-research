# Frozen native rotational covariance check

One current Boost1.55 fixed-pulse zero evaluation, residual bytes must match
the frozen nuisance zero. After evaluation only, test four rotations about
the current sky direction: native oman scale times -1,+1,-0.5,+0.5.
No observation fit, parameter sweep or modified baseline dynamics.

Use Rodrigues rotation independently of the orbital constructor's rot2D.
Compare initial states from copied parameters with changed oman against the
rotated baseline x0. Compare RHS(Rx) with R RHS(x) at17 fixed uniformly spaced
stored trajectory indices including endpoints. Record every18component pair.
Require relative Euclidean difference <=1e-12 separately in each9component
position/velocity (or velocity/acceleration) block. Zero-norm blocks fail.
Require finite values,18component states,integrator3,no extra bodies.
No inference about adaptive integration covariance from RHS covariance alone.

Compile/link60s each,one evaluation180s,native threads1,100GiB free reserve,
128MiB output ceiling. Preserve failure and all source/output hashes.

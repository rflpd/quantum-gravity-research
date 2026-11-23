# Prepared linear energy and the omitted collar

For a fixed self-adjoint vacuum-subtracted Hamiltonian H with H|0>=0,
a normalized prepared family differentiable in the Hamiltonian form
norm has d< H >/d lambda at zero equal to zero. A Hilbert-norm expansion
alone does not justify manipulating an unbounded H. This is linear
energy, not the previously frozen quadratic energy or entropy.

On the Lorentzian Poincare slice the Killing energy is integral Btt/z
over dz dx. The same-cap bilinear uses no complex conjugation. For
D=x^2+z^2+a^2 and K=z^(3/2)/(sqrt(2*pi)*D^(3/2)), a>0,

    Btt/z = 3/(8*pi*D^3) - 9*a^2*z^2/(2*pi*D^5).
    integral dx Btt/z = derivative_z F,
    F = 9*z*(4*a^2-z^2)/(256*(z^2+a^2)^(7/2)).

F vanishes at both endpoints. The full energy is zero; the part z>=w
is -F(w), and the omitted collar is F(w). The actual reflected ZERO-HEAT
source has excised energy -2*sqrt(2)*sum(ket_weight * [-F(w)]).
At w=.08,.04,.02 these are respectively .0009277087690736356,
.0004946594550051782 and .0002514374441495095; the collars are opposite.
Source64 versus source96 relative differences are below 4.64e-13.

The explicit collar calculation does not establish integrated finite-heat
convergence or a gravitational charge. Finite-cap linear stationarity is
a separate state argument with the action, Hamiltonian, domain and
normal ordering fixed consistently. A nonzero excised energy is not a
state failure. No general uniqueness or novelty claim follows.

## Reproduction and review

`scripts/holographic_bulk_prepared_energy.py --verify` passes full replay
and four input hashes. All four gates and three focused tests pass.
Report: `data/derived/holographic-bulk-prepared-energy-v1/report.json`.
SHA256: `140c6d2bd7a95156ecab07fc5f738c5165ee65c9fdece0863c66de781e6d6e30`.

Euler (01a13620-3f55-78a2-b215-4b0d76f44940) independently checked
the density, primitive, source sign, tests and replay. Its domain and
finite-heat caveats are incorporated above. Internal AI review only;
reviewer completed and closed. The elementary stationarity identity is
not a new physics result. Next compare the metric constraint charge,
then the independently prepared full Cauchy data.

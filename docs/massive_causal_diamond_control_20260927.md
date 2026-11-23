# Massive Radial Causal Propagator

## Result

Implemented a short-time characteristic calculation of the massive scalar
radial retarded Green function. Constant-potential analytic controls and
Schwarzschild ell=1,2,3 grid/reciprocity controls pass after refinement.
Four focused unit tests pass. This is classical propagation needed by the
state-difference formula, not a gravitational response or discovery.

The initial 64/128/256 run FAILED the declared 2e-6 analytic tolerance:
the mass=1, t=3, zero-separation control had error 3.509e-6. That report
is preserved as `data/derived/massive-causal-diamond-v1/initial_256_failed.json`.
Refining to 128/256/512, without relaxing the tolerance, passed. No failed
result was relabeled or removed.

## Equation, Domain And Normalization

Let x=rstar and y the source tortoise coordinate. Solve

```
(partial_t^2-partial_x^2+V_l(x))*Gret = delta(t)*delta(x-y)
V_l = (1-2/r)*(m^2+l*(l+1)/r^2+2/r^3)
u=t-(x-y), v=t+(x-y)
Gret = theta(u)*theta(v)*H(u,v)
4*H_uv + V_l*H = 0
H(0,v)=H(u,0)=1/2.
```

The delta coefficient is 4*(1/2)*(1/2)=1, where the last factor is the
Jacobian in delta(u)delta(v)=delta(t)delta(x-y)/2. Constant boundary data
remove separate delta terms along the open characteristics. This fixes
the source normalization analytically; it is not inferred from mesh data.
The code returns the interior limiting value at the light-cone boundary.
Pointwise values at the jump do not define its distributional derivatives.

With [psi(t,x),psi(0,y)]=i*E(t,x;y), the canonical relation implies
partial_t E(0,x;y)=-delta(x-y), so E=-Gret at positive t. No extra
frequency measure or KG-mode factor belongs in this radial propagator.
Four-dimensional reconstruction still requires the 1/(r*r') and angular
factors. Radial modes are not themselves gravitational perturbations.

For the selected r=4, r'=3, t=3, the characteristic rectangle spans
x approximately 1.30685 to 4.30685. There is no artificial outer/horizon
boundary in this domain-of-dependence solve. Potential data only inside
that rectangle can affect its endpoint.

## Discretization And Exact Control

Integrating the mixed-derivative equation over a cell gives the update

```
H_NE = H_NW + H_SE - H_SW
       - du*dv*V_mid*(H_NW+H_SE)/8.
```

Midpoint potential and the adjacent-corner average give second-order global
accuracy here. For constant V=mu^2, the exact interior solution is
H=J0(mu*sqrt(u*v))/2. It follows directly by expanding
H=(1/2)*sum_n [(-mu^2*u*v/4)^n/(n!)^2], which satisfies both the mixed
equation and characteristic data. The implementation uses SciPy's Bessel
function for the independent analytic comparison.

Nine controls cover mu=0,.4,1 and (t,separation)=(3,0),(3,2.4),(1,.9).
The massless constant value is reproduced exactly. Initial tests also
check the tortoise inverse, causal exterior zero and invalid grid rejection.
Support is imposed by the characteristic construction, not established as
a general theorem by those two numerical support fixtures.

## Black-Hole Values

For mM=.4, r/M=4, r'/M=3, t/M=3, the finest radial Gret values are

| ell | Gret | 256-to-512 change |
| --- | --- | --- |
| 1 | 0.437223225590 | 2.909e-8 |
| 2 | 0.384916406704 | 9.227e-8 |
| 3 | 0.312147201969 | 2.365e-7 |

Refinement ratios are about four. Swapping the spatial endpoints agrees
within 6.434e-14, below the 1e-10 tolerance. These are interior values of
the causal radial propagator, with no partner-frequency cutoff. They are
not errors on a stress observable; differentiated kernels still need tests.
Grid differences are not certified error bounds.

## Next Gate

Derive and verify the time derivatives needed by the state-difference
stress contraction, preserving the light-cone step and its distributions.
At the selected endpoints t=3 is strictly beyond the radial light cone,
so interior derivatives can first be checked against differentiated Bessel
controls. Require joint derivative-step/grid refinement; do not differentiate
an insufficiently resolved table and interpret cancellation noise as signal.
Only then combine E and the retained deltaS, including the newly required
ell=3 unoccupied partner. Contacts and any full metric response remain open.

## Reproduction

```
python3 scripts/massive_causal_diamond_control.py
python3 -m unittest discover -s tests -p test_massive_causal_diamond_control.py -v
```

Final report: `data/derived/massive-causal-diamond-v1/report.json`.
The source potential receipt, script hash, initial failure, analytic errors
and all grid values are retained. No package installation, observational
data, new QNM solve or full-suite claim.

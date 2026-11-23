# Frozen Extended-Sphere Kernel Check

Normalize the uniform sphere to unit mass and define a=d/R,b=sigma/R.
The kernel is Fbar=K(a,b)/R. For a>0, analytically integrate polar angle:

    K(a,b)=3/(2a) integral_0^1 u[A(a+u)-A(|a-u|)]du,
    A(s)=s erf(s/(2b))+2b/sqrt(pi) exp(-s^2/(4b^2)).

At a=0 use K=3 integral_0^1 u erf(u/(2b))du. Independent check integrates
3/2 integral_0^1 u^2 du integral_-1^1 dv erf(s/(2b))/s,
s=sqrt(a^2+u^2-2auv), via tensor Gauss-Legendre at64 and128 nodes per axis.
Use continuous value1/(sqrt(pi)b) at s=0. Relative tolerance1e-8.
Freeze fixtures(a,b)=(0,.2),(.5,.2),(1.5,.2),(2,.05),(1.5,2).
Check smallb exterior1/a and interior(3-a^2)/2; do not claim uniform convergence
over all b or use formula outside tested regimes without checking precision.

Application is one DIAGNOSTIC sigma=.001m, not a physical estimate or permitted
parameter claim. Use masses20g,40g and radii6.3mm,7.9mm (rounded proposal inputs),
d1=.0593m,d2=sqrt(2)d1, arms10cm, ramps1.67s, hold4s. Radius rounding means
the two nominal densities need not be exactly equal. Integrate full phase using
extended-source kernels; compare independent angular/radial quadrature and
the unsmoothed baseline, plus point-source Gaussian shortcut. No parameter grid,
data fit, experimental bound, or assumption that this sigma is allowed.

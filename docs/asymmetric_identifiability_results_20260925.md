# Hold-Time Identifiability Boundary

## Conditional Structural Result

At the fixed audited3mm geometry, with fixed arm separation and ramp duration,
the phase is affine in hold time H:

    ordinary(H,z,b) = H Q(z) + R(z) + b.

Here z is a midpoint-position offset and b a common unknown readout-phase
offset. For a diagnostic fractional phase modification a, the target is
(1+a)[H Q(0)+R(0)]. All three local sensitivity columns lie in span{H,1}.
Since Qprime is nonzero, the two nuisance columns span that space already.
More hold times, smaller statistical errors or more repeats at those same
settings cannot identify a when both nuisances are unrestricted. This is
elementary structural identifiability, not a new gravity theorem or a general
criticism of the proposal, which permits additional preparations/settings.

## Finite Counterexamples

Two predetermined synthetic modifications are exactly reproduced by ordinary
model parameters, rather than just to linear order:

| Fractional modification | Midpoint offset | Common readout offset |
|---|---:|---:|
|-.01|+41.5391 micrometres|+.168714 milliradians|
|+.01|-41.2278 micrometres|-.165492 milliradians|

Maximum numerical phase disagreement across holds0,2,4,8s is4.45e-16rad.
Solving Q(z)=(1+a)Q0 and setting b=(1+a)R0-R(z) proves equality for every
hold time within the same static geometry/ramp model, not only four samples.
Tests at additional holds.3,7.1,12s pass. The roots lie far inside the frozen
[-1,1]mm bracket. This says nothing about whether such offsets are physically
allowed by an actual instrument's independent calibration.

Nominal Q=.15167478646820354rad/s, R=.06772040429942006rad.
Qprime=-36.65146857528367rad/(s*m), Rprime=-20.40219405102376rad/m.
With position expressed in millimetres, three-column Jacobian singular values
are2.40510,.767663,1.05e-16: rank2. Projected target norm6.10e-16.
These are algebraic diagnostics, not noise-weighted Fisher information.

## What Would Change The Conclusion

If b is independently calibrated and other parameters really are known, the
two remaining sensitivity columns are independent: Q0 Rprime-R0 Qprime=
-.6124461560861816, not zero. Identifiability is then possible in principle,
but sensitivity and realistic systematics require measured covariance. Position
calibration offers another route; a claim of exactly known position is not a
substitute for that measurement. Independently changing spatial configuration
can add information, but only after checking nuisance sharing across settings.
Giving every setting a free phase offset can erase that gain.

The rescaling a is an illustrative diagnostic, not a derived quantum-gravity
theory. This calculation neither fits data nor establishes an anomalous phase.
Atomic/source-mass calibration, drift, three-dimensional fields, preparation,
and other readout effects were not included in this restricted model.

## Verification And Next Gate

Seven focused asymmetric-phase tests pass, including all four earlier tests.
Complex-step versus central derivatives agree within1.3e-10relative here.
Prior artifact source hashes, current code, protocol and tests verified before
and after execution. Outputs: data/derived/asymmetric-identifiability-v1/.
No network acquisition, empirical fit, external review or active process.

Close the hold-time-only route for this phase-rescaling test with these two
free nuisances. Do not increase sampling to overcome exact nonidentifiability.
Next bounded design check: a single predeclared second arm separation, with
physically shared versus setting-specific midpoint/readout nuisances. Evaluate
rank and nuisance projection before any sensitivity forecast. Explicitly retain
the new-control calibration requirements; no pretend experimental dataset or
automatic geometry optimization. Broader goal remains unresolved.

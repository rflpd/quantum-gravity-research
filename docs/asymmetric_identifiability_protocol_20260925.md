# Fixed Hold-Time Identifiability Check

Use the audited3mm geometry, same arms, same1.67s ramps, and hold times0,2,4,8s.
This is a structural calculation with synthetic targets, not experimental data.
Define Q(z) as the hold rate at distances(d1+z,d2-z) and R(z) as the two-ramp
phase. The ordinary phase is H Q(z)+R(z)+b with unknown constant readout phase b.
Test an illustrative fractional rescaling a of the nominal phase:
target(H)=(1+a)[H Q(0)+R(0)]. This is a diagnostic alternative, not a complete
physical theory or a new proposed gravitational law.

At nominal parameters the Jacobian columns for(a,z,b) are
H Q0+R0, H Qprime+Rprime, 1. All columns lie in span{H,1}, so rank<=2 for
ANY number of hold times. With Qprime nonzero, the two nuisance columns alone
span this space: no local information about a remains after nuisance projection.
If b is independently known, two hold times can separate a and z locally only
if Q0 Rprime-R0 Qprime !=0. This is not sufficient when further nuisances exist.

Finite test: freeze a=-.01,+.01; solve Q(z)=(1+a)Q0 in z in[-.001,.001]m,
then set b=(1+a)R0-R(z). Verify all four hold times to1e-10rad. Independent
test times.3,7.1,12s check no dependence on fitted sample count. No optimization
over geometry, measurement error, or discovery significance. Compute singular
values after scaling z to millimetres, identify rank with1e-10relative threshold.
Complex-step derivatives checked by central differences. Preserve input hashes.

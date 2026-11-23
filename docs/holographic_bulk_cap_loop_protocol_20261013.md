# Actual cap-source internal momentum integration

Integrate C2_LL,C0_LL,C0_LT,C0_TT with d^2u/(2*pi)^2 at
P=(1,.7), ell=.16, wall=.08. Use the actual two-cap weight, with a
stable right-half-plane erfcx plateau and finite transition quadrature.
Split radial intervals at p/2,p,2p,4,8,16,32,64,128,192; angular
trapezoid midpoint rule. Coarse radial16/angular48/source24x48;
fine radial24/angular64/source24x48; source refinement32x64.
Transition order96, with independent order128 spot checks up to high
momentum. Independent configurations may run in three local processes.

Require coefficient-norm quadrature and source refinement <1e-4;
imaginary norm <1e-10 relative; stable weight agreement at old moderate
momenta <1e-10 relative and high-momentum transition agreement <1e-10
on total source mass. Retain failures without relaxing thresholds.

Use |W|<=M=integral_caps|J| and Q>=2rho to bound the cutoff tail
analytically for rho>=192>=p. Report estimates using quadrature M,
not certified interval bounds. Require tail estimate <1e-6 of the
coefficient norm. Report whether shear exceeds ten times summed
quadrature/source differences plus the conservative C0 tail estimate;
do not claim resolved shear if it does not.

This is internal loop integration at one external P, not external
inversion, p=0 control, global gauge selection or the physical entropy.

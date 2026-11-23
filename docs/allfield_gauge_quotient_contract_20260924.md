# Exact local gauge quotient contract

Reduce existing52 stored slots to33 local-action coordinates, without
modifying any frozen evaluator. Let lambda derivatives through order3=-s;
choose lambda_(nt+1,nr)=p0_(nt,nr) for nt+nr=3 and lambda_(0,4)=p1_(0,3).
The transformed s,p0 third-order and p1_(0,3) vanish. The remaining EM slots
are p0+s_t and p1+s_r through order2, plus
p1_(nt,nr)-p0_(nt-1,nr+1) for nt+nr=3,nt>=1 (15 total).
Retain18 metric slots through order2; four G third-order slots do not enter
the local primitive, but must not be discarded from subsequent derivatives
without applying the original jet/chain rules.

Exact integer checks on all52 basis directions must establish the explicit
gauge decomposition and on33 lifted directions the right-inverse identity.
All15 gauge scalar basis directions must map tozero. Persist the33x52 matrix.
Compare the two existing six-field fixtures with their canonical lifts:
relative F,D,H,R and kernel changes<1e-35 with reference floors1e-40.
Reuse previously saved full kernel values, preserving storage precision.
Two workers,55digits,t=.7,u12,1MiB derived budget,100GiB disk reserve.
No new fixture grid, downloads or dependency edits; retain failures/hashes.

This is a local finite-jet quotient. The33 coordinates are NOT independent
global fields, physical degrees of freedom or a constraint-reduced evolution
system. For a local density L(x)=l(Qx), the full Hessian is Q^T l'' Q because
Q is constant. Later spacetime derivatives require all compatibility/chain
rules. Diffeomorphism reduction, boundary/current, background, integration,
continuation, EFT and physical-observable requirements remain open.

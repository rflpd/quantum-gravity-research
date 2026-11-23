# Transition-quadrature supplement

The frozen main report holds CapWeight transition order96 fixed. Check
its fine source24/radial24/angular64/cutoff192 row with order128, without
changing the frozen code. A temporary local module patch supplies the
refined weight and restores it after the call. Verify all seven anchor
input hashes. Require combined-vector relative difference <1e-5 and
imaginary relative norm <1e-10. Record componentwise changes too; this
is not a certified tail or small-component accuracy guarantee.

# Independent integrated-action current contract

At the existing curved x=.4,scale1 profile, integrate the scalar-action
Hessian boundary current, not the covariant potential implementation. Use
the local interchange argument only in its stated Euclidean domain.

Retain C_ij=partial_g00^(i) partial_Ay^(j) L for i=0..2,j=1..3. The raw action
is linear in R,H and quadratic in D. Therefore C13=C22=C23=0 identically:
A''' appears only in H with coefficients depending on g,F, not g' or g'';
g'' appears only multiplying functions of g,F, not A'' or A'''. Their spatial
derivatives also vanish. The prior19-row receipt checked these zeros at t=.7.
Before integration, reconstruct its canonical current using only the11
nonzero coefficient derivatives and require agreement<1e-40.

50digits,u order12,t panels[0,.1,1,5,20,60], orders6 and10;60..90 tail order8.
Eleven coefficient derivatives per node,968 independent tasks,32 workers,
one native thread each.2MiB derived budget,100GiB free-space reserve. Persist
each finished coefficient and freeze source/input hashes. Refuse overwrite.
No downloads, installs or deletion; preserve failures without retuning.

Require t-order change and agreement with the existing integrated covariant
current<1e-5, normalized by max(1,|fine canonical integral|,|covariant integral|).
Tail<1e-16, imaginary<1e-30. Dropping C03 and its spatial derivatives must
change the integrated current>1e-7. u order12 is fixed here; preceding
covariant integration varied u12/20, but does not independently bound the
canonical coefficient quadrature errors. State this limitation explicitly.
This is restricted implementation validation, NOT physical flux or discovery.

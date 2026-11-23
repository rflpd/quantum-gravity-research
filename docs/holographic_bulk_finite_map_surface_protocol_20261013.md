# Actual-surface total finite gauge map

Use the fixed source, G=1, R=tan(pi/8), C=3/sqrt2. The previous batch
excluded a direct local divergent-collar time-zero insertion conditionally.
Now retain the TOTAL finite map gamma=eta+(C/2)grad F+xi_b, with the
xi_b cutoff identically1 near the whole RT semicircle (it may switch off
smoothly above z=2R). This is not a proof of global gauge admissibility.

On the source-free preparation slice define
I=integral0^z F(t)/t dt, D=integral0^z(z^2-t^2)F(t)/t dt.
Then gamma^z=Cz*(zF_z-I)/2, gamma^x=C*(D_x+2z^2 F_x)/4.
Use these lower integrals to avoid subtracting nonlocal boundary values.
Independently construct h_comp-h_part from the metric tensors, where
q_comp,xx=C(F+I)+C D_xx/2 and q_comp,z*=0, q=z^2 h.

RT: z=R sechY,x=R tanhY. Gamma_parallel=gamma^x/R-x gamma^z/(Rz),
gamma_N=gamma^z/R+x gamma^x/(Rz). Check
half*(h_comp-h_part)(u,u)=d_Y gamma_parallel by finite differences.
Integrated first area variation is endpoint gamma_parallel difference;
it must tend to zero while gamma_N and its matter shape pairing need not.

The previously verified leading matter shape density in outward unit
normal convention is s_N=C F_p/4=prepared.endpoint_shift(Y)/2.
Report integral s_N gamma_N as a geometric shape pairing only. Do not
call it the full transformed entropy, the QES displacement itself, or
the selected modular-Witten surface contribution.

Freeze derivative samples Y=-2,-.7,0,.7,2, steps1e-4,5e-5;
absolute finest error<1e-9. Integrated ranges L=2,4,6,8, order96,
radial order24, source64x128; order64 and radial40/source96x192 checks
at L=8. Area-versus-endpoint absolute error<1e-10; integrated area
decreases in magnitude across L; finest<1e-8. Shape pairing nonzero
>1e-12; L6-to8 and all refinements relative<1e-6.
Require a nonzero normal sample >1e-8. Preserve any failed gates.

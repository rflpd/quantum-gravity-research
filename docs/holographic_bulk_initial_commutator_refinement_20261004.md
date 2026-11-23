# Initial Commutator Numerical Repair

October 4, 2026. The original report is retained as a failed calculation.
At r=2 the uniform angular512 rule gives spurious nonzero angular-gradient
averages and a relative error1.005; angular256-to512 change is1.527.
Shell512-to1024 changes also exceed1e-5. Prearrival spectral tensors have
absolute residuals of order1e-6. All original inputs and thresholds remain
unchanged. The new version repairs quadrature and numerical precision,
not normalization, source, physics or tolerances.

## Repaired Rules

For each fixed plane source b, split the full initial angular circle at
the exact light-cone crossings R(phi,b)=s for s=.7,.8,.9,1,1.1,1.2,1.3.
The equation is

    (1+b^2-s^2)sqrt(1+r^2)
       +r[(b^2-s^2-1)cos(phi)-2b sin(phi)]=0.

Retain both roots when present. Split b at root-coalescence locations
b=sqrt(s^2+2rs-1) in the actual source interval. On each angular panel
use64-point Gauss integration, refined from48; on each b panel use128
points, refined from96. Reuse the original analytic advanced kernel for
one source b at a time and integrate its complete covariant jet. This is
a reordered finite integral with compact smooth data, not a new probe.

Compute the global-time source density in extended precision and use
scipy's extended-precision FFT, then round its coefficients to ordinary
complex128 for the existing modal arithmetic. This removes avoidable
high-frequency source roundoff amplified by tensor derivatives. Keep
the original32768/65536 time and256/512 source refinements. Record shell
cutoffs256,512,1024,2048, qualifying1024-to2048 at the unchanged1e-5
threshold. Prearrival tensors still require absolute error below1e-8.
Lapse integral orders1025/1281 integrate the2048-degree shell polynomials.

## Additional Analytic Control

The actual probe has global times in (Tmin,Tmax) inside (0,pi). For
r<cot(Tmax), the local scalar causal field and its jet vanish. The
areal lapse samples a larger spatial region and is to be evaluated,
not set to zero. The proposed independent center identity is

    I_k(0)=3 W_k/[E(E^2-4)], E=3+2k, W_k=(k+1)(k+2)/2,
    I_tt(0)=9pi Re B_2/16, I_ttt(0)=9pi Im B_2/8.

It follows from a Jacobi moment and the Abel/distributional sum of odd
sines, with the source supported away from endpoints. Require agreement
of the computed interior lapse value and time derivative with this
direct-plane B_2 control below1e-5. Independent review must challenge the
formula and its interpretation: a spatially uniform interior lapse can
be locally pure gauge even when nonzero, and is not superluminal physical
curvature. No charge at a finite QES is thereby removed.

## Prearrival Refinement Qualification

Before freezing a v2 report, a direct prototype at r=.2 showed that the
2048-shell tensor was below3.0e-10 but changing b256 to512 still changed
it by roughly3.4e-6. This is invisible in a relative-error gate designed
only for nonzero responses. Strengthen rather than relax the qualification:
use b512/768, time32768/65536, cutoffs512/1024/2048/3072 and lapse
orders1537/1793. Require absolute shell2048-to3072, source and time
changes below1e-8 at the prearrival points. Keep the earlier r=2 angular
prototype result (relative3.35e-9) as diagnostic only; the final report
recomputes all radii with these stronger rules. No v2 report existed
before this change. The failed v1 remains frozen and replayable.

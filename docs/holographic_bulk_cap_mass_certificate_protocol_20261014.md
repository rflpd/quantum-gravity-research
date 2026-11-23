# Source Mass Enclosure and Combined Tail Feasibility

Analytically integrate the actual source measure's angular variable:

    Mket=integral_0^2 A(s)B(s)ds,
    r=exp(-s-.5),
    A=8r^3(1+4r^2+r^4)/(1-r^2)^5 * exp(-s),
    B=exp(-1/s-1/(2-s)).

A is positive decreasing. B vanishes at endpoints and increases up to
s=1 then decreases. On each cell[a,b], bound the integral between
(b-a)A(b)min(Ba,Bb) and(b-a)A(a)max(Ba,Bb,B1 when contained).
Evaluate with mpmath.iv at30 decimal digits; export floating bounds
outward by nextafter. Use1024,4096,8192 cells; require nested enclosures
and final relative width<0.01. M_both=2Mket; no extra angular2*pi.

Combine the reduced Q^-3 kernel envelope with source high-frequency
norm min(N,||h'||/Q). Multiply the reduced tail bound by
min(1,(16/GAP+1/(sqrt(2)*ell))/Q), using the certified mass upper bound.
Evaluate all constants and positive bound expressions with interval
arithmetic. Test Q48,96,192,384,768,1024,1536,3072 against a fixed
absolute tail tolerance3e-8. Passing at a future Q is a feasibility
statement only, not a certificate for the existing Q48 response.
Preserve current-Q failure. Quadrature and source-window errors remain
separate from this momentum-tail certificate.

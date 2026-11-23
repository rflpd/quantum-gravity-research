#!/usr/bin/env python3
"""Finite-state, Fourier and moving-cut controls for the replica mean row."""
import hashlib,json
from pathlib import Path
import mpmath as m
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-modular-window-chart-20261028/checks-v1.json'
m.mp.dps=45
n=s.symbols('n',positive=True);t,th,nu=s.symbols('t theta nu',real=True)
W=1/(4*n*s.sinh((t+s.I*th)/(2*n))**2)
zero=lambda x:s.simplify(x)==0
gates={
 'window_normalized_time_exact':zero(n*W.subs(t,n*t)-1/(4*s.sinh((t+s.I*th/n)/2)**2)),
 'window_first_derivative':zero(s.diff(W,n).subs(n,1)-W.subs(n,1)*(-1+(t+s.I*th)*s.coth((t+s.I*th)/2))),
 'positive_cosh_kernel_at_half_period':zero(W.subs(th,s.pi*n)+1/(4*n*s.cosh(t/(2*n))**2)),
}
errors=[];matrix_errors=[];mass_errors=[]
for nn,tt,ff in [('0.94','0.8','-1.1'),('1','2.2','0'),('1.06','4.8','0.9')]:
    nn,tt,ff=map(m.mpf,(nn,tt,ff));beta=2*m.pi*nn
    ww=lambda x:1/(4*nn*m.sinh((x+1j*tt)/(2*nn))**2)
    measured=m.quad(lambda x:ww(x)*m.exp(1j*ff*x),[-m.inf,-8,0,8,m.inf])
    expected=-beta*ff*m.exp(tt*ff)/m.expm1(beta*ff) if ff else -m.mpf(1)
    errors.append(abs(measured-expected))
    mass_errors.append(abs(m.quad(ww,[-m.inf,-8,0,8,m.inf])+1))
    # Direct divided difference in the normalized two-level Gibbs state.
    energies=[m.mpf('0.2'),m.mpf('1.4')]
    probs=[m.exp(-beta*v) for v in energies];norm=sum(probs);probs=[p/norm for p in probs]
    for i in range(2):
        for j in range(2):
            gap=energies[i]-energies[j]
            divided=(m.log(probs[i])-m.log(probs[j]))/(probs[i]-probs[j]) if i!=j else 1/probs[i]
            direct=divided*probs[i]*m.exp(tt*gap)
            spectral=beta*gap*m.exp(tt*gap)/m.expm1(beta*gap) if gap else 1
            matrix_errors.append(abs(direct-spectral))
gates['Fourier_multiplier_three_periods']=max(errors)<m.mpf('1e-32')
gates['kernel_mass_minus_one']=max(mass_errors)<m.mpf('1e-32')
gates['finite_Gibbs_divided_difference']=max(matrix_errors)<m.mpf('1e-32')
# Actual cap time-margin exponent, including the radial Sobolev dual.
sigma,c=s.symbols('sigma c',positive=True);p=6/(3+2*sigma)
exponent=(s.Rational(5,2)-c)*p-3
gates['cap_time_threshold_exact']=zero(exponent-6*(1-sigma-c)/(3+2*sigma))
gates['old_N_EP_does_not_cover_polynomial_time']=s.integrate(1/t**2,(t,1,s.oo))==1 and s.integrate(1/t,(t,1,s.oo))==s.oo
gates['cap_margin_adverse_control']=exponent.subs({sigma:s.Rational(1,5),c:s.Rational(9,10)})<0 and exponent.subs({sigma:s.Rational(1,5),c:s.Rational(3,4)})>0
# The common target Mobius normalization must move both radius and cut.
a=m.tan(m.pi/8)
def chart(radius,rho,u,theta):
    aa=m.sqrt(rho*rho-1);den=rho*m.cosh(u)+aa*m.cos(theta)
    return (radius/den,radius*rho*m.sinh(u)/den,radius*aa*m.sin(theta)/den)
def rotate(point,delta):
    z,x,y=point;cc=m.cos(delta/2);ss=m.sin(delta/2)
    den=a*a*cc*cc-2*a*cc*ss*y+ss*ss*(z*z+x*x+y*y)
    return (a*a*z/den,a*a*x/den,(a*a*m.cos(delta)*y+a*m.sin(delta)*(a*a-z*z-x*x-y*y)/2)/den)
rot_errors=[];boundary_errors=[]
for nn in [m.mpf('.96'),m.mpf('1.04')]:
    delta=m.pi*(1-1/nn)
    for theta in [m.mpf('.9'),m.mpf('4.5')]:
        point=chart(a,m.mpf('1.8'),m.mpf('.3'),theta)
        lhs=rotate(point,delta);rhs=chart(a,m.mpf('1.8'),m.mpf('.3'),theta+delta)
        rot_errors.extend(abs(v-w) for v,w in zip(lhs,rhs))
        scaled=tuple(v/nn for v in lhs);target=chart(a/nn,m.mpf('1.8'),m.mpf('.3'),theta+delta)
        rot_errors.extend(abs(v-w) for v,w in zip(scaled,target))
        w=m.mpf('.3')+1j*theta
        old=a*m.tanh(w/(2*nn));normalized=a/nn*m.coth((w-1j*m.pi)/(2*nn))
        c0=m.cos(delta/2);s0=m.sin(delta/2)
        composed=a*(old*c0+1j*a*s0)/(a*c0+1j*old*s0)/nn
        boundary_errors.append(abs(normalized-composed))
gates['bulk_rotation_dilation_chart']=max(rot_errors)<m.mpf('1e-32')
gates['common_boundary_normalization']=max(boundary_errors)<m.mpf('1e-32')
gates['transported_cut_shift_nonzero']=abs(m.pi*(1-1/m.mpf('1.04')))>m.mpf('.01')
paths=['scripts/holographic_bulk_modular_window_chart_checks.py','docs/holographic_bulk_modular_density_transport_argument_20261028.md']
report={'all_pass':all(gates.values()),'gates':{k:bool(v) for k,v in gates.items()},
 'maximum_numeric_errors':{'fourier':str(max(errors)),'kernel_mass':str(max(mass_errors)),'finite_matrix':str(max(matrix_errors)),'bulk_chart':str(max(rot_errors)),'boundary_map':str(max(boundary_errors))},
 'numeric_precision_decimal_digits':m.mp.dps,'numeric_gate':'1e-32',
 'input_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
 'scope':'Exact scaling/derivative identities and high-precision finite-state/Fourier/bulk-isometry controls, plus the stronger cap time exponent and adverse old-norm example. Does not establish global compactified optical density transport or a physical cut.',
 'full_goal_complete':False,'new_physics_claim':False}
print(json.dumps(report,indent=2))
if not report['all_pass']:raise SystemExit(1)
OUT.parent.mkdir(parents=True,exist_ok=True)
if OUT.exists():
    if json.loads(OUT.read_text())!=report:raise SystemExit('Refusing changed evidence overwrite')
else:OUT.write_text(json.dumps(report,indent=2)+'\n')

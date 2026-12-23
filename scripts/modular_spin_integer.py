"""Standalone checker for the candidate exclusion with integer interval covers.

No search modules imported. Reconstruct by recurrence, bound coefficients
downward, and check Taylor inequalities on subintervals via exact integers.
"""
from pathlib import Path
import json
import hashlib
import sys
from flint import arb, arb_poly, ctx, fmpz, fmpz_poly

ROOT=Path(__file__).resolve().parents[1]/'data/derived/spin-pilot'
UNIT=256
BASE=21*UNIT//4
SCALE=fmpz(10)**810


def series(alpha,coeffs,x):
    prev=1+x*0
    curr=1+alpha-x
    acc=0*x
    for k in range(1,2*len(coeffs)):
        if k%2:
            acc+=curr*coeffs[k//2]
        prev,curr=curr,((2*k+1+alpha-x)*curr-(k+alpha)*prev)*(arb(1)/(k+1))
    return acc


def lower_poly(poly):
    values=[(val*SCALE).lower().floor().unique_fmpz() for val in poly.coeffs()]
    if None in values:
        raise ArithmeticError('integer rounding')
    return fmpz_poly(values)


def positive(poly,left,right):
    # In y=256*Delta-1344, the endpoints and midpoints are integers.
    todo=[(left,right)]
    leaves=0
    while todo:
        l,r=todo.pop()
        m=(l+r)//2
        centered=poly(fmpz_poly([m,1]))
        radius=r-m
        coeffs=centered.coeffs()
        variation=fmpz(0)
        for c in reversed(coeffs[1:]):
            variation=(variation+abs(c))*radius
        if centered[0]>variation:
            leaves+=1
        elif r-l<=1 or centered[0]<=0:
            raise ArithmeticError(('failed enclosure',l,r,float((m+BASE)/UNIT)))
        else:
            todo.extend([(l,m),(m,r)])
    return leaves


def run(name):
    ctx.dps=1100
    data=(ROOT/(name+'.json')).read_bytes()
    coeffs=list(map(arb,json.loads(data)['coeff']))
    if len(coeffs)!=119:
        raise ValueError('order')
    def parts(t):
        x=4*arb.pi()*t
        a=series(0,coeffs[:80],x)
        b=series(4,coeffs[80:],x)
        return a-t*t*b,2*b
    v=arb(0)
    for left in (0,1):
        for right in (0,1):
            delta=left+right
            a,b=parts(arb(delta)-arb(21)/4)
            v+=(-1)**delta*(-2*delta*arb.pi()).exp()*(a+b*(left-right)**2)
    if not v>arb('0.00084'):
        raise ArithmeticError(('vacuum',v.str(12)))
    # Pointwise lower polynomials because y>=0, J^2>=0.
    a,b=parts(arb_poly([0,arb(1)/UNIT]))
    f,g=lower_poly(a),lower_poly(b)
    if f.degree()!=159 or g.degree()!=77:
        raise ArithmeticError('degree')
    end=128
    y=lambda n:n*UNIT-BASE
    count=0
    for j in range(8,end):
        count+=positive(f,y(j),y(j+1))
        pol=f+g*j*j
        if j==8:
            pol+=175*SCALE
        count+=positive(pol,y(j),y(j+1))
    # Beyond 128 allow continuous spins all the way to |J| = Delta.
    for tail in (f,f*UNIT**2+g*fmpz_poly([BASE,1])**2):
        shifted=tail(fmpz_poly([y(end),1]))
        if shifted.degree()!=159 or not all(c>0 for c in shifted.coeffs()):
            raise ArithmeticError('infinite tail')
    # Separate conservative check of the stronger continuous-spin claim.
    # These are identical coefficients, with a different proof of the bound.
    cap=f*UNIT**2+g*fmpz_poly([BASE,1])**2
    continuous=positive(cap+37*SCALE*UNIT**2,y(8),y(9))
    for j in range(9,end):
        continuous+=positive(cap,y(j),y(j+1))
    if not (v/37>arb('0.0000227') and arb('0.0000227')*(16*arb.pi()).exp()>153*10**15):
        raise ArithmeticError('continuous spin bound')
    if not arb('0.00084')/175*(16*arb.pi()).exp()>32*10**15:
        raise ArithmeticError('count conversion')
    return dict(sha256=hashlib.sha256(data).hexdigest(),pieces=count,tail=end,
                continuous_cap_pieces=continuous,continuous_B=37,
                continuous_strict_lower_W='0.0000227',continuous_strict_lower_count=str(153*10**15),
                vacuum=v.str(15),B=175,strict_lower_W='0.0000048',strict_lower_count=str(32*10**15))


if __name__=='__main__':
    name=sys.argv[1]
    result=run(name)
    print(result)
    (ROOT/(name+'-integer.json')).write_text(json.dumps(result,indent=2)+'\n')

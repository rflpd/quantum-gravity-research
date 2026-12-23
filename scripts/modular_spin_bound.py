"""Strict exclusion checker for thermal and spin quadratics, c=64."""
from flint import arb, arb_poly, ctx
from modular_spin_verify import ROOT, tests
import json
import sys
import hashlib


def polys(p,coeff):
    basis=tests(p)
    if len(coeff)!=len(basis):
        raise ValueError('dimension')
    u=arb_poly([0])
    v=arb_poly([0])
    for (alpha,poly),a in zip(basis,coeff):
        if alpha:
            v+=arb(a)*poly
        else:
            u+=arb(a)*poly
    # Work in shifted variable t.
    t=arb_poly([0,1])
    return u-t*t*v,2*v


def cover(poly,left,right,label):
    # Positive coefficients after v -> left + (right-left)/(1+v).
    degree=poly.degree()
    todo=[(left,right,0)]
    leaves=0
    failures=[]
    while todo:
        a,b,depth=todo.pop()
        local=poly(arb_poly([a,b-a]))
        if local.degree()!=degree:
            raise ArithmeticError('degree')
        transformed=arb_poly(local.coeffs()[::-1])(arb_poly([1,1]))
        if all(transformed[k]>0 for k in range(degree+1)):
            leaves+=1
            continue
        mid=(a+b)/2
        if poly(mid)<0 or depth>=24:
            failures.append((label,float(mid+arb(21)/4),poly(mid).str(6)))
            continue
        todo.extend([(a,mid,depth+1),(mid,b,depth+1)])
    return leaves,failures


def verify(data):
    p=data['P']
    ctx.dps=6*p+80
    f,g=polys(p,data['coeff'])
    a=arb(21)/4
    q=(-2*arb.pi()).exp()
    vacuum=f(-a)-2*q*(f(1-a)+g(1-a))+q*q*f(2-a)
    if not vacuum>0:
        raise ArithmeticError(('vacuum',vacuum.str(10)))
    d=arb_poly([a,1])
    cap=f+g*d*d
    end=128
    while end<=4096:
        if all(all(v>0 for v in poly(arb_poly([end-a,1])).coeffs()) for poly in (f,cap)):
            break
        end*=2
    if end>4096:
        raise ArithmeticError('tail')
    first=9 if data['restricted'] else 8
    pieces,fail=cover(f,8-a,end-a,'scalar')
    for j in range(first,end):
        n,bad=cover(f+j*j*g,j-a,j+1-a,j)
        pieces+=n
        fail+=bad
    result=dict(P=p,digits=ctx.dps,tail_start=end,pieces=pieces,vacuum=vacuum.str(12),
                failures=fail)
    if not fail and data['restricted']:
        # Uniform bound F >= -B over all spins on [8,9) by absolute sums.
        band=(f+64*g)(arb_poly([8-a,1]))
        B=sum(abs(v) for v in band.coeffs())
        if not B>0:
            raise ArithmeticError('invalid scale')
        W=vacuum/B
        result.update(B=B.str(15),W=W.str(15),count=(W*(16*arb.pi()).exp()).str(15))
    return result


if __name__=='__main__':
    name=sys.argv[1]
    buf=(ROOT/(name+'.json')).read_bytes()
    result=verify(json.loads(buf))
    result['sha256']=hashlib.sha256(buf).hexdigest()
    print({k:v for k,v in result.items() if k!='failures'},len(result['failures']),result['failures'][:6])
    (ROOT/(name+'-checked.json')).write_text(json.dumps(result,indent=2)+'\n')

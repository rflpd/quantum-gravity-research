"""Small-order primal continuation, not an optimality certificate."""
import json
import argparse
from pathlib import Path
import mpmath as mp
from modular_bootstrap_primal_p4 import solve


def laguerre_rows(t,P):
    x=4*mp.pi*t
    vals=[mp.mpf(1),1-x]; derivatives=[mp.mpf(0),-4*mp.pi]
    for k in range(1,2*P-1):
        derivatives.append(((2*k+1-x)*derivatives[-1]-4*mp.pi*vals[-1]-k*derivatives[-2])/(k+1))
        vals.append(((2*k+1-x)*vals[-1]-k*vals[-2])/(k+1))
    return vals[1::2],derivatives[1::2]


def chain(c,dps,max_order=8,analytic_jacobian=True):
    with mp.workdps(dps):
        initial=solve(c,dps)
        levels=list(map(mp.mpf,initial['levels_t']))
        a=(mp.mpf(c)-1)/12
        result=[{'P':4,'gap':initial['gap_candidate'],'levels_t':initial['levels_t'],'weights':initial['rescaled_weights']}]
        for P in range(6,max_order+1,2):
            n=P//2
            def basis(t):
                return laguerre_rows(t,P)[0]
            vac=[mp.fsum(w*mp.exp(-2*mp.pi*j)*basis(j-a)[k] for j,w in enumerate((1,-2,1))) for k in range(P)]
            def f(*args):
                columns=[basis(t) for t in args[:n]]
                return tuple((vac[k]+mp.fsum(args[n+i]*columns[i][k] for i in range(n)))/vac[k] for k in range(P))
            def jacobian(*args):
                cols=[laguerre_rows(t,P) for t in args[:n]]
                return mp.matrix([[args[n+i]*cols[i][1][k]/vac[k] for i in range(n)]+[cols[i][0][k]/vac[k] for i in range(n)] for k in range(P)])
            failures=[]
            for spacing in ('0.7','1','1.5','2.5','4'):
                seed=levels+[levels[-1]+mp.mpf(spacing)]
                try:
                    # Matching lower moments exactly reuses the old spectrum
                    # with a zero new weight and a singular position column.
                    oldweights=list(map(mp.mpf,result[-1]['weights']))
                    weights=oldweights+[oldweights[-1]/10]
                    options={'J':jacobian} if analytic_jacobian else {}
                    root=mp.findroot(f,tuple(seed)+tuple(weights),tol=mp.mpf('1e-40'),maxsteps=60,**options)
                    ts=list(root[:n]);ws=list(root[n:])
                    assert all(ts[i]<ts[i+1] for i in range(n-1)) and ts[0]>-a and min(ws)>0
                    residual=max(abs(x) for x in f(*root))
                    assert residual<mp.mpf('1e-35')
                    levels=ts
                    result.append({'P':P,'gap':str(a+ts[0]),'levels_t':[str(x) for x in ts],'weights':[str(x) for x in ws],'residual':str(residual),'seed_spacing':spacing,'failed_seeds':failures})
                    break
                except (ValueError,ZeroDivisionError,AssertionError,TypeError) as e:
                    failures.append({'spacing':spacing,'error_type':type(e).__name__})
            else:
                result.append({'P':P,'status':'failed','failed_seeds':failures});break
        return {'c':c,'dps':dps,'analytic_jacobian':analytic_jacobian,'chain':result}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-order',type=int,default=8)
    args=parser.parse_args()
    if args.max_order<4 or args.max_order%2:parser.error('max-order must be even and at least4')
    rows=[]
    name='continuation.json' if args.max_order==8 else f'continuation-p{args.max_order}.json'
    path=Path(__file__).resolve().parents[1]/'data/derived/modular-bootstrap'/name
    for c in (4,12,64):
        for dps in (60,100):
            row=chain(c,dps,args.max_order);rows.append(row)
            path.write_text(json.dumps({'scope':'Primal candidates; dual checks beyond P4 pending','central_result_reproduced':False,'results':rows},indent=2)+'\n')
            print(json.dumps({'c':c,'dps':dps,'chain':[{'P':r['P'],'gap':r.get('gap'),'status':r.get('status','solved')} for r in row['chain']]}),flush=True)
    with mp.workdps(110):
        for i in range(0,len(rows),2):
            for low,high in zip(rows[i]['chain'],rows[i+1]['chain']):
                if 'gap' in low and 'gap' in high:
                    assert abs(mp.mpf(low['gap'])-mp.mpf(high['gap']))<mp.mpf('1e-30')

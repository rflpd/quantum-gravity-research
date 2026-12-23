"""Reproduce the E41–43 proposals. Only einstein_rotation.py verifies them."""
import json
from math import pi
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import qr, solve_triangular
from scipy.optimize import linprog
from scipy.special import eval_genlaguerre


def propose(case):
    order = 21
    step = 64
    cut = 1 if case == 'interior' else 1/12
    modes = (0,2,4) if case == 'interior' else (0,2,4,6,8)

    def columns(t,j):
        return np.array([t**m*np.cos(m*np.arccos(np.clip(j/t,-1,1))) *
                         eval_genlaguerre(n,2*m,4*pi*t)
                         for m in modes for n in range(1,order-2*m+1,2)]).T

    q = np.exp(-2*pi)
    vac = np.array([1,-2*q,q*q]) @ columns(np.arange(3)-5.25,np.array([0,1,0]))
    grid = []
    for j in range(20):
        for t in np.arange(max(2.75,j),20+0.1/step,1/(step*8 if j==0 else step)):
            for side in range(1+int(t==j+cut)):
                selected = (t>j+cut or (t==j+cut and side)) if case=='interior' else (
                    t>j+cut+1e-10 and t<9.75-1e-10)
                grid.append((t,j,int(selected)))
    if case!='interior':
        grid.extend((j+cut,j,0) for j in range(3,20))
    grid.extend((t,round(j*t),0) for t in (21,22,24,27,30,35,45,65,100,200,500,10000)
                for j in np.linspace(0,1,21))
    t,j,k = np.array(grid).T
    X = np.vstack([vac,columns(t,j)])
    w = np.r_[1,(5/np.maximum(5,t))**(order-1)]
    Q,R = qr(X*w[:,None],mode='economic')
    norm = np.linalg.norm(Q,axis=1)
    Z,cost = Q/norm[:,None], w/norm
    if case in ('upper','lower'):
        den = np.r_[(1-q)**2,np.ones_like(j)]*cost
        rhs = (1 if case=='lower' else -1)*np.r_[-2*q,j*j]*cost
    else:
        den = np.r_[0,j*j]*cost
        rhs = np.r_[0,k*j*j]*cost
    result = linprog(np.r_[np.zeros(Z.shape[1]),-1],A_ub=np.c_[Z,den],
                     b_ub=rhs-0.00002-0.00003*cost,bounds=(None,None),method='highs',
                     options=dict(primal_feasibility_tolerance=1e-9,
                                  dual_feasibility_tolerance=1e-9))
    if not result.success:
        raise ArithmeticError(result.message)
    coeff = [str(float(x)) for x in solve_triangular(R,result.x[:-1])]
    if case=='lower':
        from decimal import Decimal
        coeff[10] = str(Decimal(coeff[10])+Decimal("5e-25"))
    return dict(order=order,modes=list(modes),coefficients=coeff)


if __name__=='__main__':
    folder = Path(sys.argv[1])
    for case in ('interior','classical','lower','upper'):
        with (folder/f'rotation-{case}.json').open('x') as f:
            json.dump(propose(case),f,indent=2)
            f.write('\n')

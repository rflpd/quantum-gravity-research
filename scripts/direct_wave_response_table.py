"""Rounded spin-0.7 response reconstruction, not independent physical evidence."""
import hashlib
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup
import numpy as np

from scripts.direct_wave_plunge import constants


def reconstruct(poles,c,zeros,paired):
    def q(w):
        return np.prod(w-zeros)/np.prod(w-poles[paired])
    other=~paired
    weights=np.array([v/q(w) for w,v in zip(poles[other],c[other])])
    g=c.copy()
    for i in np.flatnonzero(paired):
        others=paired.copy()
        others[i]=False
        resq=np.prod(poles[i]-zeros)/np.prod(poles[i]-poles[others])
        g[i]=resq*np.sum(weights/(poles[i]-poles[other]))
    def response(w):
        return np.array([q(z)*np.sum(weights/(z-poles[other])) for z in w])
    return g,response


def main():
    path=Path('data/raw/direct-wave-response-gate-v1/paper.html')
    soup=BeautifulSoup(path.read_text(),'html.parser')
    rows=[]
    active=False
    for tr in soup.find('table',id='S1.T1.2').select('tr'):
        cells=tr.find_all(['td','th'],recursive=False)
        if len(cells)==1:
            header=[m.get('alttext') for m in tr.find_all('math')]
            if active:
                break
            active=r'\chi=0.7' in header
        elif active:
            tokens=[cell.find('math')['alttext'] for cell in cells]
            label=' '.join(m['alttext'] for m in cells[0].find_all('math'))
            match=re.search(r'\(2,2,(\d+)\)',label)
            assert match and len(tokens)==7
            rows.append(dict(label=label,n=int(match[1]),retrograde='rm' in label,
                             values=[float(x) for x in tokens[1:]]))
    assert len(rows)==24
    poles=np.array([complex(*r['values'][:2]) for r in rows])
    c=np.array([complex(*r['values'][2:4]) for r in rows])
    printed=np.array([z*r['values'][4]*np.exp(1j*np.deg2rad(r['values'][5])) for z,r in zip(c,rows)])
    paired=np.array([(1<=r['n']<=4) if r['retrograde'] else (3<=r['n']<=10) for r in rows])
    assert paired.sum()==12 and all(p.imag<0 for p in poles)
    const=constants(.7)
    zeros=np.r_[np.zeros(4,complex),2*const['omega_h']-1j*const['kappa']*np.arange(3,11)]
    g,response=reconstruct(poles,c,zeros,paired)
    grid=np.linspace(-2,2,2001)
    target=response(grid)
    def pole_sum(residues,frequencies):
        return np.sum(residues[None,:]/(frequencies[:,None]-poles[None,:]),axis=1)
    reconstruction=float(np.linalg.norm(pole_sum(g,grid)-target)/np.linalg.norm(target))
    assert reconstruction<1e-10
    rng=np.random.default_rng(260926)
    rounding=[]
    for _ in range(64):
        pp=poles+rng.uniform(-5e-7,5e-7,len(poles))+1j*rng.uniform(-5e-7,5e-7,len(poles))
        cc=c+rng.uniform(-5e-8,5e-8,len(c))+1j*rng.uniform(-5e-8,5e-8,len(c))
        _,rr=reconstruct(pp,cc,zeros,paired)
        rounding.append(float(np.linalg.norm(rr(grid)-target)/np.linalg.norm(target)))
    report=dict(spin=.7,rows=rows,source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                factorized_vs_reexpanded_relative_error=reconstruction,
                printed_vs_factorized_relative_error=float(np.linalg.norm(pole_sum(printed,grid)-target)/np.linalg.norm(target)),
                max_residue_relative_difference=float(np.max(abs(g-printed)/abs(g))),
                printed_zero_absolute_residuals=np.abs(pole_sum(printed,zeros)).tolist(),
                reconstructed_zero_absolute_residuals=np.abs(pole_sum(g,zeros)).tolist(),
                rounding_draws=64,rounding_seed=260926,
                rounding_relative_error_range=[min(rounding),max(rounding)],
                reconstructed_residues=[[float(z.real),float(z.imag)] for z in g],
                scope='Sensitivity to printed precision; imposed zeros are not a physical test')
    out=Path('data/derived/direct-wave-response-table-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','reconstructed_residues')},indent=2))


if __name__=='__main__':
    main()

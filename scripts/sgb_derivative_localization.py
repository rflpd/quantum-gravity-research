"""Locate saved-fit derivative changes, without refitting or altering data."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from sgb_rotating_pilot import basis_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-rotating-decay-weights-v1/report.json'
OUT = ROOT/'data/derived/sgb-derivative-localization-v1/report.json'
LABELS = ('value','r','u','rr','ru','uu','theta','theta_theta','r_theta')


def extended_jets(jets,points):
    u = points[:,1,None]
    sine = np.sqrt(1-u*u)
    return np.concatenate((jets,(-sine*jets[:,:,2])[:,:,None],
                           ((1-u*u)*jets[:,:,5]-u*jets[:,:,2])[:,:,None],
                           (-sine*jets[:,:,4])[:,:,None]),axis=2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    data = json.loads(INPUT.read_text())
    xs = np.unique(np.r_[np.linspace(.003,.95,21),.97,.98,.99,.995,.999,1.])
    us = np.unique(np.r_[np.linspace(-1,1,49),-.999,-.995,-.99,.99,.995,.999])
    points = np.array([(x,u) for x in xs for u in us])
    rp = 1+np.sqrt(1-.85**2)
    values = {}
    for n in (14,18):
        selected = [next(row for row in data['rows'] if row['n']==n and row['scheme']==scheme
                         and row['equilibrated']) for scheme in ('frame_r2','frame_r4')]
        coeff = np.array([row['coefficients'] for row in selected]).T
        jets = np.array([basis_jets(x,u,n,18,rp)@coeff for x,u in points])
        for k,scheme in enumerate(('frame_r2','frame_r4')):
            values[(n,scheme)] = extended_jets(jets[:,:,k].reshape(-1,4,6),points)
    masks = dict(all=np.ones(len(points),dtype=bool),
                 interior=(points[:,0]<=.9)&(abs(points[:,1])<=.9),
                 near_horizon=points[:,0]>=.97,near_axis=abs(points[:,1])>=.99,
                 horizon=points[:,0]==1,axis=abs(points[:,1])==1)
    comparisons = [((14,'frame_r4'),(18,'frame_r4')),
                   ((14,'frame_r2'),(18,'frame_r2')),
                   ((18,'frame_r2'),(18,'frame_r4'))]
    rows = []
    for first,second in comparisons:
        difference = abs(values[first]-values[second])
        regions = {}
        for name,mask in masks.items():
            region_points = points[mask]
            delta = difference[mask]
            entries = []
            for k,label in enumerate(LABELS):
                location = np.unravel_index(np.argmax(delta[:,:,k]),delta[:,:,k].shape)
                entries.append(dict(derivative=label,maximum=float(delta[location[0],location[1],k]),
                                    field=int(location[1])+1,x=float(region_points[location[0],0]),
                                    u=float(region_points[location[0],1])))
            regions[name] = entries
        rows.append(dict(first=list(first),second=list(second),regions=regions))
    report = dict(rows=rows,x=xs.tolist(),u=us.tolist(),point_count=len(points),
                  scope='Coordinate ansatz-field differences, not metric curvature errors. Theta conversions are derivatives of H functions, not a full tensor/frame transformation.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in
                          (INPUT,Path(__file__),ROOT/'scripts/sgb_rotating_pilot.py',ROOT/'scripts/sgb_rotating_clustered.py')})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(point_count=len(points),comparisons=[dict(first=row['first'],second=row['second'],
                     all=row['regions']['all'],interior=row['regions']['interior']) for row in rows]),indent=2))


if __name__=='__main__':
    main()

"""Compare independent boundary-primary and physical-wall heat prescriptions."""
import argparse
import json

import numpy as np

import holographic_bulk_conformal_heat as boundary
import holographic_bulk_nonuniform_uv as graph
import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-bridge-v1/report.json'


def boundary_response(ell, p):
    return boundary.response(ell*p)/ell**3


def graph_response(ell, p):
    heat, conformal, _ = graph.independent_plane(ell,p,wall=0.)
    c = -np.sqrt(np.pi)/(4*ell**3)
    return float(-2*np.pi*(heat+conformal)-2*c)


def path_row(ell, a, p=1.):
    wall = a*ell**2
    boundary_ren = boundary_response(ell,p)+np.sqrt(np.pi)*p*p/(16*ell)
    excess = 2*np.pi*wall*graph.shape_exact(ell,p)
    subtraction = wall*p*p/(8*ell**2)+wall*p**4*np.log(1/ell)/64
    return dict(ell=ell,wall=wall,boundary_ren=float(boundary_ren),
                wall_excess=float(excess),wall_subtraction=float(subtraction),
                boundary_only=float(boundary_ren+excess),
                full=float(boundary_ren+excess-subtraction))


def source_weight(order):
    x, _, w = prepared.source_grid(order,2*order)
    return float(2*np.dot(w,np.cos(x)))


def make_report():
    comparisons = [dict(ell=e,p=p,boundary=boundary_response(e,p),graph=graph_response(e,p))
                   for e in (.15,.3,.6) for p in (.5,1.,2.)]
    paths = [dict(a=a,predicted_excess=a/8,rows=[path_row(e,a) for e in (.08,.04,.02,.01)])
             for a in (.5,1.,2.)]
    jlow, jfine = source_weight(64), source_weight(96)
    source_refinement = abs(jlow/jfine-1)
    gates = dict(independent_identity=max(abs(r['boundary']-r['graph']) for r in comparisons)<1e-9,
                 path_excess=max(abs(r['rows'][-1]['wall_excess']/r['predicted_excess']-1)
                                 for r in paths)<.001,
                 full_removal=max(abs(r['rows'][-1]['full']) for r in paths)<.001,
                 monotone_full=all(all(abs(b['full'])<abs(a['full'])
                                      for a,b in zip(r['rows'][:-1],r['rows'][1:])) for r in paths),
                 source_refinement=source_refinement<1e-7 and abs(jfine)>1e-6)
    files = ['scripts/holographic_bulk_heat_bridge.py','tests/test_holographic_bulk_heat_bridge.py',
             'docs/holographic_bulk_heat_bridge_protocol_20261013.md',
             'scripts/holographic_bulk_conformal_heat.py','scripts/holographic_bulk_nonuniform_uv.py',
             'scripts/holographic_bulk_metric.py']
    return dict(comparisons=comparisons,paths=paths,Jomega=jfine,source_refinement=source_refinement,
                actual_source_spurious_limits=[dict(a=r['a'],O_squared=jfine*r['predicted_excess'],
                                                    unit_Q=jfine*r['predicted_excess']/np.sqrt(2)) for r in paths],
                gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in files},
                scope='Linear physical-graph finite-part bridge only, not full bulk mixed inverse.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full heat bridge replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Immutable, small crossed L/L contour audit; standard library, no integration.

All gravity bank pairs below are ALGEBRAIC CONTROLS, not AdS covariances.
Each run reserves its report exclusively and freezes this script and its inputs
before evaluating gates. Failure preserves every artifact; revise in a NEW file.
"""
import argparse
import cmath
from collections import Counter
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import sys
import traceback

ROOT = Path(__file__).resolve().parents[1]
INPUTS = ('docs/holographic_bulk_EL_branch_result_20261024.md',
          'data/derived/holographic-citation-followup-v1/2512.11754v2.txt')
R = 5 / 3
N = 1 / math.sqrt(2 * math.pi)
BRANCHES = ('++', '+-', '-+', '--')
SIGNS = (-1, 1, 1, -1)
COMPONENT = 10  # flattened (t r; t r)


def norm(a):
    return math.sqrt(sum(abs(x)**2 for x in a))


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def scale(a, k):
    return [k * x for x in a]


def avg(a, b):
    return scale(add(a, b), .5)


def causal(greater, lesser):
    return scale(sub(greater, lesser), 1j)


def tensor(a, b, k=1):
    return [k * x * y for x in a for y in b]


def stress(u, v):
    """Covariant minimal stress in (t,r,chi), complex bilinear."""
    f = R * R - 1
    metric = [-f, 1 / f, R * R]
    tr = sum(u[i+1] * v[i+1] / metric[i] for i in range(3)) - .75*u[0]*v[0]
    return [(u[i+1]*v[j+1] + u[j+1]*v[i+1])/2
            - (metric[i]*tr/2 if i == j else 0)
            for i in range(3) for j in range(3)]


def scalar_jet(t, chi, source_tau, shift=0):
    tau = shift + 1j*t
    a = math.sqrt(R*R-1)
    q = tau-source_tau
    d = 2*(R*math.cosh(chi)-a*cmath.cos(q))
    dd = [2j*a*cmath.sin(q), 2*(math.cosh(chi)-R/a*cmath.cos(q)),
          2*R*math.sinh(chi)]
    b = N*d**(-1.5)
    return [b] + [-1.5*b*x/d for x in dd]


def c_limit(t, chi, s, greater):
    """Ordinary off-cone values only; preserves exact zero of timelike average."""
    a = math.sqrt(R*R-1)
    d = 2*(R*math.cosh(chi)-a*math.cosh(t-s))
    dd = [-2*a*math.sinh(t-s), 2*(math.cosh(chi)-R/a*math.cosh(t-s)),
          2*R*math.sinh(chi)]
    if d == 0:
        raise ValueError('No evaluation on the light cone')
    phase = 1 if d > 0 else (1j*math.copysign(1, t-s)*(1 if greater else -1))
    b = phase*N*abs(d)**(-1.5)
    return [b] + [-1.5*b*x/d for x in dd], d


def ordered_strings():
    rows = []
    traversal = ('X+', 'Y+', 'Qc', 'Y-', 'X-', 'Qb')
    for branches, sign in zip(BRANCHES, SIGNS):
        selected = {'X'+branches[0], 'Y'+branches[1], 'Qc', 'Qb'}
        order = [x for x in reversed(traversal) if x in selected]
        ix, iy = order.index('X'+branches[0]), order.index('Y'+branches[1])
        ic, ib = order.index('Qc'), order.index('Qb')
        rows.append(dict(branches=branches, order=order,
                         Xc='>' if ix < ic else '<', Yc='>' if iy < ic else '<',
                         gravity='>' if ix < iy else '<',
                         cap_b_left_of_both=ib < ix and ib < iy,
                         two_vertex_factor=str(Fraction(sign, 4)),
                         full_square_cross_coefficient=sign,
                         ordered_domain_cross_coefficient=2*sign))
    return rows


# Exact formal polynomials with small Gaussian integer coefficients.
def var(name):
    return {(name,): 1}


def padd(*polys):
    out = Counter()
    for p in polys:
        for monomial, coef in p.items():
            out[monomial] += coef
    return {m: c for m, c in out.items() if c != 0}


def pscale(p, k):
    return {m: c*k for m, c in p.items() if c*k != 0}


def pmul(*polys):
    out = {(): 1}
    for p in polys:
        acc = Counter()
        for m, c in out.items():
            for n, d in p.items():
                acc[tuple(sorted(m+n))] += c*d
        out = {m: c for m, c in acc.items() if c != 0}
    return out


def polynomial_check():
    gl, gh, xl, xh, yl, yh = map(var, ('gL','gH','xL','xH','yL','yH'))
    raw = padd(pscale(pmul(gl,xl,yl),-2), pscale(pmul(gl,xl,yh),2),
               pscale(pmul(gh,xh,yl),2), pscale(pmul(gh,xh,yh),-2))
    cp_x = pscale(padd(xh,pscale(xl,-1)),1j)
    cp_y = pscale(padd(yh,pscale(yl,-1)),1j)
    gb = pscale(padd(gh,gl),.5)
    cg = pscale(padd(gh,pscale(gl,-1)),1j)
    xb = pscale(padd(xh,xl),.5)
    factored = pscale(pmul(padd(pmul(gb,cp_x),pmul(cg,xb)),cp_y),2)
    common = pscale(pmul(gb,cp_x,cp_y),2)
    product_comm = pscale(pmul(cg,cp_x,cp_y),2)
    def printable(p):
        return {' '.join(m): c for m,c in sorted(p.items())}
    return dict(raw=printable(raw), factored=printable(factored),
                exact_identity=raw == factored,
                common_shortcut_is_identity=raw == common,
                product_of_commutators_is_identity=raw == product_comm)


def matchings(items):
    if not items:
        yield []
        return
    for i in range(1, len(items)):
        for tail in matchings(items[1:i]+items[i+1:]):
            yield [(items[0],items[i])] + tail


def wick_count():
    all_count = cross = 0
    for pairs in matchings(list(range(8))):
        all_count += 1
        edges = Counter(tuple(sorted((a//2,b//2))) for a,b in pairs)
        if all(edges[e] == 1 for e in ((0,2),(0,3),(1,2),(1,3))):
            cross += 1
    return dict(all_pairings=all_count, crossed_pairings=cross,
                crossed_after_Q_normalization=cross/2)


def four_sum(px, py, banks):
    terms = [tensor(px[a],py[b],2*sign*g)
             for (a,b),sign,g in zip(BRANCHES,SIGNS,banks)]
    total = [sum(xs) for xs in zip(*terms)]
    return total, terms


def case(chi_x, s, gh, gl, eps=None):
    tx, ty = math.log(2), math.log(4)
    ux, uy, vx, vy = {}, {}, {}, {}
    for branch in ('+', '-'):
        greater = branch == '-'
        shift_x = (3 if greater else -3)*(eps or 0)
        shift_y = (2 if greater else -2)*(eps or 0)
        ux[branch] = scalar_jet(tx,chi_x,math.pi/2,shift_x)
        uy[branch] = scalar_jet(ty,0,math.pi/2,shift_y)
        vx[branch] = (scalar_jet(tx,chi_x,1j*s,shift_x) if eps is not None
                      else c_limit(tx,chi_x,s,greater)[0])
        vy[branch] = (scalar_jet(ty,0,1j*s,shift_y) if eps is not None
                      else c_limit(ty,0,s,greater)[0])
    px = {k: stress(ux[k],vx[k]) for k in ux}
    py = {k: stress(uy[k],vy[k]) for k in uy}
    # Global imaginary offsets: X+=-3e,Y+=-2e,c=0,Y-=2e,X-=3e.
    # Different gaps remain in all four gravity banks until the limit.
    alpha = .3+.2j
    e = eps or 0
    banks = [gl-alpha*e, gl-5*alpha*e, gh+5*alpha*e, gh+alpha*e]
    raw, terms = four_sum(px,py,banks)
    branch_size = max(sum(norm(a) for a in terms),1e-300)
    low, high = (banks[0]+banks[1])/2, (banks[2]+banks[3])/2
    delta_low, delta_high = (banks[1]-banks[0])/2, (banks[2]-banks[3])/2
    gb, cg = (high+low)/2, 1j*(high-low)
    cpx, cpy = causal(px['-'],px['+']), causal(py['-'],py['+'])
    pxb, pyb = avg(px['-'],px['+']), avg(py['-'],py['+'])
    average_piece = tensor(cpx,cpy,2*gb)
    comm_piece = tensor(pxb,cpy,2*cg)
    remainder = tensor(add(scale(px['+'],delta_low),scale(px['-'],delta_high)),pyb,4)
    complete = add(add(average_piece,comm_piece),remainder)
    polarized_errors = []
    average_errors = []
    for u,v,p in ((ux,vx,px),(uy,vy,py)):
        ub,vb = avg(u['-'],u['+']),avg(v['-'],v['+'])
        cu,cv = causal(u['-'],u['+']),causal(v['-'],v['+'])
        cp = add(stress(ub,cv),stress(cu,vb))
        pb = sub(stress(ub,vb),scale(stress(cu,cv),.25))
        scale_p = max(norm(p['-'])+norm(p['+']),1e-300)
        polarized_errors.append(norm(sub(cp,causal(p['-'],p['+'])))/scale_p)
        average_errors.append(norm(sub(pb,avg(p['-'],p['+'])))/scale_p)
    wrong_product = tensor(cpx,cpy,2*cg)
    i = COMPONENT
    return dict(epsilon=eps, chiX=chi_x,s=s,gravity_banks=banks,
                D_Xc=c_limit(tx,chi_x,s,True)[1], D_Yc=c_limit(ty,0,s,True)[1],
                branch_components={b:t[i] for b,t in zip(BRANCHES,terms)},
                action_component=raw[i], action_norm=norm(raw), branch_size=branch_size,
                gravity_average_piece_component=average_piece[i],
                gravity_commutator_piece_component=comm_piece[i],
                finite_gap_remainder_component=remainder[i],
                finite_gap_remainder_norm=norm(remainder),
                full_identity_error_over_branch_size=norm(sub(raw,complete))/branch_size,
                causal_stress_polarization_errors=polarized_errors,
                average_stress_polarization_errors=average_errors,
                cap_X_bank_jet_difference=norm(sub(ux['-'],ux['+'])),
                cap_Y_bank_jet_difference=norm(sub(uy['-'],uy['+'])),
                c_X_causal_jet_norm=norm(causal(vx['-'],vx['+'])),
                c_X_average_jet_norm=norm(avg(vx['-'],vx['+'])),
                c_Y_causal_jet_norm=norm(causal(vy['-'],vy['+'])),
                common_shortcut_error_over_branch_size=norm(sub(raw,average_piece))/branch_size,
                product_comm_shortcut_error_over_branch_size=norm(sub(raw,wrong_product))/branch_size)


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def ma(a,b,sign=1):
    return [[a[i][j]+sign*b[i][j] for j in range(2)] for i in range(2)]


def comm(a,b):
    return ma(mm(a,b),mm(b,a),-1)


def expectation(*ops):
    out = [[1,0],[0,1]]
    for op in ops:
        out = mm(out,op)
    return (out[0][0]+out[1][1])/2


def operator_controls():
    # Hermitian finite matrices; rho=I/2. No gravity covariance model.
    x,z,y = [[0,1],[1,0]],[[1,0],[0,-1]],[[0,-1j],[1j,0]]
    qb = ma(z,y)
    identity = [[1,0],[0,1]]
    out = {}
    for name,qc in (('turn_present',x),('no_turn_insertion',identity)):
        strings = [(qb,qc,z,x),(qb,z,qc,x),(qb,x,qc,z),(qb,x,z,qc)]
        terms = [sign*expectation(*s)/4 for sign,s in zip(SIGNS,strings)]
        nested = -expectation(qb,comm(x,comm(z,qc)))/4
        out[name] = dict(branch_terms=terms,sum=sum(terms),nested_commutator=nested,
                         exact_identity=sum(terms)==nested)
    return out


def compute():
    rows,polynomial,wick = ordered_strings(),polynomial_check(),wick_count()
    s = math.log(16)
    banks = [(2+1j,2-1j),(2+3j,2-3j)]
    tt = [case(0,s,*g) for g in banks]
    st = [case(math.log(8),s,*g) for g in banks]
    equal = case(0,s,2,2)
    latest_spacelike = case(0,math.log(5),*banks[0])
    epsilons = (1e-3,1e-5,1e-7,1e-9)
    finite = {name:[case(chi,ss,*banks[0],eps=e) for e in epsilons]
              for name,chi,ss in (('both_timelike',0,s),
                                 ('X_spacelike_c',math.log(8),s),
                                 ('Y_spacelike_c',0,math.log(5)))}
    limits = {'both_timelike':tt[0],'X_spacelike_c':st[0],'Y_spacelike_c':latest_spacelike}
    for name,records in finite.items():
        target = limits[name]
        for record in records:
            record['component_limit_error_over_limit_branch_size'] = abs(
                record['action_component']-target['action_component'])/target['branch_size']
    operators = operator_controls()
    all_cases = tt+st+[equal,latest_spacelike]+sum(finite.values(),[])
    checks = {
        'four_strings_and_bank_orders':[(r['Xc'],r['Yc'],r['gravity']) for r in rows]
                  == [('<','<','<'),('<','>','<'),('>','<','>'),('>','>','>')],
        'cap_b_later_on_all_branches':all(r['cap_b_left_of_both'] for r in rows),
        'wick_105_and_crossed_16_over_2':wick == dict(all_pairings=105,crossed_pairings=16,
                                                   crossed_after_Q_normalization=8),
        'normalization_full_square_to_ordered_domain':all(
            Fraction(1,2)*8*Fraction(sign,4)*2 == 2*sign for sign in SIGNS),
        'exact_polynomial_identity':polynomial['exact_identity'],
        'G_common_not_general_identity':not polynomial['common_shortcut_is_identity'],
        'product_commutators_not_general_identity':not polynomial['product_of_commutators_is_identity'],
        'all_full_bank_tensor_identities':all(c['full_identity_error_over_branch_size'] < 1e-12
                                               for c in all_cases),
        'all_causal_and_average_stress_polarizations':all(
            max(c['causal_stress_polarization_errors']+c['average_stress_polarization_errors']) < 1e-12
            for c in all_cases),
        'common_shortcut_rejected_nonzero_commutator_case':
            st[0]['common_shortcut_error_over_branch_size'] > .1 and abs(st[0]['action_component']) > 1e-8,
        'same_average_gravity_pair_distinguished':abs(st[1]['action_component']/st[0]['action_component']-3)<1e-12,
        'product_commutators_rejected_equal_gravity_banks':
            abs(equal['action_component'])>1e-8 and equal['product_comm_shortcut_error_over_branch_size']>.1,
        'timelike_X_average_vanishes_without_erasing_average_gravity_term':
            tt[0]['c_X_average_jet_norm']==0 and abs(tt[0]['action_component'])>1e-8,
        'latest_spacelike_sum_cancels':latest_spacelike['action_norm']/latest_spacelike['branch_size']<1e-12,
        'finite_cap_bank_changes_retained':all(
            c['cap_X_bank_jet_difference']>0 and c['cap_Y_bank_jet_difference']>0
            for records in finite.values() for c in records),
        'finite_gravity_gap_remainder_nonzero':finite['X_spacelike_c'][0]['finite_gap_remainder_norm']>1e-12,
        'all_separated_limits_converge':all(
            records[-1]['component_limit_error_over_limit_branch_size']<1e-7
            and records[-1]['component_limit_error_over_limit_branch_size']<records[0]['component_limit_error_over_limit_branch_size']
            for records in finite.values()),
        'operator_nested_commutator_matches':all(v['exact_identity'] for v in operators.values()),
        'unitary_no_insertion_nontrivial_pairwise_cancellation':
            operators['no_turn_insertion']['sum']==0
            and all(abs(v)>0 for v in operators['no_turn_insertion']['branch_terms']),
        'turn_insertion_full_operator_sum_need_not_cancel':operators['turn_present']['sum']==1,
    }
    return dict(scope='Separated crossed LL at 0<tX<tY<s. Synthetic gravity banks are algebraic only; no physical AdS covariance, integration, or prepared-state claim.',
                formula='A=2*(Gbar*C_PX+C_G*PbarX)*C_PY, after separated spectator and gravity-gap limits; ordered-domain normalization.',
                coordinates=dict(rX=R,rY=R,tX=math.log(2),tY=math.log(4),tau_b=math.pi/2,
                                 original_tau_2=3*math.pi/2,chiY=0),
                rows=rows,wick=wick,polynomial=polynomial,
                gravity_pair_warning='Synthetic G> and G< multipliers, NOT a physical gravity covariance; no positivity or field equation inferred.',
                both_timelike=tt,X_spacelike_c=st,equal_gravity_banks=equal,
                latest_spacelike=latest_spacelike,finite=finite,operator_controls=operators,
                checks=checks)


def encode(value):
    if isinstance(value,complex):
        return dict(real=value.real,imag=value.imag)
    raise TypeError(type(value).__name__)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--root',type=Path,default=ROOT,help='Root containing frozen input paths')
    args = parser.parse_args()
    # Reserve first: even a failed attempt cannot replace an older report.
    try:
        output = args.output.open('x',encoding='utf-8')
    except FileExistsError:
        parser.exit(2,'Refusing overwrite: '+str(args.output)+'\n')
    with output:
        source = Path(__file__).read_bytes()
        snapshot = args.output.with_suffix('.script.py')
        with snapshot.open('xb') as stream:
            stream.write(source)
        frozen = args.output.with_suffix('.inputs')
        frozen.mkdir(exist_ok=False)
        input_hashes = {}
        for relative in INPUTS:
            data = (args.root/relative).read_bytes()
            target = frozen/relative
            target.parent.mkdir(parents=True,exist_ok=True)
            with target.open('xb') as stream:
                stream.write(data)
            input_hashes[relative] = hashlib.sha256(data).hexdigest()
        try:
            report = compute()
        except Exception:
            report = dict(checks={'completed_without_exception':False},exception=traceback.format_exc())
        report['input_sha256'] = input_hashes
        report['script_sha256'] = hashlib.sha256(source).hexdigest()
        report['python'] = sys.version
        report['preservation'] = dict(snapshot=snapshot.name,inputs=frozen.name,
                                      writer='Exclusive creation for report, script snapshot and all input copies')
        output.write(json.dumps(report,indent=2,default=encode)+'\n')
    failed = [k for k,v in report['checks'].items() if not v]
    print(json.dumps(dict(report=str(args.output),passed=len(report['checks'])-len(failed),
                          total=len(report['checks']),failed=failed,
                          script_sha256=report['script_sha256']),indent=2))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())

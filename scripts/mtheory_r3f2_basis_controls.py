"""Sparse exact reduction of the published 30-term R3F2 basis."""
import argparse
import hashlib
import itertools
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-r3f2-basis-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_r3f2_basis_protocol.json'

FORMULAS = [
    'R_mnij R_abop R_abkl F_ijkl F_mnop',
    'R_mnij R_abko R_ablp F_ijkl F_mnop',
    'R_mnij R_akbo R_albp F_ijkl F_mnop',
    'R_lmij R_abcn R_abck F_wijk F_wlmn',
    'R_klij R_abcd R_abcd F_wxij F_wxkl',
    'R_iamn R_jbop R_abkl F_ijkl F_mnop',
    'R_iamn R_objk R_ablp F_ijkl F_mnop',
    'R_iamn R_objk R_albp F_ijkl F_mnop',
    'R_ialm R_bcjn R_abck F_wijk F_wlmn',
    'R_ialm R_bjcn R_abck F_wijk F_wlmn',
    'R_ialm R_bcjk R_abcn F_wijk F_wlmn',
    'R_iakl R_bcdj R_abcd F_wxij F_wxkl',
    'R_abkl R_cdij R_abcd F_wxij F_wxkl',
    'R_abik R_cdjl R_abcd F_wxij F_wxkl',
    'R_aibk R_cjdl R_acbd F_wxij F_wxkl',
    'R_ablm R_acin R_bcjk F_wijk F_wlmn',
    'R_ablm R_aicn R_bcjk F_wijk F_wlmn',
    'R_abkl R_acdi R_bcdj F_wxij F_wxkl',
    'R_abkl R_acdi R_bdcj F_wxij F_wxkl',
    'R_abil R_acjm R_bkcn F_wijk F_wlmn',
    'R_aibl R_ajcm R_bkcn F_wijk F_wlmn',
    'R_abik R_acdl R_bcdj F_wxij F_wxkl',
    'R_abik R_acdl R_bdcj F_wxij F_wxkl',
    'R_aibk R_acdl R_bcdj F_wxij F_wxkl',
    'R_aibk R_acdl R_bdcj F_wxij F_wxkl',
    'R_aibj R_acde R_bcde F_wxyi F_wxyj',
    'R_abcj R_adei R_bcde F_wxyi F_wxyj',
    'R_abcj R_adei R_bdce F_wxyi F_wxyj',
    'R_abcd R_abef R_cdef F_wxyz F_wxyz',
    'R_acbd R_aebf R_cedf F_wxyz F_wxyz',
]
TOKEN = re.compile(r'([RF])_([a-z]+)')


def validate_formulas():
    assert len(FORMULAS) == 30
    for formula in FORMULAS:
        tokens = TOKEN.findall(formula)
        assert len(tokens) == 5
        assert [kind for kind, _ in tokens].count('R') == 3
        assert [kind for kind, _ in tokens].count('F') == 2
        counts = {}
        for _, labels in tokens:
            for label in labels:
                counts[label] = counts.get(label, 0) + 1
        assert all(count == 2 for count in counts.values()), (formula, counts)


def riemann_entries(x, y):
    entries = []
    for a, b, c, d in itertools.product(range(11), repeat=4):
        if all(index < 4 for index in (a, b, c, d)):
            curvature = x
        elif all(4 <= index < 8 for index in (a, b, c, d)):
            curvature = y
        else:
            curvature = 0
        value = curvature*((a == c)*(b == d) - (a == d)*(b == c))
        if value:
            entries.append(((a, b, c, d), int(value)))
    return entries


def flux_entries():
    entries = []
    for permutation in itertools.permutations(range(4)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(4) for j in range(i+1, 4))
        entries.append((tuple(4 + permutation[i] for i in range(4)),
                        (-1)**inversions))
    return entries


def contract(formula, riemann, flux):
    factors = [(labels, riemann if kind == 'R' else flux)
               for kind, labels in TOKEN.findall(formula)]
    assignment = {}

    def recurse(remaining):
        if not remaining:
            return 1
        # Bind the most connected factor first; all supports are sparse.
        selected = max(
            range(len(remaining)),
            key=lambda index: (
                sum(label in assignment for label in remaining[index][0]),
                -len(remaining[index][1])))
        labels, entries = remaining[selected]
        rest = remaining[:selected] + remaining[selected+1:]
        total = 0
        for indices, value in entries:
            updates = []
            compatible = True
            for label, index in zip(labels, indices):
                if label in assignment:
                    if assignment[label] != index:
                        compatible = False
                        break
                else:
                    assignment[label] = index
                    updates.append(label)
            if compatible:
                total += value*recurse(rest)
            for label in updates:
                del assignment[label]
        return total

    return int(recurse(factors))


def evaluate(x, y, flux):
    riemann = riemann_entries(x, y)
    return [contract(formula, riemann, flux) for formula in FORMULAS]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    validate_formulas()
    flux = flux_entries()
    controls = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 3)]
    values = {f'X={x},Y={y}': evaluate(x, y, flux)
              for x, y in controls}
    external = values['X=1,Y=0']
    internal = values['X=0,Y=1']
    both = values['X=1,Y=1']
    minus = values['X=1,Y=-1']
    scaled = values['X=2,Y=3']
    polynomial_coefficients = []
    for a, d, plus, neg, scaled_value in zip(
            external, internal, both, minus, scaled):
        # Recover a*X^3+b*X^2Y+c*XY^2+d*Y^3 exactly.
        b_plus_c = plus - a - d
        minus_b_plus_c = neg - a + d
        b = (b_plus_c - minus_b_plus_c)//2
        c = (b_plus_c + minus_b_plus_c)//2
        assert plus == a + b + c + d
        assert neg == a - b + c - d
        assert scaled_value == 8*a + 12*b + 18*c + 27*d
        polynomial_coefficients.append([a, b, c, d])
    external_support = [index + 1 for index, value in enumerate(external)
                        if value]
    curved_external_support = [index + 1 for index, coeffs in
                               enumerate(polynomial_coefficients)
                               if any(coeffs[:3])]
    assert external_support == [29, 30]
    assert curved_external_support == [5, 29, 30]
    assert external[28:] == [1152, 576]
    assert external[28] == 2*external[29]
    result = dict(
        passed=True,
        source=protocol['source'],
        basis=dict(term_count=len(FORMULAS), formulas=FORMULAS,
                   all_labels_pairwise_contracted=True),
        support=dict(riemann_entries_X1_Y0=len(riemann_entries(1, 0)),
                     riemann_entries_X1_Y1=len(riemann_entries(1, 1)),
                     flux_entries=len(flux)),
        controls=values,
        polynomial_coefficients=dict(
            monomials=['X^3 f^2', 'X^2 Y f^2', 'X Y^2 f^2', 'Y^3 f^2'],
            values=polynomial_coefficients),
        reduction=dict(
            external_term_indices_1_based=external_support,
            external_values_at_X1_F1=[external[28], external[29]],
            curved_external_term_indices_1_based=curved_external_support,
            flat_internal_external_shape='B21[29]=1152 X^3 f^2; B21[30]=576 X^3 f^2',
            curved_internal_mixed_shape='B21[5]=1152 X^2 Y f^2',
            flat_internal_external_shape_rank=1,
            curved_internal_external_shape_rank=2,
            homogeneous_cubic_reduction_verified=True,
            cubic_scaling_verified=True),
        decision=dict(
            published_basis_reproduced=True,
            external_R3F2_shape_collapses_to_one_on_flat_internal_product=True,
            curved_internal_adds_one_mixed_external_shape=True,
            coefficients_still_unresolved=True,
            implication='On the flat-internal product, external R3F2 dependence is one X^3 f^2 shape carried by B21[29] and B21[30]. Curving S4 adds one mixed X^2 Y f^2 shape through B21[5]; no other external polynomial shape appears in this control.'),
        caveats=[
            'The basis transcription and reduction are Euclidean local-frame controls, not a Lorentzian Kerr evaluation.',
            'Hyakutake determines only part of the R3F2 structure; no coefficients are fitted here.',
            'Metric variation, DF/F2 completion, Chern-Simons terms and a global compactification are absent.',
            'The one-dimensional external shape conclusion is restricted to this direct-product control.',
            'No new physics or black-hole solution is established.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        scope='Sparse exact product reduction of the published partial R3F2 basis; no dynamical field equation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()

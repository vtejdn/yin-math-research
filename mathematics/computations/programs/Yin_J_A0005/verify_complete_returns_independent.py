"""Independent finite evidence check for C_A0374_v3.

Run the two author programs first with their documented defaults, then this file.
Only Python 3.10+ standard-library modules are used; assertions must be enabled.
No author program is imported. Full polynomial products reconstruct all jets;
Gaussian elimination constructs rational inverses; Hasse coefficients compute
exact orders; an independently built rightmost reducer checks every word.
Default inputs and output use the actual containing J's output directory.
The review record supplies the all-parameter proof and accepted-input boundary.
"""
import argparse
import ast
from collections import Counter
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import time


def field_product(a, b):
    # Polynomial convolution in theta and omega, then the two defining reductions.
    terms = [[0] * 5 for _ in range(3)]
    for i, j in product(range(6), repeat=2):
        if (a >> i) & (b >> j) & 1:
            terms[i // 3 + j // 3][i % 3 + j % 3] ^= 1
    for k in range(5):
        terms[0][k] ^= terms[2][k]
        terms[1][k] ^= terms[2][k]
    out = 0
    for w in range(2):
        for k in (4, 3):
            terms[w][k-3] ^= terms[w][k]
            terms[w][k-2] ^= terms[w][k]
        for k in range(3):
            out |= terms[w][k] << (3*w+k)
    return out


FM = [[field_product(a, b) for b in range(64)] for a in range(64)]


def fp(a, n):
    out = 1
    for _ in range(n):
        out = FM[out][a]
    return out


FI = [0] + [next(b for b in range(1, 64) if FM[a][b] == 1) for a in range(1, 64)]
Z, O = (), (1,)


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def pa(a, b):
    r = list(a) + [0] * max(0, len(b)-len(a))
    for i, v in enumerate(b):
        r[i] ^= v
    return trim(r)


def pm(a, b):
    r = [0] * max(0, len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i+j] ^= FM[x][y]
    return trim(r)


def pp(a, n):
    assert n >= 0
    r = O
    for _ in range(n):
        r = pm(r, a)
    return r


def divmod_poly(a, b):
    assert b
    r = list(a)
    q = [0] * max(0, len(a)-len(b)+1)
    while r and len(r) >= len(b):
        k = len(r)-len(b)
        t = FM[r[-1]][FI[b[-1]]]
        q[k] ^= t
        for j, v in enumerate(b):
            r[k+j] ^= FM[t][v]
        r = list(trim(r))
    return trim(q), tuple(r)


def rat(a, b=O):
    a, b = trim(a), trim(b)
    assert b
    if not a:
        return Z, O
    x, y = a, b
    while y:
        x, y = y, divmod_poly(x, y)[1]
    a, ra = divmod_poly(a, x)
    b, rb = divmod_poly(b, x)
    assert not ra and not rb
    scale = FI[b[-1]]
    return tuple(FM[v][scale] for v in a), tuple(FM[v][scale] for v in b)


RZ, RO = rat(Z), rat(O)


def ra(a, b):
    return rat(pa(pm(a[0], b[1]), pm(b[0], a[1])), pm(a[1], b[1]))


def rm(a, b):
    return rat(pm(a[0], b[0]), pm(a[1], b[1]))


def rp(p, n):
    return rat(pp(p, n)) if n >= 0 else rat(O, pp(p, -n))


def psum(values):
    r = Z
    for v in values:
        r = pa(r, v)
    return r


def pmat(a, b):
    return [[psum(pm(a[i][k], b[k][j]) for k in range(3))
             for j in range(3)] for i in range(3)]


def rmat(a, b):
    out = [[RZ for _ in range(3)] for _ in range(3)]
    for i, j, k in product(range(3), repeat=3):
        out[i][j] = ra(out[i][j], rm(a[i][k], b[k][j]))
    return out


def rational(a):
    return [[rat(v) for v in row] for row in a]


def inverse(a):
    rows = [list(row) + [RO if i == j else RZ for j in range(3)] for i, row in enumerate(a)]
    for k in range(3):
        pivot = next(i for i in range(k, 3) if rows[i][k] != RZ)
        rows[k], rows[pivot] = rows[pivot], rows[k]
        v = rows[k][k]
        rows[k] = [rm(x, rat(v[1], v[0])) for x in rows[k]]
        for i in range(3):
            if i != k:
                v = rows[i][k]
                rows[i] = [ra(x, rm(v, y)) for x, y in zip(rows[i], rows[k])]
    assert [row[:3] for row in rows] == [[RO if i == j else RZ for j in range(3)] for i in range(3)]
    return [row[3:] for row in rows]


W = [fp(8, i) for i in range(3)]
DS = [(1, w) for w in W]
S = (1, 0, 0, 1)
FT = [[(fp(8, (-i*j) % 3),) for j in range(3)] for i in range(3)]
IF = [[(fp(8, (i*j) % 3),) for j in range(3)] for i in range(3)]


def split_matrix(alpha):
    # After diag(x^2,x,1), X is x times the cyclic permutation matrix.
    original = [[Z for _ in range(3)] for _ in range(3)]
    for i, a in enumerate((alpha, fp(alpha, 4), fp(alpha, 2))):
        original[i][i] = (a,)
        original[i][(i-1) % 3] = (0, 1)
    return pmat(pmat(IF, original), FT)


LETTERS = 'abdefg'
ALPHA = dict(zip(LETTERS, (fp(2, n) for n in (4, 3, 5, 6, 1, 2))))
L = {t: split_matrix(a) for t, a in ALPHA.items()}
RL = {t: rational(v) for t, v in L.items()}
INV = {'A': (1, 'b', 0), 'B': (0, 'a', 1), 'D': (0, 'g', 1),
       'E': (0, 'f', 1), 'F': (1, 'e', 0), 'G': (1, 'd', 0)}


def diagonal(n, negative=False):
    factors = [pm(DS[(i+1) % 3], DS[(i+2) % 3]) for i in range(3)] if negative else DS
    return [[pp(factors[i], n) if i == j else Z for j in range(3)] for i in range(3)]


def qrat(n):
    return [[rp(DS[i], n) if i == j else RZ for j in range(3)] for i in range(3)]


def hasse(p, root, j):
    out = 0
    for k in range(j, len(p)):
        if (k & j) == j:
            out ^= FM[p[k]][fp(root, k-j)]
    return out


def valuation(p, place):
    assert p
    root = FI[W[place]]
    return next(j for j in range(len(p)) if hasse(p, root, j))


TRIANGLES = ('acb', 'add', 'afg', 'bbf', 'cef', 'cdg', 'eeg')
CYCLIC = {t[k:]+t[:k] for t in TRIANGLES for k in range(3)}
RULES = {t+t.swapcase(): '' for t in 'abcdefgABCDEFG'}
for x, y, z in CYCLIC:
    RULES[x+y] = z.upper()
    RULES[y.upper()+x.upper()] = z
for x, y in product('abcdefg', repeat=2):
    if x != y:
        pairs = [(u, v) for a, u, z in CYCLIC for b, v, w in CYCLIC
                 if a == x and b == y and z == w]
        assert len(pairs) == 1
        u, v = pairs[0]
        RULES[x.upper()+y] = u+v.upper()


@lru_cache(maxsize=None)
def normal(word):
    # Rightmost reduction, unlike the author's recursive leftmost reducer.
    while True:
        for i in range(len(word)-2, -1, -1):
            if word[i:i+2] in RULES:
                word = word[:i]+RULES[word[i:i+2]]+word[i+2:]
                break
        else:
            return word


def cw(n):
    return 'c'*n if n >= 0 else 'C'*(-n)


def target_word(t):
    return cw(t[0])+t[1]+cw(t[2])


def gamma_of(word):
    g = 1
    for t in word:
        g = FM[g][ALPHA[t]]
    return g


def target_list(count, gamma):
    if gamma == 1:
        return [(h, count-3*h, '', 0) for h in range(count//2+1)]
    trace = gamma ^ fp(gamma, 2) ^ fp(gamma, 4)
    t = next(t for t, a in ALPHA.items() if a == gamma)
    return [(h, i, t, count-3*h-i) for h in range((count+trace)//2+1)
            for i in range(-h, count-2*h+1)]


def main():
    parser = argparse.ArgumentParser()
    outdir = Path(__file__).resolve().parents[2]/'outputs'/Path(__file__).resolve().parent.name
    parser.add_argument('--probe', type=Path, default=outdir/'cyclic_e3_return_probe.json')
    parser.add_argument('--resolution', type=Path, default=outdir/'cyclic_e3_exact_entry_resolution.json')
    parser.add_argument('--output', type=Path, default=outdir/'complete_returns_independent_review.json')
    parser.add_argument('--seconds', type=float, default=120)
    args = parser.parse_args()
    start = time.monotonic()

    def limit():
        if time.monotonic()-start > args.seconds:
            raise TimeoutError('Independent review cooperative time limit; no complete output published')

    data = json.loads(args.probe.read_text(encoding='utf-8'))
    result = json.loads(args.resolution.read_text(encoding='utf-8'))
    assert data['status'] == 'complete_bounded_pass'
    assert result['status'] == 'complete_exact_resolution'
    assert split_matrix(1) == diagonal(1)
    assert fp(2, 3) ^ 2 ^ 1 == 0 and fp(8, 2) ^ 8 ^ 1 == 0
    assert len(RULES) == 98
    critical = 0
    for a, b, c in product('abcdefgABCDEFG', repeat=3):
        if a+b in RULES and b+c in RULES:
            critical += 1
            assert normal(RULES[a+b]+c) == normal(a+RULES[b+c])
    assert critical == 560
    all_letters = {**L, 'c': diagonal(1)}
    for t in TRIANGLES:
        assert pmat(pmat(all_letters[t[0]], all_letters[t[1]]), all_letters[t[2]]) == [[S if i == j else Z for j in range(3)] for i in range(3)]
    for t, (a, s, b) in INV.items():
        assert normal(t) == normal(cw(a)+s+cw(b))

    # Recover all 33 accepted small two-transverse cases without using its literal table.
    small = {}
    for p, q, m in product(LETTERS, LETTERS, range(3)):
        g = gamma_of(p+q)
        targets = target_list(m+(2 if g == 1 else 1), g)
        hits = [(i, t, j) for _, i, t, j in targets if normal(p+cw(m)+q) == normal(cw(i)+t+cw(j))]
        assert len(hits) <= 1
        if hits:
            small[p, m, q] = hits[0]
    assert len(small) == 33
    source_tree = ast.parse(Path(__file__).with_name('cyclic_e3_return_probe.py').read_text(encoding='utf-8'))
    literal = next(ast.literal_eval(n.value) for n in source_tree.body if isinstance(n, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == 'TABLE' for t in n.targets))
    assert {(p, n, q): (a, r, b) for n, p, q, a, r, b in literal} == small
    controlled, infinite, remaining = [], [], set()
    for p, q, m, r in product(LETTERS, LETTERS, range(3), LETTERS):
        shape = (p, q, m, r)
        if (q, m, r) not in small:
            remaining.add(shape)
            continue
        a, t, b = small[q, m, r]
        if not t:
            infinite.append((shape, a))
            continue
        g = gamma_of(p+t)
        for e in range(-2, 3):
            base = e if e >= 0 else -2*e
            for _, i, u, j in target_list(base+(2 if g == 1 else 1), g):
                if normal(p+cw(e)+t) == normal(cw(i)+u+cw(j)):
                    target = (i, u, j+b) if u else (i+b, '', 0)
                    controlled.append((shape, e-a, target))
    assert len(controlled) == 162 and len(infinite) == 36 and len(remaining) == 450
    assert {tuple(s) for s in data['remaining_shapes']} == remaining
    observed_controlled = [(tuple(x['shape']), h['N'], tuple(h['target'])) for x in data['controlled']
                           if x['kind'] == 'finite_via_C374' for h in x['complete_hits']]
    assert set(observed_controlled) == set(controlled) and len(observed_controlled) == 162
    assert {(tuple(x['shape']), x['right_block_c_exponent']) for x in data['controlled']
            if x['kind'] == 'all_integer_N'} == set(infinite)

    blocks = {(q, m, r): pmat(pmat(L[q], diagonal(m)), L[r])
              for q, m, r in product(LETTERS, range(3), LETTERS)}
    jet_keys, required, unresolved = set(), {(s, n) for s in remaining for n in range(-2, 3)}, []
    bound_discrepancies, independent_lower = [], {}
    diagonals = {(neg, n): diagonal(n, neg) for neg, period in ((False, 12), (True, 4)) for n in range(3, 3+period)}
    for rec in data['records']:
        limit()
        p, q, m, r = shape = tuple(rec['shape'])
        neg, residue = rec['negative'], rec['residue']
        period = 4 if neg else 12
        key = shape, neg, residue
        assert shape in remaining and key not in jet_keys and rec['period'] == period and 0 <= residue < period
        jet_keys.add(key)
        n = next(n for n in range(3, 3+period) if n % period == residue)
        polynomial = pmat(pmat(L[p], diagonals[neg, n]), blocks[q, m, r])
        groups = [[], [], []]
        for place, i, j in product(range(3), repeat=3):
            if i == j:
                continue
            root = FI[W[place]]
            jet = [FM[hasse(polynomial[i][j], root, k)][fp(root, k)] for k in range(3)]
            category = 1 if i == place else 2 if j == place else 0
            groups[category].append([place, i, j, jet])
        assert groups == rec['entries']
        vals = [[next((i for i, v in enumerate(e[3]) if v), 3) for e in g] for g in groups]
        minima = [min(v) for v in vals]
        assert minima == rec['valuation_minima']
        gamma = gamma_of(p+q+r)
        delta = gamma ^ fp(gamma, 2) ^ fp(gamma, 4)
        assert delta == rec['target_trace'] and rec['target_kind'] == ('cyclic' if gamma == 1 else 'transverse')
        candidates = []
        if gamma == 1:
            assert any(v < 3 for v in minima)
            decision = 'excluded'
        elif any(len(set(v)) > 1 for v in vals):
            decision = 'excluded'
        elif all(v < 3 for v in minima):
            total = sum(minima)-m-2
            candidates = ([total//2] if total % 2 == 0 else []) if neg else [total]
            decision = 'finite_norm'
        elif minima[1] < 3 and minima[2] < 3:
            bound = 2*(minima[1]+minima[2])+delta-m-2
            bound = bound//2 if neg else bound
            candidates = list(range(3, bound+1))
            assert bound == rec['magnitude_upper_bound']
            decision = 'finite_diagonal_bound'
        else:
            assert minima[0] < 3 and (minima[1] < 3) != (minima[2] < 3)
            decision = 'unresolved_valuation'
            h = minima[0]
            slope = 2 if neg else 1
            side = 1 if minima[1] < 3 else 2
            fixed = minima[side]-h
            moving = m+2-3*h-fixed
            low = next(t for t in range(3, 30) if slope*t+moving+h >= 3)
            coords = rec['necessary_target_coordinates']
            independent_lower[key] = low
            if coords['minimum_parameter'] != low:
                bound_discrepancies.append({'shape': shape, 'negative': neg, 'residue': residue,
                    'category_minima': minima, 'recorded_minimum': coords['minimum_parameter'],
                    'valuation_implied_minimum': low})
            assert coords['left_c_exponent_affine'] == ([0, fixed] if side == 1 else [slope, moving])
            assert coords['right_c_exponent_affine'] == ([slope, moving] if side == 1 else [0, fixed])
            assert coords['original_central_exponent_affine'] == ([-1, h] if neg else [0, h])
            assert ALPHA[coords['representative']] == gamma
            unresolved.append({k: v for k, v in rec.items() if k != 'entries'})
        candidates = [t for t in candidates if t >= 3 and t % period == residue]
        assert rec['decision'] == decision and rec['candidate_magnitudes'] == candidates
        required.update((shape, -t if neg else t) for t in candidates)
    assert jet_keys == {(s, neg, r) for s in remaining for neg, period in ((False, 12), (True, 4)) for r in range(period)}
    assert unresolved == data['unresolved'] and len(unresolved) == 387
    assert len(required) == 2256

    finite, checked = [], set()
    for rec in data['finite_checks']:
        limit()
        p, q, m, r = shape = tuple(rec['shape'])
        n = rec['N']
        assert (shape, n) not in checked
        checked.add((shape, n))
        gamma = gamma_of(p+q+r)
        base = n if n >= 0 else -2*n
        expected = target_list(base+m+(3 if gamma == 1 else 2), gamma)
        actual = [(t['central_exponent_after_clearing'], *t['target']) for t in rec['trials']]
        assert actual == expected
        left = normal(p+cw(n)+q+cw(m)+r)
        assert left == rec['left_normal_form']
        for trial in rec['trials']:
            target = tuple(trial['target'])
            right = normal(target_word(target))
            assert right == trial['right_normal_form'] and (left == right) == trial['equal']
            if left == right:
                finite.append((shape, n, target))
    assert checked == required and len(finite) == 150
    assert finite == [(tuple(h['shape']), h['N'], tuple(h['target'])) for h in data['finite_hits']]

    # Independent full rational matrices; no adjugate formula is used to invert.
    ainv = {t: inverse(RL[t]) for t in LETTERS}
    binv = {}
    for block in {tuple(rec['shape'][1:]) for rec in unresolved}:
        limit()
        binv[block] = inverse(rational(blocks[block]))
    for t, matrix in result['fixed_letter_matrices'].items():
        assert matrix == [[list(v) for v in row] for row in L[t]]
    for item in result['right_block_matrices']:
        key = tuple(item['block'])
        matrix = [[tuple(v) for v in row] for row in item['matrix']]
        adjugate = [[tuple(v) for v in row] for row in item['adjugate']]
        assert matrix == blocks[key]
        target = [[pp(S, key[1]+2) if i == j else Z for j in range(3)] for i in range(3)]
        assert pmat(matrix, adjugate) == target == pmat(adjugate, matrix)
    decisions, formulas, exact_rejections = Counter(), Counter(), []
    for index, (rec, certificate) in enumerate(zip(unresolved, result['class_results'], strict=True)):
        limit()
        p, q, m, r = shape = tuple(rec['shape'])
        neg, coords = rec['negative'], rec['necessary_target_coordinates']
        li, ri = coords['left_c_exponent_affine'], coords['right_c_exponent_affine']
        left = li[0] != 0
        h = coords['original_central_exponent_affine'][1]
        label = coords['representative']
        formula = (25 if left else 26) if neg else (23 if left else 24)
        formulas[formula] += 1
        assert certificate['source_unresolved_index'] == index and certificate['formula'] == formula
        assert certificate['shape'] == rec['shape'] and certificate['negative'] == neg
        assert certificate['residue'] == rec['residue'] and certificate['period'] == rec['period']
        assert certificate['target_coordinates'] == coords
        B = blocks[q, m, r]
        is_diagonal = all(not B[i][j] for i, j in product(range(3), repeat=2) if i != j)
        assert certificate['B_is_exactly_diagonal'] == is_diagonal
        if not neg and not left:
            assert not is_diagonal
        if left:
            T = rmat(rmat(rmat(qrat(li[1]), RL[label]), qrat(ri[1])), binv[q, m, r])
            coefficient = L[p]
        else:
            T = rmat(rmat(rmat(ainv[p], qrat(li[1])), RL[label]), qrat(ri[1]))
            coefficient = B
        T = [[rm(rp(S, h), v) for v in row] for row in T]
        u, v = certificate['selected_entry']
        C = coefficient[u][v]
        assert C and (neg and not left or u != v)
        assert list(C) == certificate['coefficient']
        expr = certificate['fixed_entry']
        represented = rm(rm(rat(expr['numerator']), rp(S, expr['S_exponent'])), rp(DS[expr['d_index']], expr['d_exponent']))
        assert represented == T[u][v]
        vector = [0, 0, 0] if not neg else [1, 1, 1]
        vector[u] += (-1 if left else 1) if not neg else (-2 if left else -1)
        vector[v] += (1 if left else -1) if not neg else (-1 if left else -2)
        assert vector == certificate['factor_cyclic_divisor']
        place = certificate['selected_place']
        assert vector[place] != 0
        if T[u][v] == RZ:
            decision = 'excluded_zero_fixed_entry'
        else:
            oc = valuation(C, place)
            ot = valuation(T[u][v][0], place)-valuation(T[u][v][1], place)
            num, den = ot-oc, vector[place]
            assert certificate['coefficient_order'] == oc and certificate['fixed_entry_order'] == ot
            assert certificate['parameter_fraction'] == [num, den]
            if num % den:
                decision = 'excluded_noninteger_parameter'
            else:
                t = num//den
                assert certificate['necessary_parameter'] == t
                true_minimum = independent_lower[shape, neg, rec['residue']]
                if t < true_minimum or t % rec['period'] != rec['residue']:
                    decision = 'excluded_parameter_range_or_residue'
                else:
                    n = -t if neg else t
                    target = (li[0]*t+li[1], label, ri[0]*t+ri[1])
                    lw, rw = normal(p+cw(n)+q+cw(m)+r), normal(target_word(target))
                    assert certificate['candidate_N'] == n and certificate['candidate_target'] == list(target)
                    assert certificate['word_comparison'] == {'left_normal_form': lw, 'right_normal_form': rw, 'equal': lw == rw}
                    assert lw != rw
                    decision = 'excluded_actual_words'
                    exact_rejections.append((shape, n, lw, target, rw))
        assert certificate['decision'] == decision
        decisions[decision] += 1
    assert decisions == {'excluded_parameter_range_or_residue': 366, 'excluded_zero_fixed_entry': 18, 'excluded_actual_words': 3}
    assert formulas == {23: 153, 24: 90, 25: 24, 26: 120}
    assert result['new_finite_hits'] == result['new_infinite_families'] == result['unprocessed_unresolved_indices'] == []

    all_finite = controlled+finite
    table = {(s, n): t for s, n, t in all_finite}
    assert len(table) == len(all_finite) == 312
    assert table == {(tuple(h['shape']), h['N']): tuple(h['target']) for h in result['complete_finite_returns']}
    counts = Counter(s for s, n, t in all_finite)
    assert Counter(counts.values()) == {1: 258, 2: 27}
    assert Counter(n for s, n, t in all_finite) == {-2: 6, -1: 18, 0: 135, 1: 102, 2: 39, 3: 12}
    assert Counter(t[0] for s, n, t in all_finite if not t[1]) == {0: 15, -1: 6, -2: 6}
    transverse = [t for s, n, t in all_finite if t[1]]
    assert len(transverse) == 285 and (min(t[0] for t in transverse), max(t[0] for t in transverse), min(t[2] for t in transverse), max(t[2] for t in transverse)) == (-2, 2, -3, 2)
    assert result['canonical_shape_counts'] == {'all_integer': 36, 'finite_nonempty': 285, 'empty': 327}
    assert {(tuple(h['shape']), h['right_block_c_exponent']) for h in result['accepted_all_integer_families']} == set(infinite)

    signed_table, signed_families, signed_empty = {}, {}, set()
    infinite_map = dict(infinite)
    def convert(t):
        return (0, t, 0) if t.islower() else INV[t]
    for p, q, r in product(LETTERS+LETTERS.upper(), repeat=3):
        lp, p0, rp0 = convert(p)
        lq, q0, rq = convert(q)
        lr, r0, rr = convert(r)
        shape = p0, q0, rq+lr, r0
        shift = rp0+lq
        if shape in infinite_map:
            signed_families[p, q, r] = (lp, p0, shift+infinite_map[shape]+rr)
        elif shape in counts:
            for s, n, target in all_finite:
                if s != shape:
                    continue
                i, u, j = target
                newtarget = (lp+i, u, j+rr) if u else (lp+i+rr, '', 0)
                signed_table[(p, q, r), n-shift] = newtarget
                assert normal(p+cw(n-shift)+q+r) == normal(target_word(newtarget))
                # The other placement follows by inversion, including its representative shifts.
                if u:
                    a, u0, b = INV[u.upper()]
                    inverse_target = (a-newtarget[2], u0, b-newtarget[0])
                else:
                    inverse_target = (-newtarget[0], '', 0)
                assert normal(r.swapcase()+q.swapcase()+cw(shift-n)+p.swapcase()) == normal(target_word(inverse_target))
        else:
            signed_empty.add((p, q, r))
    assert signed_table == {(tuple(h['signed_shape']), h['n']): tuple(h['target']) for h in result['signed_finite_returns']}
    assert signed_families == {tuple(h['signed_shape']): (h['left_c_exponent'], h['target_rep'], h['right_c_exponent_affine'][1]) for h in result['signed_all_integer_families']}
    assert all(h['right_c_exponent_affine'][0] == 1 for h in result['signed_all_integer_families'])
    assert signed_empty == {tuple(s) for s in result['signed_shapes_without_returns']}
    assert (len(signed_table), len({s for s, n in signed_table}), len(signed_families), len(signed_empty)) == (996, 888, 216, 624)
    assert Counter(n for s, n in signed_table) == {-3: 9, -2: 48, -1: 210, 0: 474, 1: 174, 2: 69, 3: 12}
    assert Counter(t[0] for t in signed_table.values() if not t[1]) == {-2: 3, -1: 24, 0: 54, 1: 21, 2: 6}
    assert Counter((i, b) for i, t, b in signed_families.values()) == {(0, 0): 81, (0, -1): 18, (0, 1): 54, (1, 0): 36, (1, -1): 9, (1, 1): 9, (0, 2): 9}
    transverse = [t for t in signed_table.values() if t[1]]
    assert len(transverse) == 888 and (min(t[0] for t in transverse), max(t[0] for t in transverse), min(t[2] for t in transverse), max(t[2] for t in transverse)) == (-2, 3, -3, 3)
    limit()
    summary = {'status': 'complete_independent_check_with_bound_discrepancies' if bound_discrepancies else 'complete_independent_finite_check',
               'lower_bound_discrepancies': bound_discrepancies, 'normalizer_rules': 98,
               'joined_critical_pairs': critical, 'reconstructed_jet_records': len(jet_keys),
               'exhaustive_finite_checks': len(checked), 'rational_entry_classes': len(unresolved),
               'class_decisions': dict(decisions), 'class_formulas': dict(formulas),
               'rejected_word_candidates': exact_rejections, 'canonical_finite_returns': len(table),
               'canonical_infinite_families': len(infinite), 'signed_finite_returns': len(signed_table),
               'signed_finite_shapes': 888, 'signed_infinite_families': len(signed_families),
               'signed_empty_shapes': len(signed_empty), 'elapsed_seconds': time.monotonic()-start,
               'limit': 'Finite evidence only; all-parameter deductions and accepted interfaces are reviewed in R.'}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temporary = args.output.with_suffix('.partial')
    temporary.write_text(json.dumps(summary, indent=2)+'\n', encoding='utf-8')
    temporary.replace(args.output)
    console = {k: v for k, v in summary.items() if k != 'lower_bound_discrepancies'}
    console['lower_bound_discrepancy_count'] = len(bound_discrepancies)
    print(json.dumps(console, indent=2))


if __name__ == '__main__':
    main()

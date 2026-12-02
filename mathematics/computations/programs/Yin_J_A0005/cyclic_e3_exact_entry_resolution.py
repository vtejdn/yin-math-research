"""Exact rational-entry resolution of the 387 recorded E3 affine classes.

No jet order or word range is enlarged. Fixed polynomial numerators and exact
linear-factor orders give at most one candidate per nonconstant entry equation.
The positive-right diagonal branch is checked as a whole rational matrix.
"""
import argparse
from collections import Counter
import importlib.util
import json
from pathlib import Path
import time


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


F = load('e3_exact_field', 'cyclic_laurent_probe.py')
WORDS = load('e3_exact_words', 'verify.py')
MUL = [[F.mul(a, b) for b in range(64)] for a in range(64)]
ZERO, ONE = (), (1,)


def trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return tuple(p)


def add(a, b):
    out = list(a) + [0] * max(0, len(b)-len(a))
    for i, x in enumerate(b):
        out[i] ^= x
    return trim(out)


def mul(a, b):
    if not a or not b:
        return ZERO
    out = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] ^= MUL[x][y]
    return trim(out)


def power(p, n):
    assert n >= 0
    out = ONE
    while n:
        if n & 1:
            out = mul(out, p)
        p = mul(p, p)
        n >>= 1
    return out


def psum(values):
    out = ZERO
    for value in values:
        out = add(out, value)
    return out


def mm(a, b):
    return [[psum(mul(a[i][k], b[k][j]) for k in range(3))
             for j in range(3)] for i in range(3)]


def adj(a):
    out = []
    for i in range(3):
        row = []
        for j in range(3):
            rows = [k for k in range(3) if k != j]
            cols = [k for k in range(3) if k != i]
            row.append(add(mul(a[rows[0]][cols[0]], a[rows[1]][cols[1]]),
                           mul(a[rows[0]][cols[1]], a[rows[1]][cols[0]])))
        out.append(row)
    return out


def eval_poly(p, root):
    out = 0
    for coefficient in reversed(p):
        out = MUL[out][root] ^ coefficient
    return out


def order(p, place):
    assert p
    root = F.power(F.power(8, place), 62)
    value = 0
    while eval_poly(p, root) == 0:
        q = [0] * (len(p)-1)
        q[-1] = p[-1]
        for j in range(len(p)-2, 0, -1):
            q[j-1] = p[j] ^ MUL[root][q[j]]
        assert p[0] ^ MUL[root][q[0]] == 0
        p = trim(q)
        value += 1
    return value


def letter_matrix(alpha):
    conjugates = [alpha, F.power(alpha, 4), F.power(alpha, 2)]
    result = []
    for i in range(3):
        row = []
        for j in range(3):
            value = 0
            for k in range(3):
                value ^= MUL[conjugates[k]][F.power(8, ((i-j)*k) % 3)]
            row.append(trim([value, F.power(8, i)]) if i == j else trim([value]))
        result.append(row)
    return result


LETTERS = 'abdefg'
INVERSE_LETTERS = {'A':(1,'b',0),'B':(0,'a',1),'D':(0,'g',1),
                   'E':(0,'f',1),'F':(1,'e',0),'G':(1,'d',0)}
ALPHA = dict(zip(LETTERS, [F.power(2, e) for e in (4,3,5,6,1,2)]))
L = {letter: letter_matrix(alpha) for letter, alpha in ALPHA.items()}
ADJ_L = {letter: adj(matrix) for letter, matrix in L.items()}
DS = [(1, F.power(8, i)) for i in range(3)]
S = psum([])
S = mul(mul(DS[0], DS[1]), DS[2])
assert S == (1,0,0,1)
COMPLEMENT = [mul(DS[(i+1) % 3], DS[(i+2) % 3]) for i in range(3)]


def diagonal(n):
    return [[power(DS[i], n) if i == j else ZERO for j in range(3)] for i in range(3)]


def verify_adjugate(matrix, adjugate, exponent):
    expected = [[power(S, exponent) if i == j else ZERO for j in range(3)] for i in range(3)]
    assert mm(matrix, adjugate) == expected
    assert mm(adjugate, matrix) == expected


def cw(n):
    return 'c'*n if n >= 0 else 'C'*(-n)


def actual_match(shape, N, target):
    p,q,m,r = shape
    left = WORDS.normal_form(p+cw(N)+q+cw(m)+r)
    right = WORDS.normal_form(cw(target[0])+target[1]+cw(target[2]))
    return {'left_normal_form': left, 'right_normal_form': right, 'equal': left == right}


def source_audit(data):
    assert data['status'] == 'complete_bounded_pass'
    assert len(data['controlled']) == 198 and len(data['remaining_shapes']) == 450
    assert len(data['records']) == 7200 and len(data['finite_checks']) == 2256
    assert len(data['finite_hits']) == 150 and len(data['unresolved']) == 387
    assert len({tuple(s) for s in data['remaining_shapes']}) == 450
    keys = set()
    unfinished = []
    expected_finite_keys = {(tuple(shape),N) for shape in data['remaining_shapes'] for N in range(-2,3)}
    for rec in data['records']:
        key = (tuple(rec['shape']), rec['negative'], rec['residue'])
        assert key not in keys
        keys.add(key)
        assert rec['period'] == (4 if rec['negative'] else 12)
        assert 0 <= rec['residue'] < rec['period']
        values = [[next((k for k,x in enumerate(e[3]) if x), 3) for e in group]
                  for group in rec['entries']]
        minima = [min(v) for v in values]
        assert minima == rec['valuation_minima']
        p,q,m,r = rec['shape']
        gamma = MUL[MUL[ALPHA[p]][ALPHA[q]]][ALPHA[r]]
        trace = gamma ^ F.power(gamma,2) ^ F.power(gamma,4)
        assert rec['target_trace'] == trace
        assert rec['target_kind'] == ('cyclic' if gamma==1 else 'transverse')
        candidates = []
        if gamma == 1:
            expected_decision = 'excluded' if any(v<3 for v in minima) else 'unresolved_cyclic'
        elif any(min(v)!=max(v) for v in values):
            expected_decision = 'excluded'
        elif all(v<3 for v in minima):
            total = sum(minima)-m-2
            if rec['negative']:
                candidates = [total//2] if total%2==0 else []
            else:
                candidates = [total]
            expected_decision = 'finite_norm'
        elif minima[1]<3 and minima[2]<3:
            bound = 2*(minima[1]+minima[2])+trace-m-2
            if rec['negative']:
                bound //= 2
            candidates = list(range(3,bound+1))
            expected_decision = 'finite_diagonal_bound'
        else:
            expected_decision = 'unresolved_valuation'
        candidates = [t for t in candidates if t>=3 and t%rec['period']==rec['residue']]
        assert expected_decision == rec['decision'] and candidates == rec['candidate_magnitudes']
        expected_finite_keys.update((tuple(rec['shape']),-t if rec['negative'] else t) for t in candidates)
        if rec['decision'].startswith('unresolved'):
            assert expected_decision == 'unresolved_valuation' and minima[0]<3
            slope = 2 if rec['negative'] else 1
            h = minima[0]
            if minima[1]<3:
                left = [0,minima[1]-h]
                right = [slope,m+2-3*h-left[1]]
                # Bound the hidden category valuation, not its target exponent.
                hidden_constant = m+2-h-minima[1]
            else:
                right = [0,minima[2]-h]
                left = [slope,m+2-3*h-right[1]]
                hidden_constant = m+2-h-minima[2]
            coords = rec['necessary_target_coordinates']
            assert coords['left_c_exponent_affine'] == left
            assert coords['right_c_exponent_affine'] == right
            assert coords['minimum_parameter'] == max(3,-(-(3-hidden_constant)//slope))
            assert coords['original_central_exponent_affine'] == ([-1,h] if rec['negative'] else [0,h])
            assert ALPHA[coords['representative']] == gamma
            unfinished.append({k:v for k,v in rec.items() if k != 'entries'})
    assert unfinished == data['unresolved']
    for shape in data['remaining_shapes']:
        assert all((tuple(shape), sign, residue) in keys
                   for sign, period in ((False,12),(True,4)) for residue in range(period))
    recovered_hits = []
    finite_keys = set()
    for rec in data['finite_checks']:
        key = (tuple(rec['shape']), rec['N'])
        assert key not in finite_keys
        finite_keys.add(key)
        p,q,m,r = rec['shape']
        left = WORDS.normal_form(p+cw(rec['N'])+q+cw(m)+r)
        assert left == rec['left_normal_form']
        for trial in rec['trials']:
            i,t,j = trial['target']
            right = WORDS.normal_form(cw(i)+t+cw(j))
            assert right == trial['right_normal_form']
            assert (left == right) == trial['equal']
            if trial['equal']:
                recovered_hits.append({'shape':rec['shape'],'N':rec['N'],'target':trial['target']})
    assert recovered_hits == data['finite_hits']
    assert finite_keys == expected_finite_keys
    controlled_finite = []
    infinite = []
    for rec in data['controlled']:
        if rec['kind'] == 'all_integer_N':
            infinite.append(rec)
        else:
            for hit in rec['complete_hits']:
                assert actual_match(rec['shape'],hit['N'],hit['target'])['equal']
                controlled_finite.append({'shape':rec['shape'],**hit})
    assert len(infinite) == 36 and len(controlled_finite) == 162
    return controlled_finite, infinite


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--seconds', type=float, default=120)
    parser.add_argument('--input', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    output_dir = Path(__file__).resolve().parents[2]/'outputs'/Path(__file__).resolve().parent.name
    source = args.input or output_dir/'cyclic_e3_return_probe.json'
    start = time.monotonic()
    data = json.loads(source.read_text(encoding='utf-8'))
    controlled_finite, old_infinite = source_audit(data)
    for letter in LETTERS:
        verify_adjugate(L[letter], ADJ_L[letter], 1)
    blocks, block_adjs = {}, {}
    for rec in data['unresolved']:
        _,q,m,r = rec['shape']
        key = (q,m,r)
        if key not in blocks:
            B = mm(mm(L[q], diagonal(m)), L[r])
            blocks[key] = B
            block_adjs[key] = adj(B)
            verify_adjugate(B, block_adjs[key], m+2)

    def fixed_entry(shape, target_letter, affine_left, h0, moving_offset, fixed_exponent, u, v):
        p,q,m,r = shape
        target = L[target_letter]
        if affine_left:
            right = block_adjs[q,m,r]
            terms = [mul(target[u][z],right[z][v]) for z in range(3)]
            S_exponent = h0-(m+2)+min(fixed_exponent,0)
            d_index = u
        else:
            left = ADJ_L[p]
            terms = [mul(left[u][z],target[z][v]) for z in range(3)]
            S_exponent = h0-1+min(fixed_exponent,0)
            d_index = v
        weights = [power(DS[z],fixed_exponent) if fixed_exponent >= 0
                   else power(COMPLEMENT[z],-fixed_exponent) for z in range(3)]
        numerator = psum(mul(term,weight) for term,weight in zip(terms,weights))
        return {'numerator':numerator,'S_exponent':S_exponent,
                'd_index':d_index,'d_exponent':moving_offset}

    def fixed_equals(poly, expression):
        numerator, se, di, de = (expression[k] for k in ('numerator','S_exponent','d_index','d_exponent'))
        lhs = mul(mul(numerator,power(S,max(se,0))),power(DS[di],max(de,0)))
        rhs = mul(mul(poly,power(S,max(-se,0))),power(DS[di],max(-de,0)))
        return lhs == rhs

    results, new_hits, new_infinite = [], [], []
    stopped = False
    for index, rec in enumerate(data['unresolved']):
        if time.monotonic()-start > args.seconds:
            stopped = True
            break
        shape = rec['shape']
        p,q,m,r = shape
        coordinates = rec['necessary_target_coordinates']
        li,ri = coordinates['left_c_exponent_affine'],coordinates['right_c_exponent_affine']
        neg = rec['negative']
        slope = 2 if neg else 1
        assert sorted([li[0],ri[0]]) == [0,slope]
        affine_left = li[0] == slope
        h0 = coordinates['original_central_exponent_affine'][1]
        assert coordinates['original_central_exponent_affine'][0] == (-1 if neg else 0)
        assert h0 == rec['valuation_minima'][0]
        b, fixed = (li[1],ri[1]) if affine_left else (ri[1],li[1])
        label = coordinates['representative']
        coefficient_matrix = L[p] if affine_left else blocks[q,m,r]
        B_diagonal = all(not blocks[q,m,r][i][j] for i in range(3) for j in range(3) if i != j)
        result = {'source_unresolved_index':index,'shape':shape,'negative':neg,
                  'residue':rec['residue'],'period':rec['period'],
                  'target_coordinates':coordinates,'formula':25 if neg and affine_left else
                  26 if neg else 23 if affine_left else 24,'B_is_exactly_diagonal':B_diagonal}
        if not neg and not affine_left and B_diagonal:
            comparisons = []
            for u in range(3):
                for v in range(3):
                    expr = fixed_entry(shape,label,False,h0,b,fixed,u,v)
                    comparisons.append({'row':u,'column':v,'fixed_entry':expr,
                                        'equals_B_entry':fixed_equals(coefficient_matrix[u][v],expr)})
            equal = all(c['equals_B_entry'] for c in comparisons)
            result.update({'decision':'all_integer_family' if equal else 'excluded_diagonal_matrix',
                           'whole_matrix_comparison':comparisons})
            if equal:
                family = {'shape':shape,'target_rep':label,
                          'left_c_exponent_affine':li,'right_c_exponent_affine':ri,
                          'parameter':'N','domain':'all integers','source_unresolved_index':index}
                new_infinite.append(family)
            results.append(result)
            continue
        entries = [(u,v) for u in range(3) for v in range(3)
                   if coefficient_matrix[u][v] and (neg and not affine_left or u != v)]
        assert entries
        u,v = entries[0]
        C = coefficient_matrix[u][v]
        expr = fixed_entry(shape,label,affine_left,h0,b,fixed,u,v)
        divisor = [0,0,0]
        if not neg:
            divisor[u] = -1 if affine_left else 1
            divisor[v] = 1 if affine_left else -1
        else:
            divisor = [1,1,1]
            divisor[u] -= 2 if affine_left else 1
            divisor[v] -= 1 if affine_left else 2
        place = next(i for i,d in enumerate(divisor) if d)
        result.update({'selected_entry':[u,v],'coefficient':C,'fixed_entry':expr,
                       'factor_cyclic_divisor':divisor,'selected_place':place})
        if not expr['numerator']:
            result['decision'] = 'excluded_zero_fixed_entry'
            results.append(result)
            continue
        ord_C = order(C,place)
        ord_T = order(expr['numerator'],place)+expr['S_exponent']+(expr['d_exponent'] if expr['d_index']==place else 0)
        numerator, denominator = ord_T-ord_C,divisor[place]
        result.update({'coefficient_order':ord_C,'fixed_entry_order':ord_T,
                       'parameter_fraction':[numerator,denominator]})
        if numerator % denominator:
            result['decision'] = 'excluded_noninteger_parameter'
        else:
            candidate = numerator//denominator
            result['necessary_parameter'] = candidate
            if candidate < coordinates['minimum_parameter'] or candidate % rec['period'] != rec['residue']:
                result['decision'] = 'excluded_parameter_range_or_residue'
            else:
                N = -candidate if neg else candidate
                target = [li[0]*candidate+li[1],label,ri[0]*candidate+ri[1]]
                comparison = actual_match(shape,N,target)
                result.update({'candidate_N':N,'candidate_target':target,'word_comparison':comparison})
                result['decision'] = 'finite_return' if comparison['equal'] else 'excluded_actual_words'
                if comparison['equal']:
                    new_hits.append({'shape':shape,'N':N,'target':target})
        results.append(result)
    all_finite = controlled_finite + data['finite_hits'] + new_hits
    unique_finite = {}
    for hit in all_finite:
        key = (tuple(hit['shape']),hit['N'])
        if key in unique_finite:
            assert unique_finite[key]['target'] == hit['target']
        unique_finite[key] = hit
    full_finite = list(unique_finite.values())
    extrema = {axis:{'min':min(h['target'][position] for h in full_finite),
                     'max':max(h['target'][position] for h in full_finite)}
               for axis,position in (('left',0),('right',2))}
    all_shapes = {(p,q,m,r) for p in LETTERS for q in LETTERS for m in range(3) for r in LETTERS}
    assert {tuple(s) for s in data['remaining_shapes']} | {tuple(c['shape']) for c in data['controlled']} == all_shapes
    complete = not stopped and len(results)==387
    finite_by_shape = {}
    for hit in full_finite:
        finite_by_shape.setdefault(tuple(hit['shape']),[]).append(hit)
    infinite_by_shape = {tuple(f['shape']):f for f in old_infinite}
    assert not (set(finite_by_shape) & set(infinite_by_shape))
    signed_finite, signed_infinite, signed_empty = [], [], []
    if complete and not new_infinite:
        def signed_letter(letter):
            return (0,letter,0) if letter in LETTERS else INVERSE_LETTERS[letter]
        signed = LETTERS + LETTERS.upper()
        for p in signed:
            lp,p0,rp = signed_letter(p)
            for q in signed:
                lq,q0,rq = signed_letter(q)
                for r in signed:
                    lr,r0,rr = signed_letter(r)
                    shift, m = rp+lq,rq+lr
                    canonical = (p0,q0,m,r0)
                    if canonical in infinite_by_shape:
                        family = infinite_by_shape[canonical]
                        signed_infinite.append({'signed_shape':[p,q,r],
                            'left_c_exponent':lp,'target_rep':p0,
                            'right_c_exponent_affine':[1,shift+family['right_block_c_exponent']+rr]})
                    elif canonical in finite_by_shape:
                        for hit in finite_by_shape[canonical]:
                            i,t,j = hit['target']
                            target = [i+lp,t,j+rr] if t else [i+lp+rr,'',0]
                            n = hit['N']-shift
                            lhs = WORDS.normal_form(p+cw(n)+q+r)
                            rhs = WORDS.normal_form(cw(target[0])+target[1]+cw(target[2]))
                            assert lhs == rhs
                            signed_finite.append({'signed_shape':[p,q,r],'n':n,'target':target})
                    else:
                        signed_empty.append([p,q,r])
        assert len({tuple(x['signed_shape']) for x in signed_finite})+len(signed_infinite)+len(signed_empty)==12**3
    result = {'status':'complete_exact_resolution' if complete else 'resource_stop',
              'source_input':str(source),'source_counts':{'records':7200,'finite_checks':2256,
                'controlled':198,'remaining_shapes':450,'unresolved':387,'old_finite_hits':150},
              'source_audit':'all records covered; every old finite comparison reconstructed',
              'fixed_letter_matrices':L,'right_block_matrices':[
                  {'block':key,'matrix':value,'adjugate':block_adjs[key]}
                  for key,value in blocks.items()],
              'class_results':results,'new_finite_hits':new_hits,'new_infinite_families':new_infinite,
              'complete_finite_returns':full_finite,'accepted_all_integer_families':old_infinite,
              'canonical_shape_counts':{'all_integer':len(old_infinite),
                  'finite_nonempty':len(finite_by_shape),'empty':len(all_shapes-set(finite_by_shape)-set(infinite_by_shape))},
              'signed_finite_returns':signed_finite,'signed_all_integer_families':signed_infinite,
              'signed_shapes_without_returns':signed_empty,
              'finite_coordinate_extrema':extrema,
              'unprocessed_unresolved_indices':list(range(len(results),387)),
              'elapsed_seconds':time.monotonic()-start}
    output = args.output or output_dir/'cyclic_e3_exact_entry_resolution.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,separators=(',',':'))+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'processed_classes':len(results),
                      'decisions':dict(Counter(r['decision'] for r in results)),
                      'positive_right_diagonal_classes':sum(r['formula']==24 and r['B_is_exactly_diagonal'] for r in results),
                      'new_finite_hits':new_hits,'new_infinite_families':len(new_infinite),
                      'complete_finite_returns':len(full_finite),
                      'accepted_all_integer_families':len(old_infinite),
                      'signed_finite_returns':len(signed_finite),'signed_all_integer_families':len(signed_infinite),
                      'signed_shapes_without_returns':len(signed_empty),
                      'finite_coordinate_extrema':extrema,'elapsed_seconds':result['elapsed_seconds']},indent=2))


if __name__ == '__main__':
    main()

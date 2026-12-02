"""Bounded exact all-exponent return analysis for three transverse factors.

Reuses the accepted 33-entry C374 table, pure GF64 helpers, and exact normalizer.
Unbounded jet classes without a proved bound are retained as unresolved.
"""
import argparse
import importlib.util
import json
import time
from pathlib import Path


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


F = load('e3_return_field_helpers', 'cyclic_laurent_probe.py')
WORDS = load('e3_return_words', 'verify.py')
LETTERS = 'abdefg'
ALPHA = dict(zip(LETTERS, [F.power(2, e) for e in (4, 3, 5, 6, 1, 2)]))
LETTER_OF = {v: k for k, v in ALPHA.items()}
INV = {'a': (1, 'b', 0), 'b': (0, 'a', 1), 'd': (0, 'g', 1),
       'e': (0, 'f', 1), 'f': (1, 'e', 0), 'g': (1, 'd', 0)}
# Exact accepted C374 positive-endpoint table: n, p, q, left c exponent, representative, right exponent.
TABLE = [
 (0,'a','d',0,'g',1),(0,'d','a',0,'g',1),
 (0,'a','f',1,'d',0),(0,'e','e',1,'d',0),
 (0,'b','a',-1,'',0),(0,'d','g',-1,'',0),(0,'e','f',-1,'',0),
 (0,'b','b',1,'e',0),(0,'g','a',1,'e',0),
 (0,'b','f',0,'a',1),(0,'f','b',0,'a',1),
 (0,'b','g',-1,'d',-1),(0,'d','d',1,'b',0),(0,'f','g',1,'b',0),
 (0,'d','f',-1,'e',-1),(0,'e','a',-1,'b',-1),
 (0,'e','g',0,'f',1),(0,'g','e',0,'f',1),
 (1,'a','a',0,'f',-1),(1,'a','b',0,'',0),(1,'f','e',0,'',0),(1,'g','d',0,'',0),
 (1,'b','d',-1,'f',0),(1,'d','e',-1,'a',0),(1,'e','b',-1,'g',0),
 (1,'f','f',0,'g',-1),(1,'g','g',0,'a',-1),
 (2,'a','e',0,'b',0),(2,'a','f',-1,'d',-2),(2,'f','d',0,'e',0),
 (2,'f','g',-1,'b',-2),(2,'g','a',-1,'e',-2),(2,'g','b',0,'d',0)]
BASE = {(p,n,q): (a,r,b) for n,p,q,a,r,b in TABLE}


def cw(n):
    return 'c'*n if n >= 0 else 'C'*(-n)


def target_word(t):
    return cw(t[0])+t[1]+cw(t[2])


def outside(t, left, right):
    if not t[1]:
        return (t[0]+left+right, '', 0)
    return (t[0]+left, t[1], t[2]+right)


def inverse_target(t):
    if not t[1]:
        return (-t[0], '', 0)
    a,r,b = INV[t[1]]
    return (a-t[2],r,b-t[0])


def two_transverse(p, n, q):
    if n >= 0:
        return BASE.get((p,n,q))
    lq,q0,rq = INV[q]
    lp,p0,rp = INV[p]
    value = BASE.get((q0,-n+rq+lp,p0))
    return None if value is None else inverse_target(outside(value,lq,rp))


def psum(items):
    out = [0,0,0]
    for item in items:
        out = F.pa(out,item)
    return out


def mm(left,right):
    return [[psum(F.pm(left[i][k],right[k][j]) for k in range(3))
             for j in range(3)] for i in range(3)]


def pp(poly,n):
    out = [1,0,0]
    while n:
        if n&1:
            out = F.pm(out,poly)
        poly = F.pm(poly,poly)
        n >>= 1
    return out


def diagonal(n,place,negative=False):
    ds=[]
    for k in range(3):
        slope=F.power(8,(k-place)%3)
        ds.append([1^slope,slope,0])
    if negative:
        ds=[F.pm(ds[(k+1)%3],ds[(k+2)%3]) for k in range(3)]
    return [[pp(ds[i],n) if i==j else [0,0,0] for j in range(3)] for i in range(3)]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--seconds',type=float,default=120)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    start=time.monotonic()
    assert len(BASE)==33
    for n,p,q,a,r,b in TABLE:
        assert WORDS.normal_form(p+cw(n)+q)==WORDS.normal_form(cw(a)+r+cw(b))
    controlled=[]
    shapes=[]
    for p in LETTERS:
        for q in LETTERS:
            for m in range(3):
                for r in LETTERS:
                    block=BASE.get((q,m,r))
                    shape=[p,q,m,r]
                    if block is None:
                        shapes.append(shape)
                    elif not block[1]:
                        controlled.append({'shape':shape,'kind':'all_integer_N',
                                           'target_rep':p,'left_c_exponent':0,
                                           'right_c_exponent':'N+right_block_c_exponent',
                                           'right_block_c_exponent':block[0]})
                    else:
                        a,t,b=block
                        hits=[]
                        for e in range(-2,3):
                            value=two_transverse(p,e,t)
                            if value is not None:
                                target=outside(value,0,b)
                                N=e-a
                                assert WORDS.normal_form(p+cw(N)+q+cw(m)+r)==WORDS.normal_form(target_word(target))
                                hits.append({'N':N,'target':target})
                        controlled.append({'shape':shape,'kind':'finite_via_C374',
                                           'right_block_target':block,'complete_hits':hits})
    assert len(shapes)==450 and len(controlled)==198
    assert sum(c['kind']=='all_integer_N' for c in controlled)==36
    L={(p,place):F.transverse(ALPHA[p],place,2) for p in LETTERS for place in range(3)}
    R={(q,m,r,place):mm(mm(L[q,place],diagonal(m,place)),L[r,place])
       for q in LETTERS for m in range(3) for r in LETTERS for place in range(3)}
    diagonals={(negative,n,place):diagonal(n,place,negative)
               for negative,period in ((False,12),(True,4))
               for n in range(3,3+period) for place in range(3)}
    records=[]
    checks=[]
    unresolved=[]
    stopped=False
    checked=set()

    def finite_check(shape,N,reason):
        key=tuple(shape)+ (N,)
        if key in checked:
            return
        checked.add(key)
        p,q,m,r=shape
        gamma=F.mul(F.mul(ALPHA[p],ALPHA[q]),ALPHA[r])
        trace=gamma ^ F.power(gamma,2) ^ F.power(gamma,4)
        base=N if N>=0 else -2*N
        lhs=WORDS.normal_form(p+cw(N)+q+cw(m)+r)
        trials=[]
        if gamma==1:
            count=base+m+3
            targets=[(h,count-3*h,'',0) for h in range(count//2+1)]
        else:
            count=base+m+2
            targets=[(h,i,LETTER_OF[gamma],count-3*h-i)
                     for h in range((count+trace)//2+1)
                     for i in range(-h,count-2*h+1)]
        for h,i,t,j in targets:
            rhs=WORDS.normal_form(cw(i)+t+cw(j))
            trials.append({'central_exponent_after_clearing':h,'target':[i,t,j],
                           'right_normal_form':rhs,'equal':lhs==rhs})
        checks.append({'shape':shape,'N':N,'reason':reason,'left_normal_form':lhs,'trials':trials})

    for shape in shapes:
        p,q,m,r=shape
        gamma=F.mul(F.mul(ALPHA[p],ALPHA[q]),ALPHA[r])
        trace=gamma ^ F.power(gamma,2) ^ F.power(gamma,4)
        for negative,period in ((False,12),(True,4)):
            for n in range(3,3+period):
                if time.monotonic()-start>args.seconds:
                    stopped=True
                    break
                groups=[[],[],[]]
                for place in range(3):
                    matrix=mm(mm(L[p,place],diagonals[negative,n,place]),R[q,m,r,place])
                    for i in range(3):
                        for j in range(3):
                            if i==j:
                                continue
                            category=1 if i==place else 2 if j==place else 0
                            groups[category].append([place,i,j,matrix[i][j]])
                vals=[[next((k for k,x in enumerate(e[3]) if x),3) for e in group] for group in groups]
                minima=[min(v) for v in vals]
                known=all(v<3 for v in minima)
                consistent=all(min(v)==max(v) for v in vals)
                record={'shape':shape,'negative':negative,'residue':n%period,'period':period,
                        'entries':groups,'valuation_minima':minima,'target_trace':trace,
                        'target_kind':'cyclic' if gamma==1 else 'transverse','candidate_magnitudes':[]}
                candidates=[]
                if gamma==1:
                    decision='excluded' if any(v<3 for v in minima) else 'unresolved_cyclic'
                elif not consistent:
                    decision='excluded'
                elif known:
                    count=sum(minima)-m-2
                    if negative:
                        candidates=[count//2] if count%2==0 else []
                    else:
                        candidates=[count]
                    candidates=[k for k in candidates if k>=3 and k%period==n%period]
                    decision='finite_norm'
                elif minima[1]<3 and minima[2]<3:
                    upper=2*(minima[1]+minima[2])+trace-m-2
                    if negative:
                        upper//=2
                    candidates=[k for k in range(3,upper+1) if k%period==n%period]
                    decision='finite_diagonal_bound'
                    record['magnitude_upper_bound']=upper
                else:
                    decision='unresolved_valuation'
                record['decision']=decision
                record['candidate_magnitudes']=candidates
                if decision=='unresolved_valuation' and minima[0]<3:
                    h=minima[0]
                    slope=2 if negative else 1
                    if minima[1]<3 and minima[2]>=3:
                        fixed=minima[1]-h
                        left_affine=[0,fixed]
                        right_affine=[slope,m+2-3*h-fixed]
                        # The hidden category is h plus the target exponent.
                        hidden_constant=m+2-h-minima[1]
                    elif minima[2]<3 and minima[1]>=3:
                        fixed=minima[2]-h
                        left_affine=[slope,m+2-3*h-fixed]
                        right_affine=[0,fixed]
                        hidden_constant=m+2-h-minima[2]
                    else:
                        left_affine=right_affine=None
                    if left_affine is not None:
                        record['necessary_target_coordinates']={
                            'parameter':'k=-N' if negative else 'N',
                            'minimum_parameter':max(3,-(-(3-hidden_constant)//slope)),
                            'left_c_exponent_affine':left_affine,
                            'representative':LETTER_OF[gamma],
                            'right_c_exponent_affine':right_affine,
                            'original_central_exponent_affine':[-1,h] if negative else [0,h]}
                records.append(record)
                if decision.startswith('unresolved'):
                    unresolved.append({k:v for k,v in record.items() if k!='entries'})
                for k in candidates:
                    finite_check(shape,-k if negative else k,'proved_jet_bound')
            if stopped:
                break
        if stopped:
            break
        for N in range(-2,3):
            if time.monotonic()-start>args.seconds:
                stopped=True
                break
            finite_check(shape,N,'base_exception_range')
        WORDS.normal_form.cache_clear()
        if stopped:
            break
    hits=[{'shape':c['shape'],'N':c['N'],'target':t['target']}
          for c in checks for t in c['trials'] if t['equal']]
    if not stopped:
        assert len(records)==450*16
    result={'status':'resource_stop' if stopped else 'complete_bounded_pass',
            'jet_order':2,'controlled':controlled,'remaining_shapes':shapes,
            'records':records,'finite_checks':checks,'finite_hits':hits,
            'unresolved':unresolved,'elapsed_seconds':time.monotonic()-start}
    output=args.output or (Path(__file__).resolve().parents[2]/'outputs'/Path(__file__).resolve().parent.name/'cyclic_e3_return_probe.json')
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,separators=(',',':'))+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'controlled_shapes':len(controlled),
                      'all_integer_controlled_shapes':36,'remaining_shapes':len(shapes),
                      'jet_records':len(records),'finite_checks':len(checks),
                      'finite_hits':len(hits),'unresolved_classes':len(unresolved),
                      'elapsed_seconds':result['elapsed_seconds']},indent=2))


if __name__=='__main__':
    main()

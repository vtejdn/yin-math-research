"""Enumerate the strict-upper sufficient class of one fixed certificate.
No matching solver, search, new prime, or floating-point arithmetic is used.
"""
import argparse
import itertools
import json
from pathlib import Path
import time
from verify import mm, invertible, IDENTITY, shear

def main():
    home=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser()
    parser.add_argument("--seconds",type=float,default=120)
    parser.add_argument("--order-input",type=Path,default=home/"inputs"/"upper_order.json")
    parser.add_argument("--output",type=Path,
        default=home.parents[1]/"outputs"/home.name/"upper_label_class.json")
    args=parser.parse_args()
    if not 0<args.seconds<=120: raise SystemExit("Enumeration bound must be at most 120 seconds.")
    deadline=time.monotonic()+args.seconds
    order_input=json.loads(args.order_input.read_text(encoding="utf-8"))
    assert order_input["base_certificate"]=="trial1.json"
    base=json.loads((home/"inputs"/order_input["base_certificate"]).read_text(encoding="utf-8"))
    scope=base["scope"]; cert=base["certificate"]
    assert scope["vertices"]==168 and scope["cosets"]==42 and scope["root_order"]==514
    elems=[tuple(x) for x in itertools.product((0,1),repeat=9) if invertible(x)]
    assert len(elems)==168
    index={x:i for i,x in enumerate(elems)}
    kk=[tuple(IDENTITY[j]+(x if j==1 else y if j==2 else 0)
              for j in range(9)) for x in (0,1) for y in (0,1)]
    coset=[-1]*168; parity=[-1]*168; reps=[]
    for rep in elems:
        if coset[index[rep]]!=-1: continue
        j=len(reps); reps.append(rep)
        for k in kk:
            i=index[mm(k,rep)]
            assert coset[i]==-1
            coset[i]=j; parity[i]=k[2]
    assert [index[x] for x in reps]==scope["coset_representative_indices"]
    phase=[(2*coset[i]+257*parity[i])%514 for i in range(168)]
    weights=cert["weights"]; u=cert["row_potential"]; v=cert["col_potential"]
    match=cert["matching"]; inv=[0]*168
    assert sorted(match)==list(range(168))
    for r,c in enumerate(match): inv[c]=r
    order=order_input["row_order"]
    assert sorted(order)==list(range(168))
    pos={r:i for i,r in enumerate(order)}
    a=shear(0,2,1); b=shear(0,1,1); s=shear(1,0,1); t=shear(2,1,1)
    # Verify the unchanged endpoint and that every matched label is s.
    for r,c in enumerate(match):
        assert mm(s,elems[c])==elems[r]
    original_tight=0
    for q in (a,s,t):
        for col,x in enumerate(elems):
            row=index[mm(q,x)]
            exponent=weights[coset[col]]-weights[coset[row]]
            root=(phase[col]-phase[row])%514
            assert root!=0
            degree=max(0,exponent); adjusted=degree+u[row]+v[col]
            assert adjusted<=0
            if row==inv[col]: assert q==s and adjusted==0
            if adjusted==0:
                original_tight+=1
                assert pos[row]<=pos[inv[col]]
    assert original_tight==305
    records=[]; complete=True
    for qi,q in enumerate(elems):
        if time.monotonic()>deadline: complete=False; break
        nonzero=tight=0; failures=[]
        for col,x in enumerate(elems):
            row=index[mm(q,x)]
            exponent=weights[coset[col]]-weights[coset[row]]
            root=(phase[col]-phase[row])%514
            if exponent==0 and root==0: continue
            nonzero+=1
            adjusted=max(0,exponent)+u[row]+v[col]
            if adjusted>0:
                failures.append({"row":row,"column":col,"adjusted_degree":adjusted,
                                 "reason":"positive_degree"})
            elif adjusted==0:
                tight+=1
                if pos[row]>=pos[inv[col]]:
                    failures.append({"row":row,"column":col,"adjusted_degree":0,
                                     "reason":"not_strict_upper"})
        records.append({"index":qi,"matrix":list(q),"allowed":not failures,
                        "nonzero_positions":nonzero,"tight_positions":tight,
                        "violation_count":len(failures),
                        "first_violation":failures[0] if failures else None})
    allowed=[r for r in records if r["allowed"]]
    report={"scope":"all 168 SL3(F2) labels; one fixed order and unchanged trial1 certificate",
            "base_certificate":"inputs/trial1.json","order_input":"inputs/upper_order.json",
            "complete":complete,"completed_labels":len(records),"allowed_count":len(allowed),
            "allowed_indices":[r["index"] for r in allowed],
            "allowed_matrices":[r["matrix"] for r in allowed],
            "zero_corner_indices":[r["index"] for r in records if r["nonzero_positions"]==0],
            "named_indices":{k:index[q] for k,q in {"identity":IDENTITY,"a":a,"b":b,"s":s,"t":t}.items()},
            "records":records}
    if complete:
        flags={r["index"]:r["allowed"] for r in records}
        assert all(flags[index[q]] for q in (IDENTITY,a,b,t))
        assert not flags[index[s]]
        assert report["zero_corner_indices"]==sorted([index[IDENTITY],index[b]])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:report[k] for k in ("complete","completed_labels","allowed_count",
        "allowed_indices","allowed_matrices","zero_corner_indices","named_indices")}))
    if not complete: raise SystemExit(2)
if __name__=="__main__":
    main()

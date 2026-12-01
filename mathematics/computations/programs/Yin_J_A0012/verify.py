"""Verify the stored finite certificate without importing the search or a solver.
Enumerates all binary matrices, checks a matching and integral dual potentials,
then constructs the exact triangular initial matrix over the original group.
"""
import argparse
import itertools
import json
from pathlib import Path
from collections import deque

IDENTITY=(1,0,0,0,1,0,0,0,1)
def mm(a,b):
    return tuple(sum(a[3*i+k]*b[3*k+j] for k in range(3))%2
                 for i in range(3) for j in range(3))
def invertible(a):
    rows=[sum(a[3*i+j]<<j for j in range(3)) for i in range(3)]
    p=0
    for bit in range(3):
        q=next((k for k in range(p,3) if rows[k]&(1<<bit)),None)
        if q is None: continue
        rows[p],rows[q]=rows[q],rows[p]
        for k in range(3):
            if k!=p and rows[k]&(1<<bit): rows[k]^=rows[p]
        p+=1
    return p==3
def det(a):
    return (a[0]*(a[4]*a[8]-a[5]*a[7])
            -a[1]*(a[3]*a[8]-a[5]*a[6])
            +a[2]*(a[3]*a[7]-a[4]*a[6]))
def shear(i,j,c):
    a=list(IDENTITY); a[3*i+j]=c; return tuple(a)

def main():
    parser=argparse.ArgumentParser()
    home=Path(__file__).resolve().parents[2]/"outputs"/Path(__file__).resolve().parent.name
    parser.add_argument("--input",type=Path,default=Path(__file__).resolve().parent/"inputs"/"trial1.json")
    parser.add_argument("--output",type=Path,default=home/"verification.json")
    args=parser.parse_args()
    payload=json.loads(args.input.read_text(encoding="utf-8"))
    scope=payload["scope"]
    assert scope["vertices"]==168 and scope["cosets"]==42 and scope["root_order"]==514
    result=payload["certificate"]
    assert scope["matrix_order"]=="lexicographic row-major binary 3x3 matrices with determinant one"
    assert scope["coset_order"]=="successive lexicographically least unused representative of Kx"
    assert scope["phase_rule"]=="2*coset_index+257*E13_entry_of_k modulo 514 for x=k*representative"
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
    assert len(reps)==42
    assert [index[x] for x in reps]==scope["coset_representative_indices"]
    phase=[(2*coset[i]+257*parity[i])%514 for i in range(168)]
    original={"a":shear(0,2,9),"s":shear(1,0,3),"t":shear(2,1,3)}
    assert original=={k:tuple(v) for k,v in scope["original_group_labels"].items()}
    assert all(det(x)==1 for x in original.values())
    reduced={k:tuple(x%2 for x in g) for k,g in original.items()}
    edge={}
    for label,g in reduced.items():
        assert mm(g,g)==IDENTITY
        for col,x in enumerate(elems):
            row=index[mm(g,x)]
            assert row!=col and (row,col) not in edge
            root=(phase[col]-phase[row])%514
            assert root!=0
            edge[row,col]=(label,root)
    assert len(edge)==504
    bb=shear(0,1,1)
    for col,x in enumerate(elems):
        row=index[mm(bb,x)]
        assert phase[row]==phase[col] and coset[row]==coset[col]
    weights=result["weights"]
    assert len(weights)==42 and all(type(x) is int for x in weights)
    matching=result["matching"]; ur=result["row_potential"]; vc=result["col_potential"]
    assert sorted(matching)==list(range(168))
    assert len(ur)==len(vc)==168 and all(type(x) is int for x in ur+vc)
    inverse=[0]*168
    for row,col in enumerate(matching): inverse[col]=row
    graph=[[] for _ in range(168)]; indegree=[0]*168
    leading={}; maximum_degree=0
    for (row,col),(label,root) in edge.items():
        difference=weights[coset[col]]-weights[coset[row]]
        degree=max(0,difference)
        if label=="a": assert difference==0 and root==257
        adjusted=degree+ur[row]+vc[col]
        assert adjusted<=0
        if matching[row]==col:
            assert adjusted==0
            maximum_degree+=degree
        if adjusted==0:
            leading[row,col]={"label":label,"root_exponent":root,
                "original_exponent":difference,
                "scalar_form":("minus_root_over_two" if difference>0
                    else "one_over_two" if difference<0 else "one_minus_root_over_two")}
            if inverse[col]!=row:
                graph[row].append(inverse[col]); indegree[inverse[col]]+=1
    assert maximum_degree==result["maximum_degree"]==-sum(ur)-sum(vc)
    queue=deque(i for i,d in enumerate(indegree) if d==0); order=[]
    while queue:
        row=queue.popleft(); order.append(row)
        for nxt in graph[row]:
            indegree[nxt]-=1
            if indegree[nxt]==0: queue.append(nxt)
    assert len(order)==168, "No unique-matching triangular certificate was verified."
    position={row:i for i,row in enumerate(order)}
    for row,col in leading:
        assert position[row]<=position[inverse[col]]
    diagonal=[]
    for row in order:
        col=matching[row]; e=leading[row,col]
        # All three scalar forms are nonzero: root^r != 1 in the zero-exponent case.
        assert e["original_exponent"]!=0 or e["root_exponent"]%514!=0
        diagonal.append({"row":row,"column":col,**e,
                         "original_group_matrix":list(original[e["label"]])})
    report={"verified":True,"scope":"fixed 168-point, 42-coset initial matrix",
            "method":"binary matrix enumeration; integer primal-dual inequalities; acyclic zero-cost graph",
            "trial":result["trial"],"root_order":514,"weights":weights,
            "maximum_degree":maximum_degree,"support_entries":len(edge),
            "initial_entries":len(leading),"row_order":order,
            "column_order":[matching[r] for r in order],"diagonal":diagonal,
            "limits":"Native verification, not independent mathematical review; regular-rank use needs the retained deformation proof."}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:report[k] for k in ("verified","trial","maximum_degree",
                                           "support_entries","initial_entries")}))
if __name__=="__main__":
    main()

"""Exact bounded initial-matrix search for the fixed congruence-double corner.
Only Python's standard library is used. A matching certificate retains original
SL3(Z) labels; quotient permutations alone never certify regular rank.
"""
import argparse
import json
from pathlib import Path
import random
import time

I = (1,0,0,0,1,0,0,0,1)
def mul(a,b,mod=None):
    c=tuple(sum(a[3*i+k]*b[3*k+j] for k in range(3)) for i in range(3) for j in range(3))
    return tuple(x%mod for x in c) if mod else c
def shear(i,j,c):
    a=list(I); a[3*i+j]=c; return tuple(a)
ORIG={"a":shear(0,2,9),"s":shear(1,0,3),"t":shear(2,1,3)}
INV={"a":shear(0,2,-9),"s":shear(1,0,-3),"t":shear(2,1,-3)}
RED={k:tuple(x%2 for x in v) for k,v in ORIG.items()}
B=shear(0,1,1)

def setup():
    found={I}; todo=[I]
    for x in todo:
        for h in RED.values():
            y=mul(h,x,2)
            if y not in found: found.add(y); todo.append(y)
    assert len(found)==168
    elems=sorted(found); idx={x:i for i,x in enumerate(elems)}
    aa=RED["a"]; kk=[I,aa,B,mul(aa,B,2)]
    assert len(set(kk))==4
    coset=[None]*168; parity=[None]*168; reps=[]
    for x in elems:
        if coset[idx[x]] is not None: continue
        j=len(reps); reps.append(x)
        for k in kk:
            n=idx[mul(k,x,2)]
            assert coset[n] is None
            coset[n]=j; parity[n]=k[2]
    assert len(reps)==42
    phase=[(2*coset[i]+257*parity[i])%514 for i in range(168)]
    edges={}
    for label,h in RED.items():
        assert mul(h,h,2)==I
        for col,x in enumerate(elems):
            row=idx[mul(h,x,2)]
            assert row!=col and (row,col) not in edges
            root=(phase[col]-phase[row])%514
            assert root!=0  # guarantees nonzero entries even at exponent zero
            if label=="a":
                assert coset[row]==coset[col] and root==257
            edges[row,col]={"label":label,"root":root}
    assert len(edges)==504
    # The edge generator b has character one and no corner.
    for col,x in enumerate(elems):
        row=idx[mul(B,x,2)]
        assert coset[row]==coset[col] and phase[row]==phase[col]
    return elems,coset,phase,edges

def hungarian(cost,deadline):
    """Minimum assignment with exact integral dual potentials."""
    n=len(cost); u=[0]*(n+1); v=[0]*(n+1); p=[0]*(n+1); way=[0]*(n+1)
    for i in range(1,n+1):
        if time.monotonic()>deadline: raise TimeoutError
        p[0]=i; j0=0; minv=[10**30]*(n+1); used=[False]*(n+1)
        while True:
            used[j0]=True; i0=p[j0]; delta=10**30; j1=0
            row=cost[i0-1]
            for j in range(1,n+1):
                if not used[j]:
                    cur=row[j-1]-u[i0]-v[j]
                    if cur<minv[j]: minv[j]=cur; way[j]=j0
                    if minv[j]<delta: delta=minv[j]; j1=j
            for j in range(n+1):
                if used[j]: u[p[j]]+=delta; v[j]-=delta
                else: minv[j]-=delta
            j0=j1
            if p[j0]==0: break
        while True:
            j1=way[j0]; p[j0]=p[j1]; j0=j1
            if j0==0: break
    match=[0]*n
    for j in range(1,n+1): match[p[j]-1]=j-1
    return match,u[1:],v[1:]

def scc(graph):
    index=0; stack=[]; active=set(); ix={}; low={}; out=[]
    def visit(x):
        nonlocal index
        ix[x]=low[x]=index; index+=1; stack.append(x); active.add(x)
        for y in graph[x]:
            if y not in ix: visit(y); low[x]=min(low[x],low[y])
            elif y in active: low[x]=min(low[x],ix[y])
        if low[x]==ix[x]:
            z=[]
            while True:
                y=stack.pop(); active.remove(y); z.append(y)
                if x==y: break
            out.append(sorted(z))
    for x in range(len(graph)):
        if x not in ix: visit(x)
    return out

def analyze(weights,coset,edges,deadline):
    n=168
    deg={(r,c):max(0,weights[coset[c]]-weights[coset[r]]) for r,c in edges}
    huge=1+n*(2*max(abs(x) for x in weights)+1)
    costs=[[huge]*n for _ in range(n)]
    for rc,d in deg.items(): costs[rc[0]][rc[1]]=-d
    match,u,v=hungarian(costs,deadline)
    inv=[0]*n
    for r,c in enumerate(match):
        assert (r,c) in edges
        inv[c]=r
        assert -deg[r,c]==u[r]+v[c]
    assert all(-d>=u[r]+v[c] for (r,c),d in deg.items())
    # Reverse cycle covers have equal total maximum exponent.
    assert sum(deg[r,c] for r,c in enumerate(match))==sum(deg[c,r] for r,c in enumerate(match))
    graph=[[] for _ in range(n)]
    for (r,c),d in deg.items():
        if -d==u[r]+v[c] and inv[c]!=r: graph[r].append(inv[c])
    components=scc(graph)
    cycles=[]; bad=[]
    for comp in components:
        if len(comp)==1: continue
        cc=set(comp)
        internal={r:[j for j in graph[r] if j in cc] for r in comp}
        if not all(len(internal[r])==1 for r in comp):
            bad.append({"rows":comp,"internal_edges":sum(map(len,internal.values()))})
            continue
        start=min(comp); word=I; row=start; labels=[]; seen=[]
        while row not in seen:
            seen.append(row); nxt=internal[row][0]
            diagonal=edges[row,match[row]]["label"]
            off=edges[row,match[nxt]]["label"]
            word=mul(word,mul(INV[diagonal],ORIG[off]))
            labels.append([diagonal,off])
            row=nxt
        assert row==start and len(seen)==len(comp)
        cycles.append({"rows":seen,"relative_labels":labels,"original_product":list(word),
                       "nonidentity":word!=I})
    unique=all(len(c)==1 for c in components)
    cycle_cert=not bad and all(c["nonidentity"] for c in cycles)
    return {"weights":weights,"matching":match,"row_potential":u,"col_potential":v,
            "maximum_degree":sum(deg[r,c] for r,c in enumerate(match)),
            "unique_matching":unique,"cycle_certificate":cycle_cert,
            "scc_sizes":sorted([len(c) for c in components],reverse=True),
            "simple_cycles":cycles,"uncertified_components":bad}

def make_weights(trial):
    rng=random.Random(281000+trial)
    if trial==0: return [0]*42
    if trial==1: return list(range(42))
    if trial%4==0: return [rng.randrange(2) for _ in range(42)]
    if trial%4==1:
        out=list(range(42)); rng.shuffle(out); return out
    if trial%4==2: return [rng.randrange(-64,65) for _ in range(42)]
    return [rng.randrange(-1024,1025) for _ in range(42)]

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--seconds",type=float,default=120)
    parser.add_argument("--attempts",type=int,default=64)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if not 0<args.seconds<=120 or not 1<=args.attempts<=64:
        raise SystemExit("Scope exceeds the bounded first search.")
    out=args.output or Path(__file__).resolve().parents[2]/"outputs"/Path(__file__).resolve().parent.name/"first_search.json"
    start=time.monotonic(); deadline=start+args.seconds
    elems,coset,phase,edges=setup()
    results=[]; winner=None; status="bounded_search_completed"
    for trial in range(args.attempts):
        if time.monotonic()>deadline: status="resource_incomplete"; break
        try: result=analyze(make_weights(trial),coset,edges,deadline)
        except TimeoutError: status="resource_incomplete"; break
        result["trial"]=trial; results.append(result)
        print(json.dumps({"trial":trial,"unique":result["unique_matching"],
                          "cycle_certificate":result["cycle_certificate"],
                          "largest_scc":result["scc_sizes"][0],
                          "maximum_degree":result["maximum_degree"]}),flush=True)
        if result["cycle_certificate"]:
            winner=trial; status="certificate_found"; break
    payload={"scope":{"group":"SL3(F2)","vertices":168,"cosets":42,
                      "root_order":514,"phase_exponents":phase,"coset_indices":coset,
                      "elements":[list(x) for x in elems],"seed_base":281000,
                      "attempt_limit":args.attempts,"second_limit":args.seconds},
             "status":status,"completed_attempts":len(results),"winner":winner,"results":results}
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":status,"completed_attempts":len(results),"winner":winner,
                      "output":str(out)}),flush=True)

if __name__=="__main__":
    main()

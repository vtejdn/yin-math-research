---
author: Yin
---

# An extra scalar coordinate on the observed class

<a id="statement"></a>
## Recovering the part reached by positive products

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) we give a variant of [the finite site systems](Yin_C_F0699_v1.md#statement).
Keep \(m,g,l\ge1\), the ordinary classes \(1,\ldots,m\), observed copy \(o\) of class \(p\), and positive weights summing to one.
Now require
\[
                        (l+1)v_o<\min_{s\ne o}v_s .                   \tag{1}
\]
Write \(E=\mathbb C^l,\ E_o=E\oplus\mathbb C\), with coordinate restriction \(q:E_o\to E\) and last row \(b:E_o\to\mathbb C\).
For \(s\ne o\) set \(E_s=E,\ q_s=I_E\), and set \(q_o=q\).
Take output spaces \(G_s\) with \(\dim G_s=\dim E_s\).
Use drifts and noises
\[
                  A_{s,0}:E_s\to G_s,\qquad
                  A_{s,j}:E\to G_s\quad(j>0).
\]
In particular at the observed site the noises only use the first \(l\) coordinates.
Assume these numerical conditions.

1. For each \(s\), use an invertible substitution
   \[
        M_s=A_{s,0}\otimes I+\sum_{j>0}A_{s,j}q_s\otimes U_{s,j}
   \]
   and write \(F_{s,ac}\) for the blocks of \(M_s^{-1}\).
   The substitutions at \(o,p\) have the same auxiliary matrices.
2. There is a surjection \(q':G_o\to G_p\) with
   \(q'A_{o,0}=A_{p,0}q\) and \(q'A_{o,j}=A_{p,j}\) for \(j>0\).
3. The rows on \(E\)
   \[
         b F_{o,ac} A_{o,j} H_1\cdots H_k,
           \quad j>0,\quad k\ge0,\quad
           H_i\in\{F_{s,uv}A_{s,j'}:s\ne o,\ j'>0\}                 \tag{2}
   \]
   span \(E^*\).
   Allow every auxiliary index in the indicated ranges.

Then there is a fixed finite system \(V,V_o,H_s,L,\pi,D_s,B_{s,j},T\) as in the cited finite site systems with the same joint kernel and weighted image properties as there, including its finite-list conclusion over compact sets of weights meeting (1).
The system depends only on the indicated orders, \(p\) and the weights.
For clarity we have \(V_s=V,\ \pi_s=I\) on the ordinary classes, \(\pi_o=\pi:V_o\to V\) surjective, drifts \(D_s:V_s\to H_s\) and noises \(B_{s,j}:V\to H_s\).
The stack of these noises is injective.
Both \(D_o\) and the observation \(T:V_o\to L\) are injective on \(\ker\pi\).
For \(J_s\subseteq V_s,\ J_o\subseteq\ker T\) not all zero, the property is
\[
       \sum_s v_s\left(\dim\left(D_s J_s+
                   \sum_{j>0,t}B_{s,j}\pi_t J_t\right)-\dim J_s\right)>0 .
                                                                         \tag{3}
\]
There are maps \(Y:E\to V,\ Y_o:E_o\to V_o,\ Z_s:G_s\to H_s,\ u:\mathbb C\to L\) with \(Y_s=Y\) on the ordinary classes, satisfying
\[
 \pi Y_o=Y q,\qquad T Y_o=u b,\qquad
       D_s Y_s=Z_s A_{s,0},\qquad B_{s,j}Y=Z_s A_{s,j}\quad(j>0).     \tag{4}
\]
Normalize their maximum operator norm to one.
In every such solution \(u,Y,Y_o\) and all the ordinary \(Z_s\) are injective, with uniformly bounded left inverses on compact families of numerical tuples meeting the hypotheses.
No lower bound is claimed on \(Z_o\).

<a id="argument"></a>
<a id="minimum"></a>
## Two row sizes in the same minimum

For the construction treat all entries of the drifts and noises of the indicated shapes as independent indeterminates, keeping \(b,q\) fixed.
Even the two lists for \(p,o\) are initially independent.
The compatibility with \(q'\) will be used only at the given numerical tuple.
Use rational functions in these entries, complex dimensions, polynomials \(U[k]\) of degree at most \(k\) and \(h_k=\dim U[k]\).
Take \(k\) with \((l+1)(h_{k+1}-h_k)<v_o h_k\).

Use \(Q_s\) subspaces of the polynomial rows on \(E_s\) of degree at most \(k+1\), with \(Q_o\supseteq S=U[k]b\).
Identify rows on \(E\) with rows on \(E_o\) by appending zero using \(q\).
Write
\[
      N'=\{w\text{ on }E:w q_t\in Q_t\text{ for every }t\}.
\]
For each \(s\) take the rational rows on \(G_s\)
\[
      R_s=\{w:w A_{s,0}\in Q_s,\ w A_{s,j}\in N'\ (j>0)\}.
\]
Minimize \(\sum_s v_s(\dim Q_s-\dim R_s)\), with least total \(\sum_s\dim Q_s\) at the minimum.
The [finite value and full trial argument](Yin_C_F0699_v1.md#minimum) applies with each drift generically invertible.
Namely the full polynomial trial has all rows of degree at most \(k\) on the output side and value below \(v_o h_k\).
Put \(N=\sum_{s,j>0}R_s A_{s,j}\subseteq N'\).
It cannot vanish.
If it did, all ordinary \(R_s\) would vanish by their generically invertible first noise.
There would then be a competitor with all ordinary \(Q_s=0\) and \(Q_o=S\) of no greater objective, since dropping dimensions can cost only those same dimensions in the individual drift conditions and all noise images are already zero.
On that competitor \(R_o=0\) as well.
Indeed \(w A_{o,0}\in S\) implies \(w=f b A_{o,0}^{-1}\), and \(b A_{o,0}^{-1}A_{o,1}\ne0\) over the rational function field, by specializing the drift to identity and taking a nonzero last noise row.
This would give objective \(v_o h_k\).

The same dimension comparison shrinks each ordinary \(Q_s\) to \(N\) and \(Q_o\) to \(N q+S\).
All original noise images are retained, so the tie rule gives these equalities.
Set \(Q=N q+R_o A_{o,0}\), \(S'=Q\cap S\).
We have \(Q=N q\oplus S'\), because \(Q\subseteq N q\oplus S\) contains \(N q\).
Take \(V=N^*,\ V_o=Q^*,\ H_s=R_s^*,\ L=(S')^*\).
Use restriction along \(w\mapsto wq\) for \(\pi\), restriction to \(S'\) for \(T\), and the duals of the corresponding row multiplications for \(D_s,B_{s,j}\).
The noise stack is injective by the definition of \(N\).
The two stated injections on \(\ker\pi\) follow from \(Q=N q+R_o A_{o,0}=N q+S'\).

As in [the annihilator calculation](Yin_C_F0699_v1.md#dual), replace \(N\) on each ordinary type by \(\operatorname{ann}_{N}J_s\) and \(Q_o\) by \(S+\operatorname{ann}_{Q}J_o\).
The codimensions are the \(\dim J_s\) since \(S\cap Q\) is annihilated by \(J_o\).
A row in \(R_s\) survives precisely if it annihilates both \(D_s J_s\) and every \(B_{s,j}\pi_t J_t\).
For the observed type in the noise condition this uses evaluation on \(w q\) for \(w\in N\), which is precisely evaluation after \(\pi\).
The difference of objectives gives (3) by the tie rule.

<a id="specialization"></a>
## Recovering the ordinary input in the presence of the extra coordinate

By [evaluation of the dual row spaces](Yin_C_F0699_v1.md#specialization) take \(Y,Y_o,Z_s\) to evaluate the rows of \(N,Q,R_s\) respectively, with \(u(1)\) evaluating the scalar multiplier in \(S'\).
The compatibility \(\pi Y_o=Y q\) follows since the row in \(Q\) for each row \(w\in N\) is \(w q\).
This gives (4) on a dense set in the parameter space of the independent matrices, with a nonzero solution because \(N\ne0\).
Normalize and pass to limits at every numerical tuple.
Thus imposing the numerical compatibility only at the end causes no loss of existence.

In any normalized solution the images of \(\ker Y_s\) under \(A_{s,0},A_{s,j} q_s\) lie in \(\ker Z_s\) by (4).
The substitution gives \(\operatorname{rank}Z_s\le\operatorname{rank}Y_s\).
If \(u=0\), use \(J_s={\rm ran}\,Y_s\) in (3).
The sums of images lie in \({\rm ran}\,Z_s\) by (4), contradicting strict positivity since normalization prevents all these input spaces from vanishing.
Hence \(u\ne0\).
For \(Y\ne0\) instead use those same spaces on ordinary classes and \(J_o=0\).
The observed term has gain at most \(l+1\), and all ordinary terms have gain at most zero.
A strict rank loss on one of them is impossible by (1).
Thus \(\operatorname{rank} Z_s=\operatorname{rank}Y\) on every ordinary class, also when \(Y=0\).

Write \(K=\ker Y\).
On each ordinary class \(s\) the substitution maps the amplification of \(K\) onto the amplification of \(\ker Z_s\), by their equal dimensions.
Hence every \(F_{s,uv} A_{s,j}\) for \(j>0\) preserves \(K\).
Let \(x\in K\) and apply \(M_o^{-1}\) to \(A_{o,j}x\) in a single auxiliary coordinate for any \(j>0\).
Write the result as a tuple of columns \(y_a\in E_o\).
Then \(q y_a\in K\) for each \(a\).
Indeed the compatibility gives
\[
           (q'\otimes I)M_o=M_p(q\otimes I),\qquad
                  q F_{o,ac} A_{o,j}= F_{p,ac} A_{p,j}.
\]
Thus every noise image \(A_{o,i}q y_a\) with \(i>0\) is killed by \(Z_o\), and so is \(A_{o,j}x\).
The substitution equation now gives \(Z_o A_{o,0} y_a=0\).
By (4), \(Y_o y_a\) belongs both to \(\ker D_o\) and to \(\ker\pi\), and hence is zero.
Since \(u\ne0\), \(b y_a=0\).
This means \(b F_{o,ac} A_{o,j}\) kills \(K\) for all listed indices.
All further right factors in (2) preserve \(K\), so (2) forces \(K=0\).
The ordinary \(Z_s\) are therefore injective.
Finally \(\pi Y_o=Yq\) and \(TY_o=u b\) give injectivity of \(Y_o\) by joint injectivity of \(q,b\).

Compactness of normalized solutions gives the uniform left inverse assertions.
To cover a compact set of weights, use [the finite neighborhood argument](Yin_C_F0699_v1.md#weights), since (3) tests only finitely many dimension lists for each system.
This proves all the assertions without requiring the additional coordinate itself to be generated by (2).

## Current assessment

[Selected decision](#decision-extra-coordinate-reviewed)

## Assessment history

### Decision extra-coordinate-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:33 |
| status | open |
| reason | The proposed finite equations keep one more observed coordinate even when the ordinary products omit the identity. The relation between the two substitutions and the specialization still require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Extra coordinate](#statement) | All finite systems, dimension and compactness conclusions for the observed extension with its restriction and extra row. |
| argument | [Proof](#argument) | Whole argument including the joint minimum and passage from independent generic matrices to the compatible numerical tuples. |
| support | [Ordinary input](#specialization) | Why the extra scalar need not itself be generated by the positive products. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for different site classes in the rational evaluation problem. |
| dependency | [the finite site systems](Yin_C_F0699_v1.md#statement) | Initial formulation and comparison with classwise observations on a common input. |
| dependency | [finite value and full trial argument](Yin_C_F0699_v1.md#minimum) | Finite dimensions and the trial with full polynomial spaces. |
| dependency | [the annihilator calculation](Yin_C_F0699_v1.md#dual) | Duality of the noise intersection and both drifts. |
| dependency | [evaluation of the dual row spaces](Yin_C_F0699_v1.md#specialization) | Evaluation and limiting normalized triples. |
| dependency | [the finite neighborhood argument](Yin_C_F0699_v1.md#weights) | Uniform positive gain on the finite cover. |

### Decision extra-coordinate-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:46 |
| status | proved |
| reason | The independent review verifies the strict weight bound, the nonzero observation test with a possible left kernel and uniform control of exactly the maps used in recovery. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Extra coordinate](#statement) | All finite systems, dimension and compactness conclusions for the observed extension with its restriction and extra row. |
| argument | [Proof](#argument) | Whole argument including the joint minimum and passage from independent generic matrices to the compatible numerical tuples. |
| support | [Ordinary input](#specialization) | Why the extra scalar need not itself be generated by the positive products. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for different site classes in the rational evaluation problem. |
| dependency | [the finite site systems](Yin_C_F0699_v1.md#statement) | Initial formulation and comparison with classwise observations on a common input. |
| dependency | [finite value and full trial argument](Yin_C_F0699_v1.md#minimum) | Finite dimensions and the trial with full polynomial spaces. |
| dependency | [the annihilator calculation](Yin_C_F0699_v1.md#dual) | Duality of the noise intersection and both drifts. |
| dependency | [evaluation of the dual row spaces](Yin_C_F0699_v1.md#specialization) | Evaluation and limiting normalized triples. |
| dependency | [the finite neighborhood argument](Yin_C_F0699_v1.md#weights) | Uniform positive gain on the finite cover. |
| review | [Independent review](../audits/reviews/Yin_R_F0708_v1.md#finding) | Independent review of the finite equation systems with one additional scalar coordinate at the observed site. |

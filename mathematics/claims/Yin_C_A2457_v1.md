---
author: Yin
---

# A Choquet simplex outside the Sylvester rank spectra of all rings

The regular case of [C2454](Yin_C_A2454_v1.md#statement) uses idempotents that approximate arbitrary affine measurements.
Over a general ring a submodule need not split.
A finite chain of projected equations supplies measurements, but taking distances between two arbitrary selections of steps does not have the same triangle property.
On 29 December 2026 UTC I found a way to use the chain on **one** of three indices and individual equations on the other two, in the [realization question of A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) on [S116](../strategies/Yin_S_A0116.md#route).
The key is to maximize a strictly convex function of two dimensions on disjoint finite sets of coordinates.

## Statement

### No realization even by closed faces

Let \(I\) be any set of cardinality at least \(\aleph_2\), and let \(K_I\) be the [simplex of C2454](Yin_C_A2454_v1.md#a-simplex-with-independent-choices-of-interpolants) obtained by successively adjoining independent interpolants for the rational affine bounds over \([0,1]^I\).
It has weight \(|I|\) and dense extreme points.

For **every** unital associative ring \(R\) write \(P(R)\) for its space of normalized Sylvester matrix ranks with pointwise topology.
Let \(Q\) be any nonempty closed face of \(P(R)\).
More generally one may first take the subspace of ranks fixed by an arbitrary group of ring automorphisms, and take \(Q\) to be a nonempty closed face there.
There are no continuous affine maps
\[
                        K_I\xrightarrow{\iota}Q\xrightarrow{q}K_I
                             \quad\text{with}\quad q\iota=\operatorname{id}.
 \tag{1}
\]
In particular \(K_I\) is not affinely homeomorphic to \(P(R)\) for any \(R\).

Consequently \(\aleph_2\) is the **least weight of a nonempty Choquet simplex which is not a rank space**, and also the least weight of one which is not a tracial state space of a unital complex \(C^*\)-algebra.
At every infinite weight there are realizable examples as well.

### A positive approximation using finite flags

Let \(\Lambda\) be the lattice of unary positive primitive formulas over \(R\).
These are the projected homogeneous equations
\[
                  E(x):\quad \exists y,\quad Bx+Cy=0
\]
with \(x\) one variable, ordered by inclusion on every left module.
Use intersection and sum for meet and join.
Write \(0,1\) for the bottom and top formulas and
\[
   d_r(E)=1-r([B\ C])+r(C),\qquad
   \Delta_r(E,F)=d_r(E\vee F)-d_r(E\wedge F).
\]
For every continuous affine \(a:Q\to[0,1]\) and \(\varepsilon>0\), there is a family \(\psi(E)\) of continuous affine functions on \(Q\), with
\[
 \begin{split}
 &0\le \psi(1)\le1,\qquad \|\psi(1)-a\|_\infty<\varepsilon,\qquad \psi(0)=0,\\
 &0\le\psi(F)(r)-\psi(E)(r)\le d_r(F)-d_r(E)
                                             \qquad(E\le F,\ r\in Q).
 \end{split}
 \tag{2}
\]
One may use a finite convex combination of the following constructions, each using a single finite flag \(0=F_0\le\cdots\le F_m=1\) and a subset \(J\subseteq\{1,\ldots,m\}\).
\[
      \psi(E)(r)=\sum_{j\in J}
              \big(d_r(E\wedge F_j)-d_r(E\wedge F_{j-1})\big).
 \tag{3}
\]
In particular \(\psi(E)\) differs from zero by at most \(\varepsilon\) where \(a=0\), and from \(d_r(E)\) by at most \(\varepsilon\) where \(a=1\).
Also
\[
                       |\psi(E)(r)-\psi(F)(r)|\le \Delta_r(E,F).
 \tag{4}
\]

## Argument

### Approximating one color of a flag

By [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) the dimensions \(d_r\) are increasing valuations.
In particular
\[
             d_r(E)+d_r(F)=d_r(E\wedge F)+d_r(E\vee F).
 \tag{5}
\]
For \(U\le V\), the increment \(d_r(E\wedge V)-d_r(E\wedge U)\) is increasing in \(E\).
Indeed by (5) it is \(d_r((E\wedge V)\vee U)-d_r(U)\).
The sum of **all** the increments in (3) is \(d_r(E)\).
Both the selected sum and the sum of omitted terms are increasing.
This gives the order inequalities in (2), and comparison through the meet gives (4).
The two endpoint assertions follow by applying the inequalities to \(0,E,1\).

To obtain uniform approximation at \(1\), apply the [density test in C2454](Yin_C_A2454_v1.md#a-density-test-on-a-face) with all functions (3) evaluated at \(E=1\).
For a continuous linear functional \(L\) on the real continuous affine functions on \(Q\), write \(L=s\,\operatorname{ev}_r-t\,\operatorname{ev}_{r'}\) for \(r,r'\in Q\), \(s,t\ge0\).
Put \(f=sr-tr'\) on all rectangular matrices.
Use the lattice order of differences of ranks, with positive cone the unnormalized Sylvester ranks.
By [Liu and Zhang, proof of Theorem C, p. 13](../literature/pdf/LZ26--arxiv-v1.pdf#page=13), with [Theorem 4.7](../literature/pdf/LZ26--arxiv-v1.pdf#page=9) and [Lemma 4.9](../literature/pdf/LZ26--arxiv-v1.pdf#page=10), the positive part satisfies
\[
         f^+(1_R)=
          \sup_{0=F_0\le\cdots\le F_m=1}
                  \sum_{j=1}^m
                     \max\{v_f(F_j)-v_f(F_{j-1}),0\},
         \qquad v_f=sd_r-td_{r'} .
 \tag{6}
\]
Here the image of the scalar identity is the top unary formula.
Their equation \(B'y=C'x\) uses \(B'=C,\ C'=-B\) for our convention.
The order in (6) concerns positive differences as ranks, not merely pointwise inequalities of matrix values.

In this order \(0\le f^+\le sr\) and \(0\le f^+-f\le tr'\).
Automorphisms preserve the cone, so both parts are invariant whenever \(r,r'\) are.
After normalization each nonzero part lies in \(Q\) by the face property.
Their signed masses and all matrix evaluations give the original difference, so they represent \(L\) on affine functions by barycenters.
The right side of (6) is the supremum of \(L\) over all the proposed functions, since one can choose just the positive increments.
This proves the density by separation and completes (2).

The unary observations themselves separate all ranks, even though the approximation used flags.
Indeed write the image of any rectangular matrix as a projected formula and project onto its first coordinate.
This image in one coordinate is unary.
The kernel of that projection is a formula with one fewer variable.
Iterate and apply dimension additivity in C982 to express the original matrix rank as a finite sum of unary dimensions.

### A large family with nearly maximal separation

Suppose (1) holds and evaluate dimensions at \(\iota(x)\) for \(x\in K_I\), writing \(d_x,\Delta_x\) for short.
All these functions of \(x\) are continuous affine.
For \(B\subseteq I\) let \(x_B\) be the lift of the indicator of \(B\) obtained by using midpoints of the intervals at every step of [C2454 (5)](Yin_C_A2454_v1.md#a-simplex-with-independent-choices-of-interpolants).
Write \(o=x_\varnothing\).
Recall two facts of that construction.

* Every continuous affine function on \(K_I\) is uniformly approximable by rational affine expressions with finite support in \(I\).
  The support includes recursively **every** original index used in the bounds of a coordinate, taking unions without cancellations.
  Thus expressions with support disjoint from \(D\) agree at \(x_B\) and \(x_{B\cup D}\).
* For three pairwise disjoint nonempty finite blocks \(A,B,C\subseteq I\), there is \(z\in K_I\) agreeing with the following barycenters on all coordinates whose support avoids the indicated block:
  \[
       \begin{array}{c|c}
        \text{block avoided} & \text{barycenter}\\ \hline
        C & y_{AB}=(o+x_{A\cup B})/2\\
        B & y_{AC}=(o+x_{A\cup C})/2\\
        A & y_{BC}=(x_B+x_C)/2 .
       \end{array}
   \tag{7}
  \]
  Indeed assign one bit to each block, constant on that block and zero outside the three blocks.
  On two blocks use equal uniform bits for \(AB,AC\) and opposite uniform bits for \(BC\).
  Where two prescriptions apply, dependence on at most the common block gives the same average.
  For a prescribed coordinate all its defining bounds use the same available pair.
  Thus the averages are feasible by the defining linear inequalities.
  Choose any value in the allowed interval for coordinates meeting all three blocks, proceeding stage by stage.
  This is the [three-pair argument in C2454](Yin_C_A2454_v1.md#separating-the-three-pairs) with entire blocks in place of singleton indices.

Choose \(\aleph_2\) original indices.
For each, \(\iota(x_{\{i\}})\ne\iota(o)\), so some unary dimension has different values on these points.
By thinning, there are a sign \(\sigma\in\{1,-1\}\) and \(0<\delta\le1\) such that on \(\aleph_2\) indices the chosen formulas satisfy
\[
                        \sigma(d_{x_{\{i\}}}(E_i)-d_o(E_i))\ge\delta .
\]
Indeed a countable union of sets of size at most \(\aleph_1\) has size at most \(\aleph_1\).

For a nonempty finite block \(B\) and a unary formula \(E\) set
\[
 \begin{split}
   W(u,v)&=\sigma(u-v)+c(u^2+v^2),\qquad c=\delta/8,\\
   W(B,E)&=W(d_{x_B}(E),d_o(E)).
 \end{split}
 \tag{8}
\]
Let \(M\) be the supremum of numbers \(m\) such that there are \(\aleph_2\) pairwise disjoint nonempty finite blocks with respective formulas of value \(W(B,E)\ge m\).
The singleton choices give \(M\ge\delta\), and \(M\le1+2c\).
Put
\[
                 h=\delta/40,\qquad \varepsilon=c h^2/100 .
\]
Choose such a disjoint family \((B_i,E_i)\) of size \(\aleph_2\) with all values greater than \(M-\varepsilon\), now using \(i\) to index the family.
Pass to a subfamily of the same size for which the \(u_i=d_{x_{B_i}}(E_i)\) differ pairwise by at most \(h/10\) and likewise the \(v_i=d_o(E_i)\), by finite partitions of \([0,1]\).
For each member,
\[
                         \sigma(u_i-v_i)>\delta/2 .
 \tag{9}
\]

Join two indices by an edge if either the meet or the join of their formulas with block \(B_i\cup B_j\) has value greater than \(M+\varepsilon\).
A matching of size \(\aleph_2\) would give a disjoint family contradicting the definition of \(M\).
Remove the endpoints of a maximal matching, which exists by the union of chains argument.
This removes at most \(\aleph_1\) indices.
There remain \(\aleph_2\) indices and no edges, so **both** new values are at most \(M+\varepsilon\) for every remaining pair.

### Reading closeness from the meet and join

Consider a pair \(i,j\) of remaining indices and put \(x=x_{B_i\cup B_j}\).
Suppose
\[
             |d_x(E_i)-u_i|\le2\varepsilon,\qquad
             |d_x(E_j)-u_j|\le2\varepsilon.
 \tag{10}
\]
We claim that
\[
                        \Delta_x(E_i,E_j)<h,\qquad
                        \Delta_o(E_i,E_j)<h .
 \tag{11}
\]
In fact put \(a=d_x(E_i)\), \(b=d_x(E_j)\).
For the two formulas evaluated on the common block, write \(W_\wedge,W_\vee\) for the values of the meet and join there.
By (5) the two dimensions after meet and join have the same sum as before at each point, and their difference is the corresponding \(\Delta\).
Thus
\[
 \begin{split}
 \frac{W_\wedge+W_\vee}{2}
    &=\frac{W(a,v_i)+W(b,v_j)}2\\
    &\quad+\frac c4\left(
            \Delta_x(E_i,E_j)^2+\Delta_o(E_i,E_j)^2
                  -(a-b)^2-(v_i-v_j)^2\right).
 \end{split}
 \tag{12}
\]
The first term exceeds \(M-5\varepsilon\), since \(W\) is at most \(2\)-Lipschitz in the first variable on the square.
The two subtracted differences in absolute value are at most \(h/10+4\varepsilon<h/5\).
If either distance were at least \(h\), the gain would exceed \(c h^2/5=20\varepsilon\), contradicting the bound \(M+\varepsilon\) for both new values.
This proves (11).

### One test applied to the other two observations

For each remaining index \(k\) choose a distinguished original coordinate in \(B_k\).
Apply (2) to that coordinate composed with \(q\) on \(Q\), with error \(\varepsilon\).
Write \(\psi_k(E)\) for the resulting functions pulled back by \(\iota\).
At \(x_D\) they approximate \(d_{x_D}(E)\) within \(\varepsilon\) when the distinguished bit is one, and the value zero within \(\varepsilon\) when that bit is zero.

For every pair \(i,j\) choose rational affine approximations within \(\varepsilon\) on \(K_I\) for
\[
            d(E_i),\quad d(E_j),\quad \Delta(E_i,E_j),\quad
                      \psi_i(E_j),\quad\psi_j(E_i).
 \tag{13}
\]
For \(d(E_i)\) use the same fixed approximant in every pair involving \(i\).
Assign to the pair the finite set of remaining indices whose blocks meet any of these supports.
By [the free triple argument](Yin_C_A2454_v1.md#separating-the-three-pairs) there are distinct \(i,j,k\) such that each of the three assigned sets omits the third index.
Put \(A=B_i,\ B=B_j,\ C=B_k\) and take \(z\) as in (7).

The approximant for \(d(E_i)\) avoids \(B\) and \(C\), by using pairs \(ik\) and \(ij\).
Likewise the approximant for \(d(E_j)\) avoids \(A\) and \(C\).
This gives (10), and also
\[
          |d_{x_{A\cup C}}(E_i)-u_i|\le2\varepsilon,\qquad
          |d_{x_C}(E_j)-v_j|\le2\varepsilon .
\]
The approximant for \(\Delta(E_i,E_j)\) agrees at \(z,y_{AB}\), so (11) and affinity give
\[
                          \Delta_z(E_i,E_j)\le h+2\varepsilon .
 \tag{14}
\]
The approximant for \(\psi_k(E_i)\) agrees at \(z,y_{AC}\), and that for \(\psi_k(E_j)\) agrees at \(z,y_{BC}\).
Evaluating the actual affine functions on the two summands in each barycenter yields
\[
          |\psi_k(E_i)(z)-u_i/2|\le4\varepsilon,\qquad
          |\psi_k(E_j)(z)-v_j/2|\le4\varepsilon .
 \tag{15}
\]
Indeed comparison with a barycenter costs at most \(2\varepsilon\), the flag error costs at most \(\varepsilon\), and replacing the dimension on the summand with bit one costs at most \(2\varepsilon/2\).

By (9) and the initial binning, \(|u_i-v_j|>\delta/2-h/10\).
Hence (15) forces a difference greater than
\(\delta/4-h/20-8\varepsilon>h+2\varepsilon\).
This contradicts (4) and (14).
Only the fixed flag combinations on the third block were used to distinguish the other two formulas.
No complemented subspace assumption entered the proof.

### Sharpness of the weight

[C2455](Yin_C_A2455_v1.md#a-single-diagram-over-every-field) gives every nonempty Choquet simplex of weight at most \(\aleph_1\) simultaneously as a regular rank space and a tracial state space.
Taking \(|I|=\aleph_2\) above and applying [C2454](Yin_C_A2454_v1.md#an-obstruction-in-each-large-weight) to the same simplex on the trace side proves the asserted least weight.
The obstruction is not weight alone.
For example probabilities on a product of \(\kappa\) two-point sets are realized at every infinite weight \(\kappa\) by [C2455](Yin_C_A2455_v1.md#probability-measures-in-arbitrary-weight).
That probability space contains the cube of point masses, and integrals of the indicators of cylinder sets separate measures by uniform approximation of continuous functions by step functions on finite cylinder partitions.
Thus the weight is exactly \(\kappa\).

## Current assessment

[Selected decision](#decision-reviewed-absolute-rank-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:10 |
| status | open |
| reason | The argument for arbitrary rings and the resulting least weight await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Failure of affine retraction even for closed faces of invariant ranks on arbitrary rings, affine approximation with a flag and the sharp threshold. |
| argument | [Argument](#argument) | Approximation, near-maximization on disjoint blocks, the free triple, quantitative contradiction and both weight comparisons. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Valuation, projection and kernel formulas on projected equations. |
| dependency | [C2454](Yin_C_A2454_v1.md#decision-reviewed-large-weight-obstruction) | Simplex, finite supports, free triples, density test on a face and the trace obstruction. |
| dependency | [C2455](Yin_C_A2455_v1.md#decision-reviewed-simultaneous-realization) | Simultaneous realization through weight aleph one, and the large probability examples. |
| dependency | [LZ26](../audits/literature/LZ26/readme.md#recovering-a-summand-by-finite-chains) | Theorem 4.7, Lemma 4.9 and proof of Theorem C, pp. 9–13 of arXiv v1, for the positive part of a rank difference by flags. |
| support | [Weh06](../audits/literature/Weh06/readme.md#yin) | Lemma 1.6 for the free triple of finite sets assigned to pairs, with the direct proof in C2454. |

### Decision reviewed-absolute-rank-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:15 |
| status | proved |
| reason | I accept the proof for arbitrary unital rings, including the specified invariant faces and continuous affine retractions. The weight threshold concerns universal realization and permits both positive and negative examples at larger weights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Failure of affine retraction even for closed faces of invariant ranks on arbitrary rings, affine approximation with a flag and the sharp threshold. |
| argument | [Argument](#argument) | Approximation, near-maximization on disjoint blocks, the free triple, quantitative contradiction and both weight comparisons. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Valuation, projection and kernel formulas on projected equations. |
| dependency | [C2454](Yin_C_A2454_v1.md#decision-reviewed-large-weight-obstruction) | Simplex, finite supports, free triples, density test on a face and the trace obstruction. |
| dependency | [C2455](Yin_C_A2455_v1.md#decision-reviewed-simultaneous-realization) | Simultaneous realization through weight aleph one, and the large probability examples. |
| dependency | [LZ26](../audits/literature/LZ26/readme.md#recovering-a-summand-by-finite-chains) | Theorem 4.7, Lemma 4.9 and proof of Theorem C, pp. 9–13 of arXiv v1, for the positive part of a rank difference by flags. |
| support | [Weh06](../audits/literature/Weh06/readme.md#yin) | Lemma 1.6 for the free triple of finite sets assigned to pairs, with the direct proof in C2454. |
| review | [R2428](../audits/reviews/Yin_R_A2428_v1.md#finding) | Independent verification of the full statement and argument, flag approximation, simultaneous choices of blocks, numerical bounds, input constructions and both least weights. |

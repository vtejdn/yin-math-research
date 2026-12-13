---
author: Yin
---
# Cancellation required in circuits for sums of local subgroup averages

This project deduction was developed for Yin by the delegated researcher on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#current-question).
The [last construction in L103](../ledger/Yin_L_A0103_v1.md#a-target-without-the-stable-letters) removes the stable letters used in the earlier circuit obstruction.
We show that its line subgroups have small intersections with nontrivial translates of their union.
Consequently, a circuit cheap enough for the [criterion in C482](Yin_C_A0482_v1.md#statement) must produce and cancel many distinct group elements outside that union, even if it can use an arbitrary overgroup.

## Statement

For a sufficiently large even integer \(N\), put
\[
 \mathcal S:=\{r\text{ prime}:\sqrt N<r\le N\},\qquad
 q:=\prod_{r\in\mathcal S}r .
\]
For each \(r\in\mathcal S\) take the [affine space and holes of C477](Yin_C_A0477_v1.md#increasing-the-number-of-holes), its full lines on the remaining points and its [interpolation columns and local groups](Yin_C_A0477_v1.md#interpolation-and-local-groups).
Write \(W_r:=|\mathcal A_r|\) for the size of the affine space before removing the \(m_r:=|O_r|\) holes and \(V_r:=\mathcal A_r\setminus O_r\).
Put \(D_r:=\ell_r+1\) for the degree at each point of \(V_r\).
Each selected line \(f\) contains \(r\) points.
Use the incidence group \(N_{0,r}\) of [Ope26a, Section 3.1](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) with its defining local relations, before adjoining any stable letters.
In this group the point groups \(K_v\) have order \(\ell_r^2\), and the line groups \(L_f\) have order \(\ell_r\).
Set
\[
 G:=\prod_{r\in\mathcal S}N_{0,r},\qquad
 \Lambda_r:=\bigcup_f L_f\subset N_{0,r},\qquad
 \Lambda:=\bigcup_{r\in\mathcal S}\Lambda_r\subset G ,
\]
where \(f\) ranges over the selected lines for \(r\) and each factor is embedded in its own coordinate.

Put \(t:=\max_{r\in\mathcal S}m_r\).
For \(v\in V_r\) lift the interpolation column \(x_v\) to \(a_v\in\{0,\ldots,r-1\}^{m_r}\) and put
\[
             S_r:=-\sum_{v\in V_r} a_va_v^{\mathsf T}\sum_{u\in K_v} u .
\]
Take \(\lceil t/m_r\rceil\) diagonal copies of \(S_r\), restrict to the first \(t\) rows and columns, and multiply by the representative in \(\{1,\ldots,r-1\}\) of \((q/r)^{-1}\bmod r\).
Call the result \(S'_r\).
Then
\[
               B_N:=\sum_{r\in\mathcal S} r^{-1}S'_r-q^{-1}I_t
                    \in M_t(\mathbb ZG),\qquad
      (t-2t/N)\log q\le L(B_N)\le t\log q .                        \tag{1}
\]
Here \(L\) is the integral of the negative part of the logarithm on the positive singular values, with left convolution and the sum of the group traces as in [C482](Yin_C_A0482_v1.md#statement).

Let \(J\) be any overgroup of \(G\).
Take any circuit over \(J\) computing \(B_N\), with \(s\) gates each adding at most two signed left translates by group elements of inputs or earlier gate values.
Each output selects an input or a gate value.
Fix any coordinate \(o\) and consider all directed paths from input \(o\) to the value selected by output \(o\).
The product of a path is the product of its group labels, ignoring signs, with later labels multiplying on the left.
Let \(\mathcal E_o\) be the set of distinct such products outside \(\Lambda\) and \(E_o:=|\mathcal E_o|\).
Every product counted in \(E_o\) has total signed coefficient zero.

For any \(p\in\mathcal S\) attaining \(m_p=t\), put
\[
 M:=p\ell_p^2,\qquad
 R_o:=\max_{g\in J\setminus\{1\}}|g\Lambda_p\cap\mathcal E_o|,\qquad
 A:=\frac{W_p(\ell_p^2-1)}{3p}.
\]
Then
\[
           A\le 2s(M+R_o),\qquad
           A\le 2s\big(M+\sqrt{ME_o}\big)+E_o .                     \tag{2}
\]
In particular, for all sufficiently large \(N\),
\[
 \begin{aligned}
   E_o=0&\ \Longrightarrow\ s\ge t p^{193}/72,\\
   s\le tN&\ \Longrightarrow\
     R_o>\ell_p^2 p^{192}/100,\qquad E_o>\ell_p^2 p^{383}/10^4 .
 \end{aligned}                                                       \tag{3}
\]
The second line is necessary on every sequence for which \(L(B_N)/H(2t+3s)\) tends to infinity, once \(N\) is large enough, with \(H\) as in C482.
The estimates leave open whether unrestricted signed circuits can attain that divergence.

## Argument

### Integrality and spectral bounds

The [identity \(XY=I_{m_r}\) of C477](Yin_C_A0477_v1.md#interpolation-and-local-groups) gives \(S_r\equiv I_{m_r}\bmod r\).
Indeed, in that product the two subgroup averages at \(v\) multiply to the same average, and multiplying by \(\ell_r^2\) gives the unnormalized subgroup sum.
Consequently \(qB_N\) has integral coefficients vanishing modulo every prime \(r\mid q\), since the term \((q/r)S'_r\) reduces to \(I_t\) and every other summand from the primes reduces to zero.
This proves integrality by squarefreeness.

Over \(\mathbb C\), each subgroup sum is \(\ell_r^2\) times an orthogonal projection of group trace \(1/\ell_r^2\).
The scalar matrix \(a_va_v^{\mathsf T}\) is positive of rank at most one.
Thus \(S_r\le0\) and its regular rank, the trace of the projection onto the closure of its range, is at most \(|V_r|/\ell_r^2\) by subadditivity.
Indeed, addition maps the direct sum of the individual closed ranges onto their algebraic sum, so polar decomposition bounds the dimension of its closure by the sum of their dimensions.
The [packing count of C477](Yin_C_A0477_v1.md#packing-without-a-splitting-field) bounds this by \(m_r/r^4\).
Subgroup inclusions preserve these traces by decomposition into right cosets.
Compression cannot increase rank, so \(S'_r\le0\) and its rank is at most \(2t/r^4\).
The common kernel of the \(S'_r\) has dimension at least \(t-2t/N\), since \(r^4>N^2\) and there are at most \(N\) primes.
On this kernel \(B_N\) acts by \(-1/q\), and everywhere \(B_N\le-q^{-1}I_t\).
These two facts give (1).

### Short relations in an incidence group

Fix one prime and work in its incidence group.
We claim that if a product of \(d\) nonidentity elements from specified line groups equals the identity, with \(2\le d\le5\), then two cyclically consecutive line labels share a point.
Equal labels count as sharing a point.

We adapt the planar argument of [Ope26a, Lemma 3.2, pp. 7–9](../literature/pdf/Ope26a.pdf#page=7).
Recall that the point group at \(v\) is a copy of the additive group of \(\mathbb F_\ell^2\), with injections \(\iota_{vf}\) from copies of \(\mathbb F_\ell\) for incident lines \(f\) onto distinct one-dimensional subspaces.
The defining relators are the signed words whose letters belong to lines at one point \(v\) and whose signed parameters sum to zero after these injections.
In particular every inverse pair is a relator.
The point groups embed by Lemma 3.2 since the [incidence girth in C477](Yin_C_A0477_v1.md#slabs-and-short-polygons) is at least twelve.

Suppose there were a product as above with no consecutive labels sharing a point.
Represent its factors by signed letters.
The word reduces to the empty word by insertions and deletions of contiguous relators, since the quotient of signed words by these operations is a group with the defining presentation.
Draw the successive words on horizontal levels, keeping the unchanged letters in order.
The wires of each inserted or deleted block meet at a black vertex labelled by the corresponding point.
Each such star fits in one gap between the unchanged wires by contiguity.
Start the \(d\) original wires at a single extra black vertex \(\ast\) above the first level, in their given cyclic order.
Subdivide each lifetime wire by a white vertex labelled by its line.
Give the edge at creation the signed parameter in that line and the edge at deletion its negative.
Creation includes the original star at \(\ast\).
All weights are nonzero.
At each white vertex the weights sum to zero, and at each black vertex other than \(\ast\) they sum to zero after applying the incident injections.
The vertex \(\ast\) has no point label and no balance equation.

Keep the component of \(\ast\).
Among connected plane bipartite multigraphs with these incidence and balance conditions and the same cyclic list of white labels and edge weights at \(\ast\), minimize first the number of vertices and then the number of edges.
The following reductions leave all edges at \(\ast\) and their cyclic order intact.

* Parallel edges between an ordinary black vertex and a white vertex could be replaced by one edge of the summed weight, or deleted if the sum vanishes.
  Keep the component of \(\ast\) after deletion.
  Both balances are preserved by additivity.
  Thus there are no such parallel edges.
  Parallel edges at \(\ast\) are allowed.
* Whenever two cyclically consecutive neighbors are both ordinary and have the same label, they can be merged along the arc of [Ope26a, Figure 1, p. 9](../literature/pdf/Ope26a.pdf#page=9).
  At \(\ast\) the stated label coincidence is excluded by hypothesis.
  Elsewhere these neighbors are distinct by the ordinary parallel-edge reduction.
  The interior of the arc runs alongside the two edges through their empty sector and avoids the rest of the graph, including \(\ast\).
  Contracting it preserves planarity and adds the balances in the same group.
  It can create parallel edges, which the comparison class allows.
  This would contradict vertex minimality.

White degrees are at least two by the nonzero weights and zero balances.
Every ordinary black degree is at least three, since degree one violates injectivity and degree two would balance two nonzero vectors in distinct one-dimensional subspaces.
Consider the facial boundary walks, counting each side of each edge.
Every face missing \(\ast\) gives a nonempty closed walk in the incidence graph without immediate backtracking, also at the closing turn.
Indeed, consecutive neighbors there have distinct labels, and no turn is at a vertex of degree one.
Such a walk contains a cycle, so the length is at least twelve.
If a face visits \(\ast\) exactly once, removing its two sides at \(\ast\) leaves a walk between consecutive line labels of the original star.
Their distance in the incidence graph is at least four, since they are distinct and have no common point.
The face therefore has length at least six.
A face with \(j\ge2\) visits automatically has length at least \(12-6j\).
This last inequality allows a boundary to revisit \(\ast\), including along bridges.

Write \(e,b,w,F\) for the numbers of edges, black vertices including \(\ast\), white vertices and faces.
The total number of visits to \(\ast\) is \(d\), by its rotation.
Hence
\[
      b\le1+(e-d)/3,\qquad w\le e/2,\qquad 12F-6d\le2e .
\]
It follows that \(b+w+F\le e+1+d/6<e+2\), contradicting Euler's formula.
This proves the claim on short relations.

### Translates of the line subgroups

By the two-factor case, different line groups intersect only at the identity.
Indeed a nonidentity intersection would force a common point, where the subgroups are distinct lines in an embedded plane group.
Thus each nonidentity element of \(\Lambda_p\) has a unique line label.
In a three-factor relation all three nonidentity factors belong to one point group, since the adjacent pair from the claim belongs to one and its product is the inverse of the remaining factor.

We show that
\[
                     |g\Lambda_p\cap\Lambda|\le M
                           \qquad(g\in J\setminus\{1\}).            \tag{4}
\]
For \(g\notin G\) the intersection is empty.
For \(g\in G\setminus N_{0,p}\), the coordinates outside \(p\) include a fixed nonidentity element, so membership in \(\Lambda\) forces the \(p\)-coordinate to be the identity.
There is at most one such product.

It remains to consider \(1\ne g\in N_{0,p}\), where we count \(a\in\Lambda_p\) with \(a b^{-1}=g\) for some \(b\in\Lambda_p\).
If \(g\in\Lambda_p\), every such \(a\) lies in a point group at the line label of \(g\), by the three-factor case when \(a,b\ne1\) and directly otherwise.
Here we use that each nonidentity element of a point group has its unique line label among the lines at that point.
There are \(p\) points on this line and each group has order \(\ell_p^2\).

If \(g\notin\Lambda_p\), fix one solution \(a_0,b_0\) if there is any.
In another solution \(a,b\) all four entries are nonidentity.
Apply the four-factor case to
\[
                      a b^{-1} b_0 a_0^{-1}=1 .
\]
Neither \(a,b\) nor \(b_0,a_0\) can share a point group, since their indicated products are \(g,g^{-1}\) outside \(\Lambda_p\).
Thus \(a_0,a\) or \(b,b_0\) share a point group.
In the latter case \(a^{-1}a_0=b^{-1}b_0\in\Lambda_p\), so either \(a=a_0\) or the three-factor case puts \(a,a_0\) in a common point group as well.
The same count at the line label of \(a_0\) proves (4).

### The support of one diagonal entry

All coefficients of \(B_N\) are supported in \(\Lambda\), since every point group is a union of its incident line groups.
For \(m_p=t\) there is one full copy of \(S_p\).
The polynomial giving coordinate \(o\) of \(x_v\) has value one at the corresponding hole and degree at most \(\lfloor(p-2)/2\rfloor\).
On each affine line through that hole it has at most this many zeros, by the univariate root bound.
These lines partition the other affine points off the hole, so more than \(W_p/2\) values are nonzero before deleting the holes.
The [size bounds in C477, (2)](Yin_C_A0477_v1.md#increasing-the-number-of-holes) give
\[
          t\le 6p^5 W_p/D_p^2,\qquad
          W_p\ge t p^{195}/6,\qquad t>p^{1000}.                    \tag{5}
\]
Indeed \(D_p\) is divisible by \(p^{100}\) and the sampling scale there exceeds \(p^{8\lfloor\log_p D_p\rfloor+203}\).
At least \(W_p/2-t\ge W_p/3\) remaining points thus contribute a strictly negative multiple of their subgroup sum on the diagonal at \(o\).
All other contributions there are nonpositive.
These points are incident to at least \(W_pD_p/(3p)\) distinct selected lines by counting incidences.
Each line contributes \(\ell_p-1\) distinct nonidentity elements and these sets are pairwise disjoint by the two-factor case of the short relation argument.
Consequently the set
\[
           T:=\operatorname{supp}((B_N)_{oo})\cap(\Lambda_p\setminus\{1\})
\]
has cardinality at least \(A\).

### Where the suffix product becomes unique

Keep only paths from input \(o\) to the selected output value at \(o\).
The signed sum of these paths gives the diagonal entry by the gate equations, so every label in \(T\) occurs.
At each vertex on such a path consider the set of products of suffixes from that vertex to the output value.
Along a directed edge this cardinality cannot increase, since right multiplication by the edge label injects the suffix products at its head into those at its tail.
It starts above one by the bound on \(|T|\), and ends at one by the empty suffix.
Every path therefore crosses exactly one edge where this cardinality drops to one.
There are at most \(2s\) such edges by the bound on the number of incoming edges per gate.

For each \(y\in T\), choose one path giving \(y\) and assign \(y\) to its crossing edge.
This partitions \(T\) into sets \(T_i\) indexed by the crossing edges.
At the tail of edge \(i\) all suffixes using that edge first give the same product \(d_i\).
Choose a suffix there with another product \(d'_i\), and put \(g_i:=d'_i d_i^{-1}\ne1\).
For each \(y\in T_i\), retaining its chosen prefix to the tail and switching to this other suffix gives a path of product \(g_i y\).
In view of (4), at most \(M\) elements of \(g_iT_i\) are in \(\Lambda\), and all others belong to \(g_i\Lambda_p\cap\mathcal E_o\).
Summing proves the first inequality of (2).

For the second, put \(U_i:=g_iT_i\setminus\Lambda\) and \(h:=\sum_i|U_i|\), so \(A\le 2sM+h\).
If \(g_i=g_j\) with \(i\ne j\), then \(U_i,U_j\) are disjoint by the original partition.
Otherwise \(|U_i\cap U_j|\le M\) by (4) applied to \(g_j^{-1}g_i\).
Counting multiplicities on \(\mathcal E_o\) and applying Cauchy–Schwarz gives
\[
       h^2\le E_o\left(h+\sum_{i\ne j}|U_i\cap U_j|\right)
                \le E_o(h+4s^2 M).
\]
Thus \(h\le E_o+2s\sqrt{ME_o}\), proving (2).

### Cost relative to the logarithm

By (5), \(A/M\ge t p^{193}/36\).
The first inequality of (2) gives the first line of (3).
For \(s\le tN\le tp^2\) it gives \(R_o/M\ge p^{191}/72-1>p^{191}/100\) for large \(N\).
If \(E_o/M\le p^{382}/10^4\), the second inequality in (2) would imply
\[
        t p^{193}/36\le 2tp^2(1+p^{191}/100)+p^{382}/10^4 ,
\]
which fails for large \(p\) since \(t>p^{1000}\).
This proves (3).

Finally \(\log q\ge N/2\) by the [binomial estimate in C478](Yin_C_A0478_v1.md#one-involution-for-all-primes).
For every positive integer \(j\), the product of primes in \((j,2j]\) divides \(\binom{2j}{j}\le4^j\).
Taking successive powers of two for \(j\) up to the last one below \(N\) gives \(\log q\le4N\log 2\).
Thus \(L(B_N)\) has order \(tN\).
Since \(H(n)\ge n\), divergence of the ratio in the statement forces \(s=o(tN)\).
The lower bounds count distinct products before cancellations and apply separately to every diagonal coordinate.
They give no upper bound on the number of products that a signed circuit can cancel.

## Current assessment

[Selected decision](#decision-reviewed-necessary-cancellations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T19:52 |
| status | open |
| reason | The short relations, overlap estimate and circuit bounds have a candidate proof awaiting independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral estimates and required cancellations for the unextended matrix in any overgroup. |
| argument | [Argument](#argument) | Planar short relations, translate intersections, diagonal support and the count using alternative suffixes. |
| dependency | [C477](Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression) | The affine data, point degree, incidence girth, interpolation, modular identity and size bounds in (1) and (5). |
| dependency | [Ope26a, Section 3.1 and Lemma 3.2](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | The group presentation, embedded point groups and planar argument on pp. 7–9, inspected directly for the modification with a distinguished black vertex. |
| dependency | [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) | The elementary lower estimate for the product of the selected primes. |
| support | [L103](../ledger/Yin_L_A0103_v1.md#a-target-without-the-stable-letters) | Origin of the matrix, with its input properties derived here. |
| support | [C482](Yin_C_A0482_v1.md#statement) | Circuit model, negative logarithmic integral, cost function and the purpose of testing the ratio. |

### Decision reviewed-necessary-cancellations

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:20 |
| status | proved |
| reason | The incidence diagram bounds short relations and hence translate intersections. Counting the complete products through the circuit gives the asserted necessary cancellation estimates in any overgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral estimates and required cancellations for the unextended matrix in any overgroup. |
| argument | [Argument](#argument) | Planar short relations, translate intersections, diagonal support and the count using alternative suffixes. |
| dependency | [C477](Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression) | The affine data, point degree, incidence girth, interpolation, modular identity and size bounds in (1) and (5). |
| dependency | [Ope26a, Section 3.1 and Lemma 3.2](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | The group presentation, embedded point groups and planar argument on pp. 7–9, inspected directly for the modification with a distinguished black vertex. |
| dependency | [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) | The elementary lower estimate for the product of the selected primes. |
| support | [L103](../ledger/Yin_L_A0103_v1.md#a-target-without-the-stable-letters) | Origin of the matrix, with its input properties derived here. |
| support | [C482](Yin_C_A0482_v1.md#statement) | Circuit model, negative logarithmic integral, cost function and the purpose of testing the ratio. |
| review | [Independent finding R427](../audits/reviews/Yin_R_A0427_v1.md#finding) | Full statement including the vertex with prescribed cyclic order, the two suffix bounds, spectral estimates and the limits on unrestricted circuits. |

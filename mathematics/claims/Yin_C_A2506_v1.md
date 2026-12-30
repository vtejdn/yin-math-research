---
author: Yin
---

# Kernel comparison on graphs of large girth without a degree bound

I obtained this comparison for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
The graph of [C2501](Yin_C_A2501_v1.md#statement) separates the row and column labels.
Here we identify them and allow both directions of an edge.
The trace estimate in [C2275](Yin_C_A2275_v1.md#inverting-inside-the-kernel) suggests inverting a metric on the actual kernel.
The new point is a choice of weights on oriented edges whose total trace is at most three times the dimension on the vertices.

## Statement

### Twisting the edges independently

Fix a finite simple undirected graph \(\Gamma\) of girth greater than \(2L\), \(L\ge1\) integral, allowing forests.
Use a von Neumann algebra \(\mathcal M\) with faithful normal tracial state, summed matrix trace \(\mathrm t\), and range dimension \(r\).
Give each vertex its own input and output sizes, allowing zero, with respective totals \(n,m\).
Let \(T\) be an \(m\)-by-\(n\) block matrix over \(\mathcal M\) with \(T_{vw}=0\) for distinct nonadjacent vertices \(v,w\).

Orient each edge once.
In the spatial tensor product with the group von Neumann algebra of the free group on these edges use the independent regular generators \(u_e\) and product trace.
Define \(\widehat T\) by multiplying \(T_{vw}\) by \(u_e\) and \(T_{wv}\) by \(u_e^{-1}\) for the chosen orientation from \(v\) to \(w\).
Retain all vertex blocks \(T_{vv}\).
Let \(E,\widehat E\) take the vertex diagonal, applying the group trace as well in the second case.
For a corresponding pair of kernel projections \(p,\hat p\) put \(q=E(p)\) and \(\hat q=\widehat E(\hat p)\).
Use \(\|\cdot\|_1\) for trace norm.

For a **self-adjoint** matrix \(H\) with matching input and output sizes at each site there is a vertex diagonal \(b\) satisfying
\[
           0\le b\le q,\quad b\le\hat q,\qquad
           \mathrm t(\hat q-b)\le\mathrm t(q-b)\le \frac{5n}{L+1}.     \tag{1}
\]
For general \(T\) one has
\[
       0\le r(\widehat T)-r(T)\le \frac{5(n+m)}{2(L+1)}.               \tag{2}
\]
There is also a common lower bound as in (1) with \(5(n+m)/(L+1)\) on the right.
No restriction on degrees, block norms or the number of sites is needed.

For \(s>0\), \(f_s(t)=s/(s+t)\) and \(z=x+iy\), \(x\) real, \(y>0\), one has
\[
 \begin{split}
 \| E f_s(T^*T)-\widehat E f_s(\widehat T^*\widehat T)\|_1
             &\le \frac{10(n+2m)}{L+1},\\
 y\big\| E((H-z)^{-1})-\widehat E((\widehat H-z)^{-1})\big\|_1
             &\le \frac{15n}{L+1}.                                   \tag{3}
 \end{split}
\]

### Short cycles of the coefficient matrix

In particular let \(D\) be a unital complex \(*\)-division subring of \(L^0(\mathcal M)\).
For fixed \(X\ne0,A_1,\ldots,A_s\) in \(D\) and \(q\ge2\) integral use
\[
             T=X\otimes I_N+q\sum_i A_i\otimes Y_i,\qquad
                   Y_i\in M_N(\mathbb Z).
\]
Use the simple graph with one vertex per index, linking distinct indices whenever either off-diagonal entry between them is nonzero.
Here we do not assume any girth at the outset.
If \(W\) is any vertex set meeting all cycles of length at most \(2L\), then for every fixed \(d\ge1\) integral and \(q\) sufficiently large in terms of \(d\) and the fixed coefficients,
\[
                 r(T)\ge \left(\frac d{d+1}-\frac5{L+1}\right)(N-|W|).
                                                                    \tag{11}
\]
For \(r(T)\le\alpha N\) with any fixed \(0\le\alpha<1\), this forces linearly many vertex-disjoint cycles of bounded length for large \(q\), even with unbounded degrees and heights.
This applies to \(\mathbb CG\) for integral complex group ranks, as in [C2504](Yin_C_A2504_v1.md#statement).

## Argument

### Resolvents of branches

The rank order in (2) holds without any girth condition by [C1128 (1)](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) for the identity representation of \(\mathcal M\).
Sending all letters to one defines a competing rank over \(\mathcal M[F]\) with the same coefficient rank.
In particular \(\mathrm t(\hat q)\le\mathrm t(q)\).

Consider \(H=H^*\) and omit sites of size zero.
Write \(h_v=H_{vv}\) and \(w\sim v\) for neighbors.
The rooted tree at \(v\) has as vertices the walks from \(v\) without immediate reversal, including the empty walk.
Link each nonempty walk to its prefix of length one less.
Lift \(H\) to this tree by the endpoint labels.
It is bounded, for example by finite degree and bounded entries for this fixed graph.
For \(\epsilon>0\) write \(M_v\) for the root block of its resolvent at \(i\epsilon\), in the convention \((H-i\epsilon)^{-1}\).
This is exactly \(\widehat E((\widehat H-i\epsilon)^{-1})_{vv}\).
Indeed in the left regular representation, starting at \(v\) and the identity group element, different paths without immediate reversal give different reduced words.
The oriented edge letters or their inverses record all steps and cancel on reversal, giving precisely the lifted tree, with the coefficient space at each site.
Use \(m_{v\to w}\) for the root resolvent at \(v\) with the entire branch starting toward \(w\) removed.
All root blocks belong to the respective matrices over \(\mathcal M\) by compression, or by polynomial approximation on a bounded interval.

For \(J\) equal to all neighbors of \(v\) or all except \(w\), the corresponding root block \(m\) satisfies
\[
            m^{-1}=h_v-i\epsilon-\sum_{t\in J}H_{vt}m_{t\to v}H_{tv}. \tag{4}
\]
This follows by the Schur complement since the complementary branches are disjoint and each shifted operator is invertible.
Put \(A=\operatorname{Im}(-m^{-1})\), writing \(A_v\) or \(A_{v\to w}\) accordingly.
Then \(A\ge\epsilon I\) and
\[
                   \operatorname{Im}m=m A m^*=m^* A m.
\]
Use the following operators for every ordered neighboring pair:
\[
    P_{vw}=A_v^{-1/2} A_{v\to w}^{1/2},\qquad
    Q_{vw}=A_v^{-1/2} H_{vw} m_{w\to v} A_{w\to v}^{1/2}.
\]
Taking imaginary parts in (4) gives
\[
     P_{vw}P_{vw}^*+Q_{vw}Q_{vw}^*=I_v,\qquad
     \sum_{w\sim v}Q_{vw}Q_{vw}^*=I_v-\epsilon A_v^{-1}.             \tag{5}
\]

### Propagation to the next level

For a vector \(\xi\) in the actual kernel of \(H\), define vertex rows \(Z_v\) and edge rows \(B_{vw}\) by
\[
  Z_v\xi=A_v^{-1/2}M_v^{-1}\xi_v,\qquad
  B_{vw}\xi=A_{v\to w}^{-1/2}
                  (m_{v\to w}^{-1}\xi_v+H_{vw}\xi_w).
\]
Use these same row matrices on the whole space.
By (4), for \(C=Z_v\) or \(C=B_{vw}\) and the corresponding \(J,A\),
\[
 C\xi=A^{-1/2}\left(-i\epsilon\xi_v-
                  \sum_{t\in J}H_{vt}m_{t\to v} A_{t\to v}^{1/2}B_{tv}\xi\right).
\]
The row acting here on \(\sqrt\epsilon\,\xi_v\) and the \(B_{tv}\xi\) times its adjoint is the identity by (4).
Thus
\[
         \|C\xi\|^2\le\epsilon\|\xi_v\|^2+\sum_{t\in J}\|B_{tv}\xi\|^2. \tag{6}
\]
To pay for a whole level simultaneously, use (4) also in the form
\[
              P_{vw} B_{vw}=Z_v+ Q_{vw} B_{wv}.                      \tag{7}
\]
This holds on the whole space.

Define the positive matrix
\[
 \begin{split}
 W_{vw}&=I_v-P_{vw}^*P_{vw}+2Q_{wv}^*Q_{wv},\\
 S&=2\sum_v Z_v^* Z_v+\sum_v\sum_{w\sim v} B_{vw}^* W_{vw} B_{vw}.
 \end{split}
\]
By (5) all weights are positive semidefinite and
\[
                    \sum_v\sum_{w\sim v}\mathrm t(W_{vw})\le3n.       \tag{8}
\]
Indeed the first two terms of \(W_{vw}\) together have trace \(\mathrm t(Q_{vw}Q_{vw}^*)\).
Of the edge weights at most \(2n\) in trace is needed for the terms with reversed indices.
For **any** collection of ordered edges with distinct first endpoints one has
\[
                     \sum_{(v,w)} B_{vw}^* B_{vw}\le S.                \tag{9}
\]
Split the identity in this quadratic form as \(I_v-P_{vw}^*P_{vw}\) and \(P_{vw}^*P_{vw}\).
By (7) the second part costs at most \(2Z_v^*Z_v\) and \(2B_{wv}^*Q_{vw}^*Q_{vw}B_{wv}\), all available in \(S\).

Start at any row \(C=Z_v\) or \(B_{vw}\).
Follow walks from \(v\) without immediate reversal, omitting the first step to \(w\) for the second start.
Let \(F_0=\|C\xi\|^2\) and at level \(j\ge1\) sum \(\|B_{tu}\xi\|^2\) over the endpoints \(t\) with predecessor \(u\) to obtain \(F_j\).
Through level \(L\) all sites reached are distinct, since a repetition would contain a cycle of length at most \(2L\).
Consequently (6) gives \(F_0\le F_j+\epsilon\|\xi\|^2\) for \(1\le j\le L\).
In fact \(\sum_{j=0}^L F_j\le\langle S\xi,\xi\rangle\) by (9) applied once to all the edges over the levels, including the initial edge for a \(B_{vw}\) start.
For a \(Z_v\) start, \(v\) is never the first endpoint of an edge row in the sum, so the proof of (9) leaves \(2Z_v^*Z_v\) available to cover \(F_0\).
With \(p\) the actual kernel projection and \(\eta=1/(L+1)\), averaging gives
\[
              p C^* C p\le p(\epsilon I+\eta S)p                     \tag{10}
\]
for every starting row.

### A lower bound common to the two kernels

Let \(K\) be the inverse of the right side of (10) in the \(p\)-corner and zero on its complement, taking zero for an empty corner.
Thus \(C K C^*\le I\) for every row in (10).
For the vertex row this means
\[
                K_{vv}\le M_v A_v M_v^*=\operatorname{Im} M_v.
\]
Also \(\epsilon K\le p\).
So \(b_\epsilon=\epsilon E(K)\) lies below \(q\) and below
\[
       \epsilon\,\widehat E\operatorname{Im}(\widehat H-i\epsilon)^{-1}
                  =\widehat E f_{\epsilon^2}(\widehat H^2).
\]
The trace loss is
\[
 \mathrm t(q-b_\epsilon)=\eta\,\mathrm t(K S)
   \le \eta\left(2n+\sum_v\sum_{w\sim v}\mathrm t(W_{vw})\right)
   \le5\eta n
\]
by the vertex and edge row bounds and (8).
A weak star limit point as \(\epsilon\downarrow0\) gives (1) by spectral calculus, normality and the rank order.

### Dilation and graph projections

Apply (1) to the self-adjoint matrix with off-diagonal entries \(T,T^*\) and zero diagonal in the decomposition into the output and input spaces, regrouped at each site.
Edge twisting respects adjoints and its nullity is \(n+m-2r(\widehat T)\) after twisting.
This gives (2) and the common lower bound for the kernel of \(T\) by compression.

Use this last comparison on the equations \(U\xi-\zeta=0\) for a matrix \(U\) of the same shape and pattern as \(T\), locating each output variable at its own site.
They have input size \(n+m\) and output size \(m\).
The graph projections therefore differ after expectation by at most \(10(n+2m)/(L+1)\) in trace norm, by subtracting the common lower bound from both.
With \(U=T/\sqrt{s}\), compression to the original input gives the first line of (3).
For \(U=(H-xI)/y\) the graph projection has diagonal blocks \(a=(1+U^2)^{-1},1-a\) and both other blocks \(c=Ua\).
Writing \(\Delta\) for the difference after expectation, the two diagonal blocks of the difference are \(\Delta a,-\Delta a\), the off-diagonal blocks \(\Delta c\).
In the basis \((1,\pm i)/\sqrt2\) this has zero diagonal with off-diagonal blocks \(\Delta a\pm i\Delta c\).
Its trace norm is twice \(\|\Delta(c+ia)\|_1\).
Since \(c+ia=y(H-z)^{-1}\), this proves (3).

### Packing cycles

For (11) use the common invertible left multiplier from [C2504](Yin_C_A2504_v1.md#excluding-small-trees) to make all fixed coefficients bounded without changing ranks or the graph.
Pass to the principal matrix off \(W\).
Its rank is at most \(r(T)\) and its twisted rank is at least \(d(N-|W|)/(d+1)\) by [C2504 (3)](Yin_C_A2504_v1.md#decision-reviewed-singular-forest).
Apply (2) to this principal matrix to obtain (11).
Choose \(d,L\) making the factor \(\beta=d/(d+1)-5/(L+1)\) strictly greater than \(\alpha\).
The vertices in a maximal disjoint family of cycles of length at most \(2L\) meet all such cycles.
Hence the family has at least \((1-\alpha/\beta)N/(2L)\) members.

## Current assessment

[Selected decision](#decision-reviewed-weighted-edges)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:28 |
| status | open |
| reason | Independent verification is pending for the edge weights, kernel comparison, resolvents and cycle packing. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All comparisons (1) through (3) and cycle bounds including (11). |
| argument | [Argument](#argument) | Tree recursion, weighted inequalities, kernel inversion, graph projections and principal deletions. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Greatest rank (1) with spatial free group labels for the rank order. |
| dependency | [C2504](Yin_C_A2504_v1.md#decision-reviewed-singular-forest) | Twisted kernel estimate (3), common bounded reduction and the case of integral group ranks. |

### Decision reviewed-weighted-edges

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:32 |
| status | proved |
| reason | I accept the comparison because all levels through the chosen radius have distinct first endpoints and (9) pays for their sum once. The review verifies the simultaneous estimate, the compression at every scale and the application after principal deletion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All comparisons (1) through (3) and cycle bounds including (11). |
| argument | [Argument](#argument) | Tree recursion, weighted inequalities, kernel inversion, graph projections and principal deletions. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Greatest rank (1) with spatial free group labels for the rank order. |
| dependency | [C2504](Yin_C_A2504_v1.md#decision-reviewed-singular-forest) | Twisted kernel estimate (3), common bounded reduction and the case of integral group ranks. |
| review | [R2478](../audits/reviews/Yin_R_A2478_v1.md#finding) | Independent verification of the full statement and proof including the explicit application of (9), all constants and both dependency interfaces. |

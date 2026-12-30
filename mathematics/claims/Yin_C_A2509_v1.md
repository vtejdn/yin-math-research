---
author: Yin
---

# Rank comparison through sets of sites and disjoint dense subgraphs at every fixed size

I obtained this result for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
A collection of short cycles can lie entirely inside small sets of sites.
I compare ranks while retaining the whole matrix within each set.
To keep the error independent of the number and sizes of the sets, I start the propagation of [C2506](Yin_C_A2506_v1.md#statement) at all sites of one set simultaneously.
For integral multiples the comparison forces many large subgraphs which stay connected after deletion of any one vertex.

## Statement

### A comparison using the incidence graph

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal tracial state, using the summed trace \(\mathrm t\) on matrices and range dimension \(r\).
Take finitely many sites \(v\) with input and output sizes of totals \(n,m\), and a finite list of nonempty sets \(C\) of sites.
Use the bipartite graph of sites and sets joined by membership.
Assume its girth is greater than \(4L+2\) for an integer \(L\ge1\), with no degree or set size bounds.

Take a block matrix \(T\) over \(\mathcal M\) whose off-diagonal blocks are zero unless both sites occur in a common set.
For distinct sites this set, when present, is unique by the girth condition.
Keep the diagonal in \(\widehat T\), and for \(v\ne w\) in \(C\) use
\[
           \widehat T_{vw}=T_{vw}\otimes u_{vC}u_{wC}^{-1}
\]
with distinct regular generators of a free group at each incidence in a separate tensor factor, and product trace.
Nonedges stay zero.
Then
\[
             \boxed{\quad 0\le r(\widehat T)-r(T)
                               \le\frac{5(n+m)}{2(L+1)}.\quad}        \tag{1}
\]
For \(T=H=H^*\) with equal input and output sizes at each site, take \(q_0,\hat q_0\) to be the vertex diagonals of the kernel projections, applying also the free group trace in the second case.
There is a vertex diagonal \(b_0\) with
\[
           0\le b_0\le q_0,\quad b_0\le\hat q_0,\qquad
           \mathrm t(\hat q_0-b_0)\le\mathrm t(q_0-b_0)
                                        \le\frac{5n}{L+1}.           \tag{2}
\]
The rank estimate (1) holds also for affiliated entries.

### A consequence for integral multiples

Use a unital complex \(*\)-division subring \(D\subset L^0(\mathcal M)\).
Take \(N\ge1\) sites with input and output sizes between one and \(b\), diagonal blocks \(X_v+qY_v\) where \(X_v\) comes from a fixed finite list over \(D\), and all off-diagonal blocks over \(q\Lambda\).
Here \(b\) is fixed, \(q\) is a positive integer and the entries of all \(Y_v\) are in the same fixed finitely generated additive subgroup \(\Lambda\subset D\).
Write \(G\) for the simple graph with one edge for either or both nonzero directions between distinct sites, without any girth assumption.
Suppose
\[
                          r(T)\le\sum_v r(X_v)-\gamma N              \tag{3}
\]
for a fixed \(\gamma>0\).

Choose \(L\ge1\) with \(5b/(L+1)<\gamma/4\) and put \(K=2L+1\).
For **each** integer \(R\ge3\), once \(q\) is sufficiently large in terms of these parameters and the fixed data, \(G\) has vertex-disjoint subgraphs covering at least \(\gamma N/(2b)\) sites, each with \(h\) vertices and \(e\) edges satisfying
\[
                   R\le h\le K(R-1),\qquad
                   e\ge h-1+\frac{h-2}{K-2}.                          \tag{4}
\]
Each is connected after deleting any one of its vertices and can be taken induced.
The lower bound on coverage and \(K\) are independent of \(R\).
The threshold for \(q\) need not be uniform in \(R\).

## Argument

### Branches reached through a whole set

The rank order follows by [C1128 (1)](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity), specializing all generators to one for the competing rank.
For (2) omit sites of size zero and empty sets left by this omission.
Write \(h_v=H_{vv}\).
Fix \(\epsilon>0\).
Use the tree of walks without immediate reversal in the incidence graph, rooted at a site \(v\).
Only the site copies carry vector coordinates.
Each set copy connects all its neighboring site copies by the corresponding off-diagonal blocks of \(H\).
Keep the diagonal blocks at the sites.
This lifted self-adjoint operator is bounded by the finite degree and norm bounds for the given finite problem.

Write \(M_v\) for the root block of its resolvent at \(i\epsilon\) in the convention \((H-i\epsilon)^{-1}\).
This is the \(v\) diagonal of the free group expectation of \((\widehat H-i\epsilon)^{-1}\).
Indeed a step from \(w\) through \(C\) to \(v\) prepends \(u_{vC}u_{wC}^{-1}\).
The reduced incidence words starting at a fixed root give distinct copies in the regular representation, and cancelling a reversal implements the step to another neighbor of the same set copy.
Thus the indicated subspace containing the root at the identity is reducing.
All compressed resolvents have entries in \(\mathcal M\) by polynomial approximation.

Write \(m_{vC}\) for the root block with the initial branch through \(C\) omitted.
For a root block \(m\) put \(A=\operatorname{Im}(-m^{-1})\), writing \(A_v,A_{vC}\) for \(M_v,m_{vC}\).
These blocks \(m\) are invertible by the Schur complement at the root, since the complementary self-adjoint operator also has an invertible shift.
For \(v\in C\) put \(J=C\setminus\{v\}\), \(h_{vC}=H_{v,J}\) and
\[
    G_{vC}=\left(\operatorname{diag}_{w\in J}m_{wC}^{-1}
                       + (H_{wt}\mathbf1_{w\ne t})_{w,t\in J}\right)^{-1},
       \qquad D_{vC}=\operatorname{diag}_{w\in J}A_{wC}.
\]
Use empty matrices for empty \(J\).
After removing the root, compression of the shifted branch inverse to these sites gives exactly \(G_{vC}\).
In fact the subtrees past those sites are separate and only the displayed off-diagonal blocks link them.
Another Schur complement gives, with \(\mathcal I\) all incident sets or all except the omitted one,
\[
   m^{-1}=h_v-i\epsilon-\sum_{C\in\mathcal I}h_{vC}G_{vC}h_{vC}^*,
   \qquad
   A=\epsilon I+\sum_{C\in\mathcal I}
          h_{vC}G_{vC}D_{vC}G_{vC}^*h_{vC}^*.                       \tag{5}
\]
Here \(\operatorname{Im}G_{vC}=G_{vC}D_{vC}G_{vC}^*\) by inversion, and \(A\ge\epsilon I\) follows also from positivity of the imaginary part of each branch resolvent.

### Weights on all the sites of one set

Define
\[
  P_{vC}=A_v^{-1/2} A_{vC}^{1/2},\qquad
  Q_{vC}=A_v^{-1/2}h_{vC}G_{vC}D_{vC}^{1/2}.
\]
Extend \(Q_{vC}\) to all coordinates in \(C\) by a zero column block at \(v\).
Then (5) gives
\[
       P_{vC}P_{vC}^*+Q_{vC}Q_{vC}^*=I_v,\qquad
       \sum_{C\ni v}Q_{vC}Q_{vC}^*=I_v-\epsilon A_v^{-1}.            \tag{6}
\]
On actual vectors \(\xi\) put
\[
   Z_v\xi=A_v^{-1/2}M_v^{-1}\xi_v,\qquad
   B_{vC}\xi=A_{vC}^{-1/2}(m_{vC}^{-1}\xi_v+h_{vC}\xi_J),\qquad
   B_C=(B_{wC})_{w\in C}\quad\text{stacked}.
\]
In particular
\[
       (B_{wC}\xi)_{w\in J}
              =D_{vC}^{-1/2}(G_{vC}^{-1}\xi_J+h_{vC}^*\xi_v).
\]
Using (5) with and without \(C\) therefore gives
\[
                      P_{vC}B_{vC}= Z_v+Q_{vC} B_C.                  \tag{7}
\]
For \(H\xi=0\), take \(U=Z_v\) or \(U=B_{vC_0}\), with \(\mathcal I\) all incident sets or all except \(C_0\).
Then
\[
            \|U\xi\|^2\le\epsilon\|\xi_v\|^2+
               \sum_{C\in\mathcal I}\sum_{w\in C\setminus\{v\}}
                                              \|B_{wC}\xi\|^2.       \tag{8}
\]
Indeed \(U\xi\) is the row with blocks \(-i\sqrt\epsilon I\) and \(-h_{vC}G_{vC}D_{vC}^{1/2}\), multiplied on the left by \(A^{-1/2}\), applied to \(\sqrt\epsilon\,\xi_v\) and the displayed child vectors.
This follows by substituting the preceding formula for the stack on \(J\) and using the \(v\) equation of \(H\).
The resulting row times its adjoint is the identity by (5).

Use the weights
\[
  W_C=\operatorname{diag}_{v\in C}(I_v-P_{vC}^*P_{vC})
                                 +2\sum_{v\in C} Q_{vC}^*Q_{vC},
  \qquad
  S=2\sum_v Z_v^*Z_v+\sum_C B_C^* W_C B_C.
\]
By (6) the \(W_C\) are positive semidefinite and \(\sum_C\mathrm t(W_C)\le3n\).
For any collection of rows of type \(Z_v\) or \(B_{vC}\), using each site \(v\) at most once in total, the sum of their Grams is at most \(S\).
Indeed for \(B_{vC}\) split the identity as \(I_v-P_{vC}^*P_{vC}\) and \(P_{vC}^*P_{vC}\).
The second term costs at most \(2Z_v^*Z_v+2B_C^*Q_{vC}^*Q_{vC}B_C\) by (7), with the first term already included in the diagonal part of the weight.

Let the starting operator \(U_0\) be \(Z_v\) or the **whole stack** \(B_C\).
Iterate (8) simultaneously from its rows through \(L\) generations.
The sites occur on walks without immediate reversal in the incidence graph, starting at \(v\) or \(C\) and reaching distance at most \(2L+1\) in the walk tree.
All sites in all generations including the start are distinct downstairs.
A repetition along a walk or between two branches would otherwise give a simple cycle of length at most \(4L+2\).
Consequently the sum of squared row norms over all generations applied to \(\xi\) is at most \(\langle S\xi,\xi\rangle\).
Also the initial squared norm is at most the sum at each generation plus \(\epsilon\|\xi\|^2\), since each preceding site contributes its error only once for this bound.
With \(p\) the actual kernel projection, averaging gives
\[
             p U_0^* U_0 p\le p(\epsilon I+S/(L+1))p.                 \tag{9}
\]

### Inverting and compressing

Take the inverse \(J_0\) of the right side of (9) in the \(p\)-corner and zero elsewhere.
Then \(U_0 J_0 U_0^*\le I\) in both cases.
In particular \((J_0)_{vv}\le M_v A_v M_v^*=\operatorname{Im}M_v\), and also \(\epsilon J_0\le p\).
The vertex diagonal of \(\epsilon J_0\) thus lies below \(q_0\) and below the corresponding diagonal with free group expectation of \(\epsilon^2(\epsilon^2+\widehat H^2)^{-1}\).
The trace loss is
\[
  \mathrm t(p-\epsilon J_0)=\frac{\mathrm t(SJ_0)}{L+1}
           \le\frac{2n+\sum_C\mathrm t(W_C)}{L+1}\le\frac{5n}{L+1}.
\]
This uses \(B_C J_0 B_C^*\le I\) for the full weight including its off-diagonal entries.
Take a weak star limit point of the diagonals as \(\epsilon\downarrow0\).
Spectral calculus, normality and the rank order give (2).

The self-adjoint dilation with off-diagonal blocks \(T,T^*\), regrouped by site, has nullity \(n+m-2r(T)\) and labelling commutes with the dilation.
This proves (1).
For affiliated \(T\) first multiply each scalar row on the left by the inverse of one plus the sum of its entries times their adjoints.
This makes the row bounded by polar decomposition without changing either rank or interfering with the labels.

### Joining edge sets along short incidence cycles

Initially make each edge of \(G\) a member, retaining both its vertex set and the edge itself.
At any stage the members partition the edges, and their vertex sets define the incidence graph.
Whenever this graph has a simple cycle of length at most \(4L+2=2K\), merge its \(j\) members into one, with their union of vertices and edges.
Here \(2\le j\le K\).

Every resulting member is connected and remains connected after removing any single vertex, allowing a singleton to be connected.
Indeed on a cycle each participating member has two distinct connecting vertices.
Deleting a vertex leaves each part nonempty and connected and destroys at most one of the indicated connections, since the connecting vertices of a simple incidence cycle are distinct.
The remaining connections suffice also when \(j=2\).

For every member with \(e\) edges and \(h\) vertices,
\[
                         e-h+1\ge (e-1)/(K-1).                       \tag{10}
\]
This holds at the start.
In a merge the edge counts add while the new vertex count is at most the sum of the old counts minus \(j\), using the \(j\) distinct connecting vertices.
Thus the left side increases by at least one over the sum of the old left sides, whereas the required right side increases by \((j-1)/(K-1)\le1\).
This gives (10), equivalent to the edge bound in (4).

At the first merge reaching at least \(R\) vertices, extract the member and remove all its sites from the graph.
It has at most \(K(R-1)\) vertices.
Restart from individual edges in the remaining induced graph.
The process terminates since extractions decrease the vertex count and each merge reduces the number of members.
We can add all induced edges within each extracted set without harming any conclusion.

Write \(W\) for the union extracted and \(N'=N-|W|\).
If \(N'=0\), (3) implies \(\gamma\le b\) and coverage holds.
Otherwise, at termination the remaining members have size less than \(R\), cover every remaining edge and have incidence girth greater than \(4L+2\).
Use the principal restriction \(T'\) to the remaining sites.
Within each member take the actual off-diagonal entries divided by \(q\), with zeros on missing edges.
Then [C2508 (2)](Yin_C_A2508_v1.md#decision-reviewed-incidence-rank) with size bound \(\max(b,R)\) and error \(\gamma/4\) gives the twisted rank lower bound for large \(q\).
By (1),
\[
      r(T)\ge r(T')\ge
          \sum_{v\notin W} r(X_v)
               -\left(\frac{\gamma}{4}+\frac{5b}{L+1}\right)N'.
\]
Here the analytic loss uses only the site dimensions, still at most \(b\), independently of the size bound for the members.
Together with (3) this gives \(b|W|\ge\gamma N/2\), as claimed.

## Current assessment

[Selected decision](#decision-reviewed-dense-subgraphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:45 |
| status | open |
| reason | Independent verification is pending for the full-set weights and the extraction of disjoint subgraphs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both operator bounds, affiliated extension, size and edge bounds, connectivity and coverage for each fixed size threshold. |
| argument | [Argument](#argument) | Tree compression and Schur complements, simultaneous propagation, trace comparison, merges and final rank estimate. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Greatest rank (1) with spatial free group labels for the rank order. |
| dependency | [C2508](Yin_C_A2508_v1.md#decision-reviewed-incidence-rank) | Uniform rank estimate (2) for the spatial lift with sets of bounded size. |

### Decision reviewed-dense-subgraphs

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:49 |
| status | proved |
| reason | I accept the proof because the simultaneous estimate for a whole set controls its full weight and the comparison cost uses only the site dimensions. The review verifies the merge invariant and the coverage bound independently of the size threshold. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both operator bounds, affiliated extension, size and edge bounds, connectivity and coverage for each fixed size threshold. |
| argument | [Argument](#argument) | Tree compression and Schur complements, simultaneous propagation, trace comparison, merges and final rank estimate. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Greatest rank (1) with spatial free group labels for the rank order. |
| dependency | [C2508](Yin_C_A2508_v1.md#decision-reviewed-incidence-rank) | Uniform rank estimate (2) for the spatial lift with sets of bounded size. |
| review | [R2482](../audits/reviews/Yin_R_A2482_v1.md#finding) | Independent verification of the full operator and graph arguments, all quantifiers and both inputs. |

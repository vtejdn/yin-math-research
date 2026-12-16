---
author: Yin
---

# How many repeated sites can obstruct a left inverse?

<a id="statement"></a>
## An estimate from the number of colors

Take the [stacked system](Yin_C_F0483_v1.md#statement)
\[
      D=\operatorname{col}_{j=1}^d(I_m\otimes W_j-A_j\otimes I_n),
              \qquad d\ge2 .
\]
All upper triangle variables across the Hermitian inputs are independent, the strict uppers are centered with second absolute moment \(1/n\), and the diagonals \(x_{ij}=(W_j)_{ii}\) are real.
Set the following conditions on the fixed channel matrices.

* Each \(A_j\) is Hermitian with \(|A_j|\ge R I_m\) for some \(R>2\).
* For all real \(x,x'\) and any distinct colors \(j,k\) one can take matrices \(K,K'\), measurably in \(x,x'\), satisfying
\[
        K(xI_m-A_j)+K'(x'I_m-A_k)=I_m,\qquad
                         \|K\|^2+\|K'\|^2\le\rho<1.                    \tag{1}
\]
  In particular no two of the \(A_j\)'s have a common eigenvector.

Put
\[
             E=\{i:\max_j |x_{ij}|>R/2\},\qquad
                         \Lambda_n=\mathbb E\#E .
\]
Constants may depend on the fixed channel data.
For \(d\ge3\) there is an event \(\mathcal G_n\) with
\[
      \mathbb P(\mathcal G_n^c)\le C(n^{2-d}+\Lambda_n^2 n^{1-d})
                                                                         \tag{2}
\]
on which \(D\) has a left inverse \(K_n\) satisfying
\(\mathbb E[\|K_n\|_{\rm HS}^2\mathbf1_{\mathcal G_n}]\le Cn\), using zero extension.
No Lindeberg or diagonal moment hypothesis is needed for (2).

For \(d=2\), assume also [the off-diagonal Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model) and \(\Lambda_n=o(\sqrt n)\).
Then \(\mathbb P(\mathcal G_n^c)=o(1)\) and \(\|K_n\|_{\rm HS}^2/n\) is bounded in probability with zero extension.
This extends the earlier two-color result and, for \(d\ge3\), supplies summable estimates in additional regimes of [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions).

For example the [two-dimensional channel matrices](Yin_C_F0484_v1.md#proof) with \(R=8\) and phases \((j-1)\pi/d\) for \(2\le d\le6\) satisfy (1).
In particular (2) at five colors is at most \(C/n^2\) for **arbitrary** diagonal laws.

<a id="proof"></a>
## A deterministic bound for a finite colored graph

Use a finite graph without loops on a bounded number of sites, with at most one edge per color between any pair.
Allow complex Hermitian weights of arbitrary size and arbitrary real diagonal values.
Include isolated components for each color.
For each connected component \(C\) in a single color \(j\), one can include or omit all the equations
\[
                   Y_{ij}=(x_{ij}I_m-A_j)v_i+
                       \sum_{l\in C\setminus\{i\}}w_{j,il}v_l,
                      \qquad i\in C,                                 \tag{3}
\]
taking weights zero on nonedges.
For the graph made of the included edges and all vertices, let \(H\) be an upper bound on the number of edges minus vertices plus connected components, its cycle rank.
Suppose each site satisfies one of the following requirements.

1. All its color equations are included.
2. At least two included colors are isolated there.
3. At least one included color is isolated there and the site is outside \(E\).

For \(d\ge3\), the map to the included equations has a uniform positive lower singular bound if
\[
         H<d-2,\qquad\text{or}\qquad H=d-2\ \text{and}\ \# E\le1       \tag{4}
\]
on these sites.
The bound depends only on the fixed data and the bound on the number of sites.

Indeed, otherwise take a sequence of unit vectors mapping to zero in the limit, with fixed graph, inclusion pattern and exceptional set by subselection.
Write \(v_i^0\) for the limiting vectors after taking a further subsequence.
Every site of type 2 or 3 has zero limit by (1) or the individual lower bound \(R/2\).
Thus every site in the nonempty support \(S_0=\{i:v_i^0\ne0\}\) has type 1.

On each included component \(C\) of color \(j\), Hermiticity gives
\[
                \left[A_j,\sum_{i\in C}v_i^0(v_i^0)^*\right]=0.         \tag{5}
\]
In fact for each vector before taking limits the commutator equals the sum of \(v_iY_{ij}^*-Y_{ij}v_i^*\) there, since the site matrix is Hermitian.
When \(C\) meets \(S_0\) in just \(i\), (5) requires \(v_i^0\) to be an eigenvector of \(A_j\).
By (1) this can happen for at most one color at each support site.

<a id="incidence"></a>
## Two exceptional sites in the equality case

Replace every included component of a single color by a new vertex joined to all its sites.
This incidence graph has the same number of connected components and cycle rank at most \(H\), since a component on \(s\) sites uses at least \(s-1\) original edges.
Equality with the original cycle rank requires all such components to be trees.
Take its subgraph on the support sites and those new vertices with \(r_C=\#(C\cap S_0)\ge2\), retaining all incidences between them.
Writing \(t=\#S_0\) and \(c\) for the number of connected components of the subgraph, its cycle rank gives
\[
         (d-1)t/2\le\sum_{r_C\ge2}r_C/2
                   \le\sum_{r_C\ge2}(r_C-1)
                   \le t-c+H .                                       \tag{6}
\]
Here the first inequality uses the preceding restriction on single support sites.
Cycle rank cannot increase on taking a subgraph, as seen by adding vertices and edges.
In particular \(t\ge2\), since each support site has at least \(d-1\) colors meeting another support site.
Thus \(H\ge 1+(d-3)t/2\ge d-2\).

For \(H=d-2\), every inequality in this reasoning must be an equality.
The support incidence subgraph is connected, has the full cycle rank, and each support site belongs to exactly one included color component meeting no other support site.
These latter components are trees, with pairwise disjoint sets of sites.
Indeed an intersection for two distinct support sites would give an additional path through two omitted component vertices and a common nonsupport site joining vertices of the connected subgraph.
This would increase the cycle rank.

Each of these latter components must contain at least one exceptional site.
To prove this let \(i\) be its sole support site, and take a unit eigenvector \(u\) parallel to \(v_i^0\) for \(A_j\), with eigenvalue \(\lambda\), \(|\lambda|\ge R\).
The scalar column \(a=(u^*v_l)_{l\in C}\) tends to a nonzero multiple of the coordinate at \(i\).
On this component write \(Z\) for the matrix of the off-diagonal weights.
If all sites there were outside \(E\), (3) would give
\[
                        \|(Z-\lambda)a\|\le(R/2)\|a\|+o(1).
\]
Consequently the spectral projection of \(\lambda Z\) onto \((-\infty,0]\) takes \(a\) to a vector of norm at most \(\|a\|/2+o(1)\).
Color the two parts of the tree by opposite signs, positive at \(i\), and denote the resulting sign diagonal by \(J\).
Then \(JZJ=-Z\) and \(Ja-a\to0\).
Conjugating the projection by \(J\) gives the same bound on the projection onto \([0,\infty)\).
The sum of the squared norms of the two projections of \(a\) is at least \(\|a\|^2\), a contradiction.
Thus there are at least \(t\ge2\) exceptional sites, contrary to (4).
This proves the deterministic lower bound, uniformly even for unbounded weights and diagonals.

<a id="expand"></a>
## Restricting to a bounded part of the visited graph

Use the [expansion with local solves](Yin_C_F0485_v1.md#statement) for \(d\ge3\).
Its edge matrices are the coordinate injections into the \(d\) rows of blocks.
At a new site, including the start, choose a pair of colors avoiding the incoming one and apply (1) as an ordinary step.
At a return the used graph is connected with cycle rank equal to the number \(h\) of returns so far.
Stop if \(h=d-1\).
At \(h=d-2\), stop if two or more distinct exceptional sites have been visited.
In every other case of a return, perform a local step, as follows.

Select as centers the current site and all sites with used degree at least three.
In the case \(d=3\) also select every visited exceptional site.
This adds at most one since a return being expanded in that case has \(h=1=d-2\).
Take all used color components meeting a center, including singletons for colors absent there.
Use the union of their site sets and include (3) in just those components, together with the equations of every color absent at any site of this union.
In particular absence here is tested on the full used graph.
All other color rows are deleted.
No omitted used edge can enter a retained row.
Indeed a used edge in a retained color at its incident site belongs to the retained component.
All edge terms not yet used are kept as continuations in the local rule.

The centers have every color equation included.
Any remaining site has used degree at most two.
It has at least two absent colors if \(d\ge4\), and for \(d=3\) it has at least one and is outside \(E\).
Thus the three site requirements hold.
The selected edge graph has cycle rank at most \(h\), with at most one exceptional site when \(h=d-2\).

The selected system has bounded size.
By this point the edge sequence consists of at most \(h\) trails, each ending at a return, since departures from a site other than the current endpoint are allowed only upon a return.
Within each trail all interior steps use a color distinct from the incoming one.
The number of vertices of degree one is at most \(2h\), and the sum of the degrees of vertices of degree at least three is bounded in terms of \(d\) by the [degree count](Yin_C_F0485_v1.md#count).
Mark all these vertices, the centers and the endpoints of all trails.
The total degree at marked sites and their number are bounded in terms of \(d\).
Every unmarked vertex has degree two with distinct incident colors, so in any fixed color it cannot be an internal vertex of a simple path.
Hence every unmarked site of a component reaching a center is adjacent to a marked site.
This bounds the size as asserted.
Now (4) supplies the lower bound for the local rule on all assignments of the selected weights with fixed diagonals.
No edge values are used to make the choices.

The resulting identity \(I=TD+B\) satisfies
\[
      \mathbb E\|T\|_{\rm HS}^2\le Cn,\qquad
      \mathbb E\|B\|_{\rm HS}^2\le C(n^{2-d}+\Lambda_n^2 n^{1-d})
\]
by (4) of the expansion result, using \(h=d-1\) without a mark and \(h=d-2\) with two distinct marks.
All rule counts and local matrix sizes are bounded by a common fixed integer.
On \(\|B\|\le1/2\) use \(K_n=(I-B)^{-1}T\).
Markov's inequality proves (2).

<a id="two"></a>
## Two colors with a growing exceptional set

Repeat the [two-color construction](Yin_C_F0483_v1.md#two) using \(E\) as defined here.
At a root choose the pair.
At later new sites outside \(E\), use the single color different from the incoming one.
This choice has inverse norm at most \(2/R<1\), so one can increase \(\rho\) to \(\max(\rho,4/R^2)<1\).
Stop upon the first return or arrival at a site of \(E\) at positive time.
Use \(O\) for the complement of \(E\) and put \(a_n=1+\Lambda_n\).

The block \(B_{OO}\) tends to zero in operator norm in probability by the [first return argument](Yin_C_F0483_v1.md#cycle).
It uses just the entry conditions, the choice rule and stopping at the first return for these terms.
The ordinary estimates give
\[
 \begin{split}
     \|B_{OE}\|_{\rm HS}&=O_{\mathbb P}(\sqrt{a_n}),&
     \|B_{EO}\|_{\rm HS}&=O_{\mathbb P}(\sqrt{a_n/n}),&
     \|B_{EE}\|_{\rm HS}&=O_{\mathbb P}(a_n/\sqrt n),\\
     \|T_O\|_{\rm HS}&=O_{\mathbb P}(\sqrt n),&
     \|T_E\|_{\rm HS}&=O_{\mathbb P}(\sqrt{a_n}).
 \end{split}
\]
Indeed the first block estimate uses one mark.
The second has one mark and one return.
The third has either two distinct marks with no return or at least one mark with one return.
For \(T_E\) mark the starting site.
These are applications of the same path estimates with ordinary steps only.

With probability tending to one, \(C=(I-B_{OO})^{-1}\) exists with norm at most two.
On this event
\[
        \|B_{EE}+B_{EO}CB_{OE}\|=O_{\mathbb P}(a_n/\sqrt n)
                                                     =o_{\mathbb P}(1) .
\]
Further restrict to norm at most \(1/2\).
On the resulting event eliminate the \(O\) rows in \((I-B)K_n=T\) to get
\[
 \begin{split}
        (K_n)_E&=(I-B_{EE}-B_{EO}CB_{OE})^{-1}(T_E+B_{EO}CT_O),\\
        (K_n)_O&=C(T_O+B_{OE}(K_n)_E).
 \end{split}
\]
The first Hilbert–Schmidt norm is \(O_{\mathbb P}(\sqrt{a_n})\), and the second is \(O_{\mathbb P}(\sqrt n+a_n)=O_{\mathbb P}(\sqrt n)\).
The formulas use the empty block convention if needed.
Invertibility of \(I-B\) and the expansion identity prove the two-color assertion.

## Current assessment

[Selected decision](#decision-incidence-reviewed)

## Assessment history

### Decision incidence-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:07 |
| status | open |
| reason | The incidence graph forces two distinct large diagonals at the critical return count. A local left inverse at earlier returns gives the probability bound, with a separate elimination for two colors. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Probability and norm bounds](#statement) | Fixed channel hypotheses, uniform bound in three or more colors and two-color regime. |
| argument | [Finite graph](#proof) | Partial row systems, compactness with unbounded weights and the commutation restriction. |
| support | [Cycle rank](#incidence) | Support counts, disjoint trees and two distinct exceptional sites. |
| support | [Local solves](#expand) | Selecting bounded systems at returns and the quantitative estimates. |
| support | [Two colors](#two) | Schur elimination and growing expected exceptional count. |
| dependency | [Stacked system](Yin_C_F0483_v1.md#statement) | Stacked system and ordinary site estimates. |
| dependency | [The off-diagonal Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model) | Two-color condition only. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Application to affine input limits. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Application to polynomial limits. |
| dependency | [Two-dimensional channel matrices](Yin_C_F0484_v1.md#proof) | Verification of the two-color block inequalities for the earlier family. |
| dependency | [Expansion with local solves](Yin_C_F0485_v1.md#statement) | Estimates with local equations depending on old entries. |
| dependency | [Degree count](Yin_C_F0485_v1.md#count) | Degree count and trail endpoints. |
| dependency | [Two-color construction](Yin_C_F0483_v1.md#two) | Earlier two-color stopping rule. |
| dependency | [First return argument](Yin_C_F0483_v1.md#cycle) | First-return norm estimate under (L-off). |

### Decision incidence-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:12 |
| status | proved |
| reason | Independent inspection confirms the uniform local bounds, the two distinct exceptional sites required at equality and the estimates after conditioning. The two-color Schur argument allows a growing exceptional count. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Probability and norm bounds](#statement) | Fixed channel hypotheses, uniform bound in three or more colors and two-color regime. |
| argument | [Finite graph](#proof) | Partial row systems, compactness with unbounded weights and the commutation restriction. |
| support | [Cycle rank](#incidence) | Support counts, disjoint trees and two distinct exceptional sites. |
| support | [Local solves](#expand) | Selecting bounded systems at returns and the quantitative estimates. |
| support | [Two colors](#two) | Schur elimination and growing expected exceptional count. |
| dependency | [Stacked system](Yin_C_F0483_v1.md#statement) | Stacked system and ordinary site estimates. |
| dependency | [The off-diagonal Lindeberg condition](../tasks/Yin_T_F0013_v2.md#input-model) | Two-color condition only. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Application to affine input limits. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Application to polynomial limits. |
| dependency | [Two-dimensional channel matrices](Yin_C_F0484_v1.md#proof) | Verification of the two-color block inequalities for the earlier family. |
| dependency | [Expansion with local solves](Yin_C_F0485_v1.md#statement) | Estimates with local equations depending on old entries. |
| dependency | [Degree count](Yin_C_F0485_v1.md#count) | Degree count and trail endpoints. |
| dependency | [Two-color construction](Yin_C_F0483_v1.md#two) | Earlier two-color stopping rule. |
| dependency | [First return argument](Yin_C_F0483_v1.md#cycle) | First-return norm estimate under (L-off). |
| review | [Independent review](../audits/reviews/Yin_R_F0490_v1.md#finding) | All stated channel assumptions, both probability and norm estimates, finite graph and eigenvector argument, expansion rules and two-color elimination. |

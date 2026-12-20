---
author: Yin
---

# Comparing the greatest and reduced ranks by the gain of conditional second moments

Two rank formulas on a graph have the same objective.
One uses only equations over the specified edge rings.
The other can choose arbitrary projections over the edge von Neumann algebras.
For a given matrix we bound their difference by testing the gain of a second moment at the incidences on just one optimal family of edge projections.

## Statement

### Two ranks on one presentation

Use the finite tracial graph of [C981](Yin_C_A0981_v1.md#incidence-matrices), with vertices \(M_v\), edges \(D_e\), oriented embeddings \(\alpha_e,\beta_e\), and reduced von Neumann algebra \(\mathcal N\).
Take unital complex star subalgebras
\[
        A_v\subseteq L^0(M_v),\qquad S_e\subseteq L^0(D_e)
\]
such that the two incidence maps take \(S_e\) into the respective \(A_v\).
Use the abstract graph ring \(A\) of [C983](Yin_C_A0983_v1.md#compatible-ranks-and-the-graph-ring) and two ranks on it.

- \(\rho_{\rm red}\) is the tracial rank of its evaluation over \(L^0(\mathcal N)\).
- \(\rho_{\max}\) is the greatest Sylvester rank extending these same vertex ranks.

Let \(R_e,R_v\) be the actual star-regular closures of the edge and vertex coefficient algebras, \(E_e,E_v\) their rank closures.
Use the incidence matrix \(T\) of [C983](Yin_C_A0983_v1.md#incidence-formula) with coefficients in the \(A_v\), total width \(b=\sum_e b_e\), and the objective
\[
          f(p)=\sum_e\dim p_e-\sum_v\dim R_v(p)                     \tag{1}
\]
of [C981, (2)](Yin_C_A0981_v1.md#incidence-matrices).
Here \(R_v(p)\) denotes the vertex image projection, distinct from the ring \(R_v\) without argument.
Then
\[
 \begin{split}
 b-\rho_{\rm red}(T)
       &=\max_{p_e\ {\rm over}\ D_e} f(p),\\
 b-\rho_{\max}(T)
       &=\sup_{p_e\ {\rm over}\ R_e} f(p)
         =\max_{p_e\ {\rm over}\ E_e} f(p).
 \end{split}                                                       \tag{2}
\]
All trials are projections of size \(b_e\).
These formulas also compute both ranks on arbitrary matrices by the same finite linearization and rank shift.
For full affiliated coefficient rings at all edges the ranks agree on the entire presentation.

### An estimate at one trial

Fix **any** maximizing family \(p\) in the first line of (2).
For each incidence \(c\) of edge \(e\) at vertex \(v\), write \(\iota_c\) for the corresponding embedding.
Use [C984](Yin_C_A0984_v1.md#conditional-spectral-projections) with the input projection \(\iota_c(p_e)\) and the two nested algebras \(\iota_c(E_e)\subseteq E_v\) in \(L^0(M_v)\), using the identity inclusion.
Denote the resulting conditional operators by \(D_{c,0},D_{c,1}\), their upper level projections by \(U_{c,t},V_{c,t}\), and put
\[
                    g_c(p_e)={\rm t}(D_{c,1}^2)-{\rm t}(D_{c,0}^2).
\]
Here and throughout use the summed trace on matrix diagonals.
We have
\[
\begin{split}
 0\le \rho_{\max}(T)-\rho_{\rm red}(T)
    &\le \frac12\sum_c\int_0^1
                    \operatorname{rk}(U_{c,t}-V_{c,t})\,dt\\
    &\le \frac12\sum_c\sqrt{b_{e(c)}\,g_c(p_{e(c)})}.                \tag{3}
\end{split}
\]
Both ends of every loop count.

For the least optimal family \(p^-\) of [C981](Yin_C_A0981_v1.md#the-two-extreme-optimizers),
\[
   \text{every }p^-_e\text{ is over }E_e
            \quad\Longleftrightarrow\quad
                      g_c(p^-_{e(c)})=0\text{ at every incidence}.   \tag{4}
\]
The same is true of the greatest family \(p^+\).
Either of these conditions implies rank equality.
No converse from equality of the two rank numbers alone is asserted.

### Group consequence

For a finite connected graph of discrete groups with injective edge maps, take the complex group rings and the canonical group traces.
Formula (2) compares the actual group rank with the greatest rank on the complex group ring extending all those vertex ranks.
If all vertex group-ring matrix ranks are integral, the greatest rank is integral.
On every incidence system with \(b_e\le1\) for every edge, the actual rank then equals this integer rank, without any condition on the edge groups or their inclusions beyond the stated group graph assumptions.
More generally it suffices to have zero gains at both ends of all edges with \(b_e>1\) on one analytic optimizer.

## Argument

### The edge formulas and the two domains

The tracial embeddings of the edge algebras extend to their affiliated rings preserving ranks, adjoints, relative inverses and projections by normal trace-preserving inclusion and the inverse between supports.
Thus the incidence maps carry \(R_e,E_e\) into \(R_v,E_v\).
The image of \(E_e\) is rank closed there, since ranks are preserved and the rank metric on the affiliated algebra is complete by [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor).
The inclusions and stable letters define the indicated evaluation of \(A\), without an injectivity requirement.

The first line of (2) is [C981, (3)](Yin_C_A0981_v1.md#the-two-extreme-optimizers).
For the second use [C983, (3)](Yin_C_A0983_v1.md#incidence-formula).
Evaluate each edge formula on affiliated columns, viewing the affiliated ring as a left module over the edge ring.
Its image in the retained coordinates is also a right affiliated submodule.
Its dimension is exactly the difference of the full and witness kernel dimensions, hence the number from [C982, (1)](Yin_C_A0982_v1.md#dimensions-of-projected-equations).

The possible images are exactly the projections over \(R_e\).
Indeed the kernel of the full equations and then the range of its retained coordinates have projections over \(R_e\) by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Conversely every regular expression and its adjoint have graphs given by finite projected systems on affiliated columns.
For a projection over \(R_e\) apply such a graph to an unrestricted input and retain its output.
These calculations use only the equations of the relative inverse and matrix operations in the affiliated ring, also for [affiliated coefficients](Yin_C_A0973_v1.md#projections-of-polynomial-systems).
The same kernel and image operations commute with each incidence map.
Thus after extending the coefficients to the vertex, the projected system has projection precisely \(\iota_c(p_e)\).
The separate variables of the vertex sum in C983 give exactly \(R_v(p)\), proving the first equality on the second line of (2).

The function \(f\) is rank continuous, by the product bound and the rank continuity of finite joins and supports from [C417](Yin_C_A0417_v1.md#operations-and-limits).
Every projection over \(E_e\) is approximated in rank by projections over \(R_e\), by taking the range projections of matrix approximants.
The objective is supermodular in the product of the edge projection lattices.
Indeed each vertex image of a join equals the join of the images, and the image of a meet lies in their meet.
The modular dimension formula therefore gives submodularity of the vertex terms.
The edge terms themselves are modular.
Thus the [complete lattice argument](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) using joins of near-optimal tails gives attainment over the \(E_e\).

The general reduction of [C983](Yin_C_A0983_v1.md#general-matrices-and-the-value-on-subgraphs) is by unit pivots at every rank.
For its extra leaf take a copy of the root data with both maps the identity.
This changes neither the reduced representation nor the algebraic rank, since amalgamation with the common algebra itself adds no elements.
The full input trial for this leaf is available in both domains.
Thus the same comparison applies after removing the common shift.

### Descending a trial

At level \(0<t<1\) condition \(p_e\) on \(E_e\) within \(L^0(D_e)\), calling the resulting level projection \(z_e(t)\).
Its image at **each** end equals \(U_{c,t}\), because the maximum defining that projection uses exactly the transported edge trials and the same intersection dimensions.
Condition also \(R_v(p)\) at the vertex on \(E_v\), with level projection \(Z_v(t)\).

Let \(C_c\) denote the coefficient \(A_e\) or \(B_e\) of that incidence.
By (1) its action takes \(\iota_c(p_e)\) into \(R_v(p)\).
Since \(C_c\) is over the vertex coefficient ring, [C932, (6)](Yin_C_A0932_v1.md#descent-of-subspaces) gives
\[
                         C_c V_{c,t}\ \subseteq Z_v(t)
\]
as subspaces.
Consequently
\[
        \dim R_v(z(t))\le\dim Z_v(t)+
              \sum_{c\text{ at }v}
               \big(\dim U_{c,t}-\dim(U_{c,t}\wedge V_{c,t})\big).     \tag{5}
\]
Indeed on the common part the image lies in \(Z_v(t)\), and a map can add no more dimension than that of the remaining domain.
Sum these inequalities, subtract from the sum of the edge dimensions \(\dim z_e(t)\), and integrate.
All dimension functions here are measurable by monotonicity of the families or differences of such functions.
Equation (2) of C984 recovers \(\dim p_e,\dim R_v(p)\) by integration.
The two integrals of the dimensions of \(U_{c,t}\) and \(V_{c,t}\) both equal \(\dim p_e\).
The integral of each parenthesis in (5) is therefore half the integrated rank of the difference by the projection rank formula.
Since \(f(z(t))\le b-\rho_{\max}(T)\), this proves the first bound of (3).
The second follows from [C984, (5)](Yin_C_A0984_v1.md#refinement) at each incidence.

When all gains vanish, the two bounds force equality of ranks.
The integrated calculation also shows that \(z(t)\) maximizes the analytic objective for almost every \(t\), because the integral reaches its upper bound.
If \(p=p^-\) then \(p^-_e\le z_e(t)\) at these levels.
Their dimensions agree after integration and the trace is faithful, so \(z_e(t)=p^-_e\) almost everywhere.
This puts \(p^-_e\) over \(E_e\).
For \(p=p^+\) use the reverse inclusion.
Conversely when the tested projections are already over \(E_e\) both incidence conditionings recover the same projection at every level \(0<t<1\) by [C932](Yin_C_A0932_v1.md#conditional-dimensions).
This proves (4).

### Width one in a group graph

With the group data the graph ring is the complex group ring of the fundamental group by the presentation.
All scalar copies are identified along the tree, and the stable letters commute with them by (1) of C983.
The [group case of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) gives exactly the canonical reduced trace.
The lattice assertion follows from C983.

If a vertex rank is integral on the group ring it is integral also on all matrices over the regular closure by the graph calculation of C837, and on the rank closure by continuity.
The same is true of every incident edge by restriction.
At width one the only projections over either closed coefficient algebra are zero and the identity, by integrality and faithfulness.
Conditioning the analytic edge projection on either one therefore gives the same scalar operator, determined by its trace.
All those gains vanish.
Width zero is vacuous.
The remaining assertion follows from (3).

## Current assessment

[Selected decision](#decision-reviewed-incidence-defect)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:34 |
| status | open |
| reason | Identify the exact two trial domains for the greatest and the reduced graph ranks and test how much conditioning each incidence can cost on one analytic optimizer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous comparison of graph ranks, quantitative upper bound by incidence projections and second moments, descent of either extreme family and the width-one group consequence. |
| argument | [Argument](#argument) | Projected system ranges on the original edge algebra, rank closure and attainment, the integrated loss on a conditioned trial, the extreme optimizer test and the canonical group calculation. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Analytic maximum and both extreme optimizers. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension of a positive primitive formula. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank formula, common lattice, linearization and the identity leaf. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expressions and images of projected systems, preserving integral rank. |
| dependency | [C973](Yin_C_A0973_v1.md#projections-of-polynomial-systems) | The same operations at affiliated inputs. |
| dependency | [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness in the affiliated ring. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, projection approximation and complete-lattice maximization. |
| dependency | [C932](Yin_C_A0932_v1.md#decision-reviewed-conditional-projection) | Descent of a vertex inclusion to a level and exact conditioning of source projections. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Level integrals and the sharp square moment estimate. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Canonical group trace under the given graph presentation. |

### Decision reviewed-incidence-defect

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:38 |
| status | proved |
| reason | The two rank problems have identical objectives on the respective domains. Conditioning the same analytic edge projection at both ends bounds the loss by half the integrated rank difference and hence by the second moment gains. A zero gain on an extreme family descends that family. Width one under integral vertex ranks leaves only two coefficient trials. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous comparison of graph ranks, quantitative upper bound by incidence projections and second moments, descent of either extreme family and the width-one group consequence. |
| argument | [Argument](#argument) | Projected system ranges on the original edge algebra, rank closure and attainment, the integrated loss on a conditioned trial, the extreme optimizer test and the canonical group calculation. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Analytic maximum and both extreme optimizers. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension of a positive primitive formula. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank formula, common lattice, linearization and the identity leaf. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expressions and images of projected systems, preserving integral rank. |
| dependency | [C973](Yin_C_A0973_v1.md#projections-of-polynomial-systems) | The same operations at affiliated inputs. |
| dependency | [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) | Rank completeness in the affiliated ring. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, projection approximation and complete-lattice maximization. |
| dependency | [C932](Yin_C_A0932_v1.md#decision-reviewed-conditional-projection) | Descent of a vertex inclusion to a level and exact conditioning of source projections. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Level integrals and the sharp square moment estimate. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Canonical group trace under the given graph presentation. |
| review | [R945](../audits/reviews/Yin_R_A0945_v1.md#finding) | Both formulas, edge projection sets, attainment after rank closure, descent and estimates at one trial, extreme families, identity leaf, group comparison and scope of width one. |

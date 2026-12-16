---
author: Yin
---

# Path expansions with local linear systems depending on previously used entries

<a id="statement"></a>
## A bound with only second moments

Consider a site system \(y=Dv\) with \(n\) sites and fixed complex block sizes, of the form
\[
      y_i=M_i v_i+\sum_{j=1}^d\sum_{t\ne i}(W_j)_{it} A_j v_t,
              \qquad v_i\in\mathbb C^m,\quad y_i\in\mathbb C^p .
\]
The \(p\)-by-\(m\) matrices \(A_j\) are fixed.
Condition on diagonal data determining the \(M_i\), which need no norm bound.
Conditionally the Hermitian strict uppers are independent within and across colors, centered and of second absolute moment \(1/n\).
Each edge below means an unordered pair of **distinct** sites with a color \(j\).
Its two orientations use conjugate entries.
This extends the [stopped expansions](Yin_C_F0483_v1.md#proof) for the [pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [polynomial](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) questions.

Start separately at each site with its \(v_i\).
On each branch keep the visited sites and the used edges, starting with just the root and no edges.
To expand a vector \(v_i\) at a visited site use a rule below.
It gives terms in the residuals \(y_u\) and in the remaining vectors \(v_t\).
Each continuation term uses one edge from a visited site \(u\) to \(t\), marks it used, and continues at \(t\), adding \(t\) to the visited set.
If \(t\) is already visited count a return, even when the edge departed from a different site than the vector being expanded.
Stopping instead of expanding leaves \(v_i\) as a terminal term.

Fix constants \(0<C_0<\infty\), integer \(b\ge1\), and \(0<\rho<1\).
Use two kinds of expansion.

* At an ordinary step choose \(K\) depending on the diagonal data and formal path alone with \(KM_i=I,\ \|K\|\le C_0\).
  Require \(KA_j=0\) for all colors incident to \(i\) in the used graph, and \(\sum_j\|KA_j\|^2\le\rho\).
  Use
\[
            v_i=K y_i-\sum_{j,t\ne i}(W_j)_{it}KA_j v_t,
\]
  summing over colors and sites \(t\ne i\), omitting the incident colors.
* At a local step choose at most \(b\) visited sites \(S\) including \(i\), and selected used edges within \(S\).
  In the equations at each \(u\in S\) apply a fixed row map \(P_u\) of norm at most \(C_0\), with at most \(p\) rows, annihilating \(A_j\) for every used edge incident to \(u\) of color \(j\) that is **not** selected.
  Denote by \(D_S\) the matrix on these sites with diagonal blocks \(P_u M_u\) and just the selected edge terms \(P_u(W_j)_{ut}A_j\) in the corresponding blocks.
  Require
\[
                    s_{\min}(D_S)\ge 1/C_0                             \tag{1}
\]
  on its domain for **all** complex assignments to the selected edges, with Hermitian reflection and the same diagonal data.
  Apply the \(i\)-th block row of \((D_S^*D_S)^{-1}D_S^*\) to the projected residuals on \(S\) minus all projected unused edge terms there.
  Keep the terms indexed by their departure sites \(u\).

All rules, choices of sets and row maps, and stopping decisions are measurable functions of just the diagonal data and the formal path.
The formal path records ordered edges, orientations, positions of expansion types and current sites, without any strict upper values.
Use at most \(b\) local steps and at most \(b\) returns on any branch, including a local step contributing a terminal residual.
The resulting expansion is finite and gives
\[
                         I=TD+B                                       \tag{2}
\]
with \(T\) collecting the residuals and \(B\) the stopped vectors.

For either coefficient matrix let \(U_{\ell,h}\) collect any selected terms after exactly \(\ell\) edges with \(h\) returns.
Use only the same formal and diagonal information for this selection.
With unnormalized Hilbert–Schmidt norm, for constants independent of the diagonal data, the rules and the entry laws,
\[
   \mathbb E\big[\|U_{\ell,h}\|_{\rm HS}^2\mid\text{diagonal data}\big]
      \le C (1+\ell)^C \rho^\ell n^{1-h}.                             \tag{3}
\]
Constants may depend on the fixed matrices, sizes and \(C_0,b,\rho\).
In particular \(\mathbb E\|T\|_{\rm HS}^2\le Cn\).
If membership in an exceptional set of sites determined by the diagonal data is independent across sites and \(\Lambda\) is its expected cardinality, then restricting to paths with at least \(q\) distinct exceptional sites improves the **unconditional** bound in (3) by a factor \((\Lambda/n)^q\) with constants also depending on fixed \(q\).
For any such terms at a given \(h\), summing the matrices over all lengths gives
\[
                      \mathbb E\|U_h\|_{\rm HS}^2
                           \le C n^{1-h}(\Lambda/n)^q .                \tag{4}
\]
Use factor one for \(q=0\).

<a id="proof"></a>
## Smoothness from a lower singular bound

Each expansion is an exact identity by moving the unused terms to the other side.
Every continuing term adds a previously unused edge, so a branch with \(\ell\) edges and \(h\) returns contains exactly \(\ell+1-h\) distinct sites and has length at most \(n-1+b\).
Its graph is connected because every departure is from a visited site.
This proves finiteness and (2).

At a local step write \(L=D_S,\ J=(L^*L)^{-1}L^*,\ \Pi=I-LJ\).
Then \(\Pi\) is an orthogonal projection and \(\|J\|\le C_0\).
For a real coordinate of one edge, differentiation gives
\[
        \partial J=-J(\partial L)J+JJ^*(\partial L)^*\Pi,\qquad
        \partial\Pi=-\Pi(\partial L)J-J^*(\partial L)^*\Pi .
\]
Indeed differentiate the inverse Gram matrix using \(JJ^*=(L^*L)^{-1}\), then use \(LJ=I-\Pi\).
The derivatives of \(L\) are uniformly bounded and its higher derivatives vanish.
These identities and induction therefore bound all derivatives of \(J,\Pi\) of each fixed order, even for unbounded diagonal blocks and edge values.
Real and imaginary derivatives handle either orientation.

Condition on the diagonal data.
Each term for a path \(\sigma\) with used edge set \(E\) is a matrix supported in one block, of the form
\[
                  C_\sigma(w_F)\prod_{e\in E} w_e^{\natural} ,
\]
where \(w_e\) is the strict upper and the superscript chooses that entry or its conjugate.
The set \(F\subset E\) consists of the union of the edge sets used **inside** the local systems on this path.
Its size is bounded by a fixed \(s\), for instance \(db^3\).
Write \(a_\sigma\) for the product of the norms \(\|KA_j\|\) along the ordinary **continuations** on this path.
The coefficient and all its derivatives up to order \(s\) have Hilbert–Schmidt norms at most \(C a_\sigma\).
Indeed the only differentiated factors are among at most \(b\) local matrices, and the terminal residual map if ordinary costs at most \(C_0\).

<a id="center"></a>
## Recovering orthogonality with a limited loss of edges

For \(e\in F\) let \(P_e\) integrate that variable alone.
Decompose the term by expanding
\[
                  \prod_{e\in F}\big(P_e+(I-P_e)\big)
\]
as a sum indexed by \(J_0\subset F\), the set of variables integrated by \(P_e\).
The resulting summand is independent of the edges in \(J_0\), depends only on \(E\setminus J_0\), and has mean zero separately in each of these remaining edges.
Different remaining sets give orthogonal summands in mean square, since all entries are conditionally independent and variables outside \(F\) occur just once.
Writing \(u=|J_0|\), each summand has conditional mean squared norm at most
\[
                     C a_\sigma^2 n^{-\ell-u}.                         \tag{5}
\]
To see this, in the integration over \(J_0\) replace \(C_\sigma\) by its mixed difference obtained by taking in every integrated variable the value at that variable minus the value at zero.
All omitted terms vanish by centering of the integrated entry factors.
Integrating the mixed derivative along the segments from zero bounds this difference by
\(C a_\sigma\prod_{e\in J_0}|w_e|\).
With the entry factors themselves the integrations thus cost at most \(C a_\sigma n^{-u}\).
The remaining \(\ell-u\) entry factors each contribute \(1/n\) to the squared bound and the projections \(I-P_e\) are contractions in mean square.
This proves (5) with no higher moments.

<a id="count"></a>
## Counting terms with the same remaining edges

Fix \(\ell,h,u\), the starting site and a remaining set \(E\setminus J_0\).
The missing \(u\) colored edges can be restored in at most
\[
                             C(1+\ell)^C n^u
\]
ways.
Indeed at most \(u\) new site labels are needed beyond the given set of endpoints and the root, by connectivity of the full graph.
For instance each new vertex requires a distinct removed edge toward the known set in a spanning forest rooted at that set.
Choose those labels, then the endpoints and colors of the \(u\) edges among the resulting \(O(1+\ell)\) sites.

For a fixed full edge set there are only polynomially many formal paths.
There are at most \(b\) departures which can differ from the previous endpoint, all at local steps.
Specify the local positions, their departure sites and the terminal residual site if applicable, at polynomial cost.
The edge sequence is a concatenation of at most \(b+1\) trails without edge reuse.
There are at most \(2(b+1)\) vertices of degree one.
For \(\ell>0\) the sum over all vertices of degree minus two equals \(2h-2\).
Thus the sum of degrees at vertices of degree at least three is bounded in terms of \(b\).
There are boundedly many choices to order the incident edges there and to make the first choice at each trail start.
At any vertex of degree at most two, upon arrival the continuation in the same trail is forced if it exists.
These data determine the traversals including colors even when parallel edges occur.
At the given diagonal data the rules determine the coefficients.
There are only boundedly many remaining choices of a local residual block or of the subset \(J_0\) inside \(F\).
This proves the multiplicity bound, also covering \(\ell=0\) directly.

Different starting sites have disjoint output rows.
Apply Cauchy–Schwarz within each group with the same starting site and remaining edge set at fixed \(u\).
The factor \(n^u\) just obtained cancels the extra \(n^{-u}\) in (5).
Since \(u\le s\), summing the resulting bounds gives
\[
      \mathbb E\big[\|U_{\ell,h}\|_{\rm HS}^2\mid\text{diagonal data}\big]
                    \le C(1+\ell)^C n^{-\ell}\sum_\sigma a_\sigma^2 .
\]
To estimate the sum, specify the ordered list of new site labels, the \(h\) return positions and their earlier destinations, and the local positions and their departure sites by index in this list.
There are at most \(C(1+\ell)^C n^{\ell+1-h}\) such choices.
At most \(b\) local steps have a bounded number of color choices each.
At every ordinary continuation the sum of the next squared norm factors over colors is at most \(\rho\).
Summing down the tree of color choices thus costs at most \(C\rho^\ell\), even though the coefficients and subsequent choices depend on the formal path.
This proves (3).

If the selection requires \(q\) distinct exceptional sites, mark their positions in the ordered list at polynomial cost.
Bounding the color sum as above and taking expectations of the indicators replaces \(n^q\) by at most \(\Lambda^q\), by independence across distinct sites.
Use the triangle inequality in mean square to sum over lengths, since any fixed polynomial times \(\rho^{\ell/2}\) is summable, giving (4).
There are at most \(b+1\) possible return counts, proving also the bound on \(T\).

## Current assessment

[Selected decision](#decision-local-reviewed)

## Assessment history

### Decision local-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:03 |
| status | open |
| reason | A local inverse can reuse previous entries in its coefficients. Mixed differences pay the combinatorial cost when such entries are integrated out of the path product. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Expansion and estimates](#statement) | Two expansion rules, lower bound uniform in the selected entries, return and exceptional counts, and all second moment estimates. |
| argument | [Coefficient regularity](#proof) | Exact identities, derivatives of the left inverse and bounds on ordered products. |
| support | [Integration and centering](#center) | Orthogonality after projection and cost per integrated edge. |
| support | [Path multiplicity](#count) | Restoring edges, ordering trails, summing the color factors and the exceptional site improvement. |
| dependency | [Stopped expansions](Yin_C_F0483_v1.md#proof) | Earlier mechanism for ordinary steps only. The estimates are proved here. |
| dependency | [Pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Purpose for stacked equations and affine pencils. |
| dependency | [Polynomial](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Purpose for scalar polynomial applications. |

### Decision local-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T00:07 |
| status | proved |
| reason | Independent inspection verifies the coefficient bounds and the restoration count with the positive norm constant made explicit. Only second moments of the entries are used. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Expansion and estimates](#statement) | Two expansion rules, lower bound uniform in the selected entries, return and exceptional counts, and all second moment estimates. |
| argument | [Coefficient regularity](#proof) | Exact identities, derivatives of the left inverse and bounds on ordered products. |
| support | [Integration and centering](#center) | Orthogonality after projection and cost per integrated edge. |
| support | [Path multiplicity](#count) | Restoring edges, ordering trails, summing the color factors and the exceptional site improvement. |
| dependency | [Stopped expansions](Yin_C_F0483_v1.md#proof) | Earlier mechanism for ordinary steps only. The estimates are proved here. |
| dependency | [Pencil](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Purpose for stacked equations and affine pencils. |
| dependency | [Polynomial](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Purpose for scalar polynomial applications. |
| review | [Independent review](../audits/reviews/Yin_R_F0489_v1.md#finding) | Expansion identities, projection and mixed differences, restored-edge multiplicities, color and exceptional site estimates. |

---
author: Yin
---

# A partial observation for a frame under reflected changes of rank \(r\)

<a id="statement"></a>
## A test not requiring an isolated singular value

Use a [regular algebraic chart](Yin_C_F0492_v1.md#statement), a disk \(D\) with \(8D\) inside that chart and a fixed branch.
Fix \(1\le r\le q\), put \(h=2r\), and use sites \(O\subseteq[n]\) with \(q\) channels.
Fix a bipartite graph with at least \(n/4\) centers and at least \(n/10\) allowed neighbors per center, with both parts in \(O\).
Mark edges independently with probability \(b_n/n,\ b_n\to\infty,\ b_n\le\log n\).
Give the two orientations of each possible mark fixed weights \(d_{il},d_{li}\) with \(n^{-3}\le|d_{il}|,|d_{li}|\le n^3\).
Here \(i\) is the center.
Take matrices \(L\) on the sites in \(O\) given by an arbitrary common background plus
\[
              \sum_{(i,l)\ {\rm marked}}
                      (d_{il} e_{il}+d_{li}e_{li})\otimes A,\qquad
                                    A=B C ,
\]
where \(e_{ij}\) are matrix units, \(B\) has size \(q\) by \(r\), \(C\) size \(r\) by \(q\).
These two factors are fixed functions on \(8D\) with bounded norms and uniformly bounded left and right inverses respectively.
All matrices are measurable in the parameter, and null sets can be omitted in estimates involving \(L\).

Fix \(A_0>0,\ 0<\lambda,\xi<1,\ B_0\ge1\) and set
\[
              b=\log n,\quad g=n/b^{A_0},\qquad w=n^{1-1/1000} .
\]
Give any event \(\mathcal F\) on the marks, with a real score \(t\) per member.
For each member take a column \(W\) on the \(q\)-channel sites, with \(W\) and \(B^{\mathsf T}W_i\) holomorphic on \(8D\), such that there
\[
              \|W\|\le e^w,\qquad \|L^{\mathsf T} W\|\le e^{-t+w}.      \tag{1}
\]
Call a center positive if \(\sup_D\|B^{\mathsf T}W_i\|\ge e^{-w}\).
Assume every member has at least \(n/5\) positive centers.

For some fixed \(\eta,\rho>0\), outside probability at most \(n^{-B_0}\), every member has the following property for **every** matrix \(Y\) of \(h\) columns with polynomial expressions of degree \(O(n)\) in the generators, with a fixed degree constant, satisfying
\[
              \|Y\|\le e^w,\qquad \|L Y\|\le e^{-t+w}
                                              \quad\text{on }2D.       \tag{2}
\]
Up to relative area \(O(n^{-\rho})\), \(D\) is covered by \(O(n^{4\lambda})\) families.
In each family there are a fixed set \(J\subset O\) of at least \(\eta n\) leaves and a fixed \(V\subseteq\mathbb C^J\) of dimension at most \(n^{\xi+\lambda}\) such that at each point of the family there is a \(q\)-by-\(h\) coefficient matrix \(u\) of Hilbert–Schmidt norm one with
\[
       \operatorname{dist}\big((\operatorname{Tr}(u^{\mathsf T}Y_l))_{l\in J},V\big)
                                                          \le e^{-t+22g}. \tag{3}
\]
Here \(Y_l\) is the site block.
The coefficient may depend on the point.
All constants can be chosen independently of the event and scores, and \(\eta,\rho\) are independent of the factor norm bounds.
The conclusion is a statement on the mark law, without conditioning on \(\mathcal F\).

This test uses only one transpose column on alternative configurations.
Neither a singular gap nor a lower bound on a deleted minor is needed.
The number \(2r\) permits canceling the reflected terms and retaining \(r\) independent inputs to a determinant test for the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="grids"></a>
## Many grids with successful alternatives

Order the marks as in the [ordered grid construction](Yin_C_F0497_v1.md#statement) with exponent \(B_0+2\), minimum fraction \(1/10\), pool exponent \(\xi\), and
\[
                         m=r^2(r-1)+1\ge r.
\]
Use \(t\) as score at every center and the indicator of positivity there as label.
For the [marked differences implication](Yin_C_F0501_v1.md#statement) take \(d=qh\), these \(m,\lambda,\xi\), \(\theta=10^{-4}\), exponent \(A_0\) and menu constant 5.
Choose the successive lengths and packet counts to meet both results, and denote the group size by \(a\).
At every possible pair and for each part the menus are all coefficient lists obtained as
\[
         c_{il,v}=-\beta_v d_{iv}/d_{il}
\]
with at most \(2k_p\) nonzero signs, on neighbors different from \(l\).
Their number is at most \(n^{5k_p}\) for large \(n\).
This prescription precedes the marks.

Except with probability \(e^{-c n b_n}\) for some \(c>0\), fewer than \(n/20\) centers have degree outside \([b_n/20,2b_n]\).
Indeed each mean is between \(b_n/10\) and \(b_n\), so the failure probability per center is at most \(2e^{-c_1 b_n}\) by exponential Markov applied to the Bernoulli sums.
Use independence across centers and a union over subsets.
There are consequently at least \(n/10\) positive centers with degrees in this range, providing at least \(n b_n/(400a)\) complete groups eventually.
There are at most \(2 n b_n/a\) groups on rows in use.
Apply both probability results, with total exceptional probability at most \(n^{-B_0}\) for large \(n\), including the degree estimate.

For every group from those positive centers take all combinations in its supplied grid, including the base.
Every such member has score at least \(t\) of the base and a positive label at the same center \(i\).
Write \(L',W'\) for its matrix and column.
On \(D\), outside relative area \(O(w/g)\) per member,
\[
                            \|B^{\mathsf T} W_i'\|\ge e^{-g/8}.         \tag{4}
\]
Indeed the log norm has upper bound \(w+O(1)\) on \(8D\) and reaches at least \(-w-1\) at some point in \(D\).
Its deficit from the upper bound has mean at most \(2w+O(1)\) on the disk of triple radius at that point by submean, and this disk contains \(D\).
Thus \(w/g=O(n^{-1/2000})\).
There are a fixed number of alternatives per group.
Integrating the number of groups failing (4) anywhere among their alternatives at the point, then applying Markov, leaves relative area \(1-O(n^{-1/2000})\) where at least \(\theta n b_n/a\) groups meet (4) throughout their grids.
All null sets of the residuals can be omitted since each configuration space is finite.

<a id="rank"></a>
## Canceling the reflections

Fix \(Y\) satisfying (2).
At any such point and group choose an isometry \(R:\mathbb C^r\to\mathbb C^h\) with \(C Y_i R=0\).
There is room because \(h=2r\).
For every alternative the reflected changes in \((L'-L)Y R\) vanish.
Its only possible nonzero site is the center with block \(B X\), where
\[
              X=\sum_l \Delta_l d_{il} C Y_l R
\]
is \(r\)-square, with \(\Delta_l\) the indicator in the alternative minus that in the base.
Testing against \(W'\) gives
\[
             \|(W'_i)^{\mathsf T} B X\|
               \le \|(L')^{\mathsf T}W'\|\|Y\|+\|W'\|\|L Y\|
               \le 2 e^{-t+2w}.
\]
Therefore \(s_{\min}(X)\le 2e^{-t+2w+g/8}\) by (4).
The same \(R\) works for all the choices of that grid.

These \(X\)'s form all sums with one contribution from each part.
The [linear width estimate](Yin_C_F0496_v1.md#statement) with ambient dimension \(r^2\) gives a part and one norm-one complex linear functional on \(r\)-square matrices bounded in modulus by \(C_r e^{-t+2w+g/8}\) on every difference within the part.
Compose it with \(Z\mapsto C Z R\) on \(q\)-by-\(h\) matrices.
The resulting functional has norm bounded below by a positive constant, since that map has right inverse \(X\mapsto C_{\rm right}^{-1}X R^*\) of bounded norm, with \(C_{\rm right}^{-1}\) denoting a right inverse of \(C\).

In each packet of this part subtract the two permitted replacements in the order of the grid result.
Dividing by the distinguished weight and normalizing the functional costs at most \(O(n^3)\).
This gives (1) of the marked differences implication with parameter \(t-g\), for the vectorized \(Y_l\) and the prescribed menu choice.
The same argument is available even if the chosen part varies with the point.
Indeed before varying the point we use **every** packet in every part of the group to fix the distinguished leaf and menu vector from its two supplied replacements.
All the supports lie in the same pool.
Formula (4) and the estimates above ensure the required number of successful groups.
The use of the preassigned menu always refers to a difference between two replacements, regardless of the base indicators.

Extend the vectorized blocks by zero to all sites.
Their norms on \(2D\) are at most \(\sqrt h e^w\le e^g\).
Apply the marked differences implication, and return from the vectorization to obtain (3), with its total area loss and the loss from (4) absorbed by decreasing \(\rho\) if necessary.
No choices depend on the auxiliary orderings in the asserted conclusion.
Hence failure in the original mark law implies failure for every ordering, giving the claimed probability bound.

## Current assessment

[Selected decision](#decision-reflection-reviewed)

## Assessment history

### Decision reflection-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:44 |
| status | open |
| reason | Removing the reflected component leaves an entire matrix grid. A single visible transpose column for each alternative bounds its least singular value. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A scalar observation](#statement) | All surviving frames on the event with arbitrary ordered scores. |
| argument | [Positive centers](#grids) | Full proof beginning with the menus, constants and ordering. |
| support | [Reflected rows](#rank) | Isometric restriction, least singular values and common observations. |
| dependency | [Regular algebraic chart](Yin_C_F0492_v1.md#statement) | Holomorphic sheet and degree conventions. |
| dependency | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| dependency | [Ordered grid construction](Yin_C_F0497_v1.md#statement) | Simultaneous ordered replacements and common support. |
| dependency | [Marked differences implication](Yin_C_F0501_v1.md#statement) | From many successful groups to a scalar measurement. |
| dependency | [Linear width estimate](Yin_C_F0496_v1.md#statement) | Linear precision on all changes of one part. |

### Decision reflection-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:48 |
| status | proved |
| reason | The isometric restriction cancels every reflected row in a grid at once. Independent inspection confirmed the linear precision and the conditioning on the prescribed event and scores. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A scalar observation](#statement) | All surviving frames on the event with arbitrary ordered scores. |
| argument | [Positive centers](#grids) | Full proof beginning with the menus, constants and ordering. |
| support | [Reflected rows](#rank) | Isometric restriction, least singular values and common observations. |
| dependency | [Regular algebraic chart](Yin_C_F0492_v1.md#statement) | Holomorphic sheet and degree conventions. |
| dependency | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| dependency | [Ordered grid construction](Yin_C_F0497_v1.md#statement) | Simultaneous ordered replacements and common support. |
| dependency | [Marked differences implication](Yin_C_F0501_v1.md#statement) | From many successful groups to a scalar measurement. |
| dependency | [Linear width estimate](Yin_C_F0496_v1.md#statement) | Linear precision on all changes of one part. |
| review | [Independent review](../audits/reviews/Yin_R_F0507_v1.md#finding) | Full test, including positivity, order of constants, degree bounds and the final vectorization. |

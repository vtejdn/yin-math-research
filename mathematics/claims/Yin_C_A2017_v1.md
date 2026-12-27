---
author: Yin
---

# Rank comparison in an amalgam by conjugating one vertex

I obtained this criterion for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
In [C2010](Yin_C_A2010_v1.md#statement) an infinite cyclic vertex permits substitution of a power.
Here a commutator centralizing the amalgamating subgroup permits substitution of an entire conjugate vertex.
A finite intersection of conjugates in the whole amalgam suffices.
For graph products the criterion applies to certain graphs with arbitrary vertex groups, including the case of a leaf in the noncommutation graph.

## Statement

Take a free product with amalgamation \(G=J*_K H\) of countable groups with \(K\) proper in both factors and \([H:K]\ge3\).
A reduced expression outside \(K\) alternates syllables from \(J\setminus K\) and \(H\setminus K\).
Assume the following.

* There are elements \(a,b\) of \(G\) centralizing \(K\) with reduced expressions for \(a\) starting and ending in \(J\setminus K\), and for \(b\) starting and ending in \(H\setminus K\).
* For a finite list \(g_i\in G\),
  \[
                          \bigcap_i g_i K g_i^{-1}=\{1\}.            \tag{1}
  \]

For the first hypothesis it suffices that some \(b\in H\setminus K\) centralizes \(K\) and \(s^{-1}K s\subseteq K\) for some \(s\in J\setminus K\).
Use \(a=s b s^{-1}\).
One can interchange the sides of this sufficient condition.

Use the left regular representation, group trace summed on matrix diagonals, affiliated algebra \(U_G\), and actual division and star-regular closures \(D_G,R_G\) of \(\mathbb CG\) therein.
Say that entries in \(D_G\) are rational.
Let \(A\) be a matrix over \(\mathbb CG\) of width \(n\), of regular rank \(r\).
For \(d,k\ge1\) there is a \(dn\)-by-\(k\) matrix \(Y\) with
\[
                        \operatorname{rk}(A^{\oplus d} Y)=\min(dr,k).
                                                                    \tag{2}
\]
For \(d\ge2\) take entries in \(\mathbb CG\).
For \(d=1\) one may additionally use the inverse of **one** linear polynomial in the group element \(c=bab^{-1}a^{-1}\) with a bounded inverse in the reduced group algebra.
For fixed sizes and \(d,k\) a common \(Y\) works on any finite list of inputs.

For rational matrices \(A,C\) of widths \(n,l\) there is a rational \(n\)-by-\(l\) matrix \(V\) with
\[
            \operatorname{rk}(A V\pi_{\ker C})
                         =\min(\operatorname{rk} A,\dim\ker C),      \tag{3}
\]
where \(\pi\) denotes orthogonal projection.
Again this works on finite lists.
For the additive monoid
\[
         \mathcal S_G=\{[\operatorname{rk}X]\in\mathbb R/\mathbb Z:
                                   X\text{ over }\mathbb CG\}
\]
the kernel projection of any rational matrix is rational exactly when the negative of its rank residue belongs to \(\mathcal S_G\).
Thus \(D_G=R_G\) exactly when \(\mathcal S_G\) is a subgroup.
In particular no additional condition is needed at integer rank.

Consider also a graph product on nontrivial countable vertex groups, with a countable connected graph of **noncommutation** and at least two vertices.
Write \(N(v)\) for neighbors in this graph.
Suppose adjacent vertices \(o,w\) satisfy
\[
                    N(w)\setminus\{o\}\subseteq N(o),
                          \qquad |G_o|\ge3 .                       \tag{4}
\]
Then (2), (3) and the assertions about rational projections and equality of closures hold.
In the one-copy assertion on infinite graphs the group element \(c\) can be taken from this same pair of vertex groups.
In particular (4) includes any noncommutation graph with a leaf when all vertex groups are torsion-free.
No sign change for a general rank residue is being asserted.

## Argument

### An embedded copy and a free cyclic subgroup

Use the [amalgam normal form as in C377 v3](Yin_C_A0377_v3.md#embedding-the-centralizer-extension-in-a-covered-double).
The word \(c=bab^{-1}a^{-1}\) centralizes \(K\), starts on the \(H\) side and ends on the \(J\) side with no syllable cancellation.
The map fixing \(J\) and conjugating \(H\) by \(c\) embeds \(G\) onto
\[
                              P=\langle J,cHc^{-1}\rangle .
\]
Indeed a reduced alternating word on the two original sides stays reduced after expanding every \(c h c^{-1}\) for \(h\in H\setminus K\).
Any element of \(K\) at the ends can be absorbed.

Let \(h_0\in H\setminus K\) be the initial syllable of \(c\).
We have \(h_0^{-1}K h_0\subseteq K\).
In fact for a reduced word \(d\), if \(d^{-1}k d\in K\) for \(k\in K\), then \(p^{-1}k p\in K\) for each prefix \(p\) of its syllables.
At the first exit the result would be a syllable outside \(K\) and the remaining sides would alternate without cancellation.
Apply this to \(c\).
Choose \(t\in H\setminus(K\cup h_0 K)\), possible by the index and satisfying \(t\notin K h_0 K=h_0 K\).
Every element of \(P\setminus K\) has an expansion starting on the \(J\) side or with a syllable in \(K h_0 K\), and ending on the \(J\) side or with one in \(K h_0^{-1} K\).
The expansion of a conjugated \(H\)-syllable contains many syllables.
In particular for \(p\in P\setminus K\) the word \(t^{-1} p t\) reduces to a word starting and ending on the \(H\) side.
For \(1\ne p\in K\), this conjugate either is a syllable outside \(K\) on that side or belongs to \(K\setminus\{1\}\).

We need a reduced word \(d\) beginning and ending on the \(J\) side with \(K\cap d K d^{-1}=\{1\}\).
To construct it, drop \(g_i\in K\) from (1), retaining the initial intersection with \(K\).
For every other \(g_i\) take the segment
\[
                              g_i u_i g_i^{-1}
\]
where \(u_i\) is \(a\) or \(b\) with both ends opposite the last side of \(g_i\).
This is reduced.
Between consecutive segments insert a word centralizing \(K\) whose first side differs from the preceding last side and whose last side differs from the following first side.
All four choices of end sides are available using \(a,b,ab,ba\).
Use the same rule to prepend or append a word if necessary to begin and end on the \(J\) side.
With no segments take \(d=a\), since then \(K\) is trivial.

If \(k\in K\) passes through this word with \(d^{-1} k d\in K\), it stays in \(K\) after each prefix.
All inserted words preserve its value under conjugation.
At every segment it must therefore satisfy \(g_i^{-1} k g_i\in K\), and the rest of the segment restores \(k\) because \(u_i\) centralizes \(K\).
Thus (1) gives \(k=1\), as desired.

Choose \(h_1,h_2\in H\setminus K\) with \(h_2 h_1\notin K\), possible since the index is at least three, and \(j\in J\setminus K\).
Every nonzero power of \(y=h_1 j h_2\) has a reduced expression starting and ending on the \(H\) side.
Put
\[
                             x=t d y d^{-1} t^{-1}.
\]
Then \(P,\langle x\rangle\) generate \(P*\mathbb Z\).
Indeed between consecutive nonzero powers of \(y\) in the expansion one finds \(d^{-1}t^{-1}p t d\) with \(p\ne1\) in \(P\).
If \(t^{-1}p t\notin K\), this intervening word is reduced and starts and ends on the \(J\) side.
If \(t^{-1}p t\in K\), the conjugation by \(d\) must leave \(K\) at some prefix.
The surviving word again starts and ends on the \(J\) side, including when only the last syllable survives.
Exterior factors in \(P\) do not remove a power of \(y\).
Indeed \(p t\) always ends in \(H\setminus K\) after reduction by the same coset choice, and likewise \(t^{-1}p\) begins there.
This proves the assertion.

For any finite number of fresh free letters take distinct conjugates \(x^i p_0 x^{-i}\) with positive integers \(i\) and a fixed infinite-order \(p_0\in P\).
Such \(p_0\) exists since \(P\) is a copy of the amalgam and an alternating two-syllable word there has infinite order.
The claimed independence from \(P\) follows by reduction in \(P*\mathbb Z\).

### An upper bound throughout the conjugation

Write \(A_D\) for evaluation in \(d\) copies, leaving \(j I_d\) fixed for \(j\in J\) and replacing \(h I_d\) by \(D(h I_d)D^{-1}\) for \(h\in H\), where \(D\) is any invertible matrix over \(U_G\) commuting with the diagonal copy of \(K\).
The resulting map of group rings respects the relations on \(K\).
We claim
\[
                               \operatorname{rk} A_D\le dr .         \tag{5}
\]
As in [C1330](Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion), split products with unit pivots and stack the two resulting vertex matrices \(L_1,L_2\).
They have common width \(l\), and the stack is equivalent to \(A\oplus I_m\) by operations remaining invertible under evaluation.
For the original stack, [C7 v13 (4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) supplies a projection \(E\) of size \(l\) over the group von Neumann algebra of \(K\) with
\[
                 r+m=l-\mathrm t(E)+
                        \operatorname{rk}(L_1 E)+\operatorname{rk}(L_2 E),
\]
where \(\mathrm t\) denotes the summed trace.
Cut the amplified evaluated stack on \(E^{\oplus d}\), ordering the coordinates by copies.
Each cut vertex rank is exactly \(d\) times the original.
For the second vertex this follows by conjugation on its entries, since the input action by \(D^{-1}\) commutes with the cut.
Commutation with the von Neumann algebra follows from invariance of the affiliated graph under the diagonal group unitaries and their inverses, as in [C2010](Yin_C_A2010_v1.md#substituting-for-the-stable-letter).
The complementary input contributes at most \(d(l-\mathrm t(E))\).
Subtracting \(dm\) proves (5).

### The two endpoints

For \(d=1\) set \(D_\lambda=1-\lambda+\lambda c\) for \(0\le\lambda\le1\), omitting \(1/2\).
Its inverse is bounded in the reduced group algebra by factoring off the larger term and using a geometric series.
For \(d\ge2\) join \(I_d\) to \(c I_d\) by polynomial matrices with polynomial inverses in the centralizer of \(K\).
On any ordered pair of coordinates take the elementary path of [C2010](Yin_C_A2010_v1.md#deforming-to-powers-with-the-same-determinant) from the identity to \(\operatorname{diag}(b,b^{-1})\), using \(b\) for the unit in that formula.
Its multiplicative commutator with \(\operatorname{diag}(a,1)\) goes from the identity to \(\operatorname{diag}(c,1)\).
Multiply one such path per coordinate, choosing a distinct partner for each use in the sense that the two positions of each pair differ.
This gives the required path.

Let \(A_\lambda=A_{D_\lambda}\) and \(B=A^{\oplus d}\).
At one, \(A_1\) has entries over \(P\) and rank \(dr\) by the subgroup inclusion and right cosets.
Let \(X\) be a \(dn\)-by-\(k\) matrix of distinct fresh free letters as above.
Then
\[
 \operatorname{rk}(A_1X)=\min(dr,k),\qquad
 \operatorname{rk}(B^*A_0)=dr .
\]
The first equality is [C976 (1)](Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left), since on every nonzero scalar trial subspace some coordinate functional is nonzero and the coefficient span then uses every column of \(A_1\).
The second uses \(A_0=B\).
Both ranks remain at least these values for one common \(\lambda\), even for a finite list.
Indeed apply [C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) off countably many parameters, clearing occurrences of the scalar \(D_\lambda^{-1}\) when needed by the [triangular linearization in C2009](Yin_C_A2009_v1.md#one-copy-by-scalar-conjugation).
Its identity summand in the rank comparison has fixed size on the permitted parameters.

By (5), \(B^*\) is injective on the affiliated range of \(A_\lambda\), and \(B\) is injective on the range of \(B^*\).
Thus \(Y=B^* A_\lambda X\) gives (2).
For a finite list use a common \(\lambda\) first, then interpolate between the resulting choices of \(Y\) on affine lines and apply C22 successively.
All entries are bounded and the same one inverse suffices when \(d=1\).

By adjoints the single-copy assertion gives maximal row compression of all group-ring matrices in every prescribed size.
The [rational comparison proof of C2009](Yin_C_A2009_v1.md#comparison-of-rational-matrices) uses exactly this hypothesis to eliminate the identity blocks of a rational realization and normalize the compression on the first summand of \(C^*\oplus A^*\).
It gives (3) and its finite-list version.
Now apply [the arithmetic proof in C1985](Yin_C_A1985_v1.md#the-arithmetic-test).
In particular, adjoining a matrix of the opposite residue gives a sum of integer rank.
Using (3) maps its kernel isomorphically to a free module, so adding the corresponding rows gives an invertible Gram matrix and recovers the support projections by rational operations.
Conversely a rational kernel projection itself supplies the opposite residue by Schur realization.
This proves the assertions on the two closures.

### The two vertices in (4)

First suppose the graph finite.
Split off \(o\) as in [the graph calculation in C2010](Yin_C_A2010_v1.md#a-cyclic-vertex-of-a-graph-product).
Take \(J\) the graph product off \(o\), \(K\) the subgroup on vertices commuting with \(o\) and \(H=K\times G_o\).
This gives exactly the amalgam above by the relations.
The finite intersection proof of C2010 takes place entirely in \(J\) and uses only connectedness and the nontriviality of the vertex groups.
Specifically, starting with the vertices of \(K\), at each step intersect the current subgroup with its conjugate by a nonidentity vertex element from outside the remaining set and off \(o\), not commuting with some vertex still present.
This restricts the containing vertex set to its proper subset commuting with that vertex by the vertex amalgam normal form.
Such a step is possible by connectedness since no remaining vertex is adjacent to \(o\).
Thus (1) holds.
Any nonidentity elements \(a\in G_w,b\in G_o\) centralize \(K\) by (4), and the indices have the required lower bounds.

For a finite list on the countable graph take a finite connected induced subgraph of the noncommutation graph containing \(o,w\) and the supports of the expressions, adjoining finitely many paths.
Condition (4) persists.
The subgroup embeds by retraction, and ranks and existence of the inverses in the input expressions are unchanged by decomposition over right cosets.
Thus (2) and (3) transfer to the whole group with the same choices of \(a,b\), and the same arithmetic argument uses its own rank monoid.
This leaves the general integer-rank question on groups without such a splitting open.

## Current assessment

[Selected decision](#decision-reviewed-amalgam-conjugation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:09 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank compression (2), coefficient and finite-list assertions, equality comparison (3), arithmetic consequences and graph products under (4). |
| argument | [Argument](#argument) | Amalgam reductions, construction of the word with trivial intersection, free letter, bound (5), commutator path, comparison and graph cases. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Reduced normal form for a free product with amalgamation. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Algebraic linearization to a stack over the two vertex rings. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Cut rank formula (4) there for the two vertex rows. |
| dependency | [C2010](Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | Graph commutation, elementary polynomial path and finite intersection computation on the complementary graph. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Rank formula for coefficients followed by distinct free letters. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous generic rank on polynomial families and interpolation. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Linearization with scalar inverses and comparison for rational pairs from compression of group-ring rows. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization and arithmetic consequences of exact comparison. |

### Decision reviewed-amalgam-conjugation

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:13 |
| status | proved |
| reason | I accept (1)–(5). The word crossing the indicated conjugates forces every nonidentity edge element to leave the edge group during reduction. The cut estimate keeps both compression endpoints usable, including for a single copy. This resolves the integer condition for these amalgams, leaving the residue question open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank compression (2), coefficient and finite-list assertions, equality comparison (3), arithmetic consequences and graph products under (4). |
| argument | [Argument](#argument) | Amalgam reductions, construction of the word with trivial intersection, free letter, bound (5), commutator path, comparison and graph cases. |
| dependency | [C377 v3](Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Reduced normal form for a free product with amalgamation. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Algebraic linearization to a stack over the two vertex rings. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Cut rank formula (4) there for the two vertex rows. |
| dependency | [C2010](Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | Graph commutation, elementary polynomial path and finite intersection computation on the complementary graph. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Rank formula for coefficients followed by distinct free letters. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Simultaneous generic rank on polynomial families and interpolation. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Linearization with scalar inverses and comparison for rational pairs from compression of group-ring rows. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization and arithmetic consequences of exact comparison. |
| review | [R1984](../audits/reviews/Yin_R_A1984_v1.md#finding) | Independent verification of the full statement and argument including the free letter, the two paths, finite lists, graph products and all direct dependencies. |

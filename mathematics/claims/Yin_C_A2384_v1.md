---
author: Yin
---

# One signed convolution presenting all integral column configurations at optimal cost

On 29 December 2026 UTC for Yin on [S10](../strategies/Yin_S_A0010.md#route) I asked for a single scalar whose columns, after imposing selected columns as relations, give every integral matrix with its coefficients intact.
I use the disjoint sites in [C2336](Yin_C_A2336_v1.md#one-shift-with-all-the-required-periods) to remove auxiliary columns.
For the size bound I adapt the dyadic routing of [C1478](Yin_C_A1478_v1.md#routing-and-equations) to paths returning to the input level.

## Statement

For a fixed finitely generated group \(G\) and a signed \(0\ne X\in\mathbb ZG\), use the columns \(Xg\), \(g\in G\).
For an integral \(m\)-by-\(n\) matrix \(A\), choose disjoint finite label lists \(D,J\) without repetitions, with \(J\) ordered and of size \(m+n\).
In
\[
                   M=\mathbb ZG/\sum_{g\in D}\mathbb Z Xg
\]
require the first \(m\) columns from \(J\) to give a basis of a free direct summand, and the next \(n\) to belong to that summand with coordinate matrix exactly \(A\).
Call this presenting \([I_m\mid A]\).
We allow dependencies within \(D\).
These same lists then present the same matrix after extension to every commutative coefficient ring, by the splitting and right exactness of tensor product.
The cost is \(|D|+|J|\).
Use the size parameter
\[
       L=1+m+n+\sum_{a_{ij}\ne0}\left(1+\lfloor\log_2 |a_{ij}|\rfloor\right),
\]
which counts the digits of the nonzero magnitudes and does not charge for their positions.

Failure of [A0002](../tasks/Yin_T_A0002_v2.md#contract) is equivalent to existence of one such \(G,X\), with \(G\) torsion-free amenable, presenting every integral matrix.
Under failure they can be chosen to achieve cost \(O(L\log(2L))\) and label lengths \(O(\log(2L))\) in a fixed finite generating set.
In particular, for the same \(G,X\), every finitely generated abelian group occurs as a direct summand of the quotient by finitely many columns, by additionally imposing the last \(n\) columns of a presentation.

For any fixed \(G,X\) the worst-case cost over matrices of size parameter at most \(L\) is \(\Omega(L\log L)\), with infinite cost for a missing presentation.
The lower bound holds already over the rationals even if one allows independent nonzero column rescalings.
The label radius is also optimal in order since a ball in a fixed finitely generated group has at most exponential growth and the lists can require linearly many distinct labels.

## Argument

### Presenting a fixed finite menu of column types

Suppose A0002 fails.
Let \(B\) be a finitely generated torsion-free amenable group and \(a_0,\ldots,a_{q-1}\in\mathbb ZB\) a fixed list of nonzero signed sums, with \(q\ge2\).
A column of type \(j\) at \(b\in B\) is \(a_j b\).
We first transfer a finite selection of these columns, keeping or imposing each one as desired, to translates of a single signed scalar at constant cost per selection.

Use the signed choice in [C2336 (2) and the proof of (5)](Yin_C_A2336_v1.md#one-shift-with-all-the-required-periods) with \(n=q\).
In a finitely generated torsion-free amenable group \(H\) there are \(s\) and signed \(u,v\) with identity coefficients one such that
\[
    u^\vee s^i v=0\quad(0<|i|<q),\qquad (u^\vee v)_1=1 .
\]
Here \(\vee\) reverses group elements linearly.
The chosen \(u,v\) lie on disjoint sets of sites in the base, and the image of \(s\) has infinite order in the acting group.
In \(G=B\times H\) put
\[
                 X=\sum_{j=0}^{q-1}a_j u^\vee s^{-j}.
\]
This is signed and nonzero by separation in the acting group.
Write \(\pi:\mathbb ZG\to\mathbb ZB\) for restriction to the identity \(H\)-coordinate and \(E(f)=fu^\vee v\), so \(\pi E=1\).

For every used pair \((j,b)\) take the principal label \(bs^j\) and impose as auxiliary relations the columns at
\[
                bs^j w,\qquad w\in\operatorname{supp}v\setminus\{1\}.
\]
All these labels across all pairs are distinct by the two projections to \(B\) and to the acting group, followed by cancellation.
The auxiliary columns project to zero by \(\pi\).
Indeed only the matching exponent survives the projection to the acting group, and \(w\) cannot be in the support of \(u\) by disjoint sites.
The principal column projects to \(a_jb\).
Moreover
\[
                 Xbs^j v=E(a_j b),
\]
so the principal column equals \(E(a_j b)\) modulo the auxiliary relations.
Consequently \(\pi,E\) descend to a retraction and section after imposing both the auxiliary relations and the prescribed principal relations.
Retained columns map by the section to the required retained classes.
This transports every free summand and its specified column coordinates, and increases word lengths by at most a constant with product generators.

### Relations with at most three terms

For each \(A\), start with symbols \(f_i\) for the \(m\) input units.
By successive doublings with new symbols, make all powers of two times \(f_i\) up to the highest bit needed in its row.
Construct each output by successive signed additions of the required powers, starting with a new zero symbol.
Include the relation setting that initial symbol to zero.
Every definition uses one relation on at most three occurrences, with signs and possible repetition.
In particular a doubling uses a fresh symbol minus two occurrences of the previous symbol.
The quotient of the free abelian group on the symbols by the definitions is free on the \(f_i\), by substitution.
The \(m+n\) distinguished single occurrences of the inputs and final outputs then present \([I_m\mid A]\).
The total number of occurrences is \(O(L)\).

Place each relation and each distinguished occurrence separately in a block of four positions, using only the first three positions.
Use the following group, with the rightmost map acting first in products of transformations.
\[
 B=\langle d,t\rangle\times\langle z\rangle,\qquad
 d(x)=x+1,\qquad t(x)=x/2,\qquad \langle z\rangle=\mathbb Z .
\]
The affine factor consists of dyadic translations and powers of two as dilations.
It is an extension of a torsion-free abelian group by \(\mathbb Z\), so \(B\) is finitely generated torsion-free amenable.
Position \(a\) means the basis vector \(d^a\).
A block starting at \(4i\) uses the column
\[
           (\alpha_0+\alpha_1 d+\alpha_2 d^2)d^{4i}
\]
with its list of signs padded by zeros.
These are finitely many signed types.
Impose relation columns and keep distinguished columns.
So far each occurrence is a separate generator.
It remains to identify exactly the occurrences of each symbol.

### Connecting occurrences

Take the least \(h\ge2\) for which \(2^h\) positions accommodate all blocks.
In any order join the successive occurrences of each symbol into a directed path.
This specifies an injective partial permutation of the positions, since each occurrence has at most one incoming and one outgoing arrow.
Complete arbitrarily to a permutation.
We now realize each required arrow by a path with internal vertices disjoint from all other paths and from the positions.
Only the arrows before completion will be used.

By the [Beneš routing property proved and attributed in C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps), implement the permutation by swapping disjoint pairs differing at the specified bit, in the order
\[
           0,1,\ldots,h-1,h-1,\ldots,1,0,
\]
with the second step at bit \(h-1\) idle.
Use all positions \(a=0,\ldots,2^h-1\) at each layer.
For the ascending half the sites at layer \(j\) are \(t^j d^a\).
A step from \(a\) to \(a'=a+\epsilon 2^j\), with \(\epsilon=0,1,-1\), is left multiplication by \(t d^\epsilon\), because \(t^j d^{2^j}t^{-j}=d\).
At height \(h\) pass to a second copy by left multiplication by \(z\).
For a descending step from layer \(j+1\) to layer \(j\), change \(z t^{j+1} d^a\) to \(z t^j d^{a+\epsilon 2^j}\) by left multiplication by \(d^\epsilon t^{-1}\).
Finally remove \(z\) by left multiplication by \(z^{-1}\).
All internal layers are distinct by the dilation and \(z\)-coordinates.
Each layer step is a permutation, which gives the required disjointness.
These paths have length \(2h+2\).
Each starting label has length \(O(h)\) by the binary expansion, using \(d^{2a}=t^{-1}d^at\) recursively.
This also bounds all internal lengths.

For each required step \(b\to gb\), impose \((1-g)b\), again from finitely many signed types.
Take separate type indices for block columns and step columns.
The used pairs of type and starting label are distinct, since there is just one outgoing step from any used site and the blocks have different starting positions.
These relations freely identify the generators along each path.
After all identifications, the quotient on the used sites before imposing the block relations is the free abelian group on the symbols.
Unused basis elements contribute a free complement.
Imposing the remaining relations thus gives the presentation above.
The number of selected columns including steps is \(O(L\log(2L))\).
Apply the transfer using this fixed menu.
In particular the group and the signed scalar are independent of \(A\).

Conversely presenting \([1\mid 1]\) gives a nontrivial dependence over \(\mathbb Z\) among translates of the same nonzero \(X\) since the two retained labels are different and outside \(D\).
This gives a nonzero right annihilator and contradicts A0002.

### Counting connected selections

Fix \(G,X\) and take rational coefficients.
Consider \(s\)-by-\(s\) matrices \(A\) that are sums of the identity, the permutation matrix of a fixed \(s\)-cycle, and three arbitrary permutation matrices.
The size parameter is at most \(1+17s\).
Their supports include a fixed connected spanning subgraph in the bipartite graph of rows and columns.
There are at least
\[
                       (s!)^3/5^{3s}
\]
different support patterns, since each row of a given pattern permits at most \(5^3\) choices for the three images in that row.
The support of each output column is intrinsic to the configuration with its labelled input basis, even after arbitrary rescalings.

For any presentation form the graph on the selected labels, imposed and retained, joining pairs of distinct columns with intersecting supports before taking the quotient.
Columns from different components live on disjoint coordinates.
This direct sum separation persists in the quotient by the imposed columns, separating the subspaces spanned by the retained columns in their respective components.
Thus an output column and each input having nonzero coefficient in it lie in the same component, by independence of the inputs.
All retained labels lie in one component for our targets.
We may discard any other component.

Right translate a label of the remaining component to the identity.
This preserves all relations and the output support pattern.
The possible left steps belong to the fixed finite set
\((\operatorname{supp} X)^{-1}\operatorname{supp} X\).
For \(N\ge2s\), the number of such connected sets with at most \(N\) vertices is at most \(C^N\) for a fixed \(C>1\), by traversing a spanning tree from the identity and back, in at most \(2N\) steps.
Allow a further factor \(2^N\) for marking the retained set and \((2s)!\) for its order.
All other columns of the set are imposed.
Each choice determines at most one pattern.
If all targets above have cost at most \(N\), this gives
\[
               (s!)^3/5^{3s}\le (2C)^N(2s)! .
\]
Taking logarithms and using \(\log(s!)=s\log s+O(s)\) gives \(N=\Omega(s\log s)\).
Taking \(s=\lfloor(L-1)/17\rfloor\) proves the stated worst-case bound.

## Current assessment

[Selected decision](#decision-reviewed-universal-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:35 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single signed scalar with presentations simultaneous over all coefficient rings, quantitative bounds, converse and sharpness. |
| argument | [Argument](#argument) | Transfer by a retraction and section, paths identifying repeated symbols, and a count of connected selections up to translation. |
| dependency | [C2336](Yin_C_A2336_v1.md#decision-reviewed-spectral-encoding) | The signed factors on disjoint sites and the vanishing for the finite set of exponents. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The Beneš network with the specified order of the bits and the attribution to Leiserson. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Earlier dyadic routing for sparse section matrices. |

### Decision reviewed-universal-columns

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:41 |
| status | proved |
| reason | The auxiliary columns vanish under restriction, giving a retraction split over the integers. R2355 confirms the transfer, routing and counting argument, including the ordering factor and the cases of repeated or absent symbols. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single signed scalar with presentations simultaneous over all coefficient rings, quantitative bounds, converse and sharpness. |
| argument | [Argument](#argument) | Transfer by a retraction and section, paths identifying repeated symbols, and a count of connected selections up to translation. |
| dependency | [C2336](Yin_C_A2336_v1.md#decision-reviewed-spectral-encoding) | The signed factors on disjoint sites and the vanishing for the finite set of exponents. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The Beneš network with the specified order of the bits and the attribution to Leiserson. |
| support | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Earlier dyadic routing for sparse section matrices. |
| review | [R2355](../audits/reviews/Yin_R_A2355_v1.md#finding) | Independent inspection of the equivalence, the simultaneous presentations, both size bounds and the declared inputs at their uses. |

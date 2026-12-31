---
author: Yin
---

# Normal generation with a uniform length estimate for the original group

For A0006 v2 on S42, the embedding of [C2589](Yin_C_A2589_v1.md#statement) makes all sofic images trivial.
For a further reduction of the number of generators it is useful to have a fixed number of normal generators as well, with explicit control of the conjugating words.
We adapt the rank two attachments of [C2588](Yin_C_A2588_v1.md#making-one-element-suffice-for-normal-generation).

## Statement

Fix one nonhalting group \(H\) of C2588 and a fixed finite marking on it.
In particular \(H\) is nontrivial, finitely presented and torsion-free with polynomial time word problem, and every map from \(H\) to a sofic group is trivial.
Here maps of groups are homomorphisms.
For \(Q\) with any list \(g_1,\ldots,g_n\) generating it, \(n\ge1\), there is an embedding into \(B_0\) with the following properties.
Allow trivial and repeated generators.
Use word lengths with inverses.

1. \(B_0\) contains \(L=H*H\) with a fixed generating list \(S_0\) from the two copies, and has a list \(S\) of \(O(n+1)\) generators including \(S_0\).
   Each member of \(S\) is a product of a bounded number of conjugates of elements of \(S_0^{\pm1}\), by words of bounded length in \(S\).
   The expressions depend only on the list indices and the fixed data.
   All homomorphisms from \(B_0\) to sofic groups are trivial.
2. There is a constant \(C\), independent of \(Q,n\), with
   \[
                   |q|_Q\le C|q|_S,\qquad
                   |q|_S\le C|q|_Q\qquad(q\in Q).                     \tag{1}
   \]
   The words for the \(g_i\) are specified independently of the relations of \(Q\).
   The word problem of \(B_0\) has a uniform polynomial time algorithm relative to a word oracle for \(Q\), with time and query lengths polynomial in \(n\) and input word length.
   The construction on presentations is uniform, preserving finite and recursive presentations.
   Every finite subgroup of \(B_0\) is conjugate into \(Q\).
3. Suppose \(\mathcal C\) is a class of countable groups containing \(H\), satisfying [C2586 (1)](Yin_C_A2586_v1.md#statement) on every finite nonempty list with repetitions.
   That is, products of the separate Bernoulli orbit relations satisfy MDC.
   For \(Q\in\mathcal C\) one may add all the resulting \(B_0\) retaining this same product condition.
   In particular the regular integral group-ring bounds of A0006 hold with lower bound zero on these groups, with the trace summed on matrix diagonals and zero omitted.

The algebraic and length assertions do not require any determinant assumption.

## Argument

### Fixed groups and attachments

Use the perfect torsion-free virtually abelian group \(D\) in [C1622](Yin_C_A1622_v1.md#an-explicit-torsion-free-extension-of-a-finite-perfect-group).
Use an element \(c\) lifting a three-cycle of the quotient \(A_5\), with \(c\) included in the fixed finite marking.
As in C2588, \(c\) has infinite order and normally generates \(D\).
Indeed the three-cycles are conjugate and generate \(A_5\), so the remaining quotient by the normal closure would be an image of the abelian lattice, hence trivial by perfectness.
Any homomorphism on \(D\) making \(c\) central is therefore trivial, since the image would be cyclic and perfect.

Use infinite cyclic factors for the new letters \(u,t,z\).
Start with
\[
           C_0=(Q*\langle u\rangle)\times\langle t\rangle,\qquad
                        X=(u,g_1u,\ldots,g_nu).
\]
For each entry \(x\) of \(X\) attach its own copy of \(D\times\langle z\rangle\) with
\[
                              c=x,\qquad z=x t.                         \tag{2}
\]
These are identifications of free abelian groups of rank two.
Each \(x\) has exponent one in \(u\), so \(x,t\) are independent, and \(x,xt\) give another basis.
Use one more edge to attach \(L\) to \(C_0\) along
\[
                             t=p_0 q_0,                                \tag{3}
\]
where \(p_0,q_0\) are fixed nonidentity elements of the two respective factors of \(L\).
The right side has infinite order by reduced form.
Let \(B_0\) be the fundamental group of this tree.
We use the vertex inclusions and graph normal form of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop).

Take \(S\) to consist of \(S_0\) and the marked generators of each \(D\times\langle z\rangle\), including \(c,z\).
They generate the central group too, since (2) recovers all entries of \(X\) and \(t\), and \(g_i=(g_i u)u^{-1}\).
In the fixed group \(D\times\langle z\rangle\) killing \(c^{-1}z\) makes \(c\) central, then kills \(D\) and \(z\).
Thus each of its fixed generators is a product of a fixed finite number of conjugates of \((c^{-1}z)^{\pm1}\).
Such expressions can be fixed effectively by enumeration with the word algorithm of this one group.
Under (2) and (3) the normal generator becomes \(p_0 q_0\).
Conjugation distributes over products, giving exactly the uniform assertion in part 1.
The assertion about sofic targets follows on killing the two copies of \(H\).

The tree presentation uses only the input presentation, fixed presentations for the leaves and cyclic factors, and the indicated identifications and commutations.
One can keep just \(S\) by eliminating the central generators by their displayed words.
This gives the presentation assertions.
A finite subgroup acting on the associated tree fixes a vertex, since its finite orbit spans a finite subtree and a central edge cannot be inverted.
The same reasoning applies to the free products.
The leaf groups are torsion-free, while all finite subgroups of \(C_0\) project trivially to its infinite cyclic factor and are conjugate into \(Q\) in the other factor.
This proves the finite subgroup assertion.

### An exact central length on each edge

Give \(C_0\) the word length in the list of all \(x,x t\) for \(x\) in \(X\).
Let \(\chi\) count the exponent of \(u\) and \(\nu\) that of \(t\).
On \(x^r t^s\) this length is exactly
\[
                               |r-s|+|s| .                            \tag{4}
\]
Indeed each generator is a coordinate vector for the homomorphism \((\chi-\nu,\nu)\), and \(x^{r-s}(xt)^s\) gives the upper bound.
This choice works simultaneously for every entry, including repetitions.
On \(Q\) this length dominates the original word length by the retraction killing \(u,t\), which sends each generator to the identity or an original generator.

On \(L\) use the reduced free product syllable length.
It takes value \(2|s|\) on \((p_0 q_0)^s\), exactly the length in (4) of \(t^s\).
On \(D\times\langle z\rangle\) use
\[
                  F(d z^k)=\|v(d)\|/\lambda+|k|,\qquad
                  \lambda=\|v(c^3)\|/3>0 .
\]
Here \(v\) is the translation vector in C1622 and the norm is Euclidean.
The linear action is by permutations, so this is subadditive.
As in [C2588](Yin_C_A2588_v1.md#word-lengths-during-reduction), \(c^3\) is a nonidentity translation, and writing \(l=3j+i\), \(0\le i<3\), shows that
\(\|v(c^l)\|/\lambda\) differs from \(|l|\) by a bounded amount.
Thus (2) transfers \(x^r t^s\) to \(c^{r-s}z^s\) with change of weight bounded independently of both exponents and the input.

For a word of length \(N\) in \(S\) use the corresponding loop based at \(C_0\), going out and back around each leaf letter.
The sum of these weights on all current vertex labels is initially \(O(N)\).
Multiplication of adjacent labels does not increase it, and every pinch transferring an element of an edge subgroup increases it by at most a fixed constant.
There are at most \(N\) pinches.
When the element belongs to \(Q\), the final reduced loop has no crossings.
Indeed otherwise adjoining its inverse as a central group element would give a reduced identity loop of positive crossing count.
The final length in \(C_0\) is therefore \(O(N)\), proving the first inequality of (1).
The other follows from (2) and the two-letter expressions for \(g_i\).

### Word tests and determinants

At any successful transfer the exponents are \(O(N)\) by the same weight estimates, so even summing over all transfers adds only \(O((1+N)^2)\) explicit letters.
At \(C_0\) use the counts \(\chi,\nu\) for the candidate exponents and test the actual required equality using free product reduction and the oracle in \(Q\).
This also tests membership in \(\langle t\rangle\).
In \(L\) the syllable length bounds the possible exponents in (3), and comparisons use the fixed word algorithm of \(H\).
In a \(D\) leaf the extra \(z\)-exponent is read directly.
For a power of \(c\), try the three residues \(i\) modulo three and test whether the translation vector minus \(v(c^i)\) is an integral multiple of \(v(c^3)\), checking the permutation as well.
These are sums and permutations in fixed rational lattice coordinates.
Scanning for pinches and making the final vertex test takes polynomial time, including failed membership tests on words of polynomial length.
No equality beyond the oracle for \(Q\) is required.

For part 3, [C2694](Yin_C_A2694_v1.md#closure-under-graph-actions) permits free and finite direct products and adjoining all countable sofic groups.
This includes the cyclic and virtually abelian groups used here.
All attaching groups in (2) and (3) are amenable.
Thus [C2695](Yin_C_A2695_v1.md#simultaneous-determinant-bound) gives precisely the simultaneous enlargement claimed and the regular sign.

## Current assessment

[Selected decision](#decision-reviewed-uniform-metric)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:12 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniformly bounded normal generation from a fixed free product, two word length estimates, algorithms, finite subgroups and the product condition. |
| argument | [Argument](#argument) | Rank two and cyclic attachments, the central metric, subadditive weights, normal form and the measured sign. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Graph normal form and vertex and tree conventions. |
| dependency | [C1622](Yin_C_A1622_v1.md#decision-reviewed-weighted-substitution) | Fixed perfect torsion-free virtually abelian group with lattice coordinates and finite presentation. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Fixed nonhalting group, normal generator of the virtually abelian group and translation estimate in the rank two attachments. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement by graph products and sofic groups. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Amenable edge attachments and regular sign. |
| support | [C2589](Yin_C_A2589_v1.md#decision-reviewed-isometric) | Earlier isometric construction without a fixed list of normal generators. |

### Decision reviewed-uniform-metric

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:17 |
| status | proved |
| reason | The central length gives the prescribed two exponents with equal unit costs for all incidences. The leaf weights cross the edges with uniformly bounded error, and the fixed normal generator expressions suffice for every list size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniformly bounded normal generation from a fixed free product, two word length estimates, algorithms, finite subgroups and the product condition. |
| argument | [Argument](#argument) | Rank two and cyclic attachments, the central metric, subadditive weights, normal form and the measured sign. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Graph normal form and vertex and tree conventions. |
| dependency | [C1622](Yin_C_A1622_v1.md#decision-reviewed-weighted-substitution) | Fixed perfect torsion-free virtually abelian group with lattice coordinates and finite presentation. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Fixed nonhalting group, normal generator of the virtually abelian group and translation estimate in the rank two attachments. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement by graph products and sofic groups. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Amenable edge attachments and regular sign. |
| support | [C2589](Yin_C_A2589_v1.md#decision-reviewed-isometric) | Earlier isometric construction without a fixed list of normal generators. |
| review | [R2687](../audits/reviews/Yin_R_A2687_v1.md#finding) | Independent review of the entire statement and argument, including the uniform estimates, normal generation, presentations, word algorithm and product condition. |

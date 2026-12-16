---
author: Yin
---

# Reducing the comparison for an amenable subgroup to the kernel of all sofic images

On 16 December 2026 UTC I investigated [the subgroup comparison in S45](../strategies/Yin_S_A0045.md#the-remaining-subgroup-question) for [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The permutation part of the approximation can ignore every element in the common kernel.
The original group supplies the labels on the entries.
The [optimization in C727](Yin_C_A0727_v1.md#statement) and the [abelian subgroup calculation in C724](Yin_C_A0724_v1.md#statement) handle different parts of the same incidence.

## Statement

For a discrete group \(G\) write \(D(G)\) for the nonnegative logarithmic Fuglede–Kadison determinant bound on all square integral group matrices, with zero omitted.
Use left convolution, canonical trace and its sum over the diagonal, the group von Neumann algebra \(M_G\) and its affiliated algebra \(U_G\).
Write \(E_K(G)\) for the closure in rank distance of the actual regular closure \(R_K(G)\) of \(KG\) in \(U_G\), where \(K\subseteq\mathbb C\) is a subfield stable under complex conjugation.
Write \(E_G,R_G\) for the complex rings.
For \(H\le G\) use the [filtration comparison of C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
Write
\[
  S(G)=\bigcap_{\psi:G\to Q,\ Q\ {\rm sofic}}\ker\psi .
\]

1. Suppose \(D(G)\) and let \(\pi:G\to Q\) be a homomorphism to a sofic group with \(\pi(H)\) amenable.
   Then
   \[
     \text{equality of complex filtrations for } H\le G
        \quad\Longleftrightarrow\quad
     \text{equality for } H\cap\ker\pi\le G .                        \tag{1}
   \]
   Both comparisons are in the original ambient group.
   Thus for **any amenable** \(H\) the comparison is equivalent to that for \(H\cap S(G)\le G\).
   In particular the comparison holds if \(H\cap S(G)\) is virtually abelian.
   This last sufficient condition only needs amenability of the image of \(H\) in \(G/S(G)\).
   All the affirmative conclusions give equality of filtrations over every such \(K\), and
   \[
     \begin{split}
           E_K(G)\cap U_H&=E_K(H),\\
           s(\mathbb E_H P)&\text{ is over }E_K(H)
                      \qquad(P\text{ any matrix projection over }E_K(G)),\\
           E_K(G)\otimes_{E_K(H)}U_H&\longrightarrow U_G
                            \quad\text{is injective by multiplication}.
     \end{split}                                                     \tag{2}
   \]
   The expectation acts entrywise and \(s\) is support.
   We impose no determinant bound on a direct power, a free product or an amalgam of copies.

2. More generally let \(D(B)\) hold and \(Q\) be sofic.
   For an arbitrary subgroup \(H\le B\times Q\) with amenable projection onto its image in \(Q\), equality of complex filtrations for \(H\le B\times Q\) is equivalent to equality for \(H\cap B\le B\).
   In particular this holds if \(H\) projects onto \(B\).
   This extends the [product statement of C459](Yin_C_A0459_v1.md#statement) to one determinant test on the coefficient group, meaning \(D(B)\) in all matrix sizes.

3. Take a connected graph of groups with injective edge maps and fundamental group \(J\).
   Suppose each vertex group \(V\) satisfies \(D(V)\).
   At each incidence \(H\le V\) require that the image of \(H\) in \(V/S(V)\) be amenable and that the comparison hold at \(H\cap S(V)\le V\).
   A virtually abelian intersection suffices.
   Then the [graph conclusions of C417, part 2](Yin_C_A0417_v1.md#conclusions) hold.
   In particular, if each \(R_H\) is rank closed, for example if each vertex has finite rank denominator, then
   \[
          \Lambda(J)=\sum_V\Lambda(V),\qquad
          (\forall V,\ D_V=R_V)\ \Longrightarrow\ D_J=R_J .        \tag{3}
   \]
   Here \(\Lambda\) is the additive group of complex group-ring matrix nullities and \(D_V\) denotes the division closure, distinct from the assertion \(D(V)\).
   Thus strong Atiyah passes from vertices satisfying it under these incidence hypotheses whenever the orders of the finite subgroups of \(J\) are bounded.
   The same conclusion for torsion-free vertex groups with integral ranks gives a torsion-free graph group with integral ranks.
   If each vertex has finite rank denominator, the closure conclusion applies without requiring a common denominator.

In particular **arbitrary amenable edge groups** work when each vertex is a finite direct product of the selected two-generator torsion-free groups of [C700](Yin_C_A0700_v1.md#statement).
These vertices can be finitely presented hyperlinear nonsofic groups and the resulting graph has integral ranks.
The hypotheses also cover all amenable subgroups of the [central Prüfer examples of C697](Yin_C_A0697_v1.md#statement) for the filtration assertion, without a finite denominator there.

## A product with a sofic group

Let \(A\le Q\) be amenable.
We first have equality for
\[
                           B\times A\le B\times Q .                 \tag{4}
\]
Suppose \(B,Q\) countable.
Use a sequence of sofic permutation models of \(Q\), restricting the same permutations to \(A\).
Such models on growing finite sets can be chosen by exhausting the fixed multiplication and separation tests and taking repetitions.
On an element \((b,q)\) use the matrix with this permutation for \(q\) and label \(b\) on every nonzero entry.
The word traces converge to the regular trace on \(B\times Q\).
A word with nonidentity \(B\)-component has trace zero, and otherwise the assertion is the fixed point test in \(Q\).
Apply C727 with \(H=B\times A\) and the two projections for \(\psi,\theta\).
The kernel in that statement maps onto all of \(B\), where the required comparison is identical.
All the hypotheses hold using \(D(B)\) only.
This proves (4).

For arbitrary cardinality use the [countable reduction of C459](Yin_C_A0459_v1.md#direct-products-and-graphs).
In detail use [C417 (2)](Yin_C_A0417_v1.md#conclusions) for the amalgam of countably many copies of \(B\times Q\) over \(B\times A\).
Take the graph projection of an element of the rank closure on the amalgam affiliated over \(B\times A\).
Its entries have countable Fourier support there, and in a sequence of actual regular approximations of the projection only countably many group labels occur.
Use the coordinates in all these supports and finite words for the labels to generate countable \(B_0\le B,\ Q_0\le Q\).
Use \(A_0=A\cap Q_0\) in the smaller amalgam.
It embeds by normal form since the intersection of each smaller vertex with the old amalgamating subgroup is exactly the smaller subgroup.
The graph projection is now over the smaller rank closure by approximation, and over \(M_{B_0\times A_0}\) by Fourier support.
The determinant sign passes to \(B_0\) on decomposing into right cosets, and \(Q_0,A_0\) retain soficity and amenability respectively.
For the latter property one may take the part of a Følner set on a right coset of the subgroup with at most the average relative boundary and translate back.
Apply (4) for these groups and C417 (2) to put the projection over \(E_{B_0\times A_0}\).
This gives the required intersection on the full amalgam by graph recovery, proving (4) in general.

Given \(H\) in part 2 let \(A\) be its projection in \(Q\).
Equality for \(H\le B\times Q\) is equivalent by (4) to equality for \(H\le B\times A\).
Indeed the intermediate and outer maximum values agree for every input from \(M_H\), and equality of value functions is equivalent to equality of filtrations by [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice).
Apply C417 (6) to the normal subgroup \(B\) of \(B\times A\).
This gives the equivalence in part 2.
If \(H\) projects onto \(B\), then \(H\cap B\) is normal in \(B\), by lifting the conjugator to \(H\).
The map from \(A\) taking the second coordinate of a pair in \(H\) to its first coordinate modulo \(H\cap B\) is well defined and onto.
Thus \(B/(H\cap B)\) is amenable, and C417 (6) applies again.

## The kernel in the original group

Apply part 2 with \(B=G\) and use the graph embedding
\[
           \iota:G\to G\times Q,\qquad g\mapsto(g,\pi(g)).
\]
The intersection of \(\iota(H)\) with \(G\times\{1\}\) is \((H\cap\ker\pi)\times\{1\}\).
Thus equality at \(H\cap\ker\pi\le G\) implies equality at \(\iota(H)\le G\times Q\).
Restrict the ambient group to \(\iota(G)\) by the intermediate value comparison to obtain the forward transfer to \(H\le G\).
Conversely \(H/(H\cap\ker\pi)\) is amenable, so equality for \(H\cap\ker\pi\le H\) follows by C417 (6).
Use transitivity to obtain the other direction of (1).

The quotient \(G/S(G)\) is sofic by the [finite tests in C704](Yin_C_A0704_v1.md#a-sofic-quotient).
Indeed for a finite set one can distinguish its distinct images on finitely many of the sofic quotients and take products of their permutation models.
Every image of an amenable subgroup is amenable, by pulling functions back in the invariant mean.
Now use (1), the [virtually abelian comparison of C716](Yin_C_A0716_v1.md#statement) and [C725](Yin_C_A0725_v1.md#statement) for the other coefficient fields.
The rank invariance assumption there holds by [C476, part 2](Yin_C_A0476_v1.md#statement).
This proves part 1.

## Graphs and examples

Part 1 checks every incidence in part 3.
Apply C417, part 2.
All the hypotheses for (3) and its consequences are as in [C716](Yin_C_A0716_v1.md#edge-rings-and-the-resulting-ranks) after the step of checking rank closedness at each edge.
In particular finite denominator at a vertex bounds the denominator at each incident subgroup by restriction, and the division and regular closures at that vertex agree by [C711, part 2](Yin_C_A0711_v1.md#statement).
The rank lattice at the vertices and the fixed-vertex argument for finite subgroups give the strong Atiyah conclusion, including for infinite graphs.
The associated deletion statement applies in [A0003](../tasks/Yin_T_A0003_v3.md#contract) when the resulting group is finitely generated and torsion-free.

For a finite product of the selected \(B_i\) of C700, both \(D\) and integrality hold by [C702](Yin_C_A0702_v1.md#statement).
The group \(S\) of the product is contained in the product of the finite residuals by composing coordinate projections with finite quotients.
Each residual is a finite direct product of free groups by C700.
Every amenable subgroup of a free group is cyclic or trivial.
Indeed a subgroup acts freely on the Cayley tree and is free by choosing a spanning tree in the quotient graph and taking the remaining oriented edges as a basis.
Lifting paths identifies reduced edge words with paths from a fixed lift to its translates, and a closed reduced lift in the tree is empty.
A group free on at least two generators contains the free group on two generators, which fails the Følner criterion since every finite nonempty subset of its four-regular tree has at least twice as many edges leaving it as vertices, by counting the internal edges of the forest.
The failure passes to any group containing that subgroup by the coset argument above.
It follows by projection to the free factors that every amenable subgroup of this product of residuals is abelian.
Consequently \(H\cap S\) is abelian at every amenable incidence as asserted.
For the examples of C697 the corresponding \(S\) itself is abelian by the displayed central quotient there, and the sign holds.
This proves the remaining examples.

The proof of (1) does not reduce the ambient group to its subgroup \(S(G)\).
If \(H\subseteq S(G)\), the quotient by \(S(G)\) gives the same inclusion back.
In this case new information about the subgroup inside \(G\) is needed, except when an existing comparison such as C724 applies.

## Current assessment

[Selected decision](#decision-reviewed-sofic-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:34 |
| status | open |
| reason | Check the reduction in the original group, the product comparison without a bound on powers of the coefficient group, and the graph implications for the hyperlinear examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both directions at an amenable image, common kernel, coefficient extensions, direct products and graphs with their separate conditions. |
| argument | [Product](#a-product-with-a-sofic-group) | Use of exact labels in (2) of C727, countable reduction, comparison and the surjective projection case. |
| argument | [Kernel](#the-kernel-in-the-original-group) | Diagonal inclusion, transitivity, common sofic quotient and substitution of the field. |
| argument | [Graphs](#graphs-and-examples) | The sharp denominator, deletion, amenable subgroups in finite products of free groups and the case with a central Prüfer subgroup. |
| dependency | [C727](Yin_C_A0727_v1.md#statement) | Value comparison under the determinant sign only at the fixed coefficient group. |
| dependency | [C459](Yin_C_A0459_v1.md#direct-products-and-graphs) | Countable reduction for the product, with only the sign on subgroups required here. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Amalgam test, comparison for amenable quotients, transitivity and both choices of graph coefficients. |
| dependency | [C704](Yin_C_A0704_v1.md#a-sofic-quotient) | Soficity of the quotient by the intersection of kernels. |
| dependency | [C716](Yin_C_A0716_v1.md#statement) | Virtually abelian subgroups and the consequences of the graph lattice. |
| dependency | [C725](Yin_C_A0725_v1.md#statement) | All conjugation-stable fields under the rank hypothesis. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | The rank hypothesis for the single-group bound. |
| dependency | [C711](Yin_C_A0711_v1.md#statement) | Equality of closures under the sign and finite denominator. |
| dependency | [C700](Yin_C_A0700_v1.md#statement) | Finite residuals and the family of finitely presented torsion-free examples. |
| dependency | [C702](Yin_C_A0702_v1.md#statement) | Integral ranks and determinant bounds on the selected products. |
| dependency | [C697](Yin_C_A0697_v1.md#statement) | Group with central Prüfer kernel. |
| support | [C724](Yin_C_A0724_v1.md#statement) | Abelian comparison used by C716. |

### Decision reviewed-sofic-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:41 |
| status | proved |
| reason | C727 and a diagonal graph embedding prove the transfer in the same ambient group. The converse uses the amenable image alone. The field convention of C725 is now explicit at the definition. The rank and deletion conclusions keep their separate hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both directions at an amenable image, common kernel, coefficient extensions, direct products and graphs with their separate conditions. |
| argument | [Product](#a-product-with-a-sofic-group) | Use of exact labels in (2) of C727, countable reduction, comparison and the surjective projection case. |
| argument | [Kernel](#the-kernel-in-the-original-group) | Diagonal inclusion, transitivity, common sofic quotient and substitution of the field. |
| argument | [Graphs](#graphs-and-examples) | The sharp denominator, deletion, amenable subgroups in finite products of free groups and the case with a central Prüfer subgroup. |
| dependency | [C727](Yin_C_A0727_v1.md#statement) | Value comparison under the determinant sign only at the fixed coefficient group. |
| dependency | [C459](Yin_C_A0459_v1.md#direct-products-and-graphs) | Countable reduction for the product, with only the sign on subgroups required here. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Amalgam test, comparison for amenable quotients, transitivity and both choices of graph coefficients. |
| dependency | [C704](Yin_C_A0704_v1.md#a-sofic-quotient) | Soficity of the quotient by the intersection of kernels. |
| dependency | [C716](Yin_C_A0716_v1.md#statement) | Virtually abelian subgroups and the consequences of the graph lattice. |
| dependency | [C725](Yin_C_A0725_v1.md#statement) | All conjugation-stable fields under the rank hypothesis. |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | The rank hypothesis for the single-group bound. |
| dependency | [C711](Yin_C_A0711_v1.md#statement) | Equality of closures under the sign and finite denominator. |
| dependency | [C700](Yin_C_A0700_v1.md#statement) | Finite residuals and the family of finitely presented torsion-free examples. |
| dependency | [C702](Yin_C_A0702_v1.md#statement) | Integral ranks and determinant bounds on the selected products. |
| dependency | [C697](Yin_C_A0697_v1.md#statement) | Group with central Prüfer kernel. |
| support | [C724](Yin_C_A0724_v1.md#statement) | Abelian comparison used by C716. |
| dependency | [Diekert and Weiß](../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Reduced words, tree action and the free subgroup result in Corollary 3.20. |
| dependency | [Bekka, de la Harpe and Valette](../literature/pdf/BHV08--draft-2007.pdf#page=472) | Theorem G.5.1 for the Følner criterion. See also Proposition G.2.2(i), Example G.2.4(ii) and Corollaries G.3.4–5 for the amenability properties. |
| support | [Elek and Szabó](../literature/pdf/ES05.pdf#page=2) | Definition 1.2 and closure under products and subgroups. |
| review | [R679](../audits/reviews/Yin_R_A0679_v1.md#finding) | All three parts and examples, including arbitrary cardinalities and the precise use of amenability. |

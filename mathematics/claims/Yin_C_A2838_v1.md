---
author: Yin
---

# Comparing a subgroup with all its unitary images by removing successive graph products

The subgroup in a permutational wreath product need not allow independent changes of lamps.
One can still compare with a quotient that identifies elements at different sites, without extending the quotient map to the ambient group.
After finitely many steps ending at the trivial group this works for every unitary representation in a finite tracial algebra.

I obtained the comparison on 31 December 2026 UTC for Yin on S49 for A0006 v2.
It uses the cyclic case of [C1905](Yin_C_A1905_v1.md#cyclic-letters).
In particular it removes the finite model assumption on the action in the first part of [C2837](Yin_C_A2837_v1.md#a-comparison-with-free-groups-at-the-base).

## Statement

### Projection through a graph product

Use discrete groups \(B_0,\ldots,B_m\) with specified embeddings for \(1\le i\le m\)
\[
                     B_{i-1}\hookrightarrow A_i\rtimes B_i .
\]
Here \(A_i\) is the graph product of infinite cyclic groups on a simple graph, that is, the group on one letter per vertex with commutation imposed on each pair of adjacent vertices.
The action of \(B_i\) is induced by a permutation action on the vertices preserving adjacency.
Write \(b_i\) for the successive projection of \(b=b_0\in B_0\) to \(B_i\), and \((a_i(b),b_i)\) for the image of \(b_{i-1}\).
Choose any finite word representing each needed \(a_i(b)\), with length \(n_i(b)\) in vertex letters and their inverses.

Let \(D\) be a von Neumann algebra with a faithful normal tracial state, and \(\rho:B_0\to\mathcal U(D)\) any group homomorphism.
Write \(\lambda\) for the left regular unitaries of the group indicated by the subscript or argument.
Use summed matrix traces over the tracial states, with the product state on separate factors.
For a rectangular matrix \(X\) of finite sums of scalar multiples of marks \(b\in B_0\) evaluate each occurrence of \(b\) as follows.
\[
 \begin{array}{ll}
     X_0: & \lambda_{B_0}(b),\\
     X_*: & \rho(b)\otimes\lambda_{B_m}(b_m).
 \end{array}
\]
Count the occurrences before collecting, with multiplicity across the matrix.
Use \(r\) for the trace of the range projection, \(J_s(X)=\tfrac12\mathrm t\log(X^*X+sI)\) for \(s>0\), and \(\mathcal P\) for the trace integral of \(\log\) over positive singular values omitting the kernel.
Then
\[
 \boxed{\quad J_s(X_0)\ \ge\ J_s(X_*)-
        \log 2\sum_{\text{occurrences of } b}\sum_{i=1}^m n_i(b),
                \qquad r(X_*)\le r(X_0) .\quad}                       \tag{1}
\]
At equal ranks the same lower estimate holds for \(\mathcal P\), allowing \(-\infty\).

If \(B_m\) is trivial, \(X_*\) is just evaluation at \(\rho\).
For a group homomorphism \(p:B_0\to H\) such that \(b_m=1\) whenever \(p(b)=1\), one may take \(X_*\) to be ordinary regular evaluation at the images in \(H\).
In particular for \(m=1\) every quotient retaining the projection to the acting group is allowed.
No condition of finite approximation on any action or on \(H\) is needed.

### Products and marked limits

These finite systems of embeddings with trivial final group are closed under subgroups at the start and finite direct products of starting groups.
Every starting group is locally indicable, meaning that each nontrivial finitely generated subgroup maps onto the integers.

Consider the following larger collection of groups \(G\).
For each finite marking generating a subgroup \(U\le G\), suppose there exist groups \(V_j\) with the same number of marks generating them and having the following properties.

* Each \(V_j\) has such a finite system of embeddings ending in the trivial group, of length possibly depending on \(j\).
* There is a homomorphism \(V_j\to U\) carrying the marks of \(V_j\) to the indicated marks of \(U\).
* The identity tests of \(V_j\) on every fixed word eventually agree with those of \(U\).

Then \(G\) is locally indicable.
For every rectangular complex group matrix \(X\) and every unitary representation \(\rho:G\to\mathcal U(D)\) as above,
\[
                              r(\rho X)\le r(\lambda_G X).           \tag{2}
\]
This collection is closed under finite direct products, subgroups and directed unions.
In (2) we assert no uniform logarithmic cost for an unbounded sequence of systems.

For arbitrary direct products there is the following assertion with the quotient taken in each coordinate.
Let \(G=\prod_{s\in S}G_s\) with each \(G_s\) in the collection, and use any homomorphisms \(p_s:G_s\to H_s\).
Use \(S\) of any cardinality, \(H=\prod_{s\in S}H_s\), and \(p=\prod_s p_s\).
Then \(G\) is locally indicable, and \(r(\lambda_H(pX))\le r(\lambda_G X)\) for every rectangular complex group matrix.

Consequently take any finite marking of this \(G\) and its image marking on \(H\).
This includes a single group from the collection and **any** quotient.
For an expression \(X(z)\) as in [C2835](Yin_C_A2835_v1.md#tests-around-integers), including relative inverses and arbitrary complex specializations, use its computable length \(l\) for the comparison with a model.
Suppose \(H\) has the same word answers through length \(l\), and each nontrivial subgroup of \(H\) generated by words of length at most \(l\) maps onto the integers.
Then \(X(z)\) has identical integer ranks on \(H,G\) and every locally indicable model with those answers.
Both positive and negative logarithms off the kernel on \(H\) satisfy the bound (2) of C2835 at infinity with zero error.

## Argument

### Keeping the image in the coefficient algebra

We may use countable groups and graphs throughout the comparison.
Restrict to the subgroup generated by the marks and successively to its projected images.
At each step retain the orbits under the projected subgroup of the finitely many vertices used in the indicated words.
They form a countable induced subgraph, whose graph product embeds by the retraction killing the other letters.
This gives the required restricted embeddings.
Regular traces restrict to the subgroup traces and determine the same singular laws, by agreement on all moments of bounded positive squares.

For \(0\le i\le m\) evaluate each term at
\[
                            \rho(b)\otimes\lambda_{B_i}(b_i).
\]
Call the resulting matrix \(Y_i\).
At \(i=0\) this gives exactly the singular law of \(X_0\).
Indeed the trace of the image of a group word is zero if its value in \(B_0\) is nontrivial, and is one otherwise.
At step \(i\) embed the group factor for \(Y_{i-1}\) into that of \(A_i\rtimes B_i\), preserving the singular law again by the subgroup trace.
Use [C1905](Yin_C_A1905_v1.md#cyclic-letters) (2) and (3) with \(K=B_i\), trivial action on \(D\), and order \(q=1\) on every used orbit.
The coefficient \(\rho(b)\) at each occurrence stays fixed.
The graph word of length \(n_i(b)\) disappears and the acting letter \(b_i\) remains, exactly giving \(Y_i\).
This use of the independent coefficient algebra does not require the assignment \(b\mapsto\rho(b)\) to extend beyond the original subgroup.
Sum the inequalities over the steps, noting that \(Y_m=X_*\).

Divide by \(\tfrac12\log s\) as \(s\downarrow0\).
The inequality reverses, the constant drops out and the two normalized logarithms tend to the respective nullities by dominated convergence on the bounded singular spectra.
This gives (1) by subtracting from the common input width.
At equal ranks subtract the common kernel term and use monotone convergence below a constant upper bound.
For the asserted choice of \(p\) take \(\rho=\lambda_H\circ p\).
The pair \((p(b),b_m)\) is trivial exactly when \(p(b)\) is trivial, giving the same singular law as on \(H\).

### Closure and the comparison at a limit

A finite product of the embeddings at one step embeds the product into the graph product on the disjoint lists with **all** edges added between different lists, extended by the product of the acting groups.
The mutual commutations give the direct product by the presentations.
Each acting group acts trivially on the other lists.
Pad shorter systems with trivial stages.
A subgroup at the start inherits the embeddings by restriction.

Local indicability passes to subgroups and directed unions.
It passes to extensions by projecting a finitely generated subgroup to the quotient if the projection is nontrivial, and using the kernel otherwise.
It passes to arbitrary direct products by projecting to a coordinate with nontrivial image.
Every graph product here is locally indicable, as one sees first on finite induced subgraphs.
Deleting one vertex \(v\) gives a split map onto the remaining group \(P\).
The kernel is free on the left cosets \(P/J\) of the subgroup \(J\) on the neighbors of \(v\).
Indeed give the free group the left permutation action of \(P\).
In its semidirect product with \(P\) send \(v\) to the letter at \(J\) and the other generators to the original letters in \(P\).
These images respect the defining commutations since \(J\) fixes its own coset.
The inverse sends the letter at \(gJ\) to \(gvg^{-1}\), well defined since \(J\) commutes with \(v\), and is equivariant by construction.
Free groups are locally indicable since their subgroups are free, as seen by taking a spanning tree in the quotient of their Cayley tree by the subgroup and using its complementary edges as generators of the fundamental group.
This proves the claim inductively and then by directed unions.
Thus the finite systems ending at the trivial group have locally indicable starting groups by the extension property.

For a nontrivial marked subgroup \(U\) as in the statement, eventually \(V_j\) is nontrivial.
The exponent vectors of the relations of \(U\) cannot span the rational space on the marks.
Otherwise finitely many of the relations giving a basis would also hold in all sufficiently late \(V_j\), precluding their maps onto the integers.
An integer vector annihilating the span and with relatively prime coordinates gives the desired map onto the integers for \(U\).
Thus the groups in the collection are locally indicable.

In (2) take a finite marking including the labels of \(X\).
The pullback of \(\rho\) to \(V_j\) gives the same evaluated matrix, so (1) bounds its rank from above by the regular rank on \(V_j\).
This regular rank equals the rank on \(U\) eventually.
Indeed apply [C2835](Yin_C_A2835_v1.md#tests-against-a-model) at zero error to \(V_j\), using \(V_j\) itself as model, with the complex coefficients as parameters.
The finite rule gives the same rank for every locally indicable model with those word answers, including \(U\) for large \(j\).
Restriction of the trace from \(G\) to \(U\) gives (2).

The collection is closed under subgroups and directed unions by the test on each finite marking.
For a finite product project the marking into each factor and use the simultaneous tuple of the lifted marks in the finite product of the corresponding \(V_j\)'s.
The subgroup it generates maps onto the marked subgroup of the product by the given maps.
Tests eventually agree by taking the conjunction of finitely many word tests, proving the asserted closure.

### Arbitrarily many coordinate maps

Given the finite marking consisting of the labels of \(X\), consider all words in it and all corresponding words on the image marking.
Choose increasing finite sets of coordinates eventually containing a witness for each word nontrivial on either side, using countability of the list.
The projections of the markings onto these finite products therefore converge by word tests on both sides.
At every finite stage use (2) for the corresponding product with the regular representation of the image group pulled back.
On the source side the ranks eventually agree with the rank on \(G\) by local indicability and the finite rule just used.
On the image side the singular laws converge weakly.
All moments of the squared singular values converge by the word tests and the laws have a common bounded support by the sum of absolute coefficients, so polynomial approximation gives this convergence.
The mass on the open set of positive singular values in the limit is at most the lower limit of those masses.
This proves the comparison including for an empty product, which gives identical evaluations.

The same comparison holds on every finite power by taking repeated coordinates, with arbitrary mixing of the marks.
It gives exactly the upper bounds in C2835 (3) at zero error, with \(G\) the locally indicable model.
The two remaining hypotheses there are the word and subgroup conditions in the statement.
This gives the claimed ranks and logarithmic bounds.

## Current assessment

[Selected decision](#decision-reviewed-graph-erasures)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:53 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic comparison at finite length, rank dominance of unitary images for the stated covers, the coordinatewise product comparison and local application. |
| argument | [Argument](#argument) | Keeping the image as a coefficient through each cyclic erasure, subgroup and limit arguments, and effective comparison on powers. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | The cyclic comparison (2) and (3), with the independent coefficient algebra. |
| dependency | [C2835](Yin_C_A2835_v1.md#decision-reviewed-one-sided-effective-test) | Finite rank rule for locally indicable models and estimates at zero error. |
| support | [C2837](Yin_C_A2837_v1.md#decision-reviewed-substitution-at-depth) | Earlier finite models of the permutation action, for comparison. |

### Decision reviewed-graph-erasures

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:59 |
| status | proved |
| reason | R2827 verifies all comparisons and the marked limits. I also checked the cited graph proof in Hat02 for the source question in that review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Logarithmic comparison at finite length, rank dominance of unitary images for the stated covers, the coordinatewise product comparison and local application. |
| argument | [Argument](#argument) | Keeping the image as a coefficient through each cyclic erasure, subgroup and limit arguments, and effective comparison on powers. |
| dependency | [C1905](Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | The cyclic comparison (2) and (3), with the independent coefficient algebra. |
| dependency | [C2835](Yin_C_A2835_v1.md#decision-reviewed-one-sided-effective-test) | Finite rank rule for locally indicable models and estimates at zero error. |
| support | [C2837](Yin_C_A2837_v1.md#decision-reviewed-substitution-at-depth) | Earlier finite models of the permutation action, for comparison. |
| support | [Hat02, Theorem 1A.4](../audits/literature/Hat02/readme.md#subgroups-of-free-groups) | Attribution for the free subgroup argument, also given locally. |
| review | [R2827](../audits/reviews/Yin_R_A2827_v1.md#finding) | Independent review of the statement and proof, taking C1905 and C2835 as inputs. |

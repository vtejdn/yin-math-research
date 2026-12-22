---
author: Yin
---

# Combining centralizers and finite quotient tests at an edge

We can impose any finite quotient condition in addition to the centralizer test in [C1293](Yin_C_A1293_v1.md#statement).
In particular, for compatible vertex embeddings into a group with integral ranks and determinant class we may use arbitrary edge images of finite index in that ambient group.
A regular permutation representation introduces a denominator into the dimension calculation.
Right translations on the finite quotient and a restriction on the Fourier supports of the matrix entries remove that denominator.

I developed this argument on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It works already for the rational division closure.
We use the [free linear combination in C1292](Yin_C_A1292_v1.md#rank-with-free-group-coefficients) and enlarge the list until every allowed change has the same image bound.
The change of inputs is chosen **before** descending the rank from the amplification.

## Statement

Let \(G\) be the fundamental group of a connected graph of discrete groups with injective edge maps.
Allow loops and infinite graphs.
Use the [compatible embeddings in C1293 (1)](Yin_C_A1293_v1.md#compatible-embeddings) of the vertices into \(P\), with transporters \(p_e\in P\) identifying the two embeddings of each edge by conjugation.
Take a conjugation-stable subfield \(k\subseteq\mathbb C\).
For a group \(J\), the division property over \(k\) means that all finite matrices over \(kJ\) have integral ranks in the left regular representation, equivalently that the division closure in the affiliated algebra is a division ring.
Determinant class over \(k\) means that all such matrices have finite \(\mathcal P\), the integral of the logarithm on the positive singular values omitting the kernel, using the sum of the group traces on matrix diagonals.

At each incidence image \(A\le P\), assume there are a subgroup \(S\le P\) centralizing \(A\) and a homomorphism \(\theta:P\to Q\) to a finite group such that
\[
             A=\{g\in P:|\{s g s^{-1}:s\in S\}|<\infty\}
                           \cap\theta^{-1}(\theta(A)).                \tag{1}
\]
They can depend on the incidence.
This allows \(Q\) trivial, and for finite-index \(A\) one may instead take \(S\) trivial and use the coset action.

If \(P\) has the division property over \(k\), so does \(G\).
If \(P\) also has determinant class over \(k\), so does \(G\).
For \(k=\mathbb Q,\mathbb C\) with the same division property on \(P\) over \(k\), the [uniform comparison of C1293 (4)](Yin_C_A1293_v1.md#uniform-comparison) holds under (1) with a prescribed bound on the sizes of the finite groups for the incidences in use.
In particular it still uses just the vertex labels, transporters and a bounded number of labels in the respective \(S\)'s.
Both the number of edge traversals in the fixed expressions and the quotient bound are parameters of that uniform assertion.

## Argument

### Placement and finite representation

Use the [two individual algebras and path equations of C1293](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) for a fixed finite system of based loops.
They give a stack \(Z\) over \(G\), with vertex and crossing rows and \(n\) inputs.
Their Grams are free over the base \(\mathcal B\) of incidence blocks and private scalar blocks by [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs).
In a second realization the rows are \(X_1,X_2\) over \(kP\) using vertex embeddings and transporters, with the same base.
Let \(e\) project onto all incidence inputs, so \(X_2 e=X_2\).
Use one finite quotient for the incidences in use by taking the image of the product of their homomorphisms.
Condition (1) persists, since the finite-quotient test can only become stronger and keeps \(A\).
We write \(\theta:P\to Q\) for this common surjection and \(q=|Q|\).

Twist the second realization entrywise by
\[
           \Phi(g)=\lambda_Q(\theta(g))\otimes g
                     \quad\text{in }M_q(\mathcal N(P)).
\]
Use the normalized trace on this new matrix factor.
This embedding is normal and trace preserving.
Indeed on the basis \((a,h)\in Q\times P\) the permutation \((a,h)\mapsto(\theta(h)a,h)\) conjugates ordinary copies of the regular representation to the twist.
Write \(L_i=\Phi(X_i)\), still denoting the repeated incidence projection by \(e\).

For each incidence take operators supported on its own block, with the same operator
\[
              \Phi(s)(D_f\otimes I),\qquad s\in S,\quad
                       f:Q\to\{0,1\}
\]
on each diagonal position there, and zero off that diagonal.
Here \(D_f\) is diagonal and \(f\) is constant on the right cosets \(\theta(A)a\), that is, invariant under left multiplication by \(\theta(A)\).
Include \(e\) and zero as well, forming a family \(\mathcal U\).
Every member is a contraction and commutes with the twisted base.
It is an adjoint-closed multiplicative family since \(\theta(s)\) centralizes \(\theta(A)\) and thus preserves this partition under left translation.
It is invariant as a family under simultaneous right translations of the new index \(Q\).
Such translations preserve \(L_i\) as intertwiners when applied to both input and output copies.

### Enlarging the list

For a finite list \(u_1,\ldots,u_l\) from \(\mathcal U\) use the matrix with free group coefficients
\[
           F=\sum_j u_j\otimes g_j,\qquad
           Y_F=\binom{L_1\otimes I}{(L_2\otimes I)F},
\]
where the \(g_j\) are different free generators of \(\mathbb F_\infty\).
In the amplified algebra over \(\mathcal N(P)\), before the free factor, write \(d\) for subspace dimension with the normalized trace on \(Q\), and take closed spans throughout.

By [C1292 (6)](Yin_C_A1292_v1.md#rank-with-free-group-coefficients),
\[
         \alpha=\nu(Y_F)
               =\max_{W'\subseteq\ker L_1}
                        \left(d(W')-d\left(\sum_j L_2 u_j W'\right)\right)
                                                                         \tag{2}
\]
over projections in the first algebra of this tensor product.
Write \(W\) for the smallest maximizer, \(V=\sum_j L_2 u_j W\).
The projection onto \(W\), amplified by the free factor, is the join of all free group conjugates of the kernel projection of \(Y_F\), as in [C1292](Yin_C_A1292_v1.md#checking-the-two-dimensions).
By [C513](Yin_C_A0513_v1.md#statement) the division property holds on \(P\times\mathbb F_\infty\), and determinant class holds there if assumed on \(P\).
Indeed the quotient by \(P\) is free and hence locally indicable.
Write \(D\) for this division ring.
Kernel projections and finite joins here have entries over \(D\) by [the column basis calculation of C1292](Yin_C_A1292_v1.md#checking-the-two-dimensions).
In particular \(\alpha\) and \(d(W)\) belong to \(q^{-1}\mathbb Z\).
For \(W\), the finite joins actually attain the full join because the dimensions lie in this lattice and increase to the full dimension by normality and faithfulness.

Starting with the empty list, if some \(u\in\mathcal U\) has \(L_2 u W\not\subseteq V\), append it.
The maximum in (2) cannot increase, and the old smallest maximizer now gives a strictly smaller value.
If the maximum has not dropped, the new smallest maximizer is an old maximizer strictly containing \(W\).
Thus the pair \((q\alpha,q d(W))\) progresses by decreasing its first entry or increasing its second with unchanged first entry.
When \(\alpha=0\) the smallest maximizer is zero, so this stops after at most \(nq(nq+1)/2\) additions with
\[
                           L_2 u W\subseteq V\quad(u\in\mathcal U).  \tag{3}
\]

By (3) the same \(W\) is the smallest maximizer when the sum inside (2) uses the entire family.
Indeed \(W\) still gives \(\alpha\), and every new maximizer was an old one.
This last problem is invariant under the right translations of \(Q\), hence so is \(W\).
On the input space \(\mathcal H\) put
\[
                     U=(1-e)\mathcal H+\sum_{u\in\mathcal U} u W .
\]
Then \(W\subseteq U\), \(L_2 U=V\), and \(U\) is invariant under right translations on \(Q\).
Its projection \(p\) commutes with every member of \(\mathcal U\), by adjoint and product closure.
After amplification by the free factor it has entries in \(D\), again by finite joins and the discrete dimension bound.

### Recovering a projection on the initial size

For a matrix with the \(Q\)-index, impose the condition that each entry between indices \(a,b\) have Fourier support in
\[
                            \theta^{-1}(a b^{-1}).                    \tag{4}
\]
On \(P\times\mathbb F_\infty\) use the same test ignoring the free coordinate.
This condition is closed under the matrix operations, adjoints, and weak operator limits of bounded operators.
Indeed a coefficient \(h\) occurring between \(a,b\) must have \(\theta(h)b=a\).
The associated operators on basis vectors \((b,y)\) preserve the partition according to \(\theta(y)^{-1}b\), since \(\theta(h y)^{-1}a=\theta(y)^{-1}b\).
Conversely preserving this partition forces (4) by applying to \(y=1\).
Thus the square matrices with (4) form a von Neumann algebra, with rectangular matrices in the corresponding corners.
All \(L_i,u,F\) have (4), and so do the kernel projection and the indicated joins defining \(W\) and \(p\), since conjugating by a free generator preserves the partition.
The amplified \(p\) is constant on the free factor, so (4) holds in the original \(P\) coordinates as well.

It follows that \(p=\Phi(p_0)\) for a projection \(p_0\) over \(\mathcal N(P)\), whose entries on amplification by the free factor belong to \(D\).
In each ordinary entry of \(p\), sum the entries of column \(b=1\) in the \(Q\)-index to get the corresponding entry of \(p_0\).
Condition (4) makes the Fourier supports disjoint.
Right translation invariance says that the \((a,b)\) entry equals the \((a b^{-1},1)\) entry.
These are exactly the entries of \(\Phi(p_0)\), and \(\Phi\) is injective.
The formula uses only a finite sum of entries over \(D\).

Moreover \(p_0\) belongs to the base of the second realization before twisting.
Indeed on the private inputs it is the identity with no cross terms.
It separates the incidence blocks by the individual identity projections in \(\mathcal U\).
Within each such block every entry commutes with all \(s\in S\), since \(p\) commutes with their twists there.
Its square-summable Fourier coefficients therefore vanish on infinite conjugacy orbits.
Also the twisted entry commutes with every indicated \(D_f\), so its column at the identity of \(Q\) is supported on \(\theta(A)\) in the \(Q\)-index.
Together with (4) this excludes all group labels outside \(\theta^{-1}(\theta(A))\).
Condition (1) now puts the entry in \(\mathcal N(A)\).

### Equality and integrality

Since \(L_1 W=0\) and \(L_2 U=V\),
\[
 \begin{split}
         \nu(Y_F)&=d(W)-d(V)\\
               &\le d(U)-\operatorname{rk}(L_1p)-\operatorname{rk}(L_2p)\\
               &=\operatorname{Tr}(p_0)-\operatorname{rk}(X_1 p_0)
                                              -\operatorname{rk}(X_2 p_0)\\
               &\le \nu_G(Z).                                        \tag{5}
 \end{split}
\]

Here \(\operatorname{Tr}\) on \(p_0\) is the original sum of the group traces.
For the last inequality, take the base projection corresponding to \(p_0\) in the graph group.
The two ranks are determined by its compressions of the two individual Grams, so they agree in the two realizations.
Within this projection the intersection of the two kernels has dimension at least the preceding difference and lies in the kernel of \(Z\).

Conversely [C1292 (1)](Yin_C_A1292_v1.md#two-realizations) gives \(\nu_G(Z)\le\nu(Y_F)\), since the list commutes with the base and is supported on \(e\).
Thus equality holds throughout.
In particular the number is integral, because the third line of (5) uses the **original** trace and matrices over \(D\) on adjoining the free factor.
This step would not follow from the \(q^{-1}\mathbb Z\) bound alone.

By [C1292 (2)](Yin_C_A1292_v1.md#two-realizations) we obtain
\[
           \mathcal P_G(Z)\ge q^{-1}\mathcal P_{P\times\mathbb F_\infty}(Y_F)
                             -\tfrac12 n_0\log(1+l^2),                \tag{6}
\]
where the displayed group logarithm on the right now sums **all** the diagonal traces, \(n_0\) counts the original incidence inputs and \(\|F\|\le l\).
The entries of \(Y_F\) lie over \(k[P\times\mathbb F_\infty]\), since the finite representation matrices are permutations and the masks have entries zero or one.
This proves the determinant class assertion for the stack when assumed on \(P\).
The [unit triangular elimination of C1293](Yin_C_A1293_v1.md#the-two-row-matrices) gives the same nullity and finiteness for the padded input and hence the claimed rank and determinant properties.
The equivalence defining the division property is the same as in C1293, via [C1191 (7)](Yin_C_A1191_v1.md#testing-scalar-expressions).

### Uniformity at bounded quotient size

For a fixed loop system, the number of used incidences is bounded, so the common quotient size is at most the product of the bounds there.
The number of entries, the permutations, the zero-one masks and the possible word descriptions in (6) are therefore covered by a computable finite list.
Here group elements of \(P\) are labels as in C1293, including at most one element of an incidence subgroup \(S\) per selected \(u_j\).
Products of incidence changes at one block still have the single displayed form because their masks are transported along the same coset partition.
The factors use the parameters polynomially without conjugation by using the original rows.
The [elimination bound of C1293 (6)](Yin_C_A1293_v1.md#the-two-row-matrices) has unchanged dependence on the original sizes and coefficient norms.
For the right side of (6) use [C1271 (1)](Yin_C_A1271_v1.md#statement) for each finite description, just as in [C1293](Yin_C_A1293_v1.md#returning-to-the-original-group-of-coefficients).
Every retained test subgroup of finite abelianization projects trivially to the free group, so its evaluated matrix belongs to \(P\) after deleting the free letters.
This gives the stated uniform comparison, with the factor \(1/q\) bounded above by one when estimating a nonnegative loss.

The finite masks are essential to this proof of (1) with an extra quotient.
No bound independent of \(q\) on the length or size of the tests has been established here.

## Current assessment

[Selected decision](#decision-reviewed-finite-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:24 |
| status | open |
| reason | The finite representation, descent of the rank and uniform comparison await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Condition (1), division and determinant class over the indicated fields, uniformity at bounded quotient size. |
| argument | [Argument](#argument) | Regular twist, closed family, enlargement, two symmetries, original trace in (5), (6) and finite descriptions. |
| dependency | [C1293 placements](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) | The two algebras and their copies in the common ambient group. |
| dependency | [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Freeness over the incidence blocks by the reduced path calculation. |
| dependency | [C1293 elimination](Yin_C_A1293_v1.md#the-two-row-matrices) | Path stack, unit triangular elimination and estimates (5)–(6) there for the changes of coordinates. |
| dependency | [C1292](Yin_C_A1292_v1.md#two-realizations) | Inequalities (1)–(2) for the kernel and logarithm. |
| dependency | [C1292 rank](Yin_C_A1292_v1.md#rank-with-free-group-coefficients) | Equation (6) and the smallest maximizer. |
| dependency | [C1292 subspaces](Yin_C_A1292_v1.md#checking-the-two-dimensions) | Joins of conjugates and the division ring description of kernel projections. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division and determinant class for the direct product with a free group. |
| dependency | [C1191](Yin_C_A1191_v1.md#testing-scalar-expressions) | Regular ranks in (7) for division from integral ranks. |
| dependency | [C1271](Yin_C_A1271_v1.md#statement) | Polynomial loss tests (1) on the direct product, reduced to its first factor. |
| dependency | [C1293 comparison](Yin_C_A1293_v1.md#uniform-comparison) | Precise coefficient and word bounds of (4), with its final reduction used after (6) here. |

### Decision reviewed-finite-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-22T21:28 |
| status | proved |
| reason | The finite quotient and right translations recover the base projection over the original group. Its rank and both compressed ranks in (5) use the unamplified trace. This gives integrality and the asserted determinant transfer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Condition (1), division and determinant class over the indicated fields, uniformity at bounded quotient size. |
| argument | [Argument](#argument) | Regular twist, closed family, enlargement, two symmetries, original trace in (5), (6) and finite descriptions. |
| dependency | [C1293 placements](Yin_C_A1293_v1.md#two-copies-of-each-incidence-algebra) | The two algebras and their copies in the common ambient group. |
| dependency | [C1287](Yin_C_A1287_v1.md#algebras-on-the-inputs) | Freeness over the incidence blocks by the reduced path calculation. |
| dependency | [C1293 elimination](Yin_C_A1293_v1.md#the-two-row-matrices) | Path stack, unit triangular elimination and estimates (5)–(6) there for the changes of coordinates. |
| dependency | [C1292](Yin_C_A1292_v1.md#two-realizations) | Inequalities (1)–(2) for the kernel and logarithm. |
| dependency | [C1292 rank](Yin_C_A1292_v1.md#rank-with-free-group-coefficients) | Equation (6) and the smallest maximizer. |
| dependency | [C1292 subspaces](Yin_C_A1292_v1.md#checking-the-two-dimensions) | Joins of conjugates and the division ring description of kernel projections. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division and determinant class for the direct product with a free group. |
| dependency | [C1191](Yin_C_A1191_v1.md#testing-scalar-expressions) | Regular ranks in (7) for division from integral ranks. |
| dependency | [C1271](Yin_C_A1271_v1.md#statement) | Polynomial loss tests (1) on the direct product, reduced to its first factor. |
| dependency | [C1293 comparison](Yin_C_A1293_v1.md#uniform-comparison) | Precise coefficient and word bounds of (4), with its final reduction used after (6) here. |
| review | [R1267](../audits/reviews/Yin_R_A1267_v1.md#finding) | Independent review of both symmetries, the rank and logarithm comparison, and the bounded-quotient uniformity with its division hypothesis. |

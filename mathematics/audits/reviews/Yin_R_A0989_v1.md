---
author: Yin
---

# Independent review of integral recovery of complex ranks on one fixed enlargement

## Finding

At 2026-12-20T21:03 UTC I completed an initial independent review for Yin of the [statement](../../claims/Yin_C_A1030_v1.md#statement) and [argument](../../claims/Yin_C_A1030_v1.md#argument) of [C1030 v1 as registered at 2026-12-20T20:59 UTC](../../claims/Yin_C_A1030_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the applicable rules and human scope, the relevant Task contracts and the named mathematical inputs.
I checked the claim and its direct inputs before comparing findings on those inputs.
I received no development dialogue, author defense or prior review of this claim.

**Mathematical conclusion.**
The argument establishes (1)–(4) with the stated \(s,d\), one auxiliary group for all the matrices on a given \(G\), and the stated distinction between individual reductions and a uniform list.
I found no unresolved mathematical step.

### Fields, dimensions and the common degree

For [C1025](../../claims/Yin_C_A1025_v1.md#argument), \(H=G*\mathbb F_2\) is ICC even for trivial \(G\).
Its rank field in [C1024](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) controls ranks by uniqueness of the rank after tensoring over the center.
The [edge calculation](../../claims/Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) preserves the automorphism group on adjoining free generators, since the finite edge idempotents are permuted with their traces and ordinary minors give invariance at trivial vertices.
Complex closedness of the [polynomial sublevels](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) and descent of their degreewise vanishing spaces therefore apply over \(F(G)\) on \(G\) itself.
The field is real.
For the actual scalar recovery, the first free conjugation in C1025 gives disjoint error ranges and a projection of trace greater than \(1/2\) on which the approximant acts as the scalar.
The second gives a full sum of projections by the [free intersection formula](../literature/CK14/Yin_U001.md#ck14-u001), with zero and identity cases immediate.
Thus (5) there uses a genuine affiliated unit.
The free subgroup embeddings preserve this scalar.
For \(G\ne 1\) the free product \(G*\mathbb Z\) has field \(F(G)\) since \(F(\mathbb Z)=\mathbb Q\), and C1025 (3) puts every needed scalar in its actual rational regular closure.
For \(G=1\) ordinary minors give \(F=\mathbb Q\).
Whenever \(F=\mathbb Q\) this step requires no free factor.

The finitely generated extension \(L/F\) is finite separable over \(F(t)\).
The simultaneous evaluation matrix for a power basis is invertible at the \(d\) distinct conjugates of the primitive element.
Applying it separately to every input and output coordinate gives the block decomposition even for a rectangular matrix.
Each embedding extends over the algebraic closure of \(F(t)\) inside \(\mathbb C\), then over a transcendence basis and its algebraic closure.
It fixes \(F\), so C1025 (1) applies to each group-ring block without any compatibility with adjoints.
Summed traces give \(dr\), and the common denominator is nonzero at \(t\).

A proper rank sublevel over \(F\) excludes \(t\) by algebraic independence.
For any polynomial matrix here, the points of rank below the supremum are covered by the sublevels at rational thresholds strictly below that supremum.
Each is contained in the zero set of a nonzero polynomial.
The exceptional base points where one chosen nonzero coefficient vanishes have measure zero by induction, and all other last-coordinate fibers have finitely many roots.
Thus the supremum is attained almost everywhere, including when there was no prescribed generic point.
This also covers constant rank and zero rank, with \(s=0\) requiring no integration.
After Fourier transformation the contractions \((I+nD^*D)^{-1}\) decrease to the kernel projection globally and fiberwise.
For fixed \(n\), polynomial approximation of the resolvent on the bounded Gram spectrum gives the integrated trace identity.
Normality and bounded convergence then give it for the kernel, with bound the input width.
This use of C453 works for every finite torus and requires no countability of \(G\).
Right cosets preserve the trace and affiliated inverses at each inclusion.

For C837 the equations \(y=X^*w\), \(X^*(Xy-v)=0\) specify the unique \(X^\dagger v\) on affiliated columns, allowing nonunique \(w\).
The induction uses ring operations and adjoints, so it works over the rational group ring and, for the original complex expression, uses only scalars in the stipulated conjugation-stable \(L\).
For equations \(Sz=0\) with output \(Cz\), the kernel of the output on that domain is the kernel of the stack.
The output rank is consequently \(r\binom{S}{C}-r(S)\).
Both systems for the complex expression use the same \(L/F(t)\) even if some coefficients are absent in one.
The subsequent rational graph calculation on \(J_s\) introduces no further field degree.
Thus both terms carry exactly the same multiplier \(d\), and \(d\nu\) follows by subtracting \(dr\) from \(d\) times the original input width.

### Reverse inclusion and integral matrices

Only finitely many coordinates occur in a matrix over \(J_\infty\).
A Laurent monomial clearing negative powers is a unit on the torus.
The preceding supremum argument over \(\mathbb C\) gives a specialization on \(G*\mathbb Z\) of identical rank.
In [C1026](../../claims/Yin_C_A1026_v1.md#greatestness-and-the-additive-groups) with complex coefficients, the incidence maximum uses ranks on the vertices, with edge traces from those same vertices and integral shifts from the pivots.
The full auxiliary leaf contributes its width.
The cyclic vertex contributes only integers by the Laurent minor test, and the identity already supplies one on \(G\).
Hence (3) there gives membership in \(\Lambda_{\mathbb C}(G)\), also for trivial \(G\).
With the free factor omitted the specialization already lies on \(G\).
This gives the reverse inclusion before taking rational spans, while (1) gives the forward inclusion after division in the span.

For a rational matrix of width \(m\), clear denominators to get \(W\) with unchanged kernel.
Its rank is \(m-\nu(W^*W)\).
The integer terms use zero blocks, and block sums on each side collect the signed multiplicities, with an identity of nullity zero available for either empty side.
This verifies (3) on \(J_s\) itself.

### The fixed group and the oracle

I checked [Kassabov and Riley, arXiv v2, p. 1](../../literature/pdf/KR12b--arxiv-v2.pdf#page=1) directly.
Replacing \(a\) by \(b\) and inverting both acting generators converts their presentation of \(\Gamma\) to the displayed one.
The order relation belongs only to their \(\Gamma_m\).
The commutation induction in C845 uses no such relation.
In the conjugated commutation relation the two middle factors commute with one another and with both ends, even at distance one where they coincide.
Cancellation proves the next distance.
In the proposed representation the shifts act by translations by \(x^j\), independent over \(\mathbb Z\) since localization of the Laurent domain is injective.
Moreover \(sNs^{-1}\subseteq N\) and \(tNt^{-1}=N\), so the increasing union is abelian and stable under both acting generators and their inverses.
The exponent map identifies the quotient with \(\mathbb Z^2\).
A kernel element of the representation thus belongs to one conjugate of \(N\), where injectivity is already proved.
This verifies metabelianity, torsion-freeness and the word test by clearing denominators.

One enumeration of the shifts embeds the countably generated direct sum and all its finite initial parts simultaneously.
Every finite subgroup projects trivially to the torsion-free direct factor and fixes a vertex of the free product tree without inversions, so its order already occurs in \(G\).
Inclusion gives the converse even for unbounded orders.
The product presentations add only finitely many cross commutations for finite generating lists.
Normal forms with the word oracle for \(G\) and the two direct projections decide the enlarged word problem, and inclusion reduces in the opposite direction.

Write \(a_i=\nu(Y_i)\), \(S=a_1+a_2=\nu(Y)\).
The block Gram is positive semidefinite and integral.
Taking \(c\) above the square of the sum of absolute word coefficients makes \(I-Y_i^*Y_i/c\) a positive contraction.
The powers converge to the kernel projection and their traces \(U_i(n)\) decrease to \(a_i\), with each rational trace computable from \(X\) by testing identity words.
From a rational name \(q_n\) within \(2^{-n}\) of \(S\) one has
\[
 q_n-2^{-n}-U_{3-i}(n)\le a_i\le U_i(n).
\]
The interval widths tend to zero, so a search meets any requested precision even without a rate for the powers.
This computes \((a_1-a_2)/d\) for the fixed witness.
With a uniform procedure the enumeration of pairs and positive integers in C502 works on \(J_*\) alone.
It can use Gram matrices throughout, may include extraneous values and need not select a witness from complex input data.

### Source coverage and limits

I used [R984](Yin_R_A0984_v1.md#finding), [R985](Yin_R_A0985_v1.md#finding), [R983](Yin_R_A0983_v1.md#finding) and [R791](Yin_R_A0791_v1.md#finding) at the unchanged field, free product, factor and graph interfaces above.
The [relative inverse conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) agree with the two graph constructions.
I found no unresolved source issue at these uses.
I accepted recorded external inputs at their checked scope without re-auditing their full proofs.
The group properties were checked from the local argument.
The result addresses numerical ranks under changes of coefficients.
It gives no division by \(d\) in the additive group, no equality of spans for the larger \(J_*\) in place of \(J_\infty\), and no decision on the Atiyah, deletion or logarithmic questions.
I make no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1030_v1.md#statement) | All group and coefficient scopes of (1)–(4), prescribed degree, regular presentations, group properties and both computability quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1030_v1.md#argument) | Whole proof including both directions of (2), graph systems, Fourier integration, integral witnesses, simultaneous embedding and the oracle argument. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#statement) | Field, automorphisms, polynomial sublevels, actual rational closure in the free product and finite subgroup orders. |
| [Finding](#finding) | [C1026](../../claims/Yin_C_A1026_v1.md#free-products) | Equation (3) over the complex numbers and the cyclic vertex. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#an-arbitrary-rectangular-pencil) | Fiber kernel traces via bounded Gram resolvents, applied to finitely many commuting variables. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverse graphs and dimension subtraction for the output on the two ground rings. |
| [Finding](#finding) | [C502](../../claims/Yin_C_A0502_v1.md#listing-the-values) | Enumeration with uniform computability, restricted here to one enlargement. |
| [Finding](#finding) | [C845](../../claims/Yin_C_A0845_v1.md#the-two-finitely-presented-factors) | Commutation induction independent of the order of the lamp. |
| [Finding](#finding) | [KR12b](../literature/KR12b/readme.md#unaudited-discovery-overview) | Original presentation and conjugation convention verified on page 1 of the cited preprint. |

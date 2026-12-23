---
author: Yin
---
# Uniqueness, maximality and stable flatness under strong Hughes freeness

## Finding

At 2026-12-23T19:47 UTC I found the full [C1467 proposal](../../claims/Yin_C_A1467_v1.md#decision-initial) correct, including its subgroup and application statements.
I reviewed the submission dated 2026-12-23T19:45 UTC in an isolated agent context.
I took no part in its development and received no proposer discussion, defenses or prior findings on it.
I read the statement and argument, then checked the invoked mathematical inputs and source passages.
I used proved prerequisites at the interfaces below without repeating their full proof audits.
This finding concerns the claim and makes no Task completion assessment.

### Cyclic quotients and comparison

The class is hereditary by applying the generating rules to all subgroups at once.
Restricting a quotient map to a subgroup gives its intersection with the original kernel as kernel and a subgroup of the original quotient as image.
Intersecting with the stages of a directed union gives a directed union for the subgroup.
The finite-abelianization test is inherited because it tests subgroups inside the given group.
In the induction on this class there is no need to infer anything new about a finitely generated group with finite abelianization from its own inclusion in the test.

For each finitely generated \(H\) with infinite abelianization take the same cyclic quotient and homogeneous lift \(u\) for both embeddings.
Conjugation by \(u\) normalizes \(D_N\) and preserves its matrix rank.
Independence gives the skew Laurent embedding, and its Ore field contains \(R_H\) and is generated inside \(D_H\), so equals \(D_H\).
In particular the integer rank on \(R_N\) is compatible with the automorphism and has division envelope \(D_N\).
This checks [JZLA20, Proposition 3.9(2)–(3), pp. 16–17](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=16) for each pair, as in the proof of Lemma 3.10.
The pairwise argument works without local indicability of the whole group.

For each matrix the truncated ranks of a convex combination are the same combination of the two truncated ranks, including their common normalization by the truncation length.
Thus the limits give the cyclic hypothesis of C814 for every parameter.
On the finite-abelianization test groups the ranks agree by induction and are integral.
C814 with identical lower and upper ranks makes the affine function integer-valued throughout the interval, forcing equality at its endpoints.
The common border formula detects each successful inversion recursively and detects zero differences by rank zero.
This yields a well-defined isomorphism in both directions, unique by division generation.
For maximality one uses C814 separately with a dominating rank, whose restrictions agree by induction.
The exceptional groups in C1431 are exactly the test groups, since a finitely generated abelian group maps onto \(\mathbb Z\) precisely when infinite.
Thus its formula (2) kills every positive degree, and the outer actions propagate the tensor identity to all inverses.

### Other induction steps

The embedded amenable crossed product is a domain.
Its right Ore fractions identify every generated division overring and embed in the full-matrix realization of an upper rank because each nonzero denominator has rank one.
Elimination there on the embedded division ring gives equality of ranks.
If \(c=ax=by\ne0\), then \(a^{-1}=xc^{-1}\) and \(b^{-1}=yc^{-1}\), giving the asserted directed union of free left modules.
In a directed union every finite collection of matrices and division expressions occurs at a common stage.
The bar inclusions are injective even for noncentral \(E\) by flatness on both sides over \(E\), so every positive cycle bounds at a stage.

In the extension step \(D_N*(G/N)\) embeds by the test at \(N\lhd G\).
For a quotient subgroup its division closure contains \(D_N\) and the preimage representatives, which generate precisely the preimage division ring.
Lifting a nested normal pair therefore supplies the quotient test.
The kernel isomorphism intertwines conjugations on generators and hence on inverses, and fixes the twisting factors in \(R_N\).
This gives a common crossed product for quotient uniqueness.
For the upper rank, equality on \(R_N\) preserves the full denominators and faithfulness preserves all zero relations there.
Subtracting identical denominator sizes from the two border ranks on \(R\) gives domination on the common crossed product.
This uses only the indicated normal pairs in the argument of C1466.

The lifts of representatives of \(Ng\) form left bases of \(R\) over \(R_N\) and of \(B\) over \(D_N\), identifying \(D_N\otimes_{R_N} R\) with \(B\) by multiplication.
The induced resolution stays exact by left freeness of \(R\).
After tensoring with \(B\), left \(D_N\)-freeness decomposes the computation into copies of the kernel computation, including multiplication in degree zero.
The augmented resolution after base change to \(B\) splits successively starting at the free right module \(B\).
Thus free right \(B\)-modules are acyclic over \(R\) against the left module \(D\), with the same ordinary tensors as over \(B\).
Dimension shifting along a free right \(B\)-resolution of \(D\) justifies the final comparison in every degree.

### Applications and sources

Projection onto series on a subgroup commutes with its right action and the inverses in its division ring.
Evaluation at the identity then separates the right cosets, including after restriction.
In the affiliated case the subgroup inclusion reflects inverses by right coset decomposition.
For \(q=(1+\sum_i d_i d_i^*)^{-1/2}\) one has \((qd_i)(qd_i)^*\le1\), and \(q\) is an affiliated unit.
The bounded translates have orthogonal Fourier supports on \(Ng_i\).
All adjoints here are taken in the subgroup affiliated algebra, so conjugation stability of \(k\) is unnecessary.

I found the source identifications adequate.
I checked Linnell's arXiv v2, Theorem 2.6 on p. 4, [closure equality on p. 6](../../literature/pdf/Lin06--arxiv-v2.pdf#page=6), and the definition and Problem 4.7 on p. 10.
In a division ring elimination gives containment of rational closure in division closure, and the common bordered presentations give the reverse containment.
The uniqueness result covers generated division rings on the stated class, leaving existence and the case with zero divisors open here.
I checked JZLA20 v4, pp. 11–12 and 16–19, for the truncation convention, the cited proposition and its use in Lemma 3.10.
I accepted the external results at statement and applicability depth without auditing their underlying proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1467_v1.md#statement) | All three assertions under (1), subgroup inheritance, order independence and conditional affiliated uniqueness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1467_v1.md#argument) | Full induction, convex comparison, passage through the kernel division ring, self-Tor and both applications. |
| [Finding](#finding) | [C1466](../../claims/Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) | Class, rank realization and comparison through an extension, restriction and independent series translates. |
| [Finding](#finding) | [C1464](../../claims/Yin_C_A1464_v1.md#decision-reviewed-division-at-cuts) | Series division rings under the stated order and cut assumptions. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Integrality, comparison, cyclic formula (3), faithful full-matrix realizations and common borders. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#hughes-free) | Cyclic fraction field and natural extension for each individual quotient. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Exceptional subgroups in (2), multiplication and the affiliated cutoff argument. |
| [Finding](#finding) | [C1430](../../claims/Yin_C_A1430_v1.md#decision-reviewed-bar-heights) | Free bar resolution and injections over division coefficients. |
| [Finding](#finding) | [C1442](../../claims/Yin_C_A1442_v1.md#decision-reviewed-relative-flatness) | Composition by splitting and dimension shifting. |
| [Finding](#finding) | [Linnell, Theorem 2.6](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Amenable crossed-product domain and right Ore fractions. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup inclusion, reflection of inverses and cyclic quotient criterion. |
| [Finding](#finding) | [Linnell, Problem 4.7](../../literature/pdf/Lin06--arxiv-v2.pdf#page=10) | Strong Hughes freeness and the scope of the division-ring special case. |

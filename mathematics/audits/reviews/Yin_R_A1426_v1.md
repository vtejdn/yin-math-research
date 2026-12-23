---
author: Yin
---
# Independent review of division ring recognition in an affiliated corner

## Finding

On 2026-12-23T20:09 UTC an agent independent of proof development reviewed for Yin the entire statement and argument of [C1470 v1 as submitted](../../claims/Yin_C_A1470_v1.md#decision-initial).
The isolated reviewer received the fixed proposal, then inspected its mathematical prerequisites at the invoked scope under the applicable rules.
No development discussion, author defense or earlier review of this proposal was supplied or used.
The proof establishes (1), the converse and group algebra equivalence, and all assertions of (2) under their stated hypotheses.

### The finite section

The right \(F\)-coordinates are essential because \(X\) acts on the left.
Multiplying the \(u\)-row of \(Mb\) by \(v_u\) recovers the degree \(u\) component of \(X\sum_t v_tb_t\).
The embedding in \(D\) gives cancellation, and distinct degrees give independence, so a left inverse \(L\) of \(M\) exists.
The matrix with entries \(c_t L_{t,u} c'_u\) multiplies \(C\) on the left to \(\operatorname{diag}_{t\in T}(p_t)\).
Since \(C\) is supported on that projection on the right, its rank is exactly \(|T|\tau(p)\) even when the conjugate projections differ.

The positive bound \(h b_s b_s^* h\le p\) makes the translated coefficients bounded.
The row multipliers are units on their respective output projections, so this step preserves the section rank and also the ambient rank of \(X\).
Every output of a column in \(T\) lies in the retained cosets \(ST\).
Consequently the section range projection extended by zero is dominated by the global range projection, and evaluation at the vectors \(\delta_{\dot u}\) gives the claimed trace inequality.
For each fixed nonempty support the ratio \(|ST|/|T|\) can approach one by left amenability, including equality with \(T=Q\) for finite \(Q\).
The upper bound \(\tau(p)\) now gives full rank.
The amenable domain criterion applies over the division ring \(F\), and generation identifies the abstract \(D\) with the fraction ring.
All nonzero denominators are corner units, so elimination over its image gives (1) for rectangular matrices.

### Comparison and identification

For subgroup restriction, adjoining \(1-p\) reduces inverse reflection to that in the full affiliated algebras.
For arbitrary right cosets the coefficients of a relation after absorbing the \(a_q\) belong to the subgroup algebra of affiliated operators.
The common bounded cutoff separates their Fourier supports, and multiplication back by \(v_q^{-1}\) recovers each original coefficient.
This proves the stronger converse without any involution assumption on \(F\).

For a cyclic quotient, the complementary degrees of \(v_q\) and its inverse ensure that conjugation preserves the affiliated kernel corner in both directions.
Ambient invertibility preserves its normalized ranks.
The character action fixes the modulus of \(A v_q\), so the spectral cutoffs in C1436 keep the same character and their discarded ranks tend to zero.
This gives the full rank test on the regular coefficient corner before restriction to \(F*J\).
The independence hypothesis supplies the skew Laurent fraction description on the abstract side for the same generator.
Both ranks therefore use the same truncation matrices in C814 (3).
Their convex combinations satisfy the cyclic formula by linearity and agree with integral division ranks on the finite-abelianization test subgroups by induction.
Applying C814 with the two inputs equal makes each matrix rank an integer-valued affine function on an interval, hence constant.

Finite support suffices for directed unions.
In an extension, the identification on \(J\) respects conjugation by each representative on the generators and hence on all division expressions.
The factors of the new twisting already belong to \(F*J\).
The larger crossed product embeds analytically by coset independence over the affiliated preimage of \(J\).
For \(J\le H\le Q\), the ring \(D_J*(H/J)\) contains \(F*H\) and lies in \(D_H\) since \(D_H\) contains \(D_J\) and the chosen lifts.
This lifts every normal pair test and permits the second induction with the larger base group.

The common bordered presentations detect invertibility and equality because a full square matrix in the affiliated corner has an affiliated inverse and its rank is faithful.
Integral normalized matrix ranks alone thus force every nonzero scalar in the actual division closure to be a unit.
With (1), the same test identifies it over \(R\) with \(D\), so C1467 gives stable flatness.
Taking \(F=k\), \(v_q=q\), \(p=1\) and \(N=1\) gives both directions for every indicated subfield.

### Finite denominator and sources

Only the cyclic integrality step of C1436 needed local indicability in obtaining the corner division rings there.
Here each stabilizer belongs to the class by heredity and (1) supplies that division ring under the orbit hypothesis.
The matrix units and their inverse coordinate maps preserve rank by factorization in both directions.
Adjoint closure follows from the generating crossed product and its corner division closures.
Regularity and the corner inverse formula then give equality with \(R_G\), and give \(D_G=R_G\) when \(D_N=R_N\).
Each selected minimal projection in \(R_N\) has trace in \(d_k(N)^{-1}\mathbb Z\), so elimination in each block bounds the denominator from above and restriction to \(N\) forces equality.
Taking full matrices of a free resolution preserves freeness and commutes with the tensor calculation by matrix multiplication.
Splitting by the finitely many central idempotents therefore transports both the multiplication isomorphism and positive self-Tor vanishing.

The cited interfaces suffice.
I checked the normal pair convention against [Linnell, arXiv v2, p. 10](../../literature/pdf/Lin06--arxiv-v2.pdf#page=10).
In this application elimination over the generated division subring identifies Linnell's rational closure with division closure.
I also checked the [amenable domain criterion](../literature/Lin06/Yin_U001.md#amenable-domain-localization), the [regular coefficient rank test](../literature/JZLA20/Yin_U001.md#natural-extensions) and the [cyclic division rank criterion](../literature/JZLA20/Yin_U001.md#hughes-free) at the recorded statement and applicability level.
I found no missing source obligation in these uses.
The review relies on the proved inputs below at their specified scope and does not reassess their entire proof chains or certify Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1470_v1.md#statement) | Both corner directions, group algebra criterion, exact denominator, conditional closure equality and stable flatness on the indicated class. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1470_v1.md#argument) | Entire proof including the change of projections, finite section trace estimate, rank comparison, extension and orbit reassembly. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Affiliated inclusions, bounded cutoff, spectral truncation, orbit matrix units, rank and closure calculations and transport of self-Tor. |
| [Finding](#finding) | [C1467](../../claims/Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) | Class and subgroup inheritance, normal pair condition, Ore localization, cyclic division ranks, convexity and stable flatness. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Common bordered presentations, cyclic truncation formula and integrality with identical lower and upper ranks. |

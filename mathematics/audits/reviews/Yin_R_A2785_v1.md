---
author: Yin
---

# Independent review of the binomial weight bounds in C2798 v1

## Finding

At 2026-12-31T19:19 UTC an isolated agent for Yin, outside proof development, checked the full statement and argument of C2798 v1.
The initial inputs were the claim, the two cited statements and the A0006 v2 contract identified below.
No prior findings, development discussion or author defenses were consulted.
I find the single-row bound and (2) under each of the three alternatives valid with the cited statements as inputs.
I checked their applicability without rechecking their proofs or auditing the background references.
The result concerns exact equations in torsion-free groups and leaves both determinant questions in the contract open.

Injectivity makes the initial projection of the polar part of \(Y\) the identity, so the affiliated left inverse in (3) recovers \(d_i W_i/c_{b_i}\) with the stated scalar.
For a difference in row \(r\), the direction after right translation is \(h=g'_i g_i^{-1}\).
It has infinite order, and \(x(1-h)^{-1}=(1-xhx^{-1})^{-1}x\) places each translated summand in the length-one class of C2333.
Its finite part applied in both directions gives equality of the scalar coefficient groups for that row.
Their least valuations determine \(c_b\) since all its prime factors are at most \(N\), and the successive ratios are at least two.

For two occupied positions, normalizing the tree from its root leaves only the second label of the extra column possibly different from the identity.
Thus the determinant and adjugate are taken over a cyclic Laurent ring or over the integers.
A nonzero determinant is invertible in the affiliated algebra, and a zero determinant gives a finite kernel vector by clearing denominators.
Writing \(Z\) for the kept square, \(P=RZS\) gives \(F_I R^{-1}P=U_I S\).
After multiplying by the determinant content, grouping the finite numerators by left cosets gives exactly the fractions allowed in C2797.
Right translation conjugates the subgroup and preserves primitivity.
Consequently (2) of C2797 applies to the finite new column after multiplication by at most two contents, each bounded by \(k!B^k\).

On a tree with singular augmented square, deleting the root row from the normalized tree columns gives a nonzero integer determinant by leaf elimination.
Its absolute value clears the right coefficients on all rows, including the root by dependence.
Undoing a right column translation multiplies the relation on the right by the inverse translation of the new column.
Attaching a tree to a determined component preserves invertibility by successive leaf pivots.
Each kept step consumes one tree component, and the first column either joins two trees or supplies a nonzero cyclic entry.
Hence a position \(2\le j\le k+1\) yields the coefficient inclusion required for (4).

For alternative 2, right multiplication by elements of \(A\) preserves each left coset of \(A\), so the minor relation acts over the same Laurent ring on each coset.
For alternative 3, the strict support inequality forces dependence among \((l+1)|S|\le q\) integer columns.
Collecting the signed minors preserves a nonzero multiplier because the elements of \(S\) are distinct, and \(|S|r!B^r\le q!B^q\) since \(r\le q-1\).
For the last nonzero multiplier \(D_j\) of content \(M\), its quotient by \(p^{v_p(M)}\) reduces to a nonzero element still supported in \(S\) in alternative 3.
The stated right nonannihilation condition therefore suffices, as does the Laurent domain on a nonzero reduced coset in alternative 2.
A row with exactly one surviving term modulo \(p\) on a left coset of a subgroup containing \(S\) indeed detects the product there.

In all three cases the least valuation on the last term is \(v_p(Md_j)-v_p(c_{b_j})\), using the scalar clearing factor for \(M\) in the graph case.
It is bounded below by \(-\max_{i<j}v_p(c_{b_i})\) from the earlier coefficients.
The last term cannot occur alone, and \(Md_j\le D(q!B^q)^2\) gives (4).

The common multiple in the counting argument follows by retaining all successive ratio numerators and dropping their integer denominators.
Comparison with the lower growth \(2^{x_j-x_1}\) excludes (5).
With \(L=\log_2 N\), a removed part spans at most \(d/(4L)\), so even a sequence starting above the minimum extends to the maximum because \(d-d/(4L)>A_0+d/4\).
After \(\lceil4L\log(2N)\rceil\) removals the diameter, if still defined, is below \(N/(2N)\).
The induction with fixed \(A_0,T\), including the diameter bound for \(l=1\), thus gives (2) and the stated order for fixed \(l,m\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2798 statement](../../claims/Yin_C_A2798_v1.md#statement) | All hypotheses, the single-row bound, all three alternatives and the growth estimate. |
| [Finding](#finding) | [C2798 argument](../../claims/Yin_C_A2798_v1.md#argument) | Full local proof including the coefficient groups, graph, minor relations, valuations and counting. |
| [Finding](#finding) | [C2797 statement](../../claims/Yin_C_A2797_v1.md#statement) | Applicability of the primitive fractions and finite intersection in (2). |
| [Finding](#finding) | [C2333 statement](../../claims/Yin_C_A2333_v1.md#statement) | Applicability of the finite group ring assertion following (3). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no completion finding. |

---
author: Yin
---

# Independent review of the minimum congruence kernel for the sign change example

## Finding

At 2026-12-21T12:41 UTC I found that the [argument of C1087 v1](../../claims/Yin_C_A1087_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1087_v1.md#statement), including simultaneous attainment for every modulus at fixed \(L\).
I inspected the working file for Yin at Git blob `c8f13bec252c048607576efa2b6836ea51a3c961` in an isolated agent context outside proof development and repair.
I received the fixed input and scope without development dialogue or prior conclusions.
I formed my initial findings from the mathematics before reading assessment reasons and supporting reviews.
This finding concerns the character test and its stated application, with no Task completion verdict.

### The width bound

In the determinant expansion the exponent-zero columns may also contain \(T\), but for each \(k\ne0\) the columns taken from \(V_{v,k}\) still lie in its fixed column space.
Thus every surviving term has exponent between the two signed sums in the proof.
The characteristic polynomial is monic, and its extreme coefficients in \(z\) are nonzero elements of the domain \(\mathbb C[T]\).
Widths therefore add under multiplication.
The factors \(TI-\omega W\) commute and their product is \(T^mI-W^m\).
Taking determinants and then using injectivity of the substitution in \(T\) gives (3) without increasing the bound by the matrix size.

The projection supplies multiplicity at least \(r\) for the eigenvalue \(z^c\).
Conjugation by \(h_i\) sends \(mv\) to \(mv+a_i\), giving the second eigenspace on the inverse translate of \(\operatorname{Ran}P\).
For \(b\ne0\) the two eigenvalues of \(W^m\) differ off the finite set \(z^b=1\).
The remainders after monic division consequently vanish identically, since each coefficient of a power of \(T\) is a Laurent polynomial in \(z\) vanishing at infinitely many points.
The width inequality gives
\[
        r|b|\le r\bigl(|mc|+|mc+b|\bigr)\le mrL .
\]
When \(b=0\) the desired bound needs no second multiplicity.
Rounding each integer bound before taking differences gives exactly the strict inequalities in (1).

### The integral map and the shifts

For a finite relation on the translates of \(v\), the finitely many relative matrices outside \(U\) each have a nonzero discrepancy away from entry \(12\) that persists under sufficiently long truncation.
For the remaining pairs one can choose a common large degree exceeding the degree of every nonzero parameter.
In that coordinate the translates on one coset agree, and the supports for distinct cosets are disjoint.
This forces the coefficient sum on each coset to vanish, giving the equivariant map (5) with no assumption that the translates in \(M\) are free.

Reduction sends \(U\) onto \(H_i\), so the unsigned coset sum is well defined.
Its difference from \(p_i\) on \(v\) is twice the indicator of \(H_i^-\).
Equivariance and generation over \(\mathbb Z\Gamma\) give integrality on all of \(M\).
Each \(w_j\) maps to zero under (5) and has \(i\)-th coordinate \(-2\mathbf 1_{\{i=j\}}\eta_i\), giving the sign in (6).
Adding \(t^i\) exchanges the two sign sets even for \(i=0\).
The augmentation is invariant and thus extends by zero on \(\Gamma\).

The permutation in (7) transports each shift block by the left action, as required for the semidirect product.
On \(H_i^+\) the exponent for \(v\) is zero and that for \(a_i\) is \(m_i\), so a full cycle gives precisely \(z^k\).
This works also for \(m_i=1\).
For a power \(d\) the total number of edge crossings over all starting positions is \(|d|\), in one direction, including for negative powers.
Each coefficient matrix after the block permutation is a partial permutation with rank equal to its number of entries equal to one.
The numerator in (9) follows, and the projection rank is \(m_i|H_i|/2\).
A fixed finite expression for \(x\) bounds the sum of absolute coefficients of \(D_i(x)\) by \((|H_i|/2)\sum_h|c_h|\).
Hence every required supremum is finite, including for the scalar characters since \(|s|\le L\).

### Simultaneous attainment and descent

The zero character belongs to the family even at \(L=0\).
An interval \([-n,n]\) of integers supplies a pair at distance \(Q\) exactly for \(Q\le 2n\), including equality.
The corresponding difference is \(Q\) times a single coordinate functional, so no combination of distinct excluded coordinates can survive.
The construction is independent of \(Q\).

For \(m_i\to\infty\), taking \(L=1\) leaves only finitely many generators for every \(Q\).
In the other direction, for each fixed family the same bounded subsequence survives in the intersection over all \(Q>2\lfloor L_v(\mathcal X)M_0\rfloor\) when the subsequence is bounded by \(M_0\).
For \(m_i=1\) throughout, the same threshold with \(M_0=1\) includes \(v\) as well.
The obstruction concerns the test alone.

I checked the construction and applicable proof of [C1084](../../claims/Yin_C_A1084_v1.md#argument) at Git blob `2b9c0c9c3eb1dc6ec2599f4b62d20c4284c2562c` against [R1041](Yin_R_A1041_v1.md#finding).
The independent signs give the stated subgroup and the finite coordinate representations detect every nonzero element.
The uniform disagreement estimate there applies to every positive sequence.
The constructed family satisfies (3)–(4) there with one fixed projection per character.
For each \(f\) one may take \(Q\) above the threshold in (5), placing its supporting subgroup inside the finite-rank \(K_Q\).
The receiving map restricts identically to that subgroup and survives folding the countable amalgam, giving (2) and the [filtration comparison](../../claims/Yin_C_A0417_v1.md#comparing-two-projection-lattices) without a determinant hypothesis.

### Sources and limits

I checked the uses of the specialization kernel, field and three-copy expression, finite-rank descent, twists, regular operations and graph recovery against the corresponding arguments and [R476](Yin_R_A0476_v1.md#finding), [R760](Yin_R_A0760_v1.md#finding), [R759](Yin_R_A0759_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R1038](Yin_R_A1038_v1.md#finding).
I reused their source checks, including Ershov and Jaikin-Zapirain, arXiv v2, Theorem 1.1, and the [regular closure definitions](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
I found no missing substantive source input for these uses or for the direct determinant and shift calculations in C1087.
I did not repeat external proof audits or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1087_v1.md#statement) | All quantifiers, simultaneous minimum (1), growth criterion, bounded subsequences and the descent and filtration conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1087_v1.md#argument) | Whole proof including (3)–(9), the rounding thresholds, uniformity for each group element and both directions of the test. |
| [Finding](#finding) | [C1084](../../claims/Yin_C_A1084_v1.md#statement) | Group hypotheses, uniform bound, character hypotheses and the implication of (5)–(7) with [R1041](Yin_R_A1041_v1.md#finding). |
| [Finding](#finding) | [C1084 construction](../../claims/Yin_C_A1084_v1.md#independent-sign-changes) | Truncation images, left actions, signs, independence, conjugation and the coordinate representations. |
| [Finding](#finding) | [R1041](Yin_R_A1041_v1.md#finding) | Independent coverage of the same sign change group, bound and descent criterion at the inspected C1084 revision. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#comparing-two-projection-lattices) | Definitions of the three closures and equality of filtrations for the inclusion in (2). |

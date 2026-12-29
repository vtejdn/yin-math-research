---
author: Yin
---

# Small spectral tails relative to a subgroup

## Finding

At 2026-12-29T17:58 UTC I independently reviewed the whole [initial proposal of C2399 v1](../../claims/Yin_C_A2399_v1.md#decision-initial) for Yin.
I worked in an isolated agent context, took no part in development and received the fixed proposal and its necessary inputs without development discussion or prior findings.
I found the argument valid for all three parts of the statement.
I checked the cited results at their interfaces, including the portions of the separation proof reused here.
This finding covers neither a fresh audit of the dependency proofs nor completion of a Task.

### Separation

Right multiplication by the normalizing contraction preserves failure of the tensor conclusion by invertibility and cannot increase the tail counts.
The lower rank replacements in C2332 preserve the sum and leave each top class unchanged.
Thus the minimality argument still excludes Laurent vectors at positive rank.
An uncancelled hypersurface pole gives \(M\ge1\) by C2330, even when the chosen maximizing translate has higher codimension.
The choice of \(A\) still gives \(\operatorname{rank}(A\cap B_i)<s\) for each omitted group, as required in C2332 (4).

For \(m=Ms\), the exceptional part of the additional term \(\epsilon_n^m P V\) has rank relative to \(\mu_n\) at most
\[
 c_I^{-1}n^{s/m-2}t_n^{s/m-1}\le c_I^{-1}/n
\]
once \(t_n\ge1\), including \(m=s\).
The complementary part has norm at most \(1/n\) and range under \(E\).
Restricting the uniformly bounded \(P Z_{\epsilon_n}\) to the right kernel of the combined exceptional part and its complement therefore gives (7) of C2332 along this sequence.
For each fixed cutoff the full moment limit is also the subsequence limit.
The open spectral intervals in (8) thus bound the mean rank of (9) by the number of retained indices times the cutoff error.
Summable errors and the rank cost of dropping cutoffs yield the exact quotient relation (10).
Transversality descends since \(A\le B_i\), and equal top quotient double cosets lift to equal original double cosets and then identical sheet representatives modulo \(A\).
Hence exact separation applies even at \(p-s=0\).
Only finitely many Fourier coordinates are needed to separate the bounded coefficient span, so recovery and C2330 removal use a common full measure set of angles.

### Coefficients and arithmetic

The common contraction for a finite presentation gives the forward implications.
Use the same transverse splitting for every multiplier and expand each projected term in a basis of its finite span in the first-factor quotient.
Each resulting right coefficient \(\xi\in U_H\) satisfies \(\xi b_\alpha=0\) for all \(\alpha\).
Multiplying by the generalized inverse on the right shows that the kernel of \(\xi\) contains each range support.
Their join suffices without a common tail sequence.
C2333 preserves integer combinations and the length bound separately on each original branch.
After absorption only left translations in \(H\) act on its commuting inverse factors, which can be conjugated together.
All representatives are words, so C2333 also transfers the equality before coset collection.
Adjoints give distinct right cosets \(Hy_j^{-1}\) and preserve positive singular counts, giving uniqueness and the factor \(4k/3\) from C2358.
The lower bound outside \(\mathcal V\) follows by testing the identity multiplier.

Integrating (4) gives \(\|\zeta_j\|_1\le(8k/3)\|T\|_1\).
The zero circle logarithm puts the absorbed inverses in \(\mathcal R_H\), so C2396 (4) needs soficity only for \(H\).
The two factors in (5) are separately closed under adjoints by conjugating the directions and taking adjoints of the defining matrices.
Length zero supplies the reverse inclusion.

### Uniformity and sources

The rank cost of regularization adds under telescoping and bounds the truncated trace error by \(R\) times that cost.
The bounded trace words admit uniform approximation one occurrence at a time in the coefficient Hilbert norm.
The resulting continuity of the truncated traces and density of their linear span with constants give weak continuity, hence closedness of both promised families by lower semicontinuity.
Positive witnesses cover these compact families even when cosets merge.
For rational data with trivial subgroup, the binomial variance bound controls both polynomial approximations with arbitrarily small certified errors.
Strict violations are thus covered by enumerable finite patterns, while C2334 enumerates the sufficient identities with extra length zero terms.
Compactness of the word bits ensures the finite cover test terminates.
This checks computability without running an implementation.

I found no missing substantive source input.
The corrected [circle calculation link](../../claims/Yin_C_A2396_v1.md#passing-from-entries-to-an-integral-inverse) identifies the required logarithmic mean in the same fixed input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2399_v1.md#statement) | Entire relative criterion, arithmetic intersection in both orders and uniform formulas including computability. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2399_v1.md#argument) | Whole proof, including subsequence separation, support joins, arithmetic and compactness. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Subgroup calculus, common contraction and spectral counts. |
| [Finding](#finding) | [C2330](../../claims/Yin_C_A2330_v1.md#decision-reviewed-critical-poles) | Critical exponent, angular limit and decrease of the pole triple. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Minimality, box estimates, quotient moments, exact separation and recovery. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Transverse reduction, integer operations, length bounds and positive word transfer. |
| [Finding](#finding) | [C2358](../../claims/Yin_C_A2358_v1.md#decision-reviewed-cyclic-cosets) | Coset uniqueness and tail estimate (2) under adjoints. |
| [Finding](#finding) | [C2396](../../claims/Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Zero circle logarithm and integer recovery (4) over the subgroup. |
| [Finding](#finding) | [C2334](../../claims/Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Markings, trace approximation, positive derivations and finite cover search. |

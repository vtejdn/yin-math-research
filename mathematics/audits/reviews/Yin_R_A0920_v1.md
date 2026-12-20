---
author: Yin
---

# Uniform tracial comparison and a uniform obstruction to intertwining

## Finding

At 2026-12-20T14:27 UTC an isolated agent for Yin independently reviewed the full [statement](../../claims/Yin_C_A0962_v1.md#statement) and [argument](../../claims/Yin_C_A0962_v1.md#argument) of [C962 at its initial decision](../../claims/Yin_C_A0962_v1.md#decision-initial) dated 2026-12-20T14:24 UTC.
The reviewer took no part in proof development and received the fixed claim, the scope, the rules and access to the named inputs and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract).
The reviewer read the proposed statement and proof first, checked their mathematical inputs and consulted the findings on those inputs at the uses below.
No proposer dialogue, author defense or prior finding on C962 was supplied or consulted.

**Mathematical conclusion.**
All three assertions hold, including the uniformity in (1) and the common amplifications in (2).
The comparison is uniform between the models, while convergence to regular ranks is for each fixed matrix.
This separates the stated tests from almost unitary identification in relative rank.
The [commuting normal classification](../../claims/Yin_C_A0961_v1.md#decision-reviewed-normal-classification) is a comparison in the introduction only.
This review makes no decision on the completion of A0009.

**Group and representations.**
In [C121](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) the prime-order test for \(I+3^a B\), with \(B\) nonzero modulo three, detects the leading term at order \(a\) for primes other than three and \(a+1\) for three, including \(a=1\).
The finite transversal in induction preserves almost invariance on each finite set and an invariant function has a constant value fixed by \(V\).
The [finite generation argument](../../claims/Yin_C_A0121_v1.md#the-regular-rank-computation) applies since the reduction modulo three has finite image and integer row reduction generates the ambient group by unit transvections.
For \(p\ge5\) the coefficients \(3a\) run over the entire field.
The two triples of transvections in C962 multiply to the indicated diagonal pair, so elimination gives surjectivity even when the first pivot vanishes.

Each scalar orbit has \(p-1\) points, so each character occurs once per line and \(qm=(p^3-1)/2=n\).
The third basis vector in an extension of an independent pair can be rescaled to determinant one.
Dependence fixes precisely the ratio of the two nonzero vectors.
Simultaneous scalar multiplication therefore preserves each orbit of pairs, even when the scalar matrix has determinant different from one.
An intertwiner extended by zero commutes with the full permutation action since the character summands reduce it.
Commuting also with the scalars forces every off-diagonal character block to vanish, including those involving the trivial character.

A scalar integral matrix of determinant one in dimension three is the identity.
For each other element some nonzero off-diagonal entry or diagonal difference remains nonzero outside finitely many primes.
The fixed lines then lie in at most three proper eigenspaces, each containing at most \(p+1\) lines, even for a nondiagonalizable matrix.
The bound \(3(p+1)/m\) applies both to the absolute normalized character-space trace and to the fraction of fixed nonzero vectors.
At the identity each normalized trace equals one.

**Simultaneous comparison.**
The trace on \(km\) coordinates divided by \(m\) ranges from zero to \(k\), so the signed summands before averaging have modulus at most \(k\).
The determinant of \(I+L_\chi^*L_\chi\) is strictly positive.
It and the trace of the adjugate are real polynomials in the real and imaginary coefficient coordinates, of degrees at most \(2km\) and \(2(km-1)\) respectively.
A grid with \(\lceil 16k/\epsilon\rceil\) equal intervals gives total comparison degree \(O(p k^2m/\epsilon)\).
Its logarithm is \(O(\log p)\) throughout the stated range.
In [C_F0409, (2)](../../claims/Yin_C_F0409_v2.md#signs) the interior maxima give distinct critical points, and the leading pure powers in the gradient equations bound the dimension of restrictions to those points by the stated power.
Applying this bound in \(2(|F|+1)k^2\) real variables gives (3) without any radius constraint on the coefficients.
After constant comparisons are removed, the complement of the remaining zero sets is dense.
A subsequence with a common strict pattern puts all coordinates of a limiting tuple in the corresponding closed grid intervals, also at the endpoints.

The lists can be fixed before the signs are chosen.
The two one-sided exponential moment bounds at \(u=\epsilon/2\) give failure probability at most \(2\exp(-q\epsilon^2/(8k^2))\) per representative.
Here \(q\epsilon^2/(8k^2)\ge(p-1)/(16\sqrt p)\), which dominates \(O_F(p^{1/4}\log p)\) plus the logarithm of the number of sizes.
The transfer costs at most \(\epsilon/8\) in each of two averages.
Thus one split works for all the tests at each sufficiently large prime, while any split at the remaining primes preserves disjointness.

**Templates and regular ranks.**
Every fixed size is eventually covered.
In [C958](../../claims/Yin_C_A0958_v1.md#argument) padding and stacking use fixed enlarged sizes, and the common scaling limits for the kernel and the elimination of auxiliary coordinates are taken at a fixed index inside a bound uniform in coefficients.
The coefficient tail is bounded by a fixed dimension times \(2s/(1-s)\) after division by the selected power of \(s\).
The [matrix cycles](../../claims/Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) then recover joint traces at each fixed word length.
The [graph equations](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) specify the relative inverse by the initial support condition and the projection onto the final support, including for zero and rectangular matrices.
Since \(F\) contains each inverse, each needed adjoint is an available letter, and duplicating letters just combines their affine coefficients.
The [review of C958](Yin_R_A0916_v1.md#finding) covers these comparisons, including the image projection whose summed trace is the rank divided by \(n\).

Each fixed word ball has only finitely many nonrelations, so the fixed-vector bound gives a vanishing union of exceptional sets.
All relations hold identically.
A fixed matrix over \(\mathbb CV\) lifts entrywise to the free group on labels for \(F\), and the permutation actions factor through \(V\), so its evaluation is independent of the lift.
The right action \(x\cdot g=g^{-1}x\) has row entry at \((x,y)\) equal to the column entry for left multiplication, namely the indicator of \(x=gy\).
For a rectangle the entire ordinary matrix consequently has the same rank in both conventions.
On the regular spaces the conjugate-linear isometry given by row adjoint sends right multiplication by \(A\) to left multiplication by \(A^*\) and preserves the summed trace dimensions, as it fixes the group identity vectors.
Polar decomposition exchanges the two support projections without changing their summed traces.
Thus [JZ19, Theorem 1.3](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) applies to the full space of dimension \(2n\).
The full normalized rank is the mean of the two normalized ranks, whose difference tends to zero by the fixed polynomial image test.
This gives both individual limits.

**Separation.**
Every invariant matrix for the unitary action on Hilbert–Schmidt space is an intertwiner, and every block after amplification is still such an intertwiner.
Failure of a common gap over all primes and multiplicities would give almost invariant unit vectors in a direct sum without fixed vectors, by the word length bound on every finite set.
Right multiplication by \(W_p(g)\) preserves the displacement norm.
For dimension \(N\) after amplification each defect \(D\) satisfies \(\|D\|_2^2\le 4\|S\|^2\operatorname{rank}(D)/N\).
For invertible \(S\) this gives a lower bound \(c^2/(4\|S\|^2\|S^{-1}\|^2)\) on the maximum relative defect rank.
It remains positive uniformly for bounded condition numbers, including similarities converging in norm to unitaries.
Taking copies multiplies the ordinary traces, the ranks and the normalizing dimension by the same factor.

**Sources and limits.**
I found no missing substantive source input.
I accept [Shalom, Corollary 1, p. 148](../../literature/pdf/Sha99.pdf#page=5) at \(n=3\) as in [R158](Yin_R_A0158_v1.md#whole-finding) and [Jaikin-Zapirain, pp. 469–470](../../literature/pdf/JZ19.pdf#page=6) for the stated right actions and fixed complex matrices.
I checked the cited statements and their applicability without re-auditing the original proofs.
I used the [journal inspection](../literature/JZ19/Yin_U001.md#jz19-u001) with its [constant-function qualifications](../literature/JZ19/Yin_U001.md#constant-function-defect) and [cutoff correction](../literature/JZ19/Yin_U001.md#lemma-910-2-completion).
The [independent review of C2](Yin_R_A0003_v1.md#whole-argument-finding) covers distinct spectral parameters, the full tensor codomain and the centralizer bound in the required unnormalized convention.
That step uses the earlier module foundations, with no reliance on the approximation conclusion.
[Milnor, Theorem 3, p. 279](../../literature/pdf/Mil64.pdf#page=5) supplies the attribution checked in [R_F0413](Yin_R_F0413_v2.md#finding).
The direct sign argument suffices here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0962_v1.md#statement) | All quantifiers, traces and rectangular ranks, growing sizes and unrestricted coefficients, fixed templates, both gaps and common amplification. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0962_v1.md#argument) | Whole proof from reduction and the orbit calculation through simultaneous choice, sofic limits, trace conventions and property (T). |
| [Finding](#finding) | [C121](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Torsion and property (T) at level three. |
| [Finding](#finding) | [Generation in C121](../../claims/Yin_C_A0121_v1.md#the-regular-rank-computation) | Finite generation of this finite-index subgroup. |
| [Finding](#finding) | [C_F0409](../../claims/Yin_C_F0409_v2.md#signs) | Direct strict sign bound (2) only. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform projected systems, joint words, relative inverses and image ranks for each fixed template. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3, full finite right actions, fixed rectangular matrices and normalization. |
| [Finding](#finding) | [Source inspection](../literature/JZ19/Yin_U001.md#jz19-u001) | Recorded limits and local corrections for the application of Theorem 1.3. |
| [Finding](#finding) | [C2](../../claims/Yin_C_A0002_v1.md#decision-reviewed-tensor-completion) | Applicability of the reviewed cutoff completion to the centralizer step. |
| [Finding](#finding) | [C961](../../claims/Yin_C_A0961_v1.md#decision-reviewed-normal-classification) | Commuting normal comparison in the introduction only. |

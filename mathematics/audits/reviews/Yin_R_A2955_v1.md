---
author: Yin
---

# Independent review of the one-relation determinant tests in C2965

## Finding

At 2027-01-01T21:51 UTC an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A2965_v1.md#statement) and [argument](../../claims/Yin_C_A2965_v1.md#argument) of C2965 v1.
The reviewer had no role in the development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs for checking applicability, with no prior findings on the proof or proposer discussion.
This review covers the reduction, including both individual tests and the quantitative bound, and makes no decision on the lower bounds themselves.

**Verdict.** The construction, the two comparisons and the individual reductions check out.
There is a quantifier gap in the last paragraph of the uniform argument as written.
It concerns the assertion of an attained divergent witness on \(U\), which is stronger than what the stated uniform conclusion needs.
I cannot endorse the whole argument of v1 with that assertion.

### The one additional relation

In the full presentation of [C2964 (4)](../../claims/Yin_C_A2964_v1.md#two-generators-with-a-fixed-input-pair), the words for \(z,s\) represent \(g_1h_*,s\) in the first vertex.
Consequently the relation eliminates \(g_1\) even though \(s\) was originally expressed in the two final generators.
The surviving free factors are \(P_*,\langle g_2\rangle,\langle a\rangle\).
The even free list in [C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) excludes finite order for \(s\).
Thus \(s^j\) is a valid loop label.
In [the free list calculation](../../claims/Yin_C_A0561_v1.md#the-two-lists), a vanishing intervening exponent \(i'-r+qM\) forces \(q=0\) and matching residues \(i'=r\).
Only a run in the same direction at a single loop can then merge without immediate reversal.
This checks freeness even if a new label coincides with another.
Amalgam normal form and the finite cyclic action on the tree give vertex embeddings and torsion-freeness.
The presentation remains finite and two different relations on the same pair would give a nonzero power of \(s\) equal to the identity.

The [odd distances of C413](../../claims/Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) give repetitions for recursive markings, and each finite pattern of an arbitrary torsion-free marking occurs arbitrarily far out.
Choosing successively larger patterns and then diagonalizing the ambient tests preserves convergence of every test on the two fixed words.
The limiting normal subgroup contains the original relators and is closed under positive roots, since each tested equality is eventually constant.
Hence the subgroup on those words has exactly the required marking.
In [C1394](../../claims/Yin_C_A1394_v1.md#pairs-of-generators-with-a-shared-center) with trivial designated center, projection sends the two edge lists to distinct indexed conjugates on the two free generators on each side.
Thus trivial or repeated input labels cause no collapse.
Solving \(y^{-1}a_0^{-i}xa_0^iy=q_i x^{-i}a_0x^i\) gives precisely the displayed \(w_i\), of length \(O(i+1)\).
The finite list and HNN presentation preserve finite presentation when the entire original finitely presented group is retained.
Otherwise the support subgroup suffices by right cosets.

### Coefficients and regular spectra

The [signed positions](../../claims/Yin_C_A2955_v1.md#fixing-the-signed-positions) use \(8k^2c\) labels before cancellations, at most \(8c\) in absolute coefficient sum after realization.
The [tree bound](../../claims/Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends) and symmetry give \(\Lambda\in[1/2,8]\) in spectral order and \(\tau\log\Lambda\ge\frac12\log4\).
Independence adds \((k-\nu(T))\tau\log\Lambda\) to the omitted logarithm.
This is finite even when the original logarithm is \(-\infty\), and gives zero correction for \(T=0\).
The positive multiplier is boundedly invertible.

The two row counts in [C560](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) give the bound \(\|W\|_1\le 17\cdot5+5\cdot17=170\) before quotienting.
Hence \(S\) has sum at most \(2^{16}\) and augmentation \(I_2\).
With \(L=k+8k^2c\), the first square costs at most \(4L^2 2^{32}\), and the second at most \(4k2^{64}\) by its \(k\) diagonal blocks.
Their sum is at most \(F_{k,c}\).
The largest used index is \(8k^2c+2\), and the number of substituted words per monomial is bounded independently of the budget.
The specified product order makes the free expressions well-defined before the direct product is realized.

In [C560 (4)](../../claims/Yin_C_A0560_v1.md#the-reducing-summands) at \(t=2\), the complement of the support of \(S\) has trace one and carries the full \(A^*A\) law.
The support contributes zero nullity and an error bounded by \(80k\log(4(k+8c))\).
This yields (1), including the factor two on the free multiplier correction and no subtraction of infinite terms.
The first summand forces a lower bound for \(A^*A\) whenever the test is boundedly invertible, which suffices for invertibility of a square \(A\) in the finite von Neumann algebra.
C560 gives the converse.
Right cosets preserve these conclusions for every embedding.

### Ordinary evaluations and powers

Killing \(a,b\) kills both \(b_0\) and its conjugate, with \(Z\) arbitrary.
The subgroup \(V\) in \(V*\langle Z\rangle\) satisfies both hypotheses of [C2963 (4)](../../claims/Yin_C_A2963_v1.md#word-matrices) by [C2964](../../claims/Yin_C_A2964_v1.md#a-single-presentation) and restriction, since a nontrivial abelianization would give a nontrivial scalar character.
The specialized expression is the identity, so the comparison uses all \(2kd\) singular values, divisor \(d\) and a constant independent of \(Z,d,\delta\).
Exact solutions are trivial on \(V\).
Over fields, telescoping against the specialization leaves differences only at \(a,b\) and their inverses.
Multiplication by invertibles preserves rank, so summing the fixed occurrences and using C2964 (2) costs no factor depending on \(Z\) or \(j\).
The power substitution also gives the identical matrix over the common \(U\) in the two ambient groups, which proves equality of full regular laws independently of the ordinary comparisons.

### Scope of the last implication

[C1397, parts 1–2](../../claims/Yin_C_A1397_v1.md#statement) at normal subgroup order one apply separately in the unrestricted and finitely presented torsion-free classes.
Zero nullity is equivalent to injectivity by faithfulness, so (1) realizes every required injective Gram input in the appropriate class.
For injective inputs on \(U\), repetitions exceed every fixed budget's starting index.
The upper inequality in (1) gives \(2\mathcal P_U(T)\ge-D(k,c)-E_{k,c}\).
Each \(W_j\) also embeds in \(V\) by C2964, giving exactly the requisite pairs for the alternative test.

The final paragraph of [C2965](../../claims/Yin_C_A2965_v1.md#passing-the-quantifiers) invokes [C1397, part 3](../../claims/Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question) for failure of integral complex ranks on torsion-free groups without a finite presentation qualifier.
The attained witness there comes from [C1396](../../claims/Yin_C_A1396_v1.md#statement), whose passage to \(U\) uses the [finitely presented case](../../claims/Yin_C_A1396_v1.md#keeping-the-exponent-in-a-finite-presentation).
For an arbitrary rank counterexample C1396 guarantees only finite generation of its output.
The universality in C413 needs recursive presentability, and equality of infima does not imply attainment.
Thus the citation does not substantiate the unqualified assertion of a single divergent Gram matrix on \(U\).
The gap leaves (3) itself intact.

Only the finitely presented rank condition is used to select square submatrices on \(U\) in C1397 (2).
The preceding bounds exclude the attained witness in that class.
With that scope for the rank step, C1397 (2) compares the infimum over **all** torsion-free groups to that over injective matrices on \(U\), without increasing size or coefficient sum.
Taking the maximum over positive sizes up to \(k\) gives exactly (3), and substitutions in the reverse direction cannot increase \(F_{k,c}\).
The overstatement in the proof needs correction or separate justification and independent rechecking at the affected interface.

**Source scope.** I checked the cited project inputs at the uses above, including the distinction between the two output classes of C1396.
Apart from the stated overreach I found no missing direct source for the new deductions.
Upstream results were taken at their supplied scope, without a fresh audit of their full proofs or original external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2965 v1 statement](../../claims/Yin_C_A2965_v1.md#statement) | All group, operator, finite matrix, power and quantifier assertions. |
| [Finding](#finding) | [C2965 v1 argument](../../claims/Yin_C_A2965_v1.md#argument) | Entire proof and direct input applicability, with the gap in the attained witness implication recorded above. |

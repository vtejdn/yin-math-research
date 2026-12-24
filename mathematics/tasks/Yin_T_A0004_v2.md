---
author: Yin
---
# The complex-coefficient strong Atiyah conjecture for finitely presented torsion-free groups

## Contract

### Original question

Let \(G=\langle S\mid R\rangle\) (\(|S|<\infty\), \(|R|<\infty\)) range over all finitely presented torsion-free discrete groups.
Let \(\lambda_G\) be the left regular representation of \(G\) on \(\ell^2(G)\), and equip \(\mathcal N(G)=\lambda_G(G)''\) with its group trace \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\).
For integers \(m,n\ge 1\) and \(A\in M_{m,n}(\mathbb CG)\), let \(\lambda_G(A):\ell^2(G)^n\to\ell^2(G)^m\) act by entrywise left convolution, and let \(p_A\in M_n(\mathcal N(G))\) denote the orthogonal projection onto \(\ker\lambda_G(A)\).
Determine whether every finitely presented torsion-free group \(G\) and every matrix \(A\in M_{m,n}(\mathbb CG)\) satisfy
\[
 \dim_{\mathcal N(G)}\ker\lambda_G(A)
   =(\operatorname{Tr}_n\otimes\tau_G)(p_A)\in\mathbb Z_{\ge 0},
\]
where \(\operatorname{Tr}_n\) is the usual trace on \(M_n(\mathbb C)\) (\(\operatorname{Tr}_n(I_n)=n\)).

### Scope boundaries and relation to the full torsion-free conjecture

Denote the assertion here by \(\mathsf A_{\rm fp}\) and the assertion for all torsion-free groups in [A0001](Yin_T_A0001_v1.md#contract) by \(\mathsf A\).
The tests include every complex matrix, without a cellular realization requirement.
The entries use only finitely many group elements, even in the full question.
Embedding in a finitely presented torsion-free group suffices to test a subgroup, since left convolution splits over its right cosets and its trace uses the identity coset.
For example the word problem on a finite generating list for any subgroup of a finitely presented group is computably enumerable, as one sees by enumerating formal consequences of a presentation on fixed representatives of the list.
Thus finite generation alone does not supply such an embedding argument.

### Completion criteria

Either prove \(\dim_{\mathcal N(G)}\ker\lambda_G(A)\in\mathbb Z_{\ge 0}\) for every finitely presented torsion-free group \(G\) and every finite complex group-ring matrix \(A\in M_{m,n}(\mathbb CG)\), or exhibit an explicit finitely presented torsion-free group \(G\) and a matrix \(A\in M_{m,n}(\mathbb CG)\) whose kernel has provably nonintegral von Neumann dimension.
Completion requires a full proof or fully verified counterexample chain with no unresolved mathematical dependencies, together with an independent full-chain review covering the exact contract.

## Starting evidence

### One universal group and two different failures

By [C413](../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) and [R355](../audits/reviews/Yin_R_A0355_v1.md#conjugacy-orbit), one finitely presented torsion-free group \(U\) contains every countable recursively presentable torsion-free group.
Consequently \(\mathsf A_{\rm fp}\) is equivalent to integrality for this single group.
By [C779](../claims/Yin_C_A0779_v1.md#a-single-direct-power) and [R731](../audits/reviews/Yin_R_A0731_v1.md#finding), one may even use only integral matrices over \(U\), since each necessary finite direct power of a finitely presented torsion-free group again embeds in \(U\).

The [alternatives of C413](../claims/Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail) concern pencils \(M_i=A_0+bA_1+s^{-i}bs^i A_2\) on this group for positive odd \(i\).
If \(\mathsf A_{\rm fp}\) fails, one fixed integral triple has **actual** nullities dense in \([0,1]\).
If \(\mathsf A_{\rm fp}\) holds and \(\mathsf A\) fails, there are injective samples of a fixed triple along which the logarithm of the determinant tends to \(-\infty\).
The latter is a limiting obstruction relevant to [A0006](Yin_T_A0006_v2.md#contract).

### Computability and the separate continuity condition

Use \(\mathsf R\) for complete deletion in [A0003](Yin_T_A0003_v3.md#contract).
Let \(\mathsf C\) mean that on each finitely generated torsion-free group the nullity of each integral Gram matrix is computable with the word problem of that group as oracle.
The algorithm may depend on both the group and the matrix.
Then [C447 (1)](../claims/Yin_C_A0447_v1.md#statement) and [R389](../audits/reviews/Yin_R_A0389_v1.md#rank-jumps) give
\[
    \mathsf A\iff(\mathsf A_{\rm fp}\wedge\mathsf C)
              \iff(\mathsf A_{\rm fp}\wedge\mathsf R).
\]
With \(\mathsf A_{\rm fp}\), individual determinant-class finiteness for integral Gram matrices on groups of word-problem degree \(0'\) also suffices for \(\mathsf A\) by C447 (9).

The continuity conclusion of C447 under \(\neg\mathsf A\) uses \(\mathsf C\) for rational matrices or \(\mathsf R\) for complex matrices.
Continuity on marked torsion-free groups for each integral matrix also suffices together with \(\mathsf A_{\rm fp}\), by density in C413 for the two-generator test, or by the finite word tests in C447.
Indeed the nonintegral kernel dimension of an integral matrix supplied by failure of \(\mathsf A\) in C447 would persist on a neighborhood, which has a realization in a finitely presented torsion-free group by the word-test construction there.
These statements do not deduce marked continuity from \(\mathsf A\).

## Tests from the symmetric spectral theory

[The fixed torsion-free amalgam](../claims/Yin_C_A0834_v1.md#simultaneous-alternatives) separates bounded probes from the joint trace condition.
[C892](../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) shows the first compressed derivative has a bounded scaling at a smallest fractional witness.
This also holds for faithful noncanonical points, so that conclusion alone cannot prove integrality.
[C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows) proves expansion for every annihilating row when the smallest size is at least two.
[C912](../claims/Yin_C_A0912_v1.md#decision-reviewed-translate-bounds) gives uniform estimates for all projected translates on specified finite supports and on high diagonal powers.
[L124](../ledger/Yin_L_A0124_v1.md) explains the use of torsion-freeness and the missing implication for relations on independent coordinates.
[C923](../claims/Yin_C_A0923_v1.md#the-relations-of-a-finite-presentation) gives the exact factorization of the compressed derivative through the relation Jacobian in the regular closure for the product with the opposite group.
[L127](../ledger/Yin_L_A0127_v1.md#what-this-imposes-on-the-presentation) explains the distinction from a factorization by finite sums of elementary tensors.
At a finite smaller denominator [C900](../claims/Yin_C_A0900_v1.md#algebraically-closed-coefficients) removes the larger nilpotence hypothesis for the maximal specialization formula.
The smaller rank statement and its central test remain substantive conditions.
[L131](../ledger/Yin_L_A0131_v1.md#orthogonality-in-the-same-equation) gives the exact rank of the differential of a complementary pair under the same Gaussian fields on all orbits.
[L133](../ledger/Yin_L_A0133_v1.md#a-necessary-condition-and-its-limit) locates the remaining obstruction on the original subgroup after a change by free letters.
The explicit comparison with an involution prevents using the large tails of those new coefficients as an exclusion criterion.

[C996](../claims/Yin_C_A0996_v1.md#two-classes-of-groups) preserves finite presentation in the alternative between universal extremality and a canonical rank with no extreme component of positive weight.
[L149](../ledger/Yin_L_A0149_v1.md) gives the uniform coefficient test on direct powers without a nilpotence assumption.
Extremality alone would leave the integral rank question open.

[L155](../ledger/Yin_L_A0155_v1.md) determines the exact field of definition without a denominator bound.
The [two free factors of L156](../ledger/Yin_L_A0156_v1.md#two-free-factors) keep finite presentations and torsion-freeness in the integral test of complex rank convergence.
[L157](../ledger/Yin_L_A0157_v1.md#the-canonical-rank-of-one-icc-group) tests maximality of the canonical lift by a scalar pencil on the same ICC group.
The [integral free product tests of L159](../ledger/Yin_L_A0159_v1.md#comparing-two-free-copies) preserve finite presentation while testing exact rank agreement up to one coefficient automorphism.
[L160](../ledger/Yin_L_A0160_v1.md#what-the-two-kernels-see) gives the differential test for the transcendental part directly on the generators and inverses of the original presentation.
[L162](../ledger/Yin_L_A0162_v1.md) recovers its scalar image on the same marking and gives the equivalent approximation test on individual kernel vectors.
They do not establish this convergence or integer ranks on the approximants.

## Two nilpotent coefficients

For the ordered quadratic matrix \(A+I(x+2y)+B(x+y)(x+2y)\), either \(A^2=0\) or \(B^2=0\) gives injectivity on pairs with the indicated height and infinite order condition by [C1543](../claims/Yin_C_A1543_v1.md#statement).
With \(A^3=B^3=0\), [C1545](../claims/Yin_C_A1545_v1.md#statement) recovers the entire complex rank question, even with prescribed ranks of the two matrices and their squares and a fixed commuting determinant in each size.
To test for nullity strictly between zero and one it suffices to keep the integral coefficients of modulus at most three in this family on one fixed finitely presented torsion-free pair group.
Indeed [C779 (3)](../claims/Yin_C_A0779_v1.md#three-equivalent-tests) supplies an integral square input with such a nullity in case of failure.
Embed its group in the fixed universal group above and use [C560](../claims/Yin_C_A0560_v1.md#statement) at multiplier two followed by [C1544](../claims/Yin_C_A1544_v1.md#statement) on the same marked product for every input.
Both steps preserve the exact nullity, with no bound on the resulting size.

## Ordered powers of two generators

Take a torsion-free pair group with independent heights onto \(\mathbb Z^2\) and no commuting nonzero powers of its two generators \(u,v\).
For matrices supported on \(u^i v^j\), [C1550](../claims/Yin_C_A1550_v1.md#statement) gives the exact regular rank whenever the smaller of the two one-variable coefficient ranks is at most two.
This covers all two by two inputs, including singular commuting determinants.
In the preceding fixed-group test one can replace C1544 by [C1551](../claims/Yin_C_A1551_v1.md#statement) and the [adjacent differences in C1552](../claims/Yin_C_A1552_v1.md#expanding-adjacent-differences).
This gives one fixed finitely presented pair group of the indicated kind and integral matrices \(I+A D\) of commuting determinant one.
The diagonal entries of \(D\) are among sixteen translates of \((u-1)(v-1)\) and the entries of \(A\) belong to \(\{0,\pm1\}\).
In this test one may further require the marked quotient onto \(\mathbb Z\wr\mathbb Z\), by [C1557](../claims/Yin_C_A1557_v1.md#keeping-the-quotient-in-the-tests).
[C1556](../claims/Yin_C_A1556_v1.md#statement) then characterizes singularity in size three by separate rational row and column changes, including the case of two full coefficient ranks.
A kernel of dimension strictly between zero and one in the indicated test requires \(\operatorname{rank} A\ge4\).

## A single varying power

Fix the universal finitely presented torsion-free group in [C413](../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
By [C1603](../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) the question is equivalent to requiring that among
\[
          \nu(B-E_{ij}v),\quad \nu(B-E_{ij}v^2),\quad \nu(B-E_{ij}v^3)
\]
at least two values coincide for every integral square matrix \(B\), position \((i,j)\) and nonidentity group element \(v\) there.
Here \(\nu\) is the summed kernel trace.
Failure would give fixed data with \(\nu(B-E_{ij}v^n)=\theta^{n+1}\) for all \(n\ge1\) and some \(0<\theta<1/2\), even with at most three terms per row and column.
Thus a gap above zero in the total kernel trace at each fixed integral complexity is equivalent to the question.
[C1604](../claims/Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) separates this gap from the one for a coordinate on kernels of dimension one with an injective complement, which detects continuity on all torsion-free marked groups.

## Current decision

[Selected decision](#decision-corrected-evidence)

## Lifecycle and completion

### Decision corrected-evidence

| Field | Value |
| --- | --- |
| date | 2026-12-16T15:31 |
| status | active |
| authority | Yin requested continued research on A0001 through A0006 under the framework, including this unchanged finitely presented case. |
| reason | The two implications for the universal group and the definition of computability replace the inaccurate starting evidence of v1. The coefficient field, class, completion standard and previous authorization remain unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Integer von Neumann kernel dimension for all finite complex group-ring matrices over finitely presented torsion-free discrete groups. |
| support | [Earlier decision](Yin_T_A0004_v1.md#decision-initial) | The continuing assignment and original question only. The starting evidence there conflated the two alternatives in C413 and identified computability in C447 with marked continuity. |
| support | [C413](../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The two universal group alternatives and the density of recursive realizations. |
| support | [C447](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Computability, deletion and the limiting witness, with the separate hypotheses of the continuity statements. |
| support | [C779](../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Integral tests on finite powers of torsion-free groups. |

---
author: Yin
---
# Independent review of the discrete valuation lift of a Hughes-free division ring

## Finding

On 2026-12-23T17:49 UTC I independently checked all four parts of [C1453 v1](../../claims/Yin_C_A1453_v1.md#statement) and the entire argument through the [initial decision](../../claims/Yin_C_A1453_v1.md#decision-initial) of 2026-12-23T17:48.
I reviewed for Yin in a separate agent context and took no part in developing the proof.
I read the fixed submission and then its mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on the submission.
The proof establishes the stated conclusions, including the prime localization example.
I found no mathematical gap or necessary source correction.

### Reduction and the finite quotients

The sum and triangular product formulas in C1452 preserve the order of factors over any division ring.
For inversion the old full block is invertible exactly when its scalar Schur complement is nonzero, given the invertible pivot.
The upper right entry of the displayed triangular inverse in C1453 is \(CP^{-1}B-d\).
Thus lifting polynomial entries suffices for surjectivity, with no restriction on the characteristic.

In \(D\otimes_R B\) the matrix equation uses the outer left \(D\)-action, and balancing moves each entry of the original polynomial matrix to the second factor.
The resulting identity for inverse entries extends to products by the outer right \(B\)-action.
Hence multiplication identifies both tensor products in the comparison with \(D\).
The hypotheses of C1431 apply to the ordinary crossed product \(kG\) and its given Hughes-free epic division ring.
The vanishing of the first self-Tor makes \(D\otimes_R J\to D\otimes_R B\) injective, while the comparison isomorphism forces its image to vanish.
Changing a lift of the first factor changes its product with the second by an element of \(J^2\), and lifting multiplication by \(R\) gives the balancing identity.
This proves \(J/J^2=0\).
Only after passing to \(S_N/\pi S_N\) does nilpotence force the idempotent image of \(J\) to vanish.
Consequently the image of \(I^b\) in \(S_N\) is \(\pi^bS_N\), giving the transition formula for \(b\le N\).
The maximal exponent of a nonzero element leaves a factor of nonzero residue, hence a unit by nilpotence.
Centrality then gives the classification on either side by the least exponent in a nonzero ideal.

### Exact precision and completion

The opposite group is locally indicable, and reversing its Conradian left order gives the right order with reverse well-ordered supports used here.
Finite unions and right translates preserve those supports.
Coefficient lifts stay on the original support, so every graded piece of the finite filtration is the whole residue series space.
On row vectors the residue matrix and its inverse act inversely by the right \(D\)-action.
Successive correction of the error one layer at a time gives surjectivity upstairs, while the first nonzero layer detects every nonzero vector.
The inverse operators therefore supply both matrix equations for a right action and commute with every reduction by uniqueness.
The kernel \(I\) raises the filtration, so \(I^N\) acts trivially.
The image of the identity monomial under \(\pi^{N-1}\) is nonzero even at \(N=1\).
This proves exact precision and excludes any nonzero annihilator, since every nonzero ideal contains \(\pi^{N-1}\).

In \(S_{n+b}\) the annihilator of \(\pi^b\) is exactly \(\pi^nS_{n+b}\) by the unit description and exact precision.
Thus multiplying a lift from \(S_n\) by \(\pi^b\) is well defined and injective with image \(\pi^bS_{n+b}\).
The inverse identifications commute with reductions and give unique division by \(\pi^b\) in the kernel of projection to \(S_b\).
This proves separation, completeness and absence of \(\pi\)-torsion in the limit.
Compatible unit inverses and centrality give the integer valuation and division after inverting \(\pi\).
A common lower bound on valuations of a Cauchy tail reduces completeness to the integral case.
If \(m\) is the minimum valuation of the nonzero coefficients of a group polynomial, multiplying by \(\pi^{-m}\) leaves nonzero residue because \(kG\) embeds in \(D\).

### Subgroups, independence and rank

The cyclic tests restrict to every subgroup, including infinitely generated kernels.
The natural maps of finite quotients preserve the last nonzero power of \(\pi\), so their kernels vanish and the induced maps of completions preserve valuation.
Compatibility along inclusions follows from uniqueness of the images of inverse matrices.
Gaussian elimination over \(D'_H\) detects invertibility over \(L_H\), so the localization image lies in the integral part of \(D'_H\) and surjects at every precision.
This gives residue exactly \(D_H\) and density after scaling by powers of \(\pi\).
The argument requires no injectivity of the uncompleted localization into its completion.

In a putative nontrivial finite relation among powers of a generator lift, the same scaling of the coefficients leaves a nontrivial relation over \(D_H\) upon reduction.
This contradicts Hughes freeness in the residue ring.
Conjugation by the lift preserves the coefficient division ring, so the independence and generation conditions give the required skew Laurent description.
For \(K\subseteq\mathbb C\), uniqueness identifies the generated ring over \(KG\) with the actual division closure, and the same elimination operations preserve affiliated rank.
This transports the valuation for \(K=\mathbb Q\) and \(V=\mathbb Z_{(l)}\) whenever the specified residue ring exists.
For a rectangular matrix of positive reduced rank, a nonsingular submatrix of that size lifts to a matrix invertible in \(L\), hence already over \(D'\).
Rank zero gives the inequality directly.

### Sources and limits

I checked the cited interfaces against the fixed Claim arguments and the recorded source inspections.
Gräter's Theorem 2.13 and the action in Theorem 8.1 and Corollary 8.3 apply with the opposite and reverse conventions of C1451.
JZLA20, Theorem 5.2 and [Corollary 6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof), apply to the given locally indicable group and allow arbitrary complex subfields for the analytic identification.
Only the last rank argument of C517 is needed after that identification.
The comparison with C1239 concerns the distinction between idempotence and vanishing of an ideal.
I accepted the cited results at these scopes without a new audit of the original papers or the full prerequisite proofs.
This finding covers C1453 and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1453_v1.md#statement) | All four parts, including the subgroup and prime cases and the rank comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1453_v1.md#argument) | Whole proof from the Schur presentation and first self-Tor through finite actions, completion, density, cyclic independence and regular rank. |
| [Finding](#finding) | [C1431](../../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | First self-Tor for the given Hughes-free ring over the residue group algebra. |
| [Finding](#finding) | [C1451](../../claims/Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Right action on the entire residue series space with the specified order convention. |
| [Finding](#finding) | [C1452](../../claims/Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Algebraic sum, product and inverse formulas for scalar Schur complements. |
| [Finding](#finding) | [Gra20](../literature/Gra20/Yin_U001.md#gra20-u001) | Existence of the order and identification of the action on the opposite group. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 on uniqueness over the group algebra. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.3 on the actual Hughes-free division closure. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) | Elimination over the identified division ring preserves regular rank. |
| [Finding](#finding) | [C1239](../../claims/Yin_C_A1239_v1.md#decision-reviewed-conormal-and-lifts) | Comparison only concerning first self-Tor and the conormal module. |

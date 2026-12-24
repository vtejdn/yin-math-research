---
author: Yin
---
# Logarithmic bounds for a cyclic array of pairs of lifts

## Finding

At 2026-12-24T02:03 UTC an independent agent for Yin checked the entire [initial proposal of C1542](../../claims/Yin_C_A1542_v1.md#decision-initial) in an isolated context.
The reviewer had no role in developing the proof and read the proposal and its mathematical inputs without proposer discussion, defenses or prior findings on this submission.
The argument establishes (3)–(5) assuming the [comparison stated in C1541 v1](../../claims/Yin_C_A1541_v1.md#statement) at its [initial decision](../../claims/Yin_C_A1541_v1.md#decision-initial).
I found no gap in C1542 or in the use of that comparison.
This review covers the interfaces of the cited results and leaves the proof of C1541 to separate review.

### Corner logarithms

The hypothesis on subgroups is exactly the second option of C1526, and C1531 gives one vector for all the projections under either option.
Both lifts on edge \(l\) carry \(p_l\) to \(p_{l+1}\) and \(g_l^{-1}h_l\) centralizes \(M=\mathcal N(K)\).
Since \(x^{-1}y\) has infinite order, all the nonconstant moments against \(p_l\) vanish.
The [circle integral](../../claims/Yin_C_A1519_v1.md#circular-means) gives \(\log R_l\) in the normalized corner even at equal moduli, where the logarithmic singularity is integrable.
Products of the \(g_l\) identify the successive corners with the first one, so multiplication adds their logarithms.
This proves (6) for every \(p\), including the trivial equality for \(p=0\).
In particular \(\log|D_i|\) is integrable with conditional expectation \(c_i I\) onto \(M\), since projections determine that expectation.
The intertwining identity for \(D_i\) gives \(|D_i|\in M'\), and \(a^{-1}\) returns the final projection to \(p\).

On the direct sum of the \(n\) projections, the two weighted permutations are units since each \(\alpha_l\) and \(\beta_l\) is nonzero.
Different lifts of a given degree differ by factors in \(K\), so each permutation has one homogeneous degree even after the last translation.
Eliminating the lower block successively substitutes \(T_l\) times the preceding variable and leaves \(p(S-w)\) with the stated sign.
For \(n=1\) this is already the only block.
For \(w\ne0\) the diagonal contributes \(\tau(p)\log|w|\), and each permutation contributes \(\tau(p)\) times the sum of its edge logarithms.
Thus C1531 (1) gives (7) after division by \(\tau(p)\), with no division by \(n\).
At zero the monic test \(z\) has value zero by the reduced logarithm convention, and \(c_n\ge0\) suffices.
At nonzero points (1) suffices, including when a test has zero weight.
Moduli at least one separately imply both conditions.

### Normal coordinate and rank comparison

The flags of C1510 lie in \(W^*(S)\subset M'\).
The normal coordinate is bounded since its law is the Brown law of bounded \(S\), supported in the disk of radius \(\|S\|\) by the [singular law limit of C1505](../../claims/Yin_C_A1505_v1.md#statement).
Every central projection of \(M\) reduces the flags and the remainder.
The two positive Brown measures with inherited traces add to \(\delta_0\), so each nonzero corner has normalized remainder law \(\delta_0\).
On the restricted flags the normal coordinate still belongs to the flag algebra.
Taking \(X=N-w\), \(Q=S-N\) and \(Z=1\) in C1508 (3) in that corner gives equality of the two potentials for every \(w\).
Thus both evaluations meet C1530 with one variable and zero cost.

For \(j+s=i+ln\) the path followed on the right by \(D_j\) is \(D_iD_n^l\).
Moving the coefficient past \(D_i\) applies \(\phi_i^{-1}\), which preserves Gaussian integrality.
Only \(a\) and \(S\) need commute to expand \(D_n^l=a^l S^l\).
This verifies (8) even for empty paths and several turns around the cycle.
Every row or column prefix uses the same class of coefficients, so C1530 identifies both ranks with that prefix's own scalar maximum.
Invertible block diagonal factors preserve these ranks.
For the same two orders C1540 supplies the nonnegative logarithm on exactly the selection of C1539 used by C1541.
The finite logarithms, commutation of absolute values and scalar means checked above then let C1541 give the signed increments in C1542.

Summing the increments for \(i>j\) gives \(\operatorname{rk}(P_{>j}L)\) on the row side and \(r-\operatorname{rk}(LQ_{\le j})\) on the column side.
This proves the first inequality of (4) at any starting vertex, since rotating conjugates the product action and preserves (1).
The support traces rotate with the vertex blocks and the differences \(b_i\) sum to zero.
Cutting after a maximal partial sum makes every new partial sum nonpositive, including those crossing the old origin.
The range closures of \(P_{>j}L\) and \(P_{>j}e\) coincide, and the support trace of the latter dominates \(\mathrm t(eP_{>j}e)\) by contractivity.
Applying the same argument to the adjoint gives the input bound.
Each coefficient of \(\log R_j\) is therefore at least \(-\sum_{i\le j}b_i\ge0\) for this cut.
This also covers rank zero and the empty sum when \(n=1\).

### Fixed pair and sources

For positive degree order \(n\), a relator of total exponent \(n\) implements the required inner action, and (1) becomes \(n\) times the stated single pair condition.
The cyclic shift decomposes the rectangular array into the \(n\) evaluations at \(\omega T\).
The degree characters fix the coefficients and preserve the singular laws, so the omitted logarithm of the array is \(n\) times that of the polynomial.
The infinite order case uses C1534 (2) with its original modulus assumptions.
No full rank submatrix or invariance of the implementing element under the individual actions is needed.

I found no unresolved source use in the argument.
The corner computations use the [logarithmic ring rules](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) cited through C1531 and the [Brown potential and corner formulas](../literature/HS07/Yin_U002.md#hs07-u002) with the indicated trace scaling.
I checked those interfaces at the recorded statements and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1542 statement](../../claims/Yin_C_A1542_v1.md#statement) | All hypotheses, the subgroup and modulus criteria, rectangular path arrays, the two starting vertex assertions and the fixed pair consequences. |
| [Finding](#finding) | [C1542 argument](../../claims/Yin_C_A1542_v1.md#argument) | Whole proof of (3)–(5), including (6)–(8), central cuts, prefix ranks, the choice of origin and both degree cases, assuming C1541 v1 as stated. |
| [Finding](#finding) | [C1541 statement](../../claims/Yin_C_A1541_v1.md#statement) | Applicability of the comparison to the two diagonal changes, selected normal evaluation and scalar conditional means only. |

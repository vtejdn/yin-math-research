---
author: Yin
---

# The capacity gap and strict dimension increase on rational subspaces

## Finding

At 2026-12-30T12:00 UTC I found the full [statement](../../claims/Yin_C_A2540_v1.md#statement) and [argument](../../claims/Yin_C_A2540_v1.md#argument) of C2540 v1 valid, including the absolute gap \(10^{-6}\).
I reviewed them for Yin as an isolated agent with no role in the proof's development.
I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified dependencies and source passages, and the applicable rules.
I consulted no earlier review of the claim or development discussion.
I checked the direct inputs at their uses below, without reauditing the entire chains behind them.

### Scaling and the free comparison

Restriction of an injective pencil to the group coordinates over \(E\) gives initial trace \(\dim E\) and final trace at most \(\dim\sum_i A_i E\), even for repeated labels.
For \(V=TT^*\) the output \(W=\sum_i A_iVA_i^*\) has full support by (1).
Taking \(S=(\det W/\det V)^{1/(2n)}W^{-1/2}\) realizes the arithmetic and geometric mean bound for this \(T\).
Thus (2) holds without assuming attainment of the infimum.

In [C397 (1)](../../claims/Yin_C_A0397_v1.md#statement) the restricted coefficient row with trivial group and zero constant has rank \(\dim\sum_i A_i E\), with \(E\) replaced by \(TE\) after scaling.
The maximum deficiency is zero.
Completing the generator translations on a ball preserves every required suffix path from the identity, including inverse steps.
The left regular actions of the finite images thus supply the sofic tests in [C2535](../../claims/Yin_C_A2535_v1.md#conclusions).
Constant coefficients in the Bernoulli action have the group trace law.
This gives the sign for the integral free pencil before scaling.
Injectivity permits [HS07 multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) with the full logarithm, multiplied by \(n\) to restore the summed trace.
The two changes of basis contribute \(\log|\det S\det T|=0\) in total.

Integrating \(\log x\le x-1\) yields (4), hence \(c\ge1\).
The polar isometry is unitary by finiteness.
The squared tracial \(L^2\) norm of \(X-U\) sums the squared lengths of its columns on the identity fiber, and the adjoint gives the same estimate.
This controls \(R,L\) without a dimension factor.
Cancellation on disjoint initial subspaces gives the row bound, and creation on disjoint final subspaces gives the column bound.
Consequently \(\|X\|<3\) in the small excess case.
Squaring the error after multiplication by \(|X|+I\) costs at most \(16\), and the ordered off-diagonal free words are orthogonal in each expansion of (5).

### The simultaneous sign choice and the lattice

For four edges of even total degree at each vertex, a repeated edge leaves a second equal pair after removing two copies.
Otherwise the edges form a simple four-cycle.
The three pairings bound the first contribution by \(3b^2\), and the ratio \(24/8\) bounds the second by \(3\operatorname{Tr}C^4\le12b^2\).
For \(b>0\), \(b^3\le(\mathbb E|Y|)^2\mathbb E Y^4\) and \(\mathbb E Y_-=\mathbb E|Y|/2\) give the probability \(1/60\) as a lower bound.
For \(b=0\) the event is certain.
Writing \(D=\sum_{i\ne j}\|X_i^*X_j\|_{\rm HS}^2\), the two expectations in (6) are at most \(\|R-I\|_{\rm HS}^2+2D\) and exactly \(D\), by orthogonality of the sign monomials.
The exceptional probability is at most \(4800\delta<1/60\).
For one common choice the Gram spectrum lies in \([0.9,1.1]\), while the trace bound gives \(|\det M|\le\exp(\delta/2)<2\).
The nonzero integer determinant is therefore a unit.

In (7) expand \(X_iZ^{-1}X_j\) by subtracting \(X_iZ^*X_j\) and then using \(H_j\).
The numerical upper bound is
\[
1.06(1.001^2\cdot0.106+1.001\cdot0.1+0.004\cdot1.001)<0.223.
\]
The same \(T\) works for all ordered pairs, so only one condition number occurs in a product of any length.
Integrality forces eventual vanishing.
The longest product argument works also with no pairs, using the identity.
The relation \(\sum_i B_i=I\) produces a common invariant rational line and survives on every quotient along with eventual vanishing.
Each successive lattice quotient is torsion-free of rank one, so lifting its generator builds a unimodular basis.
The two changes then give the claimed signed diagonals.
The factor \(t^{j-i}\) kills entries above the diagonal, proving \(e=n\) in this case.
Otherwise \((1+10^{-6}/n)^n\ge1+10^{-6}\).
After arbitrary group substitution the signed diagonal entries are units and each elementary shear is conjugate to its inverse, proving both integral invertibility and (3).

### Flags and the contract

For each trial subspace in \(E_j/E_{j-1}\), its inverse image adds \(\dim E_{j-1}\) dimensions and the preceding output can absorb at most the same number.
This proves (1) on the quotient after complexification.
In adapted orthonormal coordinates the diagonal blocks contribute at least \(n_j(b_jc_j)^{1/n_j}\) each.
The weighted arithmetic and geometric mean inequality and (2) give \(c\ge\prod_j c_j\).
The prescribed \(b_j\) have product one and equalize all \((b_jc_j)^{1/n_j}\).
For each fixed approximation to these block infima the upper blocks can then be shrunk with unchanged determinant product.
This proves (8) for arbitrary compatible flags.
It bounds the count alone, as even a single unrefined block \(\operatorname{diag}(2,1,\ldots,1)\) has capacity four in every size.
Whether quotients of a longest flag can have arbitrarily large size at bounded capacity does not follow from the count.

For a longest flag any rational equality would lift to a refinement, and the triangularization excludes a capacity-one factor of size greater than one.
Injectivity passes to the first block by restriction and to the trailing square by projecting the dense range and using equality of the two support traces.
Thus [HS07 triangular factorization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) gives the unweighted sum in ordinary matrix traces, including \(-\infty\).
A single divergence or an unbounded loss at bounded size and coefficient sum must persist on one fixed nontrivial block, since there are finitely many collected lists and the flags can be fixed for each.
The group class is unchanged and a fixed template has bounded coefficient sum under evaluation.
This concerns failure of finite lower bounds on injective inputs.
An explicit bound for those blocks and the case with kernel remain outside this result, so it does not complete A0006.

### Source verification

The [MS24 statement](../literature/MS24/Yin_U004.md#statements) concerns integral Kraus matrices, with rank non-decrease equivalent to (1) by taking supports of positive matrices.
The capacity in [C1815](../../claims/Yin_C_A1815_v1.md#statement) uses a tracial state, hence equals \(c^{1/n}\) here.
These comparisons supply no gap assumption.
I used the specified HS07 and MS24 records at their stated scopes without reviewing the original proofs.

I checked [Ver08 U001](../literature/Ver08/Yin_U001.md#ver08-u001) against the [journal article, pp. 236–239](../../literature/pdf/Ver08.pdf#page=6) and [arXiv v2, pp. 5–8](../../literature/pdf/Ver08--arxiv-v2.pdf#page=5).
Both print the erroneous fourth moments on the respective pages 237 and 6.
Replacing one variable by a standard Gaussian preserves the second moment and cannot decrease the fourth, since the odd moments vanish and the fourth moment is at most three.
For \(2Y\) in the Gaussian case the centered squares have moments \(2,60\) of orders two and four.
Six orders of two pairs give \(24\) per unordered pair, hence \(48S_4+12S_2^2\).
In the stated two-variable test this gives \(36\), while the printed expression gives \(42\).
The multiplicity of \(-1\) is \(n-1\) for the all-ones off-diagonal choice.
The corrected ratio tends to \(15\), also for signs by the paired-index count through order eight.
Proposition 3.2 applied to \(-Y\) gives the stronger stated bound \((2\sqrt3-3)/15\) for \(Y\le0\), precisely Corollary 3.4 (3.7) for the real Hilbert-Schmidt inner product.
The local argument needs only \(1/60\).
I did not recheck the separate probability optimization, search history or priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2540 v1 statement](../../claims/Yin_C_A2540_v1.md#statement) | All hypotheses, normalizations, gap, simultaneous integral changes, substitutions and injective reduction. |
| [Finding](#finding) | [C2540 v1 argument](../../claims/Yin_C_A2540_v1.md#argument) | Whole proof through (8), constants, rational flags, lower-bound quantifiers and direct input uses. |
| [Finding](#finding) | [Ver08 U001](../literature/Ver08/Yin_U001.md#ver08-u001) | Fourth moments, sharpness and attribution of the probability statements in the two specified editions. |

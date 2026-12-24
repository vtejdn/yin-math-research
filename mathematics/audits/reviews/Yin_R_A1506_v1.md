---
author: Yin
---
# Logarithmic loss under a perturbation of the second binomial

## Finding

At 2026-12-24T02:19 UTC an isolated agent for Yin independently checked the entire [initial proposal](../../claims/Yin_C_A1547_v1.md#decision-initial) and found no gap in (1).
The reviewer took no part in development and received the fixed proposal, its mathematical prerequisites and applicable rules without proposer discussions, defenses or prior findings on this proposal.

For the indicator of the unit interval, C1222 gives \(-\ell(W)\sim DP\) and \(DP\ge cMP^\eta\).
With at most three signed terms per row, \(M+\|W\|_{\ell^1}\le4M\), so C560 at multiplier two gives \(2\ell(W)+O(M\log(2M))\) for the full logarithm of the invertible output.
The error is \(o(MP^\eta)\) by polynomial growth.
Formula (4) of C560 uses fixed tensor factors and a bounded number of products, preserving bounded absolute row and column sums and a common finite list of labels.
Both factors of the direct product are finitely presented and torsion-free.
Thus one marking and the two extensions of C1544 give the required fixed group and marked epimorphism.
The right cosets preserve the regular inverse and trace on the embedded subgroup.

Splitting the nonidentity coefficients into signed occurrences gives bounded counts per row and column and \(m=O(M)\) after the balanced substitutions and padding.
In the notation of C1544, \(D+JG\) is affine in the parameter because \(J\) only copies inputs.
Each word has bounded length, so the two coefficient matrices of this affine expression have bounded row and column sums.
The same bounds persist upon inserting \(R\), whose absolute row and column sums are at most nine.
The three-block forms give integral matrices with cube zero.
The test vector for \(I-2J_r\) maps to the first basis vector, and the reverse triangle inequality gives a lower bound of one on unit vectors with last coordinate zero.
Thus exactly one eigenvalue of \(R\) lies below one for large \(r\), with \(0<u\le4^{1-r}\).

On each orthogonal component the block elimination yields \(X^{-1}V\) and \(VX^{-1}\) in that order.
The summed trace adds \(6m\log2\) for the restored \(X\) blocks.
At \(V=X\) the reciprocal letter factors cancel, leaving identity as Schur complement and \(m\) pivots each of \(\lambda\) and \(2\lambda\) including padding.
Since \(\det R=1\), the net pivot contribution is \(mr\log2\).
For \(1\le\lambda\le9\), bounded word length and pivots at least one bound \(\|D^{-1}\|\) uniformly.
The identity complement gives \((D+JG)^{-1}=D^{-1}-D^{-1}JGD^{-1}\), uniformly bounded by the row and column estimates.
The padding and final block shears preserve uniformity, so the \(O(u)\) perturbation preserves invertibility on all these components.

The small eigenvalue is algebraic and eventually below \(1/4\), giving the stated strict weight inequalities.
At this eigenvalue the displayed fractions have ratio \(-2(1-u)z/(1-2u)\).
The scalar cancels against its reciprocal in each balanced word without commuting the group letters, so the complement is exactly \(T\).
On the unit circle \(1\le |1+2z|\le3\), giving bounded inverses at each fixed \(u\) and nonpositive logarithms for both types of pivots.
Uniform operator norm bounds give an upper contribution \(O(n)\) from the remaining components.
With \(12r\le n=6mr=O(MP^{\eta/2})\), the negative term per coordinate dominates a positive constant times \(P^{\eta/2}\) in magnitude.
The proposed choice of \(\gamma\) gives \(n^\gamma=o(r)\), sufficient for both estimates.

The cited interfaces suffice for this argument.
The trace and presentation conventions agree with the existing [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [Mil75](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) source records.
The review takes the four proved inputs below at the scopes used, without a new audit of their underlying source proofs or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1547_v1.md#statement) | Fixed marked group, integral sparse coefficients with cube zero, algebraic weights, invertibility, norm bounds and both logarithms in (1). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1547_v1.md#argument) | Entire construction, both binomial choices, spectral splitting, uniform estimates and simultaneous exponent. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Summed logarithm, subgroup restriction, multiplicativity and unit shears. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Lifted triangle factor, (1) and (4) at multiplier two, inverse, augmentation, coefficient and logarithm bounds. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Finitely presented choice, sparse invertible pencils and (3)–(4) for the unit interval. |
| [Finding](#finding) | [C1544](../../claims/Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | Marked embedding, balanced words, circle logarithm, parameter substitution in the slot equations, padding and all block reductions. |

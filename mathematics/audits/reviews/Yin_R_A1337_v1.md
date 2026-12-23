---
author: Yin
---
# Independent review of leakage through moving coset windows

## Finding

At 2026-12-23T09:03 UTC I completed an independent review for Yin of the whole [C1381 submission](../../claims/Yin_C_A1381_v1.md#decision-initial) dated 2026-12-23T09:00 UTC.
I worked in a separate agent context with no part in developing the proof.
I received the fixed submission, then consulted its cited mathematical inputs and applicable rules without proposer discussion, author defenses or earlier findings on this submission.
I checked the quantifiers and estimates in both directions, from the stated conclusions to their requirements and through the argument to the conclusions.

### Mathematical validity

The proof establishes all the stated bounds and applications.
The determinant conclusion in (6) requires the indicated decay of leakage.
The cyclic test imposes no determinant hypothesis, and neither test establishes the general torsion-free assertion of A0006.

For the first test, the right translation in C134 works separately on each chosen input coordinate and on every diagonal entry of a positive weight.
Zero padding preserves the positive singular values, and the trivial subgroup provides admissible lists by the integral Gram polynomial calculation.
The kernel inclusion forces every compressed weight to vanish on the local kernel.
For each fixed list, sandwiching the sum of those weights by a spectral projection gives measure domination even without commutation.
The weighted input dimension is at most \(n\), so integrating the positive counting function gives (11) and convexity applied to \((y/M)^2\) costs precisely the factor two in (3).
Empty windows contribute zero, and if \(B=0\) the only admissible family is empty.
Compressing the bound on \(B^*B\) gives (4), and for \(\gamma<1\) the indicated upper spectral subspace of \(Q_F(E_s)\) is orthogonal to the kernel.
Applying C448 on that positive support excludes zero from the count.
Both squared norm identities follow by multiplying out the projections.

In (12) the cut adjoint row at a coset representative retains exactly the labels whose inverse translates belong to the chosen inputs.
Computing the whole quadratic form there preserves all cross terms, while counting occurrences of individual labels bounds total pattern frequency by \(r\).
The original list has normalized output at most \(e^{-t}p_{\mathcal W}(h)/p(h)\le e^{-t}\), so patterns above \(e^{-t/2}\) have total frequency at most \(e^{-t/2}\).
The selected coordinate supplies both factors of \(\rho/n\) in the replacement mass, and the additive selection error never exceeds \(e^{-t/2}\) on the chosen depth interval.
The second moment therefore retains at least \(\alpha p(h)/2\) below or at the stated cutoff.
Grouping within any admissible family gives the same bound after taking the supremum.
Above the initial depth \(2\log(2(2+r)/\alpha)\), the change of variable contributes a factor four and each of at most \(n2^R\) fixed lists contributes at most \(n\log M\).
The resulting bound is independent of the depth interval, and finite subsums followed by nonnegative integration give the countable assertion of (2).

Strict inequality in (5) permits approximation to the infimum, and the supremum there is monotone in \(v\) even if no optimizing list is chosen measurably in \(t\).
The affine shift by \(\log(1+A)\) in (6) costs at most \(n\log(1+A)/\min(2,c)\) beyond the initial interval.
The omitted-zero trace integral has the stated sign since each \(y>0\) contributes \(\log(M/y)\).
For (7) the first dyadic interval exceeding a given level bounds the geometric sum of all later weights by the displayed multiple of the corresponding supremum of \(b\).
Integration gives summability of the weighted suprema of \(L\), hence \(L=o(t^\beta)\) uniformly on the late intervals.
As \(\beta<1\), subtracting \(e^{-2t}\) then leaves at least half of \(e^{-L(t)}\), also excluding zero leakage there.

The shift \(t-\log M\) preserves the exponent of C1114, including the conditional nature of its torsion-free matrix.
For (8) the displayed pair of bounds in C1114, (2), uses the actual repetitions of C1108 and the exponent \(1-10^{-9}\) before the later search relaxation.
The acyclic copy equations of C482 have identity pivots and preserve the lower bound on positive spectral mass at the same cutoff with row and column sums at most three.
Thus \(n/p_{\mathcal W}(E_s)=O(P^{1-10^{-9}}/\rho)\), and \(2^{-P/2}/9\) is negligible against the exponential lower bound from (3).

For the second test, the Fourier basis identifies each root vector with the identity vector of its coordinate, so bounded spectral approximation gives the trace formula with Haar probability.
The finite sets form a countable family.
In C1378 the tree walk counts at most \(M^{4(k-1)}\) sets of size \(k\), and inserting the alternating cycles costs at most \(2k\) more letters after the \(4(k-1)\) tree steps.
The span bound thus holds for every selected minor, even without the root kernel condition.
A nonzero maximal minor bounds the product of the positive singular values from below off its finite zero set, and its modulus is at most \(M^k\).
These bounds give \(W(q_F)\le W_k\) in the notation of C1375 and C1381 respectively, with zero negative logarithm for a monomial.
The exceptional function in that proof is common to all factors, so only the separate Gaussian tails are multiplied by the number of sets.
Choosing \(b_1C_2^2>5\) makes the sum geometric uniformly for \(M\ge2\), and the countably many rank exceptions have measure zero.

Restriction to the root component preserves orthogonality to its kernel by extension by zero.
Rank zero then forces the root entry to vanish, and disjoint outputs prevent cancellation by other components.
If the root is omitted the error norm alone controls its entry.
For the unrestricted residual, the additional hypothesis ensures that a vector with root entry one has distance at least one from the finite kernel by the rational column test of C1378.
This verifies the two uses of (9) on the same good phases for every \(k\).
The discarded root integrals cost at most \(p_s/2\), giving the lower bound \(p_s^2/(4n)\) on the sum of the good square integrals and hence the factor \(1/(8n)\) in (10).
For polynomially large mass the exceptional parameter is \(O(\log(2+P))\) in either test, and \(k\log(2+P)=o(P)\) uniformly for \(k\le P^{2/3}\).
In the direct product of C1114 before embedding, removing the stated arc leaves the common scalar multiplier at least \((p_s/(4n))^2\).
Every positive rank restriction of the remaining integer matrix has a maximal minor of modulus at least one, reducing the logarithmic cost to \(O(k+\log(2+P))\) and yielding the claimed linear bound.

### Source completeness

I found no missing substantive source or unresolved applicability issue.
I checked the cited passages and the selected project results at their uses, including the determinant convention of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).
C584 gives the stated comparison for a truncated integral, and C1098 and C1362 supply the indicated precedents for the projection and measure calculations.
I relied on the established inputs at the scopes below without repeating their full proofs or auditing their underlying literature anew.
This finding covers C1381 alone and makes no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1381_v1.md#statement) | All hypotheses and conclusions (1)–(10), including both examples and the two cyclic tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1381_v1.md#argument) | Whole proof through the scope discussion, including (11)–(12), all selections, integrations and applications. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) | Coset labels and the diagonal trace calculation. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Threshold comparison on the positive support. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Elimination and sparse circuit size before padding. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finite small spaces, both tail statements and the fresh cyclic factor. |
| [Finding](#finding) | [C1375](../../claims/Yin_C_A1375_v1.md#decision-reviewed-polynomial-information) | Common exceptional function and individual Gaussian tails in (7)–(8). |
| [Finding](#finding) | [C1378](../../claims/Yin_C_A1378_v1.md#decision-reviewed-coset-precision) | Fourier convention, connected sets, minor bounds, walk and root hypothesis. |
| [Finding](#finding) | [C584](../../claims/Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets) | Crossing rank comparison in (6). |
| [Finding](#finding) | [C1098](../../claims/Yin_C_A1098_v1.md#strict-compression-estimates) | Boundary norm identity for a compressed projection. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#statement) | Torsion-free finite circuit family and actual size parameter in C1114. |
| [Finding](#finding) | [C1362](../../claims/Yin_C_A1362_v1.md#accounting-for-different-errors-on-the-same-subspace) | Weighted spectral measure comparison. |

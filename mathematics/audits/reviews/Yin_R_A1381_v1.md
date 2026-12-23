---
author: Yin
---
# Ordered cosets, affiliated coefficients and logarithmic comparison

## Finding

At 2026-12-23T15:02 UTC I independently checked the full statement, argument and examples of [C1425 v1 through its initial decision](../../claims/Yin_C_A1425_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and consulted its mathematical prerequisites at the invoked scope, without proposer discussions, defenses or prior findings on this submission.
The argument establishes the stated conclusions, including the rank condition for passing to the logarithm with zero omitted.
I found no gap requiring correction.

### Analytic checks

For \(0\le X\le Y\) in the logarithmic ring with \(Y^{-1}\) bounded, the positive contraction \(Y^{-1/2}XY^{-1/2}\) has nonpositive logarithm in the summed trace.
Multiplicativity therefore gives \(\ell(X)\le\ell(Y)\) even for an unbounded inverse of \(X\).
In (4) the left Gram comparison costs exactly \(2\ell(E)\), and \(E^2\le I\) gives the upper bound on the column Gram.
Factoring \(I+H\) out of \(I+H+J\) leaves a determinant with the same logarithm as that of \(I+J^{1/2}(I+H)^{-1}J^{1/2}\) by polar decomposition.
This proves the subadditive estimate used for continuity.
For fixed \(\delta>0\) the error term \((1+1/\delta)t\|X-Y\|_2^2\) tends to zero as \(X\to Y\) in \(L^2\), after which \(n\log(1+\delta)\) tends to zero with \(\delta\).

For each row, \(E_i a_e a_e^*E_i\le\varepsilon^{-1}I\) follows by congruence with \(E_i\).
The bounded products still belong to \(M_K\), so their Fourier supports satisfy the same coset tests.
Cancelling the diagonal affiliated unit after taking ranks needs no integrability assumption on the initial coefficients.
For logarithmic coefficients the sum of the row terms \(\mathrm t\log(I+\varepsilon\sum a_ea_e^*)\) tends to zero by domination at one.
Thus (4) removes the regularizer on both sides of the comparison.
The large-\(t\) rank limit has the claimed integrable majorant.
After subtracting the common rank times \(\log t\), the integrals on the positive spectrum decrease to twice the omitted-zero logarithms, including the possible value \(-\infty\).

### Selection and consequences

For the finite Fourier sums, restriction to the generated countable subgroup preserves the regular traces by the right coset decomposition.
The two stacks with identity on the column space satisfy the rectangular hypotheses of C1414 after common scaling.
The order with independent tie breaks is invariant, and projection to the current level kills all strictly earlier levels while preserving the equal-level prediction problem.
Coincident parallel labels always pass or fail the same test, so cancellation does not affect the choices.
The \(L^2\) approximation also works for an uncountable ambient group since each square-summable vector has countable support.
In the scalar case \(Kg_eu=Kg_0u\) is equivalent to \(Kg_e=Kg_0\) without normality.
Full rank then passes from \(B\) to \(A\), and a finite lower bound on \(\ell_G(A)\) gives the claimed logarithmic inverse.

The matching cover bounds rank even for affiliated entries.
After tree normalization the generated subgroup is countable, and its nonsingleton ordered coset orbit is transitive with no endpoints.
Each orbit on the product with the rationals is unbounded in both directions, excluding a common fixed point on the completed line.
The strict Hall case therefore retains a perfect matching of maxima and loses an edge.
Equality on every edge would identify all levels along the tree and then force every generator to fix their common value.
A tight proper set instead splits off a matched square, with both smaller squares still matched.
For normal \(K\), lifted row translations conjugate the coefficients within \(U_K\), and changing coset representatives multiplies them on the right by group units in \(K\).
Both operations preserve logarithmic membership when assumed.
The pulled-back levels are constant on the required cosets, so the same induction applies.

Any nontrivial right-orderable image of the finitely generated label group likewise gives an action with no common fixed point.
Termination yields the stated block groups, and the summed traces add over the blocks.
Translations preserve distinct collected labels in an entry, so the integral coefficient sum cannot grow and the retained scalar remains nonzero.
The scalar lower bounds transfer together with full rank.
In the cyclic example row subtraction leaves pivots \(1,g\), whereas deleting \(g\) leaves two identical nonzero rows, verifying the rank loss.

### Sources and limits

The recorded HS07 inspection covers the finite tracial ring, matrix convention, inverse criterion and multiplicativity needed here.
The definition agrees with C513.
For the comparison in C4 v3, reversing the quotient order makes the largest supported coset least, and a full-rank bounded coefficient annihilates no nonzero element of \(M_K\) by left multiplication.
This matches Linnell's Theorem 4 on the stated normal-subgroup scope.
I found no outstanding source issue at these interfaces.
I used the recorded source inspections without reauditing the original papers or the full proofs behind the accepted prerequisites.
This finding concerns C1425 alone and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1425_v1.md#statement) | Both coefficient settings, scalar and square-integrable extensions, rank and logarithm comparisons, subgroup reduction and limitations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1425_v1.md#argument) | Entire proof, including approximation, regularization, both inductions, integral consequences and the cyclic example. |
| [Finding](#finding) | [C1418](../../claims/Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level deletion, tree normalization, matching at column maxima, splitting and vertex cover. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#distances) | Rectangular stack and invariant random order in the distance formula (1). |
| [Finding](#finding) | [HS07, U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring and units, summed matrix trace, membership and multiplicativity. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Logarithmic ring and omitted-zero convention. |
| [Finding](#finding) | [C4 v3](../../claims/Yin_C_A0004_v3.md#ordered-quotient-source) | Scope of Linnell's scalar injectivity criterion for comparison. |

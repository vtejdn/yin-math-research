---
author: Yin
---
# Independent review of the single stabilizer matrix after two-column cancellation

## Finding

At 2026-12-23T17:02 UTC an isolated agent for Yin independently checked the full [C1448 v1 proposal](../../claims/Yin_C_A1448_v1.md#decision-initial) of 2026-12-23T16:59 UTC.
The reviewer had no role in developing the argument and received the proposal and its mathematical prerequisites without development discussions, defenses or prior findings on the submission.
The statement and proof pass at the stated scope, including the integral and sign conclusions.

### Rank and termination

The finite coset sums in C1446 remain direct for affiliated coefficients because a common left cutoff makes the coefficients bounded and then their Fourier supports are disjoint.
Each nonzero \(d_i(x)\) is a unit under either the division hypothesis or its scalar integer rank test, by faithfulness and finiteness of the trace.
The ordered scalar comparison at the first point, or at \(K\) for the zero row, thus gives both \(p_i\) as affiliated units.
The difference \(c_2p_2^{-1}-c_1p_1^{-1}\) is unchanged by a common subtraction.
It vanishes at exhaustion, and at separation the last comparison of C1446 applies with coefficients \(-\lambda_1,\lambda_2\).
Its row cutoff and rank argument require only \(d_1(x),d_2(x)\) and \(\lambda_2-\lambda_1\) to be units at the last comparison.
The Schur complement at \(p_1\) is \((c_2p_2^{-1}-c_1p_1^{-1})p_2\).

Strict increase of each \(f_i\) makes the next point smaller and makes \(P\) upper triangular for every choice of columns.
At equality both active coefficients are nonzero, so each subtraction uses a distinct point common to both reachable sets, hence also to both larger sets in C1446.
The bottom row operation using the actual left multipliers clears the first \(h\) entries, and the penultimate row already vanishes there.
Eliminating the upper right block with \(P^{-1}\) and scaling the two remaining columns on the right leaves rows \((1,1)\) and \((\lambda_1,\lambda_2)\).
These affiliated operations preserve rank, giving (5) even for \(h=0\).
An integer rank for \(T\) forces the scalar difference to have rank zero or one, which justifies each successive test without presupposing the outcome.

### Determinants and inverses

At a site \(g\) every retained displacement \(s\) in the last two columns satisfies \(Ksg\le f_i(x)g\), and every displacement in \(P_0\) gives equality at level \(Kg\).
Thus equal-level deletion leaves \(T\) times a diagonal unitary.
The subgroup trace agrees on this matrix after removing that unitary.
Full rank of \(T\) forces full rank of \(W\) by the regularized comparison.
Subtracting \((h+2)\log t\) gives limits twice the respective logarithms by decreasing convergence on the squared singular spectrum.
If \(\ell_K(T)=-\infty\), boundedness of the matrices makes (1) automatic.

Otherwise \(W^{-1}\) is logarithmic.
The same invertible bottom row operation sends \(P_0\) to \(\binom{P}{0_{2\times h}}\) and each higher coefficient column to one supported in its first \(h\) coordinates.
Solving there over \(U_K\), undoing the operation and multiplying representatives on the right yields \(U-U_{\le}=P_0 Z\).
The identity \(W^{-1}P_0=\binom{I_h}{0}\) now places \(Z\) in the logarithmic ring because \(U-U_{\le}\) is bounded.
This avoids any integrability assumption on \(P^{-1}\).
The resulting column shear and the bounded row shears have logarithm zero by sign conjugation and multiplicativity.
The resulting block lower triangular matrix has diagonal blocks \(P\) and \(\operatorname{diag}(u_x,1)A\).
The bounded triangular identity with summed traces adds the diagonal logarithms even if a diagonal determinant vanishes, proving (1) and the finiteness assertion.
For \(h=0\) there are no higher terms or earlier block.

At rank one deletion to \(p_i\) preserves rank, giving (2) by the regularized comparison and the scalar bound at \(K\), whose right side may be \(-\infty\).
The pivot and, at full rank, the scalar Schur complement have inverses in the division closure by actual affiliated invertibility.
The finite bound supplies logarithmic membership for the chosen inverse by the inverse criterion.
At rank one the embedded pivot inverse is an inner inverse because the residual Schur complement vanishes.
The projection construction in C1420 works in \(D_G\) alone or in its intersection with \(\mathscr L_G\), since the auxiliary positive matrices have successive pivots at least one with bounded inverses.
This also gives the Moore–Penrose inverse.

### Integral bounds and sources

Changing representatives preserves the updated row and acts on the test by group unitaries.
At comparison \(j\) a move from a preceding point adds at most two letters, giving length bounds \(2j\) for the row and \(2j+1\) for the position.
Thus a test term uses at most \(2(b+1)+1+2(b+1)+1=4b+6\) letters.
Distinct positions within each column type count each term at most once per translated row, giving the stated mass bound, also when \(b=0\).
The smaller coefficient norm is at least one, so bounding the \(h\le b\) costs by its logarithm gives (4).
For trivial \(K\) the squared product of the positive singular values equals the squared Hilbert–Schmidt norm of the exterior power of degree equal to the rank, a positive integer for a nonzero integral test.
The zero test has omitted-zero logarithm zero.
One sign among the \(d_i(x_j)\) per subtraction suffices, with no sign required at separation.

The cited interfaces cover the argument.
The translated rows in C1447 supply the construction only, so no countability or random order hypothesis from its estimates is needed.
I used the recorded HS07 source inspections at the indicated scopes without re-auditing the original paper.
I found no missing substantive source input.
This review covers neither unconditional termination nor completion of a broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1448_v1.md#statement) | All rank hypotheses, termination bounds, determinant and inverse conclusions, integral tests and signs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1448_v1.md#argument) | Whole proof, including (5), (6), the logarithmic shear, test sizes and boundary cases. |
| [Finding](#finding) | [C1446](../../claims/Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) | Coset module, descent, shared points and final rank comparison with the tested units. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Ordered scalar and equal-level comparisons, rank and logarithm limits. |
| [Finding](#finding) | [HS07 logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Matrix membership, inverse criterion and multiplicativity. |
| [Finding](#finding) | [HS07 triangular formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded diagonal blocks and summed trace weights, allowing zero determinants. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant of a block shear in the logarithmic ring. |
| [Finding](#finding) | [C1420](../../claims/Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank deletion, projections and relative inverse from a selected minor. |
| [Finding](#finding) | [C1447](../../claims/Yin_C_A1447_v1.md#rows-and-columns) | Translated coefficient construction only. |

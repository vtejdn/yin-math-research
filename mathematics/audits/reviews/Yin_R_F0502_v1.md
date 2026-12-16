---
author: Yin
---

# Common directions for disjoint tests on ordered neighbor samples

## Finding

At 2026-12-16T01:26 UTC an isolated Codex reviewer for Yin checked the full statement and proof of [the common direction claim](../../claims/Yin_C_F0498_v1.md#statement) in its 2026-12-16T01:25 candidate revision.
The reviewer took no part in development and received the candidate, its mathematical interfaces, the Task scope and applicable rules, with no earlier verdict, development discussion or proposer defense.
The proof is valid for all sufficiently large \(n\) along each stated sequence \(b_n\).
This finding covers the intermediate claim only.

For each qualifying word of tuple values one can fix a witness before sampling the unused list entries, since the word space is finite.
Conditional on the selected values, all \(k(M-1)\) unused entries remain independent and each avoids weakness with probability at least \(1-\beta\).
This argument allows repeated values in the lists.
With \(\beta=1/(2M)\), the logarithm of the expected number of qualifying index words with all these exclusions is at least \(k(\log M-A-1)\).
Removing Hamming balls costs at most \(k(\log 2+\tfrac14\log M)\) in the logarithm, leaving more than enough words for the stated selection.
At each changed index the two exchanged factors have ratios at most \(e^{-100}\) each, with nonzero denominators on the diagonal.
After diagonal normalization the off-diagonal row sum is at most \((\lceil e^k\rceil-1)e^{-50k}<1\).
For an integer degree bound \(D\), the logarithm of the evaluation rank is at most \(\log\binom{h+DkM}{h}=o(k)\) since \(D,M\) are fixed and \(h/k\to0\).
This contradicts the full rank of the matrix of order \(\lceil e^k\rceil\).

For each fixed selection, disjoint packets give independent draws under replacement, even at one center.
Returning to the prescribed injections costs \(\exp(O_c(b_n^2))\) in total, since each center contributes \(O_c(b_n^2/n)\) to the logarithm.
Combining the density bound with the choices of tests and positions gives a log failure bound of
\[
 k\big(-A+s\log(K/c)+2\log(2)/\delta+o(1)\big).
\]
Thus one can use \(c'=2\delta\) with \(A\) sufficiently large.
The event covers outcome-dependent choices of positions, matrices and radius for the prescribed grouping.
In the ordered grid model conditioning on degrees alone gives the required independent uniform injections on the rows in use.
Further conditioning on an arbitrary event of the marked sets could change that law.

The polynomial pair has degree at most \(2d\) in \(2nd^2+1\) real variables.
For invertible matrices and \(R>0\), both polynomials are positive and \(Q/P=e^{100}sR^2\operatorname{Tr}Z^{-1}\).
The witness in (1) forces \(Q/P\ge e^{100}\).
Weakness gives \(Q/P>e^{-100}\), so \(\operatorname{Tr}Z^{-1}\le d/\lambda_{\min}(Z)\) yields the asserted bound on the least eigenvalue.
Its unit eigenvector works at every position, including repeated leaves.

For any stacked row \(r\), replacing row \(i\) of \(H\) by \(r\) multiplies its determinant by \((rH^{-1})_i\), by multilinearity.
Maximality therefore bounds every such coefficient by one in modulus.
The inequality \(1\le\max_i\|H^{-1}e_i\|\sqrt d\,\|Hx\|\) gives the claimed column length and normalization loss.
There are at most \(sd(sd)^d\) patterns of ordered rows, column and unused position, including when \(d=1\).
Fixing a frequent pattern and then the other \(d\) tuple entries leaves at least \(\beta n/(sd(sd)^d)\) distinct values at the free position with the same normalized column.
For that fixed vector each of the at most \(N^d\) ordered bases from the common list gives just one coefficient vector.
The fraction is independent of \(n\), as required for a selectable observation set of ordinary sites in the partial observation claim.

The cited product argument supplies the method and the two application statements specify the sampling and size conventions.
Their full conclusions are unnecessary here.
The remaining steps are elementary calculations, with no unresolved source dependency found.
This review does not establish a downstream application or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0498_v1.md#statement) | Sampling hypotheses, uniform implication, constants, inverse column and finite list refinement. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0498_v1.md#words) | Complete proof from the constant-density list estimate through the common direction. |
| [Finding](#finding) | [Samples](../../claims/Yin_C_F0498_v1.md#samples) | Replacement, conditioning, choices and both polynomial comparisons. |
| [Finding](#finding) | [Direction](../../claims/Yin_C_F0498_v1.md#direction) | Determinant, column bound, pattern and distinct leaves. |
| [Finding](#finding) | [Ordered grids](../../claims/Yin_C_F0497_v1.md#statement) | Degree conditioning and fixed disjoint packet positions only. |
| [Finding](#finding) | [Partial observations](../../claims/Yin_C_F0495_v1.md#statement) | Fixed positive fraction required of the observation set only. |
| [Finding](#finding) | [Separated products](../../claims/Yin_C_F0491_v1.md#rank) | Comparison of product evaluations and monomial rank bound only. |

---
author: Yin
---
# Recovery from weighted traces and loss of finite rank on a cyclic subgroup

## Finding

At 2026-12-23T03:10 UTC an isolated agent who had no role in developing the proof reviewed the entire [candidate of 2026-12-23T03:08 UTC](../../claims/Yin_C_A1353_v1.md#decision-initial).
The agent read the statement and argument, then checked the relevant Task contract and the cited mathematical interfaces without receiving development discussions, defenses or prior review conclusions.
All four assertions and the integer example hold at their stated scope.

With the ordinary trace, the diagonal entry at \(x\) uses the row \(ax\) and column \(bx\) of \(F\).
These are also the indices for conjugation by \(\rho_{x^{-1}}\) at \((a,b)\).
The absolute norm sum is bounded by \(\|w\|_1\|F\|_p\) for each of the three norms, and each summand respects multiplication on either side by the commutant.
Writing \(q=2d e^{-2t}\), the strict bound gives \(q<1/(2d)\le1/2\), including \(d=1\).
Thus the part away from the identity has map norm at most \(\theta\le q/(1-q)<1\).
The triangle inequalities give (2), and multiplying the partial inverse series through degree \(n\) leaves an error bounded by \(\theta^{n+1}\) on trace class.

Every orbit \(x\langle s\rangle\) in \(G\) is infinite, so an eigenvector of \(\rho_s\) would have constant modulus on each such orbit and could not be square-summable.
For nonzero \(Y\) of rank \(m\), this forces both the range and the adjoint range to gain at least one dimension on adjoining their translates.
The map into the external direct sum therefore has rank at least \(m+1\) by its kernel, and addition loses at most \(m-1\) dimensions.
This rules out a finite-rank solution of \((I-z\mathcal U)Y=F\) for rank-one \(F\), since \(Y=0\) also fails.
Absolute trace-norm convergence permits shifting the series.
In \((I-z\mathcal U^{-1})H_z\) the negative coefficients cancel and the others are \((1-z^2)z^j\).
Thus both classes are nonzero in the algebraic quotient, where conjugation and its inverse descend.
For each family separately the indicated eigenvalues are injective in \(0<z<1\), giving independence for every finite selection of distinct parameters.

The powers of \(s\) are distinct and \(z^{|j|}\le z^{|s^j|}\) even when word length shortens.
Two finite-rank outputs for the same \(F\) would make \(H_z(F)-F\) finite rank.
This proves the stated bound on exceptional parameters for each \(F\), leaving the general unperturbed case undecided.
On the standard integers the radial series equals \(H_z\), and for the example of a difference of projections the two exponents differ by one at every integer.

For (3), moving the trailing \(\rho_g\) around the trace gives the negative term with \(\rho_gD_w\).
For either series the signed telescoping sums have summable weighted trace norms by \(\sum_{j\in\mathbb Z}|j|z^{|j|}<\infty\).
Right multiplication by \(\rho_s^{-1}\) converts their differences under conjugation into commutators in the marked \(s\) component.
Scaling the original tuple restores the omitted copies of \(F\).
A cycle keeps this output fixed, and every finite-rank tuple on a finite marking has finite-rank boundary.

The cited interfaces suffice for attribution and conventions.
The argument uses neither the range hypothesis of the positive-weight pairing nor the approximation theorem.
The fixed-marking equivalence with the torsion-free question is contextual, with its precise conclusion in the final subsection of the argument in C157.
No prior proof review or further external theorem is needed for these calculations.
This finding covers neither the underlying equivalence proof nor completion of A0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1353_v1.md#decision-initial) | Initial open decision dated 2026-12-23T03:08 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1353_v1.md#statement) | All four assertions with ordinary ranks, weight bounds, separate families and fixed-output quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1353_v1.md#argument) | Whole proof including the rank estimate, algebraic quotient, perturbation, primitives and integer example. |
| [Finding](#finding) | [Weighted pairing](../../claims/Yin_C_A1352_v1.md#the-weighted-pairing) | Contrast with the positive exponential weight under its range restriction. |
| [Finding](#finding) | [Commutator equation](../../claims/Yin_C_A1057_v1.md#the-commutator-equation) | Right multiplication and finite-marking boundary convention. |
| [Finding](#finding) | [Fixed marking](../../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking) | Rank-one boundary formulation for context. |
| [Finding](#finding) | [Exclusion](../../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) | Location and scope of the torsion-free equivalence only. |
| [Finding](#finding) | [Original contract](../../tasks/Yin_T_A0001_v1.md#contract) | Comparison with the full kernel-dimension question only. |

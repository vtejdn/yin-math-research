---
author: Yin
---
# Independent review of cancellation on ordered cosets

## Finding

At 2026-12-23T16:53 UTC I found the full statement and argument of [C1446 v1 through its initial decision](../../claims/Yin_C_A1446_v1.md#decision-initial) correct, including the two termination tests and the matrix consequences.
I reviewed this proposal for Yin as a separate agent with no part in its development.
I received the fixed proposal, access to the mathematical inputs at their invoked scope and the applicable rules.
I consulted no development discussion, author defense or prior finding on this proposal.

### Division and descent

The subgroup representation on each right coset preserves spectral laws.
The inverse-closed intersection argument in C373 v3 works over \(k\) because \(D_G\cap U_K\) contains \(kK\) and contains the actual inverse of each of its \(U_K\)-units.
The common left multiplier in the proof is an affiliated unit and bounds every resulting coefficient by one.
Their translates have disjoint Fourier supports at distinct cosets, proving uniqueness.
The factor \(u_x s u_{xs}^{-1}\) multiplies the coefficient on its right in \(D_K\).

The minimum defining \(f_i^{-1}(y)\) attains equality for one letter and gives an upper bound \(y\) after every letter acts.
A maximizing letter at the smaller of two points proves strict increase.
All ties in \(d_i(x)\) contribute distinct group elements of \(K\).
The division ring hypothesis therefore gives a unit at the top coset of \(u_xp_i\), exactly the scalar hypothesis needed in C1425 for full rank.

The updated coefficient at \(f_i(x)\) is \(v_i-a_i d_i(x)=0\), and no term above it occurs.
Since at least one index is active, a zero sum of leading coefficients needs at least two active indices.
For each index the pulled-back support stays in \(R_i\), since a new lower term pulls back to \(xst^{-1}<x\) for a minimizing letter \(t\).
The same multiplier is in \(H_i\), and the starting points have the form \(y s_i^{-1}(s_i t^{-1})\).
Thus the zero sums use distinct, strictly decreasing common points.
Only a final nonzero sum can require one more step.
This includes the empty initial support and the single fraction case.
No conclusion requires either test once the calculation has terminated.

### Comparison at the final point

Right multiplication by \(p_i^{-1}\) makes the change in each fraction exactly \(-a_i u_x\).
This gives zero at exhaustion and gives (7) with the updated numerators at a nonzero output.
The sign in the last column of \(T\) then makes its Schur complement \(S\).

For a top row the displacement \(s\) tests \(xs\le f_i(x)\) individually, with equality giving precisely \(u_x^{-1}d_i(x)u_{f_i(x)}\).
The negative ones also survive.
For a bottom row displacement \(h u_y\), \(h\in K\), the row level at site \(h u_y g\) is \(y g\).
It is strictly below \(f_i(x)g\) for every residual term and equals \(xg\) for the final diagonal term.
Multiplication by \(E\) changes only the bottom coefficients within these same cosets.
In particular no invariance of \(xs\) under replacing \(s\) by \(hs\) is used.

Writing \(F=\operatorname{diag}(I_n,E)\), equality deletion on the bounded matrix \(FT\) gives \(FT_0\).
The \(L^2\) approximation in C1425 applies to these Fourier supports.
Passing to ranks and cancelling the affiliated row unit gives \(\operatorname{rk}T\ge\operatorname{rk}T_0\).
Every diagonal entry of the triangular matrix \(T_0\) is invertible, so \(T\) has full rank and the Schur rank identity forces \(S\) to be a unit.
For the logarithmic assertion the local hypotheses cover (1) for every index, including every final \(d_i(x)^{-1}\).
They give logarithmic coefficients by induction, logarithmic pivot inverses by scalar comparison, and
\[
  \Phi_T(t)\ge\Phi_{FT}(t)\ge\Phi_{FT_0}(t)
      \ge\Phi_{T_0}(t)+2\ell_K(E).
\]
The error tends to zero by domination by the integrable logarithm at \(\varepsilon=1\).
Subtracting \((n+1)\log t\) gives decreasing limits \(2\ell_G\) at full rank.
The triangular side is finite, and the shears eliminating the pivots have logarithm zero by sign conjugation.
This proves (2) with finite terms and gives logarithmic membership of \(S^{-1}\).

### Matrices and source scope

In (3) the remaining pivot is \(Sq\), so both denominator logarithms cancel in (4).
When \(K=1\) and the nonzero coefficients of \(p,q\) are signs, (1) preserves integrality and gives \(|a|\ge1\) at nonzero output for an integral matrix.
At zero output \(p\) has the rank of the whole matrix and its scalar lower bound passes to the matrix by the two Gram comparisons.
The sign assertion concerns terminating calculations.
A zero entry leaves either a single polynomial or a signed product after a nonzero pivot, with the zero matrix covered by the empty minor.

The order of the factors in (6) follows from \((g^{-1}p_i)^{-1}=p_i^{-1}g\).
The diagonal block or the whole square supplies the required minor, according as the Schur complement vanishes or is a unit.
The inverse entries come from scalar inversions and ring operations.
For the support formulas in C1420 one can use \(D_G\) alone or \(D_G\cap\mathscr L_G\), since both are closed under adjoints and all pivots in the positive auxiliary matrices are at least one with bounded inverses.
The relative inverse controls the negative logarithm on the positive spectrum by reciprocal singular values.
Permutations and adjoints preserve these conclusions.
C516 applies with group \(K\) and field \(k\) since the regular closure contains the division closure.

I found the source coverage adequate for these uses.
I checked the cited arguments at the interfaces below, including the [equal-level comparison](../../claims/Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels) and its [distance formula](../../claims/Yin_C_A1414_v1.md#distances) for finite Fourier sums.
I used the existing source inspection of Haagerup and Schultz for the finite tracial logarithmic ring and multiplicativity, without a new audit of the original paper.
This finding covers C1446 only and makes no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1446_v1.md#statement) | All hypotheses, termination bounds, both outputs, logarithmic conditions and matrix cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1446_v1.md#argument) | Whole proof through (8) and the matrix deductions, including signs, zero entries and the determinant class implication. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Scalar comparison without normality, \(L^2\) approximation, (4)–(5) and the two spectral limits. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusion, preservation of spectral laws and containment argument over the selected field. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Summed matrix logarithms and the shear computation. |
| [Finding](#finding) | [HS07, U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, matrix membership, unit criterion and multiplicativity. |
| [Finding](#finding) | [C1420](../../claims/Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Equal-rank submatrix estimate, inner inverse, support projections and relative inverse formulas. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Estimate (1) from group-ring determinant class to positive logarithmic integrability in the regular closure. |
| [Finding](#finding) | [C1423](../../claims/Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Earlier bordered comparison in (6) as precedent only. |

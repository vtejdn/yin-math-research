---
author: Yin
---
# Independent review of the first output and the clock application

## Finding

At 2026-12-30T23:39 UTC an isolated agent working for Yin reviewed the entire statement and argument of [C2630 v1](../../claims/Yin_C_A2630_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematical inputs listed below without prior findings on this argument, development discussions or author defenses.
I find the rank alternatives, determinant bounds and clock calculation valid with the pivot conditions stated in the argument.
In particular (5) concerns \(P\ne0\), and the exclusion of unbounded \(s\beta\) uses the uniform lower bound supplied by the specified triangular pivot or another uniform control of its cost.
Finiteness of \(\ell(K_0)\) for each system alone gives no such uniform control.

### Detection and elimination

Left multiplication by \(S D\) sends \(w_j S^j\) to \(\alpha(Dw_j)S^{j+1}\).
The proposed shear therefore subtracts zero in the first column and leaves \(L X^d\) in the second block since the geometric sum telescopes on the right.
After the row shift, \(h-d\ge1\) even at \(d=r-1\).
The constant Schur complement is \(-S^{-d}LX^dR=-\alpha^{-d}(c_d)\), also for the empty shear at \(d=0\).
Integral rank and nonvanishing give full support on both sides.
The finite pivot logarithms put all coefficient operations and elimination shears in the logarithmic ring.
For finite \(\ell(c_d)\) the constant matrix is a unit there, so C513 (2) applies with the summed trace and restoring the auxiliary pivot adds \(\ell(K_0)\).
Even at \(\ell(c_d)=-\infty\), the common left multiplier is an affiliated unit and makes each coefficient bounded by the inequality \(A_iA_i^*\le I+\sum_j A_jA_j^*\).
The diagonal blocks of every interval matrix are conjugates of the cleared injective constant.
Successive solution gives rank increments equal to the full block size in C509 (1), proving injectivity independently of the logarithmic estimate.

For vanishing outputs the semilinear map sends \(w_i u\) to \(w_{i+1}\alpha(u)\).
Thus the first equality of consecutive column modules makes the earlier module invariant, including when \(R=0\).
Otherwise \(r\) strict increases of integer trace dimension exhaust the ambient dimension.
The image projections in C453 justify both this exhaustion and surjectivity of the injective restriction of \(I-X\) to the extended module over \(G\).
Indeed its image is a submodule of equal dimension represented by a subprojection, so faithfulness forces equality.
Since \(R\) lands there and \(L\) kills it, the last Schur complement is \(S^h a\).
For \(a\ne0\) it has rank one and logarithm \(\mathcal P(a)\), possibly \(-\infty\).
For \(a=0\) the nullity is one and deleting the indicated external row and column leaves an injective square of the same rank as \(M\), with logarithm \(\ell(K_0)+\ell(I-X)\).
The equal-rank comparison in C509 bounds the positive small singular mass of \(M\) by that of this square.
Integration up to a common norm bound gives (4) since \(\ell(I-X)\ge0\) and \(\mathcal P(0)=0\).

### Integral tests

Applying the given systems in order introduces pivots \(K,I\) or their selected copies, with the earlier variables entering only below the diagonal.
Conjugating a system conjugates its Schur complement and preserves integral coefficient cost.
This realizes the recurrence, including the separate input columns of \(W_j\), with at most \(r-1\) iterations per column.
The number of copies is bounded in terms of the starting sizes and \(r\), independently of the delay.
Eliminating the triangular pivot shifts the rank by its order, including for rectangular systems, which can also be padded by zeros.
When \(G\) is torsion-free a noninteger rank over \(J\) thus meets the failure hypothesis of C1114, whose tail implies divergence on a possibly different torsion-free group.
For a full-rank scalar the enlarged square is injective and its logarithm is \(\ell(K_u)+\ell(u)\) even for an infinite negative part.
The stated norm estimate bounds the subtracted pivot logarithm from above, as needed for a lower bound.
The resulting tests need not reduce matrix size.

### Clock and scope

The row shift cancels \(S^{1-m}\) in C2619, leaving five blocks of size three and the required delay for \(m\ge16\).
On the measured input \(R\Pi_0\), each successive column lies in the corresponding time projection.
The last output after shifting back is the injective product in C2619 (4), so no earlier column can kill any part of \(\Pi_0\).
Right multiplication by a unitary preserves the ranges.
Their orthogonality and the integral in C2619 (1) give precisely \(2j/((2m-1)(2m)(2m+1))\) for the first \(j\) columns through \(j=m\).
These ranks concern the selected measured inputs only.
With a final identity the raw marks select times zero and \(m-1\) there, and dropping the last instruction from the upper row preserves its action there.

For the integral replacement the selector system and its pivot lie in the clock subgroup, so their ranks and logarithms can be computed in the clock by subgroup inclusion.
For \(P\ne0\) the integer rank calculation of C2623 gives rank one by elimination, and the injective integral square has nonnegative logarithm.
Thus \(\ell(P)\ge-\ell(K_P)\), and \(c_0=5QP\) has logarithm \(\log 5+2\ell(P)\) by conjugation and multiplicativity.
Only this scalar needs full rank for the first-output proof.
For \(P=0\) the triangular system instead contributes at least \(\ell(K_0)\).
The two selector pivots in the stated triangular case contribute \(2\ell(K_P)\ge0\), covering the cost in (5).
Adding rows on the same columns increases the Gram operator, and regularization preserves the logarithmic comparison.
Elimination at the identity gives twice the rectangular logarithm for the enlarged square.
Under the resulting nonnegative bound, C448 (4) and injectivity give \(s\beta\) at most the negative logarithmic integral in absolute value, hence at most the uniformly bounded positive part.

I found no missing direct source for these steps.
I checked the cited mathematical interfaces at their uses and took the underlying project results as inputs without reauditing their external sources or transitive proofs.
C2622 and C2620 only delimit the scope.
General replacements involving other \(S\)-powers and the full torsion-free questions of A0006 remain outside this finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2630 statement](../../claims/Yin_C_A2630_v1.md#statement) | All assumptions, alternatives, bounds and application scope. |
| [Finding](#finding) | [C2630 argument](../../claims/Yin_C_A2630_v1.md#argument) | Whole argument including the integral costs and the clock application. |
| [Finding](#finding) | [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Units, elimination, common multiplier and inequality (2). |
| [Finding](#finding) | [C509 statement](../../claims/Yin_C_A0509_v1.md#statement) | Interval coefficients and full-rank limit in (1). |
| [Finding](#finding) | [C509 comparison](../../claims/Yin_C_A0509_v1.md#stabilization-and-iteration) | Equal-rank submatrix estimate after deletion. |
| [Finding](#finding) | [C453 conventions](../../claims/Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Affiliated images, dimension and subgroup inclusion. |
| [Finding](#finding) | [C1114 implication](../../claims/Yin_C_A1114_v1.md#statement) | Torsion-free consequence of a noninteger integral rank. |
| [Finding](#finding) | [C2619 events](../../claims/Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums) | Time shifts, mark selection and event traces. |
| [Finding](#finding) | [C2619 product](../../claims/Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) | Square before the extra rows, selected action and injectivity of (4). |
| [Finding](#finding) | [C2623 clock](../../claims/Yin_C_A2623_v1.md#the-value-of-the-stack-and-integrality-of-its-systems) | Integral ranks and logarithmic sign on the clock. |
| [Finding](#finding) | [C2623 rows](../../claims/Yin_C_A2623_v1.md#keeping-a-square-submatrix) | Gram comparison and square enlargement. |
| [Finding](#finding) | [C448 threshold](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Dimension bound (4) for small inputs. |
| [Finding](#finding) | [C2622 statement](../../claims/Yin_C_A2622_v1.md#statement) | Scope comparison only for the infinite-support coefficient. |
| [Finding](#finding) | [C2620 intervals](../../claims/Yin_C_A2620_v1.md#one-operator-on-the-intervals) | Scope comparison only for the interval construction. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and reach of the two lower-bound questions only. |

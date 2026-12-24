---
author: Yin
---

# Effective determinant tests for free group expressions

## Finding

At 2026-12-24T19:01 UTC I independently checked the full statement and argument of [C1744 v1 through its initial decision](../../claims/Yin_C_A1744_v1.md#decision-initial) for Yin.
I worked in a separate agent context with no role in the development, using the fixed proposal and then its cited mathematical inputs at the scopes below.
I received no development discussion, defense or earlier review of this proposal.
I find the argument valid subject to separate acceptance of the unchanged quotient (1) of C1743, supplied through its initial decision.

### Resolvents and determinants

Right translation from the neighbor \(b\) to the root sends the deleted return edge to the edge labeled \(\bar b\).
Thus the resolvent compression contributes \(A_b^*H_{\bar b}A_b\) in precisely that order.
The negative imaginary part of a compressed resolvent is strictly positive since its quadratic form on a root vector is \(y\) times the squared norm of the resolvent applied to that vector.
For the proposed row \(R\) the defect \(I-RR^*\) equals \(yQ_a^{-1/2}H_aH_a^*Q_a^{-1/2}>0\).
The column has the corresponding defect with \(\widetilde H_a^*\widetilde H_a\).
The inverse difference identity places these contractions on opposite sides of the diagonal differences, so even a single nonzero maximal difference is impossible.

Eliminating the second endpoint of \(K_b\) gives \(D\) with positive imaginary part.
At \(t=1/z\) the formal inverse series converge near infinity by the norm bounds on the tree compressions.
The \(d\) determinants of size \(2m\) and \(2d-1\) powers of a determinant of size \(m\) leave exactly \(z^m\) in passing from C1743 to (3).
This matches the summed spectral mass in the logarithm expansion, including \(d=0\) where the quotient is \(\det D\).
Both sides are holomorphic throughout the upper half-plane.
The modulus gives the full determinant by normal functional calculus.
For the selfadjoint doubling, the half factor in the logarithm cancels the two identical block laws, including their equal zero masses for square \(B\).
Monotone convergence from a common upper bound gives the square of the full determinant even at a singular limit.

### Borders, rank and zero mass

The HS07 ring and product formulas apply on each matrix amplification after raising the normalized determinant to the matrix size.
The shear and its inverse are conjugate and their determinants multiply to one, proving (4) even for a singular Schur complement.
The triangular inverse has first-to-last entry \(b_2\cdots b_{j-1}\), equal to one for \(j=2\), so subtraction restores the intended sign and letter order.
C1740 gives an integrable negative logarithm for each injective polynomial pivot by any sufficiently small positive inverse moment.
No coefficient-uniform estimate is needed.
The auxiliary systems for products have triangular combined pivot, and each new inverse requires invertibility of the whole polynomial border exactly on the previous domain.
Consequently the recursive domain tests retain every inner restriction, and the same construction puts the inverse of each invertible output in the logarithmic ring.

The free division closure contains inverse letters and is stable under adjoints.
Elimination preserves affiliated rank and selects a nonsingular submatrix of that size, with the empty choice at rank zero.
A kernel basis \(V\) has full column rank, so \(V^*V\) has full rank and its inverse belongs to the division ring.
The resulting selfadjoint idempotent is bounded and lies under the kernel projection with equal trace \(n-r\).
Thus \(H+E\) replaces exactly the zero spectrum by one.
Both \(H+E\) and its inverse are rational evaluations in the logarithmic ring, so both parts of \(\log(H+E)\) are integrable.
This argument only needs a basis at each parameter value.
Removing \(s^{n-r}\) and using the integrable upper bound \(\log(1+H)\) proves (5), giving one for \(P=0\) and requiring no correction at full column rank.

### Effectivity and sources

For fixed \(s>0\) the bound \(2/s\) on the local logarithmic difference quotients permits differentiation against the finite input trace.
All the determinant graphs use finite real polynomial tests, quantified limits or difference quotients with the other parameters fixed.
Coste's rational elimination therefore applies, and the nonnegative square roots and isolated algebraic inputs give unique algebraic values by the singleton argument.
The tests apply pointwise to arbitrary related coefficients.
Semialgebraicity in new variables under substitution presumes a semialgebraic substitution with its defining constants included.

I found no missing source input at these interfaces.
I used the accepted C1740 and C833 results and the recorded HS07 and Coste source inspections without a new audit of the underlying literature.
This finding covers C1744 and leaves C1743's own assessment and any broader Task completion separate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1744 statement](../../claims/Yin_C_A1744_v1.md#statement) | Entire parameter domain, ranks, both determinant conventions, positive-scale functions and exact comparisons. |
| [Finding](#finding) | [C1744 argument](../../claims/Yin_C_A1744_v1.md#argument) | All four sections, including singular and unbounded cases, empty alphabet and rank endpoints. |
| [Finding](#finding) | [C1743 initial decision](../../claims/Yin_C_A1743_v1.md#decision-initial) | Formula (1) for the selfadjoint affine matrix at infinity, conditional on separate acceptance. |
| [Finding](#finding) | [C1740](../../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Negative moments for injective polynomial pivots over the complex free group algebra. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure, affiliated ranks and rational polynomial borders for the free basis. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion with positive determinant, multiplicativity and summed traces. |
| [Finding](#finding) | [Coste](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Rational quantifier elimination for graphs, derivatives and limits by Theorems 1.9 and 2.6 and the rational coefficient remark. |

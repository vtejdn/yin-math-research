---
author: Yin
---

# Review of the trajectory volume and Brown polynomial bounds

## Finding

At 2026-12-30T21:11 UTC I found the full [statement](../../claims/Yin_C_A2610_v1.md#statement) and [argument](../../claims/Yin_C_A2610_v1.md#argument) of C2610 v1 mathematically sound, including the subtraction of the leading-coefficient heights in (3) and (4).
I was the independent reviewing agent for Yin, outside proof development.
This initial review used the fixed mathematics, the direct inputs below and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) in isolation, without prior findings or proposer discussion.
The claim assumes \(D(G)\) throughout and leaves the general and torsion-free lower-bound questions of that contract open.

### The restriction inequality and the limit

The graph construction of C837 uses only rational group equations for the given expressions, including the two equations for a relative inverse.
Thus each projection used with the height is over the actual rational regular closure.
By padding and clearing denominators, the sign hypothesis gives the determinant class required by C516.
This ensures finite logarithms off zero for the rectangular maps, including the compressions to orthogonal differences.
The polar identifications are bounded and preserve the inherited trace, so the HS07 product and triangular formulas apply on the corresponding supports.

In particular \(V_n\) is invertible onto its affiliated image by the first coordinate.
The induced map from \(E/K\) to \(W_n(E)/W_n(K)\) is invertible as well.
In orthogonal representatives its logarithm is \(L_n(E)-L_n(K)\), since the first diagonal block is \(V_n\) on \(K\).
The coefficient row annihilates \(W_n(K)\), so its remaining block composed with that quotient map equals the restriction of \(B(T)\) to \(E\ominus K\).
C676 (1) therefore gives the stronger lower bound \(b_n(K)-b_n(E)+H(B(T)E)\) for \(\mathcal P(B(T)P_E)\).
This includes zero supports and gives \(b_n(E)\ge H(E)\) with \(B=1\), without invariance of \(E\).
Scaling \(V_n\) by a clearing denominator contributes exactly \(k\log D_n\) on the full domain.

The two overlapping graph conditions in C2607 intersect in the graph of the full trajectory on affiliated columns, even for unbounded \(T\).
Submodularity gives subadditivity of the heights for every allowed \(H\).
Their limiting slope is the infimum and is bounded above by the term at \(n=1\).
For invariant \(E\), \(L_n(E)\) is half the inherited trace of the logarithm of the Gram sum in C1505 (5).
Multiplying the normalized formula by \(\dim_G E\) gives (6), with both sides zero for \(E=0\).
This proves (1), including nonnegativity and the integral case.

### Atoms

For \(d=\deg f>0\), (7) gives a finite lower bound \(-d\beta\) on the limiting inferior of the power logarithms divided by \(j\).
This suffices for C1565 (1).
Factoring \(f(z)-w\) uses the full HS07 logarithm, allowing a value of minus infinity, and the pushforward retains a finite positive logarithmic moment.
Hence (8) holds with precisely the mass \(k\) convention.
The linear primary kernels split by Bézout and have additive dimensions by the isomorphism from their external sum.
Each kernel flag contributes its dimension at its root by triangular Brown additivity.
The sum of these lower bounds exhausts the mass in (8) in the limit, since fixed positive multiplicities only select subsequences of increasing dimensions.

At a transcendental atom the subdivision in C2609 gives a nonzero value tending to zero, hence a nonconstant difference for large \(N\).
Even after deleting every zero, the coefficient of \(\log N\) in the integral upper bound is at most \(k-a((h+1)/2-1)<0\), contradicting the common bound \(-h\beta\).
The kernel flag bound thus gives (2) also at transcendental points.
In the repeated graph system, the successive input coordinates are precisely \((T-\lambda I)^{i-1}x\), and every admissible \(x\) has witnesses.
Appending the first output measures the dimension of this image by rank subtraction, independently of witness multiplicity.
Both matrices have coefficients in \(\mathbb Q(\lambda)G\) with no conjugated parameter, so C476 part 2 applies at each finite exponent.
Reality passes to relative inverses and identifies the singular laws at conjugate shifts, giving conjugation symmetry of the entire measure by uniqueness of the potential.

### The height retained by the kernels

In (9), for \(X=f(T)^l\), the inequality \(XP_{E_j}X^*\le XX^*\) bounds the positive logarithm by spectral tail comparison, uniformly in \(j\) at fixed \(l\).
Each \(D_t\cap\ker F(T)\) is invariant, rational regular and killed by the square-free product, as required by C2294 (7).
The shifts have rank at most \(k\) on the trajectory and norm bounded by the sum of absolute coefficients.
The number of shifts and the reductions of trajectory length are bounded for fixed \(f,l\).
On each primary summand all other factors act invertibly by Bézout, so its losses of dimension telescope to its initial dimension even for unequal \(s_i\).
This gives (10) with no orthogonality assumption on the summands.

Inside \(E_l\) the individual linear kernel flags already account for its total dimension.
Their masses are equal within each orbit at exponent \(ls_i\), so (6) subtracts exactly the orbit averages of \(\log^+|\lambda|\) weighted by the primary dimensions.
In (9) one can now take the lower limit in \(j\) after division by \(jd\), then increase \(l\).
The factor \(d\) returns on dividing (7) by \(j\), yielding (11).
Separately, padding the row of \(f^l\) to arbitrary \(n\ge ld\) leaves its full-domain logarithm fixed, giving \(A_f(Z(f))\le\beta\) after the two successive limits.
Finite orbit unions suffice for exhaustion since the summands are nonnegative.

For nonconstant \(q\), \(q^mF_S\) has the same zero set \(S\) for every \(m\), and its degree divided by \(m\) tends to \(\deg q\).
Equation (8) gives absolute integrability off the respective zeros by the finite positive moment, justifying both removal of the fixed term and dominated convergence over the increasing orbit unions.
Constants have nonnegative logarithm, covering empty \(S\) as well.
At zero cost every positive-mass orbit has monic primitive polynomial, and the normalized continuous part when present satisfies C2609 (1), including its symmetry and moment hypotheses.
The nilpotent example has just one nonzero singular value \(1/2\) and a bounded common denominator, as claimed.

### Source scope

I found the direct source coverage sufficient.
I used the recorded HS07 author-edition inspections of Propositions 2.5–2.6, Theorem 2.7 and Proposition 2.24, including the [invariant corner formula](../literature/HS07/Yin_U002.md#invariant-corners).
I checked their hypotheses and trace conventions and the indicated uses of the fixed project results.
This review does not independently audit the original HS07 proofs or the transitive proofs of those project inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2610_v1.md#statement) | All quantifiers, (1)–(4), finiteness, denominator and zero-cost consequences and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2610_v1.md#argument) | Whole proof through (5)–(11), all direct interfaces, successive limits and orbit exhaustion. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Condition 2, submodularity and integral restriction bounds. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails on rational regular matrices off zero. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated subspaces, rational graph equations and ranks of projected solutions. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Gram limit (5) in invariant corners and positive spectral comparison. |
| [Finding](#finding) | [C1565](../../claims/Yin_C_A1565_v1.md#decision-reviewed-power-masses) | Power criterion (1), polynomial pushforward, kernel splitting and removing finite zero sets. |
| [Finding](#finding) | [C2294](../../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Simple-factor estimate (7) and the filtration applied with unequal exponents. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 2 for both ranks at every embedding of the number field. |
| [Finding](#finding) | [C2607](../../claims/Yin_C_A2607_v1.md#decision-reviewed-trajectory-costs) | Overlapping trajectory constraints and subadditivity. |
| [Finding](#finding) | [C2609](../../claims/Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Subdivision at a transcendental point and normalized scalar tests. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring and determinant products on identified supports. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness, triangular determinants and Brown additivity with inherited traces. |

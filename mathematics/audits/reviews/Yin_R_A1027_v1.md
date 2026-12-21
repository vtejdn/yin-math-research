---
author: Yin
---

# Independent review of the obstruction to extending a symmetric scale invariant term

## Finding

At 2026-12-21T11:00 UTC I found that the [argument of C1070 v1](../../claims/Yin_C_A1070_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1070_v1.md#statement).
I checked the working file with Git blob hash `16cef6d3c7a987372dc5004a8d06f5497f727cba`.
The obstruction applies even if the extension may lose adjoint symmetry.
This finding concerns the Claim alone.

I reviewed the mathematics for Yin in an isolated agent context and took no part in proof development or repair.
I received the objective, the assigned Claim and its inputs, and the applicable rules.
I formed my initial findings from the mathematics before consulting the assessments and earlier reviews.
I received no proposer discussion, author defense or prior verdict.

### The functional and representation

The specified moments give \(1+1/2+1/2-3=-1\) on \(M\).
I obtained eigenvalues \(3,19\) for the even block's Schur complement, the entry \(1\) for \(xy\), and leading minors \(3,1100,277/4\) for each remaining block.
In the extension step the evaluation matrix on homogeneous polynomials of degree \(d+1\) is a square Vandermonde matrix at \(d+2\) distinct real numbers.
Its Gram matrix is positive definite, and the mixed block uses only degrees at most \(2d+1\).
Thus increasing the common multiplier makes the Schur complement positive definite without changing any earlier moment.
This proves strict positivity for every nonzero complex polynomial.

The unit polynomial has norm one, and compression by its orthogonal projection gives \(pMp=-p\).
The coefficient of \(t^{-2}\) in the image of \(b(1+M)b\) therefore vanishes.
Every word contributing a negative power factors through the rank-one projection, so finite sums and matrix entries retain finite rank.
All the adjoints here act on the polynomial space itself.

### Negative powers and comparison

For the general homomorphism the block from input coefficient \(j\) to output coefficient \(-i-1\) is \(F_{i+j+1}\).
These finite blocks give the quotient dimension in (4), including zero for constant maps and empty sizes.
Transposing the blocks and taking their adjoints gives precisely the matrix for \(F^*\).
The finite-dimensional image splits off orthogonally even before completion, so the kernel of the adjoint has codimension equal to the original rank.
Direct sums split the defining subspaces, nonzero scalar multiples preserve them, and (3) gives ranks \(0,0,1\) on \(x,y,b\).

The lowest exponent among finitely many nonzero squared norms has a strictly positive total coefficient.
Thus no pole can cancel when a comparison witness is evaluated on a Laurent column.
The background inequality forces both \(Z\xi\) and \(TZ\xi\) to be regular for \(\xi\in E_S\).
The observation inequality then forces \(C\xi\) to be regular whenever \(D_0Z\xi\) is regular.
Thus the map induced by \(Z\) into \(E_T/(E_T\cap E_{D_0})\) has kernel contained in \(E_S\cap E_C\).
Its rank is at least the left gain and at most the right gain.
All quotient dimensions are finite by (4).

### Localization and the separating coordinate

I checked [Klep, Scheiderer and Volčič, arXiv 2205.05959v2, Example 3.2, p. 6](../../literature/pdf/KSV23--arxiv-v2.pdf#page=6).
For commuting \(x_1=x,x_2=y\) the double commutator vanishes and the three terms of \(s\) give exactly (1) after multiplication by \(H\).
I also expanded the polynomial identity directly.
No general positivity theorem from the paper enters the argument.

The inverse commutes with the three polynomial square factors, and conjugating \(H=1+x^*x\) by its inverse gives a sum of squares for \(H^{-1}\).
Conjugating the resulting certificate for \(M\) by \(b\) gives \(-b^*b\) without commuting \(b\) through any factor.
Comparison with zero in both directions therefore forces value zero at \(b\) for either normalization.
The first stage of \(A_\infty\) already inverts \(H\), and \(H^*H-I=HH^*-I=2x^2+x^4\) verifies both lower bounds for the extension theorem.

I checked the uses of C1059, C1062 and C1064 against [R1018](Yin_R_A1018_v1.md#finding), [R1020](Yin_R_A1020_v1.md#finding) and [R1022](Yin_R_A1022_v1.md#finding), respectively.
Restoring each initial selector and omitting the later decision reproduced the corresponding reviewed blob hash.
The bounded logarithm formula gives continuity at scale zero for every fixed matrix, including for the character with all generators zero.
Adding the invariant term preserves comparison and normalization and gives value one at \(b\).
Every point continuous at scale zero extends over \(H^{-1}\), so evaluation at \(b\) separates this sum from their entire pointwise closure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1070_v1.md#statement) | Both nonextension assertions, separation from pointwise closures and the general construction for coefficients of finite rank. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1070_v1.md#argument) | Whole proof including strict positivity, representation, quotient dimensions, adjoint symmetry and both comparison inequalities. |
| [Finding](#finding) | [KSV23](../../claims/Yin_C_A1070_v1.md#the-single-denominator) | ArXiv v2, Example 3.2 on p. 6, its commuting specialization and the direct expansion of (1). |
| [Finding](#finding) | [Quadratic comparison](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | Rectangular comparison, empty backgrounds, normalization and pointwise topology. |
| [Finding](#finding) | [Bounded recognition](../../claims/Yin_C_A1059_v1.md#recognition) | Character point and continuity at scale zero of bounded points. |
| [Finding](#finding) | [Scale invariant terms](../../claims/Yin_C_A1062_v1.md#the-limit-at-zero) | Axioms and addition to the continuous character point. |
| [Finding](#finding) | [Localizations](../../claims/Yin_C_A1064_v1.md#definition-of-the-extensions-and-continuity-at-scale-zero) | Adjoining a two-sided inverse and the first stage of the iterated localization. |
| [Finding](#finding) | [Extension theorem](../../claims/Yin_C_A1064_v1.md#the-extension-theorem) | Lower bounds and existence of extension for points continuous at scale zero over the single denominator. |

---
author: Yin
---
# Ordered evaluation of a block determinant with a fixed off-diagonal line

## Finding

At 2026-12-24T02:25 UTC an isolated agent for Yin independently checked the entire [C1548 v1 proposal](../../claims/Yin_C_A1548_v1.md#decision-initial) dated 2026-12-24T02:24 UTC.
The reviewer had no role in developing the proof and received the fixed proposal, access to the necessary mathematical inputs and the applicable rules.
No proposer discussions, defenses or prior findings on the submission entered this review.
Both (1) and (2) pass, including the reversed order and the scalar assertion.
No correction is required.

### Elimination and nullity

The four finite logarithms give units in the logarithmic ring.
Eliminating the first diagonal block leaves \(E(S)(I-vr(S))\) with \(v=E(S)^{-1}D(T)C(T)^{-1}q\).
The two identity pivots in the auxiliary block matrix compare \(I-vr(S)\) and \(1-r(S)v\) after adjoining identity summands of complementary sizes.
The summed trace gives those summands zero logarithm and nullity.
Shears and the invertible factors preserve nullity even for unbounded inverses.
Indeed, inversion on the support identifies the affiliated kernel with the module of the kernel projection, and the polar part of the induced isomorphism equates the two projection traces.

The commutative calculation is legitimate since neither diagonal determinant can vanish identically.
In the term containing \(r(S)v\), the left determinant passes the row \(r(S)\) and the right determinant passes the constant column \(q\).
Their products with the adjacent inverses give the two adjugates in \(S,T\) order.
The two assumed logarithm identities therefore cancel precisely the costs of the diagonal factors, even if the remaining full logarithm is \(-\infty\).
This also covers a zero connecting block.
Simultaneously permuting block rows and columns preserves the determinant and reverses the order of the two variables in this calculation.

### Group substitutions

Infinite order gives the Haar spectral laws.
The scalar circle integral stays finite even for a numerator root on the circle, and boundedness of the positive singular logarithms then gives integrability of each negative part in the two matrix fibers.
The denominators each have logarithm \(\log 2\).
Clearing them on opposite sides preserves the order and yields a nonzero polynomial for \(p\ne0\) by invertibility of the rational substitution.
Its exponents satisfy \(0\le i\le a\) and \(0\le j\le b\), so \(i+(a+1)j\) separates them even when one or both degrees vanish.
The resulting height on the generated subgroup splits via \(\zeta\), of height one.
Translation by the inverse of the lowest group element is unitary and leaves just one nonzero scalar coefficient at height zero.
C513 thus gives a finite lower bound, at least zero before subtracting \((a+b)\log 2\) for Gaussian integer coefficients.
Faithfulness gives injectivity, while \(p=0\) gives the zero scalar of nullity one.
This reasoning needs no block representation for the scalar assertion.

### Sources and limits

The cited inputs suffice.
For C513 I checked the [finite tracial formulation of HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms), including summed traces and zero determinants, and the [regularized submean argument](../../claims/Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) with its [trace derivative](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
I used the recorded source inspection without a new audit of the original paper.
C1519 supplies the scalar circle identity including the boundary case.
For the application in C1544, the first extension maps \(\eta,\delta\) to distinct basis vectors up to permutation, and it embeds in the second extension.
Their subgroup retains that map even though conjugacy forces the two images to coincide in the ambient abelianization.
Factoring \(x\) on the left in \(X=x+2y,\ Y=x+y\) gives \(X^{-1}Y=h(x^{-1}y)=h(\eta)\), and factoring on the right gives \(YX^{-1}=h(yx^{-1})=h(\delta)\).
This checks the indicated pair and fractions only, without assessing the full encoding or either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1548_v1.md#statement) | All hypotheses and conclusions of (1) and (2), either block orientation, both polynomial cases and the scalar specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1548_v1.md#argument) | Whole proof, including affiliated kernel modules, ordered adjugates, circle integrability, denominator costs and the height estimate. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, inversion, shears, subgroup traces and the height zero inequality with scalar constant term. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Scalar logarithmic circle means at all root positions. |
| [Finding](#finding) | [C1544](../../claims/Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | Independent heights on the subgroup generated by the two conjugates and the order of the bounded fractions. |

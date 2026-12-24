---
author: Yin
---
# Scalar test points for a sum of two group elements

## Finding

On 2026-12-24T00:34 UTC I independently checked the full [C1517 proposal](../../claims/Yin_C_A1517_v1.md#decision-initial) dated 2026-12-24T00:32 UTC for Yin.
I had no role in its development.
In an isolated context I received the proposal, [C1516](../../claims/Yin_C_A1516_v1.md#decision-initial) for comparison and access to the mathematical prerequisites.
I saw no development dialogue, defense or earlier assessment of the proof.
I find the scalar and block bounds, the atom assertion and the sharpness at zero proved.

### The one-point estimates

Multiplication by a lift preserves the singular law of a coefficient, and restriction to the subgroup preserves the trace.
Boundedness and finite full logarithm thus give logarithmic units over the kernel.
In the factorization \(X+Y=X(I+X^{-1}Y)\), the quotient degree of \(X^{-1}Y\) has infinite order.
The [binomial estimate](../../claims/Yin_C_A1499_v1.md#induction-and-homogeneous-binomials) uses just the height on this cyclic subgroup and gives \(\ell(X+Y)\ge\ell(X)+\max(0,\ell(Y)-\ell(X))\).
In particular this verifies the center independently of the three-term inequality.
For \(b\ne0\) the extra block has degree one and summed logarithm \(n\log|b|\).
The three distinct degrees and the logarithmic units meet the hypotheses of [C1501 (2)](../../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) with the stated exclusion at index five, [C1503 (1)](../../claims/Yin_C_A1503_v1.md#decision-reviewed-three-term-descent) with the subgroup quantifier, or [C1499 (1)](../../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) for the first selection.
Dividing the minimum by \(n\) gives at least \(\min(0,\log|b|)\), sufficient on each disk of radius \(r>R\) with cost \(\log r\).
Each signed scalar block has logarithm zero, and their sum has norm at most two.

### The sixfold cover

The [second selection](../../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images) fixes the translation and the positions of all three labels independently of \(b\).
For the translated labels the relation \(xyx=y^2\) gives \(yxy^{-2}x=1\).
Thus the [two permutations](../../claims/Yin_C_A1495_v1.md#the-two-permutations) contribute the logarithm of \(\left|A^2B^2C^2(1-B^2/(AC))\right|\) before division by six, whenever the factors are nonzero.
This uses the actual retained matrix, since a minimum over all permutations would not give the needed fixed polynomial.
At \(AC=B^2\ne0\) all three moduli equal one, so the [common power identity](../../claims/Yin_C_A1495_v1.md#when-the-two-contributions-cancel) gives logarithm zero.
At \(b=0\) the nonzero powers of \(x^{-1}y\) have vanishing trace, giving the Haar law and zero binomial logarithm.

With \(B=-b\), the final weights are \(2/3\) at zero and \(1/6\) at each of the roots of \(b^2=\epsilon\eta\).
With \(A=-b\) or \(C=-b\), the weights are \(5/6\) at zero and \(1/6\) at the negative of the other outer coefficient.
The leading coefficient always has modulus one.
Away from the roots only the extra zero weight contributes beyond \(\log|F(b)|/6\), at most \(\log r\) on the disk of radius \(r>2\).
At a root the zero convention and the diameter bound two give a weighted sum at most \(\log 2\).
This checks all sign choices and coincidences in [C1516 (1)](../../claims/Yin_C_A1516_v1.md#statement).

### Exterior, atoms and sharpness

For \(r>R\), [C1505 (6)](../../claims/Yin_C_A1505_v1.md#a-decreasing-determinant-increment) on \(T/r\) forces the Brown mass outside radius \(r\) to vanish.
Letting \(r\) decrease gives the closed norm bound when \(R=\|T\|\).
The difference of the two potentials is harmonic off the containing disk and tends uniformly to zero at infinity by cancellation of the two \(\log|b|\) terms.
On a closed annulus with inner radius \(r>R\), the local circular mean of each kernel equals its central value for circles missing the support and enclosing none of it.
Thus an interior minimum propagates to the boundary.
Sending the outer radius to infinity and then \(r\) down to \(R\) gives the claimed cost even when \(R=1\).
The disk estimates themselves cover the boundary.
Finiteness at every point excludes an atom there, and the right coset decomposition gives the same scalar potentials in any ambient group.

The [definition of \(c_0\)](../../claims/Yin_C_A1513_v1.md#statement) takes the supremum of the deficits at nonzero shifts and then the maximum with zero.
In the infinite cyclic example the two factors \(1-x\) and \(1-x^{-1}\) both have full logarithm zero, so \(b=2\) attains the upper bound \(\log 2\).

### Sources and limits

I found the source support sufficient at the invoked scope.
I used the recorded HS07 author-edition checks for [Lemma 2.3 and Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms), [Theorem 2.7](../literature/HS07/Yin_U002.md#hs07-u002) and [scaling and the circular mean (2.18)](../literature/HS07/Yin_U002.md#powers-and-reciprocals) with the normalized tracial states.
I checked the cited project results at their interfaces, including the fixed marking in [C1495](../../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient).
The review does not re-audit the underlying sources or the full prerequisite proofs, establish the substitution theorem of C1516 or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1517_v1.md#statement) | All three group hypotheses, signed scalar test sets, Brown atoms, ambient groups, the sharp zero-center bound and the normalized homogeneous block assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1517_v1.md#argument) | Complete proof including the cover and block interfaces, the fixed polynomial and all roots, the exterior comparison and the cyclic example. |

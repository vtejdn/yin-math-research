---
author: Yin
---

# Divisors of full matrices over a rational function field

## Finding

At 2026-12-20T22:43 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1052_v1.md#statement) and [argument](../../claims/Yin_C_A1052_v1.md#argument) of C1052 v1 [registered at 2026-12-20T22:40 UTC](../../claims/Yin_C_A1052_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the applicable rules and human scope, with access to the named mathematical inputs and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for context.
I received no development discussion, author defense or prior verdict on this claim.
After checking the mathematics I compared the applicable independent findings on its earlier inputs.

**The argument establishes the statement for every field and every normalized Sylvester rank on the given unital algebra.**
I found no unresolved step.
The degree inequality concerns all full matrices, while the finite divisor of degree zero is guaranteed on units.
This finding addresses the algebraic claim alone and makes no Task completion assessment.

### Local dimensions

All the coordinate inclusions, images and preimages in (4) are finite projected systems on every left module, as required by [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules).
In particular, multiplication by \(p^i\) embeds level \(j\) onto the kernel \(B\) of reduction from level \(i+j\) to \(i\), since the scalar exact sequence splits as vector spaces over \(k\).
This gives monotonicity of the nullities.
Write \(U\) for the embedded kernel of \(X_{p,j}\) and \(V=B\cap\operatorname{im}Y_{p,i+j}\).
Projection of the image onto level \(i\) is surjective onto \(\operatorname{im}Y_{p,i}\) by lifting inputs.
Thus \(d(V)=a_{i+j}(Y)-a_i(Y)\), where \(d\) denotes the dimension of a projected system.
The addition map on \(U\times V\) has image in \(B\) and its kernel projects bijectively to \(U\cap V\).
Consequently
\[
 d(U\cap V)\ge d(U)+d(V)-j b_p m
 =\ell_{p,j}(X)-\ell_{p,i+j}(Y)+\ell_{p,i}(Y).
\]
On the kernel of the product, \(Y_{p,i+j}\) has its entire kernel and image \(\operatorname{im}Y_{p,i+j}\cap\ker X_{p,i+j}\).
This image contains \(U\cap V\) and lies in \(\ker X_{p,i+j}\), giving both bounds in (4).
Taking \(i=j\to\infty\) suffices by monotonicity, including the case of an infinite limit before (5).
The same dimension inequalities over the generic algebra give fullness of products.

### Finite restrictions and infinity

The [constant field argument](../../claims/Yin_C_A1046_v1.md#arbitrary-ground-field) for \(k((t))\) applies to its subfield \(k(t)\).
Thus the [greatest extension](../../claims/Yin_C_A1028_v1.md#maximal-extensions) is fixed under inversion of the variable, and multiplication by the nonzero scalar \(u^d\) preserves fullness.
For a monic \(g\) of positive degree, pairing by the top coefficient of the reduced product detects the leading coefficient of every nonzero representative by the indicated complementary monomial.
Its Gram matrix \(G\) satisfies \(GM_c=M_c^{\mathsf T}G\) for every scalar multiplication matrix \(M_c\) in the quotient.
Repeating \(G\) on the \(m\) coordinates therefore interchanges the two conventions block by block without transposing the matrix over \(R\).
This works for repeated factors and inseparable irreducibles.

In the [interpolation maps](../../claims/Yin_C_A1051_v1.md#adding-infinity-to-the-interpolation), zero reversed output modulo \(u^l\) forces degree below \(a=N-l\), and divisibility by \(f\) then forces zero, also for \(a=0\).
The output dimensions agree.
The input reversal exponent \(N-d-1\) is nonnegative and adds to \(N-1\) with the exponent of \(X^\vee\).
The Chinese remainder decomposition and these scalar maps thus give the claimed factorization through the direct sum.
For \(W=k[t]_{<N-d}\) and \(W'=k[t]_{<N}\), the latter contains \(W\) and every coefficient multiple needed in [C1028, (3)](../../claims/Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor).
The lower rank bound \((N-d)m\) subtracted from the total width \(Nm\) yields (5).
Taking simultaneous increasing truncations on each finite list bounds the sum of the weighted finite orders and the uncorrected order at infinity by \(dm\).
Each positive threshold is reached at only finitely many places, so countable support and absolute convergence follow.
Subtracting \(dm\) gives the sign in (2).

### Clearing denominators and the pencil

A normalized rank agrees with ordinary rank on scalar matrices by elimination.
Each scalar factor \(f\) therefore contributes \(m\operatorname{ord}_p(f)\) after dividing the local nullity limit by \(b_p\).
At infinity the reversal at its degree is a unit at zero.
Increasing a reversal bound by one adds \(m\) before the correction, and adding degree bounds respects multiplication.
A common bound works for direct sums.
Comparing \(g(fX)\) with \(f(gX)\) proves (1) is independent of the clearing, and products of denominators work for both operations.
The correction has finite support and weighted sum zero by factorization.
For a unit the inverse has opposite orders, so both nonpositive degrees vanish and all positive orders occur among the finitely many negative orders of the inverse.
Identity blocks have zero orders, giving compatibility across sizes.
For full scalar matrices, local diagonalization uses changes invertible modulo every \(p^n\), since denominators prime to \(p\) remain units.
The pivot valuations sum to the determinant order, and reversal contributes the determinant factor \(u^{dm}\) before correction.

For \(tI-a\) the indicated identity pivots bound the normalized truncation rank between \((1-1/n)m\) and \(m\).
[C1046](../../claims/Yin_C_A1046_v1.md#statement) identifies its limit on the tensor subring with the natural rank over \(k((t))\).
Composition through \(k(t)\) restricts that rank to \(r_g\).
At \(t-\lambda\) the recursion determines the entire column from the last coordinate, with the single constraint \((a-\lambda I)^n x_{n-1}=0\).
Projection thus preserves dimension and gives (3).
The reversal \(I-ua\) has a finite geometric inverse at every truncation, giving order \(-m\) at infinity after correction.
Over algebraically closed \(k\) the linear places exhaust the finite ones.
For \(a=z\) in \(k(z)\) each \(z-\lambda\) is invertible, giving degree \(-1\) and hence a full nonunit in the indicated tensor product.

### Input coverage

I compared the dimension, extension and Laurent rank uses with [R940](Yin_R_A0940_v1.md#finding), [R987](Yin_R_A0987_v1.md#finding) and [R1005](Yin_R_A1005_v1.md#finding) at their fixed inputs.
I accept [Jiang and Li, arXiv v2, Theorem 6.7 and Proposition 9.1](../literature/JL21/Yin_U002.md#jl21-u002) at the recorded field-extension scope.
The normalized rank forces invariant basis number, and the tower \(k\subset k(t)\subset k((t))\) requires no finite degree assumption.
I used the existing source inspections without a new audit of the original proofs.
The [curve multiplicities](../../claims/Yin_C_A1050_v1.md#the-rank-formula) motivate the definitions only.
The interpolation check uses the scalar maps alone, so the regularity and residue field hypotheses of the curve results are unnecessary here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1052_v1.md#statement) | All fields and normalized ranks, local orders, products and sums, weighted degree, units, scalar determinants and the full spectral example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1052_v1.md#argument) | Whole argument including (4), interpolation and (5), clearing and reversal, finite support for units, scalar reduction and (3). |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Image, kernel, projection and intersection dimensions on all left modules. |
| [Finding](#finding) | [C1028 greatestness](../../claims/Yin_C_A1028_v1.md#maximal-extensions) | Invariance under inversion of the rational variable. |
| [Finding](#finding) | [C1028 finite restrictions](../../claims/Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor) | Right multiplication of rows with the two degree bounds and generic rank \(m\). |
| [Finding](#finding) | [C1046](../../claims/Yin_C_A1046_v1.md#statement) | Laurent rank by normalized truncations on the scalar tensor subring. |
| [Finding](#finding) | [C1046 constant field](../../claims/Yin_C_A1046_v1.md#arbitrary-ground-field) | Relative algebraic closure for the Laurent field and its rational subfield. |
| [Finding](#finding) | [JL21](../literature/JL21/Yin_U002.md#jl21-u002) | Natural extension by finite restrictions and composition for the rational and Laurent fields. |
| [Finding](#finding) | [C1051](../../claims/Yin_C_A1051_v1.md#adding-infinity-to-the-interpolation) | Scalar input and output interpolation only, checked here with arbitrary coefficient algebra. |
| [Finding](#finding) | [C1050](../../claims/Yin_C_A1050_v1.md#the-rank-formula) | Motivating use of the local multiplicities alone. |

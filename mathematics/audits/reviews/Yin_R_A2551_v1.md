---
author: Yin
---

# Independent review of the Jacobi extension and its coupled variants

## Finding

At 2026-12-30T16:18 UTC I independently checked the entire statement and argument of C2572 v1 for Yin.
I worked in a separate agent context and took no part in developing the proof.
I used the fixed mathematical texts listed below, with no prior review reports, development discussion or author response.
I found the proof valid, including the uniformity in the cyclic exponents and the distinction between the two logarithms.

The coset construction works even when \(C\) is not normal in \(H\).
Changing a representative by right multiplication by \(C\) fixes its conjugated free letters.
Consecutive free words of a reduced alternating product use disjoint sets of letters, so the expectation vanishes, and separate \(L^2\) approximation gives the required freeness.
Projection onto the torsion-free quotient \(H\) leaves possible torsion in a free kernel.
An integrable cyclic \(R\) of the stated expectation would equal \(|g|\), giving rank \(1/2\) for each signed difference, impossible by C1746.

The pivot and its affiliated inverse have finite positive logarithms, so the pivot logarithm is finite and both elimination shears have determinant one.
The empty pivot contributes zero.
For scalar or matrix \(R\), the identity \(WRR^*W=I-W^2\) bounds the row used in C1609, and \(\log(1+t^2)\le\log 2+2\log^+t\) justifies cancelling the finite logarithm of \(W\).
The Gram logarithm is twice the full logarithm of \(W(R+Y)\), with the corresponding amplification in (2).
The graph comparison applies at zero without a uniform bound on the substitutions.
In (2) triangularization is pointwise and HS07 adds the diagonal logarithms in the summed trace even at zero determinant.
In both formulas selecting the first minimizer among the initial \(n\) terms of a dense sequence gives a measurable bounded substitution.
Upper semicontinuity gives the correct infimum and the value at zero supplies a common constant upper bound for decreasing convergence, including a limit of minus infinity.

Commutation with the extra letter would put the bounded transform in the intersection of the two subgroup algebras and hence \(R\) in the cyclic affiliated algebra.
The nonzero commutator has rank one, so one conull set gives an injective pivot and a nonscalar complement before the choice of any complex shift.
Integer rank on each free fiber then applies to every shift.
At \(\lambda=0\) the remaining pivot and the unit scalar still give full rank.
C1745 thus bounds the determinant away from zero on each such sphere, and the normalization divides the determinant by \(\sqrt{1+|z|^2}\) exactly once.

For either infimum the quantified lower bound and approximation conditions define the graph even without attainment.
At each graph height \(0<t\le1\), some polynomial in the sign tests vanishes without being identically zero in the vertical variable.
Division by its lowest surviving power of \(t\) gives the claimed coefficient bound.
After cyclic substitution let \(D_0\) clear all Gaussian denominators and \(M\ge1\) bound the coefficient sums.
Each nonzero Laurent coefficient polynomial has mean negative logarithmic part at most \(\log M+\log D_0\) by Jensen's formula, even when exponents merge.
Summing over the finite list allows the chosen coefficient to vary with the phase.
Only finitely many free patterns occur at the prescribed bounds.
For fixed exponents, the sign tests on the circle change only at finitely many zeros of nonidentically zero restrictions, so positive measure is equivalent to containing an open arc and is decidable.
In the infinite case the kernel dimension of \(R+Y+zI\) is bounded by the mass of \(|R+Y|\) on \([|z|,\infty)\), which tends to zero.
C22 therefore applies to the bounded full pencil with maximal rank \(p+m\).
Upper semicontinuity then allows any strict upper bound on the logarithm to survive an arbitrarily small perturbation giving an injective output.

On the line \(q-2r=4g^2\) and \(q+2r=64\), yielding the norm limit \(16|g|\) for the inverse compression and the mean \(|g|\) for \(16g^2/Q\).
The first minimum follows from the leading coefficient, with equality at \(-q\).
For the second, if \(z\ne0\) the middle coefficient has modulus \(|z|r|\alpha+\beta|\) for roots \(\alpha,\beta\).
This is at most \(2|z|r\max(1,|\alpha|)\max(1,|\beta|)=2M_z\), and the constant case \(z=0\) satisfies the same bound on the coefficient.
At \(-g^2/4\) the factor \(2+v+v^{-1}\) has geometric mean one.
Together with \(\int\log|g|=0\) these give the claimed bounds \(k\log12\) and \(k\log3\).
The norm bound controls the positive logarithm under the extra coefficient bounds, giving the \(O(1/s)\) mass estimate incompatible with C2571 at \(r=1\).

In the coupled construction the Walsh weights are \(1/4\) on the diagonal and the powers modulo four remove every off-diagonal mean.
The half-integral part is realized by the stated difference of squares with pivots of both signs, and each pair of rows contributes \(2(2g)^2/Q(v^4)\) times its signed outer product.
All pivots are injective.
The shifts \(\pm gI_4\) give actual kernels.
For the smooth shift, \(2g+\epsilon\ge16/e-4>0\) when \(g\le1\), and all entries except \(\epsilon\) stay uniformly positive.
The zero of \(\epsilon\) is null for Haar measure while its logarithm is bounded above near zero angle by \(\log16-t^{-2}\).
Thus the full system is injective and its omitted-zero logarithm is minus infinity.
Flatness excludes finite cyclic support, so this example leaves the integral questions in A0006 v2 open.

The direct source identifications and hypotheses suffice for these uses.
I checked the recorded HS07 and Cos00 statements and the indicated project arguments at their points of application, without a new audit of the original publications or of the transitive proof chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2572 statement](../../claims/Yin_C_A2572_v1.md#statement) | All hypotheses, infima, uniformity, line bounds and coupled conclusions. |
| [Finding](#finding) | [C2572 argument](../../claims/Yin_C_A2572_v1.md#argument) | Whole proof of (2) and (3), including the realizations, tails and scope of divergence. |
| [Finding](#finding) | [C1609](../../claims/Yin_C_A1609_v1.md#replacing-a-graph) | Formula (2) at zero for both bounded rows over the cyclic base. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Affiliated logarithmic ring, inversion, shears and multiplicativity. |
| [Finding](#finding) | [C1746](../../claims/Yin_C_A1746_v1.md#statement) | Integer rank, fiber decomposition and positive logarithms for defined rational expressions. |
| [Finding](#finding) | [C1745](../../claims/Yin_C_A1745_v1.md#statement) | Positivity on the compact full-rank sphere. |
| [Finding](#finding) | [C1744](../../claims/Yin_C_A1744_v1.md#statement) | Effective free determinant graphs including zero values. |
| [Finding](#finding) | [C1793](../../claims/Yin_C_A1793_v1.md#controlling-the-logarithmic-derivative) | Jensen's formula including roots on the circle. |
| [Finding](#finding) | [C22](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Countable exceptional set for bounded polynomial rank. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24, bounded blocks and summed trace. |
| [Finding](#finding) | [HS07 logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring used via C513. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Rational quantifier elimination for the two graphs and arc test. |
| [Finding](#finding) | [C2571](../../claims/Yin_C_A2571_v1.md#statement) | Comparison with the single absolute value in (1) at exponent one. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed omitted-zero convention and limits of the integral conclusions. |

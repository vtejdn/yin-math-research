---
author: Yin
---

# Which torsion is visible in the formal determinants of all Gram matrices?

On 31 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md).
I tested whether the formal series with independent scalar coefficients could separate the torsion-free question from the known divergent logarithm.
[L15, (18)](../ledger/Yin_L_A0015_v1.md#torsion-free-cycle-arithmetic-and-its-obstruction) gives integer coefficients for every square matrix over a torsion-free integral group ring.
[L16](../ledger/Yin_L_A0016_v1.md#even-cyclic-root-closure-and-positive-moments-do-not-suffice) excludes an inference from positive scalar cyclic counts alone.
Here the tests concern genuine group multiplications, arbitrary matrix sizes, simultaneous independent variables and an actual divergent positive operator from [C1114](../claims/Yin_C_A1114_v1.md#statement).

## The square root for a pair of cycles

Take all formal Hermitian square matrices over a free group with coefficients in the Gaussian integers with any number of independent real indeterminates, and evaluate by a homomorphism to a given discrete group.
This includes the Gram matrices of arbitrary rectangular group-ring polynomials, with independent real and imaginary parts before taking adjoints.
Then the series
\[
        \exp\left(-\sum_{j\ge1}\operatorname{Tr}(H^j)t^j/j\right)
\]
has integral coefficients for every such test if and only if all finite orders in the group divide two.
The trace is summed over the matrix diagonal.

Split the directed edges of the free presentation into pairs exchanged by the adjoint, allowing only identity loops to be fixed.
In a group with torsion of exponent two, a primitive necklace in the matrix graph has evaluated product either identity, infinite order or order two.
Only in the last case is there a potential obstruction, a factor
\[
                         (1-w^2 t^{2l})^{1/2}
\]
where \(w\) is the edge weight product and \(l\) the length.
Reversal with edge adjoints has no fixed necklaces here.
An axis through vertices pairs the paths in reverse, and fixed edges at an axis must be identity loops.
The evaluated group product of such a fixed necklace would be identity.
Pair the two factors, with \(a=w t^l,\ b=\bar w t^l\).
Then
\[
           (1-a^2)(1-b^2)=(1-ab)^2-(a-b)^2 .
\]
Since \(a-b\) has all its coefficients divisible by two in the Gaussian integers, expand with \(\sqrt{1-4s}\) and use the integral Catalan coefficients.
The series is real, hence integral with every real and imaginary variable separately retained.

## Exact boundary and extensions

If an element \(g\) has finite order \(h>2\), the formal Hermitian \(g+g^{-1}\) has two shortest winding walks at length \(h\) compared with the infinite cyclic label.
The degree \(h\) change costs \(2/h\).
Already \((1+g)^*(1+g)\) gives the same comparison.
For any nonidentity involution, taking \(Z=1+\omega g\) with \(\omega\) a primitive cube root of unity gives \(Z^*Z=2-g\).
Here the square root is visible and the test fails at degree two.

More generally, for the ring of integers \(R\) in a conjugation-stable number field, \(c-\bar c\in 2R\) for every \(c\in R\) gives the exact alternative when there is an involution.
Sufficiency follows by the same pairing.
For necessity shift the scalar constant out of the Gram test \(1+c g\) at an involution.
The coefficient of degree \(2k\) in \(\sqrt{1-(c+\bar c)^2t^2}\) equals \(-2C_{k-1}((c+\bar c)/2)^{2k}\).
At \(k\) a power of two the Catalan number is odd.
If \(2C_{k-1}z^{2k}\) is integral and \(z=(c+\bar c)/2\), Bezout with \(2^{2k}\) gives \(2z^{2k}\) integral along these powers.
For \(F_N(t)=\prod_\sigma(1-\sigma(z)^N t)\) over the number field embeddings, this bounds every coefficient denominator by \(2^{[K:\mathbb Q]}\) at powers of two.
But \(F_{2N}(t^2)=F_N(t)F_N(-t)\), and a minimal common dyadic denominator squares at each step by reduction of the cleared factors modulo two.
Hence \(F_1\) is integral and \(z\) is an algebraic integer.

The negative conclusion uses every Gram test with Gaussian variables on the same group as C1114, even at all matrix sizes.
It does not replace the non-Hermitian determinant constraints or give a torsion-free counterexample.

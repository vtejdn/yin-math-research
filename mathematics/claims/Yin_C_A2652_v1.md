---
author: Yin
---

# Which finite orders are detected by the formal determinants of all Gram matrices?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an integral formal determinant over a torsion-free group records an arithmetic constraint at every power.
Here we keep the actual group and all matrices, including their independently varying real and imaginary coefficients.
On Gram matrices with Gaussian integer coefficients, the constraint still holds on a group with an injective positive scalar of logarithm minus infinity.

## Statement

Let \(\Gamma\) be a discrete group.
Let \(K\subset\mathbb C\) be a number field stable under complex conjugation and \(R\) its ring of algebraic integers.
Adjoin any finite list of commuting variables \(\mathbf u\) fixed by conjugation.
For a square group-ring matrix \(H\), define its **formal** series by
\[
   D_H(t)=\exp\left(-\sum_{n\ge1}\operatorname{Tr}_\Gamma(H^n)
                                            \frac{t^n}{n}\right).     \tag{1}
\]
The trace sums the identity coefficients on the diagonal, with no division by the order of the matrix.
We use the usual adjoint on matrices and group-ring entries, inverting each group element.
Consider these assertions.

1. For every rectangular \(Z\) over \(R[\mathbf u]\Gamma\), the coefficients of \(D_{Z^*Z}(t)\) belong to \(R[\mathbf u]\).
2. The same integrality holds for each \(H\) obtained from a Hermitian matrix over \(R[\mathbf u]F\), for any finitely generated free group \(F\), by any homomorphism \(F\to\Gamma\).
   The Hermitian identity is required **before** the substitution.
3. Every element of finite order in \(\Gamma\) has order one or two.
   If a nonidentity involution exists, then
   \[
                         c-\bar c\in 2R\qquad(c\in R).                \tag{2}
   \]

These three assertions are equivalent.
In assertion 1, just the tests \(Z=1+c g\) with \(c\in R\) and \(g\in\Gamma\) suffice.
If one takes all Hermitian \(H\) directly over \(R[\mathbf u]\Gamma\) without the lifting requirement, then integrality for all such \(H\) is equivalent to torsion-freeness.

For \(R=\mathbb Z\) and \(R=\mathbb Z[i]\), (2) always holds.
Under condition 3, in the Gaussian case the coefficients for both tests lie in \(\mathbb Z[\mathbf u]\).
In particular one can put a separate pair \(a_e+i b_e\) at every term of a rectangular input, with all \(a_e,b_e\) independent indeterminates.
For \(R=\mathbb Z[\omega]\), where \(\omega\) is a primitive third root of unity, the Gram tests detect every nontrivial finite order.
An involution is detected already at degree two by \(Z=1+\omega g\).

There is one finitely presented group satisfying **all** the tests 1 and 2 over the Gaussian integers for which a positive injective \(B=x^*x\) with \(x\in\mathbb Z\Gamma\) has
\[
         \tau_\Gamma\mathbf1_{(0,e^{-v}]}(B)\ge a v^{-1+10^{-10}}
                     \quad\text{for all sufficiently large \(v\)}     \tag{3}
\]
with some \(a>0\).
Its spectral measure is equivalent to Lebesgue measure on \([0,\|B\|]\), and \(\mathcal P_\Gamma(B)=-\infty\).
Thus simultaneous Gaussian integrality on Gram matrices, even with all those coefficient variables on an actual group, is insufficient for individual finiteness.
This example has torsion.

## Argument

### Primitive words and finite orders

The torsion-free product is the one in [L15, (18)](../ledger/Yin_L_A0015_v1.md#torsion-free-cycle-arithmetic-and-its-obstruction).
See [Kontsevich, §1, Step 1](../literature/pdf/Kon11--arxiv-v1.pdf#page=2) and [Kassel and Reutenauer, Proposition 2.2](../literature/pdf/KR14--arxiv-v5.pdf#page=3) with the [matrix alphabet in §4](../literature/pdf/KR14--arxiv-v5.pdf#page=5).
Our exponent has the opposite sign to the zeta convention with reciprocal factors.
For clarity we give the version for arbitrary finite orders.

Expand the matrix entries into a finite alphabet of directed edges from row to column, each with a group label and a scalar polynomial weight.
Parallel copies are kept distinct.
Consider a closed word in these edges up to cyclic rotation, primitive in the sense of not being a proper repetition.
Any closed word is a power of its primitive word, which also closes in the matrix indices by repetition.
Write \(l,w\) for the primitive length and product of weights, and \(h\) for the order of the product of labels in traversal order.
This order is independent of the rotation since the products are conjugate.
An infinite order gives no contribution.
For \(h<\infty\) the powers contributing to the trace have repetition numbers \(hj\), \(j\ge1\).
Each has precisely \(l\) distinct rotations by minimality of the period.
Thus the factor of (1) is
\[
           \exp\left(-\sum_{j\ge1}\frac{(w t^l)^{hj}}{hj}\right)
                              =(1-(w t^l)^h)^{1/h}.                  \tag{4}
\]
All roots have constant coefficient one.
The product is coefficientwise finite, and no analytic convergence is used.
If the group is torsion-free only \(h=1\) contributes, proving integrality even without Hermitian symmetry.

### Pairing the contributions of involutions

Assume 3 and take a free Hermitian presentation as in 2.
In that presentation pair an edge and its reverse with inverse label and conjugate weight.
Use fixed edges only for real identity loops, since a nonidentity element of the free group cannot equal its inverse.
This edge involution remains available after substitution, whether or not some images coincide.

Reverse a primitive cyclic word, applying the edge involution as well.
This preserves primitivity and order and conjugates its weight.
No class with \(h=2\) is fixed.
Indeed, a fixed class has a reflection of the cyclic list of positions which pairs each edge with its reverse.
If the reflection fixes no position, starting at an axis between edges gives a word followed by its reverse with inverse labels.
With one or two fixed positions, these positions carry identity loops and the two intervening strings are inverse in the same way.
In all cases the label product is the identity.

Pair the two distinct factors with \(h=2\) and put \(a=w t^l,\ b=\bar w t^l\).
Their product is the formal square root of
\[
                      (1-a^2)(1-b^2)=(1-ab)^2-(a-b)^2 .
\]
By (2) the difference \(a-b\) belongs to \(2R[\mathbf u,t]\).
The series \(1-ab\) is an integral unit with constant term one, so the paired factor is
\[
                 (1-ab)\sqrt{1-4s},\qquad
                 s=\left(\frac{a-b}{2(1-ab)}\right)^2 .
\]
This is integral since
\[
          \sqrt{1-4s}=1-2\sum_{k\ge1}C_{k-1}s^k,\qquad
      C_j=\frac1{j+1}\binom{2j}{j}=\binom{2j}{j}-\binom{2j}{j+1}.
\]
The expansion follows by the binomial series.
Together with \(h=1\) this proves 2.
Given a rectangular \(Z\), lift its finite list of labels to free generators, take the Gram matrix there and then substitute.
This proves 1.

### Necessity from a single label

Suppose \(g\) has order \(h>2\).
Compare \(H=(1+g)^*(1+g)=2+g+g^{-1}\) with the infinite cyclic case.
All traces of powers of orders \(1,\ldots,h-1\) agree.
At order \(h\) there are two extra returns, using \(g\) throughout or \(g^{-1}\) throughout.
Thus the coefficient of degree \(h\) in (1) changes by \(-2/h\).
The infinite cyclic coefficient is integral, while \(2/h\) is rational and not an integer, hence not an algebraic integer.
This contradicts even the scalar tests.

For a nonidentity involution \(g\) and \(Z=1+c g\), the Gram matrix is \(A+(c+\bar c)g\), where \(A=1+c\bar c\in R\).
In the cyclic group of order two the two characters have equal weight, so
\[
             D_{Z^*Z}(t)=\sqrt{(1-A t)^2-(c+\bar c)^2t^2}.
\]
Putting \(t=u/(1+A u)\) and multiplying by \(1+A u\) gives
\[
                        \sqrt{1-4z^2u^2},\qquad z=(c+\bar c)/2.
\]
Thus \(2 C_{k-1} z^{2k}\in R\) for every \(k\ge1\).
For \(k\) a power of two, \(C_{k-1}\) is odd.
Indeed \(C(s)=\sum_{j\ge0}C_j s^j\) satisfies \(C=1+s C^2\) by the square root expansion.
Modulo two its positive even coefficients vanish and the coefficient at \(2j+1\) equals that at \(j\).
Since \(2z\in R\), Bézout's identity applied to \(C_{k-1}\) and \(2^{2k-1}\) yields \(2z^{2k}\in R\) for these \(k\).

Here is an elementary justification that the bounded denominator implies \(z\in R\).
For \(N=1,2,4,\ldots\), put
\[
          F_N(X)=\prod_{\sigma:K\hookrightarrow\mathbb C}
                                      (1-\sigma(z)^N X).
\]
Its coefficients are rational by symmetry of the conjugates.
Since \(2z^N\) is an algebraic integer, the coefficients of \(F_N(2X)\) are rational algebraic integers and hence integers.
Consequently a least common positive denominator \(d_N\) for \(F_N\) divides \(2^{[K:\mathbb Q]}\).
But \(F_{2N}(X^2)=F_N(X)F_N(-X)\).
The two polynomials on the right, each multiplied by \(d_N\), have nonzero reductions modulo two by minimality or by their constant term when \(d_N=1\).
Their product still has nonzero reduction, so \(d_{2N}=d_N^2\).
Boundedness forces \(d_1=1\).
The monic integer polynomial \(X^{[K:\mathbb Q]}F_1(1/X)\) has \(z\) as a root, proving \(z\in R\).
Thus \(c-\bar c=2(c-z)\in2R\), as claimed.

For directly Hermitian tests, an involution by itself gives \(H=g=H^*\) and \(D_H(t)=\sqrt{1-t^2}\), whose quadratic coefficient is \(-1/2\).
The Gram tests have already excluded higher orders.

### Coefficients and the logarithmic obstruction

For \(\mathbb Z\) and \(\mathbb Z[i]\) the congruence is immediate.
The trace of a Hermitian power is real, so in the Gaussian case the coefficients obtained above belong to \(\mathbb Z[\mathbf u]\).
For a primitive cube root, \(\omega+\bar\omega=-1\), and the quadratic coefficient for \(2-g\) at an involution is \(-1/2\).
These examples can also be read directly from the pairing and single-label computations.

Use the finitely presented group in [C1114](Yin_C_A1114_v1.md#statement).
Every finite subgroup has exponent dividing two, which is exactly the finite-order hypothesis needed here.
The unconditional construction has nonidentity involutions, for example in the [auxiliary factors](Yin_C_A1114_v1.md#from-a-matrix-to-one-element) before the order-preserving embedding.
C1114 gives the injective scalar Gram matrix with (3) and the stated spectral type.
Integrating the tail in (3) over large \(v\) gives an infinite negative part of the logarithm.
The operator is bounded and has no zero mass.
This is compatible with every coefficient test in 1 and 2 over \(\mathbb Z[i]\).

On 31 December 2026 UTC I checked the product arguments in the cited preprints and the local treatments in L15 and [L16](../ledger/Yin_L_A0016_v1.md#even-cyclic-root-closure-and-positive-moments-do-not-suffice).
The calculation here needs neither algebraicity of the free-group zeta function nor a hypothesis on independent scalar moments in place of matrix words.
It leaves the torsion-free lower bounds open.

## Current assessment

[Selected decision](#decision-reviewed-hermitian-criterion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T02:05 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for all Gram tests, all free Hermitian presentations and the finite-order and coefficient conditions, the direct Hermitian variant, examples and the logarithmic obstruction. |
| argument | [Argument](#argument) | Primitive rotations with arbitrary finite order, pairing by reversal, detection by two-term inputs, bounded denominator argument and the genuine group example. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finitely presented group with elementary abelian finite subgroups, involutions and the injective scalar Gram example with the stated spectrum and tail. |
| support | [L15, (18)](../ledger/Yin_L_A0015_v1.md#torsion-free-cycle-arithmetic-and-its-obstruction) | Torsion-free product and source context, proved with all finite orders here. |
| support | [L16](../ledger/Yin_L_A0016_v1.md#even-cyclic-root-closure-and-positive-moments-do-not-suffice) | Earlier limitation of scalar cyclic counts. |
| support | [Kontsevich, §1](../literature/pdf/Kon11--arxiv-v1.pdf#page=2) | Scalar primitive-word calculation for torsion-free groups. |
| support | [Kassel and Reutenauer, §§2 and 4](../literature/pdf/KR14--arxiv-v5.pdf#page=3) | Cyclic products, reciprocal sign convention and matrix-letter encoding. |

### Decision reviewed-hermitian-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-31T02:10 |
| status | proved |
| reason | Reversal pairs exactly the possible order-two square roots in a free Hermitian presentation, and the two-term scalar tests force the stated coefficient condition. The Gaussian corollary now repeats its reference to condition 3 explicitly, at the same scope as the proof and review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence for all Gram tests, all free Hermitian presentations and the finite-order and coefficient conditions, the direct Hermitian variant, examples and the logarithmic obstruction. |
| argument | [Argument](#argument) | Primitive rotations with arbitrary finite order, pairing by reversal, detection by two-term inputs, bounded denominator argument and the genuine group example. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Finitely presented group with elementary abelian finite subgroups, involutions and the injective scalar Gram example with the stated spectrum and tail. |
| support | [L15, (18)](../ledger/Yin_L_A0015_v1.md#torsion-free-cycle-arithmetic-and-its-obstruction) | Torsion-free product and source context, proved with all finite orders here. |
| support | [L16](../ledger/Yin_L_A0016_v1.md#even-cyclic-root-closure-and-positive-moments-do-not-suffice) | Earlier limitation of scalar cyclic counts. |
| support | [Kontsevich, §1](../literature/pdf/Kon11--arxiv-v1.pdf#page=2) | Scalar primitive-word calculation for torsion-free groups. |
| support | [Kassel and Reutenauer, §§2 and 4](../literature/pdf/KR14--arxiv-v5.pdf#page=3) | Cyclic products, reciprocal sign convention and matrix-letter encoding. |
| review | [R2634](../audits/reviews/Yin_R_A2634_v1.md#finding) | Independent review of both implications, all finite orders and substitutions, the bounded denominator argument and the C1114 obstruction. The Gaussian assertion was read under condition 3. |

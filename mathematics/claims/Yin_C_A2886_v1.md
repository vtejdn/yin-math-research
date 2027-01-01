---
author: Yin
---

# Precision and order chosen from the denominator exponent of the final word

For Yin on 1 January 2027 UTC on [S49](../strategies/Yin_S_A0049.md#route) I tested what happens after allowing the measured denominator to set the required precision in [C2885](Yin_C_A2885_v1.md#statement).
This matters because all real coefficient sizes can be read with a number of binary digits proportional to the clearing exponent.

## Statement

Use the original inputs and matched words of C2885, including its finite prescriptions at all the indicated places.
Let \(D\) be the least nonnegative exponent clearing a dyadic word by \(2^D\).
Matched words have the same \(D\) by the entry valuations.
Fix positive integer functions \(j(D),h(D)\), allowed to depend also on the input and multiplicity, satisfying for each such choice
\[
             \log(1+j(D))=o(\log D),\qquad h(D)=o(D)
                           \quad(D\longrightarrow\infty).
\]
Require **in addition** for every translated minor of [C2881 (1)](Yin_C_A2881_v1.md#arithmetic-data-of-two-words) of order at most \(j(D)\) that the two values be zero together or satisfy
\[
                    v_2(a_+/a_--1)\ge h(D)
\]
for the actual nonzero values without a choice of sign.
Then the full oscillation identities (1)–(3) of [C2885](Yin_C_A2885_v1.md#statement) still hold.

One may instead allow \(j(D)+h(D)=o(D)\) if the additional tests at growing orders use
\[
           \max\{v_2(a_+/a_--1),v_2(a_+/a_-+1)\}\ge h(D),
\]
with simultaneous zeros still required.
In this case one can retain the comparison without sign changes through any fixed order at precision \(h(D)\).

Conversely requiring \(D+2\) relative digits at two without sign changes on individual entries of the word forces the two words to give the same coefficient arrays, even at order one.

## Argument

### The two targets and the version allowing signs

As in [C2885 (4)](Yin_C_A2885_v1.md#preserving-both-targets) it suffices to approximate the real means of any two words \(U,V\) at the same dimension, after replacing \(U\) by \(UM\) for the signed monomial \(M\) there.
We use only finite lists of these means at a time.
When they agree already, use the same word twice.
Otherwise choose disjoint real intervals for at least one pair of different values, and require the approximants to stay in those intervals.
All tests and support bounds in that proof now apply to \(U P_\pm\) with \(P_\pm\) built for \(U^*V\).

For the version allowing signs keep all ordinary matrices fixed in the construction of C2881.
Include the tests without sign changes of fixed order in the initial polynomial list there.
On the prescribed finite list the lowest powers are even and the next terms have valuation at least \(n-O(1)\) higher, by (5) of C2881 at \(t=\pm z^n\).
The common clearing exponent of the resulting words is bounded above by \(C n\).
It tends to infinity since different values of a continuous mean force some entry to vary, and a nonconstant Laurent entry real on the unit circle has a negative lowest exponent.
For this observation choose disjoint small intervals around the two target means before taking the sequence of powers.
The degree and coefficient argument in C2881 for every minor of order \(r\) still works after multiplying by the fixed \(U\), by the same finite row support and the two complex embeddings.
After common clearing the valuation of a nonzero coefficient lies between zero and \(C' r\).
Thus the valuation gap is at least \(n-C' r\), giving the desired relative precision up to the sign of the leading power.
Since \(j(D)+h(D)=o(n)\), this suffices.

### Allowing perturbations in all ordinary factors

Use (4) of [C2885](../claims/Yin_C_A2885_v1.md#preserving-both-targets) with target \(U^* V\) in [C2881](../claims/Yin_C_A2881_v1.md#a-fixed-shift-pattern).
First take the ordinary matrices \(Y_i,H_i,Z_i\) as in C2881 for the fixed tests, including their odd congruences and the polynomial tests after the prefix \(U\).
Choose some slack in all real approximations.
Now allow a perturbation of each of these ordinary matrices through an open neighborhood independently.
Use additional circle matrices \(X(y)\) of the same kind as \(X(t)\) in C2881, conjugated by signed permutations, with a different variable for each circle.
The real tangent matrices of these conjugates span all skew matrices by the averaging in C2870 v2.
Indeed the tangent at one on the eight slots is a nonzero scalar multiple of \(D_0\) of C2881, and averaging against two signs isolates any chosen nonzero entry and its negative transpose.
Choose a basis of such tangents and multiply the corresponding circles on the left of the chosen ordinary matrix.
The derivative at the identity parameters is invertible in local coordinates on the special orthogonal group, so the perturbations contain an open neighborhood by the inverse function theorem.
Do this separately at every occurrence of \(Y_i,H_i,Z_i\), with altogether \(m\) new variables \(y_1,\ldots,y_m\).
This number is fixed before \(n\) and before measuring the growing order.

In every minor of the resulting full translated arrays, consider the Laurent polynomial in \(t,y_1,\ldots,y_m\), with coefficients in the quadratic field of C2881.
If the test polynomial is identically zero on the ordinary rotation slots then both specializations vanish.
Otherwise its lowest \(t\)-exponent is even **as a polynomial in the perturbation variables**.
Indeed the argument of [C2881](../claims/Yin_C_A2881_v1.md#the-lowest-power-is-even-at-generic-factors) gives the lowest possible exponent \(2d_F\) over all ordinary tuples.
Its coefficient is nonzero on some tuple and cannot vanish on an open product in the connected real rotation groups.
Consequently the chosen perturbation family has a nonzero Laurent coefficient at that exponent.
This argument applies to each order without making any further parameter choice by genericity.

Let \(n\) grow with \(z^n\) in the prescribed arc near one.
For the \(l\)-th perturbation specialize \(y_l=z^{r_l}\) for an integer
\[
             n^{l/(m+1)}\le r_l\le 2n^{l/(m+1)}\qquad(1\le l\le m).
\]
Choose all \(r_l\) divisible by one fixed integer making the powers of the eight-slot word trivial modulo the odd modulus needed above.
The circle values can simultaneously be kept arbitrarily close to one at a fixed real tolerance.
Indeed for an irrational rotation the positive powers of any fixed multiple of its angle are dense.
The inverse translates of an open arc by these powers give an open cover of the circle with a finite subcover, giving a uniform bound on the waiting time from any point.
The permitted intervals for \(r_l\) have lengths tending to infinity.
Thus the real accuracies and the congruence to the original ordinary factors at all prescribed odd places hold.

After collecting exponents in any order \(j\) minor, every exponent of every variable is bounded in absolute value by \(Cj\) and all nonzero coefficient valuations at two are bounded in absolute value by \(Cj\).
Use the same clearing and quadratic norm argument as in [C2881](../claims/Yin_C_A2881_v1.md#a-linear-range-in-the-exponent), with the sum of absolute Laurent coefficients now taken over all variables.
The constant is uniform in \(j\) and in the translated indices.
For \(j\le n^{1/(2m+2)}\) every two different monomials have distinct valuations after specialization.
Compare the exponents in the order \(t,y_m,\ldots,y_1\).
The first difference contributes at least its weight \(n\) or \(r_l\), while all smaller weights and the coefficient valuations together cost \(o(1)\) times that weight uniformly in this range.
In particular the least \(t\)-exponent survives and the terms at any higher \(t\)-exponent have valuation at least \(n-o(n)\) above the least term.
Since the first \(t\)-power is even, the two signs at \(t=\pm z^n\) have matching signed relative digits through \(n-o(n)\) at two.
All the original fixed polynomial tests are covered as well by increasing the constant for their finite list.

The final clearing exponent is \(D=O(n)\) by the power construction, and is equal on the two words by the entry test.
For distinct target values it also tends to infinity.
Otherwise some subsequence has bounded denominators on the fixed support, while entrywise differences tend to zero in the two-adic metric by the signed relative digits and bounded denominator.
The real entries are bounded by one, so they would agree eventually, contradicting separation of the two target neighborhoods.
It follows that the prescribed \(j(D),h(D)\) lie in the proved range.
The approximations at the selected multiplicity therefore preserve all the extrema in C2885, including its strict norm-ratio margins and the subsequent supremum over multiplicities.
This leaves open the simultaneous signed comparisons when the order is a fixed positive power of \(D\) independent of the target word, and growing tests at odd places.

### Reading all the digits

Each entry is \(a/2^D\) with integer \(|a|\le2^D\) by orthogonality.
At a nonzero pair, agreement of \(D+2\) relative digits forces the difference of the two integer numerators to be divisible by \(2^{D+2}\), since the denominator in the ratio of numerators is an integer.
Its magnitude is at most \(2^{D+1}\), so it is zero.
Thus every entry agrees.

## Current assessment

[Selected decision](#decision-reviewed-precision)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T06:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of all three oscillation formulas with additional tests depending on the final denominator, and recovery at linear precision. |
| argument | [Argument](#argument) | Comparison of Laurent powers with a fixed prefix, open perturbation families, separation of the powers at two and exact reading of the numerators. |
| dependency | [C2885](Yin_C_A2885_v1.md#decision-reviewed-oscillation) | Matched pairs with the fixed prefix and the exact oscillation identities. |
| dependency | [C2881](Yin_C_A2881_v1.md#decision-reviewed-scored-bases) | The Laurent construction, odd congruences, even leading exponents and the quadratic coefficient estimate. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Sign averaging for skew matrices and ordinary rotations. |

### Decision reviewed-precision

| Field | Value |
| --- | --- |
| date | 2027-01-01T06:25 |
| status | proved |
| reason | The perturbation circles retain even least powers while the separated exponents control the growing orders uniformly. The corrected oscillation survives the stated measurements of the final denominator, with different ranges for the two sign conventions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of all three oscillation formulas with additional tests depending on the final denominator, and recovery at linear precision. |
| argument | [Argument](#argument) | Comparison of Laurent powers with a fixed prefix, open perturbation families, separation of the powers at two and exact reading of the numerators. |
| dependency | [C2885](Yin_C_A2885_v1.md#decision-reviewed-oscillation) | Matched pairs with the fixed prefix and the exact oscillation identities. |
| dependency | [C2881](Yin_C_A2881_v1.md#decision-reviewed-scored-bases) | The Laurent construction, odd congruences, even leading exponents and the quadratic coefficient estimate. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Sign averaging for skew matrices and ordinary rotations. |
| dependency | [dO14, Theorem 5](../audits/literature/dO14/Yin_U001.md#real-implicit-function-theorem) | Local surjectivity in the real coordinate chart as detailed below. |
| review | [R2875](../audits/reviews/Yin_R_A2875_v1.md#precision-finding) | The full proof of the prescribed and growing tests, asymptotic separation of valuations and recovery at linear precision. |

For the ordinary inverse function step I checked the [existing verification of de Oliveira, Theorem 5, p. 214](../audits/literature/dO14/Yin_U001.md#real-implicit-function-theorem).
After translation to the identity use the chart \(A\mapsto(A-I)(A+I)^{-1}\) into skew matrices, with inverse \(B\mapsto(I+B)(I-B)^{-1}\).
Transposition verifies the two matrix conditions, and the derivative of the chart at the identity divides tangent vectors by two.
If \(P(y)\) is the product of perturbation circles in these coordinates with real angles \(y\), apply the cited statement to \(F(x,y)=P(y)-x\) at zero.
It is smooth and the partial derivative in \(y\) is invertible by the tangent basis calculation checked in [R2875](../audits/reviews/Yin_R_A2875_v1.md#precision-finding).
This gives every \(x\) in a neighborhood, the only local inversion conclusion used above.

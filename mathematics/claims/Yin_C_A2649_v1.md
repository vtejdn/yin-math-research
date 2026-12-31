---
author: Yin
---

# The first positive logarithmic Mahler measure at coordinate width one

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), the independent scalar determinant of a sum of rank-one terms is multiaffine.
The first positive value of its logarithmic measure has very restrictive equality cases.
We first treat all polynomials with the same width condition.

## Statement

Let \(f\ne0\) be an integral Laurent polynomial in finitely many variables of width at most one in each variable.
Use the logarithmic Mahler measure \(m(f)\) with Haar probability on the torus.
Put
\[
                     \mu=m(1+x+y).
\]
Then either \(m(f)=0\) or \(m(f)\ge\mu>0\).

For equality \(m(f)=\mu\) the following is necessary and sufficient.
Remove all factors \(1\pm x^\alpha\) with \(\alpha\ne0\).
Up to multiplication by a signed monomial, permutations, coordinate inversions and sign changes in individual variables, what remains is one of
\[
              X+Y+Z,\qquad X+Y+Z+U(XY+YZ+ZX).                         \tag{1}
\]
Here each capital letter stands for a product of distinct variables with pairwise disjoint sets of variables for different letters.
The products \(X,Y\), and \(U\) when present, are nonempty.
The product \(Z\) may be empty, meaning \(Z=1\).

The two forms have affine support dimensions two and three, respectively.
In particular, when there are no removable factors and the affine dimension equals the number of variables, the equality cases reduce under the same operations to
\[
                        1+x+y,\qquad 1+x+y+z(x+y+xy).                 \tag{2}
\]
The three-term form is nonreciprocal and the six-term form is reciprocal.
Here reciprocity means invariance under simultaneous inversion up to a signed monomial.

## Argument

### Elementary reductions

We use the [logarithmic integral and width facts of C2647](Yin_C_A2647_v1.md#argument).
They include integrability, additivity of \(m\), nonnegativity on nonzero integer polynomials and the characterization of measure zero in this class by removal of the indicated factors and signed monomials.
For a nonzero polynomial \(A+tB\) with both faces nonzero and \(t\) a separate variable, the circle mean gives
\[
 \begin{split}
   m(A+tB)&=\mathbb E\max(\log|A|,\log|B|)\\
           &=\tfrac12\left(m(A)+m(B)+\mathbb E|\log|A|-\log|B||\right).
                                                                    \tag{3}
 \end{split}
\]
All expectations below use independent Haar coordinates.
Put \(L(z)=\log|1+z|\).
Then \(\mathbb E L=0\) and
\[
               \mu=\mathbb E\max(0,L)=\tfrac12\mathbb E|L|,
                     \qquad 0<\mu<\log 2.
\]
Both signs of \(L\) occur on sets of positive measure and \(|1+z|<2\) almost surely.

Any three distinct supported exponents of a multiaffine polynomial give three distinct binary vectors.
In every nonconstant coordinate among the three, one exponent differs from the other two.
Inverting coordinates and translating the exponents lets us give exponent one to the exceptional entry and zero to the other two.
At least two of the three resulting sets are nonempty, since the exponents are distinct.
For coefficients of modulus one in \(\mathbb Z\), an overall sign and individual changes of sign of variables in the nonempty sets give \(X+Y+Z\).
This also proves that the affine dimension is two and that there is no center of symmetry, so this form is nonreciprocal.
Integrating the two independent phases \(X,Y\) for any given \(Z\) gives \(\mu\).

The second form in (1) is the sum of the first and \(UXYZ\) times its reflection.
It is reciprocal, and its two coefficients as a polynomial in the phase \(U\) have equal modulus on the torus.
Consequently (3) gives the same measure.
The three new exponents form a translated reflection of the old ones, with a nonzero coordinate in the previously unused block of \(U\).
Thus the affine dimension is three.
Both dimension counts yield (2) when all variables are required for the affine dimension.

### Induction

We prove necessity and the gap together by induction on the number of active variables, ignoring monomial factors.
It is enough to consider \(0<m(f)\le\mu\).
Every nonzero coefficient is \(1\) or \(-1\) since it has modulus at most \(e^{m(f)}<2\) by successive application of (3).
This excludes positive logarithmic measure for a single term or for just two terms.
It also excludes nonunit integer content.

In a proper factorization over the integral Laurent ring, nonconstant factors use disjoint sets of active variables.
Hence the induction hypothesis applies to each of them.
Exactly one has positive measure, necessarily \(\mu\), and the rest have the removable form after factorization.
Thus we may assume that \(f\) is irreducible, also over the rational Laurent ring.
Split at any active variable and multiply by a monomial so that \(f=A+t B\), where \(A,B\) are nonzero and coprime in the remaining rational Laurent ring.

### A face of positive measure

After possibly replacing \(t\) by its inverse and multiplying by \(t\), suppose \(m(A)>0\).
Then \(m(A)=\mu=m(f)\) by induction and (3), and
\[
                              |B|\le |A|                              \tag{4}
\]
on the torus, first almost everywhere and then everywhere by continuity.

No nonconstant reciprocal irreducible factor of \(A\) is possible.
In fact take any such factor and write it, up to a monomial, as \(C+zD\) with \(C,D\ne0\) independent of that active variable \(z\).
Reflection gives \(|C|=|D|\) on the other circles.
For almost all choices of their phases, \(z=-C/D\) lies on the circle, so \(B\) must vanish there by (4).
Clearing denominators gives a Laurent polynomial identity in the remaining variables, since a polynomial vanishing almost everywhere has zero Fourier coefficients.
The factor thus divides \(B\) over the fraction field in the other variables, hence also over the Laurent ring by primitivity in \(z\).
This contradicts coprimality.

It follows that \(A\) is, up to a unit, a single irreducible factor of positive measure, since zero-measure factors would be reciprocal and two positive factors would exceed the budget.
By induction it has the three-term form.
Indeed the six-term form is reciprocal.
By (4) and orthogonality the number of nonzero terms of \(B\) is at most \(\mathbb E|A|^2=3\).

* A monomial is impossible since \(X+Y+Z\) vanishes for suitable phases with \(X/Z,Y/Z\) the two primitive cube roots of unity.
* Two terms would give \(|B|=2\) on half of the uniform sign cube.
  Indeed the two binary exponents are different modulo two.
  On that cube \(|A|=3\) only one quarter of the time and otherwise \(|A|=1\), by independence of the two signs from \(X,Y\) conditional on \(Z\).
  This contradicts (4).
* With three terms the second moments agree and thus \(|A|=|B|\) everywhere.
  Write \(A^*(x)=A(x^{-1})\) and likewise for \(B\).
  In the Laurent ring \(AA^*=BB^*\), and irreducibility and coprimality give \(A\mid B^*\).
  Writing \(B^*=A H\) gives \(HH^*=1\), so \(H\) is a signed monomial.

After normalizing \(A=X+Y+Z\), we have \(tB\) equal to a signed monomial times \(X^{-1}+Y^{-1}+Z^{-1}\).
In each variable active in \(A\) the monomial must have exponent one, since the exponents in \(A\) already use both zero and one.
The other active variables occur together in the second face only, with exponents one or minus one after normalizing the first face.
Invert those with exponent minus one and absorb the sign in \(t\).
Their product, including \(t\), supplies the nonempty \(U\) in (1).

### Two faces of measure zero

By the zero-measure description, both \(A,B\) are products of unit binomials up to signed monomials, and each variable active in a face belongs to only one of its binomials.
At least one face has a binomial.
Call it \(A\), take a variable \(z\) in such a factor and express that factor up to a unit as \(1+zV\), where \(V\) is a signed Laurent monomial in the other variables.

First suppose \(z\) is inactive in \(B\).
Then
\[
               \log|A|-\log|B|=L(zV)+Y_0
\]
where \(Y_0\) is independent of \(z\), has mean zero and is independent of the uniform phase \(zV\).
If \(Y_0\) is not almost surely zero, then for some \(\eta>0\) it takes values above \(\eta\) and below \(-\eta\) with positive probabilities.
For any \(|l|<\eta\) this gives \(\mathbb E|l+Y_0|>|l|\), while for all \(l\) the weak inequality holds by convexity.
The strict range has positive probability for \(l=L(zV)\).
By (3) we would have \(m(f)>\mu\).

Thus \(Y_0=0\) almost surely.
The product of the other binomials of \(A\) and the binomial product of \(B\) have equal moduli.
Each is reciprocal, so the equality after multiplying by the reflection implies equality up to units by unique factorization.
Coprimality forces both products to be empty.
This leaves three terms in \(f\), as required.

Now suppose \(z\) occurs also in a binomial \(1+zW\) of \(B\), with the same convention for \(W\).
Condition on every variable but \(z\).
The difference of log moduli now has the form
\[
                 L(v)-L(wv)+Y_1,\qquad v=zV,\quad w=W/V,
\]
with \(Y_1,w\) fixed under this conditioning.
The conditional distribution of \(L(v)-L(wv)\) is symmetric by the change \(v\mapsto\bar w\bar v\).
The conditional mean absolute value cannot decrease on adding \(Y_1\) by convexity and symmetry.
The case \(w=1\) identically would be a common factor.

If \(w\) is nonconstant, \(w\) is uniform and independent of \(v\), and hence \(v,wv\) are independent uniform phases.
As above, adding an independent copy of \(-L\) gives a strictly larger mean absolute value than \(\mathbb E|L|\).
The only other possibility is \(w=-1\).
Here
\[
  \tfrac12\mathbb E|L(v)-L(-v)|
             =\mathbb E\max(L(v),L(-v))>\mathbb E\max(L(v),0)=\mu .
\]
Indeed \(|1-v|>1\) when \(|1+v|<1\), and this occurs on a set of positive measure.
Both cases contradict (3) and the budget.
This finishes the induction.

### Scope

The univariate limit-point assertion in [Voutier, Corollary 1.6](../literature/pdf/Vou26--arxiv-v1.pdf#page=3) concerns irreducible nonreciprocal polynomials without the coordinate width restriction.
The result here gives a minimum and equality cases within the width restriction in arbitrary dimension.
It uses no univariate spectrum theorem and makes no claim to priority.

## Current assessment

[Selected decision](#decision-reviewed-minimum-and-equality)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:45 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp first positive logarithmic measure at coordinate width at most one, the full equality classification after removal and the affine dimensions. |
| argument | [Argument](#argument) | Induction by faces, divisibility from reciprocal factors, the sign cube and strict inequalities for one or two active unit binomials. |
| dependency | [C2647](Yin_C_A2647_v1.md#decision-reviewed-multiaffine-support) | Coordinate integrations, integer coefficient bounds, disjoint variables and the zero-budget factorization. |
| support | [Vou26, Corollary 1.6](../audits/literature/Vou26/readme.md#yin) | Comparison of scope with a univariate limit point only. |

### Decision reviewed-minimum-and-equality

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:49 |
| status | proved |
| reason | The two face cases give the sharp gap and all equality types. The incidental display of metadata for C2647 concerned a separate support bound. The reviewer saw no earlier finding on this claim and verified the needed input without the quantitative support bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp first positive logarithmic measure at coordinate width at most one, the full equality classification after removal and the affine dimensions. |
| argument | [Argument](#argument) | Induction by faces, divisibility from reciprocal factors, the sign cube and strict inequalities for one or two active unit binomials. |
| dependency | [C2647](Yin_C_A2647_v1.md#decision-reviewed-multiaffine-support) | Coordinate integrations, integer coefficient bounds, disjoint variables and the zero-budget factorization. |
| support | [Vou26, Corollary 1.6](../audits/literature/Vou26/readme.md#yin) | Comparison of scope with a univariate limit point only. |
| review | [R2631](../audits/reviews/Yin_R_A2631_v1.md#finding) | Independent review of the minimum, full equality classification, dimensions, reciprocal forms, precise inputs and scope of the comparison. |

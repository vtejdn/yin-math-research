---
author: Yin
---

# Transcendence and finite approximation of the stationary formal determinant after reduction

I obtained this obstruction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2235](Yin_C_A2235_v1.md#statement) tests the operator in a finite field group algebra.
Here we can instead test just the coefficients of a single scalar series.
The proof uses the multiplicative identity satisfied before reduction.
Taking only its logarithmic derivative in positive characteristic loses information.

## Statement

### A functional equation

Let \(K=\overline{\mathbb F}_p\) for \(p\ge11\) and \(q\in K\setminus\{0,-1\}\).
Put
\[
             P_-(x)=(x-1)^2,\quad P_+(x)=(x+1)^2,\quad
                       P_0(x)=1+x^2/q .
\]
For an integer \(k\ge1\) take a monic Laurent series \(W(u)=u^k+O(u^{k-1})\) at infinity satisfying
\[
                 W(P_-) W(P_+)=q^{2k} W(P_0)^2 .                    \tag{1}
\]
Then \(W\) is transcendental over \(K(u)\), **even if** \(p\mid k\).

More precisely take any algebraic \(H\in K((u^{-1}))\) agreeing with \(W\) up to
\(H-W=O(u^{-N})\), \(N\ge1\).
Let \(D\) be its algebraic degree and \(h\) the degree in \(u\) of its irreducible equation in \(K[u,z]\) after removing content.
Then
\[
                             N\le k+4hD^2 .                           \tag{2}
\]
For the series \(F(t)=t^k W(1/t)=\sum_{n\ge0}c_n t^n\) this implies the following restrictions.

* If \(a,b\) are polynomials of degree at most \(d\) with \(b(0)\ne0\), and \(F-a/b=O(t^L)\), then \(L\le 6k+4d\).
* Over \(K(t)\) the span of the series
  \[
               \sum_{n\ge0} c_{p^j n+i} t^n,\qquad
                   0\le j\le e,\quad 0\le i<p^j                     \tag{3}
  \]
  has dimension at least \(e+1\), provided all coefficients belong to \(\mathbb F_p\).
  Over a field of \(p^s\) elements the same assertion holds with \(p^s\) in place of \(p\).

### The group obstruction

Take \(T\in M_k(\mathbb C G)\).
Let \(\lambda\) take the identity coefficient of the summed matrix trace.
Suppose
\[
    \lambda(f(T))=\lambda(f(-T)),\qquad
    \lambda(f((1-T)^2))=\lambda(f(q(T^2-1)))                          \tag{4}
\]
for all polynomials, with \(q\in\mathbb C\setminus\{0,-1\}\).
This is necessary in particular for the symmetric law of [C2218 (1)](Yin_C_A2218_v1.md#a-single-law) at \(q=-1/c\).
Use the **summed** traces to form
\[
                 F(t)=\exp\left(-\sum_{n\ge1}
                              \frac{\lambda(T^{2n})}{n}t^n\right).   \tag{5}
\]
Take any finitely generated subring of \(\mathbb C\) containing \(q\) and all coefficients of \(T\), with a reduction to a finite field of characteristic \(p\ge11\) at which \(q\) remains different from zero and minus one.
If \(G\) has no element of order \(p\), (5) has a coefficientwise reduction after adjoining the inverses of integers prime to \(p\).
Writing \(W(u)=u^k F(1/u)\) after reduction, (1) holds and all the conclusions above apply.
Thus on a torsion-free group this test applies at every such reduction.
It includes \(c=1/8\) at all residue characteristics at least eleven.

These conclusions concern the exponential itself.
They do not require or imply here an assertion of transcendence for the ordinary moment series after reduction.

## Argument

### Passing to the formal determinant

First work over the original characteristic zero field.
For a matrix expression \(Z\) define
\[
               W_Z(u)=u^k\exp\left(-\sum_{n\ge1}
                                    \frac{\lambda(Z^n)}n u^{-n}\right).
\]
Thus \(W=W_{T^2}\) before reduction.
We may compute logarithms after removing the leading monomial using the formal logarithm in \(x^{-1}\).
Polynomial identities in a single variable extend coefficient by coefficient under \(\lambda\).
Factoring \((x\pm1)^2-T^2\) into the two commuting linear factors in \(T\) gives
\[
    W_{T^2}((x-1)^2)W_{T^2}((x+1)^2)
           =W_{(1-T)^2}(x^2)W_{(1+T)^2}(x^2).
\]
Indeed the products of the four factors on the two sides agree as polynomials, so the sums of formal logarithms after division by their leading monomials agree.
By (4) both factors on the right equal
\(W_{q(T^2-1)}(x^2)=q^k W_{T^2}(1+x^2/q)\).
This gives (1).

To reduce (5), expand \(T^2\) in labelled edges between the \(k\) matrix indices, with one scalar weight and one group label on each edge.
In the formal trace, group closed walks by their primitive cyclic word, meaning the shortest cyclic block of indexed edges whose repetition gives the walk.
For a primitive word of length \(m\), weight product \(w\) and group product of order \(d\), its \(j\)-fold repetition has \(m\) rooted rotations and contributes only for \(d\mid j\).
An infinite order gives no contributions.
The order is independent of the rotation by conjugacy.
Consequently (5) is the product over the finite orders of
\[
                                (1-w^d t^{md})^{1/d}.
\]
This follows from the factor \(m/(mj)\) in the logarithm.
Only finitely many factors matter to each degree.
Each \(d\) is prime to \(p\), so the root with constant term one is obtained recursively by division by the unit \(d\).
The series therefore reduces as stated.
This is the cyclic counting principle used for the [formal trace tests in C2208](Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series), here keeping individual weights before reduction.
Since \(q\) remains nonzero, we may also invert it.
The multiplicative identity reduces termwise.

### Orders of the three substitutions

We give details of the algebraic estimates over \(K\).
Let \(H\) be a nonzero algebraic Laurent series at infinity, of degree \(D\), with primitive equation
\[
                        \sum_{j=0}^D a_j(u) H^j=0 .
\]
For \(b\in K\cup\{\infty\}\) use the ordinary order of vanishing \(v_b\) in \(u\), using \(1/u\) at infinity.
Extend it to a splitting field by the [valuation extension with base normalization](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation).
Use all \(D\) roots with multiplicity.
Their multiset of orders is determined by the orders of the coefficients.
Indeed
\[
 \min_{j}(v_b(a_j)+j s)
      =v_b(a_D)+\sum_{\text{roots }H_i}\min(v_b(H_i),s)              \tag{6}
\]
as functions of a real \(s\), with zero coefficients omitted.
The minimum on the left adds under multiplication of polynomials, as the least indices attaining the two minima give a unique least index for their sum with no cancellation at that value.
Apply this to the linear factors and read off changes of slope.
The mean pole order, with zeros contributing zero, is
\((v_b(a_D)-\min_j v_b(a_j))/D\) by setting \(s=0\).
Its sum over **all** \(b\) equals \(h/D\), since the minimum is zero at finite points by primitivity and equals \(-h\) at infinity, and the orders of \(a_D\) sum to zero.
Zeros also have finite total order by the reciprocal equation.

For each of the three \(P_i\) the equation for \(H(P_i)\) still has degree \(D\) and is irreducible over \(K(x)\).
Indeed \(K(x)\) over \(K(u)\) via \(u=P_i(x)\) is obtained by adjoining a square root of \(u\) or of \(q(u-1)\) up to translation.
Such a root is absent from \(K(u,H)\subset K((u^{-1}))\) since its order at infinity would be \(-1/2\).
The tower formula now gives the degree.
At a point \(a\) above \(b=P_i(a)\) the distribution of orders for \(H(P_i)\) is therefore the old distribution multiplied by the local degree \(e_i(a)\), by substitution into (6).
Here the local degree is two at infinity and at the critical point of the quadratic, and one elsewhere.

We can take these distributions jointly.
Let \(L\) be the field generated over \(K(x)\) by the three substituted series, of degree \(d'\le D^3\).
For a fixed \(a\) take the images of their triple under all base field embeddings into a normal closure, with equal weights, using one extension of the order at \(a\) there.
Each distinct conjugate of each member occurs equally often since embeddings of an intermediate field extend, with the same number of extensions.
Including inseparable multiplicities does not change this probability distribution.
In particular for \(R\in L^\times\) the sum of the mean orders over all points \(a\) is zero, by applying the product of the roots of its minimal polynomial over \(K(x)\).
If all its conjugates have order zero at every point, the coefficients of its monic minimal polynomial have no poles anywhere by the symmetric function formulas.
They are then constants, so \(R\in K\).

### No algebraic solution

Suppose \(H\) solves (1) with leading monomial \(u^k\).
Write \(Z_i\) for the random order of \(H(P_i)\) at each fixed \(a\).
We have
\[
                      Z_-+Z_+=2 Z_0 .
\]
For finite \(b\) write \(\nu(b)\) for the mean absolute order of \(H\) there.
It is a finite nonnegative measure with finite support.
Taking absolute values and expectations gives
\[
                         2 P_0^*\nu\le P_-^*\nu+P_+^*\nu ,
\]
where the value of \(P_i^*\nu\) at \(a\) is \(e_i(a)\nu(P_i(a))\).
Both sides have the same total mass since all three maps have degree two on the affine line with multiplicities.
Thus equality holds.

Push forward by \(P_0\).
Dividing by four shows that \(\nu\) is stationary for the transition
\[
              b\longmapsto 1+(1\pm\sqrt b)^2/q
\]
with equal weights, counting a repeated value twice.
Indeed the two inverse images under either translated square give the same pair of targets.
Lift each \(b\) to its two equally weighted square roots to get a stationary measure on the \(x\)-line for
\[
                        x\longmapsto \pm\sqrt{1+(1-x)^2/q}.
\]
The support of a nonzero such measure would be a nonempty finite symmetric set closed under both branches, impossible by [C2235](Yin_C_A2235_v1.md#the-finite-field-statement).
Thus at every finite point all three orders vanish on every conjugate.

At infinity the three variables have the same distribution, since all local degrees are two.
The identity \(Z_0=(Z_-+Z_+)/2\) now forces \(Z_-=Z_+\) by taking second moments.
The quotient \(H(P_-)/H(P_+)\) therefore has order zero everywhere on all conjugates and is constant.
Its leading term gives the constant one.
Equation (1) similarly gives \(H(P_-)=q^k H(P_0)\), using the leading terms to choose the sign.

Put \(f(x)=H(x^2)\).
The first identity gives period two, hence period one in odd characteristic.
For \(p\nmid k\) this already contradicts the leading term \(x^{2k}\) by differencing.
For all \(k\), take a positive integer \(m\) with \(q^m=1\).
Then \(f^m\) is invariant under the substitutions
\[
           x\mapsto x-1,\qquad x\mapsto \pm\sqrt{1+x^2/q},
\]
using both identities.
These substitutions act on Laurent series at infinity since their leading terms are nonzero multiples of \(x\), with the square roots obtained recursively.
The orbit \(E\) of \(x\) under arbitrary compositions, including the identity, is finite.
Indeed \(f^m\) is nonconstant and algebraic over \(K(x)\), so \(x\) is algebraic over \(K(f^m)\).
All its images solve a single nonzero polynomial over that field.
By composition \(E\) contains \(z-1\) and both square roots of \(1+z^2/q\) for each \(z\in E\).

The finitely many elements of \(E\) are integral over \(K[x]\) by successive translation and adjoining roots of monic quadratics.
The algebra they generate over \(K[x]\) admits a specialization to \(K\) with \(x=0\).
Indeed \(x\) cannot be a unit there since \(1/x\) is not integral, as seen by clearing any proposed monic equation.
The quotient by \(x\) is a nonzero finite-dimensional \(K\)-algebra, so any maximal ideal gives the required specialization.
The resulting nonempty finite set is closed under the two branches in C2235 by composition.
It is symmetric since one may also include the substitution \(x\mapsto -x\), which fixes \(f^m\), in the orbit from the start.
This is the same contradiction, proving transcendence.

### Contact and coefficient restrictions

For an algebraic approximation \(H\) as in (2), put
\[
                   R=H(P_-)H(P_+)-q^{2k}H(P_0)^2 .
\]
This is nonzero by the preceding argument.
The sum over all points \(a\) of its mean pole orders is at most \(8h/D\).
Indeed either product costs at most the sum of its factor pole orders, and the difference costs at most the sum for the two products.
Each of the four factors counted with multiplicity costs \(2h/D\) by (6) and the quadratic substitutions.
Its mean zero orders have the same total by the sum of orders for \(R\).
At infinity the original Laurent branch gives order at least \(2N-2k\) by subtracting (1).
This branch can be used in the joint calculation by extending the Laurent order from \(L\) to the normal closure, and has weight at least \(1/d'\).
Consequently for \(N>k\),
\[
                       (2N-2k)/d'\le 8h/D .
\]
This proves (2), also trivial for \(N\le k\).

For a rational approximation with \(L>k\) as in the statement take
\(H(u)=u^k a(1/u)/b(1/u)\).
Then \(h\le k+d,\ D=1,\ N=L-k\), proving the specified bound.
For the last assertion let \(Q\) be the size of the coefficient field.
If the spans over \(K(t)\) in (3) for \(Q\) at two successive depths agree, write \(V\) for that finite-dimensional space.
Every generating series at the earlier depth or before is the sum of the \(Q\)-th powers of its next sections multiplied by \(1,t,\ldots,t^{Q-1}\), by the coefficient condition.
Thus \(V\) lies in the span of the \(Q\)-th powers of its elements.
The latter has dimension at most \(\dim V\) by taking powers of a basis.
Hence the two spaces coincide, and \(V\) contains \(F,F^Q,F^{Q^2},\ldots\).
A linear dependence makes \(F\) algebraic, which is impossible.
The dimension therefore increases at every step from one.

The obstruction does not rule out a transcendental series of the prescribed type in a regular group algebra.

## Current assessment

[Selected decision](#decision-reviewed-formal-determinant)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:20 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transcendence, order of contact, section dimensions and application at every indicated reduction. |
| argument | [Argument](#argument) | Cyclic products, pullback orders, finite orbit argument, pole budgets and Frobenius powers. |
| dependency | [C2235](Yin_C_A2235_v1.md#decision-reviewed-residue-obstruction) | No nonempty finite symmetric set closed under both branches. |
| dependency | [The26b U001](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Normalized extension of discrete valuations, without a separability restriction. |
| support | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | The single spectral law and its parameter convention. |
| support | [C2208](Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) | Earlier cyclic counting and formal integrality tests. |

### Decision reviewed-formal-determinant

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:24 |
| status | proved |
| reason | R2209 confirms the three simultaneous substitutions, valuation and orbit arguments and degree bounds. The Newton polygon attribution raised there is supplied by the generalized Gauss valuation in Tem19, with the direct proof unchanged. The ordinary moment series remains separate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transcendence, order of contact, section dimensions and application at every indicated reduction. |
| argument | [Argument](#argument) | Cyclic products, pullback orders, finite orbit argument, pole budgets and Frobenius powers. |
| dependency | [C2235](Yin_C_A2235_v1.md#decision-reviewed-residue-obstruction) | No nonempty finite symmetric set closed under both branches. |
| dependency | [The26b U001](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Normalized extension of discrete valuations, without a separability restriction. |
| support | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | The single spectral law and its parameter convention. |
| support | [C2208](Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) | Earlier cyclic counting and formal integrality tests. |
| support | [Tem19](../audits/literature/Tem19/readme.md#generalized-gauss-valuation) | Newton polygon calculation (6) by the generalized Gauss valuation of Section 1.2.12 and Exercise 1.2.13, checked for attribution after R2209 and proved locally. |
| review | [R2209](../audits/reviews/Yin_R_A2209_v1.md#finding) | Independent inspection of (1)–(6), including arbitrary characteristic divisibility of the matrix size and both approximation tests. |

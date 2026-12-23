---
author: Yin
---
# A sharp information bound for choosing an integer polynomial after seeing a phase

The cost of a polynomial in this bound depends on its degree and logarithmic Mahler measure.
It is independent of the number of terms.
A discriminant estimate controls clusters of distinct roots.
Counting all possible small irreducible factors gives one integrable exceptional term shared by every polynomial.
The logarithmic loss after removing this term has a uniform Gaussian tail.

I developed this estimate for Yin on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It concerns a single Haar phase, allowing many degrees and repeated use of that same phase in each candidate.
The purpose is to control the maximal minors of a matrix restricted to a choice of cyclic cosets that may itself depend on the phase.

## Statement

Let \(Z\) have normalized Haar law \(m\) on the circle.
Choose a nonzero Laurent polynomial \(P\) over \(\mathbb Z\) at random, with arbitrary dependence on \(Z\).
Use natural logarithms, \(\log^- u=\max(0,-\log u)\), and let
\[
  D(P)=\max\operatorname{supp}P-\min\operatorname{supp}P,\qquad
  h(P)=\int\log|P(z)|\,dm(z),\qquad
  W(P)=\sqrt{D(P)(D(P)+h(P))}.
\]
Thus \(h(P)\) is the logarithmic Mahler measure and is nonnegative.
Set a quotient by \(W(P)\) below to zero for monomials, whose negative logarithm vanishes.

Write \(p_Q=\Pr(P=Q)\) and use conditional probabilities \(p_Q(z)=\Pr(P=Q\mid Z=z)\).
The mutual information of the choice and the phase is
\[
         I(P;Z)=\int\sum_{Q:p_Q>0} p_Q(z)
                          \log\frac{p_Q(z)}{p_Q}\,dm(z),            \tag{1}
\]
with zero summands at \(p_Q(z)=0\).
It is bounded by the entropy \(H(P)=\sum p_Q\log(1/p_Q)\), with equality for a measurable function of the phase.
For an absolute constant \(C\),
\[
 \boxed{\quad
     \mathbb E\left[\left(\frac{\log^- |P(Z)|}{W(P)}\right)^2\right]
                  \le C(1+I(P;Z)).\quad}                          \tag{2}
\]
In particular
\[
      \mathbb E\log^-|P(Z)|
          \le C\sqrt{\mathbb E[W(P)^2]}\sqrt{1+I(P;Z)}              \tag{3}
\]
with a possible change in the absolute constant, when the quantities on the right are finite.
A choice from \(N\) fixed candidates can use \(\log N\) in place of \(I(P;Z)\).

The square root in (3) is optimal.
For arbitrarily large integers \(k\) there is a list of at most \(\exp(Ck)\) nonzero integer polynomials with degrees at most \(k\) and sums of absolute coefficients at most \(\exp(Ck)\) such that at **every** phase \(z\) some member satisfies
\[
                        |P(z)|\le \exp(-c k^{3/2})                 \tag{4}
\]
for an absolute \(c>0\).
Here and below the choices in a list need only be measurable.
These examples concern scalar polynomials, with no assertion that a fixed group matrix realizes the choices.

## Argument

### Roots of one irreducible factor

Remove a Laurent monomial to make the smallest exponent zero.
For an irreducible primitive nonconstant factor \(Q\in\mathbb Z[z]\) choose positive leading coefficient \(a\), degree \(d\), roots \(\alpha_1,\ldots,\alpha_d\) and put \(w=w(Q)=\sqrt{d(d+h(Q))}\).
Use [integer polynomial factorization](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) and the [circle formula](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices), so that
\[
                 h(Q)=\log a+\sum_i\log\max(1,|\alpha_i|).
\]
In particular \(w\ge d\ge1\).
The roots are distinct in characteristic zero.
Their discriminant has absolute value at least one, since
\(a^{2d-2}\prod_{i<j}(\alpha_i-\alpha_j)^2\) is a nonzero integer.
For the integrality, consider the matrix with columns the coefficient vectors of \(z^j Q\) for \(0\le j<d-1\) and \(z^j Q'\) for \(0\le j<d\), up to degree \(2d-2\).
The top-degree row is divisible by \(a\).
Eliminating the top \(d-1\) degrees with the first columns gives determinant up to sign \(a^{d-1}\) times the determinant of multiplication by \(Q'\) modulo \(Q\).
Evaluation at the roots makes the latter \(\prod_i Q'(\alpha_i)\), giving the asserted integer after division by \(a\).
Degree one gives discriminant one.

For a fixed \(z\) let \(N(t)\) count the roots with \(|z-\alpha_i|<e^{-t}\).
For \(t\ge0\), use the general bound \(2\max(1,|\alpha_i|)\max(1,|\alpha_j|)\) on pair distances.
Among the \(N(t)\) nearby roots use \(2e^{-t}\), saving at least \(e^{-t}\) as a factor for each pair.
Thus
\[
       N(t)(N(t)-1)t\le d(d-1)\log 2+2(d-1)h(Q)\le 2w^2.            \tag{5}
\]
For \(t>0\) the excess \((N(t)-1)_+\) is at most \(\sqrt 2 w/\sqrt t\).
It remains to bound the one closest root, including the case of linear factors.

### One exceptional term for all factors

Write \(\ell_\alpha(z)=\log^-|z-\alpha|\) and \(T_Q(z)=\max_i\ell_{\alpha_i}(z)\).
For every complex \(\alpha\), the circle measure of \(\ell_\alpha>t\) is at most \(C e^{-t}\) for \(t\ge0\), by the chord length of the intercepted arc.
For \(s\ge1\) there are at most \(\exp(C_0s)\) factors \(Q\) with \(w^2\le s\), with an absolute constant \(C_0\).
Indeed \(d\le\sqrt s\), and every coefficient is bounded by \(2^d e^{h(Q)}\le 2^d e^{s/d}\) by expansion of the root product.
Counting the \(d+1\) integer coefficients and summing over \(d\) gives the bound.
Choose \(C_1>C_0+2\) and set
\[
             B(z)=\sup_Q\big(T_Q(z)-C_1 w(Q)^2\big)_+ .
\]
Summing the arc bounds over all \(Q\) grouped by \(\lfloor w(Q)^2\rfloor\) gives \(m(B>t)\le C e^{-t}\) for \(t>0\), since the extra factor \(d\) is at most \(\sqrt{\lfloor w(Q)^2\rfloor+1}\).
In particular \(B\) has finite second moment independent of any chosen list.

For \(u\ge1\),
\[
\begin{aligned}
 \sum_i\min(\ell_{\alpha_i}(z),u)
     &=\int_0^u N(t)\,dt\\
     &\le \min(T_Q(z),u)+2\sqrt2 w\sqrt u\\
     &\le C w\sqrt u+B(z).                                        \tag{6}
\end{aligned}
\]
The last step uses \(\min(C_1 w^2,u)\le\sqrt{C_1}w\sqrt u\).

### An exponential moment and the cost of selection

Take any fixed candidate \(R\).
List the nonconstant primitive factors with multiplicities as \(Q_j\), omitting the initial monomial.
Since the remaining content is a nonzero integer, the logarithmic Mahler measures add with a nonnegative contribution from that content.
Consequently
\[
           \sum_j w(Q_j)\le
              \sqrt{\sum_j d_j\,\sum_j(d_j+h(Q_j))}\le W(R).
\]
The number of factors is at most \(D(R)\le W(R)\).
The negative logarithm is bounded by the sum of \(\ell_\alpha\) over all roots of these factors with multiplicity.
By (6) we obtain for \(W(R)>0\)
\[
 \frac{\log^-|R(z)|}{W(R)}
      \le C\sqrt u+B(z)
                   +\frac1{W(R)}\sum_\alpha(\ell_\alpha(z)-u)_+.     \tag{7}
\]
The last term has mean at most \(C e^{-u}\) by integration of the arc estimate, since there are \(D(R)\) roots.
With
\[
       Y_R(z)=\left(\frac{\log^-|R(z)|}{W(R)}-B(z)-1\right)_+ ,
\]
Markov's inequality gives \(m(Y_R>C\sqrt u)\le C e^{-u}\) for \(u\ge1\).
Integration yields absolute constants \(b>0,\ M<\infty\) such that
\[
                   \int e^{bY_R^2}\,dm\le M                          \tag{8}
\]
for every candidate, including monomials by convention.

Let \(\mu\) be the joint law of \((P,Z)\), \(\nu\) the product of its marginals and \(r=d\mu/d\nu\), which is \(p_Q(z)/p_Q\) on the component \(Q\).
Thus the integral of \(\log r\) against \(\mu\) is (1).
The negative part is integrable since \(-r\log r\) is bounded above.
The upper bound by entropy follows from \(p_Q(z)\le1\) and equality holds for a deterministic choice.
For \(N\) candidates the entropy bound follows by Jensen applied to \(1/p_Q\).
Assume (1) finite.
For a bounded truncation \(V=\min(bY_P(Z)^2,L)\) at \(L>0\), Jensen gives
\[
      \int V\,d\mu-I(P;Z)
        =\int \log(e^V/r)\,d\mu
        \le \log\int e^V\,d\nu\le \log M .
\]
This also gives nonnegativity of the information by taking \(V=0\) in the first inequality.
Let \(L\) increase and use the finite second moment of \(B(Z)\) under the unchanged circle marginal.
This proves (2), and Cauchy–Schwarz gives (3).

### Sharpness

Let \(s\) be a large integer, \(k=s^2\) and \(L=\lceil e^s\rceil\).
At any fixed circle point evaluate all polynomials of degree at most \(s\) with coefficients in \(\{0,\ldots,L\}\).
The \((L+1)^{s+1}\) values counted with labels lie in a square of side \(2(s+1)L\).
Dividing each side into \(\lfloor (L+1)^{(s+1)/2}/2\rfloor\) equal intervals puts two distinct labels in a common subsquare.
The nonzero difference polynomial \(Q\) has value of modulus at most \(\exp(-c s^2)\) for all large \(s\), with an absolute constant \(c>0\).
Use the list of \(Q^s\) over all nonzero difference polynomials.
It has at most \((2L+1)^{s+1}\) entries, their degrees are at most \(s^2\), and their coefficient sums in absolute value are at most \(((s+1)L)^s\).
Choosing the first entry satisfying (4) is measurable.
Here \(W(P)\le Ck\) since the logarithmic Mahler measure is at most the logarithm of the coefficient sum.
Thus (3) cannot use an exponent below \(1/2\) on the information term with the same polynomial cost.

### Scope and comparison

On 23 December 2026 UTC I searched for small values of integer polynomials, discriminants, logarithmic Mahler measure and the cost of choosing among finitely many candidates.
[C542](Yin_C_A0542_v1.md#statement) bounds a different comparison using the number of occurrences of each independent lamp and the entropy of the color.
Here repeated roots and a phase-dependent choice are both allowed, and the degree span enters explicitly.
The estimates (5)–(8) and the matching list construction are proved here.

## Current assessment

[Selected decision](#decision-reviewed-polynomial-information)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:17 |
| status | open |
| reason | The factor estimate, arbitrary dependent choice and sharpness argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mutual information controls the normalized second moment of the negative logarithm, with a matching first moment exponent. |
| argument | [Argument](#argument) | Root clusters, a single exceptional function, change of measure and a list from differences of integer polynomials. |
| dependency | [C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Integer Laurent polynomial factorization and logarithmic Mahler measure. |
| dependency | [C542](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | The circle formula and its one-variable normalization. |

### Decision reviewed-polynomial-information

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:24 |
| status | proved |
| reason | The exceptional term has bounded second moment under the unchanged Haar marginal. The remaining Gaussian tail gives the information bound, and the difference list realizes its exponent. The discriminant normalization is now attributed below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mutual information controls the normalized second moment of the negative logarithm, with a matching first moment exponent. |
| argument | [Argument](#argument) | Root clusters, a single exceptional function, change of measure and a list from differences of integer polynomials. |
| dependency | [C566](Yin_C_A0566_v1.md#logarithms-on-finitely-generated-subgroups) | Integer Laurent polynomial factorization and logarithmic Mahler measure. |
| dependency | [C542](Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | The circle formula and its one-variable normalization. |
| support | [Coste, Proposition 1.20](../audits/literature/Cos00/readme.md#resultant-and-discriminant-for-an-arbitrary-leading-coefficient) | Attribution for the nonmonic discriminant identity, specialized at the full size and proved locally. |
| review | [R1331](../audits/reviews/Yin_R_A1331_v1.md#finding) | Independent review of all estimates, the example and the original dependencies. |

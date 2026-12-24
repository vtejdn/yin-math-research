---
author: Yin
---
# Sampling rows and columns at the exact rank with a finite logarithmic cost

For any bounded convolution matrix select a stationary set of columns using the projection onto the orthogonal complement of its kernel.
Use the range projection to select rows.
The resulting submatrix is injective with dense range on the selected spaces.
Even if the original logarithm diverges, one can integrate the difference of the two small singular counts.
The cost is exactly half the sum of two entropies, hence at most half the number of row and column types times \(\log2\).

I developed these bounds for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the entropy calculation of C1631](Yin_C_A1631_v1.md#statement).
For the qualitative projection result compare [Lyons, Theorem 7.2](../audits/literature/Lyo03/readme.md#unaudited-discovery-overview).
The quantitative estimate below controls the integral through an arbitrary threshold.

## Statement

### Projection sampling

Use the [covariant fields, root sum trace \(\mathrm t\), conditional determinantal laws and entropy \(h\) of C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix).
Take an invariant background sigma field and when computing \(h\) include in the conditioning an independent order of uniform labels.
All original operators are known in the background.
Use \(r\) for the trace of the range projection, and
\[
 b_A(s)=\mathrm t\mathbf1_{(0,s]}(|A|),\qquad
 \mathcal P(A)=\int_{(0,\infty)}\log t\,d\mu_{|A|}(t)
\]
for the small positive singular mass and the logarithmic integral omitting zero.

Let \(P\) be an orthogonal projection on \(n\) types.
Sample the diagonal projection \(E\) of a set with conditional determinantal law of \(P\) given the background.
Write \(h_E\) for its entropy as above.
Then \(PE:E\to P\), using projections also to denote their ranges, is injective with dense range,
\[
 \begin{split}
          \mathrm t(E)&=\mathrm t(P),\qquad
                  -2\mathcal P(PE)=h_E\le n H(\mathrm t(P)/n),\\
          \mathrm t_E\log(I_E+s^2|PE|^{-2})&\le 2n\operatorname{arsinh}s,
                  \qquad b_{PE}(s)\le 2ns/\log2                     \tag{1}
 \end{split}
\]
for all \(s>0\).
Here \(H\) is the binary entropy with natural logarithms, the trace on \(E\) is restricted and \(I_E\) is the identity there.
For **any** stationary diagonal selection with the same trace, \(h_E\) is at most minus twice the full logarithm of \(PE\) on \(E\), counting its kernel there.

### A submatrix on the support dimension

Take a uniformly bounded stationary operator \(T\) on \(n\) input types and \(m\) output types, over any countable group.
Let \(P,Q\) be the supports of \(|T|,|T^*|\) respectively.
Sample diagonal projections \(E,F\) from \(P,Q\) respectively, with any jointly stationary coupling of the conditional laws.
Then
\[
      T'=FTE:E\to F
\]
is injective with dense range, and
\[
          r(T')=\mathrm t(E)=\mathrm t(F)=r(T),\qquad
          \mathcal P(T')=\mathcal P(T)-(h_E+h_F)/2 .                 \tag{2}
\]
In fact \(b_{T'}\ge b_T\) and
\[
        \boxed{\quad\int_0^\infty (b_{T'}(t)-b_T(t))\frac{dt}{t}
                                      =(h_E+h_F)/2.\quad}           \tag{3}
\]
Even for \(\mathcal P(T)=-\infty\), the integrand in (3) is nonnegative with finite integral.
For all \(0<a\le1\) and \(s>0\),
\[
 \begin{split}
      b_{T'}(s)&\le b_T(s/a^2)+2(n+m)a/\log 2,\\
      \int_0^s (b_{T'}(t)-b_T(t))\frac{dt}{t}
          &\le (n+m)\operatorname{arsinh}a+
                           \int_s^{s/a^2} b_T(t)\frac{dt}{t}.        \tag{4}
 \end{split}
\]
All statements also hold for selection on one side only, dropping the entropy and size of the other side and replacing \(a^2\) by \(a\).
For this convention use the original support space on the side without selection.

In particular for a family of fixed sizes the property
\[
           \lim_{s\downarrow0}\sup_T
                \int_{(0,s]}\log(1/t)\,d\mu_{|T|}(t)=0
\]
is equivalent for the original and the sampled matrices.
Individual determinant class and uniform lower bounds at fixed sizes are also equivalent by (2).
For integral group-ring matrices the sampled operators have the original entries at retained row and column sites.
They are random operators and need not themselves be group-ring matrices.

## Argument

### Complementary corners

For the projection \(P\) and any \(E\) of the stated trace, the matrix \(Z\) of C1631 satisfies
\[
           Z^*Z=EPE+(I-E)(I-P)(I-E).
\]
Here and below \(I\) denotes the appropriate identity operator.
The first summand as an operator on \(E\) and the second on \(I-E\) have identical measures off the value one.
In fact their differences from their respective identities, taken with the positive sign, are
\[
                E(I-P)E,\qquad (I-E)P(I-E).
\]
By polar decomposition transfer the original first summand to \(PEP\) on \(P\), preserving its entire law since the traces of \(E,P\) agree.
Its difference from \(I_P\) is \(P(I-E)P\), with the same positive law as the second displayed difference.
This proves the assertion, including the mass of the original summands at zero.

For determinantal sampling the trace equality follows by one-site probabilities.
By [C1631 (1)](Yin_C_A1631_v1.md#entropy-and-singular-values) the full integral of \(\log|Z|\) is \(-h_E\).
It is twice that of \(\log|PE|\) on \(E\) by the complementary corner calculation.
Thus \(PE\) is injective there and has dense range in \(P\) by the trace equality.
Jensen's inequality for \(H\) bounds \(h_E\) as in (1), and the estimates in C1631 (2) apply to the first summand by positivity.
For a general law, C1631 (1) gives the asserted inequality, including a possible infinite cost.

### Cost of an injective contraction

Use the full logarithm on the indicated domain for an injective operator with dense range.
A finite chain of such operators acts between equivalent projections.
Identify the projections using the partial isometries of the factors and apply [multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) in one corner with its restricted trace.
The product remains injective with dense range and its logarithm is the sum of those of the factors, even with negative infinity for bounded factors.
Use zero logarithm on zero spaces.

In particular let \(A\) be any bounded injective operator with dense range between such spaces and \(X\) a preceding injective contraction with dense range.
We claim
\[
                   b_{AX}\ge b_A,\qquad
     \int_0^\infty(b_{AX}(v)-b_A(v))\frac{dv}{v}
                                         =-\mathcal P(X).          \tag{5}
\]
The first comparison follows from \(AXX^*A^*\le AA^*\) and equal total ranks by intersecting the high and low spectral spaces, as in [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
If both \(A,X\) have finite logarithms, integration using any common upper norm bound and multiplicativity gives (5) immediately.

For general \(A,X\) use the polar identifications to work in a common corner with \(X\) positive.
Replace \(|A|\) in its polar decomposition by \(\max(|A|,\eta I)\) to give \(A_\eta\).
First assume \(X\ge a I\) for some \(a>0\).
The positive laws for \(A_\eta,A_\eta X\) converge weakly to the corresponding laws for \(A,AX\) by norm convergence, since all are injective in the corner.
Thus the integrals of the count difference converge on each compact interval in \((0,\infty)\) by bounded convergence at continuity points.
The integral through \(s>0\) for the approximants is bounded by
\[
       \int_0^s (b_{A_\eta}(t/a)-b_{A_\eta}(t))\frac{dt}{t}
          \le b_A(s/a)\log(1/a),
\]
using \(A_\eta X^2 A_\eta^*\ge a^2 A_\eta A_\eta^*\) and \(b_{A_\eta}\le b_A\).
The bound tends to zero with \(s\), and the norm bounds are uniform at the upper end.
This proves (5) for \(X\ge a I\).
Now replace \(X\) by \(X_a=\max(X,a I)\), with \(0<a\le1\).
As \(a\downarrow0\), \(A X_a^2 A^*\) decreases in operator order and converges in norm to \(AX^2 A^*\).
The count differences increase to those of (5) almost everywhere.
Monotone convergence on both sides proves the claim without any logarithmic assumptions.
The assertion for a factor on the left follows by taking adjoints.

### Two contractions at positive thresholds

Apply these facts on the indicated supports to the product
\[
                            (FQ)\, T\, (PE).
\]
Its outer factors are contractions of the form in (1), up to adjoint.
This proves (2) and (3) by additivity of (5).
Use polar identifications to write the product as \(Y A X\) with \(X,Y\) positive contractions, \(A\) having the same positive law as \(T\).
Replace both by \(X_a,Y_a\) as above.
The resulting product \(B=Y_a A X_a\) satisfies \(b_B(t)\le b_T(t/a^2)\) by the two lower bounds, applied on the right and then on the left.
Restoring the original factors amounts to using two more contractions, \(X_a^{-1}X\) on the right and \(YY_a^{-1}\) on the left.
The difference from \(B\) has rank at most the sum of the two discarded tail masses,
\[
                 r(YAX-B)\le b_X(a)+b_Y(a).
\]
The lower spectral counts can increase by at most this much by intersecting with the kernel of the difference, using equal ranks of the products.
This proves the first inequality in (4).

By (5) the integral of the count difference from \(B\) through any \(s\) is at most
\[
       \mathrm t\log^+(a X^{-1})+\mathrm t\log^+(a Y^{-1})
                                      \le(n+m)\operatorname{arsinh}a .
\]
Indeed use \(\log^+ v\le\tfrac12\log(1+v^2)\) and (1).
The count difference between \(B\) and the original \(T\) integrates through \(s\) to at most the last term of (4), by integrating the difference \(b_T(t/a^2)-b_T(t)\) first from a positive lower endpoint.
The same reasoning with one contraction proves the one-sided assertions.

Finally for \(0<s<1\) the small logarithmic integral in the statement equals
\[
               b_T(s)\log(1/s)+\int_0^s b_T(t)\frac{dt}{t}
\]
by integration of nonnegative functions, and likewise for \(T'\).
The comparison \(b_{T'}\ge b_T\) proves one implication.
For the other use \(a=s^{1/4}\) in (4).
The extra integral over \([s,\sqrt s]\) is bounded by the original integral of the count through \(\sqrt s\).
The mass term is bounded by twice \(b_T(\sqrt s)\log(1/\sqrt s)\) plus a constant times \(s^{1/4}\log(1/s)\).
All these terms vanish uniformly under the stated condition.
This choice works also for selection on one side by the same upper bounds.

## Current assessment

[Selected decision](#decision-reviewed-exact-rank-sampling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:30 |
| status | open |
| reason | The two projection laws, integral at the divergent endpoint and the uniform comparisons await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Selection on either or both sides at exactly the support dimension, entropy cost, positive counts, integrated differences even in the divergent case and uniform integrability. |
| argument | [Argument](#argument) | Compare complementary projections, compute the integrated cost of multiplying by an injective contraction via two spectral cuts, then truncate both sampling factors at one positive threshold. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinantal laws, entropy comparison and the sampled singular estimates (1) and (2). |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity of the full logarithm in a common finite corner. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Spectral comparison by intersection, including perturbations of small rank. |
| support | [Lyons](../audits/literature/Lyo03/readme.md#unaudited-discovery-overview) | Qualitative result on completeness of the sampled restriction. |

### Decision reviewed-exact-rank-sampling

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:34 |
| status | proved |
| reason | I accept the proof after checking equality off one in the two corners, the monotone cost for an arbitrary injective product and both directions of uniform integrability against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Selection on either or both sides at exactly the support dimension, entropy cost, positive counts, integrated differences even in the divergent case and uniform integrability. |
| argument | [Argument](#argument) | Compare complementary projections, compute the integrated cost of multiplying by an injective contraction via two spectral cuts, then truncate both sampling factors at one positive threshold. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional determinantal laws, entropy comparison and the sampled singular estimates (1) and (2). |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity of the full logarithm in a common finite corner. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Spectral comparison by intersection, including perturbations of small rank. |
| support | [Lyons](../audits/literature/Lyo03/readme.md#unaudited-discovery-overview) | Qualitative result on completeness of the sampled restriction. |
| review | [R1592](../audits/reviews/Yin_R_A1592_v1.md#finding) | Independent inspection of both sampling laws, the relative integral including divergence, the threshold estimates and the uniform statements. |

---
author: Yin
---
# A logarithmic bound for integer Laurent polynomials selected by measurable functions of the lamps

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route).
In a Bernoulli crossed product the coefficients at a row may depend on the very Haar variables that occur as monomials in that row.
We compare the matrix with one using a fresh independent Haar field for the monomials.
The estimate is uniform in the exponents and the measurable choices.

## Statement

Let \(\Gamma\) be a countable discrete sofic group acting by permutations on a countable set \(X\) with finite point stabilizers.
Write \(L=\mathbb Z^{(X)}\) and \(G=L\rtimes\Gamma\).
Use the left regular representation, group trace summed on matrix diagonals, and [Fourier coordinates as in C468](Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site).
Thus \(\omega\in\mathbb T^X\) has product Haar law and \(s\omega\) has coordinate \((s\omega)_x=\omega_{s^{-1}x}\).
Let \(f:\mathbb T^X\to\mathcal C\) be any measurable function with finite nonempty range of possible colors \(\mathcal C\).
It may use infinitely many coordinates.
For \(s\in\Gamma\) put \(y_s=f(s\omega)\).

Take positive integers \(m,n\) and a finite list of terms \(e\).
Each has a row \(i_e\), column \(j_e\), shift \(g_e\in\Gamma\), lamp exponent \(b_e\in L\) and weight \(a_e:\mathcal C\to\mathbb C\), which may take zero values.
Consider the \(m\)-by-\(n\) operator
\[
           (A\xi)_i(s)=
             \sum_{e:\,i_e=i}a_e(y_s)\,\omega^{s^{-1} b_e}
                                   \xi_{j_e}(g_e^{-1}s),            \tag{1}
\]
where \(\omega^b=\prod_x\omega_x^{b(x)}\).
Let \(A'\) replace \(\omega\) in the monomials alone by a fresh independent Haar field, keeping \(y\) unchanged.
The two matrices belong to the respective group von Neumann algebras for \(G\) and \((L\oplus L)\rtimes\Gamma\), by multiplication in Fourier coordinates.
Their traces are given by the expected diagonal at \(s=1\).
Use
\[
 F_\epsilon(A)=\tfrac12\operatorname{tr}\log(A^*A+\epsilon I_n),
 \qquad
 \mathcal P(A)=\int_{(0,\infty)}\log u\,d\mu_{|A|}(u)
\]
for \(\epsilon>0\), with the [zero-omitted convention](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant), and write \(\nu(A)=\mu_{|A|}(\{0\})\).

Put
\[
 \begin{split}
 b&=\sum_e|\operatorname{supp} b_e|,\qquad
 h=\sum_e\sum_{x\in\operatorname{supp} b_e}|\operatorname{Stab}_\Gamma(x)|,
 \qquad K=\max(2,2^h),\\
 H(f)&=-\sum_{c\in\mathcal C}\Pr(f=c)\log\Pr(f=c),\qquad 0\log0=0,\\
 B&=\inf_{0<t\le1/(4K)}
           \left(48 K^3 b\,t+\frac{H(f)}t\right).
 \end{split}
\]
If \(b=0\) take \(B=0\).
No common bound on stabilizer orders away from these supports is needed.

1. For arbitrary complex weights,
   \[
             |F_\epsilon(A)-F_\epsilon(A')|\le B
                        \quad(\epsilon>0),\qquad
             \nu(A)=\nu(A').                                       \tag{2}
   \]
   The two omitted-zero logarithms are either both finite and differ by at most \(B\), or both equal to \(-\infty\).
2. If the weights are integers, then
   \[
                      \mathcal P(A')\ge0,\qquad
                      \mathcal P(A)\ge-B.                           \tag{3}
   \]
   One can replace \(H(f)\) by \(\log|\mathcal C|\), so this is a finite bound even if the weights and exponents grow arbitrarily with all indicated counts bounded.

In particular on the regular site set of a sofic group, arbitrary measurable bits, including several bits recorded together, may select the integer coefficients without producing divergence or a change of rank compared with independent monomials.
This applies to a shift along \(\mathbb Z\) with tests of the Haar letters against prescribed measurable subsets of the circle, even if the tests use other sites as well.
Such tests generally lie outside the integral group ring.
The theorem concerning them is a bound for a larger class of operators in the actual group von Neumann algebra.
It makes no assertion for noncommuting site operators in place of the scalar tests.
For constant colors, (3) recovers the integral lower bound on the corresponding group rings.
For example \(A=\mathbf1_{\{|1-\omega_0|<1\}}(1-\omega_0)\) at the origin on \(\mathbb Z\) has a strictly negative finite logarithm, while its independent version has logarithm zero by the circle formula.

## Argument

### One variable in a determinant

Let \(Q(z)=\sum_{a\in I}q_a z^a\) be a vector of Laurent polynomials in one variable with \(|I|\le K\) and \(H=\max_a\|q_a\|>0\), using a Euclidean norm.
For Haar \(z\), put \(V=\log(\|Q(z)\|/H)\).
Then
\[
                 \Pr(|V|>u)\le 6K e^{-u/K}\qquad(u\ge0).           \tag{4}
\]
Indeed \(V\le\log K\).
Apply a norm-one linear functional taking absolute value \(H\) on a coefficient of that norm.
The resulting scalar polynomial, after removing a Laurent monomial, has coefficient height \(H\) and at most \(K\) terms.
For one term the lower tail is empty.
For \(k\ge2\) terms [Dobrowolski, Theorem 1.1, p. 484](../literature/pdf/Dob17.pdf#page=1) bounds it by
\[
           (k-1)(12\sqrt2/\pi)^{(k-2)/(k-1)} e^{-u/(k-1)} .
\]
This proves (4).
I checked the theorem in the published 2017 paper and the scaling, reciprocal polynomial and induction on pp. 486–487.
I accept the stated small-value estimate without rechecking the cited estimate from Lawton on the set where the derivative is large.
A bounded search that day on sparse Laurent polynomials, determinant class for Bernoulli actions and sofic determinant estimates supplied this input.
We use its one-variable exponent separately at every site.

For integer \(j\ge2\), integration gives
\[
       \mathbb E|V-\mathbb EV|^j\le 2^j\mathbb E|V|^j
                                         \le 6K j!(2K)^j .
\]
Expanding the exponential, the constant term is one, the linear term vanishes and the series of higher absolute moments is summable at \(|t|\le1/(4K)\).
Thus
\[
        \log\mathbb E e^{t(V-\mathbb EV)}
                   \le 6K\sum_{j\ge2}(2K|t|)^j
                   \le 48K^3 t^2.                                 \tag{5}
\]
In particular the bound is independent of \(H\), the vector size and the degrees.

Let \(D\) be a finite rectangular matrix of Laurent polynomials in \(q\) independent Haar variables, with \(p\) columns, and write
\[
              U=\tfrac12\log\det(D^*D+\epsilon I_p).
\]
Its exponential is the Euclidean norm of the vector of all maximal column minors of the vertical stack of \(D\) and \(\sqrt\epsilon I_p\), by the exterior product of the columns.
Suppose that, for each variable, the union of its exponent sets in all these minors has size at most \(K\).
Conditional on every other variable, (5) holds for the centered \(U\), since the identity minor prevents zero norm.
Reveal the variables successively and take differences of the successive conditional expectations of \(U\).
Given the past, each such difference is the average over the future of \(U\) minus its mean in the current variable with the other variables fixed.
Convexity of the exponential and (5) therefore bound the conditional exponential moment of the difference by \(\exp(48K^3 t^2)\).
Iterating conditional expectations gives
\[
               \log\mathbb E e^{t(U-\mathbb EU)}
                       \le 48K^3 q t^2\qquad (|t|\le1/(4K)).        \tag{6}
\]
Here \(\epsilon>0\) is fixed but the bound is uniform down to zero.

### A choice among finitely many matrices

Suppose \(D=D_y\) can be selected by a finite random variable \(Y\) on the same space, with any dependence on the Haar variables.
Use (6) for the function \(U_y\) of each fixed matrix, assuming the same bounds \(q,K\).
For a value of probability \(p_y>0\) and \(0<t\le1/(4K)\), Jensen's inequality and restriction of the two exponential integrals to \(Y=y\) give
\[
      |\mathbb E(U_y\mid Y=y)-\mathbb E U_y|
                 \le 48K^3 q t+t^{-1}\log(1/p_y).
\]
Averaging with weights \(p_y\) compares the selected mean with the mean after drawing the monomials independently of \(Y\).
The right side becomes \(48K^3 q t+H(Y)/t\).

For integer coefficients, the independent mean of the sum of logarithms of positive singular values is nonnegative.
For a fixed matrix of generic rank \(r>0\) take a nonzero \(r\)-minor \(P\).
The rank equals \(r\) almost everywhere, since a nonzero Laurent polynomial vanishes on a Haar null set.
The product of positive singular values is then at least \(|P|\) by taking the \(r\)-th exterior power.
The integral of \(\log |P|\) is nonnegative by successive applications of the [circle formula](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel), taking the leading coefficient in each variable and finishing with a nonzero integer.
At each step the leading coefficient is nonzero almost everywhere in the remaining variables, and the positive part is bounded, so the successive lower bounds also justify integrability.
For \(r=0\) the sum is zero.
The assertion follows by averaging over the independent choice of matrix.

### Finite permutation models

First take \(f\) depending on finitely many coordinates.
For each orbit of sites used by these coordinates or any \(b_e\), fix an origin \(o\) and its finite stabilizer \(H_o\).
Write each needed \(x\) on this orbit as \(d_x o\).
We need only finitely many such orbits at this stage.
Use [sofic approximations](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) by permutations \(\sigma(g)\) of finite sets \(V\), with left actions on sites and \(\sigma(1)=1\).
In the convention of right actions take the permutations given by inverse words.
On any fixed finite list the products agree with multiplication and distinct elements give distinct images on a proportion tending to one.
Indeed choose word lifts for the required elements in a finitely generated subgroup, apply the fixed word tests to their products and discrepancies, and use the union bound.
One may keep the same finitely generated subgroup for this cylinder calculation, using the shifts, the transporters \(d_x\) and the finite stabilizers.

For each origin separately partition \(V\) into sets of size at most \(|H_o|\).
On the good points of the \(H_o\)-action use its orbits, leaving bad points singleton.
Concretely, at a good point \(v\) the images \(\sigma(h)v\), \(h\in H_o\), are distinct and all the products \(\sigma(h)\sigma(k)v=\sigma(hk)v\) hold.
Each of these images is good by the same equalities, so the prescription gives a partition.
Denote by \([v]_o\) the class of \(v\).
Choose independent Haar variables \(Z_{o,C}\) on all classes and origins.
At row site \(v\) read lamp \(x\) by
\[
                     Z_{o,[\sigma(d_x)^{-1}v]_o}.                  \tag{7}
\]
Use the resulting local array for the color and for the monomials, and \(\sigma(g_e)^{-1}v\) for the input site of a term.
For the independent version use a second independent family of Haar variables in (7) for the monomials alone.

For a fixed finite set of row translates \(\sigma(s)v\), the coincidence pattern in (7) is the same at almost all root sites as for the actual variables \(\omega_{s^{-1}x}\).
Indeed for sites of the same orbit the equality test between positions \((s,x),(r,x')\) is
\[
         d_{x'}^{-1}r=h_0d_x^{-1}s\quad\text{for some }h_0\in H_o .
\]
This is exactly \(s^{-1}x=r^{-1}x'\).
The test holds in the model except on a vanishing fraction, by the finite product and distinctness tests, including the good-point test after the finitely many permutations.
Different orbits use independent families.
Thus the joint laws at every such good root agree, even for merely measurable functions of the finitely many coordinates.
For every fixed moment of the Gram matrix, expand the expected diagonal entries along the finitely many possible paths.
The path sites and the return to the root are given by exactly these finite multiplication and identity tests, also for the adjoint, which reads the weight at the original output site.
All matrices have norm at most \(\sum_e\max_c |a_e(c)|\), by the triangle inequality for diagonals times permutations.
Hence the expected traces of the Gram moments, divided by \(|V|\), converge to the traces in (1), and likewise in the independent model.
By uniform polynomial approximation the same holds for the regularized logarithms for each fixed \(\epsilon>0\).

Freeze the color vector \(Y=(y_v)_{v\in V}\).
Now there are at most \(b|V|\) Haar variables in the monomials.
For a fixed variable in (7) and a fixed occurrence \(x\in\operatorname{supp} b_e\), at most \(|H_o|=|\operatorname{Stab}_\Gamma(x)|\) different row sites can read that variable there, by bijectivity of \(\sigma(d_x)\).
Across all terms there are at most \(h\) such occurrences counting the row sites.
Every term of every minor of the augmented matrix uses each occurrence at most once.
Consequently the possible exponents in the variable lie among sums of subsets of a **single** list of at most \(h\) integers, independent of the minor.
There are at most \(2^h\) possibilities, regardless of the magnitudes of these integers.
Thus (6) applies with the \(K\) of the statement.

The entropy of \(Y\) is at most the sum of its single-site entropies.
Indeed the excess of the latter sum is the expectation of the logarithm of the joint mass divided by the product of the marginal masses, which is nonnegative by Jensen applied to the reciprocal ratio on the support of the joint law.
At a proportion tending to one of the sites the entropy equals \(H(f)\), and elsewhere it is at most \(\log|\mathcal C|\).
Apply the preceding selection estimate, divide by \(|V|\), and take limits for each \(t,\epsilon\).
This gives (2) for the regularized logarithms after taking the infimum.
The independent integral lower bound passes to the limit by the [polynomials of C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) decreasing to the omitted-zero logarithm on a common bounded Gram interval.
In detail, each such polynomial has nonnegative expected normalized trace by the finite bound, hence nonnegative limiting trace, and decreasing convergence gives \(\mathcal P(A')\ge0\) after division by two.

### Arbitrary measurable choices and the kernel

Approximate \(f\) in probability by functions of finitely many coordinates with the same finite alphabet.
Cylinder events approximate every measurable event in measure since the approximable sets form a sigma algebra by complements and finite truncation of countable unions.
Approximate the color sets separately and settle overlaps and omissions in a fixed order.
The entropies converge by continuity on this finite probability simplex.
For both choices of the monomials, the expected traces of each Gram moment converge because the finite list of colors read on each path agrees with probability tending to one.
All norm bounds remain fixed.
As above, use continuous functional calculus for the regularized logarithms and the decreasing polynomials for the independent lower bound.

For any of these bounded matrices,
\[
       \lim_{\epsilon\downarrow0}\frac{2F_\epsilon}{\log\epsilon}=\nu,
       \qquad
       F_\epsilon-\tfrac12\nu\log\epsilon
                          \ \downarrow\ \mathcal P .
\]
The first follows by dominated convergence on the bounded singular spectrum and the second by decreasing convergence off zero.
The uniform comparison therefore gives equality of nullities and the claimed statements on the omitted-zero logarithms.
For \(b=0\) the monomials are all constant and the same independent lower bound applies.

### Limit on the hypothesis

The finite stabilizers in the monomials bound the number of possible powers in a single variable across all minors.
A fixed site for an infinite subgroup can instead supply a common Haar coordinate to an arbitrarily large matrix.
The bound above does not control selection of the coefficients of that whole matrix as a function of its common coordinate.
The [conditional lamp comparison of C508](Yin_C_A0508_v1.md#statement) concerns changes of the field law for a fixed matrix and a bound using exponent widths.
Here the law of the Haar field is unchanged, and the colors can be chosen from that field itself.

## Current assessment

[Selected decision](#decision-reviewed-mask-entropy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:07 |
| status | open |
| reason | The comparison with fresh Haar variables, the trace approximation and the lower bound with arbitrary measurable colors await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All complex weights in (2), integer weights in (3), finite stabilizers and the bound independent of exponent magnitudes and coefficient sizes. |
| argument | [Argument](#argument) | Whole proof including (4)–(7), the entropy estimate and the two limits for general measurable choices. |
| dependency | [C468](Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site) | The Fourier model and trace, applied to all lamp orbits and also with a second field. |
| dependency | [Dob17](../literature/pdf/Dob17.pdf#page=1) | Published Theorem 1.1 on p. 484 for nonmonic complex polynomials with a prescribed number of terms, used in (4). |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Finite permutation approximation convention and word tests. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Circle formula including the leading coefficient, applied successively to Laurent polynomials. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial majorants for the logarithm with zero omitted. |
| support | [C508](Yin_C_A0508_v1.md#statement) | Comparison with resampling for a fixed matrix under changes of the lamp law. |

### Decision reviewed-mask-entropy

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:44 |
| status | proved |
| reason | The sparse one-variable estimate controls deviations of the logarithm in each lamp variable. Exposing the variables and bounding the entropy cost of the selected pattern gives the comparison uniformly in the regularization, and hence the kernel and logarithmic assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All complex weights in (2), integer weights in (3), finite stabilizers and the bound independent of exponent magnitudes and coefficient sizes. |
| argument | [Argument](#argument) | Whole proof including (4)–(7), the entropy estimate and the two limits for general measurable choices. |
| dependency | [C468](Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site) | The Fourier model and trace, applied to all lamp orbits and also with a second field. |
| dependency | [Dob17](../literature/pdf/Dob17.pdf#page=1) | Published Theorem 1.1 on p. 484 for nonmonic complex polynomials with a prescribed number of terms, used in (4). |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Finite permutation approximation convention and word tests. |
| dependency | [Luc22](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Circle formula including the leading coefficient, applied successively to Laurent polynomials. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial majorants for the logarithm with zero omitted. |
| support | [C508](Yin_C_A0508_v1.md#statement) | Comparison with resampling for a fixed matrix under changes of the lamp law. |
| review | [Independent finding R485](../audits/reviews/Yin_R_A0485_v1.md#finding) | All estimates, finite models, arbitrary measurable functions, both coefficient cases, the example and the indicated source passages. |

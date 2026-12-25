---
author: Yin
---

# Uniform logarithmic moments with two free group algebra weights

Take two successive levels over any torsion-free abelian group, with free group polynomials in the coefficients on both levels.
With an additional independent free generator on the translating edge, small singular values admit a uniform logarithmic moment strictly above one.
For any fixed lists and action every order below two works.
The same supremum holds uniformly for variable actions with at most two abelian labels after translating the weights.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the quotient on a free orbit in C1824](Yin_C_A1824_v1.md#statement) and [the semialgebraic resolvent in C1744](Yin_C_A1744_v1.md#statement).
For scalar coefficients compare [C1801](Yin_C_A1801_v1.md#statement).
The extra generator allows the two free group polynomials to share all their letters.

## Statement

Let \(H\) be any torsion-free abelian group, with any automorphism implemented by \(U\) in \(H\rtimes\mathbb Z\).
In the torsion-free group
\[
        \Gamma=(H\rtimes\mathbb Z)\times(\mathbb F_d*\langle v\rangle),
                    \qquad \langle v\rangle\simeq\mathbb Z ,
\]
take
\[
        X=B-CUv,\qquad B,C\in\mathbb C[H\times\mathbb F_d],
                  \qquad X\ne0 .
\]
Use the group trace \(\tau\), and let \(b\) be the largest coefficient modulus after combining terms.
Fix \(r\ge2,\ l\ge1,\ d\ge0\).
Assume the free words in each weight have length at most \(l\) in the standard basis.
In additive notation assume each weight's \(H\)-labels lie in a translate of
\[
          \Big\{\sum_{i=1}^r n_i a_i:\ |n_i|\le l,\ n_i\in\mathbb Z\Big\}
\]
for a common list of arbitrary \(a_i\in H\), allowing distinct translates and zero padding.
Write
\[
  \beta=\frac1{2(r-1)},\qquad h=\frac32+\mathbf1_{\{r=2\}},
                 \qquad L(t)=1+\log t\quad(t\ge1).
\]
Then \(X\) is injective, and for \(t\ge2\)
\[
 \tau\mathbf1_{[0,b e^{-t}]}(|X|)
      \le K t^{-1/(1-\beta)} L(t)^{2h+2\mathbf1_{\{\beta=1/2\}}},      \tag{1}
\]
with \(K\) depending only on \(r,l,d\).
For a fixed action and list one can always use \(\beta=1/2,\ h=2\) by allowing the constant to depend also on these data.
Thus each positive power below \(1/(1-\beta)\) of the negative logarithm of \(|X|/b\) is uniformly integrable.
In particular \(\ell(X)=\tau\log|X|\ge\log b-K'\), and \(\ell(X)\ge0\) for Gaussian integer coefficients.

When \(B,C\ne0\), on the compact dual of \(H\) use the transformation \(T\) dual to \(U\) in the convention of C1824.
Use
\[
  f(x,p)=\log q_{B(x)^{-1}C(x)}(p),\qquad
  \ell(X)=\ell(B)+\mathbb E(\bar f)_+ .
\]
The bar denotes invariant conditional expectation under \(T\times{\rm id}\) with independent uniform \(p\in(0,1)\).
In both regimes of constants and exponents above, for \(m\ge1\),
\[
 \left\|\frac{S_m(f-\bar f)}m\right\|_2\le K''m^{-\beta} L(m)^h ,
 \qquad
 0\le \ell(B)+\mathbb E(S_m f/m)_+-\ell(X)
                  \le K''m^{-\beta} L(m)^h .                         \tag{2}
\]
Here \(S_m\) sums the first \(m\) orbit values.

## Argument

### Each weight separately

Fourier transformation identifies the abelian part with functions on its compact dual with Haar probability.
This preserves the trace, since each nontrivial character has mean zero, and conjugation by \(U\) acts by composition with \(T\).
The second factor gives \(N=\mathcal N(\mathbb F_d)\) and an independent free Haar unitary by free reduction.
These groups are torsion-free by projection to the infinite cyclic quotient in the first factor and the free group description of the second.

For a nonzero weight \(P\) divide by its own largest coefficient modulus and remove its translating character.
Write \(P(x)=\sum_w c_w(x)w\) for the normalized field, where \(w\) runs through the fixed ball of free words.
Set \(m(x)=\max_w|c_w(x)|\).
It is bounded above by a constant depending only on the indicated parameters and
\[
             \Pr\{m(x)\le s\}\le K_0 s^\gamma\qquad (0<s\le1)
\]
for some \(\gamma>0\) with the same uniformity.
Indeed one of the coefficient sums has a term of modulus one and at most \((2l+1)^r\) distinct terms, so apply [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).
For \(m(x)>0\) the free group polynomial \(P(x)/m(x)\) is nonzero and has rank one by the [free division closure used in C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
The normalized coefficient vectors of maximum modulus one form a fixed compact set of constant rank.
By [C1745 (1)](Yin_C_A1745_v1.md#statement) their small singular mass is bounded by \(K_1 s^\eta\) for some uniform \(\eta>0\).
The trivial free group also gives this directly.
Splitting according as \(m(x)\le\sqrt s\) or not proves
\[
           \tau\mathbf1_{[0,s]}(|P|)\le K_2 s^{\eta'}\quad(0<s\le1)   \tag{3}
\]
with some uniform \(\eta'>0\).
This gives injectivity and integrable logarithms.
For a single nonzero weight it also gives (1).

### A uniform translation estimate for the quotient

Take both weights nonzero.
Apply C1824 to obtain the logarithm formula and injectivity.
For proving the first bound of (2) normalize each weight separately as above.
The translating characters multiply the quotient pointwise by a scalar phase and do not affect \(q\), while positive scaling just adds a constant to \(f\), by the defining resolvent equation.
We keep \(f\) for the normalized function in this part.

We have uniformly
\[
                         \Pr(|f|>u)\le K_3 e^{-c u}\quad(u\ge0)       \tag{4}
\]
for some \(c>0\).
Indeed the normalized quotient and its inverse each have an upper singular tail bounded by a fixed dilation of the upper tail of the inverse of one weight, by boundedness of the other.
Use (3) and the [logistic identity in C1824](Yin_C_A1824_v1.md#logarithms-and-the-measurable-fields).
Push Haar measure to the image subgroup \(G\) in the \(r\)-torus \((\mathbb R/\mathbb Z)^r\) using the \(a_i\), and write its elements as \(y\).
The coefficients are restrictions of Laurent polynomials of bounded degree in the circle coordinates, keeping one representative per combined term.
For every \(u\in\mathbb R\) and fixed \(p\) the test \(f(y,p)>u\) is a Boolean combination of sign tests of a bounded number of real polynomials of bounded degree in the real and imaginary parts of the circle coordinates.
The bounds are uniform over all varying parameters.
Indeed for \(Q=B(y)^{-1}C(y)\) put \(s=e^{2u}(1-p)/p\).
On the domain with both weights of full rank the test is
\[
           \tau_N\big(s(Q^*Q+sI)^{-1}\big)<1-p .
\]
Use [C1744 (1)](Yin_C_A1744_v1.md#statement) for the fixed free expression and [real quantifier elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) before specializing any parameter.
Set \(f=0\) elsewhere by the corresponding domain and rank tests, a change on at most a null set on \(G\).

For \(v_0\in G\) let \(\delta\) be the maximum coordinate distance of \(v_0\) from zero.
For each fixed \(u,p\),
\[
  \int_G|\mathbf1_{\{f(y+v_0,p)>u\}}
               -\mathbf1_{\{f(y,p)>u\}}|\,dy \le K_4\delta .          \tag{5}
\]
To prove this take lifts of the coordinates of \(v_0\) in \([-\delta,\delta]\).
Suppose \(\delta>0\) sufficiently small.
Along \(y+t v_0\) each test polynomial is a real exponential sum with a bounded number of frequencies and all angular frequencies bounded by \(K_5\delta\).
Each nonconstant such function has a bounded number of zeros on \([0,c_0/\delta]\) for \(c_0\) sufficiently small in terms of \(K_5\).
For its derivative use [the Rolle argument of C1798](Yin_C_A1798_v1.md#logarithmic-changes-under-a-short-translation) on the nonzero sine and cosine pairs.
At each frequency a positive cosine centered at the midpoint allows removal of that pair by two differentiations with positive intervening factors, losing at most two zeros, and the final pair has at most one.
Rolle's theorem bounds the original zero count as well.
Constant tests have fixed sign, including identically zero.
Hence the indicator can change only a bounded number of times along the consecutive integer steps, counting a hit exactly at a zero on both adjacent steps.
All integer points remain in \(G\), so integrating over \(y\) gives the same mean for the absolute change at each step.
Division by the number of steps proves (5), with the other values of \(\delta\) immediate.

Let \(f_D\) be the truncation of \(f\) to \([-D,D]\).
Integrate (5) over \(-D<u<D\) and over \(p\), then use the bound \(2D\) on the difference, to get
\[
           \|f_D(y+v_0,p)-f_D(y,p)\|_2^2\le K_6 D^2\delta.            \tag{6}
\]

### Orbit sums

For \(M\ge2\) take \(D=K_7 L(M)\) large enough for \(L^2\) truncation error at most \(K_8/M\) by (4).
Convolve \(f_D\) in \(y\) on \(G\) with the normalized kernel of [C1801](Yin_C_A1801_v1.md#approximation-on-one-group).
It has Fourier support in the coordinate box of radius \(M\) and its mean translation distance is at most \(K_9/M\).
This estimate holds uniformly on the image subgroup by the ball comparison there.
Thus by Jensen and (6) the result \(P_M\), pulled back to the original dual and still depending on \(p\), satisfies
\[
           \|f-P_M\|_2\le K_{10} M^{-1/2}L(M).
\]
Use \(P_M=0\) instead at bounded initial radii, including one.
For dyadic \(M\ge2\) the differences \(P_M-P_{M/2}\) have norms of this same order and sum to \(f\) in \(L^2\).

The number of distinct frequencies from each box in any one orbit is at most \(K_{11} M^{r-1}L(M)\) by [C1800 (1)](Yin_C_A1800_v1.md#statement).
For fixed labels and action, use \(K_{11}M\) instead by [C1791 (1)](Yin_C_A1791_v1.md#statement), taking coordinates in the finitely generated subgroup of the labels and enlarging the box by a fixed factor.
Writing \(b_M\) for the applicable count bound, the centered length \(m\) average of each difference has norm at most its norm times \(\min(1,\sqrt{b_M/m})\).
Indeed apply [C1790 (7)](Yin_C_A1790_v1.md#how-many-frequencies-can-add-along-an-orbit) at each \(p\) and integrate the squared bound.

In the uniform case sum up to \(M\le m^{1/(r-1)}\) using
\(K_{12}m^{-1/2}M^{(r-2)/2}L(M)^{3/2}\).
The sum is at most the right side of the first estimate in (2) by geometric summation for \(r>2\) and counting terms for \(r=2\).
Use the original norm bound on the remaining shells, a decreasing geometric power times one logarithm.
In the fixed case sum up to \(M\le m\) using \(K_{12}m^{-1/2} L(M)\), and use the same tail argument.
This proves the first inequality of (2) after undoing the normalizations.
Conditional Jensen and the Lipschitz bound for the positive part prove the other estimates there.

### Singular tails and integral coefficients

Divide \(X\) by \(b\).
Arrange that the first weight has largest coefficient modulus one by the interchange in C1824 if necessary.
The orbit estimate holds equally for the reversed action and the new quotient since it applied to arbitrary ordered weights and either transformation.
Use (3) for the first weight and (2) for the variance, with \(a=2h\), in [C1824 (4)](Yin_C_A1824_v1.md#statement).
This gives (1).
Integration proves uniform moment bounds and then uniform integrability at each indicated order by taking a slightly larger exponent.
The first moment gives the stated logarithmic lower bound.

For the Gaussian integer assertion return to the original weights.
It suffices by (1) of C1824 to prove \(\ell(P)\ge0\) for each nonzero such weight \(P\).
Its support lies in a product of a finitely generated free abelian group and a finite rank free group, with the same trace by coefficient extraction.
This product admits finite quotients separating each finite ball from collisions.
For the abelian part reduce a basis modulo sufficiently large integers.
For the free part take a ball around the identity in the free group and extend each partially defined generator translation within the ball to a permutation of the ball by matching the unused points.
This represents the free group in a finite permutation group, and words within the radius carry the identity to their distinct endpoints.

Use regular traces on the finite quotients.
The singular laws converge weakly by moments of the squared modulus and the common norm bound.
The product of the nonzero squared singular values on each finite quotient is a positive integer by the first nonzero coefficient from the constant end of the characteristic polynomial of the Gram matrix, up to sign, since it is both real and a Gaussian integer.
Thus the logarithms with zero omitted have nonnegative integrals.
For each fixed \(D>0\) the integrals of the continuous truncation \(\max(-D,\log s)\) on the bounded singular interval are at least \(-D\) times the kernel masses, which tend to zero by injectivity of the limit.
Letting \(D\) increase after passage to the limit proves the assertion.

## Current assessment

[Selected decision](#decision-reviewed-free-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:33 |
| status | open |
| reason | The parameter uniformity, source interfaces and group application await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform and fixed-action singular tails, logarithmic moments, approximation by orbit sums and Gaussian integer lower bounds. |
| argument | [Argument](#argument) | Resolvent level crossings, short Fourier approximation, orbit counts, quotient fluctuations and finite tests on the individual weights. |
| dependency | [C1824](Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Fluctuation transfer, integrable logarithm and weight reversal. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free group division closure. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Uniform small singular powers on a compact constant rank family. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic resolvent and domain tests. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Quantifier elimination before specialization. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel bound and averaging characters by orbit. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Rolle argument on short intervals. |
| dependency | [C1801](Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Kernel and ball bounds on an image subgroup. |
| dependency | [C1800](Yin_C_A1800_v1.md#decision-reviewed-uniform-orbits) | Uniform count of orbit points. |
| dependency | [C1791](Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Linear count with fixed action and lattice. |

### Decision reviewed-free-weights

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:37 |
| status | proved |
| reason | I accept the proof. Uniform level-crossing estimates control the Fourier approximation for varying weights. The orbit counts then give the claimed logarithmic moments. The scalar example checked in R1788 shows that order two cannot be included in general. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform and fixed-action singular tails, logarithmic moments, approximation by orbit sums and Gaussian integer lower bounds. |
| argument | [Argument](#argument) | Resolvent level crossings, short Fourier approximation, orbit counts, quotient fluctuations and finite tests on the individual weights. |
| dependency | [C1824](Yin_C_A1824_v1.md#decision-reviewed-free-quotient) | Fluctuation transfer, integrable logarithm and weight reversal. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free group division closure. |
| dependency | [C1745](Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) | Uniform small singular powers on a compact constant rank family. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Semialgebraic resolvent and domain tests. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Quantifier elimination before specialization. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sparse sublevel bound and averaging characters by orbit. |
| dependency | [C1798](Yin_C_A1798_v1.md#decision-reviewed-log-coupling) | Rolle argument on short intervals. |
| dependency | [C1801](Yin_C_A1801_v1.md#decision-reviewed-three-per-level) | Kernel and ball bounds on an image subgroup. |
| dependency | [C1800](Yin_C_A1800_v1.md#decision-reviewed-uniform-orbits) | Uniform count of orbit points. |
| dependency | [C1791](Yin_C_A1791_v1.md#decision-reviewed-orbit-count) | Linear count with fixed action and lattice. |
| support | [Elek and Szabó, Lemma 6.4 and Theorem 5](../audits/literature/ES05/Yin_U001.md#es05-u001) | Comparison for the finite Gram coefficient argument proved here for Gaussian integers. |
| support | [C1206](Yin_C_A1206_v1.md#three-asymptotics) | The endpoint example identified in R1788. |
| review | [R1788](../audits/reviews/Yin_R_A1788_v1.md#finding) | Both uniformity regimes, endpoint, Gaussian integer lower bound and all invoked interfaces. |

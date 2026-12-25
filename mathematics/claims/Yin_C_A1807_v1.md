---
author: Yin
---

# Sharp uniform spectral comparison over a free group with a central factor

For matrix rational expressions over a free group times a torsion-free abelian group, agreeing on the short central relations controls the error in omitted-zero logarithmic determinant and in the whole singular distribution function.
Both errors are at most a constant times the reciprocal of the tested length, uniformly over all complex coefficients.
Even the regularized determinant bound is uniform down to zero regularization.
For square expressions the Brown measures have identical atoms and close integrals against smooth tests.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They strengthen the continuity estimate in [C1747](Yin_C_A1747_v1.md#statement).
I use [C1806](Yin_C_A1806_v1.md#statement) to separate all unbounded terms in the logarithm and [C1805](Yin_C_A1805_v1.md#statement) for the phase of a spectral projection trace.

## Statement

Fix a finite rectangular rational matrix expression \(X\) as in [C1746](Yin_C_A1746_v1.md#statement).
Use a free basis of \(F_d\), central letters \(g_1,\ldots,g_p\) in a torsion-free abelian group \(A\), and complex scalar inputs.
Allow blocks, sums, products, adjoints and two-sided inversions of square matrices in the regular affiliated ring of \(F_d\times A\).
Use the summed trace \(\mathrm t\).
Write \(\mu_{|X|}\) for the singular measure on the input side, including zero, and set
\[
           P(X)=\int_{(0,\infty)}\log v\,d\mu_{|X|}(v),\qquad
           J_s(X)=\tfrac12\mathrm t\log(X^*X+sI),\quad s>0.
\]

Compare any two central markings, possibly in different groups, with the same scalar inputs.
Suppose the answers to \(g_1^{v_1}\cdots g_p^{v_p}=1\) agree for all \(\|v\|_\infty\le R\).
There are \(R_0,C\) depending only on the expression such that for \(R\ge R_0\) the domain answers agree and the defined evaluations \(X_1,X_2\) have equal rank and satisfy
\[
 \begin{split}
      |P(X_1)-P(X_2)|+\sup_{s>0}|J_s(X_1)-J_s(X_2)| &\le C/R ,         \tag{1}\\
      \sup_{t\ge0}|\mu_{|X_1|}([0,t])-\mu_{|X_2|}([0,t])| &\le C/R .    \tag{2}
 \end{split}
\]
The same estimate as (2) holds on all real half-lines for the spectral measures of selfadjoint evaluations.
The orders in (1) and (2) cannot be improved in general, already for scalar Laurent polynomials.

For square expressions let \(\sigma_i\) be the Brown measures of \(X_i\), of mass the matrix size.
Then they have the same point masses and for every compactly supported smooth test \(\phi\) on the plane,
\[
            \left|\int\phi\,d(\sigma_1-\sigma_2)\right|
                      \le (C/R)\|\Delta_{\mathbb R^2}\phi\|_1 .        \tag{3}
\]
Constants may be enlarged for this assertion.
They are independent of all scalar values, including the distance to any loss of rank.

## Argument

### Reduction to connected tori

We can restrict to the finitely generated subgroup of \(A\) spanned by the markings.
In fact the subgroup trace and laws are preserved under the ambient inclusion, and the same applies to the affiliated expressions by the polynomial pivot tests and inverse approximations of [C1746](Yin_C_A1746_v1.md#passing-to-the-product-group).
That result gives agreement of domain and rank for all sufficiently large \(R\) depending only on the expression, and finiteness of both parts of the logarithm on the positive spectrum at every defined evaluation.
It computes the singular measure as the average of the free group singular measures obtained by replacing central letters by scalar phases on a compact connected image group \(G_i\) in the \(p\)-torus.
The two image groups agree about triviality of all characters of \(\ell^1\) length at most \(R\), since even the tests of maximum norm at most \(R\) agree.
We can assume \(p\ge1\) by adding an identity letter.

A useful consequence of [C1803 (1)](Yin_C_A1803_v1.md#statement) is that for any family of Laurent polynomials \(f\) with exponents in one fixed finite set and nonzero restrictions to the two groups,
\[
                 \left|\int_{G_1}\log|f|-\int_{G_2}\log|f|\right|
                                  \le C/R .                           \tag{4}
\]
Here and below integrals on groups use Haar probabilities.
Indeed remove one character and let \(D\ge1\) bound the maximum norm of the resulting exponents.
In the images under the new lists of characters all relations of length at most \(\lfloor R/D\rfloor\) still match.
For \(R\ge2D\) the grouping and hence the normalizing coefficient modulus are common.
Apply C1803 to those images and restore the common constant.
No lower bound on the nonzero coefficients is needed.

### Regularization and the omitted-zero logarithm

At fixed \(s>0\) the expression \(Y=X^*X+sI\) is invertible in the affiliated ring wherever \(X\) is defined.
Apply [C1806 (2)](Yin_C_A1806_v1.md#statement) on the free fibers with the phases and \(s\) among the scalar parameters.
This gives the fiber log determinant as a fixed multiple of the difference of two logarithms of positive polynomials, plus \(\log B\) with \(1/C'\le B\le C'\).
The two polynomials in real coordinates of the phases become Laurent polynomials of fixed support bounds on the torus.
They are positive almost everywhere on both groups by the fiber domain test, so (4) applies.

Extend \(B\) by one off its semialgebraic domain.
If \(C'>1\), the strict superlevel sets of
\[
                        (\log B+\log C')/(2\log C')
\]
form part of a fixed semialgebraic family by comparison of \(B\) with a positive scalar threshold.
For \(C'=1\) the correction vanishes.
Thus [C1804 (2)](Yin_C_A1804_v1.md#statement) bounds the difference of the mean corrections by \(C/R\), uniformly even in \(s\).
The integrated formula gives the \(J_s\) bound since the singular laws are fiber averages and their positive logarithmic tails are integrable.
If \(e\) is the common zero mass, then
\[
                          P(X_i)=\lim_{s\downarrow0}
                                     (J_s(X_i)-\tfrac e2\log s)
\]
by integration on the positive spectrum, using the finite logarithmic moments of order one.
This proves (1).

### Spectral distribution functions

For a fixed \(t\), the fiber singular mass of \([0,t]\), divided by the number of input coordinates, lies in \([0,1]\).
Extend it by zero off the fiber domain.
By [C1805](Yin_C_A1805_v1.md#statement) its superlevel sets in the central phases belong to one semialgebraic family, jointly allowing \(t\), the coefficients and the cosine of the rescaled comparison mass as parameters.
Thus (2) follows by C1804 (2) and the averaging of measures.
The same reasoning applies to complementary half-lines and taking monotone limits gives the other endpoint convention.
For selfadjoint \(X_i\), the spectral mass above any real \(x\) equals the singular mass on \((1,\infty)\) for the positive expression
\[
                        I+(X_i-xI)((X_i-xI)^2+I)^{-1}
\]
by scalar functional calculus.
Using \(x\) as another free parameter proves the stated extension.

### Brown measures

For square \(X\) apply (1) to \(X-zI\) with \(z\) an arbitrary additional scalar input.
By [Haagerup and Schultz, Theorem 2.7](../audits/literature/HS07/Yin_U002.md#hs07-u002) the full potential \(U_i(z)=\mathrm t\log|X_i-zI|\) is locally integrable with distributional Laplacian \(2\pi\sigma_i\), since the positive logarithm is integrable.
At almost every \(z\) both potentials are finite, so the two kernels have zero trace and the omitted-zero logarithms give their full values.
Thus \(|U_1-U_2|\le C/R\) almost everywhere.
Testing the Laplacian proves (3).

Fix \(z_0\in\mathbb C\), and take a smooth cutoff \(\psi\) on the real line with values in \([0,1]\), equal to one on \((-\infty,-1]\) and zero on \([0,\infty)\).
For \(L>0\) take \(\phi(z)=\psi(\log|z-z_0|/L)\), extending by one at \(z_0\).
Its Laplacian has \(L^1\) norm \(2\pi\|\psi''\|_1/L\) by polar integration.
Letting \(L\to\infty\) in (3) and using bounded convergence gives equality of the masses of \(\{z_0\}\).

### Sharpness

Compare two independent central generators and the marking by one generator and its \(N\)-th power in an infinite cyclic group.
These markings agree for \(R=N-1\).
By [C1799 v2](Yin_C_A1799_v2.md#an-exact-difference-for-three-terms), \(N+1-w^{-1}-Nz\) has an absolute difference \(\log(1+1/N)\) in \(P\).
The zero masses vanish, so the supremum of regularized differences is at least as large.
For (2) take \(8+(z+z^{-1})(w+w^{-1})\), positive everywhere, and test above eight with \(N=4j+1\).
On both tori each real part is positive with probability \(1/2\) and vanishes with probability zero.
Thus the probability of equal signs is twice the probability that both signs are positive.
The latter probabilities differ by \(1/(4N)\) by [C1804](Yin_C_A1804_v1.md#sharpness), proving the lower bound \(1/(2N)\) for (2).

## Current assessment

[Selected decision](#decision-reviewed-central-rate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:59 |
| status | open |
| reason | Uniformity near rank loss, the two lower bounds and the Brown measure comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp uniform error bounds for both logarithms and distribution functions under short central relation agreement, and a Brown measure comparison. |
| argument | [Argument](#argument) | Split off the polynomial logarithms before regularization is removed. Compare semialgebraic superlevel events for the bounded correction and the spectral masses, then use a planar cutoff for the Brown atoms. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Domain and rank tests, integrable logarithms and averaging of the singular measures over the two image groups. |
| dependency | [C1803](Yin_C_A1803_v1.md#decision-reviewed-conditional-drift) | Estimate (1) on translated lists for the two polynomial logarithms. |
| dependency | [C1804](Yin_C_A1804_v1.md#decision-reviewed-sign-comparison) | Bounded superlevel comparison (2) and the sign probability example. |
| dependency | [C1805](Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | Half-line mass comparisons on the free fibers with the cosine coordinate. |
| dependency | [C1806](Yin_C_A1806_v1.md#decision-reviewed-free-comparison) | Formula (2) for the positive regularized Gram expression with the phases and regularization as parameters. |
| dependency | [C1799 v2](Yin_C_A1799_v2.md#decision-reviewed-sharp-mahler) | Exact difference for three Laurent terms at substitution by a power. |
| dependency | [HS07 U2](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 for the Brown potential of a square affiliated operator with integrable positive logarithm in summed trace. |

### Decision reviewed-central-rate

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:01 |
| status | proved |
| reason | I accept the proof. The two polynomial logarithms and the bounded correction are compared uniformly in the regularization, and the same coefficient uniformity controls the shifted potentials used to identify all atoms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp uniform error bounds for both logarithms and distribution functions under short central relation agreement, and a Brown measure comparison. |
| argument | [Argument](#argument) | Split off the polynomial logarithms before regularization is removed. Compare semialgebraic superlevel events for the bounded correction and the spectral masses, then use a planar cutoff for the Brown atoms. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Domain and rank tests, integrable logarithms and averaging of the singular measures over the two image groups. |
| dependency | [C1803](Yin_C_A1803_v1.md#decision-reviewed-conditional-drift) | Estimate (1) on translated lists for the two polynomial logarithms. |
| dependency | [C1804](Yin_C_A1804_v1.md#decision-reviewed-sign-comparison) | Bounded superlevel comparison (2) and the sign probability example. |
| dependency | [C1805](Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) | Half-line mass comparisons on the free fibers with the cosine coordinate. |
| dependency | [C1806](Yin_C_A1806_v1.md#decision-reviewed-free-comparison) | Formula (2) for the positive regularized Gram expression with the phases and regularization as parameters. |
| dependency | [C1799 v2](Yin_C_A1799_v2.md#decision-reviewed-sharp-mahler) | Exact difference for three Laurent terms at substitution by a power. |
| dependency | [HS07 U2](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 for the Brown potential of a square affiliated operator with integrable positive logarithm in summed trace. |
| review | [R1770](../audits/reviews/Yin_R_A1770_v1.md#finding) | Independent inspection of both sharp rates, the spectral distribution comparison, the Brown measure assertion, the two lower bounds and the cited interfaces. |

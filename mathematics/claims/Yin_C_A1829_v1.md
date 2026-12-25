---
author: Yin
---

# Uniform summability of cumulants for abelian automorphisms

For observables that admit sufficiently good Fourier approximation in a box of fixed generator count, we obtain an absolute sum bound on each joint cumulant over all relative times.
The constants work as the group, automorphism and generators vary.
This gives moment bounds for weighted sums and Gaussian limits for long blocks, including the case of zero limiting variance.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
[Cohen and Conze, Proposition 2.14, pp. 21–22](../audits/literature/CC13/readme.md#yin), already use finite support of trigonometric polynomial cumulants modulo translations in the mixing setting.
Here [C1828](Yin_C_A1828_v1.md#statement) bounds the number of patterns directly, even when the diameter is arbitrarily large.
This is what will allow logarithmic singularities and uniform bounds over different actions.

## Statement

Let \(\alpha\) be an automorphism of a discrete torsion-free abelian group \(H\), with no nonzero periodic element.
On the compact dual with Haar probability write \(T\) for the action with \(\chi_y\circ T=\chi_{\alpha y}\).
Write \(B_M\) for all integer combinations of \(r\) given labels of \(H\) with coefficients of modulus at most \(M\).
Let \(g\) be a real centered observable, with \(g_j=g\circ T^j\).
Assume for each integer \(k\ge2\) and each \(M=2^m,\ m\ge0\), that for some trigonometric polynomial \(P_M\) with frequencies in \(B_M\),
\[
         \|g\|_k\le K_k,\qquad
         \|g-P_M\|_k\le K_k M^{-c_k},\qquad c_k>0.                  \tag{1}
\]
Then the joint cumulant of order \(k\) satisfies
\[
  \sum_{j_2,\ldots,j_k\in\mathbb Z}
       |\kappa(g_0,g_{j_2},\ldots,g_{j_k})|
       \le C_{r,k,c_k} K_k^k .                                      \tag{2}
\]
For each even \(q\ge2\) and finitely supported real sequence \(a\),
\[
         \Big\|\sum_j a_jg_j\Big\|_q
         \le C_{r,q,c_q} K_q\|a\|_{\ell^2}.                          \tag{3}
\]
Along a sequence of such systems with common data in (1), every sequence of weights with bounded \(\ell^2\) norm and vanishing sup norm gives a Gaussian limit whenever the variances converge to a finite limit.
The limit has this variance and mean zero.

For a fixed system let
\[
              V(g)=\sum_{j\in\mathbb Z} \mathbb E(g_0 g_j).
\]
For any fixed finite list of disjoint bounded half-open intervals \(I_i\) the vector
\[
       \left(n^{-1/2}\sum_{j\in nI_i\cap\mathbb Z}g_j\right)_i
                                                                    \tag{4}
\]
converges in distribution to independent centered Gaussians of variances \(V(g)|I_i|\).
In particular \(V(g)\ge0\).
For (4) one can also use centered \(g^{(n)}\to g\) in \(L^2\) on this same system with (1) uniform in \(n\), keeping the same labels.
Then \(V(g^{(n)})\to V(g)\).
All Gaussian limits here include convergence of moments and allow variance zero.

## Argument

### Connected sets of indices

Work with formal commuting variables satisfying \(z_i^2=0\).
For \(X_1,\ldots,X_k\in L^k\) the coefficient of \(\prod_i z_i\) in
\[
                 \log \mathbb E\prod_i(1+z_i X_i)
\]
defines \(\kappa(X_1,\ldots,X_k)\).
It is multilinear and bounded by \(C_k\prod_i\|X_i\|_k\) by expanding the logarithm and applying Hölder to each subset moment.
Exponentiating shows that the joint moment is the sum over partitions of the indices of the products of cumulants on their parts.
Indeed the coefficient on any subset in the logarithm is the cumulant for that subset, and ordering the parts cancels the factorial.
If the subset moments factor across a nontrivial partition the logarithm splits into a sum and the full cumulant vanishes.
This includes the case of one constant variable for \(k\ge2\).

Take \(X_i=\chi_{x_i}\circ T^{j_i}\), with \(x_i\in B_M\setminus\{0\}\).
The moment on a subset is the indicator that the corresponding sum of \(\alpha^{j_i}x_i\) is zero.
Join two indices by an edge if they occur together in some minimal nonempty vanishing subsum.
If this graph is disconnected, subset moments factor across the components because every vanishing sum splits into minimal ones.
Hence a nonzero cumulant requires a connected graph.

The subgroup \(P\) of C1828 is zero here, since for a nonzero member the last nonzero iterate of \(\alpha^m-I\) before reaching zero would be periodic.
Thus by the minimal pattern assertion of C1828 all oriented edge differences belong to a set of size at most \(C(1+\log M)^D\), including zero if needed, with \(C,D\) depending only on \(r,k\).
This list is common to all the choices of \(x_i\).
In a connected graph each \(j_i-j_1\) is a sum of at most \(k-1\) such differences.
Consequently the number of possible ordered tuples with \(j_1=0\) is still bounded by \(C(1+\log M)^D\) with adjusted constants.

### Summation and moments

For any trigonometric polynomials \(Q_i\) supported in \(B_M\) multilinearity leaves this same set of possible tuples.
Apply the norm bound directly to the polynomials to get
\[
  \sum_{j_2,\ldots,j_k\in\mathbb Z}
       |\kappa(Q_1,Q_2\circ T^{j_2},\ldots,Q_k\circ T^{j_k})|
       \le C(1+\log M)^D \prod_i \|Q_i\|_k .                         \tag{5}
\]
Decompose \(g\) in \(L^k\) as \(P_1\) and successive dyadic differences.
Each term of index \(m\ge0\) has frequencies in \(B_{2^m}\) and norm at most \(C_{c_k} K_k 2^{-c_k m}\).
On expanding all \(k\) slots, the factor in (5) is at most \(C(1+\max_i m_i)^D\).
Summing against the geometric bounds proves (2) by continuity of each cumulant and absolute convergence.

For \(Z=\sum_j a_jg_j\), stationarity and (2) give at each order \(k\ge2\)
\[
      |\kappa(Z,\ldots,Z)|\le C_{r,k,c_k} K_k^k
              \|a\|_{\ell^2}^2\|a\|_\infty^{k-2}.                   \tag{6}
\]
Indeed for fixed differences we sum the product of two absolute weights over translates by Cauchy–Schwarz and bound the rest by their suprema.
For all \(2\le k\le q\) one may use (1) at \(q\) since the measure is a probability.
Singleton cumulants vanish, so expanding the moment of order \(q\) by partitions proves (3).

### Passage to the limit

In the assertion on varying weights, (6) makes all cumulants of order above two tend to zero.
Thus every moment tends to that of the centered Gaussian with the limiting variance \(v\), since only partitions into pairs survive.
The even moment of order \(2m\) of this Gaussian is \((2m)!v^m/(2^m m!)\) by integration by parts.
Taylor expansion of \(\exp(iuZ)\) through degree \(2m-1\) bounds the limiting upper error in expectation by \((u^2v/2)^m/m!\), tending to zero.
Thus characteristic functions converge.

For (4), at every fixed lag \(d\) the normalized count of pairs at that lag from intervals \(I_i,I_l\) tends to \(|I_i\cap I_l|\).
The counts are uniformly bounded after normalization.
By (2) at \(k=2\), covariances therefore tend to the indicated diagonal matrix.
Apply the weighted result to all real linear combinations.
This yields joint characteristic function convergence and all mixed moments by polarization.
To see distributional convergence directly, add an independent centered Gaussian of covariance \(\epsilon^2 I\).
By the Gaussian Fourier integral and Fubini, the resulting densities converge pointwise by domination with the integrable Gaussian factor.
They converge in \(L^1\) as well, since the pointwise minimum with the limiting density tends to that density and is dominated by it.
Removing the smoothing changes any bounded Lipschitz expectation by \(O(\epsilon)\) uniformly.
This proves weak convergence, since on large compact balls continuous tests can be uniformly approximated by Lipschitz functions and second moments control the tails.

Finally for \(h_n=g^{(n)}-g\) use dyadic differences with the same constants enlarged by a factor two.
The tail beyond scale \(M\) in the two-slot expansion for (2) is uniformly small as \(M\) increases.
The part through \(M\) in both slots is bounded by (5) with both norms at most \(\|h_n\|_2+2K_2 M^{-c_2}\).
Letting \(n\) tend to infinity and then \(M\) tend to infinity gives
\(\sum_j|\mathbb E(h_n\cdot h_n\circ T^j)|\to0\).
The \(L^2\) error of any weighted sum is thus \(o(1)\|a\|_{\ell^2}\).
This preserves the limiting covariance matrix, so the same argument gives the joint limit and moments.
Taking weights \(l^{-1/2}\) on \(l\) consecutive integers and letting \(l\to\infty\) for each fixed \(n\) gives \(|\sqrt{V(g^{(n)})}-\sqrt{V(g)}|=o(1)\) by the triangle inequality.

## Current assessment

[Selected decision](#decision-reviewed-cumulant-sums)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:59 |
| status | open |
| reason | The connected pattern estimate and limit assertions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform absolute cumulant sums, weighted moment bounds, Gaussian limits and continuity of the variance. |
| argument | [Argument](#argument) | Connecting minimal relations, summing dyadic differences, expanding by partitions and passing to Gaussian limits. |
| dependency | [C1828](Yin_C_A1828_v1.md#decision-reviewed-short-relations) | Minimal time patterns including coincidences up to translation. |
| support | [CC13](../audits/literature/CC13/readme.md#yin) | Comparison with Proposition 2.14 for a fixed trigonometric polynomial. |

### Decision reviewed-cumulant-sums

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:02 |
| status | proved |
| reason | I accept the proof. Connectivity reduces the possible relative times to polynomially many in the logarithm of the box radius. Hölder on the whole polynomials and the summable approximation errors give the uniform results. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform absolute cumulant sums, weighted moment bounds, Gaussian limits and continuity of the variance. |
| argument | [Argument](#argument) | Connecting minimal relations, summing dyadic differences, expanding by partitions and passing to Gaussian limits. |
| dependency | [C1828](Yin_C_A1828_v1.md#decision-reviewed-short-relations) | Minimal time patterns including coincidences up to translation. |
| support | [CC13](../audits/literature/CC13/readme.md#yin) | Comparison with Proposition 2.14 for a fixed trigonometric polynomial. |
| review | [R1792](../audits/reviews/Yin_R_A1792_v1.md#finding) | Full independent inspection of support, summability, weighted bounds, limits and variance continuity. |

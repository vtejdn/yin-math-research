---
author: Yin
---

# Matching finite lists by relative polynomial values

Knowing separate limiting laws of scalar functions need not match their values simultaneously.
Here a single type of scalar integral, uniform in the coefficients of two polynomials at each fixed degree, suffices for one matching.
The matching will work with no compactness of the lists and without assuming that their empirical measures converge.

## Statement

### Two polynomial values

Let \(x_{j,i},y_{j,i}\in\mathbb C^d\), \(1\le i\le n_j\), be arbitrary pairs of lists of common positive length at each \(j\).
Use their uniform empirical probabilities \(\mu_j,\nu_j\).
For a complex column \(v\) write
\[
            \Pi(v)=\frac{v v^*}{v^*v}\quad(v\ne0),\qquad \Pi(0)=0 .
\]
For scalar holomorphic polynomials \(p,q\) let
\[
      P_{p,q}(x)=\Pi((p(x),q(x))^{\mathsf T}),\qquad
      b_{p,q}(x)=\frac{|p(x)|^2}{|p(x)|^2+|q(x)|^2},
\]
using zero in the last formula at common zeros.
The following are equivalent.

1. For every integer \(L\ge0\),
   \[
          \sup_{\deg p,\deg q\le L}
                     \left|\int b_{p,q}\,d(\mu_j-\nu_j)\right|\to0.  \tag{1}
   \]
2. For all fixed list lengths and degree bounds, all joint moments in entries and conjugate entries of \(\Pi(F(x))\) for finitely many polynomial columns \(F\) have differences tending to zero, uniformly in the coefficients for each fixed word.
3. There are permutations \(\pi_j\) such that, for every fixed \(L\),
   \[
          \sup_{\deg p,\deg q\le L}
                \frac1{n_j}\sum_{i=1}^{n_j}
                  \|P_{p,q}(x_{j,i})-P_{p,q}(y_{j,\pi_j(i)})\|\to0 . \tag{2}
   \]
   The norm is the operator norm on two-by-two matrices.

In (2) **one** permutation works for all the tests.
Every assertion also holds with the coordinates and their conjugates as the polynomial variables, by applying the same result to the lifted lists in \(\mathbb C^{2d}\).
At a fixed \(L\), the rank-one range direction and common-zero tests on any two linear functionals of the monomial evaluation vector of degree at most \(L\) are included in (2).

## Argument

### Recovering a whole column from a scalar entry

Let \(F\) be a column with \(m\) polynomial entries of degree at most \(L\), \(a\in\mathbb C^m\) a unit vector, and put
\[
                   r(x)=a^*\Pi(F(x))a\in[0,1].
\]
For \(b>1\) use the tests with
\[
            p=a^*F,\qquad q=\sqrt b\,\xi^*F ,
\]
where \(\xi\) has independent standard circular Gaussian entries.
For fixed \(x\) with \(F(x)\ne0\), \(|\xi^*F(x)|^2/\|F(x)\|^2\) has the mean-one exponential law by unitary invariance and polar integration.
Thus the expected test is
\[
           g_b(r(x)),\qquad
             g_b(r)=\int_0^\infty\frac{r}{r+bv}e^{-v}\,dv,
             \qquad g_b(0)=0 .
\]
The same conclusion holds when \(F(x)=0\) by the convention.
Uniformly for \(0\le r\le1\),
\[
                              \frac b{\log b}g_b(r)\to r .
\]
Indeed replacing \(e^{-v}\) on \([0,1]\) by one and discarding the tail costs \(O(r/b)\) by \(1-e^{-v}\le v\).
The remaining integral is \((r/b)\log(1+b/r)\), and \(r|\log r|\) is bounded.
For fixed \(b\) the averaged difference of tests is bounded by the supremum in (1), since every sampled coefficient list is allowed.
First let \(j\to\infty\), then \(b\to\infty\).
This gives uniform comparison of the integrals of \(r\), and by polarization of all entries of the column projection.

For two columns the tensor product of their projected lines has projection \(\Pi(F\otimes G)=\Pi(F)\otimes\Pi(G)\), also at zero.
Taking tensor products recovers any joint word as an entry of one projection, since conjugation interchanges indices.
This step uses (1) at the sum of the degrees of the columns with repetition.
It proves condition 2.
Condition 3 immediately implies condition 1 by the first diagonal entry.

### A uniform finite net for varying coefficients

For each \(L\) and \(\epsilon>0\) there is a number \(N=N(d,L,\epsilon)\) such that for any probability \(\beta\) on finitely many sites, the family \(P_{p,q}\) of degree at most \(L\) has an \(\epsilon\)-net of at most \(N\) family members in the metric
\[
                          \int\|P-P'\|\,d\beta .
\]
We give the count using the sampling argument for [packing bounds](../audits/literature/Hsu20/readme.md#yin), with a direct estimate of the possible quantized values here.

First quantize the real and imaginary entries into a fixed finite grid of sufficiently small mesh that equality of all the quantized values forces norm distance at most \(\epsilon/2\).
Use \(0<\epsilon<1\).
At any \(s\) specified sites all the grid data are determined by signs, including equality, of at most \(C_\epsilon s\) real polynomials of degree at most two in the real and imaginary coefficients.
Indeed test the denominator for zero and, off that case, clear it in every comparison with a grid level.
Treat the monomials of degree at most two in the coefficients as independent coordinates of a fixed real space of dimension \(D\) depending only on \(d,L\).
All tests are now linear in these coordinates.

The number of achievable sign patterns for \(a\) affine real hyperplanes in dimension \(D\) is at most \(C_D(1+a)^{2D}\).
For strict signs, adding a new hyperplane splits at most the number of open regions of the induced arrangement on that hyperplane, since each strict region is convex.
Induction on dimension and number gives the bound \(\sum_{i=0}^D{a\choose i}\).
Coincident hyperplanes or constant tests can be removed for this bound.
To include equality, first choose at most \(D\) of the vanishing equations cutting out the common affine intersection of all vanishing equations at the chosen point.
Every test vanishing identically on this intersection is then fixed, and the remaining signs are strict on it at that point.
The number of possible choices times the strict bound gives the asserted polynomial estimate.
This bounds the patterns on \(s\) sites by a polynomial in \(1+s\) independent of their locations and the coefficient sizes.

If \(M\ge2\) tests have all pairwise distances greater than \(\epsilon\), for each pair a random site distinguishes their grid data with probability at least \(\epsilon/2\), since the projection distance is at most one.
On \(s=\lceil 6\epsilon^{-1}\log M\rceil\) independent sites, the probability of missing some pair is bounded by \({M\choose2}e^{-s\epsilon/2}<1\).
Thus the polynomial pattern bound is at least \(M\) for this logarithmic \(s\).
It follows that \(M\) is bounded uniformly in \(\beta\).
Greedy selection of tests at distances greater than \(\epsilon\) therefore stops with the required net.

### One permutation

Assume condition 2.
At each index use the net for \(\beta_j=(\mu_j+\nu_j)/2\).
Pad by repetitions to exactly \(N\) tests \(P_1,\ldots,P_N\), which may vary with the index.
Send each site \(z\) to
\[
                               H_j(z)=(P_1(z),\ldots,P_N(z)).
\]
The two resulting lists lie in a fixed compact space, a product of the spaces of projections of rank at most one on \(\mathbb C^2\), with the maximum of the operator distances.
By condition 2 all fixed mixed moments of their entries have differences tending to zero.
Along any subsequence on which both empirical probabilities have weak limits, these limits are therefore equal by polynomial approximation on the compact space.

It follows that the minimum mean distance between the two new lists over permutations tends to zero.
Otherwise pass to a subsequence bounded away from zero and then to a further one with the two weak limits.
Partition the compact space into finitely many sets of arbitrarily small diameter with boundaries null for the common limit, by finite covers by balls with null boundaries and taking successive differences.
In each set match the smaller of the two counts.
The unmatched proportion tends to zero, and the remaining matches cost at most the diameter of the space per pair.
This contradicts the subsequence bound, as in the [matching argument of C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation).

With such minimizing permutations, for any test \(P_{p,q}\) of degree at most \(L\) choose a net member within \(\epsilon\) in the mean distance for \(\beta_j\).
The triangle inequality bounds the matched mean distance for \(P_{p,q}\) by the minimum just obtained plus \(2\epsilon\), counting the two approximation errors on the original lists.
This is uniform in \(p,q\).
Apply the construction for \(L=k,\epsilon=1/(k+1)\), \(k\ge1\).
Choose increasing index thresholds after which the corresponding minimum is at most \(\epsilon\).
Use the permutations for each \(k\) from its threshold until the next threshold.
The tests increase with \(k\), so the resulting single sequence satisfies (2) at every fixed degree.
This proves condition 3 and the equivalences.

## Current assessment

[Selected decision](#decision-reviewed-uniform-matching)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:10 |
| status | open |
| reason | Test whether one scalar diagonal entry suffices to control all the projected pairs by one matching, including coefficients and exceptional zero sets that vary with the index. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three equivalent uniform comparisons of finite lists, joint column moments, common zeros, one matching and the variant with conjugate letters. |
| argument | [Argument](#argument) | Gaussian averaging with a uniform scalar limit, tensor products, sampling and the sign count, then compact matching for a net varying with the lists. |
| support | [Hsu20](../audits/literature/Hsu20/readme.md#yin) | Sampling argument for uniform packing, with a direct quantization and count here. |
| support | [C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation) | Finite partitions for matching lists with common weak limits. |

### Decision reviewed-uniform-matching

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:14 |
| status | proved |
| reason | The estimates include zeros and coefficient choices varying at every index. The sampled net gives a single permutation simultaneously at all fixed degrees. The strict-sign attribution raised in the review is supplied separately below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three equivalent uniform comparisons of finite lists, joint column moments, common zeros, one matching and the variant with conjugate letters. |
| argument | [Argument](#argument) | Gaussian averaging with a uniform scalar limit, tensor products, sampling and the sign count, then compact matching for a net varying with the lists. |
| support | [Hsu20](../audits/literature/Hsu20/readme.md#yin) | Sampling argument for uniform packing, with a direct quantization and count here. |
| support | [C950](Yin_C_A0950_v1.md#necessity-and-a-matching-observation) | Finite partitions for matching lists with common weak limits. |
| support | [BV19](../audits/literature/BV19/readme.md#yin) | Lemma 2.2(1), (2.1), p. 7 for the strict affine region bound when the number of hyperplanes is at least the dimension, and [Stanley](../audits/literature/Sta07/readme.md#unaudited-discovery-overview), Lemma 2.1, p. 404 for the recurrence. These identify the established results proved locally. |
| review | [R917](../audits/reviews/Yin_R_A0917_v1.md#finding) | All three conditions, the orders of limits and suprema, Gaussian averaging, joint moments, sign count, packing and the common permutations. |

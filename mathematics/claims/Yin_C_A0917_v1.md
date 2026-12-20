---
author: Yin
---

# First cohomology on the unit ball of the group algebra

A fixed sequence of rectangular group-ring contractions tests all the cocycles of [C916](Yin_C_A0916_v2.md#statement).
It recovers the first cohomology dimension by counting singular values of derivatives above increasing thresholds.
The entries of the sequence can be chosen before imposing the group relations.
One needs neither additional free operators in the tests nor a prior choice of harmonic coordinates for the derivative being tested.

## Statement

### The escape of the derivative

Use \(G,S,p,u,M,\tau,d,b,\beta\) and (1) of [C916](Yin_C_A0916_v2.md#a-family-of-cocycles).
Write \(\epsilon:\mathbb C G\to\mathbb C\) for the augmentation, \(u\) also for the linear representation, and \(\partial_b\) for the linear extension of \(b\).
Apply these maps entrywise with the row blocks for \(\partial_b\), so
\[
            \partial_b(XY)=u(X)\partial_b(Y)
                       +\partial_b(X)(\epsilon(Y)\otimes I_d).       \tag{1}
\]
For \(X\) of size \(lN\)-by-\(kN\), \(l,k,N\ge1\), the derivative has \(lN\) rows and \(kNd\) columns.
Use **summed** output trace divided by \(kN\) and put
\[
  \Theta_s(\partial_b X)=\frac{1}{kN}
      (\operatorname{Tr}_{lN}\otimes\tau)
         \left(1_{(s^2,\infty)}\big((\partial_b X)(\partial_b X)^*\big)\right).
\]
Use the full group \(C^*\)-norm at the indicated rectangular sizes.
Then
\[
 \lim_{s\to\infty}
     \sup_{N,\ X\in M_{lN,kN}(\mathbb C G),\ \|X\|\le1}
               \Theta_s(\partial_b X)
                   = \tau\big(\min(l/k,\beta)\big).                 \tag{2}
\]
The same answer holds with \(\epsilon(X)=0\) imposed, and in the square case even for self-adjoint \(X\) with \(\epsilon(X)=0\).

For every \(l,k\) there is one sequence of such contractions \(X_n\), at sizes \(l N_n\)-by-\(k N_n\) and with zero augmentation, for which
\[
       \Theta_{s_n}(\partial_b X_n)\longrightarrow
              \tau\big(\min(l/k,\beta)\big)
      \quad\text{whenever }s_n\to\infty,\quad s_n/\sqrt n\to0 .     \tag{3}
\]
The sequence depends only on the finite alphabet with its probabilities and \(l,k\).
It works simultaneously for every group as specified, every generating tracial representation and every finite row of affiliated cocycles.
The constants \(N_n\) need not be small.
In the square case a self-adjoint sequence is available.
The derivative normalized by \((8k+1)/\sqrt n\) for the cocycle \(a\) of (1) of C916 has squared singular law on the **output**, with probability trace, converging weakly to the mixture of \(\mu_{(k/l)\beta}\) by \(\tau\).
Its actual normalized ranks, using the division by \(kN_n\) of (2), converge to the right side of (2).

The function of the positive rational number \(l/k\) in (2) determines the spectral probability of the positive central element \(\beta\).
For \(l/k\ge d\) it gives the full dimension \(\tau(\beta)\).
In particular with the harmonic projection for the regular representation with the canonical group trace in C916 and such sizes, (2) gives the first \(L^2\)-Betti number.

## Argument

### An upper bound for all inputs

For all \(X\) the decomposition of C916 gives
\[
   \partial_b X=(\partial_a X)(I_{kN}\otimes H)
          +u(X)(I_{kN}\otimes T)-(I_{lN}\otimes T)
                                      (\epsilon(X)\otimes I_d).    \tag{4}
\]
The last two terms are uniformly bounded in measure at the indicated normalization on the full unit ball.
Indeed both outside actions have norm at most one, and the two copies of \(T\) have the fixed singular tails multiplied by \(1\) and \(l/k\), respectively.
The first term has input support under \(I_{kN}\otimes q\).
By the central trace bound in [C916](Yin_C_A0916_v2.md#the-mass-at-zero) its normalized rank is at most \(\tau(\min(l/k,\beta))\).
The [rank cuts of C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) at half the threshold on the two error terms prove the upper bound in (2).
No estimate on the norm of the first term is needed.

### Replacing a circular family by finite matrices

We give a simultaneous construction for any finite list of letters \(c_\alpha\).
Fix a positive integer \(m\).
Use free group generators \(v_{\alpha h}\), \(1\le h\le m\), and take
\[
                          C_\alpha=m^{-1/2}\sum_{h=1}^m v_{\alpha h}.
\]
For any word of length \(2r\) in the \(C_\alpha\) and their adjoints, its group trace differs from the corresponding free circular moment by at most \(16^r/m\).
Odd moments vanish.
Indeed an assignment of indices \(h\) gives the identity exactly when it admits a noncrossing pairing with equal labels, equal assigned indices and opposite exponents on each pair.
Successive free cancellations give such a pairing and conversely.
For each admissible pairing of labels and exponents there are \(m^r\) assignments.
For two distinct pairings there are at most \(m^{r-1}\) assignments common to both, since some pair links two different blocks of the first.
Counting the union and dividing by \(m^r\) gives the error bound using at most \(4^r\) pairings.
Their number is the circular moment by [NS06](../audits/literature/NS06/Yin_U003.md#inspected-passages).

For all words of lengths up to \(2n\) we can realize exactly these group traces by finite matrices.
On the free group ball of radius \(2n\) extend the partial left translation by each generator, wherever it stays in the ball, to a permutation by matching the unused points.
Its inverse agrees with the inverse translation wherever both endpoints are in the ball.
The group generated by these permutations is finite, and every reduced nonidentity word of length at most \(2n\) moves the original identity point, by following the suffixes.
Use the regular permutation matrices of this finite group and their normalized trace.
In particular the construction uses no relations in \(G\).

### Word sums at increasing sizes

For each \(n\) label the matrices by triples \((i,j,w)\), \(1\le i\le l\), \(1\le j\le k\), \(w\in S^n\).
Write \(p(w)\) for the product of the letter probabilities and \(g_w\) for the corresponding group element.
Define the rectangular group-ring matrix
\[
               Y_n=\left[\frac1{\sqrt l}
                      \sum_{w\in S^n}\sqrt{p(w)}
                               C_{ijw}\otimes(g_w-I)\right]_{i,j}. \tag{5}
\]
Here \(I\) denotes the group algebra unit.
The finite matrix size will be \(N_n\), and \(\epsilon(Y_n)=0\).
The use of individual paths instead of endpoints does not change any circular alternating moments with the corresponding coefficients.
In each matching pair the path weights multiply to \(p(w)\), and summing over paths with one endpoint gives \(p_n(g)\).

Choose \(m=m_n\) so large that for orders \(1\le r\le n\) the normalized output moments of both
\[
                      u(Y_n),\qquad \frac1{\sqrt n}\partial_a Y_n
\]
times their adjoints differ by at most \(1/n\) from those with the finite matrices replaced by standard free circulars.
Here a moment of order \(r\) means the trace of the \(r\)-th power of the indicated product with its adjoint.
This choice can be made from the alphabet alone for fixed \(l,k\).
Indeed \(\|u_{g_w}-I\|\le2\) and \(\|a(g_w)\|\le n/\sqrt{\min_s p(s)}\) by [C916 (1)](Yin_C_A0916_v2.md#a-family-of-cocycles) and the word rule.
The latter is an operator norm of a row independent of the number of columns \(d\).
Regard each such coefficient as a rectangular matrix supported at the indicated block.
An output moment uses the trace normalized by \(l\) on this side and a probability trace on the circular or finite matrix side.
There are at most \((lk |S|^n)^{2r}\) terms, each bounded on the first side by \((2+n/\sqrt{\min_s p(s)})^{2r}\).
The product of these two factors and \(16^r/m\) can be made at most \(1/n\) simultaneously for every indicated order.
This proves the claimed finite choices and fixes \(N_n\).

The probability laws of
\[
         n^{-1}(\partial_a Y_n)(\partial_a Y_n)^*
\]
therefore tend weakly to the stated mixture by [C916 (4)](Yin_C_A0916_v2.md#rectangular-tests).
For clarity, convergence of each moment to those of a compactly supported probability implies weak convergence here.
The first moment bounds give tightness, and for each fixed power a bound for one higher moment passes that moment to any weak limit by truncation.
The limiting moments force support in the same compact interval by testing successively higher powers.
Polynomial approximation gives uniqueness.

The auxiliary circular version of \(u(Y_n)\) has norm at most \(4\sqrt k\) for every \(n\).
Both covariance maps of the rectangular circular sum have norms at most \(4\max(1,k/l)\le4k\), by the estimate \(2\) on every coefficient \(u_{g_w}-I\) before the path weights and block normalization.
One sees the norm estimate by writing each map as a row times a block diagonal input times the adjoint row and bounding the image of the identity.
Use the [pairing bound of C916](Yin_C_A0916_v2.md#alternating-pairings).
Consequently the finite matrix version satisfies
\[
       \frac1{lN_n}(\operatorname{Tr}\otimes\tau)
                    \left(1_{(R^2,\infty)}(u(Y_n)u(Y_n)^*)\right)
                   \longrightarrow0,\qquad R=8k .                  \tag{6}
\]
Indeed the limit superior is at most \((16k/R^2)^r\) for every fixed \(r\), by the moment estimates.
We have made no assertion of operator norm convergence for the finite matrix approximants.

### Enforcing the full norm bound

Take a scalar \(L_n\ge R\) bounding the norm of \(Y_n\) in **all** unitary representations.
For example sum the scalar matrix norms of the coefficients in the path expression, counting each occurrence of a group difference twice with the corresponding weight.
Choose a real polynomial \(f_n\) uniformly within \(1/(n L_n)\) on \([0,L_n^2]\) of the function
\[
                    f(t)=\min(1,R^2/t),\qquad f(0)=1 .
\]
This choice uses only the displayed scalar bounds, by polynomial approximation on a compact interval.
Put
\[
        X_n=(R+1)^{-1}f_n(Y_nY_n^*)Y_n .
\]
Since \(\sqrt t\,f(t)\le R\) and \(\sqrt t\,|f_n(t)-f(t)|\le 1/n\) there, \(X_n\) is a contraction for the full group norm and still has zero augmentation.
By (1) the derivative of the first factor drops out exactly.
In particular
\[
  \frac{R+1}{\sqrt n}\partial_a X_n=
                 f_n(u(Y_n)u(Y_n)^*)\frac{\partial_a Y_n}{\sqrt n}. \tag{7}
\]
On the spectral interval \([0,R^2]\) the multiplier differs from the identity by norm at most \(1/(n L_n)\).
On the complementary interval its contribution to the difference has normalized rank tending to zero by (6).
The second factor on the right of (7) is bounded in measure by the preceding moment estimates.
It follows by cutting it at a fixed norm and then increasing the cutoff that the difference between the normalized derivatives in (7), with and without the multiplier, tends to zero in measure.
The normalization by \(l N_n\) and that by \(kN_n\) differ by a fixed factor.
Thus their squared singular laws have the same weak limit.
Indeed the sum inequality bounds the singular tails in either direction by shifting a positive threshold by any smaller positive amount and adding a tail of the difference.
Apply this at positive continuity thresholds, then use that both output laws have mass one.

For \(t_n>0\) with \(t_n/\sqrt n\to0\), this gives
\[
       \liminf_n\Theta_{t_n}(\partial_a X_n)
                         \ge\tau(\min(l/k,\beta)).                  \tag{8}
\]
First use fixed positive continuity thresholds for the normalized derivatives, then let the thresholds decrease to zero and use the exact mass at zero in C916.
The opposite bound already holds on the normalized rank, since \(\partial_a X_n\) has right support under \(I_{kN_n}\otimes q\).
This also proves the rank assertion.

### Restoring the original coefficients

Put \(A_n=\partial_a X_n,\ B_n=\partial_b X_n\), and \(J_n=u(X_n)(I_{kN_n}\otimes T)\).
The last term in (4) vanishes by augmentation and hence
\[
                        A_n=(B_n-J_n)(I_{kN_n}\otimes H^\dagger),
\]
where \(H^\dagger\) is the affiliated inverse on \(q\), extended by zero.
For fixed \(L>0\), cut \(H^\dagger\) at \(L\) and the two terms \(B_n,J_n\) at \(s_n\).
The resulting product has norm at most \(2 Ls_n\).
By the sum and product rank bounds,
\[
   \Theta_{2 Ls_n}(A_n)\le\Theta_{s_n}(B_n)+\Theta_{s_n}(J_n)
            +(\operatorname{Tr}_d\otimes\tau)
                                  (1_{(L,\infty)}(|H^\dagger|)).
\]
The middle error tends to zero by boundedness in measure and \(s_n\to\infty\).
Apply (8) at \(t_n=2Ls_n\) before sending \(L\to\infty\).
This proves (3) and hence the lower bound in (2), since the suprema decrease with the threshold and we may use \(s_n=n^{1/4}\).

### The square case and all aspect ratios

When \(l=k\) one may replace \(X_n\) by the self-adjoint block matrix with zero diagonal and off-diagonal entries \(X_n,X_n^*\), doubling \(N_n\).
Indeed the adjoint of (5) has the same construction with paths reversed and inverted, the two block indices interchanged and all coefficient matrices adjointed.
Path probabilities agree by symmetry.
The same noncrossing pairing count applies to this relabeling with reversed adjoints, and the same full norm bound applies.
Also \(X_n^*=(R+1)^{-1}f_n(Y_n^*Y_n)Y_n^*\).
The proof thus applies to both off-diagonal derivatives separately.
The output squared modulus of the new derivative is diagonal with those two output products.
Averaging their probability laws gives the same limits.

Finally \(t\mapsto\tau(\min(t,\beta))\) is continuous and its right derivative at each \(t>0\) is \(\tau(1_{(t,\infty)}(\beta))\), by the scalar difference quotients bounded by one.
These tails determine the probability law, including the remaining mass at zero.
Since \(0\le\beta\le d\), the last dimension assertions follow.

## Current assessment

[Selected decision](#decision-reviewed-cohomology-contractions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:36 |
| status | open |
| reason | Verify a single sequence of full norm contractions independent of the group relations and of the row of cocycles, with zero augmentation and sharp recovery after removing the harmonic normalization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rectangular sizes and all threshold sequences specified, the zero augmentation and self-adjoint restrictions, universal finite inputs, arbitrary affiliated cocycles, the harmonic squared law and first Betti number with the canonical trace. |
| argument | [Argument](#argument) | Finite permutation realizations of word moments, uniform error estimates at increasing sizes, a left polynomial cutoff, rank bounds for both changes of the derivative, and inversion of the aspect ratio function. |
| dependency | [C916 v2](Yin_C_A0916_v2.md#statement) | Harmonic quotient, polar normalization, both covariance recursions, compact limiting law, exact zero mass and the first Betti number with the canonical trace. |
| dependency | [NS06 U003](../audits/literature/NS06/Yin_U003.md#inspected-passages) | Mixed circular moments as noncrossing pair counts with opposite adjoints. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail bounds, with the size factors accounted for by division by the same number on both sides. |
| support | [C915](Yin_C_A0915_v1.md#decision-reviewed-central-escape) | Comparison with scalar tests for a star derivation with equal left and right representations. |

### Decision reviewed-cohomology-contractions

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:42 |
| status | proved |
| reason | Moment approximants can be chosen from the weighted alphabet independently of the cocycles. Zero augmentation permits a left cutoff without a derivative error. The rank bounds for both coefficient changes match the lower limit from the harmonic law. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rectangular sizes and all threshold sequences specified, the zero augmentation and self-adjoint restrictions, universal finite inputs, arbitrary affiliated cocycles, the harmonic squared law and first Betti number with the canonical trace. |
| argument | [Argument](#argument) | Finite permutation realizations of word moments, uniform error estimates at increasing sizes, a left polynomial cutoff, rank bounds for both changes of the derivative, and inversion of the aspect ratio function. |
| dependency | [C916 v2](Yin_C_A0916_v2.md#statement) | Harmonic quotient, polar normalization, both covariance recursions, compact limiting law, exact zero mass and the first Betti number with the canonical trace. |
| dependency | [NS06 U003](../audits/literature/NS06/Yin_U003.md#inspected-passages) | Mixed circular moments as noncrossing pair counts with opposite adjoints. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail bounds, with the size factors accounted for by division by the same number on both sides. |
| support | [C915](Yin_C_A0915_v1.md#decision-reviewed-central-escape) | Comparison with scalar tests for a star derivation with equal left and right representations. |
| review | [R874](../audits/reviews/Yin_R_A0874_v1.md#finding) | Full review of the simultaneous finite matrix construction, the full norm and both trace scalings, reversal in the square case and the exact recovery, with direct verification of the uses of C916 v2. |

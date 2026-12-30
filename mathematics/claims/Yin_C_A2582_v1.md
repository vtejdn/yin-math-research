---
author: Yin
---

# Growing matrices over the original matching groups and the depth of comparison with free lifts

I obtained these consequences for Yin on 30 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In the original marking, the shortest relation controls a whole range of orders and the cost of the comparison at every depth.
For arbitrary additional elements one can make comparisons with no bound on the matrix order, even after selecting the marking.
There are different hypotheses for a bounded number of group labels and for arbitrarily many labels.

## Statement

### Traces and the original generators

Take the [original matching law of C2106](Yin_C_A2106_v1.md#the-original-matching-law), with fixed free group \(F\), quotient \(\pi:F\to G\) at size \(n\), and \(L=\lfloor c_0\log n\rfloor\) as in C2133.
There are events of probability tending to one on which all the following comparisons hold, with asymptotic statements uniform throughout the events.
Use left convolution and the regular trace summed on matrix diagonals.
For an \(N\)-square matrix set
\[
  \rho(P)=\frac{r(P)}N,\qquad
  h_t(P)=\frac1N\mathrm t(I+tP^*P)^{-1},\qquad
  B_s(P)=\frac1{2N}\mathrm t\log(I+e^{2s}P^*P)-s\rho(P),
                 \quad t>0,\quad s\ge0 ,
\]
where \(r\) is the summed rank.
Thus \(B_s\) decreases to \(\mathcal P(P)/N\) with zero omitted.
In every comparison \(\widetilde P\) denotes the free evaluation.

For an arbitrary integral word matrix in the original letters with
\[
                 \sum_{i,j,w}|c_{ij,w}|(1+|w|)\le HN                  \tag{1}
\]
and fixed \(H\), one has
\[
 \begin{aligned}
   0\le \rho(\widetilde P)-\rho(P)&\le C_H/L,\qquad
   \sup_{t>0}|h_t(P)-h_t(\widetilde P)|\le C_H/L,\\
   |B_s(P)-B_s(\widetilde P)|&\le C_H(1+\log L+s)/L,\qquad
   B_s(P)\ge -C_H(1+\log L+s)/L .
 \end{aligned}                                                       \tag{2}
\]
There is no bound on \(N\).
At bounded length and with bounded absolute coefficient sums in each row and column one may omit \(\log L\) in (2), allowing dependence on the bounds.

For complex matrices written as \(B_0+\sum_\lambda B_\lambda w_\lambda\) take the cost \(K=N+2\sum_\lambda |w_\lambda|\operatorname{rank}_{\mathbb C} B_\lambda\) on the nonconstant words.
The rank and slope errors are at most \(C K/(NL)\).
There is an absolute constant for the given matching law such that \(K<cL\) gives **exact rank equality**.
At equal ranks,
\[
                 \mathcal P(P)\le\mathcal P(\widetilde P)+C K/L .      \tag{3}
\]
On every sufficiently large sample in the events, integral matrices with at most four units of absolute coefficient sum per row and per column and word length at most one can have a rank difference of one in order \(\asymp L\).
At orders of the same magnitude the per-coordinate difference of the two \(B_s\)'s can stay bounded away from zero at \(s=O(L)\), even with both matrices boundedly invertible.
Thus the comparison through \(s=o(L)\) in (2) cannot generally extend to all linear depths.
This does not contradict the much longer comparison for a **fixed** integral input in [C2143](Yin_C_A2143_v1.md#positive-masses-and-logarithms).

### Unrestricted additional elements

Fix integers \(d,k\ge0\), take any \(g\in G^d\), and allow the following calculations on \(g\) and on the images of **all** original words of length at most \(b_n=o(L)\).
Use at most \(k\) operations per result, each a multiplication, inversion or power by any integer, allowing reuse.
Write \(S\) for the set of results, including the inputs.
For every such sequence \(b_n\) one can choose **one** lift \(u\in F^d\) of each \(g\), giving a section \(\sigma:S\to F\) by using \(u\) and the original free words.
The lift works for both of the following comparisons.

1. For fixed numbers of labels and coefficient slots, choose the group labels anywhere in \(S\).
   Use (1) of [C2579](Yin_C_A2579_v1.md#integral-coefficient-matrices) for the scalar coefficient matrices of arbitrary order \(N\), so the sum of their \(\log\det(I+Y^*Y)\) is at most \(H N\) for any fixed \(H\).
   The discrepancy of every fixed finite list of the measurements there between these labels and their images by \(\sigma\) tends to zero, uniformly in the choices of labels, \(N\), all allowed integer matrices, all complex parameters and all positive slope scales.
   This includes relative inverse expressions at fixed block sizes.
   The finite exceptional parameter conclusions (3)–(5) of C2579 also hold on the sampled side at all sufficiently large sizes.
2. Allow any \(N\)-square matrix over \(\mathbb ZG\) supported in \(S\), of total absolute coefficient sum at most \(HN\).
   No bound on the number of labels or the cost of spelling individual powers is needed.
   Then
   \[
     \begin{aligned}
          0\le \rho(\widetilde P)-\rho(P)&\le\varepsilon_n,\qquad
          \sup_{t>0}|h_t(P)-h_t(\widetilde P)|\le\varepsilon_n,\\
          |B_s(P)-B_s(\widetilde P)|&\le\varepsilon_n(1+s),\qquad
          B_s(P)\ge -\varepsilon_n(1+s)
     \end{aligned}                                                    \tag{4}
   \]
   for some \(\varepsilon_n\to0\) independent of \(N,P,g\).

For each fixed tolerance in these two comparisons one may instead take \(b_n=\lfloor\theta L\rfloor\) with \(\theta>0\) depending on the fixed data and tolerance, for all sufficiently large \(n\).
Here the measurement comparisons leave all the scalar slots free once one prescribes the finite list, the number of names and the budget.
The finite exceptional parameter assertions in part 1 refer to the finitely many group names and the specified polynomial form, independently of the lift.
These tests keep the coefficient slots fixed as in C2579 (3).

### A bound from the radius of the section

In part 2 let \(R\) be sufficiently large and suppose that every product of at most \(2R\) letters from \(S\) and their inverses is the identity precisely when the corresponding product of lifted letters is the identity.
Take \(R\) integral and \(T=\log R-5\log\log R\).
Then (4) holds with \(C_H/\log R\) for its error coefficient, and
\[
      B_s(P)\ge B_s(\widetilde P)
                -C_H\left((\log R)^{-2}+\frac{(s-T)_+}{\log R}\right).
                                                                         \tag{5}
\]
In particular the lower bound is \(-o(1)\) through \(\log R+o(\log R)\).
This radius estimate holds for every quotient of a free group with a section on the indicated labels satisfying that product test.
It does not bound the missing integral to infinite depth.

## Argument

### Shortest relations and matrix order

Use the simultaneous events of [C2133](Yin_C_A2133_v1.md#statement) and [C2137](Yin_C_A2137_v1.md#no-bound-on-size-for-integrality), retaining [C2125](Yin_C_A2125_v1.md#statement).
Intersect with the events of [C2106](Yin_C_A2106_v1.md#two-conclusions) giving a shortest freely reduced nonempty relation of length at least \(\gamma L\) for fixed \(\gamma>0\), minimum degree at least five and at most \(2^{\lambda L}\) vertices for fixed \(\lambda\).
The shortest relation has length \(l=O(L)\) too.
Indeed a ball with no collisions in nonbacktracking paths of length at most \(j\) contains at least \(4^j\) vertices by the minimum degree.
For \(j>\lambda L\) there must be a cycle of length at most \(2j\), using the two paths at a collision and removing their common portions.
Its label is nonempty and reduced by immersion and is killed by the presentation.

Thus [C2581](Yin_C_A2581_v1.md#ranks-resolvents-and-logarithms) applies with its length parameter \(\lfloor(l-1)/2\rfloor\asymp L\).
Use its integral formulas for (2).
For the complex coefficients factor each \(B_\lambda\) through its ordinary rank and omit zero terms.
This gives the stated \(K\).
Both regular ranks before normalization are integers by C2137 for the sample and the free rank assertion used there.
This proves the exact comparison below the size threshold and (3) by C2581.
Using the same shortest word in [the circuits of C2581](Yin_C_A2581_v1.md#a-relation-at-the-depth-of-the-estimate) gives all the examples on the sample itself.
The positive gap in (6) there has \(\mathcal P(P)=0\), so it concerns accuracy of comparison.

### Unbounded internal order on a bounded number of labels

Take all markings by a fixed number of elements from the samples on the given events, allowing subgroups.
All marked limits at \(n\to\infty\) are fully residually free by C2125, part 4.
They belong to the class of C2578.
Indeed [C1584](Yin_C_A1584_v1.md#a-finite-product-for-each-finitely-generated-group) places residually free groups in the class generated from the trivial group by directed unions and actions on trees.
It uses finite products and subgroups there, both allowed by C2578.
Consequently C2579 gives, for any required error and fixed list in part 1, a single radius of word agreement sufficient for all the comparisons, as well as (3)–(5) there on these markings.
This step would not follow from the integrality of each fixed-size rank after division by \(N\).

By the [product assertion of C2133](Yin_C_A2133_v1.md#simultaneous-products), for any fixed \(2R\) and for all late samples there is a simultaneous lift on the indicated calculation set with a linear radius \(\theta L\) of original words for some \(\theta>0\).
Choose \(2R\) at least the required word radius.
The finite list of names is selected only after this lift.
For \(b_n=o(L)\), choose increasing thresholds so that for each integer \(R\) and every \(n\) after its threshold we can use this product assertion with \(b_n\).
The thresholds can be strictly increasing and tend to infinity.
Taking the largest available \(R\) gives a single choice working through radii tending to infinity.
Every fixed list then has vanishing discrepancy on the same lifts, and the next comparison uses only these radii.

### Many labels at a fixed product radius

Work now under just the hypotheses of (5).
For a matrix \(A\) in either evaluation put, for real \(u\),
\[
                 W_A(u)=\frac1{2N}\mathrm t\log(I+e^{2u}A^*A).
\]
Its derivative \(1-h_{e^{2u}}(A)\) increases from zero to \(\rho(A)\).
Also \(W_A(u)\le H e^u\) by \(\tfrac12\log(1+x^2)\le x\) for \(x\ge0\), since a matrix unit times a group element has summed trace norm one.
We have
\[
             \rho(P)\le\rho(\widetilde P),\qquad
             W_{\widetilde P}(u)\ge u\,\rho(\widetilde P)
                                             \quad(u\ge0).             \tag{6}
\]
The first inequality is the algebraic comparison of [C2126 (7)](Yin_C_A2126_v1.md#the-algebraic-upper-bound-and-equality), for any group quotient of a free group.
It uses free polynomial factorization with inverse letters eliminated, with no bound on size.
The second is the determinant sign for an integral matrix on a free group, as used in C2126 (5).
Here the lift is a word formula in the free generators, regardless of word lengths.

Put \(M=(\log R)^3\).
In the common formula replace by zero every row and column whose absolute coefficient sum exceeds \(M\).
The change in either matrix has normalized rank at most \(2H/M\).
This bounds the change in each \(h_t\) by \(2H/M\).
Indeed an input spectral subspace for singular values at most \(v\) intersects the kernel of the difference with loss of dimension at most its rank.
The intersection projects injectively into the corresponding subspace for the changed matrix, since the norm on it is at most \(v\) times the input norm.
Interchanging the matrices bounds the difference of the two distribution functions and integration against the decreasing test in \([0,1]\) gives the assertion.

Both shortened matrices have norm at most \(M\).
For this, dominate the norm in each output coordinate by the nonnegative matrix of absolute coefficient sums applied to the vector of input norms, and use the row and column sum bounds.
The two Grams now have identical moments through order \(R\), because a product in such a trace tests at most \(2R\) labels.
For \(u\le T\) the function
\[
                    x\longmapsto(1+e^{2u}x)^{-1}
\]
on \([0,M^2]\) has a polynomial approximation of degree at most \(R-1\) and error at most \(2e^{-(\log R)^2}\).
Indeed put \(z=1+e^{2u}x\) and use the residual
\[
       D_R(z)=\frac{\mathcal T_R(1+2(1-z)/(e^{2u}M^2))}
                     {\mathcal T_R(1+2/(e^{2u}M^2))}
\]
with \(\mathcal T_R(\cos\alpha)=\cos(R\alpha)\).
The polynomial \((1-D_R(z))/z\) has the required degree.
The numerator of the residual is bounded by one, and its denominator is
\(\cosh(2R\operatorname{arsinh}(e^{-u}/M))\) by the cosine recurrence.
Since \(e^{-u}/M\ge(\log R)^2/R\), this is at least \(\tfrac12 e^{(\log R)^2}\) for all sufficiently large \(R\), using \(2\operatorname{arsinh}(x)\ge x\) on \([0,1]\).
The division in the error costs nothing since \(z\ge1\).

Consequently \(|W_P'(u)-W_{\widetilde P}'(u)|\le C_H/(\log R)^3\) for all \(u\le T\).
Both functions are at most \(H/R\) at \(-\log R\).
Integrating on \([-\log R,T]\) gives
\[
       |W_P(u)-W_{\widetilde P}(u)|\le C_H/(\log R)^2
                                         \qquad(0\le u\le T).           \tag{7}
\]
For \(u\ge T\), each of the two derivatives lies in
\[
            \left[\rho(\widetilde P)-C_H/\log R,\ \rho(\widetilde P)\right].
\]
The upper bound follows from (6).
The lower bound follows from the chord from zero to \(T\), by (6)–(7), \(W_A(0)\le H\) and \(T\ge\tfrac12\log R\) eventually.
Sending \(u\) to infinity gives the rank error.
This also gives the slope comparison at all positive scales.
Integrate the derivative difference above \(T\) and use \(B_s(A)=W_A(s)-s\rho(A)\).
The rank correction favors the lower bound on \(B_s(P)-B_s(\widetilde P)\) by (6).
Thus (7) gives (5) and the two-sided assertion in (4) with error coefficient \(C_H/\log R\).
This finishes the comparisons on the common section.

In the original marking (2) applies with average cost in word length.
The radius comparison (5) instead uses the product test on all named inputs and does not charge the numerical powers.
Neither estimate controls the entire logarithmic integral of a general matrix on a sampled group.

## Current assessment

[Selected decision](#decision-reviewed-growing-markings)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:39 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Original marks at growing orders, a common lift with additional elements, arbitrary powers, and the many-label product radius comparison. |
| argument | [Argument](#argument) | Shortest relations, mixed tests on marked limits, rank perturbations, polynomial approximation and convexity. |
| dependency | [C2581](Yin_C_A2581_v1.md#decision-reviewed-ordinary-length) | Rank and slope bounds, upper estimate at equal ranks, integral estimates and examples at any shortest relation. |
| dependency | [C2579](Yin_C_A2579_v1.md#decision-reviewed-uniform-mixed) | Uniform radius and finite exceptional sets for varying marked groups and growing integral models. |
| dependency | [C2578](Yin_C_A2578_v1.md#decision-reviewed-crossed-products) | Class of quotients and its closure under tree actions and subgroups. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original matching law, size and degree bounds and shortest relation lower bound. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Fully residually free marked limits on the simultaneous events. |
| dependency | [C1584](Yin_C_A1584_v1.md#decision-reviewed-residual-series) | Inclusion of residually free groups in the indicated class generated by tree actions and directed unions. |
| dependency | [C2133](Yin_C_A2133_v1.md#decision-reviewed-calculated-supports) | Simultaneous section for short words, arbitrary extra variables and powers through every fixed number of factors. |
| dependency | [C2137](Yin_C_A2137_v1.md#decision-reviewed-exact-marked-ranks) | Integer ranks on the sampled groups and the free groups. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-scope-on-the-whole-sample) | Comparison in (7) for any free lift and the free integral sign in (5). |
| support | [C2143](Yin_C_A2143_v1.md#decision-reviewed-exponential-spectra) | Comparison with fixed inputs. |

### Decision reviewed-growing-markings

| Field | Value |
| --- | --- |
| date | 2026-12-30T17:48 |
| status | proved |
| reason | R2561 verifies the length range, rank and logarithm normalizations, shared section and the estimates with no label count. The distinction between fixed coefficient slots in the exceptional sets and moving parameters in the measurements is explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Original marks at growing orders, a common lift with additional elements, arbitrary powers, and the many-label product radius comparison. |
| argument | [Argument](#argument) | Shortest relations, mixed tests on marked limits, rank perturbations, polynomial approximation and convexity. |
| dependency | [C2581](Yin_C_A2581_v1.md#decision-reviewed-ordinary-length) | Rank and slope bounds, upper estimate at equal ranks, integral estimates and examples at any shortest relation. |
| dependency | [C2579](Yin_C_A2579_v1.md#decision-reviewed-uniform-mixed) | Uniform radius and finite exceptional sets for varying marked groups and growing integral models. |
| dependency | [C2578](Yin_C_A2578_v1.md#decision-reviewed-crossed-products) | Class of quotients and its closure under tree actions and subgroups. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original matching law, size and degree bounds and shortest relation lower bound. |
| dependency | [C2125](Yin_C_A2125_v1.md#decision-reviewed-unrestricted-lifts) | Fully residually free marked limits on the simultaneous events. |
| dependency | [C1584](Yin_C_A1584_v1.md#decision-reviewed-residual-series) | Inclusion of residually free groups in the indicated class generated by tree actions and directed unions. |
| dependency | [C2133](Yin_C_A2133_v1.md#decision-reviewed-calculated-supports) | Simultaneous section for short words, arbitrary extra variables and powers through every fixed number of factors. |
| dependency | [C2137](Yin_C_A2137_v1.md#decision-reviewed-exact-marked-ranks) | Integer ranks on the sampled groups and the free groups. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-scope-on-the-whole-sample) | Comparison in (7) for any free lift and the free integral sign in (5). |
| support | [C2143](Yin_C_A2143_v1.md#decision-reviewed-exponential-spectra) | Comparison with fixed inputs. |
| review | [R2561](../audits/reviews/Yin_R_A2561_v1.md#finding) | Independent check of all conclusions, including quantifiers in C2579 and sharpness of the comparison range. |

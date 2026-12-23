---
author: Yin
---
# Local tests for a logarithmic determinant using one deletion at each root

The distance formula of [C1414](Yin_C_A1414_v1.md#distances) uses an invariant random total order of all columns.
Here one can instead choose a distribution on a finite set of columns at each root.
Only the aggregate changes in finitely many traces of powers have to match.
Each power gives one linear equation, with no joint ordering requirement.
Testing to degree \(r\) gives a bounded error down to singular values of order \(1/r\) after normalization.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses the [closed paths of C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
The approximation here uses interlacing and a polynomial for the derivative of the logarithm.
Compare the [finite row estimate of C1447](Yin_C_A1447_v1.md#statement).

## Statement

### A finite linear program

Take any finite matrix \(A\) over \(\mathbb C G\) for a discrete group \(G\), with \(n\ge1\) columns.
Use left convolution, the group trace \(\mathrm t\) summed on matrix diagonals, and ordinary finite-dimensional trace \(\operatorname{Tr}\).
Put
\[
           M\ge\max(1,\|A\|),\qquad C=M^{-2}A^*A,\qquad
                   o_i=(i,1)\quad(1\le i\le n).
\]
The graph on column sites \((i,g)\) joins distinct sites with a nonzero entry between them in \(C\).
At \(o_i\) take the ball of radius \(r\ge1\), an integer.
For a subset \(B\) of this ball omitting \(o_i\), write \(B^+=B\cup\{o_i\}\), let \(C_B\) be principal compression and put
\[
 \begin{split}
         L_{i,B}(f)&=\operatorname{Tr} f(C_{B^+})
                                   -\operatorname{Tr} f(C_B),\\
         d_{i,B}&=\operatorname{dist}\left(A\delta_{o_i},
                       \operatorname{span}\{A\delta_y:y\in B\}\right).
 \end{split}
\]
The empty compression has trace zero.
Take an arbitrary probability distribution on these \(B\) for each \(i\), denoting its expectation by \(\mathbb E_i\).
With \(s\) the scalar argument of \(f\), impose the following \(r\) linear equalities.
\[
                \boxed{\quad\sum_i\mathbb E_i L_{i,B}(s^j)
                             =\mathrm t C^j\qquad(1\le j\le r).\quad} \tag{1}
\]
No law on the whole group is part of the test.
In the absence of further constraints (1) is always feasible.
For an integral matrix, with integral \(M\), the program and the tests \(d_{i,B}^2\ge a\) at rational \(a\) are rational and can be formed with finitely many word tests.

For every \(\varepsilon>0\) put \(f_\varepsilon(s)=\log(s+\varepsilon)\) and
\[
 \begin{split}
       R_r(-\varepsilon)&=
              \frac{\sinh^2(r\,\operatorname{arsinh}\sqrt\varepsilon)}
                   {r^2\varepsilon},\\
       D_r(\varepsilon)&=
       \frac{\log(1+1/(r^2\varepsilon))+
                       \log(1+r^2\varepsilon)/(r^2\varepsilon)}
            {R_r(-\varepsilon)} .
 \end{split}
\]
Every feasible choice gives
\[
 \begin{split}
     \left|\mathrm t f_\varepsilon(C)-
                  \sum_i\mathbb E_i L_{i,B}(f_\varepsilon)\right|
                       &\le n D_r(\varepsilon),\\
     \mathrm t f_\varepsilon(C)
                       &\ge\sum_i\mathbb E_i
                        \log(\varepsilon+M^{-2}d_{i,B}^2)
                                  - n D_r(\varepsilon).              \tag{2}
 \end{split}
\]
Here \(D_r(1/r^2)\le 2\log 2\), and at fixed \(\varepsilon>0\) the error decreases at least exponentially for large \(r\).

### Consequences for small singular values

Fix \(0<a\le M\).
Minimize the total weight of the sets with \(d_{i,B}<a\) in (1), and write \(b_r\in[0,n]\) for this minimum.
For every \(\varepsilon>0\),
\[
 \begin{split}
  \mathrm t\log(I+\varepsilon^{-1} C)
       &\ge (n-b_r)\log(1+a^2/(M^2\varepsilon))-nD_r(\varepsilon),\\
  \mathrm t\,\min\{\log(M/|A|),\log r\}
       &\le (n-b_r)\log(M/a)+b_r\log r+\tfrac32 n\log2 .             \tag{3}
 \end{split}
\]
At zero use \(\log r\) for the truncated value.
In particular its contribution can detect an actual kernel.

If \(b_r\to0\) along an unbounded sequence, \(A\) is injective and
\[
                              \mathrm t\log|A|\ge n\log a.            \tag{4}
\]
For \(a=1\) this gives the nonnegative sign, including for integral matrices over groups with no assumed order property.
It suffices for every chosen set that some coordinate of \(A\delta_{o_i}\) of modulus at least \(a\) be absent from all the columns in \(B\).
For a larger matrix of known integral rank, (4) on a square submatrix of that size gives the same lower bound for the omitted-zero logarithm by the [deletion comparison of C1420](Yin_C_A1420_v1.md#reducing-to-scalar-sums).

Conversely if \(A\) has a kernel or the ordinary logarithm is strictly less than \(n\log a\), then \(b_r\) is bounded away from zero at all sufficiently large \(r\).
There is a finite polynomial obstruction at some degree \(r\) when the sets with \(d_{i,B}\ge a\) exist at every root.
One can find a real polynomial \(p\) of degree at most \(r\) with
\[
                \mathrm t p(C)<
                   \sum_i\min_{B:\ d_{i,B}\ge a} L_{i,B}(p).        \tag{5}
\]
The polynomial can be taken rational.
For integral data and rational \(a,M\) one can search for it by enumeration.
Infeasibility with zero bad weight alone need not imply strict logarithmic loss.

## Argument

### What the moments require

It suffices to work on the countable subgroup generated by the labels, since the columns, walks and regular trace at the roots stay there.
Assign independent uniform labels on \((0,1)\) to all column sites.
Take \(B\) at each site to consist of the sites in its ball bearing smaller labels.
The difference of traces for \(s^j\) counts closed walks of length \(j\) visiting the site, within the enlarged set, weighted by products of matrix entries and with a distinguished starting time.
The condition \(j\le r\) ensures that all vertices of any such walk are in the ball.
Repeated visits to the site are allowed and the trace difference counts the walk once for the given start.
There is just one site with largest label on each walk, almost surely.
Translation of the weight from the starting site to that largest site gives (1) by [the calculation of C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
Indeed only finitely many relative displacements occur and translation preserves the law, so the sum of the expected incoming weights at the root types equals the sum of the outgoing ones.

More generally, extend the chosen distributions by right translation to every site, and write \(B_x\) for the choice at \(x\).
A sufficient condition for (1) is that for each vertex set \(F\) of a closed walk of length at most \(r\),
\[
                     \sum_{x\in F}\Pr(F\setminus\{x\}
                                                 \subseteq B_x)=1 .  \tag{6}
\]
Indeed send the weight with these fractions to the corresponding sites.
Equation (1) allows the errors in (6) to cancel after weighting and summation at the same length.
The equality for constants holds automatically since each deletion removes one site.
Computing the ball and weights uses only finite products of the given terms and word tests.
For integral entries, independent subsets of the given columns are found by minors of the scalar Gram matrices, and orthogonal projection using an independent subset gives a rational squared distance.

### Polynomial comparison for one deletion

For \(0\le s\le1\) set
\[
          R_r(s)=\frac{1-T_r(1-2s)}{2r^2 s},
                    \qquad T_r(\cos\theta)=\cos(r\theta).
\]
Here \(T_r\) is the Chebyshev polynomial, given by \(T_0=1,\ T_1(x)=x,\ T_{j+1}=2x T_j-T_{j-1}\).
The quotient defining \(R_r\) is a polynomial of degree at most \(r-1\).
Putting \(s=\sin^2\theta\) gives \(R_r(s)=\sin^2(r\theta)/(r^2\sin^2\theta)\) with value one at zero.
Hence
\[
                0\le R_r(s)\le\min(1,1/(r^2 s))\quad(s>0),
\]
using \(|\sin(r\theta)|\le r|\sin\theta|\) by induction.
The same recurrence at \(1+2\varepsilon=\cosh(2\,\operatorname{arsinh}\sqrt\varepsilon)\) gives the stated \(R_r(-\varepsilon)\), which is at least one by \(\sinh(r u)\ge r\sinh u\) for \(u\ge0\).

Choose the polynomial \(p\) by
\[
       p(0)=\log\varepsilon,\qquad
       p'(s)=\frac{1-R_r(s)/R_r(-\varepsilon)}{s+\varepsilon}.
\]
This has degree at most \(r\) since the numerator in the derivative vanishes at \(-\varepsilon\), with the zero derivative allowed.
The function \(h=f_\varepsilon-p\) vanishes at zero and is increasing in the weak sense.
Integrating \(h'(s)=R_r(s)/((s+\varepsilon)R_r(-\varepsilon))\) on the two intervals cut at \(1/r^2\) gives
\[
             h(1)\le\frac{1}{R_r(-\varepsilon)}
                \left(\log(1+1/(r^2\varepsilon))+
                  \frac{\log(1+r^2\varepsilon)-\log(1+\varepsilon)}
                       {r^2\varepsilon}\right)
                     \le D_r(\varepsilon).
\]
This proves the error rates directly from the stated formula.

We have \(0\le L_{i,B}(h)\le h(1)\).
Indeed the eigenvalues of the smaller compression interlace those of the larger one by Cauchy interlacing, as stated in [Meckes, Theorem 3.11, p. 24](../literature/pdf/Mec19.pdf#page=24).
The following dimension argument proves the needed case directly, avoiding the dimension typo in the last maximization of the printed proof.
For any threshold the count above it decreases by at most one, since a subspace on which the strict inequality holds for the quadratic form loses at most one dimension when restricted to the hyperplane.
The count cannot increase by inclusion.
Integrating the difference against \(h'\) proves the bounds.
Thus both \(\mathrm t h(C)\) and \(\sum_i\mathbb E_i L_{i,B}(h)\) are between zero and \(n D_r(\varepsilon)\).
Applying (1) to \(p\) proves the first inequality of (2).

By the scalar Schur complement of the smaller compression plus \(\varepsilon I\),
\[
         L_{i,B}(f_\varepsilon)
             =\log\min_{\substack{\operatorname{supp}z\subseteq B^+\\
                                      z(o_i)=1}}
                          \big(M^{-2}\|Az\|_2^2+\varepsilon\|z\|_2^2\big).
\]
Here the determinant ratio is the minimum by completing the square.
The right side is at least \(\log(M^{-2}d_{i,B}^2+\varepsilon)\), proving (2).
For the sufficient coordinate test, that coordinate survives unchanged in \(Az\) for all these \(z\).

### The tail and the obstruction

Apply (2) to a minimizer, which exists on the finite probability simplices subject to (1).
Use the lower bounds \(a\) and zero respectively for good and bad choices.
Subtracting \(n\log\varepsilon\) proves the first inequality in (3).
At \(\varepsilon=1/r^2\) use
\[
            -\tfrac12\log \max(s,\varepsilon)
                 \le -\tfrac12\log(s+\varepsilon)+\tfrac12\log 2
                 \qquad(0\le s\le1)
\]
and (2), allowing \(\log(M^{-2}a^2)\) for the good terms and \(-2\log r\) for the bad ones.
This proves the second inequality of (3).
In particular, at each \(0<t\le\log r\), the trace at singular values at most \(M e^{-t}\), including the kernel, is bounded by the right side divided by \(t\).

If \(b_r\to0\) along a subsequence take that limit at fixed \(\varepsilon\) in (2), obtaining
\[
                        \mathrm t f_\varepsilon(C)
                                  \ge n\log(\varepsilon+a^2/M^2).
\]
Now decrease \(\varepsilon\) to zero by monotone convergence with a common upper bound.
This gives a finite lower bound excluding any kernel by faithfulness of the trace, and rescaling gives (4).
The assertion about \(b_r\) for strict failure follows by contraposition.
In fact \(b_r\) is nondecreasing since a distribution can be restricted to a smaller ball while preserving the moments of the smaller degrees.
All walks contributing to a deletion visit the root and stay in the smaller ball at those degrees, and the distance can only increase on removing possible predecessors.

For the polynomial assertion we can use the polynomial just constructed.
When (4) fails by a strict loss or a kernel, take \(\varepsilon>0\) so small that
\[
               \mathrm t f_\varepsilon(C)
                                < n\log(\varepsilon+a^2/M^2).
\]
Take \(r\) large enough for \(n D_r(\varepsilon)\) to be smaller than the gap.
For each good \(B\) we have
\(L_{i,B}(p)\ge\log(\varepsilon+a^2/M^2)-D_r(\varepsilon)\)
and \(\mathrm t p(C)\le\mathrm t f_\varepsilon(C)\).
Thus (5) holds.
Strictness and finiteness of the choices allow a rational approximation of the coefficients, which gives the claimed search.
No spectral computation on \(G\) is needed to verify (5).

For the limitation take the integral matrix
\(\left(\begin{smallmatrix}1&1\\1&2\end{smallmatrix}\right)\) on the trivial group at \(a=1\).
Its determinant is one, but conditioning either column on the other gives distance less than one by the area formula.
Using only empty sets fails (1) at \(j=2\), since the two squared off-diagonal entries in the trace of \(C^2\) are missing.
Thus the test with no bad sets already fails at that degree.
For a different illustration take \(\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\).
The empty sets now pass at every degree because the Gram matrix is diagonal.
Each column shares both coordinates with the other, so asking for an unused coordinate along a single total order of the two columns would fail at the second one.

## Current assessment

[Selected decision](#decision-reviewed-deletion-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T18:56 |
| status | open |
| reason | The numerical error bound, obstruction and examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A finite moment test for logarithmic lower bounds and small singular values, with a polynomial witness for failure and a limitation of the converse. |
| argument | [Argument](#argument) | Transport closed walks, integrate a polynomial approximation to the logarithmic derivative and use interlacing to avoid a dependence on ball size. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Transport on finite closed paths and the distance interpretation of principal deletions. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Omitted-zero comparison to a square submatrix of equal rank. |
| support | [C1447](Yin_C_A1447_v1.md#decision-reviewed-window-increments) | Earlier quantitative comparison using a finite row set in an order. |

### Decision reviewed-deletion-moments

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:02 |
| status | proved |
| reason | I accept the proof after R1417. Interlacing bounds the residual independently of the size of every deletion, so the small bad mass limit can be taken before removing regularization. I added the checked attribution to Meckes without changing the argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A finite moment test for logarithmic lower bounds and small singular values, with a polynomial witness for failure and a limitation of the converse. |
| argument | [Argument](#argument) | Transport closed walks, integrate a polynomial approximation to the logarithmic derivative and use interlacing to avoid a dependence on ball size. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Transport on finite closed paths and the distance interpretation of principal deletions. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Omitted-zero comparison to a square submatrix of equal rank. |
| support | [C1447](Yin_C_A1447_v1.md#decision-reviewed-window-increments) | Earlier quantitative comparison using a finite row set in an order. |
| review | [R1417](../audits/reviews/Yin_R_A1417_v1.md#finding) | Independent inspection of the full criterion, estimates, obstruction, cited interfaces and both examples. |

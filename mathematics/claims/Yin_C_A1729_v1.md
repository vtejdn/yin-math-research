---
author: Yin
---
# A second cover at an exactly cancelling return

Three of the exceptional lines in [C1728](Yin_C_A1728_v1.md#statement) give injectivity for every choice of nonzero scalar coefficients.
Two of them require a different cover when a five-column cycle cancels.
On six sheets the same cancellation removes two of four terms and leaves a binomial of infinite order.
The two tests also give a kernel bound for arbitrary homogeneous blocks.

I obtained the result for Yin on 24 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) in [S49](../strategies/Yin_S_A0049.md#route).
Only the specified permutations and admissible scores in the three rows are used here, independently of the completeness of the enumeration.

## Statement

Let \(Q=\langle x,y\rangle\) be torsion-free with \(1,x,y\) distinct.
Assume row B6, B10a or B10b of [the table in C1728](Yin_C_A1728_v1.md#statement).
It suffices that the two permutations give a \(Q\)-action and that the scores extend to lists satisfying \(w_{g k}(i)=w_g(k i)+w_k(i)\), up to a common nonzero scale and a gradient.

For nonzero complex scalars \(\alpha,\beta,\gamma\), the operator
\[
                            T=\alpha+\beta x+\gamma y
\]
is injective on \(\ell^2(Q)\) and has finite ordinary logarithmic determinant \(\ell(T)=\operatorname{Tr}\log|T|\), using the regular trace and left convolution.
If the three coefficients are algebraic integers in a number field \(E\), then
\[
                     \sum_{\sigma:E\hookrightarrow\mathbb C}
                              \ell(T^\sigma)\ge0.                       \tag{1}
\]
Here the embedding acts only on coefficients.
In particular \(\ell(T)\ge0\) for Gaussian integers.

In any crossed product over a division ring by \(Q\), a sum of three nonzero homogeneous terms of these degrees has no nonzero left or right annihilator.

For a group extension \(\Gamma\to Q\) take homogeneous blocks \(A,B,C\) of degrees \(1,x,y\) with invertible affiliated coefficients of size \(n\) over the kernel, as in [C1499](Yin_C_A1499_v1.md#statement).
Then with summed regular traces the kernel dimension satisfies
\[
             \nu(A+B+C)\le
             \begin{cases}
                   n/7 &\text{in B6},\\
                   n/18 &\text{in B10a and B10b}.
             \end{cases}                                               \tag{2}
\]
These estimates allow singular partial cancellations over the kernel.

## Argument

### The optimal unions

Use the singletons on six vertices, and in the two B10 rows also a twelve-element orbit of unordered pairs.
Scores on a pair are sums of the two scores.
Number all lists starting at zero.
Here are the sheet orders in terms of the vertex indices of C1728, writing \(ij\) for a pair.
Use exactly the score representatives from the table there, negating both lists in B10a.
The change of scale, with either sign, is allowed by the character construction.

| Cover | Order |
| --- | --- |
| B6 | \(0,1,2,3,4,5\) |
| B10 singletons | \(0,1,2,4,5,3\) |
| B10 pairs | \(01,12,02,04,24,15,23,05,34,45,13,35\) |

These are full orbits by applying the two permutations.
In the following table the shorter name of a B10 row is followed by the cover degree.
For column \(i\) to row \(g i\), the score is at most \(u_i+v_{g i}\).
The next table gives the equality lists, one string per column, with \(a,b,c\) denoting \(1,x,y\).

| Case | \(u\) | \(v\) |
| --- | --- | --- |
| B6 | \(0,0,-1,0,-1,0\) | \(1,0,2,0,1,0\) |
| a6 | \(-1,0,-1,0,0,0\) | \(1,0,1,1,0,0\) |
| b6 | \(0,0,-1,-1,0,0\) | \(0,0,1,1,0,1\) |
| a12 | \(0,0,-1,-1,-1,0,0,0,0,0,1,0\) | \(0,0,1,1,1,0,1,0,1,0,0,0\) |
| b12 | \(0,-1,-1,-1,-1,1,-1,0,-1,-1,0,0\) | \(0,1,1,1,1,0,1,0,1,1,1,1\) |

| Case | Equality | One matching | Optimal union |
| --- | --- | --- | --- |
| B6 | bc abc bc a ac ab | cbbaca | bc ab bc a ac a |
| a6 | abc ab abc c abc abc | bbbcab | abc ab abc c ac bc |
| b6 | ab abc abc abc abc c | bcaabc | ab abc abc ac bc c |
| a12 | ab ab abc ac abc abc bc ac bc ac b abc | bbbacbcaccbc | ab ab ab ac c ab bc a bc c b ac |
| b12 | ab abc abc abc ac b ac ab ac abc bc bc | aaaaabcbabcc | ab ab ab a ac b c ab ac bc bc c |

For a direct check of the last column, match each row to its column \(j\) in the displayed matching.
For every other equality edge from \(i\) to that row put an arrow \(i\to j\).
From each vertex start a list with itself and append all outgoing neighbors of each listed vertex once if absent.
Keep the edge precisely when the list from \(j\) contains \(i\).
This gives the indicated unions since the matching attains the dual bound and the arrows that can be exchanged are precisely those on directed cycles.

The [orbit construction in C1501](Yin_C_A1501_v1.md#characters-and-permutation-orbits) and [C1496](Yin_C_A1496_v1.md#inducing-the-matrix-and-selecting-edges) realize the unions by levels.
Thus kernel dimension upstairs times the degree is bounded above by the kernel dimension on the union, and the same comparison holds from below for ordinary logarithms in the scalar case.
Use [C1499 (4)–(5)](Yin_C_A1499_v1.md#induction-and-homogeneous-binomials), which needs no normality of the sheet stabilizer.
In computations on the union we suppress the representatives at the two ends of each entry.
Indeed one can extend the induced matrix back to \(\Gamma\), preserving its spectral traces by coset restriction, then cancel those representatives by unitary row and column factors.
In the block and ring arguments left normalize by \(A^{-1}\), writing the terms as \(I,X,Y\).
In the scalar case \(A=\alpha,\ X=(\beta/\alpha)x,\ Y=(\gamma/\alpha)y\).

### Cycle comparisons

The B6 and twelve-sheet unions consist of single edges and cycles.
Traverse each cycle from column to row by the alternative matching and back by the displayed matching, multiplying on the left.
A cycle of length \(k\) in columns leaves the pivot \(I-(-1)^k R\) with \(R\) the resulting product, by [cycle elimination](Yin_C_A1499_v1.md#return-products).
In each twelve-sheet case there is a three-column cycle on \(0,1,2\) with return \(X^{\pm3}\), of infinite order degree.
It contributes no kernel.
The other cycles are as follows.

| Case | Columns in order | \(R\) |
| --- | --- | --- |
| B6 | \(0,4,2,1\) | \(Y^{-1}X^{-1}Y X^{-1}Y^{-1}X\) |
| a12 | \(3,5,11,8,6\) | \(X Y^{-1} X Y^{-2} X^{-1} Y\) |
| b12 | \(4,8,9,7,10\) | \(X Y^{-1} X^{-1} Y X^{-1} Y^2\) |

Put \(D=I-R\) in B6 and \(D=I+R\) in the other cases.
Writing \(F=I+X+Y\), we have
\[
                    d\,\nu(F)\le \nu(D),\qquad d=6,12,12             \tag{3}
\]
in the indicated order.

### A complementary comparison

Write \(\operatorname{rk}(D)=n-\nu(D)\).
In B6 set \(a=-X,\ b=-Y^{-1}\), so \(P=-bF=I-b+ba\).
Then
\[
      P(I-ba)=(I+b^2a)(I-b)+ b^2ab-(ba)^2 .                         \tag{4}
\]
The correction \(b(bab-aba)\) has rank \(\operatorname{rk}(D)\), since \(R=b a^{-1}b^{-1}a^{-1}ba\) is conjugate to \(bab(aba)^{-1}\).
The degrees of \(b,ba,b^2a\) are nonidentity.
For the last one, \(x=y^2\) would make the two listed permutations commute, which they do not.
All three binomials in (4) are therefore affiliated units by [C1499 (6)](Yin_C_A1499_v1.md#induction-and-homogeneous-binomials).
The rank inequality for a sum gives \(\nu(F)\le\operatorname{rk}(D)\).

In a6 use the row equations on the selected graph with column variables \(f_i\).
Eliminating in rows \(5,0,2,3,4\) gives
\[
  f_3=0,\quad f_0=-X f_2,\quad f_1=-X^{-1}(I-YX)f_2,\quad
  f_5=-X^{-1}Y f_2,\quad f_4=Y X^{-1}Y f_2 .
\]
The last row, numbered 1, has coefficient \(-X^{-1}M_a\) on \(f_2\).
In b6 eliminate rows \(4,2,0,3,5\) to obtain
\[
  f_5=0,\quad f_2=-X f_1,\quad f_0=(X^2-Y)f_1,\quad
  f_3=YX f_1,\quad f_4=-X^{-1}Y^2 X f_1 .
\]
Row 1 has coefficient \(M_b\) on \(f_1\).
The expressions are
\[
\begin{aligned}
           M_a&= I+X^3-(YX+X Y^2 X^{-1}Y),\\
           M_b&= I+X^3-(XY+Y X^{-1}Y^2 X).
\end{aligned}
\]
The identities
\[
        Y D Y^{-1} X Y^2= X Y^2 +Y X Y^{-1} X,\qquad
        X Y X^{-1}D= X Y X^{-1}+Y X^{-1}Y^2
\]
use \(D\) of a12 and b12 respectively.
Right multiply the first by \(X^{-1}Y\) and the second by \(X\).
Thus the subtractions have rank \(\operatorname{rk}(D)\).
Since \(I+X^3\) is an affiliated unit, the six-sheet test gives \(6\nu(F)\le\operatorname{rk}(D)\).
Adding the appropriate complementary comparison to (3) proves (2).

### Scalar logarithms

First suppose \(D\ne0\) in the scalar case.
For a nonidentity degree, a cycle contributes the logarithm of the larger of the two matching product moduli.
For identity degree it contributes the logarithm of the modulus of their signed sum, nonzero here, by [C1496 (2)](Yin_C_A1496_v1.md#statement).
Use the original scalar coefficients before normalization.
The comparison proves finiteness.
In the algebraic integer case, vanishing or nonvanishing is preserved by embeddings.
On each cycle with nonidentity degree choose one fixed matching for all embeddings for a lower bound.
Each contribution, including those from isolated edges, now bounds from below the logarithm of the modulus of the image of a fixed nonzero algebraic integer.
Summing gives a nonnegative result by the nonzero integer norm.

If \(D=0\) in B6, the two scalar multipliers in \(a,b\) coincide by \(bab=aba\).
Write \(s\) for their common modulus.
By (4) and multiplicativity,
\[
                 \ell(T)=\log|\alpha|-\log s+
                   \log^+(s^3)+\log^+s-\log^+(s^2)
                         =\log|\alpha|+|\log s|.
\]
Here \(\log^+u=\max(0,\log u)\).
A binomial \(1-zg\) for \(g\) of infinite order contributes \(\log^+|z|\) by the uniform spectral measure on the circle, also given by the two-edge case of C1496.

If \(D=0\) in a12 or b12, the last six-sheet expression \(M_a\) or \(M_b\) equals \(I+X^3\).
In a6 the first five pivots are \(Y,I,X,X,I\), followed by \(-X^{-1}(I+X^3)\).
In b6 they are \(Y,I,I,I,X\), followed by \(I+X^3\).
Restoring \(\alpha\) on all six columns gives
\[
          6\ell(T)\ \ge\
             4\log|\alpha|+\log|\beta|+\log|\gamma|
                          +3\log^+|\beta/\alpha|.
\]
These two exact cancellation cases give finiteness and (1) by the same norm argument.
Finiteness implies injectivity.
For Gaussian integers the two embeddings of \(\mathbb Q(i)\) give equal logarithms by complex conjugation on the regular basis.

### Finite supports

In a crossed product over a division ring, a binomial in two homogeneous units of different degrees is injective on finite supports on both sides.
Indeed a nonzero solution would have finite nonempty support invariant under translation by an element of infinite order.
If \(D\ne0\), it has this property or is a unit of degree one.
Thus all selected cycle systems in (3) have trivial finite-support kernels on both sides by the same elimination.

If \(D=0\) in a12 or b12, use the six-sheet elimination instead.
If \(D=0\) in B6, (4) excludes a left annihilator of \(P\).
For a right annihilator use
\[
                 (ba-I)P=(I-b)(-bab-I),
\]
by \(bab=aba\), as in [C1499](Yin_C_A1499_v1.md#identity-return).
The degree of \(bab\) is nonidentity since its triviality would again force \(x=y^2\).

For clarity, the selected systems act on columns supported on the indicated sheets of \(Q\).
One may allow arbitrary finite supports in each coordinate when excluding solutions by elimination.
A nonzero right annihilator of the original sum would restrict at the highest occupied column level to a nonzero solution of this selected system, since all other edges or lower columns reach lower levels.
For a left annihilator index its coefficients by the inverses of their degrees and use the lowest occupied row level.
An edge from site \(g\) to \(t g\) corresponds to multiplying the coefficient of degree \((t g)^{-1}\) on the right by the term of degree \(t\), reaching degree \(g^{-1}\).
Only equal-level edges can contribute at that lowest level.
This gives a nonzero row solution, also excluded by the eliminations, completing the proof.

## Current assessment

[Selected decision](#decision-reviewed-complementary-covers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:48 |
| status | open |
| reason | The listed matchings, identities and logarithmic consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity, algebraic norm bound, two-sided finite-support conclusion and partial kernel bounds on B6 and both B10 lines. |
| argument | [Argument](#argument) | Two cover sizes, cycle returns, complementary rank comparisons, exact cancellations and the two level arguments. |
| dependency | [C1728](Yin_C_A1728_v1.md#decision-initial) | Input data of the three named rows only, taken as hypotheses. |
| dependency | [C1501](Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Orbit characters and their relation to matching scores. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Optimal unions and scalar cycle logarithms. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Induction, cycle elimination and homogeneous binomials. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity and unit shears for the scalar eliminations. |

### Decision reviewed-complementary-covers

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:52 |
| status | proved |
| reason | I accept the proof with the local sign correction in (4) checked in R1689. The corrected factor \(I+b^2a\) gives the expansion \(I-b+b^2a-(ba)^2\) after the correction term. Its degree, invertibility and logarithm justify all three uses. The two cover sizes in B10 test complementary ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity, algebraic norm bound, two-sided finite-support conclusion and partial kernel bounds on B6 and both B10 lines. |
| argument | [Argument](#argument) | Two cover sizes, cycle returns, complementary rank comparisons, exact cancellations and the two level arguments. |
| dependency | [C1728](Yin_C_A1728_v1.md#decision-reviewed-solid-motions) | Input data of the three named rows only, taken as hypotheses. |
| dependency | [C1501](Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Orbit characters and their relation to matching scores. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Optimal unions and scalar cycle logarithms. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Induction, cycle elimination and homogeneous binomials. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity and unit shears for the scalar eliminations. |
| review | [R1689](../audits/reviews/Yin_R_A1689_v1.md#finding) | Independent check of all five optimal unions, returns, both rank estimates, finite supports and the norm bound, explicitly including the corrected expansion and all its uses. |

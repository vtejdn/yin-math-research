---
author: Yin
---

# How many exponent patterns can give a short relation at an algebraic unit?

Fix a number of terms.
For any algebraic unit other than a root of unity we count exponent lists admitting an integer relation of bounded coefficient size with no proper vanishing subsum.
The count up to translation is polynomial in the logarithm of the coefficient bound, with sharp degree and constants independent of the unit.
The point is to remove dependence even on the degree of the number and on how close its height is to zero.

I obtained the bound on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) to control higher moments of orbit sums.
It uses the discriminant argument of [C1826](Yin_C_A1826_v1.md#a-first-moment-of-conjugates) with variable radii.
For the equidistribution principle compare [Bilu, Theorem 1.1](../audits/literature/Bil97/readme.md).
The first gap estimate is the algebraic unit case of the height argument in [Lenstra, Proposition 2.3, pp. 270–271](../audits/literature/Len99/readme.md).
The proof is included to specify which height enters before any degree bound.

## Statement

Let \(\lambda\) be an algebraic unit which is not a root of unity.
For \(s\ge2,\ R\ge1\) consider the strictly increasing integer lists
\[
  0=t_1<t_2<\cdots<t_s,\qquad
                  \sum_{i=1}^s c_i\lambda^{t_i}=0,\qquad
                c_i\in\mathbb Z,\quad 0<|c_i|\le R,
\]
where the displayed relation must have no nonempty proper vanishing subsum.
Count a list once regardless of how many such choices of coefficients exist.
The number of lists is at most
\[
                            C_s(\log(2R))^{s-1}.                     \tag{1}
\]
For \(s=2\) it is zero.
For each \(s\ge3\) the exponent is sharp already for the fixed larger real root of \(X^2-3X+1\).

## Argument

### A lower height bound from sparsity alone

For an algebraic unit \(\xi\) write \(h(\xi)=d^{-1}\sum_{i=1}^d\log^+|z_i|\), where \(z_i\) run over its conjugates.
Since the product of their moduli is one, \(2h(\xi)\) is the mean absolute logarithmic modulus.
Averaging a function over the powers \(z_i^j\) gives the average over the distinct conjugates of \(\xi^j\) by equal embedding multiplicities, as in C1826.
In particular \(h(\xi^j)=|j|h(\xi)\) for any integer \(j\).

As \(h(\xi)\to0\) among units which are not roots of unity, we have
\[
                       d^{-1}\sum_i z_i/|z_i|\longrightarrow0.       \tag{2}
\]
Indeed \(d\) must tend to infinity.
At bounded degree and bounded height all conjugates are bounded, so the possible minimal polynomials form a finite set.
A nonzero algebraic integer with all conjugates on the circle is a root of unity by the same finiteness applied to its powers, which also proves positivity of height here.

Set \(w_i=z_i/\max(1,|z_i|)^2\).
Then
\[
        |z_i-z_j|\le \max(1,|z_i|)\max(1,|z_j|)
                                      |1-w_i\overline{w_j}| .
\]
For opposite sides of the unit circle this is equality, and on the same side it follows from \(|w_i-w_j|\le |1-w_i\overline{w_j}|\) in the closed disk, reflecting both points if needed.
Sum logarithms on ordered pairs \(i\ne j\).
On the left the sum is nonnegative by the nonzero integral discriminant.
On the right use \(|1-u|\le a^{-1/2}|1-au|\) for \(|u|\le1,\ 0<a<1\), then the same power series and diagonal subtraction as in [C1826 (2)](Yin_C_A1826_v1.md#a-first-moment-of-conjugates).
This gives
\[
 a\left|d^{-1}\sum_i w_i\right|^2
       \le 2h(\xi)-\tfrac12\log a-d^{-1}\log(1-a).
\]
The mean distance of \(w_i\) from \(z_i/|z_i|\) is at most \(2h(\xi)\), by \(1-e^{-u}\le u\) for \(u\ge0\).
Letting the height tend to zero and then \(a\uparrow1\) proves (2).

It follows that for each integer \(b\ge2\) there is a constant \(\delta_b>0\) such that no nonzero polynomial in \(\mathbb Q[X]\) with at most \(b\) terms and degree \(D\) satisfying
\[
                              D h(\lambda)<\delta_b                 \tag{3}
\]
vanishes at \(\lambda\).
Otherwise take a sequence of relations on distinct exponents \(j_i\in[0,D]\) with \(D h(\lambda)\to0\) and coefficients of Euclidean norm one.
Let \(z\) be a uniform conjugate of \(\lambda\), and \(\omega=z/|z|\).
For distinct indices the averages of \(\omega^{j_i-j_l}\) tend uniformly to zero by (2) for the corresponding powers, which are still units other than roots of unity and have height at most \(Dh(\lambda)\).
The mean squared modulus of the same polynomial evaluated at \(\omega\) therefore tends to one.
But \(D|\log|z||\to0\) in probability since its mean is \(2Dh(\lambda)\).
The polynomial vanishes at \(z\), so its value at \(\omega\) tends to zero in probability by comparing each term and using the bounded coefficient sum.
On the circle its modulus is at most \(\sqrt b\), contradicting the second moment.
This proves (3).

### Cutting at a gap

For a list in the statement split the sum at \(t_i,t_{i+1}\) into
\(F(\lambda)+\lambda^{t_{i+1}}G(\lambda)=0\), with \(\deg F=t_i\).
Here \(G(\lambda)\) is a nonzero algebraic integer by the condition on subsums.
At each conjugate \(z\) of \(\lambda\),
\[
          |G(z)|\le sR\max(1,|z|)^{-(t_{i+1}-t_i)}
\]
by using \(G\) inside the unit circle and \(F\) outside.
The product of the left sides is at least one by the integral norm.
Hence
\[
           (t_{i+1}-t_i) h(\lambda)\le\log(sR),\qquad
           t_s h(\lambda)\le (s-1)\log(sR).                          \tag{4}
\]

### Recovering all offsets inside the intervals

Set \(\delta=\delta_{s!}\) from (3) and
\[
           M=1+\left\lfloor \frac{\delta}{2s h(\lambda)}\right\rfloor,
       \qquad t_i=M k_i+u_i,\qquad 0\le u_i<M .
\]
By (4) there are at most \(C_s(\log(2R))^{s-1}\) choices of the \(k_i\), since \(k_1=0\) and \(M h(\lambda)\ge\delta/(2s)\).
Fix one choice admitting a relation.
All rows
\[
          L(X)=(c_i X^{u_i})_{i=1}^s
\]
from these relations, evaluated at \(\lambda\), annihilate the same nonzero column \(y=(\lambda^{M k_i})_i\).

Choose rows with evaluations forming a basis of the row span over \(\mathbb Q(\lambda)\), of dimension \(a\le s-1\).
Let their polynomial matrix be \(D(X)\).
Fix \(a\) pivot columns forming a minor with determinant \(d(X)\) nonzero at \(\lambda\).
Appending any one of the rows \(L(X)\) gives vanishing minors of size \(a+1\) at \(\lambda\).
Each minor has at most \(s!\) terms and degree at most \(s(M-1)\), so (3) makes all of them polynomial identities.
Consequently the selected rows span all the rows already over \(\mathbb Q(X)\).

Form a polynomial matrix \(E(X)\) of null columns of \(D(X)\) by putting \(d(X) I_{s-a}\) in the nonpivot rows and solving on the pivot rows by Cramer's rule.
Each entry has at most \(s!\) monomials, and \(E(\lambda)\) spans the column kernel of \(D(\lambda)\), so it spans \(y\).
For every row under consideration, \(L(X) E(X)=0\) identically.

For such a row join indices \(i\ne j\) when the supports of \(X^{u_i}E_{i,l}(X)\) and \(X^{u_j}E_{j,l}(X)\) meet for some column \(l\).
In each column all cancellations take place within components of this graph.
Thus restriction of \(L\) to any one component, zeroing the other entries, still annihilates \(E(X)\).
Specializing and testing on \(y\) would give a vanishing subsum, so the graph is connected.
On every edge \(u_i-u_j\) belongs to the difference set of the exponents in the fixed \(E(X)\), of bounded cardinality depending only on \(s\).
Since \(u_1=0\) and each index is reached in at most \(s-1\) edges, there are only \(O_s(1)\) lists of offsets.
This proves (1).

### Sharpness

A nonzero power of an algebraic unit which is rational must be a rational unit in the algebraic integers, hence a sign.
This rules out two terms.
For \(s\ge3\) take the stated quadratic unit and an arbitrary list starting with zero and ending at most at \(n\).
The coordinates of each power in the basis \(1,\lambda\) are integers bounded by \(4^n\) in absolute value, by multiplication using \(\lambda^2=3\lambda-1\).
Every pair of columns is independent by the two-term observation.

The nullspace of this two-row integer matrix has a rational basis of \(s-2\) integer vectors of maximum norm at most \(2\cdot 16^n\).
Use the signed two by two minors on the first two columns and each additional column in turn.
Each nonempty proper subset gives a proper linear subspace of the nullspace by imposing a vanishing subsum there.
Indeed choose a triple meeting both parts, and take its nonzero dependence, which cannot vanish separately on the two parts by pair independence.
On the grid \(\{1,\ldots,2^s\}^{s-2}\) of basis multipliers each such condition removes at most a fraction \(2^{-s}\) by solving one nontrivial equation for a coordinate.
There are fewer than \(2^s\) conditions.
Thus a relation with no vanishing proper subsum exists, with all coefficients nonzero and of modulus at most \(2^{s+1}s\,16^n\).
Taking \(n\) a sufficiently small fixed multiple of \(\log R\) rounded down for large \(R\) allows every one of \(\binom n{s-1}\) lists.

## Current assessment

[Selected decision](#decision-reviewed-exponent-patterns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:50 |
| status | open |
| reason | The degree-independent estimates, recovery of the offsets and sharpness await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform exponent pattern count for algebraic units, with the exact worst power of the logarithm. |
| argument | [Argument](#argument) | Discriminants at varying radii, height gaps, polynomial null columns and the quadratic example. |
| dependency | [C1826](Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | First-moment proof by the power series and equal embedding multiplicities. |
| support | [Bil97](../audits/literature/Bil97/readme.md#yin) | Comparison for small-height equidistribution. |
| support | [Len99](../audits/literature/Len99/readme.md#yin) | Gap argument for algebraic units, given directly here. |

### Decision reviewed-exponent-patterns

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:53 |
| status | proved |
| reason | I accept the proof. The first-moment bound controls local dependence by height. Within each set of exponent intervals a common polynomial kernel and connectivity force a bounded number of offsets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform exponent pattern count for algebraic units, with the exact worst power of the logarithm. |
| argument | [Argument](#argument) | Discriminants at varying radii, height gaps, polynomial null columns and the quadratic example. |
| dependency | [C1826](Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | First-moment proof by the power series and equal embedding multiplicities. |
| support | [Bil97](../audits/literature/Bil97/readme.md#yin) | Comparison for small-height equidistribution. |
| support | [Len99](../audits/literature/Len99/readme.md#yin) | Gap argument for algebraic units, given directly here. |
| review | [R1790](../audits/reviews/Yin_R_A1790_v1.md#finding) | Degree and coefficient uniformity, first-moment proof, gap and sharpness, including the comparison sources. |

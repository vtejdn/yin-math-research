---
author: Yin
---

# A scalar entry of a sparse inverse tests universal deletion and integer rank

Use just the **first** group of the fixed pair in [C2101](Yin_C_A2101_v1.md#the-factors).
It is a two-generator torsion-free group on which the local test in A0003 can already be deleted.
Consider one diagonal entry of the bounded inverse of \(I+tN\) on this group, for positive integers \(t\).
Each row and column of \(N\) has at most two nonzero entries, each a signed identity or a signed generator or inverse generator.
We ask how much of the spectrum of the entry fits between \(a\) and \(ta\) for the best choice of \(a>0\).

Either this fraction tends to one for every test, or its upper limit can be arbitrarily small.
The first case is equivalent to complex strong Atiyah on **all** torsion-free groups.
In the second case the limiting differences of logarithmic determinant slopes of these pencils and their principal deletions are dense in the nonnegative axis.
In the first case these differences are integers.

I obtained the proof for Yin on 27 December 2026 UTC on [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For other tests on logarithmic singular laws see [C1961](Yin_C_A1961_v1.md#statement) for intervals and [C1192](Yin_C_A1192_v1.md#statement) for integral costs.
Here no uniform bound on any logarithmic moment is assumed.

## Statement

Take the fixed group \(P\) of [C2101 (1)](Yin_C_A2101_v1.md#the-factors), **without** its second factor.
Fix a generating pair \(a,b\).
This group has no nontrivial finite-dimensional linear representation over any field, has word problem of degree \(0'\) and has regular division closure \(D_P=R_P\) for complex coefficients.
Use left convolution, regular trace \(\tau\), and its unnormalized sum \(\mathrm t\) on matrix diagonals.
For a boundedly invertible matrix \(D\) put \(\mathcal P(D)=\mathrm t\log |D|\).

Use any finite square \(N\) with zero diagonal and at most two nonzero entries per row and per column, each in
\[
                        \{\pm1,\pm a,\pm b,\pm a^{-1},\pm b^{-1}\}.
\]
Write \(M(t)=I+tN\), delete its first row and first column to give \(M_0(t)\), and put \(h(t)=(M(t)^{-1})_{11}\).
Use logarithm zero for the determinant of an empty matrix.
Take the tests satisfying for every real \(t\ge0\)
\[
 \begin{split}
      &M(t)\text{ boundedly invertible},\qquad
                        \|M(t)^{-1}\|\le C(1+t)^m,\\
      & c(1+t)^{-m}\le h(t)\le 1
 \end{split}                                                         \tag{1}
\]
in operator order for the last line, for some \(C,c>0\) and integer \(m\ge1\) depending on the test.
In particular \(h(t)\) is positive.
Then \(M_0(t)\) is boundedly invertible and
\[
      d(t)=\frac{\mathcal P(M(t))-\mathcal P(M_0(t))}{\log t}
            =\tau\left(\frac{-\log h(t)}{\log t}\right)\quad(t>1).
                                                                    \tag{2}
\]
Write
\[
              m_N(t)=\sup_{x>0}\tau\mathbf1_{[x,tx]}(h(t)).
\]
All conclusions about limits hold both for real \(t\to\infty\) and for \(t\) restricted to positive integers.

* If the answer to A0001 is affirmative, \(m_N(t)\to1\) in each test.
  The law of \(-\log h(t)/\log t\) converges to a point mass at a nonnegative integer, and \(d(t)\) tends to that integer.
* Otherwise, for every \(\epsilon>0\) there is one test with \(\limsup m_N(t)<\epsilon\).
  The set of finite limits of \(d(t)\) over tests for which that limit exists is dense in \([0,\infty)\).

In particular either of the following suffices for an affirmative answer to A0001, and is also necessary.

1. Some fixed positive proportion can be retained in the indicated intervals along a sequence tending to infinity for each test, allowing the sequences and centers to depend on the test.
2. The set of finite limiting slopes in (2) misses some nonempty open subinterval of the positive axis.

By [C2090 (1)](Yin_C_A2090_v1.md#statement) these are also equivalent to complete deletion on every finitely generated torsion-free group.
They leave the truth value open.
The matrices in (1) at positive integers have integral coefficients, but the parameter and the matrix sizes across the tests are unbounded.
The conclusions concern differences of logarithms and do not give a negative determinant example.

## Argument

### Determinants of the two matrices

Since \(h(t)\) is boundedly invertible, eliminate the upper left entry of \(M(t)^{-1}\).
The resulting complementary Schur block is boundedly invertible and its inverse is \(M_0(t)\).
Thus \(M_0(t)\) is boundedly invertible, and eliminating it in \(M(t)\) gives the scalar Schur complement \(h(t)^{-1}\).
These triangular eliminations preserve \(\mathcal P\).
Indeed along a smooth path \(D(s)\) of boundedly invertible matrices we have
\[
       \frac{d}{ds}\mathcal P(D(s))
                         =\Re\mathrm t(D(s)^{-1}D'(s))
\]
by the [trace logarithm differentiation in C2144](Yin_C_A2144_v1.md#the-logarithm-left-after-the-change-of-rows) applied to \(D^*D\) and divided by two.
For a triangular operation insert the off-diagonal block times \(s\) on the relevant side of \(D\).
The right side vanishes by cyclicity and the zero diagonal of the increment.
This proves (2).

### Division gives one scale

Under the universal positive answer \(D_P\) is a division ring by [the rank argument of C2090](Yin_C_A2090_v1.md#the-two-universal-implications).
For the scalar to matrix rank argument used there see [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
Use the central variable \(t\).
Eliminating \(I+tN\) formally at zero works with successive pivots of constant term one and gives \(h(t)\) of constant term one.

Every nonzero rational expression obtained this way is a right quotient of two nonzero polynomials over \(D_P\).
For clarity, work inside formal Laurent series, a division ring by leading terms and geometric inversion.
Two nonzero polynomials of degrees \(l_1,l_2\) have a common nonzero right multiple by taking right polynomial multipliers of degrees at most \(l_2,l_1\) respectively.
The equation has one more coefficient unknown than equations over the division ring, and neither multiplier alone can vanish.
Thus right quotients are closed under sums by a common denominator and under products by moving an inverse past a numerator using the same multiple.
Inverses of nonzero quotients exchange numerator and denominator.

All these calculations specialize for sufficiently large real \(t\).
A nonzero polynomial has only finitely many central real roots by the scalar Vandermonde matrix, and only finitely many inversions and identities were used.
At those large arguments the formal elimination gives the actual inverse entry in the affiliated algebra, since \(M(t)\) is boundedly invertible.
Consequently for some integer \(l\), \(t^l h(t)\) tends in measure to an affiliated unit given by a quotient of leading coefficients.
Indeed the polynomials divided by their top powers converge in measure by [continuity of affiliated arithmetic](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
Inversion at a unit is continuous in measure.
To see this, reduce by multiplication to \(1+E\) with \(E\to0\) in measure.
On a subspace of codimension tending to zero in trace, \(\|E\|\) as a restriction tends to zero.
Its image under \(1+E\) has the same dimension, and on this image the inverse differs from the identity by a norm tending to zero.

Both \(t^l h(t)\) and its inverse thus have tight singular laws as \(t\to\infty\).
In particular \(l\ge0\) by the upper bound in (1).
An interval \([c' t^{-l},C' t^{-l}]\) with fixed positive constants retains all but any prescribed small mass for sufficiently large \(t\).
This proves the assertion on \(m_N\) and the limiting point mass.
The uniform bound on \(-\log h(t)/\log t\) for \(t\ge2\) from (1) gives convergence of its mean.

### Two outcomes from one lamp

Now suppose the universal assertion fails.
Use [the fixed construction in C2101](Yin_C_A2101_v1.md#fixing-both-factors-before-knowing-a-nonintegral-rank).
Then some successful index provides a group with an integral matrix \(A\) of nullity strictly between zero and one.
The displayed wreath product in that construction embeds in \(P\).
It gives arbitrarily many commuting copies of this group in the direct sum of its lamps, and the trace there is the product trace by the identity coefficient.
All operations and spectral laws are unchanged under the larger group inclusion, by the right coset decomposition.
For any finite set of original labels the copies at sites \(1,\ldots,r\) have word lengths \(O(r+1)\) in the two generators of \(P\), since they are conjugates by successive powers of one fixed shift.

Put \(E=\pi_{\ker A}\).
Choose a coordinate column \(e\) with \(E e\ne0\), where \(e\) inserts one group coordinate.
For \(T>0\) put
\[
  Y(T)=e^*(I+T^2 A^*A)^{-1}e,\qquad
  P_1(T)=T Y(T)(1+T Y(T))^{-1},\qquad
  P_0(T)=(1+T Y(T))^{-1}.
\]
The support of \(Y_\infty=e^* E e\) has trace
\[
                \theta=\operatorname{rk}(E e)\in(0,1)
\]
since the image of \(E e\) lies in the kernel of \(A\).
For any \(\epsilon>0\) there is a constant \(C_\epsilon\) such that, for all large \(T\), the two disjoint events in the scalar law of \(Y(T)\) have the following probability bounds
\[
 \begin{array}{ll}
     P_1(T)\ge 1-C_\epsilon/T &\text{with probability at least }\theta-\epsilon,\\
     P_0(T)\ge 1-C_\epsilon/T &\text{with probability at least }1-\theta-\epsilon
 \end{array}                                                         \tag{3}
\]
respectively.

Indeed \(Y(T)\ge Y_\infty\), giving the first estimate by restricting to a spectral subspace of \(Y_\infty\) bounded away from zero and of trace at least \(\theta-\epsilon\).
On \(q=\pi_{\ker Y_\infty}\) one has \(E e q=0\).
Choose \(\gamma>0\) with \(\mathrm t\mathbf1_{(0,\gamma]}(A^*A)<\epsilon\).
Inside \(q\) discard the right support of \(\mathbf1_{(0,\gamma]}(A^*A)e q\), costing less than \(\epsilon\).
The remaining subspace has \(Y(T)\) bounded above in quadratic form by \(1/(\gamma T^2)\).
These subspace bounds give the corresponding spectral mass bounds by zero intersection with the opposite strict spectral subspaces.
They imply (3).
The two positive contractions \(P_0,P_1\) sum to one, so each event also puts the other value at most \(C_\epsilon/T\).

### Prescribing finitely many exponents

Take \(r\) different lamps.
For each binary string \(\omega\in\{0,1\}^r\) choose an integer \(0\le k_\omega\le K\) and fix an integer \(m_0>K\).
Using subscripts \(i\) after a comma for the copy, set
\[
          H(T)=\sum_\omega (1+T)^{-k_\omega}
                        \prod_{i=1}^r P_{\omega_i,i}(T)^{m_0}.        \tag{4}
\]
The factors are functions of commuting independent selfadjoint operators.
For every \(T\ge0\), with the same formulas at zero,
\[
              2^{(1-m_0)r}(1+T)^{-K}\le H(T)\le1,\qquad H(0)=1
\]
since \(2^{1-m_0}\le p^{m_0}+(1-p)^{m_0}\le1\) on \([0,1]\).

Under the trace the law of \(-\log H(T)/\log T\) converges as \(T\to\infty\) to
\[
             \sum_\omega w_\omega\delta_{k_\omega},\qquad
           w_\omega=\theta^{\sum_i\omega_i}(1-\theta)^{r-\sum_i\omega_i}.
                                                                    \tag{5}
\]
Indeed on the joint event in (3) for a string, the matching product tends uniformly to one.
Every other summand is \(O_\epsilon(T^{-m_0})\), negligible relative to \((1+T)^{-k_\omega}\).
For fixed \(r\) the events are disjoint, and their probabilities approximate \(w_\omega\) with errors tending to zero as \(\epsilon\downarrow0\), by independence and (3).
This proves weak convergence, and the lower bound on \(H\) gives convergence of the means as well.

### An integral linear system

We realize (4) by one diagonal entry with no group-ring inverses in the coefficients.
Each factor \(P_0,P_1,(1+T)^{-1}\) has a system
\[
             (I+T D)x=b' z,\qquad y=c' z+T a' x                    \tag{6}
\]
with integral group-ring \(D\), integer column and row \(b',a'\) and \(c'\in\{0,1\}\).
The transfer from \(z\) to \(y\) is left multiplication by the factor.
For \(P_1\) stack \(e\) over a zero column to obtain \(f\) and take
\[
                  D=\begin{pmatrix}0&-A^*\\A&0\end{pmatrix}+ff^*,
                   \qquad b'=f,\quad a'=f^*,\quad c'=0 .
\]
The real part of \(D\) is positive semidefinite, so \(I+T D\) and its adjoint are bounded below by one in norm for \(T\ge0\), giving a bounded inverse of norm at most one.
Without \(ff^*\) the compression of the inverse at \(f\) is \(Y(T)\) by block elimination.
With this term, solving the equation gives \(f^*x=Y(T)(z-T f^*x)\), as needed.
For \(P_0\) negate \(a'\) and take \(c'=1\).
The last factor uses \(D=1,\ b'=1,\ a'=-1,\ c'=1\).

Write the factors of one product consecutively and use \(y_{i+1}\) for the input at position \(i\), fixing the last input to \(z\).
Substituting the output equations backwards expresses each intermediate output as a zero or one times \(z\) plus \(T\) times a sum of the later \(a'_j x_j\) with coefficients zero or one.
Thus the combined equations on the \(x_i\) have upper block triangular coefficient matrix \(I+T D'\), with the original diagonal blocks and off-diagonal coefficients zero or \(-b'_i a'_j\) in \(D'\).
The inverse exists and is polynomially bounded for \(T\ge0\) by triangular substitution, since each factor system has inverse norm at most one.
Take the direct sum over strings and add the outputs.
Since \(H(0)=1\) we get a system
\[
                (I+T D')x=b' z,\qquad y=z+T a' x
\]
reusing \(D',b',a'\) for the combined data.
When a product is empty its contribution is just \(z\).

Set \(w=x-b'y\).
The two equations are equivalent to
\[
       y-T a'(w+b'y)=z,\qquad
       w+T(D'+b'a')(w+b'y)=0 .
\]
This is a pencil \(I+T N'\) with first diagonal inverse entry \(H(T)\).
It is a constant invertible row and column transform of the original triangular system on \(y,x\), obtained by subtracting \(b'\) times the output equation from the input equation after changing variables.
Thus the inverse on all data is polynomially bounded in \(T\ge0\).

For fixed \(K,m_0\), the size here is \(O((1+r)2^r)\), since there is just one fixed-size system per factor occurrence.
All terms of \(N'\) can be written as signed words of length \(O(1+r)\), in total number at most \(\exp(O(1+r))\).
Indeed the original blocks have this word length by the lamp placement and a fixed number of terms.
Off-diagonal blocks are constant and the final transformations use just bounded integer entries of \(a',b'\) and sums of products of at most a fixed number of matrices of the stated size.
These bounds are independent of the assignment of the \(k_\omega\).

### Sparse realization by paths

Use vertices for the coordinates of the last system, with a term of \(N'_{ij}\) directed from \(i\) to \(j\) in the order of matrix multiplication.
There is an integer \(l\ge2\) for which a sparse \(I+tN\) as in the statement has Schur complement on these vertices exactly \(I+t^l N'\).
Indeed at each vertex use a binary tree directed outwards with one leaf for each outgoing term, and another directed inwards for incoming terms.
Use a common depth \(d\ge1\) with \(2^d\) at least the maximum of these counts, taking only paths to the leaves needed.
All vertices other than the roots are new and disjoint between trees.
Connect the two leaves for each term by a private directed path of length \(l-2d\), where \(l\) is any integer with \(l-2d\) at least one and at least the maximum word length.
Tree edges have label one.
On the private path spell that term with identity padding and an additional sign \((-1)^{l-1}\), using signed letters or signed identities.

The subgraph off the original vertices is acyclic.
Its part of \(I+tN\) has polynomial inverse by the finite geometric series.
Eliminating that part, each directed path between original vertices with only internal new vertices contributes \((-1)^{l-1}t^l\) times its label product.
These paths are exactly the intended terms, even for an original loop.
This proves the formula.
All vertices have at most two incoming and two outgoing edges, with no loops or parallel edges on the new presentation.
Keep the first original vertex as first coordinate.
Block inversion gives the polynomial norm bound and
\[
                                  h(t)=H(t^l).
\]
The lower scalar bound in (1) follows from that of (4), increasing the integer exponent if necessary.
When \(K,m_0\) are fixed we can choose the same \(l=l(r)\) for every assignment, tending to infinity with \(r\) and at most \(C_0(1+r)\), by the preceding bounds on terms and words.

### The two alternatives

Equations (4)–(5) now give one test with limiting law
\[
                     \sum_\omega w_\omega\delta_{l k_\omega}
\]
and limiting difference in (2) equal to \(l\sum_\omega w_\omega k_\omega\).
For the first assertion in the negative case take all \(k_\omega\) distinct, increasing \(K,m_0\) as necessary for each fixed \(r\).
The atoms are separated by at least two.
An interval \([x,tx]\) in the original positive variable becomes a closed interval of length one in the rescaled negative logarithm.
Use disjoint neighborhoods of the limiting atoms of radius \(1/4\).
Such an interval meets at most one neighborhood and the remaining mass tends to zero.
Thus
\[
               \limsup_{t\to\infty}m_N(t)\le
                      \max_\omega w_\omega
                            \le\max(\theta,1-\theta)^r ,
\]
which can be made arbitrarily small.

For density take just \(K=1,m_0=2\) and the common choices \(l(r)\) above.
Given any \(v\ge0\), for large \(r\) we have \(v/l(r)\in[0,1]\).
Order the strings arbitrarily and take a prefix whose total probability approximates \(v/l(r)\) within \(\max_\omega w_\omega\), by successive addition.
Set \(k_\omega=1\) on this prefix and zero elsewhere.
The slope differs from \(v\) by at most \(l(r)\max(\theta,1-\theta)^r\), tending to zero.
This proves both alternatives.

## Current assessment

[Selected decision](#decision-reviewed-sparse-slopes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:58 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse pencils on the fixed regular factor, the dichotomy for scalar interval concentration and for determinant slopes, the realization of finite lists of relative exponents, and both universal interpretations. |
| argument | [Argument](#argument) | Leading terms in the division ring case, compression at a matrix of nullity between zero and one, independent copies, positive scalar tests, the integral realization of linear size per product, binary trees and determinant quotients. |
| dependency | [C2101](Yin_C_A2101_v1.md#decision-reviewed-pair-at-one-degree) | The fixed two-generator first factor P, its properties, the lamp subgroup and a noninteger integral test on one lamp in case of failure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence with complete deletion. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Division closure and rank arithmetic on affiliated columns, including Gram inverses. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of products in measure on affiliated operators. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Trace logarithm differentiation for paths of bounded positive invertibles. |
| support | [C1961](Yin_C_A1961_v1.md#statement) | Interval comparisons motivating the scalar concentration test. |
| support | [C1192](Yin_C_A1192_v1.md#statement) | Comparison with integral costs of logarithmic dispersion. |

### Decision reviewed-sparse-slopes

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:03 |
| status | proved |
| reason | I accept the concentration and slope alternatives on the first factor alone. I made the integer convention for the repeated product exponent explicit as in the review. The criterion requires a common positive proportion over all test sizes and concerns the universal assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse pencils on the fixed regular factor, the dichotomy for scalar interval concentration and for determinant slopes, the realization of finite lists of relative exponents, and both universal interpretations. |
| argument | [Argument](#argument) | Leading terms in the division ring case, compression at a matrix of nullity between zero and one, independent copies, positive scalar tests, the integral realization of linear size per product, binary trees and determinant quotients. |
| dependency | [C2101](Yin_C_A2101_v1.md#decision-reviewed-pair-at-one-degree) | The fixed two-generator first factor P, its properties, the lamp subgroup and a noninteger integral test on one lamp in case of failure. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence with complete deletion. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Division closure and rank arithmetic on affiliated columns, including Gram inverses. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of products in measure on affiliated operators. |
| dependency | [C2144](Yin_C_A2144_v1.md#decision-reviewed-weighted-division) | Trace logarithm differentiation for paths of bounded positive invertibles. |
| support | [C1961](Yin_C_A1961_v1.md#statement) | Interval comparisons motivating the scalar concentration test. |
| support | [C1192](Yin_C_A1192_v1.md#statement) | Comparison with integral costs of logarithmic dispersion. |
| review | [R2116](../audits/reviews/Yin_R_A2116_v1.md#finding) | Independent review of both alternatives, the integral realization with a common length and the two limiting conventions. |

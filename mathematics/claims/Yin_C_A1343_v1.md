---
author: Yin
---

# A repeated pair of neighboring columns tests both determinant bounds

A fixed integral system at adjacent times suffices to test a determinant, even with a kernel.
One endpoint is a scalar multiple of the identity and the far endpoint is zero.
An integer \(h\) controls how much the next time can contribute at the current step.
If the negative logarithmic integral is finite, some power of two \(h\) forces the sum of the squared integer coefficient costs to be at least half the squared initial scalar, in the normalization below.
If the integral is infinite, every such \(h\) allows the relative cost to approach zero.
The choice of \(h\) is uniform on a family exactly when there is a uniform lower bound.

I developed this test on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It realizes [the mass calculation of C1342](Yin_C_A1342_v1.md#statement) over a group ring with two extra letters.
The kernel uses the extra output of [C1203](Yin_C_A1203_v1.md#statement).
For the mixing unitary compare [the two projections of C239](Yin_C_A0239_v1.md#the-finite-frame-in-the-free-product).
Here a single fixed rational unitary and all its powers give scalar freeness in the matrix amplification.

## Statement

### A finite coefficient test

Take a nonempty family of rectangular integral group ring matrices \(B\) of the same size \(k\)-by-\(n\), \(k,n\ge1\), on possibly different groups \(G\), with bounded absolute coefficient sums.
Use the regular trace and its sum \(\mathrm t\) on matrix diagonals.
Let \(\ell\ge n\) be a power of four, for instance the least one, and put \(C=B\oplus I_{\ell-n}\).
There is a fixed \(\ell\)-square matrix \(U\) of dyadic group ring entries on two free letters \(s,t\), unitary on
\(\widehat G=G*F(s,t)\), with the following property.

For a power of two \(h\ge2\), use all integers \(N\ge1,\ m\ge0\), and all integral matrices \(P_j,Q_j\) on \(\widehat G\), with \(P_j\) of size \(\ell\)-square and \(Q_j\) of size \((k+\ell-n)\)-by-\(\ell\), subject only to \(P_0=2^m I,\ P_N=0\).
Define
\[
        L_j=hP_j-U P_{j+1},\qquad 0\le j<N,
\]
and use \(\|\cdot\|_2^2\) for the sum of the squared absolute values of **all coefficients**, with group labels collected.
The test at \(h\) asks for
\[
          \sum_{j=0}^{N-1}
            \left(\|C L_j\|_2^2+\|L_j-C^* Q_j\|_2^2\right)
                                \ \ge\ \tfrac12 h^2 4^m .            \tag{1}
\]
All denominators from \(U\) can be removed by one fixed integer multiplier on both sides at the level of squared norms.

A common \(h\) passing all tests exists if and only if
\[
                         \inf_B\mathcal P_G(B)>-\infty ,            \tag{2}
\]
with zero singular values omitted.
If (2) fails, the infimum of the left side in (1) divided by \(h^2 4^m\) is zero for every \(h\), over the family and the finite trials.
For a singleton this is exactly the individual question.
For a fixed template this uses the same \(U\) and a single \(h\) for all evaluations.
In particular the test applies separately on the torsion-free class, which is preserved by the free product.

### Scales and mass

Set
\[
  A=C^*C+\pi_{\ker C},\qquad \tau=\mathrm t/\ell,\qquad
  K=\sup_B\tau\log^- A,\qquad M\ge\max(1,\sup_B\|A\|).
\]
Here \(M\) can be the maximum of one and the square of a common upper bound for the coefficient sums of \(C\).
For the finite tests we have
\[
 \begin{split}
      \log h\ge\ell M(1+\log M+K)&\quad\Longrightarrow\quad
                                      \text{all tests at }h\text{ pass},\\
      \text{all tests at }h\text{ pass}&\quad\Longrightarrow\quad
                     K\le2\log h+\log(4\ell)+2\log(24\ell M).
 \end{split}                                                       \tag{3}
\]
For each \(B,N\), the infimum in (1) after the division by \(h^2 4^m\) equals \(\mathrm t(H_N)\), where
\[
             H_N=\left(\sum_{j=0}^{N-1}h^{-2j}
                                 U^j A^{-1} U^{-j}\right)^{-1}.     \tag{4}
\]
Every \(H_N\) is a bounded injective matrix over the rational regular closure.
The largest zero mass of a limiting law of (4), for the normalized trace, \(N\to\infty\) and varying \(B\), is
\[
         \min\left(1,\
             \frac{\displaystyle\lim_{s\to\infty}
                    \sup_B\mathrm t\!\left[
                         \mathbf1_{(0,\infty)}(|B|)
                            \big(\log^-|B|-s\big)_+\right]}
                       {\ell\log h}\right),                         \tag{5}
\]
where the displayed integrand is defined as zero at zero.
This formula concerns limits of growing expressions.
It does not assert an atom for any one finite expression.

## Argument

### One free Haar unitary in a matrix algebra

Take \(2\ell\) different words \(s^j t s^{-j}\), \(1\le j\le2\ell\), separating them into two lists of length \(\ell\).
They form a free Haar family free from \(\mathcal N(G)\) by group normal form.
Put the two lists on the diagonals of \(D,E\), respectively.
Let \(F\) be the orthogonal matrix obtained by tensor powers of
\(\frac1{\sqrt2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\)
to order \(\ell\).
All its entries are \(\pm1/\sqrt\ell\), hence dyadic, including the scalar case with \(F=1\).
Use
\[
                            V=D F,\qquad U=V E V^* .
\]

For each matrix \(Z\) over \(\mathcal N(G)\) of normalized trace zero every diagonal entry of \(V^* Z V\) has group trace zero.
Indeed the off-diagonal entries of \(D^* Z D\) have trace zero by the distinct free letters and each diagonal entry retains the trace of the corresponding entry of \(Z\).
Thus the change by \(F\) gives the same zero average at every diagonal.

Now \(E\) is a Haar unitary in normalized trace.
It is free from \(V^* M_\ell(\mathcal N(G)) V\).
In a cyclic alternating product of nonzero powers of \(E\) and centered matrices from that algebra, expand the intervening entries into their scalar traces and centered parts.
Every nonzero scalar part changes the coordinate by the diagonal property.
Consequently successive powers of diagonal letters joined across scalar parts belong to distinct free generators, so each resulting run is a nonempty reduced word.
If no centered entries remain the trace vanishes by this reduction alone.
Otherwise the centered entries and these runs alternate cyclically, and the two families are free by the choice of the second list of letters.
This gives trace zero.
Arbitrary alternating centered products reduce to cyclic ones by joining two end factors from the same algebra and splitting off their scalar part, with centered single factors as the base case.
This is the [free frame calculation of C239](Yin_C_A0239_v1.md#the-finite-frame-in-the-free-product) with arbitrary centered matrices and powers.
Conjugating back proves the claimed scalar freeness for \(U\).
Thus (4) has precisely the free copies in [C1342](Yin_C_A1342_v1.md#family-and-weights) at \(a=2\log h\).

By the [relative inverse calculus](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions), \(\pi_{\ker C}\), \(A\), its inverse and the finite expressions (4) belong to the matrix ring over the rational regular closure.
We use its actual affiliated inverses since \(A\) is positive and injective.
The same is true of the sums in (4), which are bounded below by \(M^{-1}I\).
All these assertions use [the subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) into the free product.

### The finite minimum in Hilbert space

For fixed \(B,N\), divide \(P_j\) by \(2^m\) and \(Q_j\) by \(h2^m\).
The resulting infimum after division by \(h^2 4^m\) can be taken over matrices of Hilbert space columns, with each column input in \(\ell^2(\widehat G)^\ell\) and the auxiliary columns in the output space of \(C\).
Indeed the operations in (1) are bounded and real in the group basis.
Taking real parts for the real boundary data can only decrease the energy.
Finitely supported real columns are dense and simultaneous approximation by the indicated dyadic grids is possible with a common \(m\).

Write \(R_j\) for the normalized input matrices.
After minimizing over the auxiliary columns the squared distance to the closure of the range of \(C^*\) is the squared norm of the component in \(\ker C\).
Thus the cost is the sum, over all columns and all \(j\), of the quadratic form for \(A\) on
\[
                        Z_j=R_j-h^{-1}U R_{j+1}.
\]
The only restriction on the \(Z_j\) is
\[
                        \sum_{j=0}^{N-1}h^{-j} U^j Z_j=I,            \tag{6}
\]
by solving backward from \(R_N=0\).
The identity on the right denotes the list of the \(\ell\) identity columns supported at the group identity.

For \(\epsilon>0\) temporarily use \(A_\epsilon=A+\epsilon I\).
Let \(H_{N,\epsilon}\) use that matrix in (4).
For an arbitrary single boundary column \(\xi\), replacing the right side of (6), the minimum is
\(\langle H_{N,\epsilon}\xi,\xi\rangle\).
Indeed the minimizing columns are
\[
                  z_j=h^{-j} A_\epsilon^{-1} U^{-j}H_{N,\epsilon}\xi .
\]
They satisfy the constraint by multiplication, and their cross term with every homogeneous variation vanishes by that same constraint.
As \(\epsilon\downarrow0\) the infima decrease to the original infimum, by testing each fixed admissible list and then taking its infimum.
Also \(H_{N,\epsilon}\to H_N\) in trace square norm.
In fact \(A_\epsilon^{-1}\to A^{-1}\) in measure by spectral calculus, so the finite sums of conjugates converge in measure.
The inverse difference identity with the two bounded outer inverses gives convergence in measure of \(H_{N,\epsilon}\), and their common bound \(M+1\) for \(\epsilon\le1\) gives trace square convergence.
Summing the minima on the identity columns thus gives \(\mathrm t(H_N)\).
The test (1) is equivalent to \(\mathrm t(H_N)\ge1/2\) for all \(B,N\).

### Bounds for the spacing

We have \(\mathrm t(A)\ge1\).
Indeed the nonzero integral matrix \(C\) has \(\mathrm t(C^*C)\ge1\), and for zero \(C\) the correction is \(I\).
Write
\[
            Z=\sum_{j=1}^{N-1}h^{-2j} U^j A^{-1}U^{-j}.
\]
In the affiliated algebra
\[
               H_N=A^{1/2}(I+A^{1/2} Z A^{1/2})^{-1}A^{1/2}.
\]
It follows from \(x/(1+x)\le\min(1,x)\) that
\[
          \tau(A-H_N)\le M\sum_{j=1}^{N-1}
                           \tau\min(1,M h^{-2j} A^{-1}).
\]
For detail the trace of the inside difference is at most the trace of the clipped sum of the positive summands in \(A^{1/2} Z A^{1/2}\).
This clipped trace is at most the sum of the clipped traces, by removing the parts above one in every summand, taking ordinary trace on what remains, and charging at most the removed ranks by [C1192 (5)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
Each clipped trace after the congruence is bounded by the one shown above since multiplication on either side costs at most \(\sqrt M\) in singular thresholds.
Equivalently truncate the original operator at a given threshold divided by \(M\), then charge the rank of the change and integrate up to one.

The sum starting at one is bounded by an integral divided by \(2\log h\), using decreasing scalar summands exactly as in [C1342](Yin_C_A1342_v1.md#counting-the-spectral-mass).
This gives
\[
                 \tau(A-H_N)
                   \le \frac{M(1+\log M+K)}{2\log h},
\]
so the first line of (3) follows from \(\tau(A)\ge1/\ell\).

Conversely assume (1).
Since \(\tau H_N\ge1/(2\ell)\) and \(H_N\le M I\), the quantity \(F_a(s)\) of C1342 at \(s=\log(4\ell)\) is at most \(1-1/(4\ell M)\).
Take \(t=2\log(24\ell M)\) in its lower estimate.
This gives \(g(s+t)\le a\) in that notation, hence \(K=g(0)\le s+t+a\), as claimed.
The failure assertion follows by [C1342 (3)](Yin_C_A1342_v1.md#family-and-weights) when \(K=\infty\).

Finally the positive logarithms of \(|B|\) are bounded in integral uniformly by the size and coefficient bound.
The negative logarithmic integral of \(A\) in summed trace equals twice that of \(|B|\) off its kernel, since the extra identity block and the corrected kernel each contribute zero.
This proves (2) as the exact criterion and supplies the same factor of two, cancelled by the spacing \(2\log h\), in the limiting mass identity (5) from C1342.
The free product of torsion-free groups is torsion-free by cyclic reduction of group words.

## Current assessment

[Selected decision](#decision-reviewed-integer-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T01:33 |
| status | open |
| reason | The integer column test, constants and mass formula await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5) for arbitrary nonempty families of fixed shape and bounded coefficient sums and for singletons. |
| argument | [Argument](#argument) | Construction of the free unitary, Hilbert space minimum, both spacing bounds and limiting mass. |
| dependency | [C1342](Yin_C_A1342_v1.md#family-and-weights) | Mass and quantitative lower estimate for free weighted sums. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Comparing tails by discarded rank. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion into the enlarged group. |
| dependency | [JZ19 U1](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure and relative inverses. |
| support | [C239](Yin_C_A0239_v1.md#the-finite-frame-in-the-free-product) | Comparison for the free mixing matrix, proved directly here. |
| support | [C1203](Yin_C_A1203_v1.md#statement) | Comparison for the extra output controlling the kernel. |

### Decision reviewed-integer-columns

| Field | Value |
| --- | --- |
| date | 2026-12-23T01:37 |
| status | proved |
| reason | I accept the proof of the integer tests and limiting law including the kernel correction. The comparison uses the unnormalized sum on the initial identity columns. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5) for arbitrary nonempty families of fixed shape and bounded coefficient sums and for singletons. |
| argument | [Argument](#argument) | Construction of the free unitary, Hilbert space minimum, both spacing bounds and limiting mass. |
| dependency | [C1342](Yin_C_A1342_v1.md#family-and-weights) | Mass and quantitative lower estimate for free weighted sums. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Comparing tails by discarded rank. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion into the enlarged group. |
| dependency | [JZ19 U1](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure and relative inverses. |
| support | [C239](Yin_C_A0239_v1.md#the-finite-frame-in-the-free-product) | Comparison for the free mixing matrix, proved directly here. |
| support | [C1203](Yin_C_A1203_v1.md#statement) | Comparison for the extra output controlling the kernel. |
| review | [R1296](../audits/reviews/Yin_R_A1296_v1.md#finding) | Full independent verification, including the free unitary, the infima over dyadic inputs and the two estimates on the spacing. |

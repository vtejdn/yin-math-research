---
author: Yin
---
# Fixed matrix size and polynomial determinant loss under failure of strong Atiyah

This project deduction for Yin on 13 December 2026 UTC concerns the [complexity question in A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#current-question).
The delegate investigating fixed matrix size developed the argument below.
The [circuit construction of C491](Yin_C_A0491_v1.md#statement) bounds the number of terms in its output at the cost of a loss depending on the circuit size.
Here we keep the coefficients of the input in one entry and use two overlapping sets of independent projections.
This makes the loss for a positive proportion of the singular values depend only on the matrix size, even for dense matrices.

## Statement

Let \(\mathsf A\) denote [complex strong Atiyah for all torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).
Assume there is a finitely generated torsion-free group \(P\) with a projection \(p\) of trace \(1/2\) in the division closure of \(\mathbb QP\) in \(L^0(\mathcal N(P))\).
By [C491](Yin_C_A0491_v1.md#argument) this is equivalent to failure of \(\mathsf A\).

Use left convolution, the group trace \(\tau\) summed on matrix diagonals as \(\operatorname{Tr}\), the omitted-zero logarithm \(\mathcal P\) and the coefficient norm of A0006.
For a matrix \(A\) write
\[
 b_A(u)=\operatorname{Tr}\mathbf 1_{(0,u]}(|A|),\qquad
 H(x)=(1+\log x)^3\big(1+\log(1+\log x)\big)^2\quad(x\ge1).
\]
There are an integer \(h\ge1\) and constants \(c>0,\ C\ge1\) such that the following hold.

1. For a torsion-free group \(G\), any \(k\ge1\) and \(A\in M_k(\mathbb ZG)\), there are a torsion-free overgroup and an integral matrix \(Y\) of size \(h\) there with
   \[
   \begin{split}
      \|Y\|_{\ell^1}&\le C\big(\|A\|_{\ell^1}+(1+\log k)^2\big),\\
      b_Y(Cku)&\ge \frac{c}{H(k)}
                        \left(\frac{b_A(u)}k-\frac1{32}\right)
                        \qquad(u>0).
   \end{split}                                                       \tag{1}
   \]
   The same \(Y\) works at every threshold.
2. There is one two-generator torsion-free group \(J\) and, for all sufficiently large even integers \(N\), matrices \(Y_N\in M_h(\mathbb ZJ)\) satisfying
   \[
       \|Y_N\|_{\ell^1}\le C N^{10000},\qquad
       \mathcal P_J(Y_N)\le-\frac{cN}{H(N)}.                            \tag{2}
   \]
   In particular, after decreasing \(c\), for all sufficiently large \(x\),
   \[
        \inf_{\substack{Y\in M_h(\mathbb ZJ)\\ \|Y\|_{\ell^1}\le x}}
             \mathcal P_J(Y)\le -\frac{c\,x^{1/10000}}{H(x)}.           \tag{3}
   \]

Consequently a logarithmic lower bound in each fixed size on each two-generator torsion-free group, even with constants depending on both the group and the size, would imply \(\mathsf A\).
The same implication holds for lower bounds of the form \(-C_{G,k}(2+\|Y\|_{\ell^1})^\alpha\) with any fixed \(0\le\alpha<1/10000\).
The argument leaves the case where \(\mathsf A\) holds open and produces no assertion of divergence for an individual matrix.

## Argument

Fix a rational expression for \(p\) with actual affiliated inverses.
We take finite direct products of copies of \(P\) and adjoin free or infinite cyclic groups acting by permutations of the factors.
These semidirect products are torsion-free by projection to the acting group.
An element implementing a permutation can have infinite order even if the permutation has finite order.
The copies \(p_j\) of \(p\) are independent commuting projections with trace \(1/2\).
Their joint law is the uniform law on bit strings by the product trace.
Use direct products with the input group \(G\), so its coefficients commute with these copies and the permutations.
Subgroup inclusion preserves the trace, spectral measures and actual affiliated operations by [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

### Two counting conditions

Set
\[
 n=\lceil\log_4(128k)\rceil,\qquad m=2n^2+n .
\]
Choose two sets \(B,L\) of \(m\) positions each, with \(2n^2\) common positions.
Also supply \(2k\) disjoint extra sets of \(n\) positions each, outside \(B\cup L\).
For a set \(F\) of positions write \(N_F=\sum_{j\in F}p_j\).
Let \(S,T\) be the spectral projections for the conditions \(N_B=n^2\) and \(N_L=n^2+n\), respectively.
Their product \(\pi=ST\) requires zeros on \(B\setminus L\), ones on \(L\setminus B\) and exactly \(n^2\) ones on \(B\cap L\).
In particular
\[
       \theta:=\tau(\pi)
           =4^{-n}\binom{2n^2}{n^2}2^{-2n^2}
           \ge\frac{c_1}{kn}                                           \tag{4}
\]
for an absolute \(c_1>0\).
Indeed the count on the intersection has variance \(n^2/2\), so at least half the probability lies within distance \(n\) of the mean.
The central probability is the largest by the ratio of successive binomial coefficients, and \(4^n\le512k\).

Take free letters \(v_j,w_i\), \(1\le i,j\le k\), implementing the following permutations.
For \(v_j\) permute \(B\) uniformly and exchange \(L\setminus B\) with the \(j\)-th extra set.
For \(w_i\) permute \(L\) uniformly and exchange \(B\setminus L\) with the \((k+i)\)-th extra set.
Take all choices independently.
Then \(v_j\) commutes with \(S\) and \(w_i\) with \(T\).
The range projection \(Q_j=v_j\pi v_j^{-1}\) requires \(S\), zeros on a uniform \(n\)-subset of \(B\) and ones on the \(j\)-th extra set.
Similarly \(F_i=w_i\pi w_i^{-1}\) requires \(T\), ones on a uniform \(n\)-subset of \(L\) and zeros on its extra set.

For distinct \(j,l\), on the event \(Q_j\) there are \(n^2+n\) zeros on \(B\).
Taking the second subset uniformly and using the independent extra set gives
\[
  \mathbb E\tau(Q_jQ_l)
       =\theta\,2^{-n}\frac{\binom{n^2+n}{n}}{\binom{2n^2+n}{n}}
       \le 2\theta\,4^{-n}.
\]
Indeed the quotient is at most \(((n^2+n)/(2n^2+n))^n=2^{-n}(1+1/(2n+1))^n\le2^{1-n}\).
The same bound for \(F_iF_l\) counts the ones on \(L\).
All these range projections commute since they are functions of the bits.
The difference between the sum of their traces and the trace of their join is bounded by the sum of pairwise intersection traces within each family, by counting at each bit string.
Fix choices for which the sum of the two differences satisfies
\[
   d_V+d_W\le 4\binom{k}{2}\theta\,4^{-n}\le k\theta/64,
   \quad d_V=k\theta-\tau\left(\bigvee_j Q_j\right),\quad
         d_W=k\theta-\tau\left(\bigvee_i F_i\right).                   \tag{5}
\]
Such choices exist by the expectation estimate.

### One integral entry

Form the integral group-ring element
\[
              X=\sum_{i,j=1}^k w_i A_{ij}v_j^{-1}.
\]
Its coefficient norm is at most \(\|A\|_{\ell^1}\).
Write \(V=(v_j\pi)_j,\ W=(w_i\pi)_i\) as rows on the \(k\) copies of the \(\pi\) space.
Their norms are at most \(\sqrt k\), and their kernel dimensions there are \(d_V,d_W\), respectively, since \(VV^*=\sum Q_j\) and \(WW^*=\sum F_i\).
The compressed operator is
\[
                      Z:=TXS=W(A\otimes\pi)V^*.                        \tag{6}
\]
In each summand move \(T\) across \(w_i\) and \(S\) across \(v_j^{-1}\).
Both commute with \(A_{ij}\), giving \(\pi\) on the coefficient space.

On the \(k\) copies of the \(\pi\) space, the singular measure of \(A\otimes\pi\) is \(\theta\) times that of \(A\).
Let \(E\) be its spectral projection up to \(u\), including zero.
The kernel of \((I_k\otimes\pi-E)V^*\) has dimension at least \(1-k\theta+\operatorname{Tr}E\).
On this kernel \(Z\) has norm at most \(ku\) by (6).
Thus the spectral dimension of \(|Z|\) up to \(ku\), including zero, is at least this large by [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
The rank of (6) is at least \(\theta\operatorname{rk} A-d_V-d_W\), since the closed range of \(V^*\) has codimension \(d_V\) in the indicated input and \(W\) loses at most \(d_W\) dimensions.
Subtracting the resulting upper bound for the kernel dimension gives
\[
                       b_Z(ku)\ge\theta b_A(u)-d_V-d_W .                \tag{7}
\]

We only need the two centered counts \(D=N_B-n^2\) and \(C_L=N_L-(n^2+n)\) to impose the two conditions.
In fact put
\[
                  M=\begin{pmatrix}X&C_L\\ D&0\end{pmatrix}.
\]
Then \(b_M(v)\ge b_Z(v)\) at each \(v>0\).
Let \(C_L^\dagger\) invert \(C_L\) on the orthogonal complement of its kernel and vanish on \(T\).
It is bounded since the spectrum consists of integers.
On the input space \(S\) take the spectral subspace of \(|Z|\) up to \(v\), including zero.
For \(\xi\) in this subspace and \(\eta\) in the range of \(T\),
\[
             M\binom{\xi}{-C_L^\dagger X\xi+\eta}=\binom{Z\xi}{0}.
\]
The graph with the extra summand \((0,\eta)\) is closed and its dimension is the sum of the two input dimensions, since \(\xi\) and \(\eta\) are recovered by bounded coordinate projections.
The norm of the displayed output is at most \(v\) times the norm of the column.
At \(v=0\) the same columns exhaust \(\ker M\) by the two row equations.
Use the threshold comparison again and subtract this exact nullity.
The part of \(\ker Z\) off \(S\) is irrelevant since \(Z=ZS\).

### Computing the counts in fixed size

We use the [power formula of C491, (4)](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift).
For a cyclic shift \(U\) of \(b\) sites, a first-site marker \(P_0\) and \(Q_0=U^{-1}P_0U\), its expression for a commuting input \(K\) is
\[
 \mathcal W(U,b,P_0,K)
       =U^{1-b}K Q_0\big(I-UK(I-Q_0)\big)^{-1}P_0 .
\]
On the event that just the first site is marked this gives \(K^b\), with that event reducing the expression.
The markers need satisfy the projection and commutation conditions only on the reducing space already selected.
The shift in each use has its own degree character fixing the marker and \(K\).
Hence the inverse exists on the full affiliated algebra by the eigenvalue argument there, also for square matrix inputs.
In particular it suffices to add an independent direct factor for each successive shift.

We detail the trace cost for the common exponent \(m\).
Set \(r=\lceil\log_2(2m)\rceil\) and \(\delta=2^{-r}\).
First use the [two auxiliary cyclic shifts of C491, (4)–(5)](Yin_C_A0491_v1.md#reading-the-addresses-with-two-additional-cyclic-shifts) with their number of rows equal to \(r\).
This gives a fixed expression computing the \(r\)-th power of any independent input on a reducing event of trace at least \(1/(32r^2)\).
Indeed their first shift acts on \(\lceil\log_2(2r)\rceil\) bits, and the second shift acts on \(r\) rows marked by products of that many bits.
The two events requiring only the first marker give the stated bound.
The proof of that power identity uses only the independence of the input from the two auxiliary factors.

For the input use a new array of \(m\) rows of \(r\) independent copies of \(P\), with commuting infinite cyclic generators \(\rho,U\) rotating columns and rows, respectively.
Write \(p_{00}\) for the first bit and take \(K=\rho p_{00}\).
If \(F\) is the preceding expression for \(K^r\), then \(F^*F\) is on the selected event the product of the \(r\) bit projections on the first row.
This follows by expanding the power and cancelling \(\rho^r\).
The translates under \(U\) are independent markers of probability \(\delta\).
Use \(F^*F\) as \(P_0\) in \(\mathcal W(U,m,P_0,\cdot)\).
The degree character of \(U\) fixes \(F\), including outside the selected event.
Requiring only row zero to be marked gives a common reducing event \(\Pi\) of trace
\[
            \tau(\Pi)\ge\frac{\delta(1-\delta)^{m-1}}{32r^2}
                   \ge\frac{1}{256mr^2} ,                             \tag{8}
\]
since \(1/(4m)<\delta\le1/(2m)\).
These auxiliary factors are independent of all the positions and permutations in (4)–(6).

For \(J_0=B,L\) adjoin to the group acting on the original positions a further free generator \(R\) cycling those in \(J_0\), using a separate generator for each set.
Choose \(j_0\in J_0\).
On \(\Pi\) the expression
\[
 R^{-m}\,\mathcal W\left(U,m,F^*F,\,
                  R\begin{pmatrix}1&p_{j_0}\\0&1\end{pmatrix}\right)
             =\begin{pmatrix}1&N_{J_0}\\0&1\end{pmatrix}
\]
uses the same auxiliary factors for both counts.
Expanding the power gives the sum of the conjugates of \(p_{j_0}\) by \(R^{-l}\) for \(0\le l<m\).
Every indicated power of a group element alone is one group label.
Subtracting the two scalar thresholds gives a fixed matrix of affiliated expressions \(\mathcal M\) equal to \(M\) on \(\Pi\).
The entries reduce \(\Pi\), and (7) gives
\[
                 b_{\mathcal M}(ku)
                    \ge\tau(\Pi)\big(\theta b_A(u)-d_V-d_W\big).
\]

### Integral realization and the fixed group

Use [C347, actual linear systems](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) on the expression \(\mathcal M\).
Adjoints may first be pushed inside the formulas, with inverses taken at the adjoint gates.
The number of auxiliary rows is fixed and the pivot is affiliated-invertible.
Use \(X\) and the two scalar thresholds as direct entries in the output equations, so all other coefficients come from a fixed number of terms of bounded rational height.
Clearing a fixed denominator \(a\ge1\) gives an integral matrix \(Y\) of fixed size \(h\) with norm at most \(C_1(\|A\|_{\ell^1}+m)\).
The [affiliated spectral comparison in C491](Yin_C_A0491_v1.md#comparison-of-the-positive-singular-values) gives \(b_Y(av)\ge b_{\mathcal M}(v)\), even though \(\mathcal M\) may be unbounded off \(\Pi\).
It uses the graph of the auxiliary solution on spectral cutoffs and subtracts the equal nullities under affiliated elimination.
These linearization and dimension arguments require no soficity.
Now (4), (5) and (8) prove (1), since \(nmr^2=O(H(k))\) and \(b_Y\) is increasing.

Apply (1) to the matrices \(A_N\) of [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) on its fixed torsion-free group.
There \(k=k_N\le N^{1242}\), the norm is at most \(N^{10000}\), and for \(d=2^{\lfloor(\log_2N)/16\rfloor}\) and \(q_N=\prod_{\sqrt N<p'\le N,\ p'\ {\rm prime}}p'\) we have
\[
          b_{A_N}(d^4/q_N)\ge k_N(1-2/d),\qquad
          \log q_N\ge N/2 .
\]
The first inequality uses the common subspace for the matrix and its adjoint, with positive singular value \(d^4/q_N\).
Consequently \(C k_N d^4/q_N\le e^{-N/3}\) for large \(N\), and \(Y_N\) has positive singular mass at least \(c_2/H(N)\) up to this threshold.
The positive part of its logarithm is at most \(h\log(2+C_3 N^{10000})\).
The indicated mass contributes at most \(-c_2 N/(3H(N))\), proving (2) after adjusting constants.

The groups used for these countably many inputs are finitely generated and torsion-free.
Take their restricted direct sum and use the [countable two-generator embedding in C414](Yin_C_A0414_v1.md#the-common-ambient-group) with trivial central subgroup.
Its HNN construction only needs a numbered list of generators for the embedding and preservation of torsion-freeness.
The word problem assertions there are unnecessary.
This gives the same \(J\) for all \(N\) and preserves both the trace and the coefficient norms.
For (3) take the largest even \(N\le (x/C)^{1/10000}\).
The stated implications follow since \(x^{1/10000}/H(x)\) grows faster than \(x^\alpha\) for every fixed \(\alpha<1/10000\).

The number of terms of \(X\) is unrestricted.
In fact projection to the free group distinguishes the words \(w_i v_j^{-1}\), so this entry retains the full coefficient norm of \(A\).
Thus the construction does not place the examples on a bounded-norm template.

## Current assessment

[Selected decision](#decision-reviewed-fixed-size-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:50 |
| status | open |
| reason | The two count conditions, overlap estimates, fixed-size realization and conditional polynomial loss await independent mathematical review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3) and their implications under the half projection hypothesis. |
| argument | [Argument](#argument) | Whole argument from the independent bits and positive singular mass to the single two-generator group. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Equivalence of the hypothesis to failure of complex strong Atiyah, the cyclic power formula, auxiliary markers and comparison for unbounded affiliated outputs. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion for actual affiliated inverses and the trace. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Threshold comparison for the bounded compressed operator and the two count equations. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Fixed linear systems for actual rational expressions with affiliated pivots. |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Growing-size matrices with the stated norm, dimension bounds and reducing subspace. |
| dependency | [C414](Yin_C_A0414_v1.md#the-common-ambient-group) | Embedding a countable torsion-free group into a two-generator torsion-free group. |

### Decision reviewed-fixed-size-loss

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:16 |
| status | proved |
| reason | Two counting conditions and the overlapping ranges preserve enough of the positive singular mass. The integral realization costs only a fixed size under the half projection hypothesis, which is essential to this argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(3) and their implications under the half projection hypothesis. |
| argument | [Argument](#argument) | Whole argument from the independent bits and positive singular mass to the single two-generator group. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Equivalence of the hypothesis to failure of complex strong Atiyah, the cyclic power formula, auxiliary markers and comparison for unbounded affiliated outputs. |
| dependency | [C373](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion for actual affiliated inverses and the trace. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Threshold comparison for the bounded compressed operator and the two count equations. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Fixed linear systems for actual rational expressions with affiliated pivots. |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Growing-size matrices with the stated norm, dimension bounds and reducing subspace. |
| dependency | [C414](Yin_C_A0414_v1.md#the-common-ambient-group) | Embedding a countable torsion-free group into a two-generator torsion-free group. |
| review | [Independent finding R443](../audits/reviews/Yin_R_A0443_v1.md#finding) | Both parts and the consequences for fixed sizes, including the precise projection hypothesis and the dependence on coefficient norm. |

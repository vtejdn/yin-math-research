---
author: Yin
---

# Entropy of the loss of norm and an exact sum on the original group

I obtained this result on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route), [S3](../strategies/Yin_S_A0003.md#route) and [S10](../strategies/Yin_S_A0010.md#route).
It resolves the comparison proposed in [L175](../ledger/Yin_L_A0175_v1.md#two-quantities-on-the-same-contraction).
Instead of estimating separate diagonal entries of an unbounded inverse, add one coordinate at a time to the same system.
The losses telescope, including on a singular input, with no change of group and with linear bounds on the sizes and coefficient sums.
For contractions whose powers are all partial isometries, the entropy test distinguishes the rank question from determinant class.

## Statement

### Loss of norm

Use the regular trace \(\tau\) on a discrete group \(J\), the sum trace \(\mathrm t\) on matrices and the actual \(*\)-regular closure \(R(J)\) of \(\mathbb QJ\) in the affiliated ring.
Its expressions use rational arithmetic, the group labels, adjoints and relative inverses.
For a scalar contraction \(T\in R(J)\) put
\[
 b_n=\|T^n\|_2^2,\qquad p_n=b_{n-1}-b_n\quad(n\ge1),
 \qquad b_0=1,\qquad b_\infty=\lim_n b_n .
\]
Use tests with **\(b_\infty=0\)**.
Then \(p\) is a decreasing probability distribution in the weak sense \(p_n\ge p_{n+1}\).
Write
\[
 \Phi(T)=\sum_{n\ge1}\frac{b_n}{n},\qquad
 H(T)=-\sum_{n\ge1}p_n\log p_n ,
\]
using natural logarithms and \(0\log0=0\).
For every such test
\[
       \Phi(T)-1\le H(T)\le\Phi(T)+1+\log(2+\Phi(T)).                 \tag{1}
\]
If \(1-T^*T\) is injective, then \(b_\infty=0\) automatically and
\[
                  \Phi(T)\le-\tau\log(1-T^*T),                     \tag{2}
\]
with equality for normal \(T\).

### Recovering a matrix by scalar tests

Let \(A\) be any integral \(k\)-by-\(k\) matrix on \(J\), \(k\ge1\).
Write \(\nu=\mathrm t(\pi_{\ker A})\) and use the [omitted-zero logarithm](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) \(\mathcal P(A)\).
For \(1\le i\le k\) let \(E_i=[e_1,\ldots,e_i]\) consist of the first \(i\) coordinate columns in size \(k\) and set
\[
 L_i=\begin{pmatrix}A^*& I&-E_i\\0&A&0\end{pmatrix},\qquad
 d_i=(\pi_{\ker L_i})_{2k+i,2k+i},\qquad T_i=1-d_i .
\]
Each \(T_i\) is a positive contraction in \(R(J)\) with \(b_\infty=0\).
Both formulas below allow positive infinity on both sides.
\[
 \boxed{
 \begin{aligned}
 \sum_{i=1}^k-\tau\log d_i
   &=\mathrm t\log(I+A^*A)-2\mathcal P(A)+\nu\log2\\
   &=\sum_{i=1}^k\left(\Phi(T_i)+\tau\log(1+T_i)\right).
 \end{aligned}}                                                     \tag{3}
\]
In particular each correction \(\tau\log(1+T_i)\) lies in \([0,\log2]\).
The coefficient sum of \(L_i\) is \(2\|A\|_{\ell^1}+k+i\).
In the injective case one can use just \(L_i=[A^*,-E_i]\) and its last input.

For any given group or class the following questions are equivalent, for individual finiteness and for uniform finite bounds.

* Is \(\mathcal P(A)\) bounded below on integral matrices as in A0006?
* Is \(H(T)\) bounded above on the displayed \(T_i\)?
* Is \(H(T)\) bounded above for all scalar contractions in \(R(J)\) with \(1-T^*T\) injective?

Individual bounds here mean a finite value on each input.
Take uniform bounds at fixed size and bounded coefficient sum for the matrix questions and at fixed formal expression with arbitrary group labels for the last question.
Effective bounds transfer in both directions.
For all torsion-free groups or all finitely presented torsion-free groups one can replace injectivity of \(1-T^*T\) in the last question by \(b_\infty=0\).

### Stopped shifts

Consider the following three scopes.

| Assertion | Groups for the tests |
| --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | The universal finitely presented torsion-free group \(U\) of [C2201](Yin_C_A2201_v1.md#a-single-central-entry) |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | All finitely generated torsion-free groups |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract) | All finitely generated torsion-free amenable groups |

In each row the assertion is equivalent to finiteness of \(H(T)\) just for
\[
     T=(1-p)t,\qquad p=p^*=p^2\in R(J),\qquad t\in J,\qquad b_\infty=0,
                                                                         \tag{4}
\]
where one also requires **every power** of \(T\) to be a partial isometry.
In the last row this is also equivalent to finite entropy for all scalar contraction tests with \(b_\infty=0\).
Yet in that row all tests with injective \(1-T^*T\) have finite entropy unconditionally.

Under failure in a row there is a test (4) with
\[
     b_n=\sum_{l\ge0}\omega_l(1-n/N_l)_+\quad(n\ge1),
      \qquad \omega_l=c\,2^{-l-2},\qquad N_l=2^{j_l+2},              \tag{5}
\]
where \(c=1\) in the first two rows and \(c=1/4\) in the third.
One may prescribe any sequence of nonnegative integers \(j_l\), computable in the first row.
In particular one can arrange that the entropy is infinite even though \(1-T^*T\) is a projection and its omitted-zero logarithm is zero.
These statements do not decide the rank assertions or the torsion-free determinant questions.

## Argument

### A decreasing distribution

With \(\Delta=1-T^*T\), cyclicity gives
\[
  p_n=\tau(\Delta T^{n-1}T^{*(n-1)}),\qquad
  p_n-p_{n+1}=\tau(\Delta T^{n-1}(1-TT^*)T^{*(n-1)})\ge0 .
\]
When \(b_\infty=0\) the sum of the \(p_n\) is one.
In this case \(p_n\le1/n\), and
\[
  \Phi(T)=\sum_{n\ge1}p_n h_{n-1},\qquad
  h_m=\sum_{l=1}^m1/l,\qquad \log n\le h_{n-1}\le\log n+1 .
\]
The lower bound in (1) follows.
For finite \(\Phi\) put \(s=(1+\Phi)^{-1}\), \(q_n=n^{-1-s}/Z\) with \(Z\le1+1/s\) by integral comparison.
On every finite initial segment sum \(p_n\log(q_n/p_n)\le q_n-p_n\) and pass to the limit to get
\[
      H(T)\le\sum_n p_n\log(1/q_n)\le(1+s)\Phi+\log Z .
\]
This gives (1).
By [C2210 (6)](Yin_C_A2210_v1.md#iterating-the-backward-shift) one has \(b_n\le\tau((T^*T)^n)\).
If the defect \(\Delta\) is injective the right side tends to zero and summation gives (2) by the logarithm series.
For normal \(T\) the termwise estimates are equalities.

The return calculation in L175 is also exact.
For a unitary block matrix with first row \(T,B\) and second row \(C,D\), the displayed second difference \(p_n-p_{n+1}\) equals \(\|CT^{n-1}B\|_2^2\) by substituting \(C^*C=\Delta,\ BB^*=1-TT^*\).
Here rectangular norms use the sum trace on inputs.
Even allowing \(b_\infty>0\), for each \(m\ge0\)
\[
 \sum_{n>m}(n-m)\|CT^{n-1}B\|_2^2
       =\sum_{l>m}p_l=b_m-b_\infty .
\]
Indeed \(p_l\to0\) by summability, so one can telescope first for \(n\ge l\) and sum over \(l\) by positivity.

### Adding one coordinate

Put
\[
     Q=\pi_{\ker A},\qquad F=A^*A+Q,\qquad
     F_i=F+E_iE_i^*,\qquad F_0=F .
\]
In particular \(F\) is injective even when \(A=0\).
Use the bounded row \(V_i=[A^*,Q,-E_i]\), so \(V_iV_i^*=F_i\).
The kernel of \(V_i\) is the orthogonal sum of \(\ker L_i\) and the copy of \((1-Q)\ell^2(J)^k\) in its middle variable.
In fact the second row of \(L_i\) puts that variable in \(Q\), and \(V_i\) ignores its component orthogonal to \(Q\).
Thus the final diagonal is unchanged.
When \(A\) is injective one can remove the middle variable entirely.
The integral system gives \(d_i\in R(J)\) by the kernel projection formula \(I-L_i^\dagger L_i\).

For \(\epsilon>0\) take the final diagonal of \(I-V_i^*(F_i+\epsilon I)^{-1}V_i\).
It is
\[
       d_i(\epsilon)=1-e_i^*(F_i+\epsilon I)^{-1}e_i
       =\left(1+e_i^*(F_{i-1}+\epsilon I)^{-1}e_i\right)^{-1}.
\]
It decreases strongly to \(d_i\) by spectral calculus on \(V_i^*V_i\).
The coordinate map from \(\ker V_i\) onto its last coordinate has dense image.
Indeed removing that column decreases input dimension by one while the row rank stays \(k\), since \(F_i\) and \(F_{i-1}\) are injective.
Polar decomposition gives dimension one for the image closure, proving injectivity of \(d_i\).

For clarity, the one-column calculation of [C1697](Yin_C_A1697_v1.md#one-coordinate) works here without a spectral gap at \(\epsilon=0\).
For \(K=F_{i-1}+\epsilon I\), \(g=e_i^*K^{-1} e_i\), multiplying out gives
\[
         (K+s e_i e_i^*)^{-1}e_i=K^{-1}e_i(1+s g)^{-1}.
\]
Integrate the derivative of \(\mathrm t\log(K+s e_i e_i^*)\) from zero to one.
It is \(\tau(g(1+s g)^{-1})\) by [C1681](Yin_C_A1681_v1.md#bounded-positive-logarithm).
This gives
\[
      -\tau\log d_i(\epsilon)
        =\mathrm t\log(F_i+\epsilon I)-\mathrm t\log(F_{i-1}+\epsilon I).
\]
Sum before taking limits.
On the left, traces of every fixed power of \(1-d_i(\epsilon)\) increase to the trace of the corresponding power of \(1-d_i\).
For monotonicity of the traces use differentiation of the trace of a power along the segment between two ordered positive operators, with cyclicity.
Convergence follows from bounded strong convergence in the regular representation.
The scalar series for the negative logarithm therefore passes to the limit term by term by monotone convergence.
On the right the total is \(\mathrm t\log(F+I+\epsilon I)-\mathrm t\log(F+\epsilon I)\).
The first term converges to \(\mathrm t\log(I+A^*A)+\nu\log2\), the second to \(2\mathcal P(A)\) by spectral calculus with eigenvalue one replacing zero on \(Q\).
This gives the first equality of (3) without subtracting two infinities.
The second is (2) with equality for \(T_i=1-d_i\), since \(1-T_i^2=d_i(1+T_i)\).

### Determinant class and uniformity

A finite bound on the entropies of the displayed tests bounds their \(\Phi\) by (1).
By (3),
\[
                -2\mathcal P(A)\le\sum_i H(T_i)+k(1+\log2).
\]
In the other direction, a lower bound for \(\mathcal P\) controls the integral \(L_-\) of the negative part of the logarithm on strictly positive singular values, since the positive part is at most \(k\log\max(1,\|A\|_{\ell^1})\).
For a scalar expression \(T\) with injective defect, apply [C1093 (1)](Yin_C_A1093_v1.md#from-a-regular-expression-to-an-integral-matrix) to \(1-T^*T\).
The right side of (2) is bounded by \(L_-\) of the resulting integral matrix.
Pad by zeros to get a square.
Together with (1) this proves the claimed implications.
The graph of a fixed expression has computably bounded size and coefficient sum.
Conversely the \(L_i\) at given size and coefficient bound, and hence the expressions for the \(T_i\), have only finitely many templates obtained by giving every signed occurrence its own letter.
This also gives the effective versions.

If individual determinant class holds in either indicated torsion-free class, then complex integer ranks hold there by [C1396](Yin_C_A1396_v1.md#statement) with trivial finite subgroup.
On any base with integer ranks, C1093 gives integer rank for \(1-T^*T\) by expressing its nullity as a difference of integral-matrix nullities.
If \(b_\infty=0\) the defect cannot vanish since otherwise every \(b_n=1\).
Thus the defect is injective and the previous estimates apply with the same complexity control.
Conversely the displayed \(T_i\) already have \(b_\infty=0\).

### Entropy without an injective defect

Under the rank assertion of either of the first two rows, every projection \(p\) in (4) has integer trace by the same graph argument.
The only allowed case is \(p=1\), giving entropy zero.
For the second row use the [universal equivalence in C2090](Yin_C_A2090_v1.md#statement).
For the third row, under A0002 there are integer ranks by [C2189](Yin_C_A2189_v1.md#the-scalar-case), since the group ring then has a division ring of fractions inside the affiliated ring.
All integral matrices on amenable groups have nonnegative omitted-zero logarithm by [C2197](Yin_C_A2197_v1.md#fixed-coefficients-and-finite-logarithms).
Hence the injective defect case holds there in any event, and under A0002 this covers every contraction with \(b_\infty=0\).

Suppose now that the assertion in a row fails.
Use the graph consisting of all \((l,j_l)\) with \(l\ge0\), which has enumerable complement when the sequence is computable.
In the first two rows use [C2196](Yin_C_A2196_v1.md#selecting-periods) as in [C2201](Yin_C_A2201_v1.md#choosing-the-periods-and-the-computations), including the embedding in \(U\) in the first case.
In the third use [C2202 (5)](Yin_C_A2202_v1.md#selecting-periods-by-a-finite-expression).
The separate stream supplies disjoint projections \(F_l\) of traces \(2^{-l-2}\), fixed by \(t\), summing to its initial marker \(F\) since another marker occurs almost surely.
Let \(C\) be the identity in the first two cases and the common independent corner of trace \(1/4\) in [C2202 (3)](Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner) in the third.
In each case \(F,C\) are rational regular, commute with each other and are fixed by \(t\).
The cited selection gives a **single** projection \(p_0=\sum_l q_l\in R(J)\) with \(q_l=F_l E_{j_l}\) such that
\[
 q_l,tq_lt^{-1},\ldots,t^{N_l-1}q_l t^{1-N_l}
\]
are orthogonal with sum \(F_l C\) and are cycled by \(t\).

Take \(p=1-FC+p_0\).
On \(1-FC\) the operator \(T=(1-p)t\) vanishes.
On the \(l\)-th summand it shifts the \(N_l\) sites, with the transition into \(q_l\) killed.
Thus \(T^n\) is isometric on exactly \((N_l-n)_+\) sites there and zero on the others, proving the partial isometry statement and (5).
Dominated convergence gives \(b_\infty=0\).
This example also gives the return calculation above with \(B=p,\ C_{\rm out}=pt,\ D=1-p\), since the two-by-two matrix with these blocks and \(T\) is unitary by multiplication.

Finally, on summing (5) with weights \(1/n\) one gets
\[
           \Phi(T)=\sum_{l\ge0}\omega_l(h_{N_l}-1).
\]
The computable choice \(j_l=2^{l+1}\) makes this infinite, so (1) proves the entropy assertions.
The defect is \(t^*pt\).
This is precisely where a bound by the omitted-zero logarithm in (2) would fail if its injectivity requirement were simply dropped.

## Current assessment

[Selected decision](#decision-reviewed-loss-entropy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:30 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy bounds, exact sum on the original group, determinant and rank tests, and the prescribed survival probabilities. |
| argument | [Argument](#argument) | Losses and returns, bounded regularization of the successive rows, uniformity and the stopped shift on towers. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Power estimate (6) for a contraction in a finite algebra. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent derivative for bounded positive invertibles. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Rank differences and integral graph with bounded logarithmic loss. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Individual finiteness forces integer ranks on each torsion-free class. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal full deletion and complex integer ranks. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Division ring of fractions in the amenable domain case. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The integral logarithmic bound for amenable groups. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Independent markers and selection of periods by a finite expression. |
| dependency | [C2201](Yin_C_A2201_v1.md#decision-reviewed-central-windows) | Period towers, traces and embedding into the universal group. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | The common corner and selection on a torsion-free amenable group. |
| support | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Earlier calculation with an invertible output Gram matrix. |
| support | [L175](../ledger/Yin_L_A0175_v1.md#periodic-tests) | Initial comparison and the unitary return calculation. |

### Decision reviewed-loss-entropy

| Field | Value |
| --- | --- |
| date | 2026-12-29T00:34 |
| status | proved |
| reason | Adding one coordinate at a time gives the exact logarithm on the original group even when the kernel is nonzero. The stopped shifts distinguish loss with a singular defect. R2177 checks both directions and the uniform claims. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy bounds, exact sum on the original group, determinant and rank tests, and the prescribed survival probabilities. |
| argument | [Argument](#argument) | Losses and returns, bounded regularization of the successive rows, uniformity and the stopped shift on towers. |
| dependency | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Power estimate (6) for a contraction in a finite algebra. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Resolvent derivative for bounded positive invertibles. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Rank differences and integral graph with bounded logarithmic loss. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Individual finiteness forces integer ranks on each torsion-free class. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal full deletion and complex integer ranks. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Division ring of fractions in the amenable domain case. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | The integral logarithmic bound for amenable groups. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Independent markers and selection of periods by a finite expression. |
| dependency | [C2201](Yin_C_A2201_v1.md#decision-reviewed-central-windows) | Period towers, traces and embedding into the universal group. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | The common corner and selection on a torsion-free amenable group. |
| support | [C1697](Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Earlier calculation with an invertible output Gram matrix. |
| support | [L175](../ledger/Yin_L_A0175_v1.md#periodic-tests) | Initial comparison and the unitary return calculation. |
| review | [R2177](../audits/reviews/Yin_R_A2177_v1.md#finding) | Independent inspection of the full statement and argument, including all three class restrictions. |

---
author: Yin
---
# Balancing whole blocks by a test with free unitaries

Suppose a projection is written in blocks over a finite von Neumann algebra.
We characterize which prescribed scalar diagonal blocks can be approached by changing basis inside each block.
For rational prescriptions the test is injectivity of a single free pencil.
The proof gives a sublinear bound for the logarithmic volume loss even if the free pencil has divergent logarithm.

I obtained the argument on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It replaces the individual coordinate bases of [C1569](Yin_C_A1569_v1.md#coordinate-bases) by the kernel test of [C883](Yin_C_A0883_v1.md#statement).

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Use summed trace \(\mathrm t\), also on subspaces, and range dimension \(r\).
Write \([X]\) for the projection onto the closure of the range.
Set \(N=\sum_{i=1}^h n_i\) with \(n_i>0\), let \(J_i\) be the inclusion of the \(i\)-th coordinate block and put \(\mathcal B=\bigoplus_i M_{n_i}(M)\).
Fix a projection \(P\in M_N(M)\), put \(p=\mathrm t(P)\), and let \(0\le c_i\le1\) satisfy \(\sum_i n_i c_i=p\).

The following are equivalent.

1. For a sequence of positive bounded invertibles \(W\in\mathcal B\),
   \[
             J_i^*[WP]J_i\longrightarrow c_i I_{n_i}
                               \quad\text{in trace } L^2
                               \quad(1\le i\le h).                  \tag{1}
   \]
2. All projections \(e=\bigoplus_i e_i\in\mathcal B\) satisfy
   \[
                       r(Pe)\ge \sum_i c_i\mathrm t(e_i).             \tag{2}
   \]
3. With \(l\) a positive integer and \(m_i\) nonnegative integers satisfying \(m_i/l\le c_i\), the matrix
   \[
             C_{j,ia}=P J_i\otimes u_{jia}\qquad
                  (1\le j\le l,\ 1\le a\le m_i)                   \tag{3}
   \]
   is injective for every such choice.
   This is a block matrix with row blocks of size \(N\) and column blocks of size \(n_i\) for the \(m_i\) columns at \(i\).
   The \(u_{jia}\) are distinct free group generators with their regular trace, in a separate tensor factor with the product trace.

For rational \(c_i\) one choice with all \(m_i/l=c_i\) suffices.
If \(P\) has entries in a unital complex star-regular subalgebra \(E\subseteq L^0(M)\) with matrix ranks in \(d^{-1}\mathbb Z\) for some positive integer \(d\), (2) need only be tested on block projections with entries in \(E\).
This also holds for irrational \(c_i\).

Under these conditions let \(W=\bigoplus W_i\) be any bounded invertible in \(\mathcal B\).
Then
\[
  F(W):=\tfrac12\mathrm t_P\log(PW^*WP|_P)
               -\sum_i c_i\,\mathrm t\log|W_i|
                     \ \ge -o(T)
              \qquad(\|W\|,\|W^{-1}\|\le e^T,\ T\to\infty) .        \tag{4}
\]
The bound is uniform for fixed data.
When a test (3) with \(m_i/l=c_i\) has finite logarithm on its domain, the error in (4) can be bounded independently of \(T\).

## Argument

### Necessity and the pencil

For (1) implying (2), put \(e'=[(W^*)^{-1}e]\).
It is a block projection with unchanged block traces.
The trace of \(e'[WP]e'\) is at most \(r(e' WP)=r(eP)\).
Indeed, \(W^*\) takes the range of \(e'\) onto that of \(e\), so use adjoints for the rank equality.
The trace converges to the right side of (2) by testing the diagonal blocks against the varying bounded projections.

Injectivity in (3) implies \(l r(Pe)\ge\sum_i m_i\mathrm t(e_i)\) by restricting to \(m_i\) copies of each \(e_i\) and bounding the image by \(l\) copies of \([Pe]\).
This proves (2) by approaching the \(c_i\) from below.
Conversely apply [C883 (1)](Yin_C_A0883_v1.md#a-projection-in-the-coefficient-algebra) to the rectangular pencil (3).
For a projection \(f\) on its column coordinates over \(M\), let \(e_i\) project onto the span of all images of \(f\) in the \(m_i\) copies of the \(i\)-th block, using zero if \(m_i=0\).
Thus \(\mathrm t(f)\le\sum_i m_i\mathrm t(e_i)\).
The coefficient images on \(f\) together have dimension \(l r(Pe)\), since a separate variable is used for every row and column block pair.
By (2) this dimension is at least \(\mathrm t(f)\), proving injectivity.
When \(P\) has entries in \(E\) as in the statement, C883 allows testing \(f\) over \(E\).
The \(e_i\) are then over \(E\) as well, by star regularity, which proves the additional assertion.
Neither this argument nor (2) needs integrability of an inverse.

### Comparing the volumes

Fix one test with \(b=\sum_i n_i m_i>0\) and put \(a=lp\ge b\).
Let \(P_l\) be the sum of the \(l\) copies of \(P\).
Write \(C=P_l V\), so \(V\) has entries \(J_i\otimes u_{jia}\) in block notation.
For \(W\) in (4) put \(Y=\bigoplus_{j=1}^l W\) and \(B=\bigoplus_i W_i^{\oplus m_i}\).
The key identity is
\[
                        V^* Y P_l=B C^* .
\]
Thus on \(P_l\), with \(L=1+\|V\|^2\),
\[
         L P_l Y^*Y P_l\ \ge\ C B^*B C^*+e^{-2T} I_{P_l}.
\]
In the trace log on the right, the kernel of \(BC^*|_{P_l}\) contributes \(-2T(a-b)\).
Polar decomposition gives on the remaining part the trace log of
\[
                 B C^* C B^* + e^{-2T} I_b
                         \ \ge\ B(C^*C+e^{-4T}I_b)B^* .
\]
By the bounded volume identity in [C1569](Yin_C_A1569_v1.md#a-lower-bound-with-sublinear-error), with the [finite trace conventions of de la Harpe, §3](https://arxiv.org/pdf/1107.1059v2#page=8) rescaled to summed traces, we get
\[
 \begin{split}
 \tfrac l2\,\mathrm t_P\log(PW^*WP|_P)
       &\ge\sum_i m_i\,\mathrm t\log|W_i|
           -T(a-b)-\tfrac a2\log L
           +\tfrac12\mathrm t\log(C^*C+e^{-4T}I_b).
 \end{split}                                                       \tag{5}
\]
The last logarithm has trace bounded below by \(-o(T)\) for this fixed test since \(C\) is bounded injective.
This follows by dividing the integrand by \(T\) and using bounded convergence on the positive spectrum.
For finite full logarithm on the domain there is a constant lower bound.
This proves both estimates when \(m_i/l=c_i\).
In general \(|\mathrm t\log|W_i||\le n_i T\), so the lower limit of the infimum of \(F(W)/T\) in (4) is at least \(-2(p-b/l)\).
Take the prescriptions from below so that \(b/l\to p\).
The case \(p=0\) holds directly.

### Balancing

Apply the [descent of C1569](Yin_C_A1569_v1.md#descent) with block entries, taking
\[
                 H_i=c_i I_{n_i}-J_i^*[WP]J_i.
\]
Indeed, for \(W(t)=e^{tH}W\) the derivative of the volume term is \(\mathrm t(H[W(t)P])\), with second derivative at most \(2\mathrm t(H^2)\).
The derivative of the subtracted term is constant at \(\sum_i c_i\mathrm t(H_i)\).
The step of length \(1/2\) therefore drops \(F\) by at least \(\mathrm t(H^2)/4\).
The same growth bound on both norms and (4) give (1) along a subsequence.
The block unitary on the left in the polar decomposition of each \(W\) may again be removed because the target in each block is scalar.

## Current assessment

[Selected decision](#decision-reviewed-block-balancing)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:04 |
| status | open |
| reason | The block test and the logarithmic comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of balancing, rank inequalities and free tests, discrete coefficient restriction and both loss estimates. |
| argument | [Argument](#argument) | Projection ranks, rectangular free pencil, logarithmic comparison (5) and descent. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Kernel rank of the free Haar pencil and the discrete coefficient restriction. |
| dependency | [C1569](Yin_C_A1569_v1.md#decision-initial) | Bounded logarithmic volume identity and descent computation. |

### Decision reviewed-block-balancing

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:18 |
| status | proved |
| reason | I accept the rectangular free pencil test and the change of basis argument, including prescriptions reached by limits from below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of balancing, rank inequalities and free tests, discrete coefficient restriction and both loss estimates. |
| argument | [Argument](#argument) | Projection ranks, rectangular free pencil, logarithmic comparison (5) and descent. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Kernel rank of the free Haar pencil and the discrete coefficient restriction. |
| dependency | [C1569](Yin_C_A1569_v1.md#decision-reviewed-common-coordinates) | Bounded logarithmic volume identity and descent computation. |
| review | [R1530](../audits/reviews/Yin_R_A1530_v1.md#finding) | Independent inspection of the full equivalence, discrete coefficient test, endpoints and both volume estimates. |

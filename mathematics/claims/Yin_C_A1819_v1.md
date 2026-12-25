---
author: Yin
---

# The outer Brown radius of a free pencil from its covariance

For coefficients in an arbitrary tracial von Neumann algebra assume the covariance map is selfadjoint on the trace Hilbert space.
Then the Brown measure reaches the square root of the norm of that map.
The same is true without selfadjointness for finite matrix coefficients, using the spectral radius.
The letters can be free Haar unitaries, free circular elements or any free mixture of the two kinds.
In both cases we give lower bounds for the potential inside the outer circle.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the single letter comparison of C1814](Yin_C_A1814_v1.md#the-shifts-in-a-single-replacement).
For comparison see [C1710](Yin_C_A1710_v1.md#statement) for the determinant at the critical radius in finite dimensions and [Haagerup and Larsen, Theorem 4.4](../audits/literature/HL00/readme.md) for a scalar R-diagonal Brown law.
No scalar R-diagonality of the pencils is required.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
For \(a_i\in M,\ 1\le i\le d\), put
\[
  D=\sum_i a_i\otimes v_i,\qquad
  \eta(X)=\sum_i a_i X a_i^*,\qquad \eta^*(X)=\sum_i a_i^* X a_i .
\]
In the second factor the \(v_i\) are freely independent, each a Haar unitary or a standard circular element of second moment one in absolute value.
Use the product state, still denoted by \(\tau\).
Write \(C\) for the all-circular choice, \(H\) for the all-Haar choice and \(\mu_D\) for the Brown probability.
The logarithms below count kernels at \(-\infty\).

For every \(b\in M,\ s\ge0\), define
\(F_s(D,b)=\tfrac12\tau\log(s^2I+(D-b)^*(D-b))\).
Then
\[
           F_s(H,b)\ \ge\ F_s(D,b)\ \ge\ F_s(C,b).                    \tag{1}
\]
The Brown measures are rotation invariant.
For \(r>0\) put
\[
        U_D(r)=F_0(D,rI)=\log r+
                        \int_{|z|>r}\log(|z|/r)\,d\mu_D(z).
\]
Let \(\lambda\) be the spectral radius of \(\eta\) on \(L^2(M,\tau)\).
Then \(U_D(r)=\log r\) for \(r\ge\sqrt\lambda,\ r>0\).
If **either** \(\eta=\eta^*\) **or** \(M=M_n(\mathbb C)\), we have the exact radius
\[
         \boxed{\quad\max\{|z|: z\in\operatorname{supp}\mu_D\}
                         =\sqrt\lambda.\quad}                        \tag{2}
\]
Here \(\eta=\eta^*\) includes lists invariant under adjoints up to phases and permutation.

For a quantitative form take \(\lambda>0\).
For \(u>0\) the following functions are lower bounds on \(\mu_C\{|z|>u\}\).
Each gives the stated bound on every pencil by
\[
                    U_D(r)-\log r\ \ge\ \int_r^\infty L(u)\,\frac{du}{u}.
                                                                       \tag{3}
\]
* For \(\eta=\eta^*\), use any selfadjoint contraction \(X\in M\) and
\[
     L(u)=\frac{(\tau(X\eta(X))-u^2\tau(X^2))_+}{4\|\eta(I)\|}.
\]
* For \(M=M_n(\mathbb C)\) use \(L(u)=(1-u^2/\lambda)_+/n\).

## Argument

### Adding a constant term to the comparison

We may replace \(D-b\) in singular law by \(D-b\otimes v_0\) with \(v_0\) an extra free Haar unitary.
Indeed the list \((v_0^*v_i)_i\) has the original joint law.
For Haar letters alone this follows by change of free basis.
For a direct verification with circulars, approximate each circular in moments by \(N^{-1/2}\) times a sum of \(N\) fresh free Haar generators, with disjoint lists.
In a fixed star moment of these sums, indices occurring only once give zero, and patterns with fewer than half as many distinct indices as occurrences vanish in the limit by the normalization.
For pair patterns, reduction to the identity requires and suffices that the pairs are noncrossing with equal labels and opposite exponents.
Each such pattern has limiting weight one.
These are exactly the [standard circular pairings](../audits/literature/NS06/Yin_U003.md#inspected-passages).
The joint moments with the unchanged free Haar letters, including \(v_0\), converge as well, by freeness and successive centering of alternating products.
The free basis argument at finite \(N\) thus proves the assertion.
Left multiply by \(v_0^*\) in the second factor and use moment determination for bounded operators.

We can now apply the one-letter proof of [C1814 (1)](Yin_C_A1814_v1.md#the-shifts-in-a-single-replacement) with parameter zero, keeping the added letter and any other letters unchanged.
The sign symmetry required there holds for the whole remaining list.
This proves (1) at \(s>0\) by using \(t=s^{-2}\) and adding \(\log s\) after dividing by two.
Monotone convergence proves it at \(s=0\).

### An exterior upper bound

Common phase rotation preserves the law and thus the Brown measure by the [Brown potential formula of Haagerup and Schultz](../audits/literature/HS07/Yin_U002.md#hs07-u002).
Averaging that formula on the circle gives the expression for \(U_D\), by the mean \(\log\max(r,|z|)\) of \(\log|z-r e^{i\theta}|\).
This follows from the power series inside the unit disk and the integrable logarithm at equality as in [C1748](Yin_C_A1748_v1.md#argument).
The positive parts are integrable by the Brown formula's logarithmic moment condition.

For \(m\ge1\) the positive words of length \(m\) in the \(v_i\) are orthonormal and have mean zero, by free reduction with the finite sums above and passage to the limit.
Hence
\[
  \tau((D^m)^*D^m)=\tau(\eta^m(I)).
\]
By factoring \(D^m-r^m I\), using phase symmetry and [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), then scalar Jensen,
\[
  2m (U_D(r)-\log r)
     =\tau\log|I-D^m/r^m|^2
     \le\log(1+\|\eta^m\|_{2\to2}/r^{2m}).
\]
The right side divided by \(m\) tends to zero when \(r^2\ge\lambda\) by the spectral radius formula.
Thus the required exterior equality holds.

### The two inverse diagonal entries for circulars

It remains to show that \(U_C(r)>\log r\) when \(0<r^2<\lambda\) under either stated condition.
For \(s,r>0\) put
\[
 K=\begin{pmatrix}0&C\\ C^*&0\end{pmatrix},\qquad
 Z=\begin{pmatrix}isI&rI\\rI&isI\end{pmatrix},
 \qquad L=E((Z-K)^{-1})
\]
with \(E\) tracing the second tensor factor.
The circular pairings give
\[
  (Z-\Sigma(L))L=I,\qquad
            \Sigma(Y)={\rm diag}\big(\eta(Y_{22}),\eta^*(Y_{11})\big).     \tag{4}
\]
Indeed \(\Sigma(Y)=E(KYK)\) for \(Y\in M_2(M)\).
For \(s>\|K\|\), expand at \(Z^{-1}\) and pair the first occurrence of \(K\) in \(E(K(Z-K)^{-1})\).
The enclosed resolvent strings are summed inside \(\Sigma\), and the strings after the matched letter give a final \(L\) by noncrossing.
The expansions can first be summed for sufficiently large \(s\), where the exponential bounds on the number of pairings and on the coefficient products ensure absolute convergence of the paired expansion.
This proves (4) there and hence throughout \(s>0\) by real analyticity.
In particular if \(\eta=\eta^*\), the two diagonal entries of \(L\) coincide.
In the pairing expansion the matrix \(Z^{-1}\) and the operation \(\Sigma\) are then invariant and equivariant respectively under exchanging the two coordinates, and analyticity again applies.

Write \(L_{11}=-iG,\ L_{22}=-iV\), where \(G,V>0\) by the diagonal blocks of the inverse before expectation.
Put
\[
 A=sI+\eta(V),\qquad B=sI+\eta^*(G),\qquad
 P=r^2(r^2 I+A^{1/2} B A^{1/2})^{-1}.
\]
Thus \(0<P<I\), and inversion in (4) gives
\[
 V=(B+r^2 A^{-1})^{-1}=r^{-2} A^{1/2}P A^{1/2},\qquad
 L_{12}=r A^{-1} V,\qquad L_{21}=r V A^{-1}.
\]
In particular
\[
             r\frac{\partial}{\partial r}F_s(C,rI)=\tau(P).             \tag{5}
\]
Indeed \(F_s\) is half the summed real traced logarithm of \(Z-K\), by the two Gram products.
The [traced derivative of C1808](Yin_C_A1808_v1.md#cancellation-in-the-traced-logarithm) thus gives the real trace of the average of the off-diagonal entries of \(L\) for the radial derivative.

### A bound for the deficit in (5)

We show \(1-\tau(P)\ge L(r)\) in the two cases, writing \(L(r)\) for the scalar bound of (3).
First suppose \(M=M_n(\mathbb C)\), with normalized trace.
If \(p>0\) is the smallest eigenvalue of \(P\), then
\[
                   \eta(V)\le A\le(r^2/p)V .
\]
This implies \(\lambda\le r^2/p\).
In fact iterating on a positive invertible majorant of both signs of a selfadjoint input gives an operator norm bound by a fixed constant times \((r^2/p)^j\) after \(j\) steps.
Split arbitrary inputs into real and imaginary parts and use equivalence of norms in finite dimensions.
Thus \(1-\tau(P)\ge (1-p)/n\ge (1-r^2/\lambda)/n\), as required.

Now suppose \(\eta=\eta^*\).
Then \(G=V,\ A=B\), and \(P,A,V\) commute with one another.
Put \(W=P^{1/4}\) and
\[
                 \Psi(X)= W\eta(W X W) W .
\]
This is selfadjoint on the trace Hilbert space and preserves the positive cone.
It has
\[
    \Psi(W^{-1} V W^{-1})=W(A-sI)W\le r^2 W^{-1} V W^{-1}
\]
by \(V=r^{-2} AP\).
Hence \(\|\Psi\|_{2\to2}\le r^2\).
Indeed the same order comparison bounds \(\|\Psi^j(X)\|\) by a constant depending on the bounded input and the fixed majorant times \(r^{2j}\).
Its square norm is no larger, so the spectral measure of \(\Psi\) on each bounded vector is supported in \([-r^2,r^2]\) by its even moments.
Such vectors are dense.

For a selfadjoint contraction \(X\) put \(Y=W X W\).
Then \(\|X-Y\|_1\le 2\tau(I-W)\le 2\tau(I-P)\) in trace norm, by expanding the difference.
Since \(\|\eta(X)\|,\|\eta(Y)\|\le\|\eta(I)\|\), we obtain
\[
  \tau(X\eta(X))
       \le \tau(X\Psi(X))+4\|\eta(I)\|\tau(I-P)
       \le r^2\tau(X^2)+4\|\eta(I)\|\tau(I-P).
\]
Here \(\tau(X\Psi(X))=\tau(Y\eta(Y))\) and selfadjointness permits placing the difference in the first slot in both error terms.
This proves the second deficit estimate.

Integrate (5) between \(a,b\) with \(0<a<b\), subtracting the change of \(\log r\).
Let \(s\downarrow0\) at both endpoints by monotone convergence.
This gives
\[
       (U_C(a)-\log a)-(U_C(b)-\log b)\ge\int_a^b L(u)\,\frac{du}{u}.
\]
The right derivative of \(U_C(a)-\log a\) in \(\log a\) equals \(-\mu_C\{|z|>a\}\) by the radial formula, even with mass on the circle.
Letting \(b\downarrow a\) after division by \(\log(b/a)\) proves the stated tail bound by continuity of \(L(u)\).
The exterior equality and (1) prove (3).

Finally when \(\eta=\eta^*\) the supremum of
\(\tau(X\eta(X))/\tau(X^2)\) over nonzero selfadjoint contractions is \(\lambda\).
By selfadjointness the absolute Rayleigh quotients on the dense bounded inputs give the norm, and splitting into selfadjoint real and imaginary parts gives the same supremum by trace symmetry.
For selfadjoint \(X\) positivity gives
\[
           |\tau(X\eta(X))|\le \tau(|X|\eta(|X|))
\]
by expanding with the two positive parts and using nonnegativity of each pairing.
Rescale to contractions.
Thus every \(r^2<\lambda\) admits a lower bound strictly positive near \(r>0\), as also holds immediately in the matrix case.
The radial formula and (3) finish (2), including radius zero by the exterior result.

## Current assessment

[Selected decision](#decision-reviewed-outer-radius)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:06 |
| status | open |
| reason | The shifted comparisons and both radius arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Shift comparison, exact outer Brown radius for selfadjoint covariance or matrix coefficients, and quantitative interior bounds. |
| argument | [Argument](#argument) | Compare with circular letters at a shifted argument, compute the radial derivative and use an order inequality for the covariance with a trace correction. |
| dependency | [C1814](Yin_C_A1814_v1.md#decision-reviewed-haar-circular) | One-letter comparison at zero enlargement. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Traced logarithm derivative. |
| dependency | [NS06 U003](../audits/literature/NS06/Yin_U003.md#inspected-passages) | Circular pairings, including normalization. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown probability and potential formula for bounded operators. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded factors. |
| support | [C1748](Yin_C_A1748_v1.md#argument) | Circular means of scalar logarithms. |
| support | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Critical radius in the finite matrix case. |
| support | [HL00](../audits/literature/HL00/readme.md) | Theorem 4.4 for comparison only. |

### Decision reviewed-outer-radius

| Field | Value |
| --- | --- |
| date | 2026-12-25T01:10 |
| status | proved |
| reason | I accept the proof. Shifting by a free letter preserves the comparison and the circular equation bounds the radial deficit. Powers give the reverse radius bound, including the boundary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Shift comparison, exact outer Brown radius for selfadjoint covariance or matrix coefficients, and quantitative interior bounds. |
| argument | [Argument](#argument) | Compare with circular letters at a shifted argument, compute the radial derivative and use an order inequality for the covariance with a trace correction. |
| dependency | [C1814](Yin_C_A1814_v1.md#decision-reviewed-haar-circular) | One-letter comparison at zero enlargement. |
| dependency | [C1808](Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Traced logarithm derivative. |
| dependency | [NS06 U003](../audits/literature/NS06/Yin_U003.md#inspected-passages) | Circular pairings, including normalization. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown probability and potential formula for bounded operators. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded factors. |
| support | [C1748](Yin_C_A1748_v1.md#argument) | Circular means of scalar logarithms. |
| support | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Critical radius in the finite matrix case. |
| support | [HL00](../audits/literature/HL00/readme.md) | Theorem 4.4 for comparison only. |
| review | [R1782](../audits/reviews/Yin_R_A1782_v1.md#finding) | Independent review of the shifted comparison, both radius arguments, quantitative scope and cited interfaces. |

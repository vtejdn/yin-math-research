---
author: Yin
---
# A rank-preserving square test for rectangular substitutions over a group

An independent Haar copy of a rectangular polynomial provides a square test on a fixed corner.
The test matrices before passing to the corner are integral whenever the polynomial is integral.
This gives a quantitative nonnormal substitution theorem over every coefficient group satisfying the determinant inequality, without a common rank denominator.
Neither end of the polynomial needs to have maximal rank.

I obtained the construction on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1514](Yin_C_A1514_v1.md#statement) for the limit of singular sections and [C1512](Yin_C_A1512_v1.md#statement) for the ranks.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state and \(P(z)\) an \(m\)-by-\(k\) polynomial with bounded coefficients in \(M\), of degree at most \(d\ge1\).
Use summed traces on matrices and the omitted-zero logarithm \(\mathcal P\).
Write
\[
           \rho=\max_{z\in\mathbb C}\operatorname{rk}P(z)>0 .
\]
The case of zero rank is identically zero and can be set aside.
Use an independent tensor factor containing a variable \(T\) with
\[
          \sigma\log^+|T|<\infty,\qquad
          \ell(T)>-\infty,\qquad c=c_0(T)<\infty
\]
where \(\sigma\) is the tracial state of that factor, \(\ell\) is the full logarithm, and \(c_0\) is [C1513 (1)](Yin_C_A1513_v1.md#statement).

### A general test

In a finite tracial enlargement of \(M\) with extending trace let \(A\) be a bounded \(m\)-by-\(k\) matrix of rank \(\rho\).
Use \(T\) independently of the entire enlargement.
Suppose
\[
                  B(z)=A^*P(z)A^*
               \quad\text{has maximum scalar rank }\rho .
\]
Write \(W_n=(B_{i-j})_{0\le i,j<n}\) for its lower triangular sections, using its coefficients and zeros outside the degree interval.
Assume
\[
             L_*=\limsup_n\mathcal P(W_n)/n>-\infty .
\]
Then \(a=\lim_n(n\rho-\operatorname{rk}W_n)\) exists in \([0,d\rho]\), \(\mathcal P(A)>-\infty\), and
\[
 \operatorname{rk}P(T)=\rho,\qquad
 \mathcal P(P(T))\ge L_*+a\ell(T)-(d\rho-a)c-2\mathcal P(A).         \tag{1}
\]
The choice \(A=P(u)\) for an independent Haar coordinate \(u\) always meets both rank requirements.

### Group coefficients

Let \(H\) be any discrete group satisfying \(\mathcal P_H(X)\ge0\) for all square integral group matrices.
Use left convolution and take \(P(z)\) with coefficients \(P_j\) over \(\mathbb ZH\).
Put \(M_0=\max(1,\sum_j\|P_j\|)\).
Then with \(A=P(u)\) as above, \(\operatorname{rk}P(T)=\rho\) and
\[
 \begin{split}
 \mathcal P(P(T))&\ge -2\mathcal P_{H\times\mathbb Z}(P(u))
                                  -d\rho\max\{c,-\ell(T)\}\\
                 &\ge -2\rho\log M_0-d\rho\max\{c,-\ell(T)\}.         \tag{2}
 \end{split}
\]
If a square submatrix of size \(\rho\) has full rank at some scalar point, the first term on the right in each bound can be removed.
This last hypothesis holds, in particular, when the rational division closure of \(\mathbb QH\) in the affiliated algebra is a division ring.

## Argument

### Choosing the square corner

Let \(A=V|A|\) and put \(e=V^*V,\ f=VV^*\).
The matrix \(B(z)\) maps \(f\) into \(e\) and vanishes on \(1-f\).
The square polynomial
\[
                 D(z)=B(z)V=|A|V^*P(z)e|A|
\]
in the corner \(e\) of trace \(\rho\) has the same ranks and positive singular laws as \(B(z)\).
The same is true on all the sections and after tensor substitution, since the partial isometry identifies the two support spaces.
In particular the section hypotheses apply to \(D\), including the use of inherited trace, and \(D\) has full generic rank in that corner.
By [C1514](Yin_C_A1514_v1.md#statement), \(a\) exists and
\[
                     \ell_e(D(T))\ge L_*+a\ell(T)-(d\rho-a)c .
\]
All three factors of \(D(T)\) in the corner belong to the logarithmic ring.
Multiplicativity gives
\[
                \ell_e(D(T))=2\mathcal P(A)+\ell_e(V^*P(T)e).
\]
Since the left side is finite, both terms on the right are finite.
In particular \(\operatorname{rk}P(T)\ge\rho\), and the reverse bound follows by [C1512](Yin_C_A1512_v1.md#translation-and-scalar-interpolation).
The singular comparison under compression from [C1513](Yin_C_A1513_v1.md#compression-to-the-tested-rank) thus gives \(\mathcal P(P(T))\ge\ell_e(V^*P(T)e)\), proving (1).

For \(A=P(u)\) use the enlargement \(M\bar\otimes L^\infty(\mathbb T)\) with Haar probability.
Its rank is \(\rho\) by C1512.
The variable \(u\) belongs to the center of this enlargement, so it commutes with the coefficients of \(B(z)\), even though they now involve \(u\).
At that substitution \(B(u)=A^*AA^*\) has rank \(\rho\) by polar decomposition.
The universal upper bound for evaluation rank from C1512 shows that the maximum scalar rank of \(B(z)\) is at least \(\rho\), and factorization gives equality.

### Integrality of the sections

First the determinant inequality passes from \(H\) to \(H\times\mathbb Z\).
Indeed pad rectangular matrices by zeros, and multiply by a power of the central unitary to obtain a polynomial \(R\).
Substitute the cyclic shift of order \(n\), giving integral matrices over \(H\) with the trace divided by \(n\).
Their singular laws converge weakly to the Haar evaluation law by finite Fourier transformation and continuity.
Their ranks converge to the Haar rank as well.
To see this, compare the cyclic multiplication to the full coefficient multiplication of [C1512 (3)](Yin_C_A1512_v1.md#statement), padding by zero output rows.
Only the coefficients of degrees at least \(n\) have to be folded back modulo \(n\).
The rank of the difference is bounded by the degree times the number of output rows, independently of \(n\).
The conclusion follows from (2) and (3) there.
For every \(\epsilon\in(0,1)\) integrate the bounded continuous cutoff \(\log\max(t,\epsilon)\) on the common bounded spectral interval and subtract the kernel mass times \(\log\epsilon\).
The result is nonnegative on the cyclic models, hence also for the Haar evaluation.
Decreasing \(\epsilon\) to zero proves the assertion.

For \(A=P(u)\) all the sections \(W_n\) are integral over \(H\times\mathbb Z\), since the coefficient formula only uses finite sums, products and adjoints.
Thus \(L_*\ge0\), and (2) follows from (1), \(0\le a\le d\rho\) and \(\|P(u)\|\le M_0\).
If a square submatrix of size \(\rho\) has maximal rank, choose \(A\) to be the integral partial permutation from its selected columns to its selected rows.
In this case \(A^*P(z)A^*\) has that square submatrix up to zero padding and permutations, \(\mathcal P(A)=0\), and the sections are integral over \(H\) itself.

Finally suppose that the rational division closure is a division ring.
At each rational scalar point elimination over this division ring computes the affiliated rank, since all invertible operations remain invertible in the affiliated algebra and an identity block has its ordinary integer size as rank.
The rank at real points is lower semicontinuous by convergence in measure.
A real point of rank \(\rho\) exists by C1512 applied with Lebesgue probability on an interval.
Nearby rational ranks, being integers at most \(\rho\), must therefore reach \(\rho\).
An invertible submatrix of that size exists there by elimination over the division ring.
This proves the final assertion.

## Current assessment

[Selected decision](#decision-reviewed-square-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:26 |
| status | open |
| reason | The reduction to a square corner, the integral comparison and rank claims await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Square test for rectangular substitutions, an integral realization with a Haar copy and uniform lower bounds over determinant-inequality groups. |
| argument | [Argument](#argument) | Use the adjoint of the independent copy on both sides, identify the two support corners and use the singular section bound with integral cyclic approximations. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Scalar rank, Haar evaluation and polynomial multiplication bounds. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Definition of the cost and comparison with a rank-preserving compression. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Substitution bound from the lower triangular sections on the square corner. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity on the support. |

### Decision reviewed-square-test

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:30 |
| status | proved |
| reason | I accept the proof. The two outside factors give exactly twice the logarithm on the support. I checked the normal cyclic case of Schick and added its attribution below as requested in R1474. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Square test for rectangular substitutions, an integral realization with a Haar copy and uniform lower bounds over determinant-inequality groups. |
| argument | [Argument](#argument) | Use the adjoint of the independent copy on both sides, identify the two support corners and use the singular section bound with integral cyclic approximations. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Scalar rank, Haar evaluation and polynomial multiplication bounds. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Definition of the cost and comparison with a rank-preserving compression. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Substitution bound from the lower triangular sections on the square corner. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity on the support. |
| support | [Schick, Definition 1.18 and Theorem 1.21](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Attribution for the passage to the direct product with the integers in the argument. The positive square doubles the omitted-zero logarithm. The proof here uses cyclic sections directly. |
| support | [Schick, erratum](../literature/pdf/Sch01--arxiv-v2.pdf#page=27) | The subgroup is normal with amenable quotient as required by the correction. |
| review | [R1474](../audits/reviews/Yin_R_A1474_v1.md#finding) | Independent review of both estimates, the rank-preserving test, group cases and the previously missing attribution. |

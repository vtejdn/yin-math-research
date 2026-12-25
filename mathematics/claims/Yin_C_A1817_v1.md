---
author: Yin
---

# A variational formula for free Haar pencils in the coefficient algebra

The whole singular law of a free Haar pencil can be obtained by minimizing a sum of two functions of its coefficients.
Each function uses only positive trials in the coefficient algebra.
For positive coefficients one maximization suffices.
At zero this gives an exact formula on the joint support, with a lower bound involving the individual normalized coefficients.

I obtained the formulas on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the product formula of C1816](Yin_C_A1816_v1.md#statement).
Here the common base consists of the diagonal blocks, one per free letter.

## Statement

Let \(M\) be a von Neumann algebra with a faithful normal finite trace \(\tau\).
Use the product with the group trace on the free group of rank \(d\ge1\) and the summed trace on matrix diagonals.
Let \(u_i\) be the regular free generators.
Write \(\ell=\tau\log\) on bounded positive elements including the kernel at \(-\infty\), and \(\mathcal P\) for the integral of the logarithm on positive singular values omitting the kernel.
Take \(a_i=x_i y_i^*\) with \(x_i,y_i\in M\) and put \(H=\sum_i a_i\otimes u_i\).
For \(s>0\) set
\[
  D_s(x)=\sup_{G_i>0}
     \left\{\ell\left(s I+\sum_i x_i G_i x_i^*\right)
                      -\tfrac12\sum_i\ell(I+G_i^2)\right\},
\]
with all trials positive boundedly invertible in \(M\).
Then
\[
       \ell(s^2 I+H^* H)
          =\inf_{B_i>0}\{D_s((x_i B_i^{-1/2})_i)
                           +D_s((y_i B_i^{1/2})_i)\}.                  \tag{1}
\]
In particular for \(a_i=x_i x_i^*\) this equals \(2D_s(x)\).
The formulas apply with \(M=M_n(\mathcal N(J))\) for any discrete group \(J\), so optimization on the coefficient side suffices for the pencil on \(J\times F_d\).
When the inputs have bounded norms, knowing all these values determines the singular measure by the power series at \(s=\infty\).

### Positive coefficients at zero

Suppose \(a_i=x_i x_i^*\) and set \(S=\sum_i a_i\), \(e=\mathbf1_{(0,\infty)}(S)\).
Write \(\ell_e\) for the full logarithm on this corner with restricted trace.
Both supports of \(H\) equal \(e\otimes1\), and
\[
  \mathcal P(H)=\sup_{G_i>0}\left\{
       \ell_e\left(\sum_i x_i G_i x_i^*\right)
                       -\tfrac12\sum_i\ell(I+G_i^2)\right\}.             \tag{2}
\]
To state the bounds factor \(x_i=S^{1/2} z_i\) with \(e z_i=z_i\) and \(\sum_i z_i z_i^*=e\).
Thus \(b_i=z_i^* z_i\) are positive contractions.
With \(h(v)=-v\log v-(1-v)\log(1-v)\), continuous at both endpoints,
\[
   \ell_e(S)-\tfrac12\sum_i\tau h(b_i)
            \ \le\ \mathcal P(H)\ \le\ \ell_e(S).                       \tag{3}
\]
The bounds allow \(-\infty\).
In particular determinant class for the positive pencil is equivalent to determinant class for \(S\).
If \(n=\tau(e)>0\) and \(R=\sum_i \tau(\mathbf1_{(0,\infty)}(a_i))\), the loss in (3) is at most \(\tfrac12 R h(n/R)\).
Zero corners have zero logarithm in the restricted trace.

## Argument

### Diagonal amalgamation

Let \(X=(x_i)_i,\ Y=(y_i)_i\) be rows, \(U={\rm diag}(u_i)\).
Suppress tensor identities.
In \(M_d(M\bar\otimes\mathcal N(F_d))\) use the base \(\mathcal B\) of diagonal matrices with entries in \(M\), with expectation tracing the free factor and keeping the diagonal.
Then \(M_d(M)\) and \(U M_d(M) U^*\) are free over \(\mathcal B\).
Indeed the centered elements on each side come from matrices with zero diagonal.
Every term contributing to a diagonal entry of a centered alternating product with a conjugated factor has a nonempty reduced free word.
Each conjugated factor gives \(u_i u_j^*\) with \(i\ne j\), and each intervening unconjugated factor forces different adjacent indices as well.
A single centered unconjugated factor already has zero expectation.
The two copies of any matrix have identical base-valued law because \(U\) commutes with the base and conjugation preserves the expectation.

Put \(P=s^{-1}X^*X,\ Q=s^{-1} UY^*Y U^*\).
Then
\[
  \ell(s^2 I+H^*H)-2\tau(I)\log s=\ell(I_d+P^{1/2} Q P^{1/2})
\]
by interchanging the Gram products and using \(H=XUY^*\).
Apply [C1816 (3)](Yin_C_A1816_v1.md#statement) with \(B={\rm diag}(B_i)\) and its trial formula (1).
The first \(m\)-term becomes
\(D_s((x_i B_i^{-1/2})_i)-\tau(I)\log s\) by the same Gram interchange.
The second gives the term for \(y_i B_i^{1/2}\) with the same subtraction, since conjugation by \(U\) leaves all diagonal trials fixed.
This proves (1), including attainment at \(B=I_d\) when the two rows agree by the identical law case.

### Removing the kernel and the regularization

Polar decomposition of the row \(X\) gives the asserted row \(Z=(z_i)_i\) with \(ZZ^*=e\).
We can assume \(e\ne0\), since for \(e=0\) the penalty in (2) tends to zero at scalar trials decreasing to zero.
First use \(T=\sum_i z_i z_i^*\otimes u_i\), supported on \(e\) on both sides.
This is a contraction by \(T=ZUZ^*\).
The positive case of (1) gives
\[
  \tfrac12\ell_e(s^2 e+T^*T)=
     \sup_{G_i>0}\left\{\ell_e\left(s e+\sum_i z_i G_i z_i^*\right)
                         -\tfrac12\sum_i\ell(I+G_i^2)\right\}.        \tag{4}
\]
Indeed the complementary corner contributes the same \(\tau(I-e)\log s\) on both sides before restriction.
Taking all \(G_i=I\) bounds the right side below uniformly as \(s\downarrow0\).
Thus \(T\) has both supports \(e\) and finite logarithm there.

For \(0<\delta<1\) raising each \(G_i\) to at least \(\delta I\) by spectral calculus costs at most \(d\tau(I)\log(1+\delta^2)/2\) in (4), since it only increases the first term.
For these trials \(\sum_i z_i G_i z_i^*\ge\delta e\), so omitting \(s e\) costs at most \(\tau(e)\log(1+s/\delta)\).
Taking first \(s\downarrow0\) and then \(\delta\downarrow0\) proves (2) for the normalized row.
Now \(H=S^{1/2}T S^{1/2}\) in that corner.
Each factor there is injective with dense range, so the product has those same properties.
By [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation),
\(\mathcal P(H)=\ell_e(S)+\mathcal P(T)\), including when \(\ell_e(S)=-\infty\).
The same congruence adds \(\ell_e(S)\) to the first logarithm of each trial in the normalized formula.
This proves (2) and the upper bound in (3).

### The cost at the normalized row

For \(G={\rm diag}(G_i)>0\) the coisometry of \(Z\) onto \(e\) gives
\[
             \ell_e(ZGZ^*)\ge \tau(Z(\log G)Z^*)
                                   =\sum_i\tau(b_i\log G_i).
\]
Indeed compression to \(Z^*Z\) of the inverse of \(G+tI\) dominates the inverse of the compression by the Schur complement.
Transport by \(Z\) and integrate the difference from \((1+t)^{-1}\) with the sign giving the logarithm.
Take \(G_i\) to be the function \(\sqrt{v/(1-v)}\) of \(b_i\) clipped to \([\delta,\delta^{-1}]\), with the corresponding endpoint values.
For each \(0\le v\le1\) this maximizes
\(v\log g-\tfrac12\log(1+g^2)\) in the clipped interval by differentiation.
The maximum increases to \(-h(v)/2\) as \(\delta\downarrow0\).
Thus the normalized formula proves the lower bound in (3).
Finally the support of \(b_i\) has trace \(r(a_i)\), with \(r\) taken in the given trace, since \(S^{1/2}\) is injective on the range of \(z_i\).
Apply concavity of \(h\) to the sum of the spectral measures of \(b_i\) restricted to their supports.
This measure has mass \(R\) and first moment \(\sum_i\tau(z_i z_i^*)=n\), proving the last bound.

## Current assessment

[Selected decision](#decision-reviewed-haar-variational)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:53 |
| status | open |
| reason | The diagonal construction, exact limits and entropy estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Variational formulas for the singular law and for the omitted-zero determinant with positive coefficients, and entropy bounds. |
| argument | [Argument](#argument) | Use diagonal conjugation, the positive product infimum, normalization on the range of a row and compression of the logarithm. |
| dependency | [C1816](Yin_C_A1816_v1.md#decision-initial) | Formula (3), trial representation (1) and identical law case. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity on the support. |

### Decision reviewed-haar-variational

| Field | Value |
| --- | --- |
| date | 2026-12-25T00:57 |
| status | proved |
| reason | I accept the proof. Diagonal conjugation supplies the required freeness, and clipping after row normalization permits exact removal of the regularization on the common support. Compression gives the entropy loss. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Variational formulas for the singular law and for the omitted-zero determinant with positive coefficients, and entropy bounds. |
| argument | [Argument](#argument) | Use diagonal conjugation, the positive product infimum, normalization on the range of a row and compression of the logarithm. |
| dependency | [C1816](Yin_C_A1816_v1.md#decision-reviewed-general-base) | Formula (3), trial representation (1) and identical law case. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity on the support. |
| review | [R1780](../audits/reviews/Yin_R_A1780_v1.md#finding) | Independent review of the full statement, both variational formulas, kernels, entropy bounds and cited interfaces. |

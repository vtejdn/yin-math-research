---
author: Yin
---

# Testing square integrability and every higher inverse moment using the two summands separately

For a square sum \(T=A+B\) on a free product, a system of finite matrix conditions over the two separate factors detects whether \(T^{-1}\) is square integrable.
At any solution of the system, the two factor matrices determine the entire small singular tail of \(T\) up to constants, even for moments above order two.
They also give the logarithmic determinant with an explicit finite-dimensional correction.

I obtained the test for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The constants in the test are variables.
The proof of necessity uses the two inverse domains in [C1706](Yin_C_A1706_v1.md#statement).
Sufficiency starts with just the individual factor data.

## Statement

Take \(A\in M_n(LG),\ B\in M_n(LH)\) for discrete groups \(G,H\), and set \(T=A+B\) on \(\Gamma=G*H\).
Use the respective group traces \(\tau\), their sums on matrix diagonals \(\mathrm t\), and the entrywise trace \(E\) with values in \(M_n(\mathbb C)\).
Write \(N_F(x)=\mathrm t\mathbf1_{[0,x]}(|F|)\) and \(\ell(F)=\mathrm t\log |F|\).

The operator \(T\) is injective with \(T^{-1}\in M_n(L^2(L\Gamma))\) if and only if there are constant \(n\)-square matrices \(X,Y,Z,W\) satisfying the following conditions.

1. The constant matrix \(P\) is invertible, and the respective factor matrices \(M,N\) are injective, where
   \[
       P=\begin{pmatrix}X&Z\\Y&-W\end{pmatrix},
               \qquad M=AX+Y,\qquad N=BZ+W .
   \]
2. In their respective factors the following two matrices have square integrable entries and \(Ea=Eb=0\).
   \[
                  a=M^{-1}(W-AZ),\qquad b=N^{-1}(Y-BX).
   \]
3. With \(\Phi_a(c)=E(a^* c a),\ \Phi_b(c)=E(b^* c b)\) on constant matrices,
   \[
                          \rho(\Phi_b\Phi_a)<1                      \tag{1}
   \]
   for the ordinary spectral radius on the space of dimension \(n^2\).

For **every** such choice \(M^{-1},N^{-1}\) are square integrable and
\[
                        \ell(T)=\ell(M)+\ell(N)-\log|\det P|.        \tag{2}
\]
There are \(C\ge1,\ x_0>0\) such that
\[
 C^{-1}\big(N_M(x/C)+N_N(x/C)\big)\le N_T(x)
      \le N_M(Cx)+N_N(Cx)\qquad(0<x\le x_0).                        \tag{3}
\]
In particular, for any \(2\le p\le\infty\), \(T\) is injective with inverse in \(L^p\) if and only if the three conditions hold for some choice with both \(M^{-1},N^{-1}\) in \(L^p\).
One can equivalently require both \(a,b\) in \(L^p\) for such a choice.
At \(p=\infty\) this tests bounded invertibility.
The existence conditions use no mixed moments of the two factors and have no restriction on the ranks occurring in the group algebras.

## Argument

### Testing convergence of the powers

For centered \(a,b\) as in condition 2, the alternating word formula of [C1708](Yin_C_A1708_v1.md#alternating-products) gives
\[
           \|(ab)^j\|_2^2=\operatorname{Tr}_n\big((\Phi_b\Phi_a)^j(I)\big).
\]
In fact the Fourier coefficient of an alternating product is the ordered product along the word.
Summing its adjoint times itself first over the leftmost syllable replaces the middle constant \(c\), initially \(I\), by the corresponding \(\Phi_a(c)\) or \(\Phi_b(c)\).
The series of squared norms therefore converges under (1), by finite-dimensional geometric decay with a possible polynomial factor.
Conversely if the series converges then \((\Phi_b\Phi_a)^j(I)\to0\) in norm by positivity.
Every selfadjoint contraction is between \(I\) and \(-I\), so positivity shows convergence of the powers to zero in map norm, treating real and imaginary parts separately.
This implies (1).

Suppose first \(T\) has a square integrable inverse.
By [C1706](Yin_C_A1706_v1.md#statement), \(r=s=n\) there, and the two isometries give constants as in conditions 1 and 2, with injectivity from [C1703](Yin_C_A1703_v1.md#statement).
Equation (4) of [C1707](Yin_C_A1707_v1.md#why-the-alternating-product-contributes-zero) gives the convergent series, proving necessity of (1).

### Inverting the block equations

Assume now only the three conditions.
In the affiliated ring put
\[
        F=\begin{pmatrix}I&-a\\-b&I\end{pmatrix},\qquad
                 K=\begin{pmatrix} A&I\\ B&-I\end{pmatrix}.
\]
The two defining equations give
\[
                     \operatorname{diag}(M,N) F=K P .               \tag{4}
\]
Since \(M[I\ \ -a]=[A\ \ I]P\) and \(N[-b\ \ I]=[B\ \ -I]P\), the identities
\[
       M^{-1}=[I\ \ -a]P^{-1}\binom0I,\qquad
       N^{-1}=[-b\ \ I]P^{-1}\binom0{-I}                            \tag{5}
\]
give square integrability.
By C1708 and (1), \(R=F^{-1}\) exists and is square integrable, given by the series in \(I-F\).
Put
\[
                [V\ \ U]=[X\ \ Z]R .
\]
Addition of the two block rows in (4) gives \(T[V\ \ U]=[M\ \ N]\).
In particular \(T\) has a right inverse and hence an affiliated inverse by finiteness.
Write \(\binom u{-v}=P^{-1}\binom0I\).
Then \(Xu=Zv,\ Yu+Wv=I\) give
\[
                     T^{-1}=V u+U v-Xu .                            \tag{6}
\]
Indeed multiplication by \(T\) gives \(Mu+Nv-TXu=I\).
This formula proves square integrability without multiplying two arbitrary square integrable factors.

For (2) use [multiplicativity on the logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), with summed traces as in C1707.
The logarithmic determinant of \(F\) equals that of \(I-ab\) by eliminating the lower right identity with shears, which have zero logarithmic determinant by conjugacy with their inverses.
The argument in [C1707 after (4)](Yin_C_A1707_v1.md#why-the-alternating-product-contributes-zero) uses only centered alternating letters and the summability proved above.
It gives \(\ell(I-ab)=0\).
Likewise the last block of \(K\) gives \(\ell(K)=\ell(T)\) by elimination.
Now (4) proves (2).

### Both spectral bounds for arbitrary solutions

Write \(m_L(t)=\mathrm t\mathbf1_{(t,\infty)}(|L|)\).
Recall that a bounded multiplier on either side costs at most its norm in this tail comparison, by comparing the quadratic forms on the input side for left multiplication and passing to adjoints for right multiplication.
Adding a bounded matrix shifts the threshold by at most its norm by the spectral subspace comparison.
By (6) and [C1708 (1)](Yin_C_A1708_v1.md#statement), for some \(c_1\ge1\) and all sufficiently large \(t\),
\[
         m_{T^{-1}}(c_1t)\le m_a(t)+m_b(t)
                 \le m_{M^{-1}}(t/c_2)+m_{N^{-1}}(t/c_2)
\]
where \(c_2=\max(1,\|W-AZ\|,\|Y-BX\|)\).
For an injective square matrix \(L\), \(m_{L^{-1}}(t)\) counts the singular values of \(L\) strictly below \(1/t\) by polar decomposition.
Taking \(t=1/(2c_1 x)\) proves the upper bound in (3) at sufficiently small \(x\), including the closed endpoint.

For the converse, the series for \(R\) shows that the columns of \(V\) have support only at the identity and at words ending in \(H\).
Indeed the first block column of each positive power of \(I-F\) ends in \(b\).
Similarly the columns of \(U\) are supported at the identity and on words ending in \(G\).
Since \(TV=M\) and \(TU=N\), these columns belong to the respective multiplicity spaces from [C1703](Yin_C_A1703_v1.md#solving-the-equation-off-the-subgroup).
The columns of each matrix are linearly independent by injectivity of \(M,N\), respectively.
The dimension of each space is \(n\), so each family is a basis.

It follows that \(M=M_0 D_1,\ N=N_0 D_2\), with \(M_0,N_0\) the matrices from orthonormal bases in C1703 and \(D_1,D_2\) invertible constant matrices.
Thus
\[
           N_M(x)\le N_{M_0}(\|D_1^{-1}\|x)
\]
by comparing the output Gram matrices, and the same holds for \(N\).
The lower count in [C1704 (2)](Yin_C_A1704_v1.md#statement) for each side gives the lower bound in (3) after increasing \(C\) to cover the sum.

Finally integrate (3) against \(x^{-p-1}\,dx\) near zero for finite \(p\), or test vanishing on a neighborhood for bounded inverses.
Equations (5) and the definitions in condition 2 transfer \(L^p\) membership between the two descriptions.
For \(p\ge2\) any inverse in \(L^p\) is already in \(L^2\), providing the constants by necessity.
This proves all the assertions.

## Current assessment

[Selected decision](#decision-reviewed-factor-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:27 |
| status | open |
| reason | Necessity, the reverse construction, exact determinant, all tail bounds including closed cutoffs and the gap endpoint await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessary and sufficient two-factor conditions for an inverse in every Lp from two through infinity, a finite positive map test, an exact logarithmic determinant identity and linear-scale tail comparisons for every solution. |
| argument | [Argument](#argument) | Use the alternating covariance series, factor a two by two block matrix, write the inverse linearly in the alternating resolvent and identify the columns with bases of the multiplicity spaces. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Multiplicity spaces, orthonormal bases and injectivity of the subgroup matrices. |
| dependency | [C1704](Yin_C_A1704_v1.md#decision-reviewed-factor-spectrum) | Lower singular count for both canonical matrices. |
| dependency | [C1706](Yin_C_A1706_v1.md#decision-reviewed-two-domains) | Two-domain criterion, recursions and independence of the constant columns. |
| dependency | [C1707](Yin_C_A1707_v1.md#decision-reviewed-factor-determinant) | Summability in (4), zero logarithm under that summability and shear elimination. |
| dependency | [C1708](Yin_C_A1708_v1.md#decision-initial) | Alternating coefficients, inverse series and tail bound (1). |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring and multiplicativity. |

### Decision reviewed-factor-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:30 |
| status | proved |
| reason | I accept the proof after verifying the covariance condition, the block equations in both directions, the determinant correction and the linear-scale spectral comparison for every admissible choice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessary and sufficient two-factor conditions for an inverse in every Lp from two through infinity, a finite positive map test, an exact logarithmic determinant identity and linear-scale tail comparisons for every solution. |
| argument | [Argument](#argument) | Use the alternating covariance series, factor a two by two block matrix, write the inverse linearly in the alternating resolvent and identify the columns with bases of the multiplicity spaces. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Multiplicity spaces, orthonormal bases and injectivity of the subgroup matrices. |
| dependency | [C1704](Yin_C_A1704_v1.md#decision-reviewed-factor-spectrum) | Lower singular count for both canonical matrices. |
| dependency | [C1706](Yin_C_A1706_v1.md#decision-reviewed-two-domains) | Two-domain criterion, recursions and independence of the constant columns. |
| dependency | [C1707](Yin_C_A1707_v1.md#decision-reviewed-factor-determinant) | Summability in (4), zero logarithm under that summability and shear elimination. |
| dependency | [C1708](Yin_C_A1708_v1.md#decision-reviewed-alternating-tail) | Alternating coefficients, inverse series and tail bound (1). |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithmic ring and multiplicativity. |
| review | [R1669](../audits/reviews/Yin_R_A1669_v1.md#finding) | Full criterion including the endpoints, coefficients not normalized by orthonormality, inverse series, determinant and two comparisons. |

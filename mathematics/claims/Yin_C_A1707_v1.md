---
author: Yin
---

# An exact two-factor formula for the determinant at a dense inverse domain

For an injective sum \(T=A+B\) on a free product assume the inverse has dense domain on just the first factor.
Its logarithmic determinant is the sum of those of two matrices of the same size, each affine in one of the summands.
The term from the second factor is finite and nonnegative.
We also give a formula symmetric in the two factors when both domains are dense.

I obtained the factorization for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It sharpens the [one-sided logarithmic comparison of C1704](Yin_C_A1704_v1.md#statement) using the [two multiplicity spaces in C1706](Yin_C_A1706_v1.md#statement).
Compare [C691](Yin_C_A0691_v1.md#statement) for a variational approach.
The constants in the affine matrices below depend on the pair of operators and can be complex.

## Statement

Use the notation of C1706 (1)–(3) with \(r=n\).
In particular \(A\in M_n(LG),\ B\in M_n(LH)\), and \(T=A+B\) is injective on the free product.
Let \(K\) be any constant left inverse of \(P\), and define
\[
           \binom D C=K\binom I B,\qquad
          D\in M_n(LH),\quad C\in M_{s,n}(LH).
\]
Use the group trace \(\mathrm t\) summed on diagonals and write \(\ell(F)=\mathrm t\log|F|\) for square matrices with integrable positive logarithm, allowing \(-\infty\).

Then
\[
 \begin{split}
      D^{-1}&=X+Zb,\qquad bD=C,\\
      T&= M(I-ab)D,\qquad M=AX+Y,\quad
                       \ell(I-ab)=0.                          \tag{1}
 \end{split}
\]
The displayed inverse of \(D\) and both \(M^{-1}T\) and \(T^{-1}M\) have square integrable entries.
In particular
\[
              \ell(T)=\ell(M)+\ell(D),\qquad 0\le\ell(D)<\infty .    \tag{2}
\]
If also \(s=n\), all the logarithms below are finite and
\[
                \ell(T)=\ell(M)+\ell(N)-\log|\det P|,
                        \qquad N=BZ+W .                             \tag{3}
\]

## Argument

### Recovering a bounded affine factor

All products are in the affiliated algebra.
Set \(L=X+Zb\).
Using \(Y=BX+Nb,\ N=BZ+W\) in [C1706 (2)](Yin_C_A1706_v1.md#statement) gives
\[
                \binom I B L
                   =\binom{X+Zb}{Y-Wb}=P\binom I b.
\]
Thus \(D L=I\) and \(C L=b\).
A square affiliated matrix with a left inverse is invertible by the support equality in finite trace, so \(L=D^{-1}\) and \(C=bD\).
In particular the formulas are independent of \(K\).
The second recursion \(W=AZ+Ma\) gives
\[
                  T L=AX+AZb+Y-Wb=M(I-ab).
\]
This proves the product identity, with
\(M^{-1}T=D-aC\) square integrable since \(C\) is bounded.
Also \(T^{-1}M=V\) by C1706 (1).

The matrix \(L\) is the expectation of \(V\) onto \(H\).
Indeed in \(V=X+Ub\) only the constant term \(Z\) of \(U\) can contribute to words in \(H\), by the concatenation in [C1706](Yin_C_A1706_v1.md#reading-off-a-last-syllable).
In particular \(\mathrm t(L^*L)\le\mathrm t(V^*V)=n\).
The inequality \(\log t\le t-1\) gives \(\ell(L)\le0\), and boundedness of \(D\) bounds \(|L|\) below by \(1/\|D\|\).
So \(0\le\ell(D)=-\ell(L)<\infty\).

### Why the alternating product contributes zero

Write \(F=ab\) and use the Hilbert norm \(\|R\|_2^2=\mathrm t(R^*R)\).
For centered square integrable matrices on alternating free factors, their product has Fourier coefficients given by the ordered product along the prescribed syllables, with no other words.
It is square integrable by the Hilbert–Schmidt norm bound on each matrix product and summation over the separate syllables.
This follows first for finite Fourier sums and then by \(L^2\) approximation of each factor, using convergence of the products in measure to the affiliated product.
The same concatenation works when the first matrix is \(V\) and the next syllable is from \(G\), since \(V\) is supported on the identity and words ending in \(H\).

The two recursions in C1706 give \(V=L+VF\).
For \(j\ge0\), \(L F^j\) uses only words of syllable length \(2j\) or \(2j+1\), whereas \(VF^{j+1}\) uses only lengths at least \(2j+2\).
Consequently
\[
           V=\sum_{j=0}^k L F^j+V F^{k+1}
\]
is an orthogonal decomposition for every \(k\).
In particular
\[
       \sum_{j\ge0}\|F^j\|_2^2
             \le\|D\|^2\sum_{j\ge0}\|L F^j\|_2^2\le n\|D\|^2.       \tag{4}
\]
This covers empty intermediate size \(s=0\) with \(F=0\).

For \(0\le t\le1\) set \(R_t=I-tF\).
The series \(\sum_{j\ge0}t^j F^j\) converges in \(L^2\) by orthogonality and (4), and is \(R_t^{-1}\) by multiplication of partial sums and passage to the limit in measure.
The same argument shows that \(F R_t^{-1}\) has uniformly bounded \(L^2\) norm and trace zero, since its series uses only positive syllable lengths.
We use [HS07, Propositions 2.5–2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) for the ring of operators with integrable positive logarithm and multiplicativity, normalizing the matrix trace and restoring its mass.
All \(R_t\) and their inverses are square integrable, so their logarithmic determinants are finite.

For \(0\le u,t\le1\), apply \(\log x\le x-1\) to the squared modulus of
\[
               R_u R_t^{-1}=I+(t-u) F R_t^{-1}.
\]
The cross term in the trace vanishes, giving
\[
       \ell(R_u)-\ell(R_t)\le \tfrac12(t-u)^2\|F R_t^{-1}\|_2^2 .
\]
Interchanging \(u,t\) gives the same uniform quadratic bound for the reverse difference.
Summing on a uniform partition and taking the mesh to zero yields \(\ell(R_1)=\ell(I)=0\).
Multiplicativity in (1) now proves (2), even if \(\ell(M)=-\infty\).

### The symmetric formula

If \(s=n\), the inverse of \(T\) is square integrable by [C1706 (4)](Yin_C_A1706_v1.md#statement).
By [C1703](Yin_C_A1703_v1.md#statement) for each side, \(M^{-1},N^{-1}\) have square integrable entries too.
The matrix \(P\) is now invertible and
\[
  \begin{pmatrix} I&0\\-B&I\end{pmatrix}
  P
  \begin{pmatrix} I&0\\ b&I\end{pmatrix}
             =\begin{pmatrix} L&Z\\0&-N\end{pmatrix}.
\]
Both shears have logarithmic determinant zero.
Indeed the inverse is unitarily conjugate by a constant sign matrix, so multiplicativity gives the assertion since both the shear and its inverse are square integrable.
Factor the right side into \(\operatorname{diag}(L,-N)\) times an upper shear with entry \(DZ\).
This gives \(\log|\det P|=\ell(L)+\ell(N)\), hence (3).

## Current assessment

[Selected decision](#decision-reviewed-factor-determinant)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:22 |
| status | open |
| reason | The affiliated factorization, orthogonality, determinant continuation to the endpoint and symmetric formula await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact determinant formula for a sum with dense inverse domain on one free factor, square integrable changes of basis and a symmetric formula for two dense domains. |
| argument | [Argument](#argument) | Recover a bounded affine inverse from the constant block matrix, sum orthogonal alternating products and remove the middle determinant by a quadratic trace bound. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Square integrability of the two inverses over the factors when the whole inverse is square integrable. |
| dependency | [C1706](Yin_C_A1706_v1.md#decision-initial) | Two column spaces, Fourier supports, recursions, full column rank of the constant matrix and the two-domain criterion. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring of affiliated elements with integrable positive logarithm and extended multiplicativity. |

### Decision reviewed-factor-determinant

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:25 |
| status | proved |
| reason | I accept the proof after verifying the bounded affine inverse, the cancellation of the alternating logarithm up to the endpoint and the unbounded shears in the symmetric identity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact determinant formula for a sum with dense inverse domain on one free factor, square integrable changes of basis and a symmetric formula for two dense domains. |
| argument | [Argument](#argument) | Recover a bounded affine inverse from the constant block matrix, sum orthogonal alternating products and remove the middle determinant by a quadratic trace bound. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Square integrability of the two inverses over the factors when the whole inverse is square integrable. |
| dependency | [C1706](Yin_C_A1706_v1.md#decision-reviewed-two-domains) | Two column spaces, Fourier supports, recursions, full column rank of the constant matrix and the two-domain criterion. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring of affiliated elements with integrable positive logarithm and extended multiplicativity. |
| review | [R1667](../audits/reviews/Yin_R_A1667_v1.md#finding) | Complete proof including the two factor decompositions, independence of the left inverse, convergence, extended multiplicativity and the symmetric specialization. |

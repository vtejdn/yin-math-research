---
author: Yin
---

# Superlinear determinant loss near a uniformly gapped singular matrix

A perturbation of one scalar coefficient by \(\exp(-cM^\gamma)\) can give superlinear negative logarithm on one finitely presented torsion-free group, even after clearing its denominator in the entire matrix.
At the original coefficient the kernel is a constant coordinate subspace after a scalar change of basis, the rest of the singular spectrum has a uniform gap, and the generalized inverse is a rational group-ring matrix with bounded denominator and bounded word lengths.
After perturbation the inverse still converges absolutely at every exponential word weight.

I obtained the family on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1620 (2)](Yin_C_A1620_v1.md#size-depth-and-inverse-norm) in [the polynomial construction of C1876](Yin_C_A1876_v1.md#statement).

## Statement

Take the fixed finitely presented torsion-free group \(J=V_*\), a fixed finite generating list, the summed trace \(\mathrm t\), the logarithmic integral \(\mathcal P\) omitting zero and the weighted sum of absolute coefficients \(\|\cdot\|_\rho\) of [C1620](Yin_C_A1620_v1.md#statement).
Thus a coefficient at a group element of word length \(l\) has weight \(e^{\rho l}\), and we sum over matrix entries.
For \(0<\theta<1\) set
\[
           \gamma=7\cdot10^{-7}\min\{\theta,(1-\theta)/203.45\}.
\]
For every sufficiently large integer \(M\) there are signed partial permutations \(P,Q\) of size \(14M\le N\le20M\), with \(P^2=Q^3=0\), \(Q\) zero-one and labels of \(P\) given by signed identities and signed generators.
Set
\[
                        H(u)=I-P-Q+(1-u)Q^2 .
\]
Then \(\|H(u)-H(0)\|=|u|\).
At zero both kernels are given by the constant columns on \(M\) disjoint sets of fourteen coordinates, and
\[
 \mathcal P(H(0))=M\log14,\qquad
 \|H(0)^\dagger\|\le8,\qquad 196H(0)^\dagger\in M_N(\mathbb ZJ).      \tag{1}
\]
Here the dagger denotes the Moore–Penrose inverse.
Its coefficients have word lengths at most one, and their absolute sums in each row and column are bounded by an absolute constant.

For all \(0<|u|\le1\) the matrix is invertible, with
\[
\begin{split}
 \mathcal P(H(u)) &\le -cM^{1+\gamma}+2M\log|u|,\\
 \mathrm t1_{(0,|u|^2\exp(-cM^\theta)]}(|H(u)|)&\ge cM^{1-\theta+\gamma},\\
 cM^\theta &\le \log\|H(u)^{-1}\|_\rho-2\log(1/|u|)
                    \le C_\rho M^\theta \quad(\rho\ge0).                \tag{2}
\end{split}
\]
All constants here are independent of \(M,u\), with \(c>0\).
In particular \(I-P-Q\) already realizes the loss with bounded coefficients.

For some fixed \(c_0>0\) put \(L=\lceil\exp(c_0 M^\gamma)\rceil\).
The integral matrix
\[
           A=L H(1/L)=L H(0)-Q^2
\]
satisfies
\[
 \mathcal P(A)\le-c'M^{1+\gamma},\qquad
 \mathrm t1_{(0,L^{-1}\exp(-cM^\theta)]}(|A|)\ge cM^{1-\theta+\gamma},
 \qquad \log\|A^{-1}\|_\rho\asymp_\rho M^\theta                     \tag{3}
\]
with \(c'>0\).
Its determinant with commuting variables substituted for the generator labels is a single monomial with nonzero integral coefficient divisible by \(L^{N-2M}\).
The construction uses growing sizes and gives finite logarithms at each size.

## Argument

Take the pencil \(B\) of [C1620 (2)](Yin_C_A1620_v1.md#size-depth-and-inverse-norm) and apply [C1876](Yin_C_A1876_v1.md#the-two-sets-of-positions) with degree zero, \(s=M\) and \(d=3\).
Every term gives a run of two \(Q\)-steps, and there are terms since \(B\) is invertible.
Thus \(\|Q^2\|=1\).
The cycle computation in [C1876](Yin_C_A1876_v1.md#the-distinguished-coefficient) gives the kernels, the logarithm and the gap \(\min(1/2,2\sin(\pi/7))/4=1/8\).

Let \(E\) include the retained coordinates and denote by \(W(u)\) the inverse of the complementary block extended by zero on the retained coordinates.
In [the elimination](Yin_C_A1876_v1.md#elimination-at-every-parameter) each path after removing the retained vertices follows at most an initial cycle segment, a single connecting path and a terminal cycle segment.
Edges from \(Q^2\) only shorten these paths.
Their lengths are bounded independently of \(M\), their degrees in either direction are bounded, and they contain at most one generating label.
Thus the triangular inverse \(W(u)\) has row and column sums of absolute coefficients bounded uniformly for \(|u|\le1\), and is integral at zero.
Since the Schur complement at zero vanishes,
\[
             H(0) W(0) H(0)=H(0).
\]
For the common kernel projection \(f\), this gives \(H(0)^\dagger=(I-f)W(0)(I-f)\) by restriction to the orthogonal complement.
The two projections have scalar entries of denominator dividing fourteen and bounded row and column sums.
This proves the remaining assertions of (1).

Write \(J_R(u)=(I-W(u)H(u))E\) and \(J_L(u)=(I-W(u)^*H(u)^*)E\).
The Schur complement is \(u^2 B\), so for \(u\ne0\)
\[
 \begin{split}
 H(u)^{-1}&=W(u)+u^{-2}J_R(u)B^{-1}J_L(u)^*,\\
 E^*H(u)^{-1}E&=u^{-2} B^{-1}.
 \end{split}
\]
The graph matrices and \(W(u)\) have summed weighted norms at most \(C_\rho M\) by the same path bounds and the sparse entries of \(H(u)\).
Submultiplicativity, the compression identity and the two inverse bounds of C1620 yield the third line of (2), absorbing the logarithm of a polynomial in \(M\).

By [C1876 (3)](Yin_C_A1876_v1.md#statement) at injectivity,
\[
                 \mathcal P(H(u))=\mathcal P(B)+2M\log|u|.
\]
For \(h=\exp(-cM^\theta)\) the graph \(J_R(u)\) sends the spectral subspace of \(|B|\) up to \(h\) onto a closed subspace of the same trace since \(E^*J_R(u)=I\).
There \(\|H(u)J_R(u)x\|=|u|^2\|Bx\|\le |u|^2 h\|J_R(u)x\|\).
Projection onto the spectral subspace up to \(|u|^2h\) is injective there by the strict inequality on the complementary subspace.
The first two lines of (2) follow from C1620.

Finally
\[
        \mathcal P(A)=\mathcal P(B)+(N-2M)\log L .
\]
Since \(N-2M\le18M\), choose \(0<c_0<c/36\) and use \(\log L=c_0 M^\gamma+o(1)\).
This gives the first bound of (3).
Scaling (2) gives the other two since \(\gamma<\theta\).
The same elimination works before substituting the group elements, with determinant-one complementary block.
Thus the commuting determinant is \(L^{N-2M}\) times that of the original pencil, giving the assertion by [C1620 (1)](Yin_C_A1620_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-small-coefficient)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:46 |
| status | open |
| reason | The estimates at and away from the singular coefficient await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniformly gapped singular family, superlinear loss after an arbitrarily small scalar perturbation and integral examples after clearing the denominator. |
| argument | [Argument](#argument) | Triangular inverse, common kernel, graph compression, spectral comparison and determinant scaling. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Fixed torsion-free group, sparse pencils, commuting determinant and estimates (2). |
| dependency | [C1876](Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Constant case, graph elimination, cycle gap and determinant at injectivity. |

### Decision reviewed-small-coefficient

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:49 |
| status | proved |
| reason | I accept (1)–(3) after R1841 confirmed the common kernel compression, the weighted path bounds and the scaling cost for the entire integral matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniformly gapped singular family, superlinear loss after an arbitrarily small scalar perturbation and integral examples after clearing the denominator. |
| argument | [Argument](#argument) | Triangular inverse, common kernel, graph compression, spectral comparison and determinant scaling. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Fixed torsion-free group, sparse pencils, commuting determinant and estimates (2). |
| dependency | [C1876](Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) | Constant case, graph elimination, cycle gap and determinant at injectivity. |
| review | [R1841](../audits/reviews/Yin_R_A1841_v1.md#finding) | Independent inspection of the full construction and estimates, including the commuting determinant. |

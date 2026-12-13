---
author: Yin
---

# Failure of determinant class under a central extension for a noncanonical trace

A delegated researcher for Yin developed this example on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route).
The [finite interval comparison](Yin_C_A0509_v1.md#statement) suggests asking whether individual finiteness of the base logarithms alone suffices for transfer to a cyclic extension.
The example rules out this implication for general faithful tracial representations, even with a central indeterminate.
The question for the group trace remains open in this argument.

## Statement

Let \(F\) be the free group on \(g_1,\ldots,g_4\), and let \(t\) generate an independent infinite cyclic group.
There is an injective unital \(*\)-homomorphism \(\rho:\mathbb CF\to M\) into a countable product of finite matrix algebras with a faithful normal tracial state \(\varphi\).
Use the sum of \(\varphi\) on the matrix diagonal, and write \(\mathcal P_\varphi\) for the integral of the logarithm over the positive singular values, omitting zero.
Write \(m\) for Haar probability on \(\mathbb T\).
In the product with \(L^\infty(\mathbb T,m)\) represent \(t\) by the coordinate function.

The representation can be chosen with \(\operatorname{Re}\varphi(\rho(g_2))\le-1/2\) and the following properties.

1. For **every** finite matrix over \(\overline{\mathbb Q}F\), the represented matrix has finite omitted-zero logarithm.
2. There is a fixed \(W(t)=W_0+tW_1\) with \(W_0,W_1\in M_{10}(\mathbb ZF)\) such that for every \(\lambda\in\mathbb C\), with \(\rho\) understood on the coefficients,
\[
 \begin{array}{ll}
 \lambda\in\overline{\mathbb Q}:&
    \ker W(\lambda)\ne0,\qquad \mathcal P_\varphi(W(\lambda))>-\infty,\\
 \lambda\notin\overline{\mathbb Q}:&
    \ker W(\lambda)=0,\qquad \mathcal P_\varphi(W(\lambda))=-\infty .
 \end{array}                                                       \tag{1}
\]
3. The integral matrix \(W(t)\) over \(F\times\mathbb Z\) is injective and
\[
               \mathcal P_{\varphi\otimes m}(W(t))=-\infty .        \tag{2}
\]
Thus its ordinary Fuglede–Kadison determinant is zero as well.

The trace differs from the canonical group trace already on \(g_2\).
In particular (2) supplies no counterexample for the trace specified in A0006.

## Argument

We first exhibit the fixed matrix.
To make its determinant small, we perturb a singular matrix pencil in large dimension while preserving the ranks of any prescribed finite list of tests on the base.
Rank preservation keeps the positive singular values of those tests away from zero during the perturbation.
The final weights in the trace are chosen before the perturbation sizes.

### An integral matrix for two arbitrary complex matrices

For Hermitian matrices \(S_1,\ldots,S_4\) of size \(N\) let
\[
 U_i=(S_i+\mathrm i I)(S_i-\mathrm i I)^{-1},
 \qquad A=S_1+\mathrm i S_2,\qquad B=S_3+\mathrm i S_4.
\]
The \(U_i\) are unitaries without eigenvalue one.
Conversely \(S_i=\mathrm i(U_i-I)^{-1}(U_i+I)\) is Hermitian for every such unitary.
Every pair \(A,B\) is obtained by taking its Hermitian real and imaginary parts.

Over the Gaussian integer group ring form the matrix of size five
\[
 L(t)=
 \begin{pmatrix}
 0&-\mathrm i\,c(t)\\
 V&D
 \end{pmatrix},\qquad
 c(t)=(1,\mathrm i,-t,-\mathrm i t),\quad
 V=(g_i+1)_{i=1}^4\ \text{as a column},\quad
 D=\operatorname{diag}(g_i-1)_{i=1}^4 .
\]
In each coefficient replace \(\mathrm i\) by \(\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) and each integer by the corresponding scalar two-by-two matrix.
The result is the required \(W(t)\).
Over \(\mathbb C\) a fixed unitary change of coordinates gives the direct sum of \(L(t)\) and the matrix obtained by conjugating its scalar coefficients, keeping all group letters fixed.
At \(g_i=U_i\) and \(t=z\), the two Schur complements of \(D\) are respectively
\[
                  A-zB,\qquad -(A^*-zB^*).
\]
In the second formula the variable \(z\) is unchanged because we conjugate the scalar coefficients before substitution.
Write \(W_U(z)\) for the resulting \(10N\)-square matrix.
It follows that \(\det W_U(z)\) is a nonzero polynomial precisely when \(\det(A-zB)\) is, since \(\det(A^*-zB^*)=\overline{\det(A-\bar z B)}\).
For \(S_i\) with algebraic entries all these polynomials have algebraic coefficients.

### Preserving a finite list of base ranks

Fix finitely many square test matrices \(T_1,\ldots,T_j\) over \(\overline{\mathbb Q}F\).
We claim there are a dimension \(N\) and algebraic matrices \(A_0,B_0,u,v\), with \(u,v\) columns, such that for
\[
                         A_\eta=A_0+\eta u v^*,\qquad B_\eta=B_0      \tag{3}
\]
and the tuple \(U(\eta)\) obtained above for real \(\eta\), the following hold.

* The polynomial \(\det(A_0-zB_0)\) vanishes identically.
* For every \(\eta\ne0\) the polynomial \(\det(A_\eta-zB_0)\) is nonzero.
* The ranks of all \(T_l(U(\eta))\), \(1\le l\le j\), are constant on a neighborhood of zero.

First convert each test to a square affine pencil of some size \(s_l\) in the Hermitian variables.
For each occurrence of a word in a test entry, start with the appropriate input and apply its letters from right to left.
For the letter \(g_i^\sigma\) with \(\sigma=\pm1\), introduce the next variable \(y\) from the previous variable \(x\) by the equation
\[
                    (S_i-\sigma\mathrm i I)y=(S_i+\sigma\mathrm i I)x .
\]
Use the last variables with the original scalar coefficients in the output rows.
The auxiliary system is triangular with invertible diagonal blocks.
The resulting square affine pencil has rank the test rank plus \(N\) times the number of auxiliary variables.

For one of these pencils write \(C_0,\ldots,C_4\in M_s(\overline{\mathbb Q})\) for its coefficients, including the constant.
Choose a complex subspace \(P\subseteq\mathbb C^s\) maximizing
\[
              \dim P-\dim R,\qquad R=\sum_{i=0}^4 C_iP .
\]
We may take algebraic bases for \(P,R\).
Indeed fix the dimensions of \(P,R\) and ask for invertible basis matrices whose first columns span spaces of these dimensions satisfying \(C_iP\subseteq R\).
This is a finite polynomial system over \(\overline{\mathbb Q}\), using inverse matrices as further variables.
It has a complex point, hence a point over \(\overline{\mathbb Q}\) by the [weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras).
The inclusions force equality after taking the sum by maximality.
Use orthonormal algebraic bases adapted to these subspaces.
The coefficient matrices now have the form
\[
                    \begin{pmatrix}Y_i&X_i\\0&Z_i\end{pmatrix}      \tag{4}
\]
with domain \(P\oplus P^\perp\) and target \(R\oplus R^\perp\).

Neither the tuple \((Z_i)\) nor the tuple \((Y_i^*)\) has a shrunk subspace, meaning a subspace whose span of images has smaller dimension.
For \(Z_i\) a shrunk subspace of \(P^\perp\) could be added to \(P\) to increase the objective.
For \(Y_i^*\), suppose \(H\subseteq R\) satisfies \(\dim\sum_i Y_i^*H<\dim H\).
The orthogonal complement of \(\sum_iY_i^*H\) inside \(P\) maps into \(R\ominus H\) under every \(C_i\), again increasing the objective.

We use the [matrix substitution equivalence of GGOW20, Theorem 1.4](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001) for a square complex homogeneous pencil.
The source inspection accepts the equivalence as an external theorem.
The following completion applies it to our rectangular pencils.
For either tuple \(D_i=Z_i\) or \(D_i=Y_i^*\), the number of rows is at least the number of columns.
The assertion of full column rank is vacuous for zero columns.
Otherwise complete to a square homogeneous pencil by adding columns filled with separate new variables, one for each scalar entry.
Any subspace with a nonzero component in those columns has images spanning the whole target under their coefficient matrices.
Subspaces in the old columns satisfy the original dimension inequality.
Thus the square pencil has an invertible matrix substitution, and the original homogeneous pencil has a full column rank substitution \(\sum_{i=0}^4 D_i\otimes V_i\).
We can take \(V_0\) invertible by openness and density.
Multiplying on the right by the block diagonal with \(V_0^{-1}\) on each block gives the affine substitution with constant coefficient \(D_0\).
For \(Y_i^*\) take adjoints to obtain full row rank for the \(Y_i\) pencil.

All these maximal ranks occur simultaneously at arbitrarily large common sizes \(N\).
Indeed each witness works at all multiples of its size by direct sums.
At any common multiple, a product of the corresponding nonzero minors in four independent matrix variables is a nonzero polynomial.
We can also require the corresponding \(B\) invertible and \(B^{-1}A\) to have distinct eigenvalues, by including \(\det B\) and the discriminant of \(\det(A-zB)\) in this product.
These additional factors are nonzero polynomials, as seen with \(B=I\) and \(A\) diagonal with distinct entries.
All requirements can be met by Hermitian \(S_i\) with algebraic entries.
Indeed choose a real basis of the Hermitian matrices consisting of matrices with algebraic entries.
It is a complex basis of all matrices, and a nonzero complex polynomial in these basis coordinates cannot vanish at all rational points.

Choose such a tuple with
\[
                         \lfloor N/2\rfloor>16\sum_{l=1}^j s_l^2 . \tag{5}
\]
Call its pair \(A',B'\).
By diagonalizing \((B')^{-1}A'\) write
\[
       A'-zB'=P_1(D-zI)P_2,\qquad D=\operatorname{diag}(d_1,\ldots,d_N)
\]
with invertible algebraic \(P_1,P_2\) and distinct algebraic \(d_i\).

### A singular pencil with large spans of null vectors

Split the indices into \(I_1,I_2\) with sizes differing by at most one.
Set
\[
 b_i=\begin{cases}1/|I_1|&i\in I_1,\\0&i\in I_2,\end{cases}
 \qquad
 a_i(z)=\begin{cases}d_i-z&i\in I_1,\\1&i\in I_2.\end{cases}
\]
Define the initial pair in (3) by
\[
                  A_0-zB_0=P_1(D-zI-a(z)b^{\mathsf T})P_2 .
\]
Each of \(A_0,B_0\) differs from its primed counterpart by rank at most one.
For \(z\) outside the \(d_i\) we have \(b^{\mathsf T}(D-zI)^{-1}a(z)=1\).
Thus the pencil has rank \(N-1\) there with left and right null vectors
\[
 \ell(z)=b^{\mathsf T}(D-zI)^{-1}P_1^{-1},\qquad
 h(z)=P_2^{-1}(D-zI)^{-1}a(z).
\]
Its determinant vanishes identically.
The span of the rows \(\ell(z)\) has dimension \(|I_1|\), and the span of the columns \(h(z)\) has dimension \(|I_2|+1\).
Indeed the rational functions \(1/(d_i-z)\) have distinct simple poles, and the constant function adds an independent coordinate on \(I_1\) for \(h(z)\).

Each Hermitian coordinate of the initial pair differs by rank at most two from the corresponding primed coordinate.
For test \(l\), denote the blocks of its affine evaluation at the initial pair by \(Y,X,Z\) as in (4).
Since \(Y\) had full row rank and \(Z\) had full column rank at the primed pair,
\[
                     \dim\ker Y^*,\ \dim\ker Z\ \le 8s_l .
\]
This follows by summing four rank bounds \(2s_l\) on the changes in the tensor products.
In \(\mathbb C^N\) take the span \(E\) of all coordinate columns of vectors in \(\ker Y^*\) and \(\ker Z\), for all tests in the list.
Here each vector has at most \(s_l\) coordinates which are themselves columns of length \(N\).
Thus \(\dim E\le16\sum_l s_l^2\), and \(E\) has an algebraic basis.

By (5) there are algebraic columns \(u,v\in E^\perp\) for which \(\ell(z)u\) and \(v^*h(z)\) are both nonzero rational functions.
Otherwise the entire left or right span would have dimension at most \(\dim E\), since the algebraic columns span \(E^\perp\).
For a \(z\) where both values are nonzero and \(z\ne d_i\), the perturbed pencil in (3) is invertible for every \(\eta\ne0\).
Indeed applying \(\ell(z)\) to its equation on a kernel vector forces \(v^*\) to kill that vector, which then belongs to the line spanned by \(h(z)\) and hence vanishes.

For real \(\eta\), the changes of the Hermitian coordinates annihilate \(E\) because both \(uv^*\) and \(vu^*\) do.
Therefore the perturbed blocks \(Y(\eta)^*,Z(\eta)\) kill the respective old kernels, and \(X(\eta)\) agrees with \(X\) on \(\ker Z\).
For sufficiently small \(|\eta|\) the two kernels are exactly the old ones, since the nonzero minors witnessing the old ranks remain nonzero.
Finally
\[
 \operatorname{rank}\begin{pmatrix}Y&X\\0&Z\end{pmatrix}
   =\operatorname{rank}Z+\operatorname{rank}Y
      +\operatorname{rank}\big(\pi_{\ker Y^*}X|_{\ker Z}\big).
\]
Projection onto the bottom output gives the first term.
The remaining top outputs are \(\operatorname{im}Y+X(\ker Z)\), giving the other two.
This proves constancy of the test ranks, including when a block has zero rows or columns, and proves all three assertions about (3).

### The faithful representation and the logarithmic sums

Enumerate the square matrices over \(\overline{\mathbb Q}F\) as \(T_1,T_2,\ldots\).
For each \(j\ge1\) apply (3) to the first \(j\) tests to obtain a tuple \(U^{(j)}(\eta)\) of size \(N_j\).

Also take a tuple \(V^{(j)}\) of algebraic unitaries in a finite dimension, without eigenvalue one on any generator, such that the reduced words of length at most \(j\) evaluate to linearly independent matrices and \(\det W_{V^{(j)}}(z)\) is a nonzero polynomial.
To obtain it first extend partial left translations to permutations on the free ball of radius \(j\) as in [C254 v2](Yin_C_A0254_v2.md#an-explicit-radius-for-integer-coefficients).
The word matrices send the vector at the identity to distinct basis vectors, proving linear independence.
This persists in a neighborhood.
Approximate the permutation tuple there by unitaries avoiding eigenvalue one, for instance by small phase changes.
Use the inverse Cayley formulas and approximate the Hermitian coordinates by algebraic ones with \(A\) invertible.
This is possible since \(\det A\) is a nonzero polynomial in the real coordinates and the Cayley maps are continuous there.
Invertibility of \(A\) gives the polynomial condition by evaluating at zero.

For a test at a tuple of size \(N\) let its cost be \(N^{-1}\) times the sum of \(\max(0,-\log s)\) over its positive singular values with multiplicity.
By continuity of finite singular values and the constant ranks in (3), there are \(\delta_j>0\) and \(C_j<\infty\), \(C_j\ge0\), bounding the costs of all the first \(j\) tests by \(C_j\) on both \(U^{(j)}(\eta)\) for \(|\eta|<\delta_j\) and \(V^{(j)}\).
Give each of these two blocks the weight
\[
                             w_j=\frac{2^{-j-3}}{1+C_j}.
\]
Now choose a rational \(0<\eta_j<\delta_j\) so small that
\[
      |\det W_{U^{(j)}(\eta_j)}(z)|\le \exp(-N_j/w_j)
                          \qquad (|z|\le j).                        \tag{6}
\]
This is possible by continuity on this fixed compact disk and identical vanishing at \(\eta=0\).
At the selected parameter the polynomial is nonzero and all entries of the tuple are algebraic.

Use the product of these matrix algebras, adding one scalar block of weight \(1-2\sum_j w_j\ge3/4\) with \(S_1=1\) and \(S_2=S_3=S_4=0\).
Here \(A=1,B=0\), so its determinant polynomial is also nonzero, and \(U_2=-1\).
Use the weighted sum of the normalized matrix traces.
All weights are strictly positive, giving a faithful normal tracial state with \(\operatorname{Re}\varphi(\rho(g_2))\le-1/2\).
The unitary tuples give a unital representation of the free group algebra, injective by the linear independence tests at the \(V^{(j)}\).
For a fixed \(T_l\) the negative logarithmic integral is finite by summing the costs, since the blocks with \(j<l\) are finite in number and \(\sum_j 2w_j C_j<\infty\).
The positive logarithm is bounded in trace by the fixed matrix size and the uniform norm bound from its coefficients.
Padding by zeros handles rectangular matrices.

If \(\lambda\) is algebraic then \(W(\lambda)\) occurs among the tests.
For all sufficiently large \(j\) its rank on the selected block \(U^{(j)}(\eta_j)\) equals its rank at \(\eta=0\), where its determinant vanishes.
Thus its kernel has positive trace, and the base result gives its finite omitted-zero logarithm.
If \(\lambda\) is transcendental, every constituent determinant polynomial is nonzero at \(\lambda\), so the total kernel vanishes.
For every \(j\ge|\lambda|\), (6) makes the negative logarithmic integral on the corresponding perturbed block at least \(1/w_j\) before weighting.
Indeed the sum of all the singular-value logarithms on that block is the logarithm of the absolute determinant, and the trace divides by \(N_j\).
The weighted negative contributions sum to infinity, proving (1).

Finally the transcendental points have full Haar measure on the circle.
Fiberwise injectivity gives injectivity in the product representation, and Tonelli's theorem for \(-\log s\) on \(0<s<1\) gives (2).
The positive part is again bounded by the fixed coefficient norm and matrix size.

## Current assessment

[Selected decision](#decision-reviewed-noncanonical-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:54 |
| status | open |
| reason | The rank-preserving perturbation, algebraic specializations and faithful noncanonical representation await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All algebraic base matrices, the integral pencil, every specialization in (1), the central extension in (2) and the distinction from the group trace. |
| argument | [Argument](#argument) | Cayley formulas, rectangular rank witnesses, simultaneous perturbations, faithfulness, logarithmic costs and passage to the Haar variable. |
| dependency | [GGOW20](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001) | Theorem 1.4, specifically existence of an invertible substitution for a square complex homogeneous pencil without a shrunk subspace. |
| dependency | [Weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Algebraic bases satisfying the finite coefficient constraints in (4). |
| support | [C254 v2](Yin_C_A0254_v2.md#an-explicit-radius-for-integer-coefficients) | Permutations of a free ball, used for linear independence before perturbation. |
| support | [C509](Yin_C_A0509_v1.md#statement) | The canonical cyclic transfer question motivating this test with a different trace. |

### Decision reviewed-noncanonical-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-13T23:05 |
| status | proved |
| reason | The finite-dimensional substitutions preserve all preceding algebraic ranks and force the desired logarithmic losses on the growing blocks. The trace is faithful and fails the regular trace identity on a generator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All algebraic base matrices, the integral pencil, every specialization in (1), the central extension in (2) and the distinction from the group trace. |
| argument | [Argument](#argument) | Cayley formulas, rectangular rank witnesses, simultaneous perturbations, faithfulness, logarithmic costs and passage to the Haar variable. |
| dependency | [GGOW20](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001) | Theorem 1.4, specifically existence of an invertible substitution for a square complex homogeneous pencil without a shrunk subspace. |
| dependency | [Weak Nullstellensatz](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Algebraic bases satisfying the finite coefficient constraints in (4). |
| support | [C254 v2](Yin_C_A0254_v2.md#an-explicit-radius-for-integer-coefficients) | Permutations of a free ball, used for linear independence before perturbation. |
| support | [C509](Yin_C_A0509_v1.md#statement) | The canonical cyclic transfer question motivating this test with a different trace. |
| dependency | [Tonelli](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Tao11, Theorem 1.7.15, printed pp. 200–201, for integration of the nonnegative contributions over the countable indices and the circle as checked in R454. |
| review | [Independent finding R454](../audits/reviews/Yin_R_A0454_v1.md#finding) | All base matrices and parameter choices, faithfulness, product integration, arithmetic input statements and the exclusion of a canonical trace conclusion. |

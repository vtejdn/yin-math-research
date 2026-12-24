---
author: Yin
---
# Matrix rational expressions in commuting logarithmic operators and their diagonal functions

Substituting the normal diagonal coordinates of a common triangular form preserves the full logarithmic determinant at every matrix size.
The substitution detects exactly which successive inverses exist in the logarithmic ring.
For a rectangular output it gives a lower bound for rank and for the integrals of the positive logarithm at every scale.
When the two ranks agree this gives a lower bound for the logarithmic determinant with zero singular values omitted.

I developed these conclusions on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [C1508](Yin_C_A1508_v1.md#statement) and [C1510](Yin_C_A1510_v1.md#statement).
For bounded commuting tuples and scalar holomorphic substitution compare [CDSZ20, Theorem 11.2](../audits/literature/CDSZ20/Yin_U001.md#cdsz20-u001).

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state and \(L\) its affiliated ring with integrable positive logarithm of the absolute value.
Let \(T=(T_i)_{i\in I}\) be a finite or countable commuting family in \(L\), with joint Brown probability \(\nu\), projections \(P\), flags and normal coordinates \(N_i\) as in C1510.
Write \(z=(z_i)_{i\in I}\) for the variable of the joint law.
Use expressions built by finite matrix formation, scalar constants, addition, multiplication and square matrix inversion from

* the operators \(T_i\), and
* diagonal coefficients \(g(N)\) for Borel \(g\) with \(\int\log^+|g|\,d\nu<\infty\).

Matrix blocks may be extracted by constant matrices.
There is no operation of taking adjoints of the \(T_i\).
Inverses must be in matrices over \(L\).
The comparison expression substitutes \(z_i\) for \(T_i\) and \(g(z)\) for \(g(N)\).
On this side an inverse must exist almost everywhere and its entries have integrable positive logarithms with respect to \(\nu\).

The two evaluations succeed at exactly the same inverse steps, up to and including the first failure if there is one.
For any successful evaluation write \(X\) for its operator value and \(x(z)\) for its matrix of scalar values.
Use traces summed on matrix diagonals, in particular Brown measures \(\mu_X\) of mass \(d\) at size \(d\).
If \(X\) is square then
\[
  \mu_X=\int\sum_{j=1}^d\delta_{\lambda_j(x(z))}\,d\nu(z),\qquad
  \ell(X)=\int\log|\det x(z)|\,d\nu(z),                              \tag{1}
\]
where the eigenvalues are counted with algebraic multiplicity and \(\ell\) includes the kernel.

For rectangular outputs, let \(\mathrm t\) be the summed input trace and let \(s_j\) be the ordinary singular values including zeros.
For all \(t>0\),
\[
 \begin{split}
   \mathrm t\log^+(|X|/t)
      &\ge\int\sum_j\log^+(s_j(x(z))/t)\,d\nu(z),\\
   r_X=\operatorname{rk}X
      &\ge r_x=\int\operatorname{rank}x(z)\,d\nu(z),                    \tag{2}\\
   r_X=r_x\quad&\Longrightarrow\quad
   \mathcal P(X)\ge\int\sum_{s_j(x(z))>0}\log s_j(x(z))\,d\nu(z).
 \end{split}
\]
Here \(\log^+0=0\), rank on the left is the trace of the initial support, and \(\mathcal P\) omits all zeros.
The rank hypothesis in the last implication cannot be dropped.

For a finite or countable family of successful scalar outputs \(S_j\) using only the \(T_i\) and constants, let \(s=(s_j)\) denote the corresponding scalar functions, defined arbitrarily on a common null set of evaluation failures.
The \(S_j\) commute and their joint Brown probability and joint projections are
\[
                         s_*\nu,\qquad P_S(B)=P(s^{-1}(B)).           \tag{3}
\]
Thus the assertion about projections uses no additional diagonal coefficients.

## Argument

### Substitution in the triangular algebra

Use the triangular ring \(\mathcal A\), diagonal algebra \(D\) and ideal \(\mathcal I\) of [C1508](Yin_C_A1508_v1.md#statement) for the flags of C1510.
Every \(T_i\) is triangular, every admissible \(g(N)\) is diagonal, and \(Q_i=T_i-N_i\) has Brown law \(\delta_0\).
Let \(\mathcal B\subseteq\mathcal A\) be the ring of elements commuting modulo \(\mathcal I\) with every \(Q_i\).
It contains all inputs since the \(T_i\) commute and the diagonal is central modulo \(\mathcal I\).
It is closed under all matrix inverses that exist over \(L\), since a matrix over \(\mathcal A\) then has inverse over \(\mathcal A\) and commutation with \(Q_i I_d\) in the matrix quotient passes to inverses.

In \(\mathcal B\) let
\[
                   \mathcal J=\mathcal I+\sum_{i\in I} Q_i\mathcal B
\]
using finite sums.
This is a two-sided ideal by the stated commutations.
If two square matrices over \(\mathcal B\) agree modulo \(\mathcal J\), their Brown measures are equal.
First use [C1508 (2)](Yin_C_A1508_v1.md#statement) for the term in the matrix ideal over \(\mathcal I\).
Then remove each term \(Q_i I_d\,Z_i\) by [C1508 (3)](Yin_C_A1508_v1.md#statement) since \(Q_i I_d\) commutes modulo the ideal over \(\mathcal I\) with both \(Z_i\) and the remaining matrix.
The trace normalization in that assertion simply scales the resulting measures here.
Equality of the full logarithms follows by evaluating the potentials at zero.

Before any inversion, the expression equals its comparison value \(x(N)\) modulo matrices over \(\mathcal J\), since \(T_i-N_i\in\mathcal J\).
For a square matrix of diagonal functions \(y(N)\) with entries in \(L\), the full logarithm is
\(\int\log|\det y(z)|\,d\nu(z)\) by the joint spectral calculus and the finite matrix singular value formula.
The same is true after each scalar shift, which gives the eigenvalue measure formula by taking the Laplacian.
Indeed the eigenvalue multiset is Borel by continuity of roots as an unordered multiset, and its positive logarithmic moment is finite by the bound by the matrix norm.
The negative singularity of the planar logarithm is locally integrable uniformly in its center on bounded regions, so the potential computation is legitimate.

Thus if a matrix and its comparison agree modulo the ideal, their full logarithms agree and they are simultaneously invertible over \(L\) by [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
For the comparison matrix this invertibility is precisely the scalar criterion in the statement, since the inverse on the diagonal is computed pointwise and a nontrivial pointwise kernel on a set of positive measure gives a nonzero kernel projection.
The two inverses still agree modulo the ideal by subtraction of inverses.
Induction proves the assertion about the first failure and (1) at every successful square output.

### Singular logarithms

Pad \(X\) and its comparison by zero rows or columns to a common square, still denoted by \(X,x\).
Choose a measurable unitary matrix \(V(z)\) with \(V(z)x(z)=|x(z)|\).
For instance take the adjoint polar partial isometry and extend between the complementary subspaces by orthonormalizing projected coordinate vectors in fixed order and skipping zero residuals.
The spectral projections, support inverse and all the finite choices in this procedure are Borel by finite matrix calculus.
This gives an allowed bounded diagonal matrix coefficient \(V(N)\).
It is unitary, so \(|V(N)X|=|X|\).
Apply [C1505 (6)](Yin_C_A1505_v1.md#a-decreasing-determinant-increment) at exponent one to \(V(N)X/t\) and use (1) for its Brown measure.
The resulting eigenvalues on the scalar side are the singular values divided by \(t\), proving the first inequality of (2).

Divide by \(\log(1/t)\) and let \(t\downarrow0\).
The scaled integrand tends to the indicator of a positive singular value and for \(t<e^{-1}\) is bounded by \(1+\log^+ u\) at singular value \(u\).
This gives the rank inequality.
When the ranks agree, subtract that common rank times \(\log(1/t)\) before taking the limit.
The remaining integrands on positive singular values are \(\max(\log u,\log t)\) and decrease to \(\log u\), with integrable positive parts.
This yields the last line even for divergent negative integrals.

For the limitation take \(M=M_2(L^\infty(0,1))\) with normalized matrix trace and Lebesgue measure.
Let the only input \(T\) have a single nonzero entry \(\exp(-1/u)\) in position \((1,2)\) at \(0<u<1\).
Then \(T\) is bounded, has Brown measure \(\delta_0\) by its two zero diagonal entries, and has rank \(1/2\).
For the identity expression the scalar value is zero almost surely.
Its omitted-zero logarithm is zero whereas \(\mathcal P(T)=-\infty\).

### Projections for scalar functions of the tuple

For expressions without the extra diagonal coefficients, every affiliated operator commuting with all inputs commutes with every scalar output.
Indeed the assertion for matrices means intertwining with the same operator repeated on the appropriate diagonals, which passes through each inverse.
In particular the outputs commute with the inputs and hence with each other.

Every input preserves the range module of \(p=P(A)\) for any Borel \(A\).
The expressions preserve these modules as well, using their direct sums for matrices.
At an inverse step the invariant range module is mapped onto itself by equality of the initial and final support traces there, as in [C1508](Yin_C_A1508_v1.md#finite-flags).
Compression is therefore evaluation on the compressed tuple, including inversion in the logarithmic ring of the corner.

For \(\nu(A)>0\) the compressed tuple has law \(\nu|_A/\nu(A)\) by [C1510](Yin_C_A1510_v1.md#statement).
Thus (1) with inherited trace gives the Brown measure of the compression of \(S_j\) to \(P(A)\) as \((s_j)_*(\nu|_A)\), including the trivial assertion on a zero corner.
Here no diagonal coefficient has to be identified with the new flags of the compression.
Take \(A=s_j^{-1}(B)\).
The measure on this invariant projection is exactly the restriction of \(\mu_{S_j}\) to \(B\).
The complementary compression has the remaining measure by triangular additivity.
By uniqueness in [C1505](Yin_C_A1505_v1.md#statement), \(P(A)=P_{S_j}(B)\).
The lattice identities and uniqueness in C1510 now give (3).

## Current assessment

[Selected decision](#decision-reviewed-matrix-substitution)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:12 |
| status | open |
| reason | The matrix calculus, sharp rank condition and projection formula await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Substitution for matrix rational expressions, inverse tests, rank and omitted-zero comparison, and joint scalar pushforward. |
| argument | [Argument](#argument) | Remove each remainder modulo a triangular ideal, test singular logarithms by diagonal polar factors and compute the restrictions for scalar outputs. |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Inverse closure, diagonal centrality and absorption of terms with Brown measure at zero. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-initial) | Joint projections, law on restrictions and simultaneous triangular form. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown upper bound by singular logarithms and uniqueness of the splitting. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring of matrices and inverse criterion. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Full logarithm as Brown potential and additivity on invariant corners. |
| support | [CDSZ20 U001](../audits/literature/CDSZ20/Yin_U001.md#cdsz20-u001) | Comparison with scalar holomorphic substitution for bounded commuting tuples. |

### Decision reviewed-matrix-substitution

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:15 |
| status | proved |
| reason | I accept the proof with C1510 checked separately. In (3) scalar functions are taken modulo null sets, using Borel representatives for preimages. The polar factor gives the singular comparison, and the nilpotent example shows the need to check ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Substitution for matrix rational expressions, inverse tests, rank and omitted-zero comparison, and joint scalar pushforward. |
| argument | [Argument](#argument) | Remove each remainder modulo a triangular ideal, test singular logarithms by diagonal polar factors and compute the restrictions for scalar outputs. |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Inverse closure, diagonal centrality and absorption of terms with Brown measure at zero. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint projections, law on restrictions and simultaneous triangular form. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown upper bound by singular logarithms and uniqueness of the splitting. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring of matrices and inverse criterion. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Full logarithm as Brown potential and additivity on invariant corners. |
| support | [CDSZ20 U001](../audits/literature/CDSZ20/Yin_U001.md#cdsz20-u001) | Comparison with scalar holomorphic substitution for bounded commuting tuples. |
| review | [R1470](../audits/reviews/Yin_R_A1470_v1.md#finding) | Independent inspection of the full statement, quotient calculation, inverse steps, rank example, scalar projection identity and invoked interfaces. |

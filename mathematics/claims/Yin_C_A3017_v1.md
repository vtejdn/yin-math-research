---
author: Yin
---

# One varying group element in a scalar or in one entry of a sparse matrix

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I studied on 2 January 2027 UTC how to keep a single occurrence of a group variable while retaining logarithms.
The orthogonal projections in [C2174](Yin_C_A2174_v1.md#keeping-just-one-occurrence-of-the-variable) implement all the required multiplications in one equation.
For square systems we can put the identity on the unused part, so the determinant of the auxiliary equations is known exactly.

## Statement

### Two forms of a single term

Fix a square integral word matrix \(B(y)\) of size \(k\) with one group variable \(y\) and any fixed group labels.
Allow arbitrary words in these letters and their inverses.
Use left convolution, regular trace summed on matrix diagonals, \(\mathcal P\) for the integral of the log on positive singular values, and
\[
                        b_B(u)=\mathrm t\mathbf1_{(0,u]}(|B|).
\]
Use any group \(G\) for the labels, and any family of choices \(y\in G\) for which \(B(y)\) is injective.
We have the following constructions, uniform in the indicated choices.

1. For a fixed power of two \(D\) there is a fixed group
   \[
        L=E\rtimes\mathbb Z,\qquad E=(\mathbb Z/2)^{\log_2 D},
   \]
   and an injective square matrix over \(\mathbb Z[G\times L]\)
   \[
                         M(y)=M_0-e_i y e_j^*,\qquad (M_0)_{ij}=0.
   \]
   All rows and columns have at most three signed terms counting multiplicity.
   There is a fixed integer \(r\ge0\) such that
   \[
                \mathcal P(M(y))=r\log D+D^{-1}\mathcal P(B(y)).      \tag{1}
   \]
2. Suppose in addition there is one fixed label \(d\in G\) with \(dyd^{-1}=y^{-1}\) for the entire family.
   One may instead use a single injective element
   \[
                 Z(y)=D y-A,\qquad A\in\mathbb Z[G\times L],
                 \qquad
                 \mathcal P(Z(y))=\log D+D^{-1}\mathcal P(B(y)).     \tag{2}
   \]
   Here \(D,L\) can be chosen anew.
   In particular the entire variation is in one group letter, with fixed coefficient.
   The assertion concerns the formal expression before collecting terms.
   If a homomorphism of \(G\) kills all the fixed labels including \(d\) but takes \(y\) to a nonidentity, then the moving term is also disjoint from the support of \(A\).

The constants and templates in each construction are computable from the formal input.
For either output \(F\) one has, for some computable \(C\ge1\) independent of the evaluation,
\[
       D^{-1}b_{B(y)}(u/C)\le b_{F(y)}(u)
                         \le D^{-1}b_{B(y)}(Cu)\qquad(0<u<1/C).       \tag{3}
\]
In particular finiteness of any prescribed positive inverse moment is preserved both ways.
If every torsion element of \(G\) has order dividing two, the same is true of \(G\times L\).
The auxiliary group has a finite presentation and decidable word problem.
The construction allows \(y=s^e x s^{-e}\) for fixed \(s,x\).
It uses torsion even when the initial group is torsion-free.

## Argument

### Common operations

Write \(\ell\) for the full integral of the log including the kernel.
On injective matrices here it equals \(\mathcal P\).
Use [multiplicativity and the block shear calculation in C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), with [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) as there.
Only bounded matrices are needed in this proof.
Adding identity blocks, triangular elimination with identity pivots, and multiplication by unitaries preserve the full log, also at minus infinity.
A negative sign on a pivot has the same effect as a unitary.
Scaling a single equation by \(D\) adds \(\log D\).

For a fixed list of these operations with coefficients given by fixed group polynomials the multipliers and their inverses have computable uniform norm bounds.
Indeed use sums of absolute coefficients, direct sums and products, and the negative off-diagonal entries for the inverse of an elementary shear.
If \(R,S\) are the invertible multipliers, then
\[
                b_{RTS}(u)\le b_T(\|R^{-1}\|\|S^{-1}\|u)
\]
for injective square \(T\).
The spectral space up to \(u\) maps by \(S\) to a closed space of the same trace dimension on which \(T\) obeys the indicated bound.
Its intersection with the spectral space strictly above that bound is zero, proving the inequality by the dimension formula.
Apply the inequality also in reverse.
An identity summand contributes nothing below one.
This gives (3) once we account for the trace of the chosen corner.
Integrating the distribution functions near zero against \(u^{-a-1}\,du\) tests the moment with exponent \(-a\), for \(a>0\).

For \(N\ge1\) choose a power of two \(D>N\).
Use the [character construction in C1907](Yin_C_A1907_v1.md#selecting-the-signs) in \(L\).
The generator \(t\) acts by multiplication by a generator of the multiplicative group of the field with \(D\) elements, on its additive group \(E\).
For a nontrivial character let \(P\) be its projection, a signed sum of the elements of \(E\) divided by \(D\).
The \(N\) conjugates by \(t^i,\ 1\le i\le N\), are orthogonal with trace \(1/D\).
The elements \(V_i=t^iP\) satisfy
\[
                  V_i^*V_j=\delta_{ij}P,\qquad e_{ij}'=V_i V_j^* .
\]
Thus \(D e_{ij}'\) has integral coefficients.
The group and action can be found by finite search.
The finite group table and the generator with its conjugation relations present \(L\), and collecting its powers solves the word problem.
Projection to the integers puts all torsion inside \(E\).
All uses of a separate direct factor below have product trace.

### A single entry

By a separate variable for each successive multiplication as in [C2174](Yin_C_A2174_v1.md#keeping-just-one-occurrence-of-the-variable), form a square linear system \(H(y)\) with the original output equations and the definitions of the added variables.
For \(u=y^{-1}z\) use the row \(z-yu\), so all moving occurrences are forward.
Eliminating in order gives \(B(y)\) with identity auxiliary blocks up to the unitary pivots \(-y\).
Allow one redundant calculation on the zero vector if necessary.
Write \(H(y)=H_0-\sum_{l=1}^N e_{a_l}y e_{b_l}^*\) with \(N\ge1\).
Here \(e_i\) is a coordinate column, and all signed multiplicities in the original coefficients can be taken in fixed output rows.

Choose \(D,L\) as above for these \(N\) occurrences.
On the input column \(z\) use the following equations, with one new coordinate each for \(h,w\).
\[
 \begin{split}
       &\big((1-P)I+P H_0\big)z-\sum_l e_{a_l} V_l^* w,\\
       &h-\sum_l V_l e_{b_l}^*z,\qquad
        w-yh .
 \end{split}
\]
The only moving term is in the last row.
Eliminating \(h,w\) gives \((1-P)I+P H(y)\), by \(V_l^*yV_j=\delta_{lj}Py\).
It acts as the identity off \(P\), and on \(P\) has the original singular law divided in mass by \(D\).
In particular all systems are injective.
Multiply each row except the last by \(D\) to clear the denominators.
Taking \(r\) to be the number of these rows gives (1).

Finally use the copy and sum equations of [C2174](Yin_C_A2174_v1.md#keeping-just-one-occurrence-of-the-variable).
For clarity, write out all fixed integral coefficients as signed terms.
For each variable make a chain of copies with one copy per occurrence, including the moving occurrence.
Use one such copy per term, so a copy column is in at most two equality equations and one sum.
Compute successive partial sums by additions of two terms to a fresh output, leaving the last addition in the original row.
A partial sum auxiliary is used at most twice.
Keep the last row as a difference of two terms on its copies.
This uses identity pivots, leaves precisely the entry \(-y\) on a separate column of that row and gives the asserted sparsity.
The corner law and the bounds for the common operations prove (3) for this output.

### A single group-ring element

Put \(X=y^{-1}\).
We may write the fixed expression at the selected values as
\[
           B(y)=I_k-\sum_\alpha A_{\alpha,1}X A_{\alpha,2}X
                                              \cdots A_{\alpha,l_\alpha}X ,
\]
where the \(A_{\alpha,j}\) are fixed integral matrices and \(X\) acts diagonally.
Indeed replace \(y\) by \(d X d^{-1}\) and write out the terms of \(I_k-B(y)\).
Place each in its required matrix position by a matrix unit.
One may append \(dX d^{-1}X=1\) even to a constant term to make it end in \(X\).

Make a linear system with original variable \(z\), with \(z_{\alpha,l_\alpha+1}=z\), using the equations
\[
       z_{\alpha,j}-A_{\alpha,j}X z_{\alpha,j+1}
                   \quad(2\le j\le l_\alpha),\qquad
       z-\sum_\alpha A_{\alpha,1}X z_{\alpha,2}.
\]
Order the rows by the corresponding variables.
This gives \(I_N-T X\) for a fixed integral matrix \(T\).
The auxiliary pivots are identities and the remaining system is \(B(y)\).
Right multiplication by \(yI_N\) gives \(yI_N-T\) with the same singular law.

Choose \(D,L\) now for this \(N\), and use
\[
                \Phi(T)=\sum_{i,j} T_{ij} e'_{ij},\quad
                f=\Phi(I_N),\quad A=D\Phi(T).
\]
On \(f\) the operator \(y-\Phi(T)\) equals \(\Phi(yI_N-T)\).
It is \(y\) on the complementary projection.
The first corner has the summed singular law of \(yI_N-T\) divided by \(D\), by the matrix units and product trace.
The second contributes only at one.
This proves injectivity, (2) and (3), since the final scalar dilation is \(D\).
All first coordinates of terms in \(A\) belong to the subgroup generated by the fixed labels, which gives the support assertion.

## Current assessment

[Selected decision](#decision-reviewed-moving-term)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:00 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single moving term in a sparse matrix, or in one scalar when a fixed label implements inversion. Exact log constants and comparison of small singular values for injective inputs. |
| argument | [Argument](#argument) | A shared coordinate for all occurrences of the variable, or a matrix with the same group unit on each diagonal, and trace scaling in finite character corners. |
| support | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Previous use of orthogonal translates to share one occurrence and of elementary equations for sparsity. |
| dependency | [C1907](Yin_C_A1907_v1.md#decision-reviewed-conjugate-involutions) | The finite group of characters with one nontrivial orbit and its matrix units. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The full logarithm on injective matrices, block shears and multiplicativity. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity, only in its bounded specialization here. |

### Decision reviewed-moving-term

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:04 |
| status | proved |
| reason | Substitution through the orthogonal character spaces gives exactly the chosen system on the initial projection and identity elsewhere. In the presence of the reversing element all diagonal terms can instead use the same group letter, giving the scalar realization. The operations preserve the full logarithm up to the stated constants and compare both small spectral tails. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single moving term in a sparse matrix, or in one scalar when a fixed label implements inversion. Exact log constants and comparison of small singular values for injective inputs. |
| argument | [Argument](#argument) | A shared coordinate for all occurrences of the variable, or a matrix with the same group unit on each diagonal, and trace scaling in finite character corners. |
| support | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Previous use of orthogonal translates to share one occurrence and of elementary equations for sparsity. |
| dependency | [C1907](Yin_C_A1907_v1.md#decision-reviewed-conjugate-involutions) | The finite group of characters with one nontrivial orbit and its matrix units. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The full logarithm on injective matrices, block shears and multiplicativity. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity, only in its bounded specialization here. |
| review | [R3011](../audits/reviews/Yin_R_A3011_v1.md#finding) | Independent review of both constructions, the group and uniformity assumptions, all trace and log identities and the spectral bounds. |

---
author: Yin
---

# The cost of a modular factorization with few group elements in each intermediate coordinate

In [C782](Yin_C_A0782_v1.md#statement) the number of individual translations can be linear in the size even though the logarithmic loss per coordinate diverges.
Here we charge integer additions as well, as in [C791](Yin_C_A0791_v1.md#statement).
We treat any modulus and impose no prescribed residues or interpolation scheme.
The test uses the number of distinct group labels in each column of the first factor and each row of the second.
It applies even when both factors are computed indirectly through other group elements of an overgroup.

## Statement

Use left convolution on a discrete group \(G\) and the group trace summed on matrix diagonals.
Write \(\operatorname{rk}_G\) for the trace of the range projection, \(\mathcal P_G\) for the integral of the logarithm over positive singular values omitting zero, and
\[
                       H(X)=\tfrac12\operatorname{Tr}\log(I+XX^*).
\]
By polar decomposition one can use \(X^*X\) instead, including for rectangular \(X\).
For complex scalar matrices use the same convention with the ordinary trace.
All logarithms are natural.

Suppose integral group-ring matrices satisfy
\[
      UV=D+QZ,\qquad U\in M_{n,m}(\mathbb ZG),\quad
                 V\in M_{m,n}(\mathbb ZG),\quad Q\in\mathbb Z,\quad Q\ge2 .
                                                                    \tag{1}
\]
Here \(D,Z\) are square of size \(n\).
The formulation permits \(m\) larger than \(n\).
Suppose each column of \(U\) uses at most \(a\) different group elements across all its entries and each row of \(V\) at most \(b\), with \(a,b\ge1\).
For \(X=\sum_g X_g g\) and independent scalar variables \(z_g\) indexed by group elements, write
\[
    X[z]=\sum_g z_g X_g,\quad
    L_D=\sup_{|z_g|=1}\|D[z]\|,\qquad M=\max\{\sqrt{ab},L_D\}.
\]
These are just linear substitutions on the finite supports, with the same variable for equal labels.

1. Let \(s\) be the maximum complex rank of \(Z[z]\) over all scalar choices.
   Then
   \[
     s\ge \tfrac12\operatorname{rk}_G Z
                       \ge \tfrac12(\operatorname{rk}_G D-m),\qquad
        s\log(Q/M)\le aH(U)+bH(V).                                 \tag{2}
   \]
   In fact the multipliers \(a,b\) on the right may each be reduced separately.
   For \(U\) one may use any positive \(c\) such that
   \[
                    UU^*\le c\left(\sum_g U_g U_g^*\right)\otimes I
                                                                    \tag{3}
   \]
   in operator order, and for \(V\) use the same test on \(V^*\).
   The value of \(M\) is unchanged.
   If \(D\) is injective and \(\mathcal P_G(D)\ge0\), the integral matrix
   \[
                          K=\begin{pmatrix} QI_m&V\\ U&Z\end{pmatrix}
   \]
   satisfies
   \[
               -\mathcal P_G(K)
                   \le n\log M+2aH(U)+2bH(V).                       \tag{4}
   \]

2. In a computation as in C791, a step with coefficient sum \(b_i\) is charged \(\log(1+b_i^2)\), in addition to the initial and output sizes.
   Individual signed translations and copies can be free.
   If a matrix containing both \(U,V\) as submatrices is computed with total step charge \(C\), then
   \[
          \max\{H(U),H(V)\}\le \tfrac12((m+n)\log 2+C).             \tag{5}
   \]
   The same bound uses the sum of charges if the two matrices are computed separately.
   Thus for bounded \(a,b,L_D\), any such implementation of \(K\) in (4) has loss \(O(n+m+C)\).
   This applies in any overgroup, independent of the permitted intermediate labels.

3. For the boundedly invertible \(A_p\) in [C782 (5)](Yin_C_A0782_v1.md#a-bounded-inverse-and-its-logarithm) of size \(k\asymp p^3\), computing just the two blocks \(T_a L,J\) costs
   \[
                                C\gg k\log p .
   \]
   The same lower bound holds for any integral lifts giving (1) with those dimensions, the same target and the same bounds on label counts specified in the proof.
   Thus the original loss has at most linear size in the cost including bounded additions.
   This conclusion on the cost uses no growth of the number of prime divisors of \(Q\).

The test does not bound the cost of a different matrix having \(K\) as a Schur complement.
It gives no uniform constant in (4) when the label counts and the constants in (3) grow.
In particular, it leaves open the general linear coefficient question and the [individual and fixed-template questions in A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Argument

### Passing to a scalar pencil

We give the maximal-rank block calculation from [Davidson, Marcoux and Radjavi](../audits/literature/DMR08/Yin_U001.md#finite-dimensional-transitive-invertible), proof of Proposition 5.1, using ordinary minors.
Compare [C420](Yin_C_A0420_v1.md#a-multiplier-of-bounded-word-length).
Choose a scalar evaluation of rank \(s\) and change scalar bases so that its matrix has an identity block of size \(s\) in the top left and is zero elsewhere.
In these bases every coefficient matrix has zero bottom right block.
Indeed varying the associated variable by \(t\), the minor with one extra row and column at that block vanishes identically.
The coefficient of \(t\) is the selected entry, so this entry vanishes.
The conclusion also holds when \(s=0\) or \(s=n\).

Return to the group elements in those bases.
The operator on the first \(s\) input coordinates has rank at most \(s\), and the operator on the remaining coordinates has image in the first \(s\) output coordinates.
This proves \(\operatorname{rk}_G Z\le2s\), since the scalar basis changes are invertible.
Also \(D=UV-QZ\) gives the second lower bound in (2) by subadditivity of range dimension.

Take lists \((g_{jt})_t\) of the distinct labels of column \(j\) of \(U\), and \((h_{ju})_u\) for row \(j\) of \(V\).
Write those columns and rows as
\[
                     \sum_t f_{jt}g_{jt},\qquad
                     \sum_u h_{ju}l_{ju}
\]
with integer columns \(f_{jt}\) and integer rows \(l_{ju}\), respectively.
Let \(F\) collect the former as columns and \(J\) the latter as rows, ordered first by \(j\).
Thus
\[
          FF^*=\sum_g U_g U_g^*,\qquad J^*J=\sum_g V_g^* V_g.
\]
For unit-modulus scalars let \(W\) be the rectangular block diagonal matrix with \(j\)-th block \((z_{g_{jt}h_{ju}})_{t,u}\), allowing empty blocks.
Then \(\|W\|\le\sqrt{ab}\) by the sum of squares bound on each block.
By first expanding the products in the group ring we have
\[
           Q Z[z]=F W J-D[z]
                =[\,F\ \ I_n\,]\begin{pmatrix}W&0\\0&-D[z]\end{pmatrix}
                         \begin{bmatrix}J\\ I_n\end{bmatrix}.          \tag{6}
\]
We have not evaluated a product by multiplying two scalar substitutions.

Suppose \(s>0\).
Fix a nonzero polynomial minor of size \(s\) in \(Z[z]\).
It has integer coefficients, so its maximum absolute value on the torus is at least one, since each coefficient is its Fourier integral against a character.
Choose the variables attaining this maximum.
The corresponding minor of the left side of (6) has absolute value at least \(Q^s\).
On the right restrict the outside factors to the specified rows and columns.
The row volume of the first factor is at most \(\det(I+FF^*)^{1/2}\), and the column volume of the last at most \(\det(I+J^*J)^{1/2}\).
Indeed the full volume is obtained by appending the remaining rows or columns successively.
Each appended vector has distance at least one from the preceding span because of its own identity coordinate.
For the selected rows and columns, make them orthonormal by Gram–Schmidt, pulling out exactly these two selected volumes in absolute value from the determinant.
The middle matrix between orthonormal systems has norm at most \(M\), so its determinant in size \(s\) has modulus at most \(M^s\), by the product of its singular values.
Consequently
\[
                           s\log(Q/M)\le H(F)+H(J).                \tag{7}
\]
For \(s=0\) this is immediate.

### Comparing the two heights

Use \(U\) on the regular space, put \(A=UU^*\) and \(B=FF^*\otimes I\).
We have \(A\le aB\).
In fact for any vector \(v\), the \(j\)-th component of \(U^*v\) is the sum of at most \(a\) translates of the vectors \(f_{jt}^*v\).
Cauchy–Schwarz and summation over \(j\) give the inequality.
For every scalar matrix \(S\) of size \(n\) we also have
\[
               \operatorname{Tr}(A(S\otimes I))
                          =\operatorname{tr}(FF^* S),
\]
by taking the identity coefficient in \(UU^*\).

If \(A\le cB\) for a positive \(c\), then for \(0\le t\le1\) we have
\[
 \begin{split}
 \operatorname{Tr}\big(A(I+tA)^{-1}\big)
    &\ge \operatorname{Tr}\big(A(I+tcB)^{-1}\big)\\
    &=\operatorname{tr}\big(FF^*(I+tcFF^*)^{-1}\big).
 \end{split}
\]
Inversion reverses order on strictly positive operators, by conjugating to compare with the identity.
The trace inequality then follows by sandwiching with \(A^{1/2}\).
Integrating the bounded continuous functions of \(t\) by spectral calculus yields
\[
                       H(U)\ge \tfrac{1}{2c}\log\det(I+cFF^*).
\]
For \(U\ne0\), taking traces in \(A\le cB\) gives \(c\ge1\).
For \(U=0\) the heights are zero.
Hence \(H(F)\le cH(U)\) in every case.
Applying the same proof to \(V^*\) and using \(H(X^*)=H(X)\) gives the corresponding inequality for \(J\).
This proves (2) and its refinement.

### The cost and the determinant

When \(D\) is injective with nonnegative logarithm, eliminating \(QI_m\) leaves the injective Schur complement \(-D/Q\).
The two elimination shears are bounded and invertible, with determinant one by the [product and triangular rules of Lück, Theorem 14.18](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
Both diagonal blocks are injective with dense image by finiteness, so all factors in the elimination are weak isomorphisms.
As in the [injective calculation of C753](Yin_C_A0753_v1.md#statement), multiplicativity gives
\[
                    -\mathcal P_G(K)=(n-m)\log Q-\mathcal P_G(D).
\]
Here \(\mathcal P_G(D)\) is finite by the assumption and boundedness from above.
If \(m\ge n\) this proves (4).
For \(m<n\), use \(\operatorname{rk}_G D=n\), (2) when \(Q>M\) and \((n-m)\log Q\le n\log M\) when \(Q\le M\).
This proves (4) in all cases.

For (5), [C791, the cost of adding a row](Yin_C_A0791_v1.md#the-cost-of-adding-a-row) applies to rectangular submatrices as well.
For \(U\) the stack starts with \(m\) inputs of total height \(m(\log 2)/2\).
The computational rows add at most \(C/2\) to its height, even with repeated free translations.
Append the \(n\) selected output rows as copies for at most \(n(\log 2)/2\) and use monotonicity under row deletion.
For \(V\) interchange \(n,m\).
Computations in overgroups use the identical spectral measures for these blocks by decomposition into right cosets.

### The single prime construction

In the notation of [C782 (4)](Yin_C_A0782_v1.md#integral-corrections-on-the-lines), write \(D_0\) for the diagonal matrix there and \(Z_0\) for the integral correction.
Use
\[
      U=T_a L,\qquad V=J,\qquad Q=p,\qquad
      D=T_a(\zeta-1)D_0,\qquad Z=T_a Z_0
\]
with scalar left multipliers acting on every row.
Here the subscript of \(T_a\) denotes a free letter.
The numbers of labels per column of \(U\) and per row of \(V\) are bounded by \(2R\) and \(R\) with the fixed \(R=2048\).
The diagonal target \(D\) has \(L_D\le4\).
It is injective because \(T_a=(1-a^{-1})t_a\) and \(\zeta-1\) are injective, since \(a,\zeta\) have infinite order and no nonzero square-summable function is constant on their infinite orbits.
The remaining diagonal factor is unitary.
As \(n>5m\) and \(k=2m+3n\), (2) and (5) give
\[
                     k\log p\ll H(U)+H(V)\ll k+C
\]
for all sufficiently large primes.
This proves the last assertion.
The same argument uses only the congruence, sizes and label bounds for changes of the lifts.
For the original \(A_p\) the comparison with the actual loss is [C782 (5)](Yin_C_A0782_v1.md#a-bounded-inverse-and-its-logarithm).

By contrast the second factor \(\Pi J\) of the simultaneous construction in [C787](Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) can use a growing list of labels in a single row.
The monomial argument of C791 treats that particular construction with no need for a uniform label bound on this second factor.

## Current assessment

[Selected decision](#decision-reviewed-label-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:06 |
| status | open |
| reason | The scalar substitutions, height comparison and consequences for bounded additions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The inequalities for arbitrary integral factorizations, circuit cost and the scope of the single prime obstruction. |
| argument | [Argument](#argument) | Maximum rank, determinant on a torus, two height comparisons, Schur elimination, transfer to circuits and the application. |
| dependency | [Polar decomposition](../literature/pdf/AP18.pdf#page=39) | Anantharaman and Popa, Proposition 2.2.4 on pp. 33–34, applied in an enlarged matrix algebra to the nonzero spectral distributions. |
| dependency | [C791](Yin_C_A0791_v1.md#decision-reviewed-cost) | Row increments and the height of a selected submatrix, with the two rectangular sizes counted separately here. |
| dependency | [C782](Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss) | The single prime identity, the row and column labels, the infinite orders, block positions and the loss. |
| dependency | [C753](Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | The determinant calculation for an injective modular target, with a general modulus here. |
| dependency | [Lück](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Theorem 14.18 for triangular factors and products of weak isomorphisms, with the given convention on traces. |
| support | [C420](Yin_C_A0420_v1.md#a-multiplier-of-bounded-word-length) | Maximum-rank variation for comparison, proved directly for scalar minors. |
| support | [C787](Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) | Comparison with the many-prime identity. |

### Decision reviewed-label-cost

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:15 |
| status | proved |
| reason | A scalar minor retains at least half the group rank, and flattening by the distinct labels bounds its height. This accounts for integer additions in every lift of the two single-prime blocks under the stated label limits. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The inequalities for arbitrary integral factorizations, circuit cost and the scope of the single prime obstruction. |
| argument | [Argument](#argument) | Maximum rank, determinant on a torus, two height comparisons, Schur elimination, transfer to circuits and the application. |
| dependency | [Polar decomposition](../literature/pdf/AP18.pdf#page=39) | Anantharaman and Popa, Proposition 2.2.4 on pp. 33–34, applied in an enlarged matrix algebra to the nonzero spectral distributions. |
| dependency | [C791](Yin_C_A0791_v1.md#decision-reviewed-cost) | Row increments and the height of a selected submatrix, with the two rectangular sizes counted separately here. |
| dependency | [C782](Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss) | The single prime identity, the row and column labels, the infinite orders, block positions and the loss. |
| dependency | [C753](Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | The determinant calculation for an injective modular target, with a general modulus here. |
| dependency | [Lück](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Theorem 14.18 for triangular factors and products of weak isomorphisms, with the given convention on traces. |
| support | [C420](Yin_C_A0420_v1.md#a-multiplier-of-bounded-word-length) | Maximum-rank variation for comparison, proved directly for scalar minors. |
| support | [C787](Yin_C_A0787_v1.md#combining-the-two-incidence-constructions) | Comparison with the many-prime identity. |
| support | [DMR08](../audits/literature/DMR08/Yin_U001.md#finite-dimensional-transitive-invertible) | Proof of Proposition 5.1, p. 14, for the maximal-rank block calculation proved here by minors. |
| review | [R744](../audits/reviews/Yin_R_A0744_v1.md#finding) | The rank and height estimates, Schur elimination, the circuit bounds and both comparisons with the previous examples. |

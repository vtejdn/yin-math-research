---
author: Yin
---

# Arbitrary omitted logarithms behind an upper triangular determinant of Mahler measure one

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), the [independent determinant test](Yin_C_A2648_v1.md#statement) for injective inputs controls their complexity by a scalar logarithmic measure.
A singular input can have scalar measure zero with every scalar variable present and still carry any integral group-ring problem.

## Statement

Let \(\Gamma\) be any discrete group.
Use left convolution, regular trace summed on matrix diagonals, trace dimension for rank, and \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the kernel.
For any \(Z\in M_n(\mathbb Z\Gamma)\) with \(n\ge1\), put \(a=\|Z\|_{\ell^1}\) and \(\nu=n-\operatorname{rk} Z\).

There is a **singular** matrix of order \(k\)
\[
                 T=I_k+N-\operatorname{diag}(w_1,\ldots,w_k),
\]
where \(N\) is strictly upper triangular with entries in \(\{0,1,-1\}\), \(N^3=0\), and the \(w_i\) are labels occurring in \(Z\) or the identity.
There are integers \(0\le L\le 3a/2\) and \(0\le s\le 2nL\) such that
\[
  \begin{split}
          k&=2n+3s\le 2n+9na,\\
          \operatorname{rk} T&=2s+\operatorname{rk} Z,\\
          \mathcal P(T)&=\mathcal P(Z)+\nu\log(1+2L).                  \tag{1}
  \end{split}
\]
In particular there is **no** correction for an injective target.
This includes values of negative infinity.
The independent determinant is always
\[
       \det(I_k+N-\operatorname{diag}(x_i))=\prod_{i=1}^k(1-x_i),      \tag{2}
\]
with logarithmic Mahler measure zero and all \(2^k\) binary exponents present.

Thus on any fixed group or class of groups the following tests within the singular family just described suffice for the original questions.

* Individual finiteness of \(\mathcal P\) on this family is equivalent to individual finiteness on all square integral inputs.
* A finite lower bound in terms of \(k\) alone on this family is equivalent to a finite lower bound in terms of order and absolute coefficient sum on all square integral inputs.

Both conversions for bounds preserve explicitness.
Even on a single torsion-free group the infimum on this singular family with no order bound can be negative infinity.
Thus a lower bound using only the logarithmic measure in (2) fails there.

## Argument

### Factoring the target

We first choose an integral \(n\) by \(n\) matrix \(B\), matrices \(P,Q\) of sizes \(n\) by \(s\) and \(s\) by \(n\), and \(G=\operatorname{diag}(g_1,\ldots,g_s)\) such that
\[
                Z=B-P(I_s+G)Q,\qquad
                PP^*=Q^*Q=L I_n.                                    \tag{3}
\]
Every entry of \(B,P,Q\) has modulus at most one.

Before imposing the size condition on \(B\), take one occurrence for each of the \(a\) signed terms, counting multiplicity.
For a term \(\epsilon g\) at \((i,j)\), place \(-\epsilon e_i\) as its column in \(P\), \(e_j^{\mathsf T}\) as its row in \(Q\), and \(g\) on the corresponding diagonal of \(G\).
Take \(B=PQ\) at this stage, so \(Z=-PGQ\).

For each entry \(b=B_{ij}\), replace it by \(b+2t\) of modulus zero or one, with \(t\) an integer and \(|t|=\lfloor |b|/2\rfloor\).
Add \(|t|\) identity occurrences, each with column and row of outer product \(\operatorname{sgn}(t)e_i e_j^{\mathsf T}\) obtained by putting the sign on the column.
Their total contribution to \(P(I_s+G)Q\) is precisely the change \(2t\) at this entry.
This costs at most \(a/2\) occurrences over the whole matrix.

Let \(s_0\le 3a/2\) be the current length and \(L\) the largest diagonal entry of either of \(PP^*,Q^*Q\).
These two matrices are diagonal, and each counts \(s_0\) unit contributions.
Pad each count up to \(L\) independently, using extra identity occurrences with the missing coordinate on one side and zero on the other.
They do not change the first equation of (3).
Then \(s=s_0+2(nL-s_0)\le 2nL\), and (3) holds.
For \(a=0\) this uses \(s=L=0\).

### The triangular matrix

Use block sizes \(n+s,s,n+s\), and set
\[
         N=\begin{pmatrix}
              0 & \binom{P}{I_s}
                        & \begin{matrix} B & P\\ Q & 0\end{matrix}\\
              0 & 0 & \begin{matrix}Q&I_s\end{matrix}\\
              0 & 0 & 0
            \end{pmatrix},
    \qquad
      \operatorname{diag}(w_i)=\operatorname{diag}(I_{n+s},G,I_{n+s}).
\]
Thus \(N^3=0\), and (2) follows by triangularity with independent variables.
The circle mean of \(\log|1-x|\) is zero.
In the group matrix \(T\), the first \(n+s\) columns and the last \(n+s\) rows vanish, giving singularity.
Removing them preserves rank and positive singular law.
Move the middle block row to follow the first \(n\) rows and move the middle block column to follow the columns of \(B\).
This gives
\[
              X=\begin{pmatrix}
                   B&P&P\\
                   Q&D&I_s\\
                   Q&I_s&0
                  \end{pmatrix},
          \qquad D=I_s-G.
\]
The lower right pivot \(K\) has
\[
         K=\begin{pmatrix}D&I_s\\I_s&0\end{pmatrix},\qquad
         K^{-1}=\begin{pmatrix}0&I_s\\I_s&-D\end{pmatrix}.
\]
It has full logarithm zero by swapping its block columns and using the shear identity in [C513](Yin_C_A0513_v1.md#argument).
Its Schur complement is \(B-P(2I_s-D)Q=Z\).
This proves the rank formula and the bound on \(k\).

### The exact kernel correction

Use the [selfadjoint dilation and kernel formula (4) of C2640](Yin_C_A2640_v1.md#metric-correction-for-adjacency).
Indeed the elimination factors \(X\) as
\[
 \begin{pmatrix}I &[P\ P]K^{-1}\\0&I\end{pmatrix}
 \begin{pmatrix} Z&0\\0&K\end{pmatrix}
 \begin{pmatrix}I &0\\K^{-1}\binom{Q}{Q}&I\end{pmatrix}.
\]
Both outside factors are invertible shears of full logarithm zero.
The dilated congruence uses the adjoint of the left factor and the right factor as its two diagonal blocks, so its inverse sends the split kernels to the following graphs.

For \(v\in\ker Z\), the appended column coordinates are
\[
                  -K^{-1}\binom{Q}{Q}v=\binom{-Qv}{-GQv}.
\]
Here and below the stacked matrix acts on the vector after stacking.
For \(u\in\ker Z^*\), the appended row-side coordinates are
\[
                  -K^{-*}\binom{P^*}{P^*}u=\binom{-P^*u}{-G^*P^*u}.
\]
Since \(G\) is unitary, the squared Gram operators including the retained coordinates are \(I_n+2Q^*Q\) and \(I_n+2PP^*\), respectively, restricted to those kernels.
They both equal the scalar \(1+2L\) there.
Polar decomposition gives trace dimension \(\nu\) on each side.
The correction in (4) of C2640 is therefore \(2\nu\log(1+2L)\), and the dilation logarithm is twice the original omitted logarithm.
This proves (1), with the same argument for infinite negative values.

### The two comparisons

If the singular family has a bound \(-J(k)\) with \(J\ge0\) nondecreasing, (1) gives
\[
              \mathcal P(Z)\ge -J(2n+9na)-n\log(1+3a).
\]
For the converse every tested matrix has coefficient sum at most \(2k+k(k-1)/2\).
One can always take finite maxima to obtain nonnegative nondecreasing costs.
Finiteness for individual matrices transfers directly by (1).

Finally the [invertible examples in C2542](Yin_C_A2542_v1.md#statement) on a fixed [torsion-free group of C755](Yin_C_A0755_v1.md#statement) have logarithms unbounded below as the order and coefficient sum grow.
Their images here have the same omitted logarithms.
The order bound in the original uniform question is therefore essential in this triangular family even though (2) has constant logarithmic measure.

## Current assessment

[Selected decision](#decision-reviewed-triangular-encoding)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The restricted triangular family, exact correction at every nullity, coefficient and order bounds, the two equivalent tests and fixed-group unbounded loss. |
| argument | [Argument](#argument) | Balanced factorization, Schur elimination, both Gram operators on the dilation kernel and the conversions including the given torsion-free examples. |
| dependency | [C2640](Yin_C_A2640_v1.md#decision-reviewed-first-betti-bounds) | Congruence formula (4) and the metric interpretation on the kernel of the selfadjoint dilation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Elementary shears and multiplicativity for the full logarithm. |
| dependency | [C2542](Yin_C_A2542_v1.md#decision-reviewed-fixed-hyperbolic-prices) | Boundedly invertible matrices of increasing order with unbounded negative logarithms on a fixed group. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Torsion freedom of the groups used in C2542. |
| support | [C2648](Yin_C_A2648_v1.md#decision-reviewed-exact-mahler-reduction) | Contrast with the injective test at bounded independent logarithmic Mahler measure. |

### Decision reviewed-triangular-encoding

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:52 |
| status | proved |
| reason | The two balanced incidence counts give the exact correction on both sides of the dilation. Even when all the independent variables remain active, the full determinant at measure zero does not bound the omitted logarithm of a singular input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The restricted triangular family, exact correction at every nullity, coefficient and order bounds, the two equivalent tests and fixed-group unbounded loss. |
| argument | [Argument](#argument) | Balanced factorization, Schur elimination, both Gram operators on the dilation kernel and the conversions including the given torsion-free examples. |
| dependency | [C2640](Yin_C_A2640_v1.md#decision-reviewed-first-betti-bounds) | Congruence formula (4) and the metric interpretation on the kernel of the selfadjoint dilation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Elementary shears and multiplicativity for the full logarithm. |
| dependency | [C2542](Yin_C_A2542_v1.md#decision-reviewed-fixed-hyperbolic-prices) | Boundedly invertible matrices of increasing order with unbounded negative logarithms on a fixed group. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Torsion freedom of the groups used in C2542. |
| support | [C2648](Yin_C_A2648_v1.md#decision-reviewed-exact-mahler-reduction) | Contrast with the injective test at bounded independent logarithmic Mahler measure. |
| review | [R2632](../audits/reviews/Yin_R_A2632_v1.md#finding) | Independent review of the normal form, rank, correction, explicit conversions, fixed torsion-free example and the direct inputs. |

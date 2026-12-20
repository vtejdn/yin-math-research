---
author: Yin
---

# All eigenvalue limits near a prescribed matrix approximation

Weak limits of eigenvalue probabilities can differ from the Brown probability even when all translated singular laws converge.
We characterize all these limits for a given sequence of matrices.
The matrices can be changed at their original sizes.
The construction first chooses a nearby sequence attaining Brown measure and then performs compressions of small total relative rank.

## Statement

### A complete order criterion

Let \(n_j\to\infty\), \(A_j\in M_{n_j}(\mathbb C)\), with normalized Hilbert–Schmidt norms denoted by \(\|\cdot\|_2\).
Suppose \(T\) is a square integrable affiliated operator with faithful normal tracial state, and
\[
  \operatorname{law}(|zI-A_j|)\longrightarrow
                   \operatorname{law}(|zI-T|)\quad\text{weakly for area a.e. } z,
       \qquad \|A_j\|_2^2\longrightarrow\|T\|_2^2 .                  \tag{1}
\]
The translated laws count singular values with multiplicity.
Write \(\mu=\mu_T\) for the Brown probability and \(U_\gamma\) for the logarithmic potential of a probability of finite second moment.
Write \(\mu_B\) for the empirical eigenvalue probability of a square matrix \(B\), with algebraic multiplicities.

For a Borel probability \(\lambda\) on the plane the following are equivalent.

1. \(\lambda\) has finite second moment and \(U_\lambda\le U_\mu\) everywhere.
2. There are deterministic \(B_j\) of the original sizes with \(\|B_j-A_j\|_2\to0\) and \(\mu_{B_j}\to\lambda\) weakly.
3. There are such \(B_j\) and deterministic \(C_j\) of the same sizes with
   \[
        \|C_j-A_j\|\to0,\qquad
        \mu_{C_j}\to\mu\ \text{weakly},\qquad
             \frac{\operatorname{rank}(B_j-C_j)}{n_j}\to0 .        \tag{2}
   \]
   Here the first norm is the operator norm.
   The choice of \(C_j\) is allowed to depend on \(\lambda\).

For every sequence as in condition 2 the eigenvalue second moments tend to \(m_2(\lambda)\).
In particular for **uniformly bounded** matrix models converging in star moments to a bounded \(T\) the possible weak eigenvalue limits among all uniformly bounded models of the same limiting star moments are exactly the probabilities in condition 1.
For the construction, if \(\sup_j\|A_j\|\le R<\infty\), one can require \(\limsup_j\max(\|B_j\|,\|C_j\|)\le R\) in condition 3.
If only condition 2 is desired one can keep \(\|B_j\|\le R\) for all \(j\).

Condition 3 permits two kinds of change.
The vanishing norm step may affect full rank, and the vanishing relative rank step may have nonvanishing norm.
The assertion does not replace both requirements on the pair by just one of these restrictions on \(B_j-A_j\).

### An exact statement on the two approximations

The pair in (2) has
\[
       \sup_{a\in\mathbb C}\left|
          \frac{\dim\ker(B_j-aI)}{n_j}-
          \frac{\dim\ker(C_j-aI)}{n_j}
                           \right|\longrightarrow0 .
\]
More generally, on any fixed finite list of matrix polynomials in a variable and its adjoint the difference of the corresponding normalized ranks tends to zero.
The conclusion holds uniformly over coefficients and constant terms at fixed sizes and degree.
It also holds for fixed expressions using relative inverses.
Here all matrix ranks are divided by \(n_j\), without an additional division by the number of columns.
Thus equality of limiting algebraic tests on the pair can coexist with different limiting eigenvalue probabilities.

## Argument

### Necessity and a matching observation

Suppose condition 2 holds.
For any \(\epsilon>0\) the difference can be written as a matrix of norm at most \(\epsilon\) and one of relative rank at most \(\|B_j-A_j\|_2^2/\epsilon^2\), by spectral truncation.
The first changes singular quantiles by at most \(\epsilon\) and the second changes cumulative proportions by at most its relative rank, by [C944](Yin_C_A0944_v1.md#removing-boundedness) and [C948](Yin_C_A0948_v1.md#compactness-and-the-maximal-law).
Thus (1) is preserved, including the second moments by the triangle inequality.
[C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) gives condition 1 and the convergence of eigenvalue second moments.
It is immediate that condition 3 implies condition 2.

We will use two elementary consequences of convergence of probabilities together with second moments.
First their squared moduli are uniformly integrable.
Indeed use the bounded continuous truncations \(\min(|x|^2,L)\) and the second moments to control the integrals of \((|x|^2-L)_+\), then use \(|x|^2\le2(|x|^2-L)_+\) above \(2L\).
Second, if two lists of the same lengths have empirical laws converging to the same probability with convergence of the two second moments to its moment, there are matchings with mean squared error tending to zero.
For this take a large square and divide it into finitely many cells of small diameter with boundaries null for the limit.
Match the common counts in each cell.
The unmatched proportion inside the square on either side is at most the sum of the cell proportion discrepancies, tending to zero, if matches inside a cell are exhausted before going on to arbitrary matches.
The contribution from the tails of the square is uniformly small by uniform integrability, using \(|x-y|^2\le2|x|^2+2|y|^2\) for the unmatched pairs.
Let cell size decrease and square size increase.
For singular laws converging as in (1), including at zero by C947, uniform integrability also implies
\[
               \|A_j P_j\|_2\to0
               \quad\text{if}\quad\operatorname{rank}P_j/n_j\to0    \tag{3}
\]
for orthogonal projections.
Split the squared modulus into its bounded truncation and its uniformly integrable tail and take traces against \(P_j\).

### A compression for one regular polygon

We use the differentiator of [Pereira, Theorems 2.5 and 2.10](../audits/literature/Per03/readme.md#yin), giving a direct proof in the simple spectrum case needed here.
For a \(k\)-by-\(k\) matrix \(D\) with distinct eigenvalues \(\xi_i\) take eigenvectors \(x_i\) forming a basis.
Maximize
\(\prod_{i=1}^k|v^*x_i|\)
on the unit sphere.
The maximum is positive since finitely many proper hyperplanes cannot cover the sphere.
Taking the real derivative in an arbitrary complex direction \(h\) of the logarithm of the product at the normalized vector \((v+t h)/\|v+t h\|\), \(t\) real, gives
\[
         \operatorname{Re} h^*
             \left(\sum_i\frac{x_i}{v^*x_i}-k v\right)=0 .
\]
It follows that \(v=\sum_i x_i/(k v^*x_i)\).
Therefore \(v^*(zI-D)^{-1}v=k^{-1}\sum_i (z-\xi_i)^{-1}\) off the spectrum.
Taking the cofactor in an orthonormal basis starting with \(v\) shows that the orthogonal compression to \(v^\perp\) has characteristic polynomial \(p'(z)/k\), for \(p(z)=\det(zI-D)\).

If the eigenvalues are the children at a vertex \(a\) of positive radius \(r\) in [C949](Yin_C_A0949_v1.md#two-endpoint-laws), then \(p(z)=(z-a)^k-r^k\).
The compression has every eigenvalue equal to \(a\).
On restoring the direction \(v\) as a scalar block with entry \(a\), all \(k\) eigenvalues are equal to \(a\).
A group of \(k\) copies of the same point already has the desired eigenvalues and needs no change.
No assertion of normality of any diagonal block is used.

### Preparing the endpoint lists at the given sizes

Assume condition 1.
By [C948](Yin_C_A0948_v1.md#the-largest-limiting-potential) there are deterministic \(A'_j\) differing from \(A_j\) by vanishing operator norm and with \(\mu_{A'_j}\to\mu\) weakly.
The second moments converge by necessity already proved.
Use the finite mixtures of trees of C949 with limiting root law \(\lambda\) and terminal law \(\mu\).
If the inputs are bounded by \(R\), then \(\mu\) is supported on \(\{|z|\le R\}\) by this approximation, so take all the trees in disks of radius \(R+o(1)\).

Prepare forests at the exact sizes \(n_j\) in which one tree of depth \(d\) and branching number \(k\) uses \(k^d\) positions.
For each fixed mixture of weights \(w\), use \(\lfloor n_j w/k^d\rfloor\) copies of that tree and fill any remaining positions by unchanged zeros.
For a fixed mixture the unused proportion tends to zero, and this rounding changes either endpoint probability by vanishing total variation and its second moment by a quantity tending to zero.
Use the mixtures in sequence sufficiently slowly that both rounding errors tend to zero.
Thus the terminal list \(y_i\) has limiting law \(\mu\), and the list with all descendants of each root replaced by that root has limiting law \(\lambda\), with both second moments converging.
Use
\[
                         \delta_j=\max_{\rm trees}d/k\to0 .
\]
A zero used as filler counts as a one-position tree needing no steps.

By unitary triangularization of \(A'_j\) take a diagonal list \(\xi_i\) matched to the terminal positions with
\[
                       e_j^2=n_j^{-1}\sum_i |y_i-\xi_i|^2\to0 .
\]
Any desired order is possible, successively taking a unit eigenvector at the prescribed eigenvalue and continuing with the complementary diagonal block.
We work in the resulting coordinates, conjugating back at the end.
Order the list by trees.
Call a position bad if \(|y_i-\xi_i|>\sqrt{e_j}+1/j\), so the bad proportion tends to zero.
Define \(C_j\) by changing just the good diagonal entries to \(y_i\).
Then \(\|C_j-A'_j\|\to0\), and its empirical eigenvalue law tends to \(\mu\) by the matching and triangular form.

Let \(P\) project off the bad positions and put
\[
           D_j=P C_j P+\operatorname{diag}(1_{\{i\ {\rm bad}\}}y_i).
\]
This triangular matrix has exactly the terminal diagonal, and its difference from \(C_j\) has rank at most twice the number of bad positions.
It satisfies \(\|D_j-A_j\|_2\to0\).
Indeed (3) and its adjoint version bound the cost of deleting all the bad rows and columns, and the terminal entries on the bad positions have vanishing mean square contribution by uniform integrability.
In the bounded case \(\|D_j\|\le R+o(1)\) by the orthogonal direct sum and the disk control on all the trees.

### Performing every collapse on the same matrix

Keep the block upper triangular form with one diagonal block per tree.
At the first stage arrange the eigenvalues of each nontrivial block into its groups of \(k\) siblings at the last level by unitary triangularization inside that block.
At the next stage the points of the preceding level will each occur \(k\) times.
Group siblings one copy at a time, and continue in this way with their increasing uniform multiplicity until every position of the block carries the root as its eigenvalue.
The required ordering at every stage concerns only a Schur diagonal and does not presume diagonalizability.
A permutation or unitary used for a stage only specifies coordinates for the following compression, which is transported back before comparing matrices.
The whole step preserves block upper triangularity, using only unitary changes within tree blocks and compressions block diagonal in those coordinates.

More precisely, for a current matrix \(X\) take the rank-one projections onto the chosen vectors in the disjoint active \(k\)-by-\(k\) groups and write them as \(P_i\).
Let \(Q=I-\sum_i P_i\).
For their respective parents \(a_i\), replace \(X\) by
\[
                        Q X Q+\sum_i a_i P_i .
\]
Each diagonal group acquires the required eigenvalues by the compression calculation, and the off-diagonal blocks do not contribute to the characteristic polynomial.
The rank of the change is at most \(2\sum_i\operatorname{rank}P_i\), by writing it as a sum with range in \(I-Q\) and a term with initial space there.
For a tree of size \(N=k^d\), each stage uses at most \(N/k\) such directions, so the resulting matrix \(B_j\) satisfies
\[
            \operatorname{rank}(B_j-D_j)/n_j\le2\delta_j .
\]
The operator norm at a step is at most the maximum of the old norm and the absolute values of the restored scalars.
This gives the stated bounded norm conclusion.

For unbounded inputs the squared normalized Hilbert–Schmidt norm increases by at most \(n_j^{-1}\sum_i |a_i|^2\) at a step, by orthogonality.
Within any tree this sum before division by \(n_j\) is at most \(1/k\) times the sum of squared terminal moduli there.
Indeed each group uses \(k\) equal-multiplicity sibling positions whose mean is the parent, and replacing by conditional means only decreases the sum of squares.
Thus
\[
                      \|B_j\|_2^2\le\|D_j\|_2^2+
                                 \delta_j n_j^{-1}\sum_i|y_i|^2
                                    =\|D_j\|_2^2+o(1).
\]
Let \(P_j\) be the initial support of \(B_j-D_j\).
We have \(\|D_jP_j\|_2\to0\) by (3) and \(\|D_j-A_j\|_2\to0\).
On \(I-P_j\) the two matrices agree, so subtracting their common squared norm on this complement yields \(\|B_jP_j\|_2\to0\) as well.
Hence \(\|B_j-A_j\|_2\to0\), while the final eigenvalue list gives the prescribed limit \(\lambda\).
Together with the bad positions estimate this proves condition 3.

For bounded inputs one can rescale \(B_j\) down to the ball of radius \(R\) at cost \(o(1)\) in norm, keeping condition 2.
For \(R=0\) all original matrices vanish and the only possible law is \(\delta_0\).
Uniform bounds and \(\|B_j-A_j\|_2\to0\) preserve all star moments by telescoping and Cauchy–Schwarz.
Conversely any uniformly bounded models of the same star moments satisfy (1), so C947 gives the asserted necessity without requiring a coupling to the original models.

### What the rank comparisons preserve

The scalar kernel comparison follows by restricting either kernel to the kernel of the difference.
Rank is subadditive under sums and cannot increase under multiplication on either side.
Telescoping each monomial and using the adjoint thus bounds the rank of the difference of two evaluations by a constant depending only on the indicated sizes and degree times \(\operatorname{rank}(B_j-C_j)\).
For relative inverses of two rectangular matrices of the same size, writing \(X^\dagger,Y^\dagger\) for the Moore–Penrose inverses,
\[
 \begin{split}
 X^\dagger-Y^\dagger={}&X^\dagger(Y-X)Y^\dagger
       +X^\dagger(I-YY^\dagger)-(I-X^\dagger X)Y^\dagger .
 \end{split}
\]
The second term factors through \(X^*-Y^*\) by inserting
\(X^\dagger=X^\dagger (X^\dagger)^*X^*\) and \(Y^*(I-YY^\dagger)=0\).
The third term factors through \(Y^*-X^*\) by \(Y^\dagger=Y^*(Y^\dagger)^*Y^\dagger\).
This gives a factor at most three in the rank bound per inversion.
The two ranks themselves differ by at most the rank of the difference, proving the last assertions.
None of these rank comparisons require that the common ranks on \(B_j,C_j\) tend to the ranks at the limiting operator.

## Current assessment

[Selected decision](#decision-reviewed-eigenvalue-limits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:10 |
| status | open |
| reason | Decide which eigenvalue limits occur near an arbitrary prescribed model, keeping its sizes and its limiting positive-scale tests. Separate the small operator norm step from the step preserving normalized ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The full equivalence for finite second moment and arbitrary given matrix sizes tending to infinity, the uniformly bounded version, convergence of second moments and uniform rank differences with inverse expressions. |
| argument | [Argument](#argument) | Brown selection, matching endpoint lists, trace-vector compression with exact polynomial, successive orthogonal compressions, accumulated squared norm and rank bounds and the retained rank tests. |
| dependency | [C949](Yin_C_A0949_v1.md#statement) | Terminal and root laws, finite trees with depth cost tending to zero, convergence of second moments and enlarged disk control. |
| dependency | [C948](Yin_C_A0948_v1.md#decision-reviewed-two-budgets) | A change of vanishing operator norm attaining Brown probability at the original sizes. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Potential order and convergence of the second moments including in the case of different algebras. |
| dependency | [C944](Yin_C_A0944_v1.md#removing-boundedness) | Quantile perturbation bound. |
| support | [Per03](../audits/literature/Per03/readme.md#yin) | The differentiator of a finite matrix and trace vectors in Theorems 2.5 and 2.10. The case used here has a direct proof. |

### Decision reviewed-eigenvalue-limits

| Field | Value |
| --- | --- |
| date | 2026-12-20T13:15 |
| status | proved |
| reason | Regularization reaches the Brown law and finite polygonal martingales realize every potential below it. The Schur compression at the original sizes controls the total changed rank, including off-diagonal entries. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The full equivalence for finite second moment and arbitrary given matrix sizes tending to infinity, the uniformly bounded version, convergence of second moments and uniform rank differences with inverse expressions. |
| argument | [Argument](#argument) | Brown selection, matching endpoint lists, trace-vector compression with exact polynomial, successive orthogonal compressions, accumulated squared norm and rank bounds and the retained rank tests. |
| dependency | [C949](Yin_C_A0949_v1.md#statement) | Terminal and root laws, finite trees with depth cost tending to zero, convergence of second moments and enlarged disk control. |
| dependency | [C948](Yin_C_A0948_v1.md#decision-reviewed-two-budgets) | A change of vanishing operator norm attaining Brown probability at the original sizes. |
| dependency | [C947](Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Potential order and convergence of the second moments including in the case of different algebras. |
| dependency | [C944](Yin_C_A0944_v1.md#removing-boundedness) | Quantile perturbation bound. |
| support | [Per03](../audits/literature/Per03/readme.md#yin) | The differentiator of a finite matrix and trace vectors in Theorems 2.5 and 2.10. The case used here has a direct proof. |
| review | [R908](../audits/reviews/Yin_R_A0908_v1.md#finding) | Full statement, including models without a common operator norm bound, the disk bound, the pair of approximations and the distinction from ranks at the limit. |

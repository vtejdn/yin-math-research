---
author: Yin
---

# A rank formula and a logarithmic bound independent of the number of free factors

I obtained this result on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
A system may have many equations and private variables in each group and use the same few variables across all the groups.
Only the number of shared variables enters the error below.
A list of successive shortest vectors suffices once the squared lengths are replaced by their running maxima.
This also gives a way to reduce the remaining sign question to addition of subspaces with no excess total dimension.

## Statement

Let \(J_i\), \(1\le i\le m\), be discrete groups satisfying \(D(J_i)\), the nonnegativity of the omitted-zero logarithmic determinant \(\mathcal P\) for integral square group matrices.
Allow \(m\ge1\).
Use left convolution, regular traces summed on matrix diagonals, real coefficient conjugation and closed images.
On \(G=*_{i=1}^m J_i\) use the actual inclusions.
Write \(d\) for trace dimension and \(\ell=\mathrm t\log\) with the summed trace \(\mathrm t\), counting zero at \(-\infty\).

Over each factor use the actual star-regular closure of \(\mathbb QJ_i\) in the affiliated algebra and any height \(h_i\) of [C676, condition 2](Yin_C_A0676_v1.md#statement).
Let \(R_i\) be any subspace over this closure, also denoting its projection by \(R_i\).
Let \(Y_i\) be an integral group matrix over the same factor with target the ambient space of \(R_i\) and with \(n\ge1\) common inputs.
Set
\[
  Z_i=(I-R_i)Y_i,\qquad Zx=(Z_i x)_i,\qquad
  c_i=h_i(R_i),\qquad R_i^+=R_i+\operatorname{im}Y_i .
\]
For rational scalar subspaces \(V\) of the common inputs, amplified on the group Hilbert space, put
\[
       a_i(V)=d(Z_i V),\qquad
       \delta=\sup_V\left(\dim V-\sum_i a_i(V)\right).
\]
Then
\[
 \boxed{\quad d(\ker Z)=\delta,\qquad
     \mathcal P_G(Z)+\sum_i c_i
         \ \ge\ -\tfrac12\big(n b_m+L_n\big),\quad}                  \tag{1}
\]
where \(b_1=0,\ b_m=(m-1)\log(m/(m-1))<1\) for \(m\ge2\) and
\[
                   L_n=\min\{n\log n,\tfrac12 n(n-1)\log(4/3)\}.
\]
No hypothesis on rank denominators or on products of the factors is needed.
If \(R_i=\operatorname{im}X_i\) for an integral group matrix \(X_i\) over \(J_i\) and
\[
                    T(z_1,\ldots,z_m,x)=(X_i z_i+Y_i x)_i ,
\]
then
\[
 \operatorname{rk}T=\sum_i\operatorname{rk}X_i+n-\delta,\qquad
 \mathcal P_G(T)\ \ge\ \sum_i\big(\mathcal P_{J_i}(X_i)-c_i\big)
                                    +\mathcal P_G(Z)+\sum_i c_i.    \tag{2}
\]
Each private difference is nonnegative.

### Reduction to addition of subspaces

For projections \(P_i\) over the respective closures in \(k\) coordinates with \(\sum_i d(P_i)=k\), suppose the addition map
\[
                 S:\bigoplus_i P_i\longrightarrow \ell^2(G)^k,\qquad (x_i)_i\longmapsto\sum_i x_i
\]
is injective.
The logarithm of \(S\) between these spaces is finite.
Consider the inequality
\[
                    \Theta(P_1,\ldots,P_m)
                    :=\mathcal P_G(S)+\sum_i h_i(P_i)\ge0.            \tag{3}
\]
If \(\sum_i\operatorname{rk} Z_i=n\) and \(Z\) is injective, (3) for \(P_i=(\ker Z_i)^\perp\) implies
\[
                  \mathcal P_G(Z)\ge\sum_i(h_i(R_i^+)-c_i).          \tag{4}
\]

Now assume in addition that all projection dimensions over the respective closures are integers.
This holds, for example, under integral ranks over \(\mathbb QJ_i\).
For \(R_i=\operatorname{im} X_i\), suppose (3) holds through size \(n\), on these factors and for these heights.
Then even for arbitrary nullities and total ranks,
\[
      \mathcal P_G(Z)\ge-\sum_i c_i,\qquad
      \mathcal P_G(T)\ge\sum_i(\mathcal P_{J_i}(X_i)-c_i)\ge0.         \tag{5}
\]
In making this deduction one need only know (3) with \(k=\operatorname{rk} Z\) and \(d(P_i)\le\operatorname{rk} Z_i\).

## Argument

### Subspace estimates

We use [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) for operations in the closures, the rank assertion from rational coefficients and invariance under the actual inclusions.
Each projection is fixed by coefficient conjugation, which fixes the rational group ring and respects the operations including relative inverses.
The height inequalities and subspace conventions are those of [C676](Yin_C_A0676_v1.md#statement).
For an integral scalar column matrix \(D\) with \(n\) rows, C676 (5) gives
\[
 \mathcal P(Z_iD)\ge h_i(\ker(Z_iD))+h_i(R_i+\operatorname{im}(Y_iD))-c_i .
                                                                         \tag{6}
\]
The assertions of (2) follow by eliminating the private coordinates as in [C2415 (6), (7)](Yin_C_A2415_v1.md#eliminating-private-columns).
The closed image of \(T\) is the orthogonal sum of the \(R_i\) and the image of \(Z\).
Restricting to the private kernel complements and the kernel complement of \(Z\) keeps this image, giving the triangular lower estimate there.
The height inequality for \(X_i\) gives \(\mathcal P(X_i)\ge c_i\).

For every \(V\), the rank of the restriction of the stack is at most \(\sum_i a_i(V)\), so \(\delta\le d(\ker Z)\).
For one factor \(V\) equal to the full input gives equality, and (6) at the identity suffices for (1).
Assume \(m\ge2\).
Put \(A_i=Z_i^* Z_i,\ A=\sum_i A_i\).
The \(A_i\) are free over the matrix base with entrywise group trace as expectation by the reduced word rule.
For \(0<s\le1\), by [C2327 (1) and the trial in its proof](Yin_C_A2327_v1.md#common-perturbations-and-the-optimal-constant) there is a real scalar matrix \(K\ge s I\) such that
\[
   \ell(A+s I)\ \ge\ \log\det K-n b_m
                       +\sum_i\left(\ell(A_i+K)-\log\det K\right).      \tag{7}
\]
Indeed the trial there is the average of the base perturbations, real by their resolvent formulas.

### A basis for the common metric

Choose a unimodular integer basis successively by shortest nonzero vectors in the \(K\)-metric and then in its lattice quotients.
Each choice is primitive and can be extended to a basis.
Let \(u_j\) be the logarithm of the squared length at step \(j\), with \(V_j\) the resulting rational prefix and \(V_0=0\).
Put \(\lambda_j=\max_{t\le j}u_t\).
Then
\[
     \lambda_j\ge\log s,\qquad
     \log\det K=\sum_j u_j\ge\sum_j\lambda_j-L_n .                      \tag{8}
\]
The first assertion follows at the first step.
For the second, lifting the next vector with its component along the current one at most half the current length gives \(u_{j+1}\ge u_j+\log(3/4)\).
This gives the second candidate in \(L_n\) by summing the possible losses.

For the other candidate split into maximal consecutive blocks of constant \(\lambda_j\).
In a block of length \(l\) starting at \(t\), the first length is shortest also in the rank \(l\) lattice of that block in the quotient by \(V_{t-1}\).
Its covolume is \(\exp(\sum_{j=t}^{t+l-1}u_j/2)\).
A cube of volume just larger than the covolume in orthonormal coordinates has two points differing by a nonzero lattice vector, by summing its indicator on translates of a fundamental domain.
The squared length of that difference is at most \(l\) times the squared side length.
Letting the volume decrease to the covolume gives
\(l u_t\le l\log l+\sum_{j=t}^{t+l-1}u_j\).
Thus the total cost is at most \(n\log n\).

### The cost at each factor

Use \(a_{ij}=a_i(V_j)-a_i(V_{j-1})\), between zero and one.
We claim
\[
           \ell(A_i+K)-\log\det K
                   \ge -2c_i+\sum_j a_{ij}(-\lambda_j)_+ .             \tag{9}
\]
Let \(D\) consist of the first \(l\) basis columns, where \(\lambda_j<0\) exactly on this prefix.
With \(K_0=D^*KD\), compression bounds the left side below by
\[
                   \ell((Z_iD)^* Z_iD+K_0)-\log\det K_0.
\]
Indeed the original difference is the trace of \(\log(I+Z_iK^{-1} Z_i^*)\) on the output space by the polar decomposition and bounded multiplicativity.
Use \(D K_0^{-1}D^*\le K^{-1}\), by the projection onto \(K^{1/2}\operatorname{im}D\).
For an empty prefix the bound zero suffices.

Put \(Q=\ker(Z_iD)\).
Pivoting on \(Q\), the remaining Schur complement dominates the restriction of \((Z_iD)^* Z_iD\) to its positive support, since \(K_0>0\).
Thus the compressed expression is at least
\[
                -2c_i+2h_i(Q)+\ell_Q(K_0)-\log\det K_0
\]
by (6), where \(\ell_Q\) traces the log of the compression to \(Q\).
These determinant comparisons are those of [C693 (5), (6)](Yin_C_A0693_v1.md#the-contribution-of-a-regularized-row), here without a separate inner trial.
Iterating the subspace and quotient bound [C692 (7)](Yin_C_A0692_v1.md#changing-the-inner-product) as in [C2421 (5)](Yin_C_A2421_v1.md#subspaces-quotients-and-complements) gives
\[
                   2h_i(Q)+\ell_Q(K_0)\ge\sum_{j\le l}(1-a_{ij})u_j .
\]
Indeed the successive scalar metric quotients are \(e^{u_j}\), and the increments of the dimensions of the intersections of \(Q\) with the coordinate prefixes are \(1-a_{ij}\).
Discard the nonnegative heights in one coordinate.
Subtracting \(\log\det K_0=\sum_{j\le l}u_j\) and replacing \(u_j\) by its upper bound \(\lambda_j\) proves (9).

In (7) apply (8) and (9).
For \(t\ge0\), let \(V(t)\) end the prefix where \(\lambda_j<-t\).
Then
\[
 \sum_j\lambda_j+\sum_{ij}a_{ij}(-\lambda_j)_+
      \ge-\int_0^{-\log s}\big(\dim V(t)-\sum_i a_i(V(t))\big)\,dt
      \ge\delta\log s .
\]
This proves
\(\ell(A+s I)\ge\delta\log s-2\sum_i c_i-n b_m-L_n\).
On the other hand \(\ell(A+sI)\le d(\ker Z)\log s+n\log(1+\|A\|)\).
Letting \(s\) decrease to zero proves equality of the dimensions, and subtracting the kernel contribution gives (1) by spectral integration.

### Keeping the private terms when passing to a square matrix

For the data of (3) take \(R_i=I-P_i,\ Y_i=I\) in (1).
The resulting stack is \(S^*\) with the same singular logarithm, so that logarithm is finite.
For (4) factor \(Z\) through \(S^*\) by the restrictions of the \(Z_i\) to \(P_i\).
The hypotheses on ranks give injectivity with dense image between the indicated spaces.
The logarithms of the restrictions are finite by (6).
They add by [multiplicativity between supports](Yin_C_A0675_v1.md#maps-between-subspaces) using [HS07 in finite corners](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
This uses finiteness of both tails for the factors and their relative inverses, available by boundedness and finite omitted-zero logarithms without \(D(G)\).
By (3), (6) at the identity and \(h_i(P_i)=h_i(I-P_i)\), this gives (4).

Assume now the integer dimensions of the last assertion.
The formula (1) gives integer rank for \(Z\), also for every subset of its columns, because \(a_i(V)\) is a factor rank over the closure.
Similarly (2) gives integer ranks on all coordinate submatrices of \(T\).
In particular \(k=\operatorname{rk} Z\) independent shared columns can be selected, successively retaining a column if it increases rank.
Each such increase is one, and skipped columns are already in the closed span.
If \(k=0\) the assertion follows immediately.
Likewise retain independent columns of the \(X_i\) without changing \(R_i\).
By (2) the resulting matrix has full column rank.
Select independent rows until the matrix is square of full rank, by the same argument for the adjoint.
Write \(D_i\) for the corresponding coordinate deletions on each output and \(B\) for the inclusion of the selected shared columns.

The new private image is \(R'_i=D_i R_i\), and the new residual row is
\[
            Z'_i=(I-R'_i)D_iY_i B=(I-R'_i)D_i Z_i B.
\]
The stack \(Z'\) is injective by (2).
It has dense image in the sum of the private image complements, since the square matrix has dense image.
Thus \(\sum_i\operatorname{rk} Z'_i=k\), with each rank at most that of \(Z_i\).
Apply (4) there.
Since \(D_i\) is an integral contraction, the height inequality gives \(h_i(R'_i)\le h_i(R_i)\).
We obtain \(\mathcal P(Z')\ge-\sum_i c_i\).
The input restriction from \(Z\) to \(ZB\) keeps the rank and decreases the output Gram on the same support.
The output contractions to \(Z'\) keep the rank and decrease the input Gram on the same support.
Monotonicity of the traced logarithm, first with a positive regularization, gives \(\mathcal P(Z)\ge\mathcal P(Z')\).
This proves (5) with the claimed restriction on the tests.

## Current assessment

[Selected decision](#decision-reviewed-rational-deficiency)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:42 |
| status | open |
| reason | Independent verification is pending for the uniform bound, the rational deficiency formula and the reduction with retained private terms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All widths, including the integer-rank reduction and the limited family of tests for (5). |
| argument | [Argument](#argument) | Compression, lattice metric, integration, factorization and coordinate selection. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Ranks and subspaces under regular closure and subgroup inclusion. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Identification of the support spaces for multiplicativity. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Heights on the factors, their inequalities, complements and restrictions. |
| dependency | [C692](Yin_C_A0692_v1.md#changing-the-inner-product) | Height inequality in scalar metrics. |
| dependency | [C693](Yin_C_A0693_v1.md#the-contribution-of-a-regularized-row) | Compression and the Schur comparison for a positive perturbation. |
| dependency | [C2327](Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Common trial and its error in (7). |
| dependency | [C2415](Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Triangular comparison with all private matrices. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Projection to a quotient in (5) of that Claim, without its subsequent dimension restrictions. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in corners with finite logarithms. |

### Decision reviewed-rational-deficiency

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:47 |
| status | proved |
| reason | I accept the rank and logarithm estimates without a denominator hypothesis. The reduction of the sign for arbitrary nullities uses integer dimensions and leaves the balanced addition inequality as a hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All widths, including the integer-rank reduction and the limited family of tests for (5). |
| argument | [Argument](#argument) | Compression, lattice metric, integration, factorization and coordinate selection. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Ranks and subspaces under regular closure and subgroup inclusion. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Identification of the support spaces for multiplicativity. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Heights on the factors, their inequalities, complements and restrictions. |
| dependency | [C692](Yin_C_A0692_v1.md#changing-the-inner-product) | Height inequality in scalar metrics. |
| dependency | [C693](Yin_C_A0693_v1.md#the-contribution-of-a-regularized-row) | Compression and the Schur comparison for a positive perturbation. |
| dependency | [C2327](Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Common trial and its error in (7). |
| dependency | [C2415](Yin_C_A2415_v1.md#decision-reviewed-two-shared-inputs) | Triangular comparison with all private matrices. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Projection to a quotient in (5) of that Claim, without its subsequent dimension restrictions. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in corners with finite logarithms. |
| review | [R2397](../audits/reviews/Yin_R_A2397_v1.md#finding) | Independent verification of the full statement, both lattice estimates and the private-coordinate comparisons, including all declared inputs. |

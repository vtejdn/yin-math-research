---
author: Yin
---

# Removing the unbounded denominators at trace excess below two

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the integral elimination step in [S49](../strategies/Yin_S_A0049.md#route).
For a long finite root system of type \(A\), the projection onto the constant direction gives a small rational correction at bounded trace excess.
Dropping the correction leaves an integral matrix.
At the first value of the excess admitting a high diagonal entry, every diagonal entry of this new matrix is at most two.
The finite obstruction at the least eigenvalue minus two then makes the correction unnecessary for positivity.

## Statement

Let \(X\) be a positive semidefinite matrix of order \(k\) over the integral group ring of a torsion-free discrete group \(G\).
Use the left regular representation, group trace \(\mathrm t\) summed on matrix diagonals, trace dimension and the integral \(\mathcal P\) of the natural logarithm on strictly positive singular values.
As in [C2566](Yin_C_A2566_v1.md#statement) let \(c\) count the type components with finite lifts, including isolated vertices.
Write
\[
 b=\mathrm t X-2k+c+\dim_G\ker X,\qquad
                  N=13824 .
\]
If \(b<2\), there is a positive semidefinite **scalar** \(x\in\mathbb ZG\) such that
\[
          \mathrm t x\le 3N^6,\qquad
          \mathcal P(X)\ge\mathcal P(x),\qquad
          \mathcal P(X)>-\infty\ \Longleftrightarrow
          \mathcal P(x)>-\infty .                                  \tag{1}
\]
For injective \(X\) we may take \(x\) injective.
No integrality of von Neumann dimensions is assumed.
By [C2549 (2)](Yin_C_A2549_v1.md#statement) one has \(\|x\|_{\ell^1}\le L(3N^6)\) with \(L(t)=t^5 e^{Ct}\) for the absolute constant there.
Thus the original uniform bound for scalars of this bounded coefficient sum suffices at \(b<2\), even with unbounded \(k\).

Here is a more precise conclusion when a large denominator occurs.
Use the unit pivots and low components of [C2568](Yin_C_A2568_v1.md#orthogonal-coordinates-on-the-low-part).
If a constant component of type \(A_{n-1}\), \(n\ge N\), has a nonzero row sum \(t\) in the centered integral lift there, then
\[
 \|t\|_{\ell^1}\le 3,\qquad
 \begin{cases}
  \mathcal P(X)\ge\log n,\quad\mathcal P(X)\text{ finite},\quad\text{or}\\
  \mathcal P(X)\ge 2\mathcal P(t)
              +(1-\operatorname{rk} t)\log n ,
  \quad \mathcal P(X),\ \mathcal P(t)\text{ finite simultaneously}.
 \end{cases}                                                       \tag{2}
\]
The second branch uses a scalar remainder of exactly \(t^*t/n\) after all the low projections.
Consequently only three distinct terms of absolute coefficient one can still require a negative lower bound in (2).

The finite estimate has an application without a restriction on the excess.
For an arbitrary discrete group take
\[
     S=Y+\sum_i t_i^*t_i/n_i\ge0,\qquad
     R=Y+\sum_i t_i^*t_i,\qquad n_i\ge2
\]
as in [C2567](Yin_C_A2567_v1.md#statement), with integral selfadjoint \(Y\), finitely many integral rows \(t_i\) and integer \(n_i\).
Allow a kernel.
For any subset \(J\) of the rows, suppose
\[
 \begin{split}
   (R-\sum_{i\in J}t_i^*t_i)_{e,aa}&\le2\quad\text{for every position }a,\\
                 \left\|\sum_{i\in J}t_i^*t_i/n_i\right\|&\le1/1536 .
 \end{split}                                                       \tag{3}
\]
Here the first line uses the diagonal of the coefficient at the group identity.
Then
\[
 \begin{split}
  S_-&=Y+\sum_{i\notin J}t_i^*t_i/n_i\ge0,\qquad
  S_+=S_-+\sum_{i\in J}t_i^*t_i ,\\
    \mathcal P(S)+\sum_{i\in J}\log n_i
             &\ge\mathcal P(S_+)\ge\mathcal P(S).
 \end{split}                                                       \tag{4}
\]
Thus arbitrarily long paths can be removed together if their integral contributions cover all diagonal excesses in (3).
The other denominators need no size restrictions.
This gives no general cutoff when (3) fails.

## Argument

### Finite matrices

For the order ten assertion with diagonal two compare the result of Vijayakumar as stated in [Jiang, p. 1](../literature/pdf/Jia25--arxiv-v2.pdf#page=1).
Here is a proof using the finite root calculation of [C2566](Yin_C_A2566_v1.md#constant-components-of-squared-length-two).

Suppose a real symmetric integer matrix with diagonal two is not positive semidefinite.
Choose a principal submatrix of smallest order \(s\) with this failure.
Its graph of nonzero off-diagonal entries is connected.
Suppose \(s\ge11\).
Delete one site leaving a connected graph, for example a leaf of a spanning tree.
The remaining matrix is a Gram matrix of vectors of squared length two.
Its rank is at least nine.
Indeed if the rank were at most eight, take a basis among the vectors.
The prescribed pairings of the deleted vector with the basis determine its orthogonal projection onto their span.
Testing on the basis together with the deleted site bounds the squared norm of this projection by two.
Testing also with any one further vector forces its pairing with the projection.
These are proper principal tests.
One could therefore realize the deleted vector, adjoining an orthogonal direction for the remaining length.

By C2566 the remaining roots have type \(A\) or \(D\) and are signed sums of two distinct unit axes.
The resulting multigraph on the used axes is connected, since edges sharing no axis have zero pairing.
Write \(d\ge9\) for the number of axes.
An extension by the deleted site is equivalent to finding real numbers \(p_i\) on the axes with \(\sum p_i^2\le2\) satisfying one equation
\[
                         \pm p_i\pm p_j=l_{ij}
\]
per edge, with the signs of its root and the prescribed integral pairing on the right.
Indeed projection onto the given coordinates is necessary, and any unused length can again go on a new axis.
This argument applies also to subsystems.
Every proper subset of the edge equations has such a solution by minimality.

Switch signs on axes so that a chosen spanning tree prescribes differences.
On any connected tree so oriented the solutions are an integer list plus a common real shift.
The minimum squared norm is the sum of squared deviations from the mean of the list.
When there are \(a\ge10\) axes and the minimum is at most two, all but at most two entries have one common value and the exceptions differ from it by one in absolute value.
To see this, the variance sum equals the sum of squared pair differences divided by \(a\).
If no value occurs more than \(a-3\) times, there are at least \(3(a-3)\) unequal pairs.
Indeed the sum of squared multiplicities is largest by filling one value to \(a-3\) and putting the remaining three together.
This gives a variance sum strictly above two.
An exception differing by at least two contributes at least \(4(a-2)/a>2\) from its pairs with the repeated value.
Subtracting the repeated value thus gives an integral solution of squared norm at most two.
Two integral solutions of squared norm at most two agreeing in differences on any connected set of at least five axes agree there, since each has at most two nonzero entries and hence they have a common zero there.

Consider first a graph with at least two edges outside the tree.
The tree together with any one such edge is a proper subsystem.
Any extra difference equation that is feasible on this tree holds for every tree solution.
An extra sum equation forces integral or half-integral values on the entire tree.
Strict half-integers are impossible since \(d/4>2\).
Thus if there is any sum equation, the integral solution of squared norm at most two obtained with it satisfies all the others by uniqueness.
With only difference equations the tree itself has a feasible solution and that solution works.

If there is just one edge outside the tree, \(d=s-1\ge10\).
First suppose the graph has a leaf.
The tree has the sparse integral solution just proved.
Deleting the leaf edge instead of the extra edge leaves the cycle on the remaining connected graph of at least nine axes.
If the extra equation is a difference, its feasibility there suffices.
If it is a sum, the solution there is integral by the same half-integer test, and agrees with the sparse solution restricted to those axes.
If there is no leaf the graph is a cycle.
Delete two different edges in separate tests so that the common paths have at least five vertices each.
Each test is on a tree with \(d\) vertices and gives a sparse integral solution after switching signs back.
On a common path the difference of the two solutions is constant up to the edge signs, and has a zero there.
They therefore agree everywhere and solve the full system.

Finally, if the graph is a tree then \(d=s\ge11\).
Delete two different leaf edges in separate tests.
The normalized integral solutions on their respective \(d-1\) axes agree on the common tree, giving one integral solution of all equations with at most three nonzero entries, each of absolute value one.
If there are three, every leaf must be nonzero.
Indeed deleting any zero leaf would leave a solution with three exceptions to the repeated value on at least ten axes, contradicting the variance estimate.
The tree is now either a path or has three leaves and one branch point of degree three.
Cut off a path of three axes containing just one nonzero entry.
For a path at least one of the two ends works since the two end segments are disjoint.
For three leaves a longest arm has at least three edges and only its leaf is nonzero.
In the two remaining components the sum of the two minimum squared norms is at least
\[
                        1-1/3+2-4/(d-3)>2 .
\]
This violates feasibility after deleting just the cut edge.
Thus an extension always exists for \(s\ge11\), a contradiction.

For general integer diagonal entries at most two, a negative diagonal already gives a witness of order one.
A zero diagonal with a nonzero incident entry gives one of order two, and isolated zeros may be ignored.
To handle diagonal one, replace each such index by two indices with diagonal two and mutual pairing zero, copying all pairings to outside indices to both copies.
Use the same rule between different pairs.
In normalized sum and difference coordinates the expanded matrix is the original one scaled on both sides by the diagonal factor \(\sqrt2\) at the doubled indices and one elsewhere, together with a direct summand \(2I\).
A witness in the expanded matrix on at most ten sites therefore gives one in the original matrix on at most ten sites by taking the full pairs it meets.

In a minimal witness there is exactly one negative eigenvalue, by interlacing.
Call it \(-\delta\).
The product of the absolute values of all nonzero eigenvalues is at least one, by the first nonzero coefficient of the characteristic polynomial in ascending degree.
If \(\delta\le1/1536\), the nonnegative eigenvalues, counting zeros, sum to at most \(2s+\delta\).
In fact no zero is possible, since one could use a kernel vector to cancel a coordinate of a negative vector without changing its form.
For \(s=1\) the assertion is immediate by integrality.
For \(2\le s\le10\) the product of the positive eigenvalues would be at most
\[
    2^{s-1}\left(1+\frac{2+\delta}{2(s-1)}\right)^{s-1}
         \le 2^9\exp(1+\delta/2)<1536 ,
\]
a contradiction.
By testing finitely supported vectors it follows that every bounded real symmetric operator \(D\) with integral entries and diagonal at most two satisfies
\[
                    D\ge-I/1536\quad\Longrightarrow\quad D\ge0.       \tag{5}
\]

### Removing several rows

Realize the terms with indices outside \(J\) using the finite blocks of [C2567](Yin_C_A2567_v1.md#what-the-finite-blocks-cost).
Specifically use a block \(I+\mathbf1\mathbf1^*\) of order \(n_i-1\) with the column \(\mathbf1\) all ones, and couple its first site to the original coordinates by \(t_i\).
Use \(R-\sum_{i\in J}t_i^*t_i\) on the original coordinates.
Since the first diagonal entry of the inverse block is \(1-1/n_i\), the Schur complement is \(S_-\).
Adding \(\sum_{i\in J}t_i^*t_i/n_i\) on the original coordinates gives a positive semidefinite matrix by its Schur complement \(S\).
Before addition the regular matrix has integer entries and diagonal at most two by (3), and its negative part has norm at most \(1/1536\).
Hence (5) gives positivity and \(S_-\ge0\).

Now \(S,S_+\) and all the intermediate operators replacing individual \(1/n_i\) by one for \(i\in J\) have a common kernel, by positivity of the summands.
In one such step write the old operator as \(A\), the new one as \(A+(1-1/n)t^*t\), and add \(\epsilon I\), \(\epsilon>0\), to both.
The relative factor is
\[
     I+(n-1)u^*u,\qquad
                   u=n^{-1/2}t(A+\epsilon I)^{-1/2}.
\]
It lies between \(I\) and \(nI\) since \(A\ge t^*t/n\), and \(u\) has rank at most one since it has one row.
By multiplicativity the logarithm increases by at most \(\log n\).
Subtract the common kernel dimension times \(\log\epsilon\) and let \(\epsilon\downarrow0\) by monotone convergence with a finite upper bound.
This proves (4), including the case of infinite negative logarithm.

### One high type

Apply the unit pivots of [C2566](Yin_C_A2566_v1.md#components-and-elimination), setting aside isolated zeros.
From the resulting \(X_*\) back to \(X\) the omitted logarithm increases by a finite nonnegative amount.
All identity diagonal coefficients are now at least two and their total excess above two is less than two.
A positive integral matrix having all identity diagonal coefficients at most two has integer rank and nonnegative logarithm.
Indeed the unit pivots only decrease the remaining identity diagonal coefficients and add one to the rank at each step of reconstruction.
For the remaining low block, the finite components have integer ranks and nonnegative logarithms, and the infinite components have the dense incidence map and the logarithmic lower bound of C2566.
The dimension of the target of that map is the number of axis orbits, an integer.

Thus if there is no high type we may take \(x=1\).
Otherwise there is one high type, with identity diagonal coefficient three.
Write \(Z\) for its scalar diagonal entry.
Use the orthogonal low components of C2568, and let \(W_a\) denote the positive scalar projected Gram contributed by component \(a\).
We have
\[
 S_0=Z-\sum_a W_a\ge0,\qquad
 \operatorname{rk}X_*=v+\operatorname{rk}S_0,\qquad
 \mathcal P(X_*)\ge \mathcal P(S_0)+\sum_{a\ {\rm constant}}\log d_a . \tag{6}
\]
Here \(v\) is the integer rank of the low block and \(d_a\) is the determinant in the simple root basis.
These relations, with simultaneous finiteness of the two logarithms of operators, are [C2568 (2)](Yin_C_A2568_v1.md#logarithm-with-the-kernel-retained) and the preceding rank calculation.
In particular injectivity of \(X\) implies injectivity of \(S_0\).

Take the component of (2) and write its projected Gram as
\[
                     W_i=U_i^*U_i-t^*t/n ,
\]
where \(U_i\) is the centered integral lift.
By [C2568](Yin_C_A2568_v1.md#clearing-the-fixed-denominators) the coefficient sum of \(t\) is at most that of \(U_i\), which is at most \(2\mathrm t W_i\le6\).
Hence
\[
             \mathrm t (U_i^*U_i)\le 3+36/n<4 .
\]
This is an integer at least one, so \(\|U_i\|_{\ell^1}\le\mathrm t (U_i^*U_i)\le3\).
In particular \(\|t^*t/n\|\le9/n\le1/1536\).

Delete this low component and replace \(Z\) by \(Z-U_i^*U_i\), keeping the remaining pairings unchanged.
The resulting integral matrix \(D\) has all identity diagonal coefficients at most two.
Adding \(t^*t/n\) on the high type gives a positive semidefinite matrix, since this just removes the projection of the high columns onto the deleted component in the Gram representation.
Therefore \(D\ge0\) by (5).
Its scalar remainder for the surviving low columns is
\[
                            S'=S_0-t^*t/n\ge0 .
\]
Indeed projection of the last column onto the span of those low columns is determined by their Gram matrix and its unchanged pairings, since an isometry of the generating lists extends to their closed spans.
The argument of (6) applies with the same designation of the last type, irrespective of its new squared length.
Since \(D\) and its low principal matrix have integer ranks, \(\operatorname{rk} S'\) is zero or one.

For rank one the kernel term in C2568 (2) for \(D\) vanishes.
The same is true for \(X_*\) since \(S_0\ge S'\).
The low row Gram for \(X_*\) is the direct sum of the one for \(D\) and the row Gram of the deleted component.
The latter contributes at least \(\log n\).
Thus comparison for the injective \(S_0,S'\) gives
\[
                      \mathcal P(X_*)\ge\mathcal P(D)+\log n\ge\log n .
\]
We may again take \(x=1\).
For rank zero, faithfulness gives \(S'=0\), hence \(S_0=t^*t/n\).
Formula (6) proves the second line of (2) and we take \(x=t^*t\), of trace at most nine.
If \(t\) has at most two nonzero coefficients, multiplication by a group element puts it in an infinite cyclic subgroup or leaves a nonzero integer.
The one-variable integral of \(\log|a+bz|\) is \(\log\max(|a|,|b|)\) for nonzero integral data, by the circle mean formula.
This proves the assertion about the only possible negative case of (2).

### Bounded denominators

Suppose no component as in (2) occurs.
For every infinite component \(W_a\) is integral by C2568.
It is also integral for a constant component of type \(A\) whose lift has zero row sum.
For any other constant component \(d_a W_a\) is integral by the inverse simple Gram formula.
Here \(d_a\le N\) whenever \(W_a\) can be nonintegral, since the non-\(A\) determinants are at most four.
Each nonzero \(W_a\) has trace at least \(1/2\).
Indeed the projection of the identity site of the high type pairs nontrivially with some generating low site of that component, with absolute value at least one by integrality, and that site has squared length two.
Consequently at most six components have nonzero \(W_a\).

Take \(d\) to be the product of the \(d_a\) of constant components with nonintegral \(W_a\), with empty product one.
Then \(x=dS_0\) is positive semidefinite and integral, with trace at most \(3d\le3N^6\).
By (6)
\[
 \mathcal P(X)\ge\mathcal P(S_0)+\log d
                 =\mathcal P(x)+(1-\operatorname{rk}S_0)\log d .
\]
This proves (1), including simultaneous finiteness and the injectivity assertion.

### Scope of the comparison

I used the type calculations of C2566–C2568, checked the local small spectral radius and root system records and the [public discovery search](Yin_C_A2516_v1.md#scope-of-the-comparison), and searched for forbidden submatrices below the least eigenvalue threshold.
The [two-sided spectral radius test](../audits/literature/MS12/readme.md#unaudited-discovery-overview) by itself would not suffice, since there is no upper spectral constraint here.
The [one-sided formulation in Jiang](../audits/literature/Jia25/readme.md#yin) supplies the relevant comparison.
The proof of (5) above does not rely on a classification of the minimal indefinite matrices.
The remaining scalar bound in (1) is open.
In particular (2) does not give a lower bound for all signed trinomials.

## Current assessment

[Selected decision](#decision-reviewed-long-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (1) and (2) for arbitrary positive inputs at excess below two and the simultaneous row removal (3)–(4) for all groups. |
| argument | [Argument](#argument) | Order ten test and spectral gap, finite root blocks, scalar rank dichotomy after dropping one correction, determinant credits and coefficient bounds. |
| dependency | [C2566](Yin_C_A2566_v1.md#decision-reviewed-first-moment) | Unit pivots, finite root systems and axis maps for infinite low components. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | Integral realization of finite paths and the effect of their denominators. |
| dependency | [C2568](Yin_C_A2568_v1.md#decision-reviewed-exact-elimination) | Orthogonal projections, scalar remainder with its rank and kernel contribution, and centered lifts. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | The positive scalar trace bound implies the stated uniform coefficient sum. |
| support | [Jia25](../audits/literature/Jia25/readme.md#yin) | Attribution of the finite test at minus two, proved here independently. |

### Decision reviewed-long-paths

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:34 |
| status | proved |
| reason | The independent review verifies the finite proof, the simultaneous row comparison and the integer rank dichotomy after removing one long path. The estimate uses no rank hypothesis on the given group. Its consequence for the original uniform question is confined to the stated excess range. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (1) and (2) for arbitrary positive inputs at excess below two and the simultaneous row removal (3)–(4) for all groups. |
| argument | [Argument](#argument) | Order ten test and spectral gap, finite root blocks, scalar rank dichotomy after dropping one correction, determinant credits and coefficient bounds. |
| dependency | [C2566](Yin_C_A2566_v1.md#decision-reviewed-first-moment) | Unit pivots, finite root systems and axis maps for infinite low components. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | Integral realization of finite paths and the effect of their denominators. |
| dependency | [C2568](Yin_C_A2568_v1.md#decision-reviewed-exact-elimination) | Orthogonal projections, scalar remainder with its rank and kernel contribution, and centered lifts. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | The positive scalar trace bound implies the stated uniform coefficient sum. |
| support | [Jia25](../audits/literature/Jia25/readme.md#yin) | Attribution of the finite test at minus two, proved here independently. |
| review | [R2575](../audits/reviews/Yin_R_A2575_v1.md#finding) | Independent review of (1) through (6), the threshold and its attribution, the omitted kernel terms and the scope of the scalar reduction. |

---
author: Yin
---

# Conditioning a projection by its intersections and transporting free ranks

For an event and a smaller sigma field, conditional probability is a function with values in \([0,1]\).
Here the input is a projection.
The smaller algebra is seen through the images of its summands.
Even an embedding that does not respect the involution gives a positive contraction on the source side.
Its law is the least dispersed in convex order among all decreasing resolutions that preserve order and integrated dimension and are exact on the smaller lattice.

## Statement

### Conditional dimensions

Let \(M,N\) be von Neumann algebras with faithful normal tracial states, and use the sum on matrix diagonals.
Let \(B\subseteq L^0(M)\) be a unital star-regular complex subalgebra closed for the rank distance and let
\[
               f:B\longrightarrow L^0(N)
\]
be a unital complex algebra homomorphism preserving ranks of all finite matrices.
For a source projection \(W\in M_n(B)\) write \(iW\) for the **range projection** of the idempotent \(f(W)\).
Use \(\dim\) for the trace of a projection in either algebra.
Identify each projection with its right module of affiliated columns.
Thus \(C W\) as a subspace means the range of the matrix \(C W\), and intersections of subspaces are meets.

For a projection \(P\in M_n(N)\), take the **largest** maximizing \(W=W_t(P)\) in
\[
       a_P(t)=\max_{W\in M_n(B)\ {\rm projection}}
               \{\dim(P\wedge iW)-t\dim W\},\qquad 0\le t\le1.       \tag{1}
\]
The following assertions hold.

1. The maximizers specified in (1) exist, decrease in \(t\), and are unique maximizers except at countably many parameters for each \(P\).
   They respect direct sums and order in \(P\), and \(W_t(iV)=V\) for \(0<t<1\).
   They are the spectral projections above \(t\), up to countably many levels, of the positive contraction
   \[
        D(P)=\int_0^1 W_s(P)\,ds\ \in M_n(M),\qquad
           \operatorname{tr}(D(P))=\dim P,\qquad
        \operatorname{tr}\big((D(P)-tI)_+\big)=a_P(t).                       \tag{2}
   \]
   No membership of the integral in \(B\) is asserted.
   For an ordinary inclusion of probability spaces by a smaller sigma field, with \(n=1\), \(B\) all measurable functions of the smaller field and \(P\) an event indicator, \(D(P)\) is its conditional expectation.

2. At the same size, let \(V_s(P)\) be any assignment to every \(P\) of decreasing source projections, order preserving in \(P\), with \(\int_0^1\dim V_s(P)\,ds=\dim P\) and \(V_s(iW)=W\) for \(0<s<1\).
   For the contraction \(D_V(P)=\int_0^1 V_s(P)\,ds\),
   \[
           \operatorname{tr}\big((D(P)-tI)_+\big)
                 \le \operatorname{tr}\big((D_V(P)-tI)_+\big)
                                  \quad(0\le t\le1).               \tag{3}
   \]
   Equivalently \(\operatorname{tr}h(D(P))\le\operatorname{tr}h(D_V(P))\) for every continuous convex \(h:[0,1]\to\mathbb R\).
   For a fixed \(P\), equality just for \(h(x)=x^2\) forces \(V_s(P)=W_s(P)\) almost everywhere.

3. With \(d(P,Q)=\operatorname{rk}(P-Q)\) one has
   \[
    \|D(P)-D(Q)\|_1\le \int_0^1 d(W_s(P),W_s(Q))\,ds\le d(P,Q).
                                                                      \tag{4}
   \]
   For \(f^\sharp(b)=f(b^*)^*\) the contraction of \(I-P\) is \(I-D(P)\).

4. If \(Y\in M_{m,n}(B)\), \(C\in M_{m,n}(L^0(N))\) and
   \[
     C(iW)=i(YW)\quad\text{for all source subspaces }W,
     \qquad \ker C=i(\ker Y),                                       \tag{5}
   \]
   then
   \[
         CP\subseteq Q\quad\Longrightarrow\quad
            Y W_t(P)\subseteq W_t(Q)\quad (0<t<1).
                                                                      \tag{6}
   \]
   Here the inclusion on the left concerns the image of the subspace \(P\), not the range of \(C\) on the whole module.
   In particular (5) holds for \(C=f(Y)(I_n\otimes T)\) where \(T\in L^0(N)^\times\) commutes with \(f(B)\), using entrywise multiplication by \(T\) on the column.

### A consequence for free pencils

Let \(Y_j\in M_{m,n}(B)\), \(0\le j\le l\).
Independently choose \(T_j\in L^0(N)^\times\) commuting with \(f(B)\), and let \(C_j=f(Y_j)(I_n\otimes T_j)\).
They need not commute with one another or satisfy any common analytic bound.
Then
\[
 \max_{P\ {\rm over}\ N}
     \left\{\dim P-\dim\left(\bigvee_{j=0}^l C_j P\right)\right\}
    =
 \max_{W\ {\rm over}\ B}
     \left\{\dim W-\dim\left(\bigvee_{j=0}^l Y_j W\right)\right\}.    \tag{7}
\]
The same value is obtained with \(Y_j\) on all projections over \(M\).
The smallest maximizing projection in \(N\) is the image under \(i\) of the smallest one in \(B\), and likewise in \(M\).

In particular for free Haar letters \(u_j\) in the free group with \(u_0=I\),
\[
       \operatorname{rk}\sum_j C_j\otimes u_j
                     =\operatorname{rk}\sum_j Y_j\otimes u_j .       \tag{8}
\]
The same conclusion holds for the other tuples in [C883 (2)](Yin_C_A0883_v1.md#a-projection-in-the-coefficient-algebra) with a constant letter in position zero.
With \(T_0=I\) the substitution
\[
      b\mapsto f(b)\otimes I,\qquad u_j\mapsto T_j\otimes u_j
                           \quad(1\le j\le l)
\]
preserves all ranks on \(B\otimes_{\mathbb C}\mathbb C F_l\).
This includes the free pair twisted by the two unipotents in the [flag example](Yin_C_A0931_v1.md#sufficient-conditions-and-a-boundary), with arbitrary coefficients in an independent tracial algebra.

## Argument

### The image lattice

Use the [calculus of affiliated columns](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Kernels and ranges of matrices over \(B\) are summands over \(B\), and extend to the corresponding summands over \(L^0(M)\).
Their image under \(i\) is the actual kernel or range for the matrix under \(f\).
Indeed the range is the image of \(YY^\dagger\), the kernel that of \(I-Y^\dagger Y\).
Their images under \(f\) still give these two submodules by the algebraic inverse equations, without a target adjoint.
This also gives preservation of finite sums of subspaces using a row of generators.
For intersections use inclusion and equality of dimensions by the dimension formula.
Both lattice operations are reflected since the ranks are preserved and the traces faithful.
The image lattice is complete in the ambient projection lattice.
Indeed the source lattice is complete by [rank closure and monotone limits](Yin_C_A0417_v1.md#operations-and-limits).
The image of the join of an increasing net dominates its ambient join and has the same trace by normality, and the same comparison works for decreasing meets.
Finite joins and meets then give arbitrary ones.
This proof does not identify the orthogonal complement of \(iW\) with \(i(I-W)\).

Thus the [complete lattice proof of C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) applies on the image lattice.
We recall the points needed for its use here.
The objective in (1) is supermodular and continuous on monotone families.
The join of trials with losses at most \(2^{-j}\) for \(j\ge k\) has loss at most \(\sum_{j\ge k}2^{-j}\), by the two-variable inequality and monotone limits.
The decreasing limit of these joins attains the maximum.
Arbitrary joins and meets of maximizers again maximize.
Comparing two parameters by their join and meet gives the stated decrease even for arbitrary maximizers at the two distinct levels.
This leaves only countably many levels with a gap between the largest and smallest maximizing traces.
For direct sums the largest optimizer is invariant under the diagonal sign separating the two summands.
So is its source representative by the injectivity of \(i\) and compatibility with scalar sign conjugation.
Its two parts must be the largest optimizers on the respective summands.
If \(P=iV\), the loss relative to \(V\) is the sum of the two dimension excesses over \(iW\wedge iV\) with strictly positive weights \(t,1-t\) in the open interval.

### Descent of subspaces

Under (5) one has
\[
              C^{-1}(iZ)=i(Y^{-1}Z)
\]
for a source output subspace \(Z\), where the notation means preimage.
For the inclusion from right to left use the image statement in (5).
For equality compute the two dimensions from the respective kernels and the meets of the respective full ranges with the output subspace.
The dimensions agree by (5) and the image lattice properties.

Suppose \(CP\subseteq Q\), and at level \(t\) put \(W=W_t(P)\), \(Z=W_t(Q)\), \(U=W\cap Y^{-1}Z\).
The map induced by \(C\) on \(P\cap iW\) modulo \(iZ\) has kernel \(P\cap iU\).
Its image lies in the image of \(Q\cap i(Z+YW)\) modulo \(iZ\).
Consequently
\[
 \begin{split}
 \dim(Q\wedge i(Z+YW))-\dim(Q\wedge iZ)
   &\ge\dim(P\wedge iW)-\dim(P\wedge iU)\\
   &\ge t(\dim W-\dim U)\\
   &=t(\dim(Z+YW)-\dim Z).
 \end{split}
\]
The second inequality uses optimality of \(W\) against \(U\).
All dimensions of quotients here can be computed by projection off the subspace divided out.
Thus \(Z+YW\) also maximizes for \(Q\), forcing \(YW\subseteq Z\) by largest choice.
This proves (6).
Taking both maps to be identities shows order preservation.
An invertible \(T\) in the indicated commutant fixes each \(iW\) as a subspace by commuting with \(f(W)\), and hence also fixes \(i(\ker Y)\).
This proves (5) for the asserted products.

### The spectral distribution

The decreasing projections commute.
Their integral exists as a norm limit of Riemann sums, since upper and lower sums for an equal mesh differ by at most the mesh times the identity in operator order.
The projections from either side at \(t\) agree except for countably many \(t\), by the traces.
The projection onto \((t,1]\) for the integral is the join of the projections at \(s>t\).
Indeed on each such projection the integral is at least \(s\) and on the complement of the join it is at most \(t\).
These facts also apply to any decreasing family below.
For \(s<t\), comparison in (1) at the two optimizers bounds \(a_P(s)-a_P(t)\) below and above by \(t-s\) times the dimensions at \(t,s\), respectively.
As \(a_P(1)=0,\ a_P(0)=\dim P\), integration gives
\[
              a_P(t)=\int_t^1 \dim W_s(P)\,ds
                           =\operatorname{tr}\big((D(P)-tI)_+\big).
\]
In the event case (1) maximizes the integral on a measurable set of the conditional expectation minus \(t\).
Its largest maximizer is the set where that function is nonnegative, giving the asserted conditional probability.

For any competing family apply its hypotheses to \(P\wedge iW\) for fixed \(W\).
Order preservation and exactness give
\[
       \dim(P\wedge iW)
          \le\int_0^1\dim(V_s(P)\wedge W)\,ds
          \le t\dim W+\int_t^1\dim V_s(P)\,ds .                     \tag{9}
\]
This proves (3).
Continuous convex functions are uniform limits of convex piecewise linear interpolants, each an affine function plus nonnegative multiples of \((x-t)_+\).
The affine integrals agree.
Conversely these test functions themselves are continuous convex.
For \(x^2\) integrate the tests with weight two.
Equality implies equality of the continuous functions in (3) at every \(t\).
For \(W=W_t(P)\) both inequalities in (9) then are equalities.
Thus \(V_s(P)\) contains \(W_t(P)\) for almost every \(s<t\), and is contained in it for almost every \(s>t\).
Use countably many rational \(t\) and the common one-sided limits of \(W_t(P)\) off the jump levels.
This proves uniqueness almost everywhere.

For projections \(P,Q\), the kernel of \(P-Q\) is the sum of the common range and the common kernel, since \(P\xi=Q\xi\) belongs to the common range.
Hence \(d(P,Q)=\dim P+\dim Q-2\dim(P\wedge Q)\).
Order preservation applied to \(P\wedge Q\) and (2) give the second inequality of (4).
The first follows by integration since \(\|P-Q\|\le1\) and hence \(\|P-Q\|_1\le d(P,Q)\).
Finally the embedding from \(f^\sharp\) takes \(I-W\) to \(I-iW\), since the range of \(I-f(W)^*\) is the orthogonal complement of the range of \(f(W)\) in the affiliated module sense.
The identity
\[
   \dim((I-P)\wedge(I-iW))=n-\dim P-\dim W+\dim(P\wedge iW)
\]
interchanges the objectives at \(t\) and \(1-t\) up to a constant.
Uniqueness off countably many levels gives the complement formula by integration.

### The free calculation

Given \(P\), put \(Q=\bigvee_j C_j P\).
By (6) every \(Y_j W_t(P)\) is contained in \(W_t(Q)\).
Integrating the dimension differences gives
\[
      \dim P-\dim Q
       \le\int_0^1\Big(\dim W_t(P)-\dim\bigvee_j Y_j W_t(P)\Big)\,dt .
\]
The two dimensions on the right decrease separately, so the integral exists.
The supremum of the source objective therefore dominates the target supremum.
The reverse inequality follows by taking \(P=iW\) and using (5) and preservation of joins.
This comparison works as well with the ordinary inclusion into \(L^0(M)\).

For attainment in \(B\), the objective is supermodular.
Indeed the assignment \(W\mapsto\bigvee_j Y_j W\) preserves finite joins and takes meets into meets.
The image dimension of a nested increment grows by at most \(l+1\) times its dimension, by counting the images of the increment under the \(l+1\) maps.
This proves continuity on monotone families.
The same maximizing argument as for (1) gives a smallest maximizer \(W_0\) in \(B\).
For a target maximizer \(P\), almost every \(W_t(P)\) must maximize in \(B\).
They therefore contain \(W_0\).
To see that \(P\) contains \(iW_0\), compare the maximizer of (1) with zero and obtain
\[
   0\le\dim W_t(P)-\dim(P\wedge iW_t(P))\le(1-t)\dim W_t(P).
\]
Let \(t\uparrow1\) along the full-measure set.
The dimension of the image of \(iW_0\) modulo \(P\) is then zero.
Since \(iW_0\) itself maximizes, this proves minimality on the target.
The ordinary inclusion gives it on \(M\) as well.

The free pencil formula of [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) on \(N\) and \(M\) now proves (8).
For arbitrary free group words introduce the suffix variables of [C408](Yin_C_A0408_v1.md#all-matrices-and-the-two-closures).
The relation \(z_{u_j w}=u_j z_w\) for a positive letter and \(u_j z_{u_j^{-1} w}=z_w\) for a negative letter use only positive letters in the pencil.
After substitution these still determine all added variables uniquely by invertibility, and the output equation is the substituted original one.
On affiliated columns the solution spaces project isomorphically to the original kernels.
Their dimensions agree by polar decomposition of the projection map on the summands.
All coefficients of the new positive letters have the form in (8), and the unchanged constant uses \(T_0=I\).
Subtracting the added dimensions from the ranks proves the final assertion.

## Current assessment

[Selected decision](#decision-reviewed-conditional-projection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:14 |
| status | open |
| reason | Check the conditional spectral distribution on a lattice of image subspaces and test its behavior when the separate free letters are multiplied by unrelated invertible operators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The non-star lattice, conditional operator, order and descent, minimum in convex order with uniqueness, distance bounds, duality and exact free rank comparison. |
| argument | [Argument](#argument) | Transport of summands, complete lattice maximization, intersection estimate on a quotient, comparison of integrated tails, smallest maximizing subspace and elimination of inverse letters. |
| dependency | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Existence and level comparisons on complete lattices, with [rank limits](Yin_C_A0417_v1.md#operations-and-limits) in the source. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular summands and relative inverses. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Equality of the maximized dimension difference with the nullity for the indicated tuples. |
| dependency | [C408](Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Positive-letter linearization of free group matrices. |
| support | [C931](Yin_C_A0931_v1.md#sufficient-conditions-and-a-boundary) | The two unipotents as a test beyond the flag criterion. |

### Decision reviewed-conditional-projection

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:19 |
| status | proved |
| reason | The complete lattice of transported ranges yields the conditional law and a sharp quadratic test for the resolution. Level by level descent preserves the full free optimization, including the smallest maximizing projection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The non-star lattice, conditional operator, order and descent, minimum in convex order with uniqueness, distance bounds, duality and exact free rank comparison. |
| argument | [Argument](#argument) | Transport of summands, complete lattice maximization, intersection estimate on a quotient, comparison of integrated tails, smallest maximizing subspace and elimination of inverse letters. |
| dependency | [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Existence and level comparisons on complete lattices, with [rank limits](Yin_C_A0417_v1.md#operations-and-limits) in the source. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular summands and relative inverses. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Equality of the maximized dimension difference with the nullity for the indicated tuples. |
| dependency | [C408](Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Positive-letter linearization of free group matrices. |
| support | [C931](Yin_C_A0931_v1.md#sufficient-conditions-and-a-boundary) | The two unipotents as a test beyond the flag criterion. |
| support | [GB17, §2.3](../audits/literature/GB17/readme.md#yin) | Convex order and the positive-part test recalled at the start of the proof of Theorem 5, p. 294. The compact version is also proved here. |
| review | [R890](../audits/reviews/Yin_R_A0890_v1.md#finding) | Entire theorem and proof. The attribution query on the classical positive-part test is resolved in the GB17 source note. |

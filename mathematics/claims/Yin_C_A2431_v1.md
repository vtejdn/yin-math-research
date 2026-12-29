---
author: Yin
---

# Splitting, complementary coordinates and scalar metrics for addition of free subspaces

I obtained these reductions on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In the addition test of [C2427](Yin_C_A2427_v1.md#reduction-to-addition-of-subspaces), concentrating several subspaces on few scalar coordinates can make an estimate from individual ranks too weak.
One can sometimes use the orthogonal complements in those smaller coordinate spaces instead.
A separate estimate allows different rational flags for different summands, while using the same scalar metric throughout.

## Statement

Use the free product \(G=*_{i=1}^m J_i\) and hypotheses of [C2427](Yin_C_A2427_v1.md#statement) through (3), including \(D(J_i)\) and heights \(h_i\) on the actual star-regular closures of \(\mathbb QJ_i\).
Use \(d\) for the trace dimension and \(\mathcal P\) for the omitted-zero logarithmic determinant with traces summed over matrix diagonals.
Images and sums are closed.
Take subspaces \(P_i\) over the respective closures in \(n\) coordinates with \(r_i=d(P_i)\), \(\sum_i r_i=n\), for which the addition map \(S\) from \(\bigoplus_i P_i\) is injective.
Put
\[
  \Theta=\mathcal P_G(S)+\sum_i h_i(P_i),\qquad N_i=P_i^\perp,\qquad
             a_i(V)=\dim V-d(N_i\cap V)
\]
for rational scalar \(V\) amplified on the group Hilbert space.
Then \(\sum_i a_i(V)\ge\dim V\).

### Two reductions

* If \(\sum_i a_i(V)=\dim V\) for \(0<\dim V<n\), there are two systems of the same kind on \(\dim V\) and \(n-\dim V\) coordinates with respective ranks \(a_i(V)\) and \(r_i-a_i(V)\).
  The sum of their values of \(\Theta\) is at most the original one.
* Suppose \(P_i\) lies in a rational scalar space of dimension \(d_i\).
  Put \(d_0=\sum_i d_i\).
  There is a system of the same kind on \(d_0-n\) coordinates with ranks \(d_i-r_i\), each subspace again lying in a rational scalar space of dimension at most \(d_i\).
  Its value of \(\Theta\) is at most the original one.
  Allow zero coordinates with value zero.

In both assertions the factors and heights stay fixed.

### Scalar metric test

Assume \(n>0,\ m\ge2\).
A metric \(C\) is a real positive definite scalar matrix on the \(n\) coordinates.
Measure every rational subspace using a basis of its full integer lattice.
Write \(l_C(V)\) for the log Gram determinant, zero for the zero space.
Use the [rational flag of the metric in C692](Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric)
\[
      0=V_0<\cdots<V_s=\mathbb Q^n,\qquad
      \lambda_b=\frac{l_C(V_b)-l_C(V_{b-1})}{\dim V_b-\dim V_{b-1}},
           \qquad \lambda_1<\cdots<\lambda_s .
\]
Each successive lattice with its quotient metric is stable after rescaling the metric by \(e^{-\lambda_b}\).
Thus every rank \(j\) sublattice there has log Gram determinant at least \(j\lambda_b\) in the unscaled metric.

For each \(i\) separately, take a rational flag \(0=F_0<\cdots<F_l=\mathbb Q^n\) with an adapted unimodular basis.
Use the increments
\[
       k_j=\dim F_j-\dim F_{j-1},\qquad
       p_j=\frac{a_i(F_j)-a_i(F_{j-1})}{k_j},\qquad q_j=1-p_j.
\]
Write \(N_{ij}\) for the image of \(N_i\cap F_j\) modulo \(F_{j-1}\) in these \(k_j\) coordinates, of dimension \(k_j q_j\).
Choose any constants \(L_j\) for which
\[
        2h_i(N_{ij})+\ell_{N_{ij}}(B)
                        \ge q_j\log\det B+L_j                            \tag{1}
\]
holds at all metrics in this block.
Here \(\ell_N(B)\) traces the logarithm of the compression to \(N\) with inherited trace.
Use \(0\log0=0\) and put
\[
                g_i=\sum_j (L_j+k_j q_j\log q_j).
\]
There are two choices of flag and corresponding values \(w_i(V_b)\).

1. If \(p_j\) are nondecreasing use
   \[
        w_i(V)=\sum_j p_j\big(\dim(F_j\cap V)-\dim(F_{j-1}\cap V)\big).
   \]
2. If the flag refines the metric flag and \(p_j\) are nondecreasing within each metric block, use \(w_i(V_b)=a_i(V_b)\).

One may also take a convex combination of the pairs \((g_i,w_i)\) obtained in these ways, separately for each \(i\).
All choices may depend on \(C\).
Then
\[
  \boxed{\quad 2\Theta\ \ge\
    \inf_C\left\{\sum_i g_i+
       \sum_{b<s}\left(\sum_i w_i(V_b)-\dim V_b\right)
                                      (\lambda_{b+1}-\lambda_b)\right\}.\quad}  \tag{2}
\]
Thus nonnegativity of the sum of the \(g_i\) and of every prefix difference for suitable choices at each \(C\) suffices for the sign.

When projection dimensions over the respective closures are integers, in either choice one can always arrange
\[
         d(N_{ij}\cap V)\le q_j\dim V
                    \qquad(V\text{ rational in the block}).              \tag{3}
\]
With integral ranks over \(\overline{\mathbb Q}J_i\), this permits the explicit constants of [C2421 (2), (3)](Yin_C_A2421_v1.md#statement) on blocks of size at most five.

## Argument

### Operations on the addition map

We use [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) for closure operations, ranks and actual inclusions.
The determinant of each injective addition map used here has finite logarithm by [C2427](Yin_C_A2427_v1.md#reduction-to-addition-of-subspaces).
The restricted integral maps between subspaces over a factor also have finite logarithms by [the height inequality of C676 (1)](Yin_C_A0676_v1.md#statement).
For block operations use [C675](Yin_C_A0675_v1.md#maps-between-subspaces) with [HS07 on the finite corners](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
In particular bounded isomorphisms in the affiliated sense with finite logarithms have inverses with finite positive log tails, so the compositions and triangular elimination below are in the logarithmic ring.
No sign hypothesis on \(G\) is required.
We ignore added zero coordinates, since the isometric integral inclusion and projection back give equality of heights.

The map \(S\) has dense image by dimension balance.
Taking the first coordinates after a unimodular change whose first rows form a basis of the lattice of \(V\) gives a dense image there.
The individual ranks on these coordinates are \(a_i(V)\) by adjunction, proving their sum is at least \(\dim V\).

A unimodular integral change \(D\) on the target, replacing \(P_i\) by \(DP_i\), preserves \(\Theta\).
Indeed \(h_i(DP_i)-h_i(P_i)=\mathcal P(D|_{P_i})\) by the two height inequalities using the integral inverse.
The change in \(\mathcal P(S)\) cancels their sum since \(\log|\det D|=0\).
Thus for an equality as in the first reduction take these first coordinates and write \(\pi\) for projection to them.
In the changed coordinates write the spaces again as \(P_i\), with \(A_i=\pi P_i\), \(B_i=P_i\cap\ker\pi\).
The \(A_i\) have dense sum and the dimensions add to the first block size, so addition is injective.
Addition on the \(B_i\) is injective by restriction and their dimensions add to the second block size.
Decompose each source by \(P_i\ominus B_i\) and \(B_i\).
The addition map is triangular, giving
\[
              \mathcal P(S)=\mathcal P(S_A)+\mathcal P(S_B)
                                         +\sum_i\mathcal P(\pi|_{P_i}).
\]
The height inequality for \(\pi\) now proves the first reduction.

### Complementary coordinates

Let \(D_i\) have columns a basis of the full integer lattice of the chosen rational space of dimension \(d_i\).
It has an integral left inverse, since a primitive lattice extends to a lattice basis.
Write \(P_i=D_i U_i\).
Thus \(h_i(P_i)=h_i(U_i)+\mathcal P(D_i|_{U_i})\) as above.
Put \(U=\bigoplus_i U_i,\ D=[D_1\ \cdots\ D_m]\).
Then \(D\) is onto, and
\[
                   \Theta=\mathcal P(D|_U)+\sum_i h_i(U_i).             \tag{4}
\]
Let \(K=\ker D\) in the scalar coordinates, and let \(E\) have columns a basis of its full integer lattice.
We have \(\mathcal P(D)\ge\mathcal P(E)\).
Indeed over any one factor the height of the scalar \(K\) equals \(\mathcal P(E)\) by the integral left inverse, and applying the height inequality to \(D\) on the full domain gives the comparison.

We have
\[
             \mathcal P(D|_U)-\mathcal P(D)
                        =\mathcal P(E^*|_{U^\perp})-\mathcal P(E).     \tag{5}
\]
In fact factor \(D|_U\) through orthogonal projection from \(U\) to \(K^\perp\), and \(E^*|_{U^\perp}\) through that from \(U^\perp\) to \(K\).
Both projections are injective between spaces of equal dimension with dense image.
For the former this follows from \(D|_U\), and for the latter from \(U^\perp\cap K^\perp=0\) since \(U+K\) has full dimension.
The input Gram of the former and the output Gram of the latter are the identities on \(U,K\) minus the two Grams of the projection from \(U\) to \(K\).
Those two Grams agree off zero in spectral distribution, so the two logarithms of the projections agree.
They are finite since \(D|_U\) has finite logarithm by (4) and the restriction of \(D\) on \(K^\perp\) is boundedly invertible.
This proves (5).

Write \(E_i^*\) for the corresponding column blocks of \(E^*\).
The new spaces are \(P'_i=E_i^* U_i^\perp\), with complements taken in \(d_i\) coordinates.
Their ranks are \(d_i-r_i\), and their addition map is injective by factoring \(E^*|_{U^\perp}\) through these spaces, or by density and the total rank.
Each lies in the rational image of the corresponding block.
Using \(h_i(U_i)=h_i(U_i^\perp)\) and the height inequality for each block restriction in (4), (5) gives the second reduction.

### Estimating the variational terms

The projections are free over the matrix base with expectation given by entrywise group trace.
This follows from the reduced word rule.
Coefficient conjugation fixes the projections and restricts to ordinary conjugation on the scalar base.
Apply [C2430 (2)](Yin_C_A2430_v1.md#statement) with its real restriction and put
\[
    D_i(C)=\log\det C-2h_i(N_i)-W_{N_i}(C).
\]
Since \(h_i(P_i)=h_i(N_i)\) and \(S\) has dense image as well as being injective,
\[
                 2\Theta=\inf_C\{\log\det C-\sum_i D_i(C)\}.            \tag{6}
\]

In the objective for \(W_{N_i}(C)\), choose \(H\) by multiplying the \(C\)-metric by \(q_j\) on the \(C\)-orthogonal successive complements of the flag \(F_j\).
Replace zero multipliers by positive numbers tending to zero.
Then \(\operatorname{Tr}(C^{-1}H)\) tends to \(\sum_j k_j q_j=d(N_i)\).
In the unimodular coordinates the quotient metrics of \(H\) are the corresponding multiples of those of \(C\).
The weighted height comparison [C692 (7)](Yin_C_A0692_v1.md#changing-the-inner-product) gives
\[
    2h_i(N_i)+\ell_{N_i}(H)
             \ge \sum_j\big(2h_i(N_{ij})+\ell_{N_{ij}}(H_j)\big)
\]
where \(H_j\) denotes the metric of the \(j\)-th quotient.
Indeed the initial unimodular change with the transported metric gives equality by its integral inverse, and the coordinate quotient maps are contractions as in [C2421 (5)](Yin_C_A2421_v1.md#subspaces-quotients-and-complements).
Splitting successively from the last block gives exactly the displayed intersections and quotient images.
By (1), including zero dimensional subspaces with no logarithmic term, we obtain
\[
          D_i(C)\le\sum_j p_j\big(l_C(F_j)-l_C(F_{j-1})\big)-g_i .     \tag{7}
\]

For each rational \(F\),
\[
             l_C(F)\ge\sum_b\lambda_b
                          \big(\dim(F\cap V_b)-\dim(F\cap V_{b-1})\big).
\]
Use an integer basis of its lattice adapted to the intersections.
The quotient metric inside \(F\) dominates the metric after projecting off the entire preceding space \(V_{b-1}\), since this allows more vectors in taking distance to that space.
The images of the new columns are a sublattice in the metric quotient, so stability gives the bound.
Equality holds for the full input.
In the first flag choice sum by parts in (7).
Each intermediate \(l_C(F_j)\) has coefficient \(p_j-p_{j+1}\le0\), so substitution gives
\[
            D_i(C)\le\sum_b \lambda_b\big(w_i(V_b)-w_i(V_{b-1})\big)-g_i .
\]
In the second choice apply the same substitution within each successive metric quotient, where the endpoint values are fixed.
The sum of the \(k_jp_j\) within that quotient is \(a_i(V_b)-a_i(V_{b-1})\).
This gives the same inequality for the second choice.
It persists under convex combinations.
Summing by parts in \(b\) and using \(\sum_i w_i(V_s)=n\) proves (2) from (6).

### Choosing the increments

For the first choice start with the whole space, and for the second work separately within each prescribed metric block.
The rank function on a quotient from \(F\) to \(F'\) at a rational subspace with preimage \(V\) is \(a_i(V)-a_i(F)\).
Indeed its kernel is the image of \(N_i\cap V\) in the quotient by \(F\).
This follows also by dimension subtraction for successive images, which does not require the Hilbert space ranges to be closed before taking their closures.
Choose a nonzero rational space minimizing its rank divided by its dimension.
The minimum exists by the finite set of possible integer ranks and dimensions.
By the definition of the minimum, (3) holds on this new piece.
Continue on the quotient.
Every subsequent ratio is at least the preceding one, since a smaller ratio would give a smaller weighted average on the preimage.
This gives the required flags in finitely many steps.

## Current assessment

[Selected decision](#decision-reviewed-addition-flags)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:51 |
| status | open |
| reason | Independent verification is pending for both reductions, the two flag estimates and the construction of the increments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two operations on the addition problem and the scalar metric test with the stated hypotheses on ranks. |
| argument | [Argument](#argument) | Heights on images, complementary coordinates, independent choices of flags, metric comparisons and the construction of (3). |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Operations on subspaces and preservation in larger groups. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity and triangular elimination between supports. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height inequalities, scalar actions and orthogonal complements. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Changes of metric and the rational flag with stable successive lattice quotients. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Metric splitting and the stated low-dimensional bounds. |
| dependency | [C2427](Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Addition problem and finiteness of the singular logarithm. |
| dependency | [C2430](Yin_C_A2430_v1.md#decision-reviewed-linear-penalty) | Exact compressed formula with invariant metrics. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in corners with finite logarithms. |

### Decision reviewed-addition-flags

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:54 |
| status | proved |
| reason | I accept the reductions and estimate (2) with independent choices and convex combinations for each summand. The sign still needs suitable constants and coverage of the metric prefixes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two operations on the addition problem and the scalar metric test with the stated hypotheses on ranks. |
| argument | [Argument](#argument) | Heights on images, complementary coordinates, independent choices of flags, metric comparisons and the construction of (3). |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Operations on subspaces and preservation in larger groups. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Multiplicativity and triangular elimination between supports. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height inequalities, scalar actions and orthogonal complements. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Changes of metric and the rational flag with stable successive lattice quotients. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Metric splitting and the stated low-dimensional bounds. |
| dependency | [C2427](Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Addition problem and finiteness of the singular logarithm. |
| dependency | [C2430](Yin_C_A2430_v1.md#decision-reviewed-linear-penalty) | Exact compressed formula with invariant metrics. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in corners with finite logarithms. |
| review | [R2401](../audits/reviews/Yin_R_A2401_v1.md#finding) | Independent verification of both reductions, all metric comparisons, the rank construction and the eight dependency scopes. |

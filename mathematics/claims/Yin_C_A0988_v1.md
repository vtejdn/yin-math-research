---
author: Yin
---

# One free unit makes the greatest rank extension extreme

On a fixed unital algebra a rank can be a nontrivial average.
After adjoining just one free invertible letter the greatest extension of that rank is extreme among **all** normalized Sylvester ranks.
A matrix of powers of the new letter tests the old nullities against every rational threshold.
This also gives a dense set of exposed points for countable algebras with countably infinitely many free units.

## Statement

### Extreme extensions

Let \(k\) be any field, \(B\) any unital \(k\)-algebra with a normalized Sylvester matrix rank \(\rho\), and \(I\) a nonempty index set.
Write
\[
             A=B*_k k F_I,\qquad
             \mathcal P(R)=\{\text{normalized Sylvester matrix ranks on }R\}
\]
with pointwise convergence, where \(F_I\) is the free group on \(I\).
The greatest extension \(\rho^*\) of \(\rho\) to \(A\), without prescribing any values on the new units, exists by [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum).

1. The point \(\rho^*\) is extreme in \(\mathcal P(A)\).
   In fact it is cut out by simultaneous equalities in continuous affine inequalities valid on the entire space.
   For countable \(A\) it is exposed, meaning that a single continuous affine function on \(\mathcal P(A)\) has this point as its unique maximizer.
2. If \(I\) is infinite the extreme points are dense in \(\mathcal P(A)\).
   Each rank on any finite set of matrices is matched **exactly** by one such point on the entire subalgebra using those letters and \(B\).
   When \(A\) is countable these nearby points can be taken exposed, and \(\mathcal P(A)\) is affinely homeomorphic to the Poulsen simplex.
3. For an infinite field the greatest extension map need not be continuous, already at \(B=k[x]\), with just one new unit.
4. For \(k=\mathbb C\), the rank of the free tracial evaluation with any prescribed tracial coefficient algebra and free Haar letters as in [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) is therefore extreme, regardless of extremality of the old rank.
   This includes the canonical group rank of \(H*F_I\) for any discrete group \(H\).

The star in \(\rho^*\) denotes the greatest extension, with no involution imposed on \(B\) in parts 1–3.

## Argument

### Testing every rational threshold

Choose one of the new units \(u\).
Let \(X\) have \(n\ge1\) columns over \(B\).
For positive integers \(l,h\) set \(d=ln\), \(X_l=I_l\otimes X\).
Take the \(h\)-by-\(d\) matrix \(Y(u)\) with entries \(u^{2^j}\), assigning distinct nonnegative integers \(j\) to all the positions.
Set
\[
               K_{X,l,h}=\begin{pmatrix}X_l\\Y(u)\end{pmatrix}.
\]
We claim
\[
                       \rho^*(K_{X,l,h})=\min(d,l\rho(X)+h).        \tag{1}
\]
Indeed the upper bound holds for every extension by the column count and subadditivity on stacking rows.

For the other direction apply [C982, (3)](Yin_C_A0982_v1.md#the-extension) over \(k\) to the family consisting of \(B\) and a copy of \(k[u_i,u_i^{-1}]\) for each free unit.
Use \(\rho\) and the ranks over the scalar rational function fields of the respective variables.
All these restrictions to \(k\) are the usual rank by Gaussian elimination.
The ring coproduct is \(A\), since the units commute with the common scalars.
The greatest extension with these extra prescriptions is bounded above by \(\rho^*\).

A base formula over \(k\) is just a linear subspace \(V\subseteq k^d\), extended by the same basis columns to each module, by scalar elimination.
For \(r=\dim V\), let \(C\) be a \(d\)-by-\(r\) basis matrix.
The two terms subtracted in (3) of C982 are \(\rho(X_l C)\) and the rank of \(Y(u)C\) over \(k(u)\), by [the image calculation](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
The second rank is exactly \(\min(h,r)\).
In independent commuting indeterminates for the entries of \(Y\), some minor of this size is nonzero, since specializing the matrix to project onto suitably chosen coordinates gives this rank.
Each such minor is a linear combination of squarefree monomials in the entries, by expansion and multilinearity in distinct rows.
Substituting the indicated powers of \(u\) sends distinct squarefree monomials to distinct powers, in every characteristic.
Thus the nonzero minor remains nonzero.
The case \(r=0\) is immediate.

If \(r\le h\), the nullity trial is at most zero.
If \(r>h\), completion of \(C\) to a scalar basis gives
\[
                  l\rho(X)\le \rho(X_l C)+d-r.
\]
Thus the trial is at most \(d-l\rho(X)-h\).
This bounds the supremum by \(\max(0,d-l\rho(X)-h)\), proving (1).

### The restriction of every convex component

For \(\sigma\in\mathcal P(A)\) the two inequalities
\[
                \sigma(K_{X,l,h})\le d,\qquad
                \sigma(K_{X,l,h})\le l\sigma(X)+h                 \tag{2}
\]
are continuous affine inequalities.
Retain equality in each one saturated at \(\rho^*\), for all \(X,l,h\).
Any \(\sigma\) satisfying those equalities restricts to \(\rho\).
Indeed if \(h/l\ge n-\rho(X)\), equality in the first implies \(n-\sigma(X)\le h/l\).
If \(h/l\le n-\rho(X)\), equality in the second implies \(n-\sigma(X)\ge h/l\).
All positive rational thresholds are available, and nullities are nonnegative.
This proves the assertion, including zero nullity.

In a proper convex combination giving \(\rho^*\), each component must satisfy all the retained equalities.
Both components therefore have the prescribed restriction.
Greatestness bounds each component above on every matrix by their average.
Thus they coincide with \(\rho^*\), proving extremality.

### Affine inequalities selecting the whole rank

We now give continuous affine tests selecting all its remaining matrix values.
For a matrix \(Z\) over \(A\) use the finite incidence linearization of [C983](Yin_C_A0983_v1.md#general-matrices-and-the-value-on-subgraphs) on a single vertex with loops, each with edge ring \(k\).
The input leaf always uses the unrestricted trial by that calculation.
Thus for any fixed tuple of scalar subspaces on the loop coordinates there is an upper bound
\[
                          \sigma(Z)\le L(\sigma|_B)                 \tag{3}
\]
for every \(\sigma\in\mathcal P(A)\), where \(L\) is continuous affine.
In fact the greatest extension at that restriction has the infimum of these bounds as its value, by (3) of C983.
The bound at each trial uses only scalar dimensions, the rank of a concatenated matrix on the vertex and the common shift.

The infimum is attained at every given restriction, without a discrete rank hypothesis.
To see this use the nullity objective of C983 on the product of the finitely many scalar subspace lattices, with the input leaf fixed at the full trial.
The dimension of the vertex image is submodular.
Indeed the image for a join is the sum of the images, and the image for a meet is contained in the intersection of the images.
Dimension on projected systems satisfies the modular identity, by applying the [image and kernel rules of C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) to addition on the product of two systems.
Its kernel projects bijectively onto their intersection.
Thus the nullity objective is supermodular and the loss from the supremum is subadditive under joins.
For trials with loss at most \(2^{-j}\), the join of each tail is already the join of finitely many members by finite dimensionality, and so has loss at most the tail sum.
The decreasing tail joins stabilize, giving attainment.

Choose one bound (3) for each \(Z\) attaining equality at \(\rho^*\).
Together with the retained equalities of (2) these single out \(\rho^*\).
For countable \(A\) the list is countable.
Every nonnegative affine slack is uniformly bounded since each matrix rank is bounded by the matrix sizes.
Rescale the slacks to lie in \([0,1]\) and take the negative of their sum with strictly positive summable weights.
This continuous affine function attains its maximum only at \(\rho^*\).

### Infinite sets of letters and a discontinuity

Given a finite list of matrices and any \(\sigma\) on \(A\), use the subalgebra generated by \(B\) and the finitely many letters and their inverses used in the list.
When \(I\) is infinite, the remaining free units give a nonempty new family.
Use the greatest extension of the restriction to this subalgebra.
This gives the exact agreement and density assertions by part 1.

The space of ranks is not a singleton, since the rank induced by sending every letter to one has value zero on \(u-1\), whereas \(\rho^*\) gives it rank one by the rational function extension used in (1).
By [Liu and Zhang, Theorem C](../audits/literature/LZ26/readme.md#yin), a nonempty normalized Sylvester rank space of a unital ring is a Choquet simplex with the pointwise topology.
Their cone order is used for this fact alone.
All comparisons of greatest extensions above are pointwise on matrices.
The space is compact as a closed subset of the product of the compact rank intervals by the rank axioms, and metrizable for countable \(A\).
With the established density, [the characterization of the Poulsen simplex](../audits/literature/LOS78/readme.md#yin) proves the stated affine homeomorphism.

For discontinuity let the ranks on \(k[x]\) be given by evaluations at pairwise distinct \(a_j\in k\).
They converge pointwise to the rank over \(k(x)\), since matrix minors either vanish identically or have only finitely many scalar zeros.
Every extension of the \(j\)-th rank kills the commutator \(xu-ux\) in rank, since \(x-a_j\) has rank zero.
At the generic rank consider the loop matrix
\[
                     \begin{pmatrix}-x&1\\xu&-u\end{pmatrix}.
\]
For every nonzero scalar trial subspace of \(k^2\) both incidence rows are nonzero over \(k(x)\), and they contribute to separate output coordinates.
The vertex image thus has dimension two.
The zero trial has both dimensions zero.
By C983 the greatest rank is two.
Eliminating the unit entry shows that \(xu-ux\) has rank one there.

Finally [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) identifies the greatest rank for free Haar letters with the tracial one when the coefficient rank comes from a tracial star algebra.
For infinitely many letters use any finite subset and the finite subgraph restriction in C983.
The group assertion uses \(B=\mathbb C H\) and the free product trace, which agrees with the canonical trace by reduced words.

## Current assessment

[Selected decision](#decision-reviewed-free-extremes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:47 |
| status | open |
| reason | Determine whether order maximality after free adjoining forces extremality even when the original rank is decomposable. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any field, any input rank, one or more free units, exposure for countable algebras, exact finite agreement and the Poulsen identification for infinite free adjoining, discontinuity and tracial specializations. |
| argument | [Argument](#argument) | A rectangular matrix of powers, threshold tests, finite-dimensional attainment and supporting affine tests, countability, the cited simplex theorems, the commutator calculation and group application. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions and sums of projected formulas and the greatest coproduct rank with rational function ranks on the new factors. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank without new factor prescriptions, the loop incidence formula with full input leaf and finite subgraph restriction. |
| dependency | [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) | Free tracial evaluation and group specialization. |
| dependency | [LZ26](../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C for the sole Choquet simplex inference. The [scope check](../audits/literature/LZ26/readme.md#yin) includes the rank axioms and topology. |
| dependency | [LOS78](../literature/pdf/LOS78--journal.pdf#page=6) | Theorem 2.3 and the [characterization on p. 91](../literature/pdf/LOS78--journal.pdf#page=2) of the nontrivial metrizable Choquet simplex with dense extreme points. |

### Decision reviewed-free-extremes

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:51 |
| status | proved |
| reason | A single letter tests all rational thresholds using squarefree expansions of minors in its powers. The saturated inequalities fix the old rank in every component and the greatest property then forces equality. Finite-dimensional attainment supplies affine equalities selecting each remaining value. The simplex inputs apply to the full rank space. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any field, any input rank, one or more free units, exposure for countable algebras, exact finite agreement and the Poulsen identification for infinite free adjoining, discontinuity and tracial specializations. |
| argument | [Argument](#argument) | A rectangular matrix of powers, threshold tests, finite-dimensional attainment and supporting affine tests, countability, the cited simplex theorems, the commutator calculation and group application. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimensions and sums of projected formulas and the greatest coproduct rank with rational function ranks on the new factors. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank without new factor prescriptions, the loop incidence formula with full input leaf and finite subgraph restriction. |
| dependency | [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) | Free tracial evaluation and group specialization. |
| dependency | [LZ26](../literature/pdf/LZ26--arxiv-v1.pdf#page=2) | Theorem C for the sole Choquet simplex inference. The [scope check](../audits/literature/LZ26/readme.md#yin) includes the rank axioms and topology. |
| dependency | [LOS78](../literature/pdf/LOS78--journal.pdf#page=6) | Theorem 2.3 and the [characterization on p. 91](../literature/pdf/LOS78--journal.pdf#page=2) of the nontrivial metrizable Choquet simplex with dense extreme points. |
| review | [R946](../audits/reviews/Yin_R_A0946_v1.md#finding) | All four conclusions, scalar substitutions in every characteristic, affine tests and density, both source identifications, discontinuity and tracial application. |

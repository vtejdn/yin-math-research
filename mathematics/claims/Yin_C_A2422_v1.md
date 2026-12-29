---
author: Yin
---

# Convex decompositions lift from limiting ranks to simultaneous limits of traces and ranks

For [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) I asked on 29 December 2026 UTC what happens to the tracial comparison in [S116](../strategies/Yin_S_A0116.md#route) after taking closures.
The rank of a matrix need not be continuous in the trace.
Nevertheless on a free unitary tuple every convex decomposition of a limiting rank can be lifted, even when the limiting trace is fixed in advance.
In the reverse direction a single rank can accompany **all** the limiting traces.

## Statement

### Two spaces of joint limits

Let \(I\) be a nonempty set and \(k\subseteq\mathbb C\) a subfield closed under complex conjugation.
Write \(A=kF_I\), with the group involution.
Let \(T\) be the space of tracial states of the full \(C^*(F_I)\), with word moments as coordinates.
Write \(P\) for the normalized Sylvester matrix ranks on \(A\), with the topology of pointwise convergence on matrices.
For a law \(\tau\in T\), let \(r_\tau\) be the matrix rank in its tracial representation, with summed traces on matrix diagonals.

Take either of the following classes \(\mathcal U\).

* Allow arbitrary tuples of unitaries in von Neumann algebras with a faithful normal tracial state.
* Use just tuples of unitary matrices with normalized matrix trace, of arbitrary positive finite size.

Set
\[
     K=\overline{\{(\tau,r_\tau):\tau\text{ from }\mathcal U\}}
               \subseteq T\times P,\qquad
     B=\operatorname{pr}_T K,\qquad F=\operatorname{pr}_P K .
\]
In each case these sets are compact convex.
In the matrix case use direct sums in proportions approximating the desired weights.
In the general case \(B=T\).
In both cases we have the following conclusions.

1. For \((\tau,r)\in K\), every proper convex decomposition \(r=t r_1+(1-t)r_2\) in **all of** \(P\) lifts to
   \[
        (\tau,r)=t(\tau_1,r_1)+(1-t)(\tau_2,r_2),
                  \qquad(\tau_i,r_i)\in K .
   \tag{1}
   \]
   Thus \(F\) is a closed face of \(P\).
   The projection to ranks takes every face of \(K\) onto a face of \(P\).
   A pair is extreme exactly when its rank is extreme in \(P\) and its trace is extreme in the fiber of that rank.
2. Let \(g\) be the rank of the free group trace over \(k\).
   It is a greatest rank on \(A\), is extreme, and
   \[
                      B\times\{g\}\subseteq K .
   \tag{2}
   \]
   Hence the fiber over \(g\) is a closed face of \(K\) affinely homeomorphic to \(B\).
   In particular at the trivial character the accompanying rank need not be the rank of that character.
   In every pair \((\tau,r)\in K\) one has \(r_\tau(X)\le r(X)\) for every matrix \(X\).

The faces \(F\) in part 1 are proper.
For example \(u-2\), for any generator \(u\), has rank one throughout these faces by the geometric series, while it has rank zero at the character of \(A\) taking \(u\) to \(2\) and the other letters to \(1\).
The trace of a pair refers throughout to the original moment limit, including in (1).

## Argument

### Passing to a complete regular ring

Fix \((\tau,r)\in K\).
Use models from \(\mathcal U\) with ambient algebras \(M_j\) and traces \(\tau_j\), converging along an ultrafilter to both indicated limits.
We can include an auxiliary index \(m\ge1\) tending to infinity along that filter, for instance by taking the set of neighborhoods of the pair times the positive integers and extending the tail filter.
In the finite matrix case use the full matrix algebra as ambient algebra.
Take
\[
           D=\prod_j L^0(M_j)\ \big/\!
                    \left\{(x_j):\lim_{\omega}\operatorname{rk}_{\tau_j}(x_j)=0\right\},
\]
using all affiliated elements, without a norm bound.
Scalar subadditivity and the product inequalities make the denominator a two-sided ideal.
Matrix ranks descend by the sum bound on entry errors, and give a faithful normalized rank \(d\) with \(d(X^*)=d(X)\).
The given unitaries define a star homomorphism \(A\to D\) on which \(d\) induces \(r\).

This ring is complete in rank distance.
For a Cauchy sequence take a subsequence with successive distances less than \(2^{-l}\) at step \(l\).
In each coordinate continue along its representatives up to the auxiliary index, stopping just before the first failure of the corresponding inequalities.
Each fixed finite prefix is retained on a set in the ultrafilter.
The selected last terms give a limit by summing the tails.
The same applies at every matrix size by the entry bounds.

Use Moore–Penrose inverses \(X^\dagger\) of rectangular matrices over the individual affiliated rings.
They exist by polar decomposition and inversion on the support, with the [relative inverse conventions](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) used in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
They pass to \(D\) and are continuous in rank distance by the bound
\[
                d(X^\dagger-Y^\dagger)\le 3d(X-Y).
 \tag{3}
\]
Indeed, writing \(a=X^\dagger\), \(b=Y^\dagger\), use
\[
      a-b=a(1-Yb)+a(Y-X)b+(aX-1)b .
\]
In the first term replace \(a\) by \(aa^*X^*\) and subtract \(Y^*\) from \(X^*\).
In the last replace \(b\) by \(Y^*b^*b\) and subtract \(X^*\) from \(Y^*\).
This proves (3) already in each coordinate.
Left and right supports \(XX^\dagger,X^\dagger X\) are projections of rank \(d(X)\).
Every projection in \(D\) lifts to projections by taking supports, since a projection is its own Moore–Penrose inverse.
Uniqueness follows from uniqueness of the orthogonal projections onto the two images of \(X,X^*\), and inversion between these summands.

Let \(D_0\) be generated from the image of \(A\) by ring operations, adjoints and entries of such inverses iterated finitely many times, and let \(E\) be its rank closure in \(D\).
Both are closed under these matrix operations by construction and (3), respectively.

### Transporting arbitrary convex components

Suppose \(s\) and \(r-s\) are unnormalized Sylvester ranks on \(A\), allowing zero.
We transport both to \(E\), where they will add to \(d\).
Here is the argument to justify the use of [the interval method of C991](Yin_C_A0991_v1.md#passing-from-the-original-equations-to-the-regular-closure) in this product, which need not be an affiliated ring of a tracial von Neumann algebra.

A positive primitive formula is a projected system of homogeneous linear equations over \(A\), evaluated here on columns from the left \(A\)-module \(D\).
By [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) it has nonnegative additive dimensions for \(s,r-s,r\), adding under coordinate projection and its kernel.
These rules scale by the mass of an unnormalized rank.
For \(r\) the dimension equals \(d\) of the actual image projection.
Indeed for the formula \(\exists y,\ Bx+Cy=0\) this projection has dimension
\[
                     \#x-d([B\ C])+d(C)
\]
where \(\#x\) counts the \(x\) coordinates.
Take the projection onto the kernel of the full system by its Moore–Penrose inverse.
Then project to the \(x\) coordinates using that matrix on this summand, whose kernel there has dimension \(\#y-d(C)\).
Here for any projection \(p\) and matrix \(H\), the kernel inside \(p\) has projection \(p-(Hp)^\dagger Hp\), giving the calculation by additivity on orthogonal projections.

All these image projections are over \(D_0\).
Conversely graphs of all matrices over \(D_0\) are given on \(D\) by projected systems over \(A\).
For \(y=X^\dagger x\) impose
\[
                      y=X^*z,\qquad X^*(x-Xy)=0 .
\]
These conditions give exactly the inverse graph by the two supports.
Adjoints can be moved to the original coefficients, since taking adjoints commutes with the inverse operation.
Graph composition, sums and coordinate selection preserve the description.
This proves the assertion by induction and gives every projection image over \(D_0\) by taking a graph image.

If one formula is included in a second on \(D\), intersection with the second costs zero \(r\)-dimension.
Both summands therefore lose zero, by monotonicity on all modules.
Thus each gives a well-defined monotone dimension on the actual projection images.
Images under matrices over \(D_0\) have dimension equal to that of the domain minus that of the kernel there, by projecting a restricted graph in both directions.
Using image dimensions defines complementary ranks on \(D_0\).
Indeed images of products give both upper bounds, sums in separate coordinates add, and a triangular image projects onto the lower diagonal image with kernel containing the upper diagonal image.
For original matrices this gives the prescribed ranks by the image formula in C982.
Both extensions are bounded by \(d\), so the rank difference bound extends each continuously to \(E\), still adding to \(d\).
Write \(\widetilde s\) for the first.

### Central cuts suffice

For each central projection \(z\) of \(E\) consider the unnormalized rank
\[
                        d_z(X)=d(zX)
\]
using diagonal copies of \(z\).
We claim \(\widetilde s\) belongs to the pointwise closed convex hull of these ranks, including zero.

We give the projection comparison in \(E\).
At each matrix size arbitrary joins of projections exist.
For finite joins take the image projection of the concatenation.
The increasing net of these joins is Cauchy in rank distance because the distance for comparable projections is the difference of ranks and their ranks are bounded.
Completeness and continuity of multiplication give the least upper bound.
For a projection \(p\) the join of all left supports of \(Xp\), with \(X\) in the same full matrix ring, is its central support.
Indeed left multiplication preserves the resulting image since it preserves the family of ranges in the sense of mapping each into another one.
To pass this inclusion to the join, the kernel of the component outside the join contains every such range and hence their join.
Applying the same argument to adjoints proves commutation.
Commutation with the matrix units gives a diagonal repetition of a central projection of \(E\).

For projections \(p,q\) in a common size take a maximal family of equivalences of pairwise orthogonal pieces on either side, by unions of chains.
An equivalence uses two matrices realizing mutually inverse maps between the summands, zero off the indicated domain projections.
There are at most countably many nonzero pairs since each has positive \(d\)-rank.
Their maps and inverses sum in rank distance by the bound on the total ranks, giving an equivalence of the two sums.
If the unmatched projections \(p_0,q_0\) satisfied \(q_0 Xp_0\ne0\), its supports would give one more matching by its Moore–Penrose inverse.
Thus \(q_0\) is orthogonal to the central support \(z\) of \(p_0\).
On \(z\), the \(q\) summand embeds as a summand of \(p\), and on \(1-z\) the reverse holds.
This proof uses the comparison argument in [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) entirely inside \(E\).

For any rational linear combination \(L\) of finitely many rank values, clear positive denominators.
For all unnormalized ranks the resulting form is rank on \(p\) minus rank on \(q\) for two projections, by block diagonals, passage to supports and zero padding.
The supports have the same rank for **every** rank on \(E\) by the factorizations in both directions.
For this difference the value at \(\widetilde s\) is at most that at \(d_z\).
Indeed the contribution of \(1-z\) is nonpositive, and on \(z\) the difference for the complementary rank \(d-\widetilde s\) is nonnegative.
This proves the claim, since any strict separation on finitely many coordinates can be taken rational by the rank bounds.

### Lifting central cuts in the models

For a fixed \(z\) take representatives \(z_j\) which are projections in the original algebras.
Each generator \(U_j\) commutes with \(z_j\) up to error tending to zero in rank along the ultrafilter.
Its compression to \(z_j\) agrees with a unitary in that corner except on a summand of rank at most
\[
                           \operatorname{rk}_{\tau_j}((1-z_j)U_j z_j).
 \tag{4}
\]
Indeed on the kernel of this map inside \(z_j\), \(U_j\) gives an isometry into \(z_j\).
Extend it to a unitary there.
The complements of its two equivalent projections are equivalent since they have equal traces on each central cut of the corner, by the [projection comparison theorem](../literature/pdf/AP18.pdf#page=44) and faithfulness.
Do the same on \(1-z_j\).

The resulting block unitaries agree with the original generators modulo rank tending to zero.
Since there are no other relations, the two corners give models in the same class whenever of nonzero weight.
In the ultralimit their unnormalized matrix ranks on \(A\) are the restrictions of \(d_z,d_{1-z}\).
Their unnormalized word moments add in the limit to \(\tau\).
Indeed word differences have norm at most two and rank tending to zero, so their traces tend to zero.
Consequently \(d_z|_A\) occurs as the rank component of a subpair of \((\tau,r)\), meaning a pair \(a\) such that both \(a\) and \((\tau,r)-a\) are nonnegative multiples of members of \(K\).
At weight zero take the zero pair, since all coordinates are bounded before weighting.

All such subpairs form a compact convex set.
Use the equations \(a+b=(\tau,r)\) with \(a,b\) in the compact convex set of multiples of \(K\) by numbers in \([0,1]\).
The projection of this set of subpairs to ranks therefore contains \(s\) by the central cut argument.
Taking \(s=t r_1\) gives (1), with the weight determined by evaluation at one.
The face and extremality assertions now follow from the definition of a face.

### One rank over the entire trace projection

Every rank over \(kF_I\) extends to \(\mathbb C F_I\) by [the natural field extension of Jiang and Li](../audits/literature/JL21/Yin_U002.md#jl21-u002).
On any finite alphabet [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) over the scalars gives the free group trace rank as the greatest complex rank.
Restriction therefore gives the greatest rank over \(k\) on every finite list, hence on the entire algebra.
Greatest implies extreme, since either component in a proper convex decomposition could only decrease any given value.

The map \(\tau\mapsto r_\tau(X)\) is lower semicontinuous.
On a common bounded interval for \(X^*X\) approximate its support from below by continuous functions \(h_m(t)=\min(mt,1)\).
The summed traces of these functions are continuous in moments by uniform polynomial approximation, and their supremum is the rank.
This proves the inequality in part 2.

For general tracial laws work on a finite alphabet containing every specified coordinate.
Place the tuple inside a \(\mathrm{II}_1\) factor, for example by taking the tracial free product with \(L(F_2)\).
For a nonscalar input algebra the reduced word proof with a diffuse first factor in [C2419](Yin_C_A2419_v1.md#from-a-diffuse-algebra-to-a-factor) applies with \(L(F_2)\) first and any nonzero centered element of the input in the last orthogonality test.
For scalar input just use \(L(F_2)\), the free product of two diffuse circle algebras by the group trace.
By [the internal realization in C977](Yin_C_A0977_v1.md#realization-in-a-factor), with scalar coefficients, there are unitary tuples arbitrarily close in operator norm having exactly the greatest rank on every matrix of that alphabet.
Extend by identities outside the alphabet.
This gives (2) in the general case.

In the finite matrix case, on a fixed finite alphabet first approximate the free group trace in moments by matrix tuples.
For each finite set of nonidentity reduced words, prescribe the actions of the generators on the finite set of group elements visited by their paths from the identity.
Each partial permutation extends to a permutation of this set.
The resulting finite quotient has all these words nonidentity and its regular representation gives them trace zero.
By lower semicontinuity and the greatest upper bound this gives matrix tuples with ranks arbitrarily close to \(g\) on any finite list.

Independently choose a matrix tuple with the desired moment approximation to an element of \(B\).
Repeat both tuples to a common matrix size.
For each required rank lower bound from the first tuple take a minor witnessing the corresponding ordinary rank, omitting zero bounds.
All these minors remain nonzero simultaneously on a dense set of unitary tuples of this size.
Indeed along a real analytic path from the first tuple to the second given by unitary exponentials, the product of their determinants is nonzero at the start and hence nonzero arbitrarily close to the end.
The word entries, including inverses, are real analytic on this path.
Thus we obtain both approximations simultaneously, again setting any unused letters to one.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-joint-limits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:13 |
| status | open |
| reason | The lifting proof and all conclusions for both classes of joint limits await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two joint closures, simultaneous lifting, facial projections and the fiber of the free rank. |
| argument | [Argument](#argument) | Complete ring of sequences modulo vanishing rank, projected equations, comparison and central cuts, unitary corrections and simultaneous approximation. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Additivity and monotonicity of dimensions on projected equations including their matrix images. |
| dependency | [C991](Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | Interval and central support arguments for tracial ranks, adapted and justified for the product here. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest rank at free Haar generators and realization near any unitary tuple in a factor. |
| dependency | [C2419](Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Reduced word proof with a diffuse first algebra in the tracial free product. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Extension of Sylvester ranks along field extensions by the normalized infimum. |
| support | [AP18](../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 for comparison in the original finite corners. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Separation, polynomial approximation and spectral calculus. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products. |
| support | [JZ19 U001](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverse conventions and their use in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns). |

### Decision reviewed-joint-limits

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:19 |
| status | proved |
| reason | I accept the proof in both classes. Central cuts suffice for a lifting in the joint closure, and the unrestricted trace fiber at the greatest rank refers to the corresponding trace projection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two joint closures, simultaneous lifting, facial projections and the fiber of the free rank. |
| argument | [Argument](#argument) | Complete ring of sequences modulo vanishing rank, projected equations, comparison and central cuts, unitary corrections and simultaneous approximation. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Additivity and monotonicity of dimensions on projected equations including their matrix images. |
| dependency | [C991](Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | Interval and central support arguments for tracial ranks, adapted and justified for the product here. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest rank at free Haar generators and realization near any unitary tuple in a factor. |
| dependency | [C2419](Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Reduced word proof with a diffuse first algebra in the tracial free product. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Extension of Sylvester ranks along field extensions by the normalized infimum. |
| support | [AP18](../literature/pdf/AP18.pdf#page=44) | Theorem 2.4.8 for comparison in the original finite corners. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Separation, polynomial approximation and spectral calculus. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products. |
| support | [JZ19 U001](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverse conventions and their use in [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns). |
| review | [R2393](../audits/reviews/Yin_R_A2393_v1.md#finding) | Independent verification of the full statement and proof, including extension to the metric product, projection comparison, cutting the unitaries and both approximation arguments. |

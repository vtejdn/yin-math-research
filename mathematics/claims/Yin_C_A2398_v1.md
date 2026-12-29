---
author: Yin
---

# No finite matrix size detects division points even on a fixed free algebra

On 29 December 2026 UTC I followed the scalar example of [C2393 v2](Yin_C_A2393_v2.md#decision-reviewed-division-face) to test finite matrix levels in [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) along [S116](../strategies/Yin_S_A0116.md#route).
Two generators suffice at every level.
One family of matrices reads the tails of an arbitrary probability distribution from a single extreme rank.
All the smaller matrices miss the distribution entirely when it starts sufficiently far out.

## Statement

### A compact family of faithful extreme ranks

Let \(k\) be any field and put \(R=k\langle u,x\rangle\), the free associative algebra on two letters.
Rings and maps are unital.
Use normalized Sylvester matrix ranks with pointwise convergence, including the empty matrix convention of [C982](Yin_C_A0982_v1.md#statement).
Let \(g\) be the greatest rank on \(R\).
For \(m\ge1\) set
\[
      H_m=\left[u^{i+j}x u^{2m-2-i-j}\right]_{0\le i,j<m}.
 \tag{1}
\]
Put \(H_0\) equal to the empty matrix.
Let \(J=\{1,2,\ldots,\infty\}\) be the one-point compactification of the positive integers.

There is a topological embedding \(\mu\mapsto r_\mu\) of the compact space of Borel probabilities on \(J\), with the weak star topology, into the **extreme points** of \(P(R)\) with the following properties.

1. Each \(r_\mu\) is faithful, and \(r_{\delta_\infty}=g\).
   For countable \(k\) all these ranks are exposed by continuous affine functions.
2. With \(\min(m,\infty)=m\),
   \[
        r_\mu(H_m)=\int_J \min(m,j)\,d\mu(j),\qquad
        r_\mu(H_m)-r_\mu(H_{m-1})=\mu\{j\ge m\}.
    \tag{2}
   \]
   For every fixed matrix \(M\), \(r_\mu(M)\) is the minimum of finitely many affine functions with integer coefficients of finitely many initial masses \(\mu\{j\}\).
   In particular this embedding is nonlinear since a proper convex combination of distinct extreme points cannot be extreme.
3. For each \(N\ge1\) with \(\mu\{j\ge N\}=1\), one has
   \[
                   r_\mu(M)=g(M)\qquad\text{if }g(M)\le N.
    \tag{3}
   \]
   This includes **all** matrices with at most \(N\) rows or at most \(N\) columns, without a degree bound.
   Conversely agreement on the square matrices up to size \(N\) forces this support condition within the family.
4. The rank \(r_\mu\) is integral on all matrices, equivalently a division point, exactly for a point mass.
   At every cutoff \(N\) the next rank \(r_\mu(H_{N+1})\) ranges over \([N,N+1]\) with (3) fixed.
   Nonintegral ranks in this family do not belong even to the closed convex hull of the division points.
   Each choice of the first \(N\) levels as in (3) leaves a compact copy of the space of probabilities on \(J\) among faithful extreme ranks.

### One loop producing an extreme extension

Here is the extension principle used in the proof.
Let a unital \(k\)-algebra \(B\) contain \(u,b\), and let \(\sigma\) be a normalized Sylvester rank on it whose restriction along \(k\langle U,V\rangle\to B\), \(U\mapsto u,\ V\mapsto b\), dominates on every matrix the rank at two commuting algebraically independent variables over \(k\).
Form the ring obtained by adjoining a unit \(x\) with \(ux=xb\), commuting with scalars from \(k\), and no further relations.
Its greatest rank extending \(\sigma\) is extreme among all normalized ranks.
This uses a loop over \(k[t]\), in contrast to adjoining a free unit over \(k\) as in [C988](Yin_C_A0988_v1.md#decision-reviewed-free-extremes).

## Argument

### Rank conventions and one loop

The rank over \(k(t)\) on \(k[t]\) is integral and greatest by Smith reduction.
Indeed the Euclidean algorithm diagonalizes a polynomial matrix by invertible operations, and each nonzero diagonal entry contributes at most one.
Over a commutative polynomial ring in several variables, fraction field rank will specify a particular rank, without a maximality assertion.
For \(R=k[u]*_k k[x]\), [C982](Yin_C_A0982_v1.md#the-extension) therefore gives a greatest rank \(g\) by monotonicity at fixed base rank, and \(g\) is integral by its lattice assertion.
We use [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) and the [border calculation of C844](Yin_C_A0844_v1.md#ranks-and-rational-charts).
An integral rank may be computed in a division ring, since the rank there after localization and removal of rank zero stays integral and is faithful, with every full square matrix invertible.
For a general rank the same localization gives a faithful rank and invertibility at full rank, without implying a division ring.
In particular adjoining the inverse of a scalar of rank one admits a unique extension of rank.
Existence follows by mapping to that localization, and uniqueness follows by the border formula, since every matrix using this inverse has a presentation \(A+CD^{-1}E\) with full triangular block denominator over the original ring.
In sums one takes block diagonals and in products one uses the block triangular denominator in C814.
These formulas also allow comparison when both ranks give that scalar rank one.

In [the loop formula of C983](Yin_C_A0983_v1.md#incidence-formula) take edge ring \(k[t]\), with \(t\) sent to \(u\) at the outgoing end and to \(b\) at the incoming end.
The two ranks on the edge are both the rank over \(k(t)\) by the given domination.
For an incidence matrix \(A(xI_d)+D\), with \(A,D\) over \(B\) having \(d\) columns, the greatest extension \(\widehat\sigma\) satisfies
\[
  d-\widehat\sigma(A(xI_d)+D)
       =\sup_C\left\{s-\sigma\left([\,A C(u)\quad D C(b)\,]\right)\right\}.
 \tag{4}
\]
Here \(C\) is a \(d\times s\) polynomial matrix of full column rank over \(k(t)\), including \(s=0\).
Indeed each projected equation on the edge evaluates over \(k(t)\) to a vector subspace.
Choose basis columns and clear denominators.
The original formula, the image of \(C\), and their intersection have equal dimension at the edge rank, since all three agree over \(k(t)\).
After applying either edge map the same equalities of dimensions hold by C982.
Thus their matrix images and sums have the same dimensions, by monotonicity and the image and sum identities in C982 and [C2393 v2](Yin_C_A2393_v2.md#computing-modulo-zero-dimension).
Conversely all these image formulas are allowed.
The two appearances of a trial space have independent variables in the vertex sum, which explains the concatenation in (4).

Take any matrix \(T\) over \(B\) with \(q>0\) columns, \(l,h\ge1\), \(T_l=I_l\otimes T\), \(d=l q\).
As in [the rational threshold test of C988](Yin_C_A0988_v1.md#testing-every-rational-threshold), form an \(h\times d\) matrix \(Y(b)\) with entries \(b^{2^j}\) with distinct nonnegative exponents \(j\) in all positions.
For each trial \(C\),
\[
                         \sigma(Y(b) C(u))=\min(h,s).
\]
In fact evaluating \(u,b\) at two independent commuting variables has that rank.
With independent variables in the positions of \(Y\) some minor of the required size is nonzero by specializing to a selection of rows of \(C\).
The minor is a combination over \(k(u)\) of squarefree monomials in those variables, which give distinct powers of \(b\) under this substitution.
The domination hypothesis and the size bound give the equality.

For
\[
                        K=\begin{pmatrix}T_l\\ Y(b)(xI_d)\end{pmatrix},
\]
the concatenation in (4) has rank \(\min(h,s)+\sigma(T_l C(b))\), since after exchanging the two input blocks the matrix is block diagonal.
The second term is at least \(l\sigma(T)-(d-s)\), by the image and kernel formula of C982 applied to \(T_l\) on the dimension \(s\) image of \(C(b)\).
Thus for \(s\le h\) the defect in (4) is at most zero and for \(s>h\) it is at most \(d-l\sigma(T)-h\).
The opposite rank bounds are the column count and subadditivity on stacking rows.
Consequently
\[
                        \widehat\sigma(K)=\min(d,l\sigma(T)+h).
 \tag{5}
\]
In a proper convex decomposition each component must attain each of the two bounds whenever it is attained by the average, since each is affine in the rank.
This forces the component value of \(q-\sigma(T)\), computed with its own vertex restriction, to be on the same side of every positive rational \(h/l\), with equality when both bounds are attained.
Thus each component restricts to \(\sigma\).
Both are dominated by the greatest extension and their average is that extension.
They coincide on every matrix, proving the loop assertion.

### An integral model with a prescribed first drop

Fix \(j\ge1\) finite.
At one vertex take the commutative polynomial ring \(A=k[u,v_1,\ldots,v_j]\) with its fraction field rank over \(F=k(u,v_1,\ldots,v_j)\).
For each \(a=1,\ldots,j\) add a loop over \(k[t]\) with unit \(s_a\) satisfying \(u s_a=s_a v_a\).
All edge ranks are the ordinary ones over \(k(t)\).
Take the greatest graph rank of C983.
It is integral by the common lattice property.
Write \(g_j\) for the rank pulled back to \(R\) by
\[
                               x=\sum_{a=1}^j s_a .
\]
We prove the following low rank agreement, with no bound on polynomial degree:
\[
                       g_j(M)=g(M)\qquad(g(M)\le j).
 \tag{6}
\]

First suppose \(M\) is \(q\times q\), full for \(g\), and \(q\le j\).
By introducing auxiliary coordinates for word suffixes we may replace \(M\) by a square pencil of size \(l\)
\[
                               L=P(u)+Q x ,
\]
where \(P\) has polynomial entries and \(Q\) has entries in \(k\).
Indeed evaluate each word from right to left by the two letters on input coordinates, keeping a variable for each successive result and adding its defining equation.
Take the original outputs as the remaining equations.
The block on auxiliary variables in the defining equations is triangular with diagonal one.
Eliminating it leaves \(M\), so this adds \(l-q\) to all ranks in question.
In particular \(L\) is full for \(g\), and the nullity of \(P\) over \(k(u)\) is at most \(q\) by setting \(x=0\).

For a subspace \(V\subseteq k(t)^l\), write \(V(w)\) for its scalar extension under \(t\mapsto w\), in the field of the calculation.
Set \(O=Q V(u)\) and \(D=P(u)^{-1} O\), where the inverse notation denotes the preimage subspace, without assuming \(P\) invertible.
Both spaces are defined over \(k(u)\).
We claim
\[
  l-g_j(L)=\max_{V\subseteq k(t)^l}
       \left(\dim_F\left(D\cap\bigcap_{a=1}^j V(v_a)\right)-\dim_F O\right).
 \tag{7}
\]

To see this use separate input blocks \(y_a\) on the loops, a block \(y\) on an auxiliary leaf with both maps the identity of \(A\), and outputs at the old vertex
\[
             P(u)y+\sum_a Q s_a y_a,\qquad
                                 (y_a-y)_{1\le a\le j}.
\]
Use the leaf edge as a tree edge with no outputs at its new vertex.
The graph ring and rank restrictions are unchanged.
Eliminating the identity constraints leaves the same nullity as \(L\).
In C983 the leaf trial can be taken to be the entire \(F^l\), since enlarging it increases its image dimension by at most the increase in trial dimension.
Write the loop trials as \(V_a\subseteq k(t)^l\), exactly as for (4).
The two independent ends of each loop give at the vertex the subspace
\[
                   O'\oplus\bigoplus_a V_a(v_a),\qquad
                              O'=\sum_a Q V_a(u).
\]
The remaining contribution is the image of \(y\mapsto(P(u)y,-y,\ldots,-y)\) modulo this subspace.
Its kernel is the intersection of \(P(u)^{-1}O'\) with all \(V_a(v_a)\).
Subtracting the image dimension from the sum of trial dimensions as in C983 leaves precisely the dimension of this kernel minus \(\dim O'\).
Replacing all \(V_a\) by \(\sum_a V_a\) keeps \(O'\) fixed and can only increase the kernel.
Equal trials are allowed, proving (7).
All dimensions here are integers in bounded ranges.

Suppose a trial gives a positive difference.
Before intersection \(\dim D\le\dim O+q\).
Since \(j\ge q\), some step of intersecting successively with \(V(v_a)\) causes no decrease.
Just before that step the subspace has a basis over \(k(u,v_1,\ldots,v_{a-1})\).
Containment in \(V(v_a)\) then forces containment in the scalar extension of
\[
                               V_0=V\cap k^l.
\]
Indeed use polynomial rows in \(t\) defining \(V\) by homogeneous equations.
On the old basis each row evaluated at \(v_a\) vanishes, and independence of \(v_a\) forces each coefficient row to vanish.
Those constant rows define \(V_0\).
It follows that the intersection of \(D\) with the extension of \(V_0\) already has dimension greater than \(\dim O\), an inequality defined over \(k(u)\).

Now compute \(g\) in its division stalk.
It contains \(k(u)\) by the prescribed rank there.
Over the division ring the bases and dimensions of these subspaces persist by elimination.
For a vector in \(D\cap\operatorname{span}(V_0)\), the \(P(u)\) term lands in the extension of \(O\).
The \(Qx\) term also does, since the right span of the constant vectors of \(V_0\) is stable under entrywise left multiplication by \(x\) and \(Q V_0\subseteq O\).
Thus \(L\) takes a subspace of larger dimension into a smaller one, contradicting fullness for \(g\).
This proves (6) for the full small squares.
For \(g(M)=q\le j\), use a full \(q\times q\) submatrix over the division stalk, obtained by selecting independent columns and then independent rows.
Restriction to it gives \(g_j(M)\ge q\).
The reverse follows from maximality, and the zero case is immediate.

### The Hankel matrices

The greatest rank gives \(g(H_m)=m\).
On \(k^m\) take \(u\) to be the cyclic shift and \(x\) projection onto the first coordinate.
Right multiplying each input block of (1) by \(u^{-(2m-2)}\) gives the blocks \(u^{i+j}x u^{-i-j}\).
At each coordinate the resulting scalar array is a permutation matrix.
Thus the block matrix is invertible, giving the lower bound by ordinary rank divided by \(m\).

In the division model defining \(g_j\), \(u\) is invertible and \(x\) is invertible by (6) applied to \(x\).
Here \(g(x)=1\) already by the defining factor rank.
For \(a\le j\) put \(w_a=v_a u^{-1}\).
We have
\[
                     u^{i+j'}x u^{-i-j'}
                        =\sum_{a=1}^j s_a w_a^i w_a^{j'}.
\]
This is a factorization of the rescaled (1) through \(j\) columns.
The upper bound \(\min(m,j)\) is attained by (6) when \(m\le j\), and otherwise by (6) applied to a full \(j\times j\) submatrix for \(g\).
Consequently \(g_j(H_m)=\min(m,j)\), as also holds at \(j=\infty\) on setting \(g_\infty=g\).

For clarity, \(g\) is faithful on nonzero polynomials.
One can see this without any free field identification.
Evaluate the two letters in the skew Laurent series construction of [C2393 v2](Yin_C_A2393_v2.md#two-extreme-ranks-with-the-same-scalar-values) at \(X_0s,Y_0s\).
Distinct words of a fixed length have distinct leading monomials by the independent subscripts.
Thus every nonzero scalar attains rank one under an evaluation into a division ring, hence also for \(g\) and by (6) for each \(g_j\).

### A common two-letter vertex

Use the single-loop principle with \(B=k\langle u,b\rangle\).
In its loop ring \(b=x^{-1}u x\), so this ring is precisely \(R\) with the inverse of \(x\) adjoined, by the presentations.
Each \(g_j\) extends uniquely to this ring as noted above.
Write \(\sigma_j\) for the restriction of this extension to \(B\).

We verify that each \(\sigma_j\) dominates evaluation at two commuting independent variables.
For finite \(j\), return to the polynomial vertex \(A\) and its \(j\) loops.
Replace its fraction field rank by the rank sending every \(v_a\) to the same independent variable \(v\), leaving \(u\) independent of \(v\).
This only decreases matrix ranks, by the nonzero minor test.
The edge ranks are unchanged.
C983 therefore implies that the original graph rank dominates every rank extending this new vertex rank.

For such an extension take the field \(k(U,V,c_1,\ldots,c_j)\) in independent variables and represent the vertex in two by two matrices there by
\[
           u\mapsto \operatorname{diag}(U,V),\qquad
           v_a\mapsto \operatorname{diag}(V,U).
\]
Send \(s_a\) to \(c_a\) times the exchange matrix.
Both diagonal evaluations have the prescribed vertex rank, using ordinary block rank divided by two.
These images satisfy the loop relations, and the sum of the \(s_a\) is invertible in every characteristic.
Thus \(x^{-1}u x\) evaluates to \(\operatorname{diag}(V,U)\).
Comparison passes from \(R\) to its localization at \(x\) by using the same full denominator in each border, proving the domination on \(B\).
For \(j=\infty\) use the same comparison by maximality on \(R\).

Take \(\sigma=\sum_{j\in J}\mu\{j\}\sigma_j\).
This defines a normalized Sylvester rank by absolute convergence at every matrix and satisfies the same domination.
Define \(r_\mu\) by restricting its greatest single-loop extension to \(R\).
This restriction remains extreme.
Indeed \(x\) has rank one, so in any proper convex decomposition each component also has rank one at \(x\).
Extending both to the localization gives a decomposition there by uniqueness, which is trivial by (5).

The weighted sum of the extended \(g_j\) is another extension of \(\sigma\), so
\[
               \sum_{j\in J}\mu\{j\}g_j(M)
                              \le r_\mu(M)\le g(M).
\]
Together with (6) this proves (3), faithfulness and the value at \(\delta_\infty\).
In the localization at \(x\) the entry in (1) factors as
\[
         u^{i+j'}x u^{2m-2-i-j'}
           = (u^i x)\,(b^{j'}u^{m-1-i})\, u^{m-1-j'} .
 \tag{8}
\]
The two outside diagonal factors have full rank, so do not change the rank of the middle matrix, by passing to each rank's full-matrix realization.
Thus \(r_\mu(H_m)\) is determined by the vertex rank and is the indicated average of \(g_j(H_m)\).
This proves (2).

### Continuity, exposure and the cutoff

For fixed \(M\), linearize as before, allowing a rectangular pencil \(P(u)+Qx\) of size \(p\times d\), adding a fixed integer to the ranks.
Formula (4) expresses its rank as the infimum over \(C\) of
\[
             d-s+\sum_{j\in J}\mu\{j\}
                                  \sigma_j([\,Q C(u)\quad P(u) C(b)\,]).
 \tag{9}
\]
Uniformly in the degrees of the entries of \(C\), the rank inside (9) is independent of \(j\) for \(j\ge p+d\), including infinity when \(p+d>0\).
Indeed \(C(b)=(x^{-1}I_d)C(u)(x I_s)\).
Dropping the last invertible factor, the border formula gives that rank as
\[
     g_j\begin{pmatrix}
                  xI_d & 0 & C(u)\\
                 -P(u) & Q C(u) & 0
            \end{pmatrix}-d .
\]
This polynomial matrix has \(p+d\) rows, so (6) applies.
The empty case is immediate.
All the ranks in (9) are integers in a fixed bounded range, and \(0\le s\le d\).
Thus the infimum uses only finitely many distinct affine functions of a finite initial list of masses, with integer coefficients.
This proves the asserted continuity since the finite points of \(J\) are isolated and clopen.

Equation (2) recovers each finite mass by subtracting successive tails, and the remaining mass is at infinity.
The probabilities are compact by regular measure representation, or by identifying the finite masses with the closed subset of \([0,1]^{\mathbb N}\) on which all finite partial sums are at most one.
On this set convergence of the coordinates implies convergence against each continuous function on \(J\) by subtracting its limiting value at infinity.
We have a continuous injection from a compact space into a Hausdorff space, as required.
For countable \(k\) the rank space is metrizable since \(R\) is countable.
It is a Choquet simplex by [Liu and Zhang, Theorem C](../audits/literature/LZ26/readme.md#yin), as used in C988.
Each extreme singleton is then a closed \(G_\delta\) face and [Edwards, Proposition 2](../audits/literature/Edw67/readme.md#yin) gives a continuous affine function exposing it, on negating the separating function.

If all ranks in (2) are integers, each tail is zero or one and \(\mu\) must be a point mass.
Conversely a point mass gives an integral vertex rank, hence an integral loop rank by C983.
The rank is a division point by C844.
For the remaining extreme ranks, membership in the closed convex hull of division points is impossible by [the division face theorem](Yin_C_A2393_v2.md#the-division-face).
Finally \(r_\mu(H_N)=N\) forces \(\mu\{j\ge N\}=1\).
Under this restriction \(r_\mu(H_{N+1})=N+\mu\{j\ge N+1\}\), giving every value in the asserted interval.
The remaining parameter space is homeomorphic to the original probability space by shifting the finite indices by \(N-1\) and fixing infinity.

## Current assessment

[Selected decision](#decision-reviewed-unbounded-matrix-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:35 |
| status | open |
| reason | The construction of faithful extreme ranks on two generators, uniformity at low matrix sizes and the one-loop extension lemma await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extreme ranks, recovery of the distribution, the sharp first discrepancy and the one-loop extension principle. |
| argument | [Argument](#argument) | Relative threshold tests, independent loop indeterminates, constant subspaces, Hankel factorizations, commuting specialization and continuity. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realization with full matrices invertible, including extensions at a single scalar. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rank of a border in a rational stalk and the integral case. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Formula dimensions, the greatest coproduct rank at fixed base rank, monotonicity and integrality. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest graph rank, independent incidence trials, lattice preservation and monotonicity with the edge ranks fixed. |
| dependency | [C988](Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Power tests with distinct binary exponents and the supporting equalities method of proving extremality. |
| dependency | [C2393 v2](Yin_C_A2393_v2.md#decision-reviewed-division-face) | Equality of formula dimensions modulo zero dimension, division face, and skew Laurent evaluation. |
| support | [LZ26](../audits/literature/LZ26/readme.md#yin) | Theorem C, full Choquet simplex with pointwise topology. |
| support | [Edw67](../audits/literature/Edw67/readme.md#yin) | Proposition 2 on p. 126, separation at a closed face that is a countable intersection of open sets. |

### Decision reviewed-unbounded-matrix-tests

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:41 |
| status | proved |
| reason | I accept the one-loop extension principle and all four conclusions. The finite-level comparison uses the greatest rank and therefore also applies to rectangular matrices of small rank. Exposure as stated uses a countable field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extreme ranks, recovery of the distribution, the sharp first discrepancy and the one-loop extension principle. |
| argument | [Argument](#argument) | Relative threshold tests, independent loop indeterminates, constant subspaces, Hankel factorizations, commuting specialization and continuity. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realization with full matrices invertible, including extensions at a single scalar. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rank of a border in a rational stalk and the integral case. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Formula dimensions, the greatest coproduct rank at fixed base rank, monotonicity and integrality. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest graph rank, independent incidence trials, lattice preservation and monotonicity with the edge ranks fixed. |
| dependency | [C988](Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Power tests with distinct binary exponents and the supporting equalities method of proving extremality. |
| dependency | [C2393 v2](Yin_C_A2393_v2.md#decision-reviewed-division-face) | Equality of formula dimensions modulo zero dimension, division face, and skew Laurent evaluation. |
| support | [LZ26](../audits/literature/LZ26/readme.md#yin) | Theorem C, full Choquet simplex with pointwise topology. |
| support | [Edw67](../audits/literature/Edw67/readme.md#yin) | Proposition 2 on p. 126, separation at a closed face that is a countable intersection of open sets. |
| review | [R2366](../audits/reviews/Yin_R_A2366_v1.md#finding) | Independent review of the graph and localization inputs, edge trials, all four family assertions, both directions of the cutoff comparison and the source statements. |

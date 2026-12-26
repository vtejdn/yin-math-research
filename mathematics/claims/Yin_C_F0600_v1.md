---
author: Yin
---

# Exact singularity probabilities with arbitrary atomless components

An independent atomless coordinate may live on a circle, on a countable union of lines or on a set carrying no positive mass on any algebraic curve.
For an [affine denominator](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the following test uses straight lines alone on sufficiently connected graphs.
At the other sizes a [finite-dimensional decomposition of each marginal](#marginals) gives an exact, possibly countable, formula with no support assumption.

<a id="statement"></a>
## Infinite sets of entries on sparse graphs

Fix integers \(q,g\ge1\).
Let \(D,B_1,\ldots,B_g\) be a [strictly expanding tuple](Yin_C_F0424_v1.md#statement) of complex \(q\)-square matrices with \(B_j\ne0\) for each color.
Keep arbitrary constant blocks
\[
             N_{il}=\mathbf1_{\{i=l\}}D+\sum_j y_{il,j}B_j
                    \qquad(1\le i,l\le n).
\]
For every position \(e=(\{i,l\},j)\) present in a family of simple graphs \(E_j\), \(i<l\), fix any infinite set \(A_e\subseteq\mathbb C\).
Add \(w_e B_j\) in block \((i,l)\) and \(\bar w_e B_j\) in block \((l,i)\) of \(N\), independently over \(w_e\in A_e\), and call the result \(M\).

For every fixed \(\lambda>2\), independent positions with probabilities at least \(\lambda\log n/n\) give the following conclusion with summable exceptional graph probabilities.
It holds simultaneously for the indicated tuples, offsets and sets, even after deleting up to \(\kappa'\log n\) incident edges per vertex per color for some \(\kappa'>0\).
The determinant vanishes on the whole product if and only if all three conditions hold.

1. \(qn\) is odd.
2. Every \(A_e\) is contained in an affine real line.
3. For the full lines in the second condition the linear system
\[
       SM+(SM)^{\mathsf T}=0,\qquad S=\operatorname{diag}(S_i)          \tag{1}
\]
   including the constant terms has a nonzero complex solution in the site matrices \(S_i\).

In that case \(S\) is unique up to scalar and invertible, and the maximum rank on the original product is \(qn-1\).
The deterministic graph hypothesis below specifies where this conclusion holds.
In particular it holds for the full graphs at all sufficiently large sizes.
The [probability test](#probability) allows the lower bound on edge probabilities to refer to the **total atomless mass**, with no regularity or moment requirement on that component.
This yields summable singularity probabilities for boundedly invertible free denominators under diagonal truncation.
The constant \(2\) is sharp among fixed multiples for this universal assertion.
The [unrestricted formula](#marginals) determines the two eventual exactness criteria for any given sequence of independent entry laws, including the purely atomic case.

<a id="argument"></a>
## Graph hypotheses and reduction to analytic pairs

Use the [two graph properties](Yin_C_F0598_v1.md#graph) with the same \(h=gq(q+1)/2\), \(L=20(h+gq+q+1)\), \(\tau,\beta\) and \(k=\lceil\delta n\rceil\).
In addition to the stated restriction on \(\delta\), require \(q(q^2+q+g)k<\beta n/4\) for large \(n\).
Choose a fixed integer
\[
         b>\max\{32q/\beta,\ 32(q+1),\ 2q+24h\}.
\]
Suppose the two properties continue to hold after any further deletion of at most \(b\) edges per vertex and color.
This is the deterministic hypothesis, with \(n\) sufficiently large for the graph results.
The [sampling proof](Yin_C_F0598_v1.md#sampling) permits a smaller \(\delta\) once \(\beta\) is fixed, by choosing the deletion constant \(\kappa\) sufficiently small in the [rank test](Yin_C_F0598_v1.md#sampling-rank).
Taking \(\kappa'=\kappa/2\) leaves the required allowance, since \(b\) is fixed.
All properties increase upon adding edges, so they also hold on the full graphs for large \(n\).

Replace the pair \((w_e,\bar w_e)\) temporarily by any pair \(w_e(t_e),v_e(t_e)\) of nonconstant holomorphic germs in one complex variable per position.
Call the pair curved if \(v'_e/w'_e\) is nonconstant in the field of meromorphic germs.
Otherwise it lies on an affine complex line with nonzero multipliers in both orientations, since \(v_e=a_e w_e+c_e\), \(a_e\ne0\).
In the absence of curved pairs a determinant identity is equivalent to that on the full lines by successive univariate restriction, using the infinite images of the nonconstant functions.
The [sparse affine criterion](Yin_C_F0598_v1.md#statement) then applies.

We show by induction on the number of curved pairs that an identically zero determinant cannot have even one such pair.
Work over the field of fractions of convergent power series in the parameters, with independent free entries \(u,u'\) adjoined for the right and left kernel vectors \(x,z\) obtained by elimination.
Use transposes throughout.
The assumed nullity is \(r\ge1\).
The [analytic differential argument](Yin_C_F0597_v1.md#argument) permits simultaneous specialization of any finite list of nonzero entries and minors.
In particular strict expansion and the graph rank property hold over this field by specialization.

<a id="marks"></a>
### Neither endpoint is killed

At any curved position of color \(j\) and either endpoint \(i\) we claim
\[
                          B_j x_i\ne0,\qquad B_j^{\mathsf T}z_i\ne0 .   \tag{2}
\]
For the first assertion suppose \(B_jx_i=0\).
The constant subspace of vectors \(y\) satisfying \(B_jy_i=0\) is proper and has positive dimension since it contains \(x\) after scalar extension.
Restrict the domain of \(M\) to this subspace using a complex basis, keeping every output row.
All maximal column minors vanish identically.
The increment acting on \(y_i\) at this position disappears, leaving polynomial dependence on just the other scalar of this pair.
As in the [restricted-minor argument](Yin_C_F0597_v1.md#vanishing), holding all other parameters fixed in small disks and using the infinite image shows that this position can be replaced by an arbitrary affine pair with nonzero multipliers.
All the restricted minors still vanish.

If another curved pair remains this contradicts the induction hypothesis for the full determinant.
Otherwise univariate restriction in the other affine positions gives the restricted identities on the full affine parameters.
By the affine criterion the kernel now has dimension one and no nonzero constant row can annihilate its generic vector.
The restricted minors put this kernel inside the fixed proper subspace, a contradiction.
Applying the same argument to the transpose proves the other assertion of (2).
Indeed [duality](Yin_C_F0424_v1.md#pairs) gives strict expansion of the transposed tuple and exchanging the two scalars preserves curvature.
The induction is simultaneous over all tuples and offsets at this \(n\).

<a id="count"></a>
### Bounding the number of slopes and the dimension left by the affine pairs

Let \(A_x\,dt=(dM)x\), \(c=\dim\ker A_x^{\mathsf T}\), and \(a=qn-\operatorname{rank}dx\).
By the [first differential count](Yin_C_F0598_v1.md#first),
\[
                 a=c-r,\qquad c\le q(q^2+q+g)k<\beta n/4 .             \tag{3}
\]
Indeed \(M\,dx=-A_x\,dt\) and variations of \(u\) span \(\ker M\).
The count of disjoint bases there uses only the nonzero multipliers of the two ends of each derivative column, the offsets in the noise span away from the drift, and the graph properties.
Here the multipliers are \(w'_e,v'_e\), both nonzero in the field.
In particular \(z\in\ker A_x^{\mathsf T}\), so
\[
             w'_e z_i^{\mathsf T}B_j x_l+v'_e z_l^{\mathsf T}B_jx_i=0
                         \qquad(e=(\{i,l\},j),\ i<l).
\]

Call a curved position active when the two pairings here are nonzero and inactive when both vanish.
Write \(T\) for the active set and \(m=|T|\).
The [slope derivative](Yin_C_F0597_v1.md#count) puts every \(dt_e\), \(e\in T\), in the row span of \(d(x,z)\).
Indeed the ratio \(v'_e/w'_e\) is a quotient of the pairings up to sign and has nonzero derivative in its own variable.
Hence \(m\le2qn\).

Let \(A_f\) be the submatrix of \(A_x\) with just the affine pairs and let \(c_f=\dim\ker A_f^{\mathsf T}\ge c\).
We have
\[
          m+qn-c_f+r\le\operatorname{rank} d(x,t_T)
                      \le\operatorname{rank} d(x,z)\le qn+c_f .        \tag{4}
\]
For the first inequality vary only the affine parameters and \(u\).
The rank of \(dx\) on these variations is \(qn-c_f+r\) by the image and kernel calculation in (3).
They lie in the kernel of \(dt_T\), which has codimension \(m\).
For the last inequality, after dividing the affine derivative columns by their first multipliers the equations on \(z\) have coefficients linear in \(x\) with constant ratios.
Elimination expresses every coordinate of \(z\) as a rational function of \(x\) and \(c_f\) of the coordinates of \(z\).
Differentiation gives the bound.
In particular \(m\le2c_f\).

Choose a basis of the rows of \(dx\) from those rows, and let \(J\) consist of all sites with every row included.
Then \(n-|J|\le a\) and the coordinates of \(x_J\) are algebraically independent by the [least-degree argument](Yin_C_F0598_v1.md#bounded).
For each site \(i\) and color \(j\) there are at most \(q-1\) inactive neighbors in \(J\).
Indeed if one exists, the nonzero row \(z_i^{\mathsf T}B_j\) from (2) kills all the corresponding \(x_l\)'s, and any \(q\) of these would be a basis.

Let \(A\) consist of vertices with more than \(b/2\) incident active positions over all colors.
Then
\[
       |A|\le4m/b\le8c_f/b,\qquad
       J_0=J\setminus A,\qquad p=n-|J_0|\le a+|A|<\beta n ,
\]
using also \(c_f\le qn\).
Delete the inactive edges internal to \(J\) and the active edges with both endpoints outside \(A\).
This costs at most \(q-1+b/2\le b\) edges per vertex and color, so the two graph properties still hold.
All remaining edges internal to \(J_0\) are affine.

To bound \(c_f\), the restriction of \(\ker A_f^{\mathsf T}\) to \(J_0\) has dimension at most \(h(1+2p/(L-1))\).
Indeed use the [class specialization and component count](Yin_C_F0598_v1.md#bounded) on \(J_0\).
The equations there have constant ratios, and the coordinates of \(x_{J_0}\) are independent, so the specialized rank is a lower bound for the actual rank.
If a vector in \(\ker A_f^{\mathsf T}\) is zero on \(J_0\), its value vanishes at every other vertex with at least \(q\) affine neighbors in \(J_0\) in each color, since the noise images span.
In a fixed color consider the remaining vertices outside \(J_0\cup A\) with fewer than \(q\) such neighbors.
Each has at most \(2q-2\) neighbors of that color in \(J_0\) after the deletions, since there are no active edges there and at most \(q-1\) inactive neighbors there.
If their number is \(s\), expansion into any one part gives \(Ls\le p+(2q-2)s\), since \(s\le p\).
Allow every coordinate at the vertices in \(A\).
Consequently
\[
 \begin{split}
  c_f &\le h+\left(\frac{2h}{L-1}+\frac{qg}{L-2q+2}\right)p+q|A|\\
      &\le h+\frac a2+(q+1)|A|
       \le h+\frac{c_f}{2}+\frac{8(q+1)c_f}{b}.
 \end{split}
\]
Thus \(c_f\le4h\), \(m\le8h\) and \(a\le4h\).

<a id="freeze"></a>
### One common family for all constant terms

Return to the original graphs and now delete exactly the curved positions.
At each vertex and in each color this removes at most \(q-1+a+m\le q-1+12h\le b\) edges, counting the inactive neighbors in \(J\), the other sites and all active positions.
Freeze the curved parameters anywhere in their small disks.
Univariate restriction and the sparse affine criterion give an invertible solution of (1) on the remaining lines, for every frozen choice.

The variable equations on these lines and the diagonal equations alone have solution space of dimension at most one by [affine uniqueness](Yin_C_F0598_v1.md#uniqueness) applied with every off-diagonal constant set to zero.
Thus a fixed nonzero solution works for every frozen choice.
Differentiating its equation at a curved position gives
\[
                  w'_e S_i B_j+v'_e(S_l B_j)^{\mathsf T}=0 .
\]
Since \(S_l B_j\ne0\), the ratio would be constant.
This contradiction completes the induction.

For the sets \(A_e\) now use the [restriction to analytic pairs](Yin_C_F0597_v1.md#sets).
This step is separate at each position.
If there is no infinite subset on a line, it supplies a curved pair preserving every polynomial identity on the set.
In the other case it supplies the full affine pair on a line containing an infinite subset.
Successive substitution preserves a determinant identity on the product, so all the chosen pairs must be affine.
Fixing a single original value at any one position costs one deletion.
Uniqueness for the common variable and diagonal equations again keeps the same family \(S\).
As in that restriction proof a nonzero entry of \((S_lB_j)^{\mathsf T}\) forces the value to lie on the chosen real line.
This gives necessity even for one extra point off the line.
The affine criterion gives sufficiency and the asserted uniqueness and rank, since a nonzero minor on full lines cannot vanish on a product of infinite subsets of those lines.

<a id="marginals"></a>
## Decomposing the one-entry laws at any size

Let \(Q\) be a fixed affine pencil of channel order \(d\) at independent Hermitian inputs, with the strict upper positions and diagonal entries independent across positions and colors.
The two real coordinates of one complex entry need not be independent.
In the real coordinates of any one such entry \(\det Q\) has degree at most \(2d\), since only the rows at its two sites vary.
Use the vector \(\Phi\) of all real monomials through degree \(2d\) in that entry, including the constant.
Thus the determinant is the value of one complex-valued multilinear form \(F\) on the list of feature vectors, with real vector spaces in each argument.

For each marginal there is a partition up to null sets into at most countably many positive-mass cells \(H\).
Each cell comes with a real linear subspace \(V_H\) such that \(\Phi\in V_H\) on it and the conditional feature law gives zero mass to every proper linear subspace of \(V_H\).
To see this use the law of \(\Phi\) and process linear subspaces in increasing dimension from zero to the full dimension.
At the start of each dimension the remaining measure vanishes on all smaller subspaces.
Different subspaces of this dimension therefore meet in a null set.
Only countably many can have positive remaining mass, since every finite family of them has total remaining mass at most one.
Enumerate these, assign intersections to the first, and remove their union.
The full space finishes the construction.
Take inverse images for the original variables.
The procedure can also start inside each member of any prescribed countable measurable partition.

For a choice of one cell \(H_e\) at every independent entry, condition on those choices.
Then \(\det Q\) vanishes almost surely precisely when \(F\) vanishes on \(\prod_e V_{H_e}\), and otherwise vanishes with probability zero.
Indeed use induction in the number of arguments.
If the restricted form is nonzero, a fixed vector in the last subspace leaves a nonzero form in the preceding arguments.
By induction the last linear functional is nonzero almost surely, and its kernel has zero conditional probability by independence.
This proves the assertion, including complex coefficients by viewing the kernel as a real subspace.
The condition can equivalently be tested on products of bases.
It follows that the singularity probability is exactly
\[
           p_n=\sum_{(H_e):\,F|_{\prod V_{H_e}}=0}
                            \prod_e\mathbb P(H_e).                    \tag{5}
\]
This need not be a finite algorithm for describing the marginal measures.

In particular eventual exactness almost surely under **every** coupling of the sizes is equivalent to \(\sum_n p_n<\infty\), and under **some** coupling to \(p_n\to0\).
Use the two Borel–Cantelli lemmas, testing necessity for the first criterion on independent sizes.
For the second use bounded convergence for necessity and one uniform variable on \((0,1)\) to prescribe singularity at size \(n\) below threshold \(p_n\), then sample from the corresponding restricted one-size laws.
For a specified joint law the singularity events agree up to null sets with the unions of the indicated cell events at every size, so eventual exactness is equivalent to probability zero of the limsup of those unions.

<a id="probability"></a>
## A linear test on the good graphs

Suppose \(Q(s)\) is injective at the free standard semicircular tuple in the [tracial setting of the question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Use the [strict flag](Yin_C_F0385_v15.md#blocks), which is available since a shrunk subspace contradicts free injectivity.
The determinant factors up to a nonzero constant, and noiseless diagonal blocks are invertible.
In each noisy block discard inactive colors.
Suppose at every strict upper position in each retained color the total mass outside the point atoms is at least \(\lambda\log n/n\), with fixed \(\lambda>2\), for all large \(n\).
Declare exactly those entries sampled outside the atoms to be present.
Their indicators are independent within each block.
Intersect the deterministic good graph events above for the finitely many noisy blocks.
Their joint complement has summable probability, without requiring independence between blocks.

Condition on the diagonal entries and on the point atoms wherever sampled.
In each remaining upper position separate the atomless measure according to every real affine line of positive mass, and give the remainder a single label.
There are at most countably many such lines because different lines intersect in at most one point of zero mass.
Assign overlaps to the first line in an enumeration.
The remainder gives zero mass to every line.
Condition also on these labels.
All remaining entries are independent.

On the good event, mark a noisy block if its order \(qn\) is odd, all present positions of its retained colors have line labels, and (1) holds for a nonzero solution on those lines with all fixed data included.
The test uses the same Hermitian entry in all blocks in which its color is retained.
It is measurable by linear elimination.
Conditional singularity of the entire denominator then has probability one if any block is marked and zero otherwise.

Indeed if a remainder label occurs in a block, refine the present laws into the cells just constructed.
On every product of positive-mass cells these entry sets are infinite, and that remainder cell cannot be contained in any line.
The deterministic theorem gives an invertible evaluation of this block on the product.
The form for that block is therefore nonzero on the product of its feature spaces, so the block is nonsingular almost surely.
If only line labels occur the same reasoning applies to each cell, whose infinite set determines exactly the labeled line.
Thus singularity has exactly the indicated test even if several blocks share entries.
Zero-probability choices can be ignored throughout.

Consequently (5) differs from the probability of good graphs with at least one mark by at most the bad graph probability, so both coupling criteria can use this simpler probability.
Even sizes are almost surely eventually exact in every coupling.
If \(Q(s)^{-1}\) is bounded and the independent diagonals satisfy (D-trunc) of the [triangular model](../tasks/Yin_T_F0013_v2.md#input-model), the [compactness and small-site argument](Yin_C_F0598_v1.md#domain) excludes marks except with summable probability.
Indeed the variable equations on a connected nonbipartite graph in each color force fixed transpose signs, and the diagonal equations are unchanged.
The restriction to line labels holds on every marked block, which is all this argument needs.
This proves eventual exactness through all sizes almost surely in every coupling.
The [isolated-site example](Yin_C_F0598_v1.md#sharp) has exactly the stated atomless masses and shows failure of the universal conclusion for every fixed \(0<\lambda\le2\), even along the even sizes with independent samples across sizes.
Under the additional centered unit-variance and (L-off) hypotheses, [planar Brown convergence](Yin_C_F0592_v1.md#statement) now applies through all sizes in the bounded free tier under (D-trunc), and likewise in the unbounded inverse tier under (D-trunc) whenever the respective exactness test gives eventual invertibility.

## Current assessment

[Selected decision](#decision-supports-reviewed)

## Assessment history

### Decision supports-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:27 |
| status | open |
| reason | The proposed proof combines a restricted domain argument with a count using only affine columns. Its graph and probability conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Infinite supports](#statement) | Uniform rank and line criterion on the stated robust graphs, sampling, arbitrary-law formula, coupling tests and sharp fixed constant. |
| argument | [Graph hypotheses](#argument) | Whole proof from the choice of constants and reduction to analytic pairs. |
| support | [Endpoint test](#marks) | Restricted minors and induction including transpose systems. |
| support | [Slopes](#count) | Ranks of the two vector maps, affine columns and sparse deletion count. |
| support | [Constant terms](#freeze) | Uniformity under freezing, exceptional off-line points and rank on the original sets. |
| support | [Marginals](#marginals) | Exact countable decomposition and coupling criteria at arbitrary entry laws. |
| support | [Line labels](#probability) | Linear conditional test, bounded free exclusion, sharpness and planar consequence. |
| support | [tracial setting of the question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite denominator problem and free tuple. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion and image conventions. |
| dependency | [two graph properties](Yin_C_F0598_v1.md#graph) | Graph properties, constants and component bounds. |
| dependency | [sampling proof](Yin_C_F0598_v1.md#sampling) | Simultaneous deletion budget in the graph samples. |
| dependency | [rank test](Yin_C_F0598_v1.md#sampling-rank) | Order of choice of the small constants. |
| dependency | [sparse affine criterion](Yin_C_F0598_v1.md#statement) | Affine criterion, uniqueness, rank and absence of fixed linear relations. |
| dependency | [analytic differential argument](Yin_C_F0597_v1.md#argument) | Meromorphic field, simultaneous specialization and kernel parameterization. |
| dependency | [restricted-minor argument](Yin_C_F0597_v1.md#vanishing) | Identities of restricted minors after replacing a pair. |
| dependency | [duality](Yin_C_F0424_v1.md#pairs) | Strict expansion of the transpose and span of noise images. |
| dependency | [first differential count](Yin_C_F0598_v1.md#first) | First differential equality and initial deficit over the field of germs. |
| dependency | [slope derivative](Yin_C_F0597_v1.md#count) | Derivative of a nonconstant slope recovered from both vectors. |
| dependency | [class specialization and component count](Yin_C_F0598_v1.md#bounded) | Differential independence, class specialization and counting missing sites. |
| dependency | [affine uniqueness](Yin_C_F0598_v1.md#uniqueness) | One-dimensional solution space for just the diagonal and variable equations. |
| dependency | [restriction to analytic pairs](Yin_C_F0597_v1.md#sets) | Holomorphic substitutions and exclusion of individual off-line points. |
| dependency | [strict flag](Yin_C_F0385_v15.md#blocks) | Flag at a nonshrunk tuple and determinant factorization. |
| support | [triangular model](../tasks/Yin_T_F0013_v2.md#input-model) | Scaling and truncation hypotheses. |
| dependency | [compactness and small-site argument](Yin_C_F0598_v1.md#domain) | Bounded free tier and diagonal compactness with odd transpose signs. |
| dependency | [isolated-site example](Yin_C_F0598_v1.md#sharp) | Counterexample at and below the fixed constant two. |
| dependency | [planar Brown convergence](Yin_C_F0592_v1.md#statement) | Almost sure weak limit on exact sizes. |

### Decision supports-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:35 |
| status | proved |
| reason | The independent check verifies the analytic induction, both rank bounds and deletion allowances, and the zero-or-one test after decomposing the entry laws. In particular only the total atomless masses are needed for the sharp fixed multiple, with diagonal truncation in the bounded free tier. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Infinite supports](#statement) | Uniform rank and line criterion on the stated robust graphs, sampling, arbitrary-law formula, coupling tests and sharp fixed constant. |
| argument | [Graph hypotheses](#argument) | Whole proof from the choice of constants and reduction to analytic pairs. |
| support | [Endpoint test](#marks) | Restricted minors and induction including transpose systems. |
| support | [Slopes](#count) | Ranks of the two vector maps, affine columns and sparse deletion count. |
| support | [Constant terms](#freeze) | Uniformity under freezing, exceptional off-line points and rank on the original sets. |
| support | [Marginals](#marginals) | Exact countable decomposition and coupling criteria at arbitrary entry laws. |
| support | [Line labels](#probability) | Linear conditional test, bounded free exclusion, sharpness and planar consequence. |
| support | [tracial setting of the question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite denominator problem and free tuple. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion and image conventions. |
| dependency | [two graph properties](Yin_C_F0598_v1.md#graph) | Graph properties, constants and component bounds. |
| dependency | [sampling proof](Yin_C_F0598_v1.md#sampling) | Simultaneous deletion budget in the graph samples. |
| dependency | [rank test](Yin_C_F0598_v1.md#sampling-rank) | Order of choice of the small constants. |
| dependency | [sparse affine criterion](Yin_C_F0598_v1.md#statement) | Affine criterion, uniqueness, rank and absence of fixed linear relations. |
| dependency | [analytic differential argument](Yin_C_F0597_v1.md#argument) | Meromorphic field, simultaneous specialization and kernel parameterization. |
| dependency | [restricted-minor argument](Yin_C_F0597_v1.md#vanishing) | Identities of restricted minors after replacing a pair. |
| dependency | [duality](Yin_C_F0424_v1.md#pairs) | Strict expansion of the transpose and span of noise images. |
| dependency | [first differential count](Yin_C_F0598_v1.md#first) | First differential equality and initial deficit over the field of germs. |
| dependency | [slope derivative](Yin_C_F0597_v1.md#count) | Derivative of a nonconstant slope recovered from both vectors. |
| dependency | [class specialization and component count](Yin_C_F0598_v1.md#bounded) | Differential independence, class specialization and counting missing sites. |
| dependency | [affine uniqueness](Yin_C_F0598_v1.md#uniqueness) | One-dimensional solution space for just the diagonal and variable equations. |
| dependency | [restriction to analytic pairs](Yin_C_F0597_v1.md#sets) | Holomorphic substitutions and exclusion of individual off-line points. |
| dependency | [strict flag](Yin_C_F0385_v15.md#blocks) | Flag at a nonshrunk tuple and determinant factorization. |
| support | [triangular model](../tasks/Yin_T_F0013_v2.md#input-model) | Scaling and truncation hypotheses. |
| dependency | [compactness and small-site argument](Yin_C_F0598_v1.md#domain) | Bounded free tier and diagonal compactness with odd transpose signs. |
| dependency | [isolated-site example](Yin_C_F0598_v1.md#sharp) | Counterexample at and below the fixed constant two. |
| dependency | [planar Brown convergence](Yin_C_F0592_v1.md#statement) | Almost sure weak limit on exact sizes. |
| review | [Independent review](../audits/reviews/Yin_R_F0604_v1.md#finding) | Singularity probabilities from arbitrary marginals and the sparse criterion with unrestricted atomless components. |

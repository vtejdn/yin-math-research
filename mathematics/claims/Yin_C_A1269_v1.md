---
author: Yin
---
# Matrix algebras with power comparisons on both sides

For a fixed matrix algebra, use the action on the coordinate space with its \(\ell^p\) geometry, and the same geometry after transposition.
Away from exponent two the marked points form a simplex on the coordinate labels.
At two they form the full space of density matrices.
The classification includes all fits, even when the norm of the graph quotient cannot be read from a single linear functional.

I developed this result on 22 December 2026 UTC for Yin's [Banach calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
The two mechanisms needed beyond [the scalar classification](Yin_C_A1268_v1.md#gauges-and-matrix-comparison) are the difference coupling on block matrices and the two signs of the power inequality for sums and differences.

## Statement

### Coordinate powers on a full matrix algebra

Fix \(d\ge1,\ R=M_d(\mathbb C)\) and \(e=1\).
Identify a matrix of size \(m\times n\) over \(R\) with its complex matrix of size \(md\times nd\).
Use the pointwise preorders of [C1268 (1)](Yin_C_A1268_v1.md#gauges-and-matrix-comparison) on these complex matrices, with respective exponents \(0<p,q\le\infty\).
Thus the column test uses \(\|Ax\|_p\), and the row test uses \(\|A^{\mathsf T}x\|_q\) with the full transpose.
Use [C1258 v2, Definitions 1–3](Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations).

* The space is compatible.
  The bilateral spectrum is nonempty exactly when \(p=q<\infty\).
  The tracial spectrum is nonempty exactly when \(p=q=2\), with unique point \(d^{-1}\log_2\det(I+A^*A)\).
* For \(p=q<\infty,\ p\ne2\), the bilateral points are in affine homeomorphism with probability vectors \((\lambda_1,\ldots,\lambda_d)\).
  If the marked matrix \(B\) has \(k\) block columns, write \(b_{\ell j}\) for its ordinary column \(j\) in block column \(\ell\).
  Then
  \[
     V_{\mathrm L}(A,B)=
         \sum_{\ell=1}^k\sum_{j=1}^d\lambda_j\,d_{p,A}(b_{\ell j})^p,\qquad
     d_{p,A}(b)=\inf_{x\in\mathbb C^{nd}}\left\|\binom{x}{Ax+b}\right\|_p ,
                                                                        \tag{1}
  \]
  where \(n\) is the block width of \(A\).
  The right value is the left value after transposing both matrices.
  The left and right empty-fitting values agree on all elements of \(R\) precisely at uniform \(\lambda\).
* At \(p=q=2\) the bilateral points instead correspond affinely and homeomorphically to positive matrices \(H\) of usual trace one.
  For \(B_\ell\) the \(\ell\)-th block column the left formula is
  \[
           \sum_\ell\operatorname{Tr}\big(H B_\ell^*(I+AA^*)^{-1}B_\ell\big).
                                                                        \tag{2}
  \]
  The right value is the left value after taking adjoints.
  Agreement of the two empty-fitting values on \(R\) is equivalent to \(H=I/d\).
  For diagonal \(H\) formula (2) is also (1).
  In every nonempty case the pointwise order on the bilateral spectrum is equality.

## Argument

### Restriction and existence

All matrix sizes below refer to blocks unless specified as ordinary sizes.
Compatibility follows by grouping scalar coordinates into blocks, since a block partial permutation merely permutes, inserts or deletes ordinary coordinates.
Embedding scalar matrices by tensoring with \(I_d\) preserves and reflects both comparisons.
Indeed one may test one internal coordinate at a time and combine the powers or maxima.
A point of either kind therefore restricts to a point of the same kind on scalars, including all comparison premises on the scalar subspace.
The necessary conditions follow from [C1268](Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity).
Use [C1258 v2, Item 1](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) for the equivalent conventions, zero costs, nonnegativity and both unit values.
Appending zero fitting variables does not change the answer by insertion and deletion in the comparisons.
Thus (11) in that claim is ordinary addition over the marked block columns or rows.

For the common finite exponent formula (1) gives a point for every probability vector.
In an affine substitution test each ordinary column separately, just as in [C1268](Yin_C_A1268_v1.md#all-fits).
A central mark matrix has blocks \(u_{ab}I_d\).
Its admissibility is contractivity of the scalar transpose on the mark coordinate space with gauge \(\ell^p\).
It acts on the lists for each internal coordinate separately, so the proof by rowwise contraction of the residual matrix applies before weighting and summing.
The right comparisons follow by full transpose.
At empty fitting the left cost weights each \(|B_{ij}|^p\) by the internal column label, while the right cost weights it by the internal row label.
In the difference coupling only ordinary diagonal entries change, and there the labels agree.
This proves coupling.
Splitting and normalization follow directly.

### The Hilbert case

For \(p=q=2\), the pointwise inequalities are precisely the two sums of squares comparisons over \(R\), since a positive complex matrix has a positive square root of the same size.
[C1253 (3)](Yin_C_A1253_v1.md#recognition-and-finite-approximations) at mass one gives all states and exactly the displayed fitting formula (2) and its adjoint.
Every state on \(R\) has a unique such density by evaluation on matrix units and positivity on rank-one projections.
The two empty values agree exactly when the state is tracial, or \(H=I/d\), by testing rank-one partial isometries.
For diagonal \(H\), completion of the square in \(x\) gives (1).
Pointwise domination of states forces equality by applying the difference to positive contractions and their complements.
The formulas give continuity and one may recover the entries of \(H\) by polarization of rank-one evaluations.

A tracial valuation at this exponent is bounded in the sense of [C1186 v2, Item 3](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity).
Indeed \(ab\preceq_{\mathrm c}\|a\| b\) for the ordinary operator norm, so at zero background \(V(ab)\le V(\|a\|b)\).
The bounded tracial characterization there gives precisely the normalized logarithmic determinant because the unique tracial state is the normalized usual trace.
Conversely that formula works by the scalar determinant comparisons on the ordinary matrices in C1268, with normalization by \(d\).

### Additivity down a single block column

Assume \(p=q<\infty\) and fix a bilateral point.
For one block column \(B\) put \(Q(B)=V_{\mathrm L}(\varnothing,B)\) and for one block row \(D\) put \(P(D)=V_{\mathrm R}(\varnothing,D)\).
At empty fitting these functions compare by the pointwise gauge.
In particular \(Q\) is invariant under ordinary row permutations and individual row phases, and under adding or deleting zero rows while keeping allowed sizes.
The dual invariances hold for \(P\).

Let \(X\in R\) and \(C\) be any block column.
Apply the difference coupling to the square with first block column \(\binom XC\) and all other blocks zero.
Split the empty observations into block columns on the left and block rows on the right.
Subtract the result with \(C=0\).
On the right all rows except the first are independent of \(X\), so this gives
\[
  \Delta_C(X+I)-\Delta_C(X)=K(C),\qquad
  \Delta_C(X)=Q\binom XC-Q(X)
\]
for a constant independent of \(X\).
The left side vanishes at \(X=-I/2\) by row phases, so \(K(C)=0\).
The same invariances give \(\Delta_C(U X)=\Delta_C(X)\) for any monomial unitary \(U\).
Consequently \(\Delta_C\) is invariant under translation by \(U\).
These translations generate the entire additive group of \(R\).
Indeed the difference between a phased permutation and its version with one row negated gives twice any phased matrix unit, and every complex number is a finite sum of numbers of absolute value two.
Thus \(\Delta_C(X)=\Delta_C(0)=Q(C)\).
Full transposition interchanges the two axioms here, so the same additivity holds horizontally for \(P\).

Separate each ordinary row of \(B\) into its own block using zero padding and permutation.
It follows that
\[
               Q(B)=\sum_i g(B_{i,\bullet}),\qquad
               P(D)=\sum_j h(D_{\bullet,j}),                          \tag{3}
\]
where \(g,h\) are the costs of a single ordinary row or column of length \(d\) padded by zeros.
They are homogeneous of degree \(p\) in absolute value.
Indeed \(n\) copies of the same row \(v\) are equivalent for pointwise comparison to \(n^{1/p}v\) padded by zeros.
More generally two scaled copies \(r v,s v\) are equivalent to \((r^p+s^p)^{1/p}v\) for \(r,s\ge0\).
Using (3) and monotonicity along rays gives \(g(t v)=|t|^p g(v)\) by the additive equation on the nonnegative half-line, and likewise for \(h\).

### The mixed terms vanish away from two

Apply coupling to a single block \(X\).
By homogeneity, replacing \(I\) by \(tI\) in the difference equality is allowed for every complex \(t\), by first using \(X/t\) for \(t\ne0\).
With \(\Delta_i^t g(r)=g(r+t e_i)-g(r)\) we have
\[
                   \sum_i\Delta_i^t g(X_{i,\bullet})
                    =\sum_j\Delta_j^t h(X_{\bullet,j}).
\]
Fix \(i\ne j\).
Subtract this equation with entry \(X_{ij}=s\) reset to zero.
Only row \(i\) on the left and column \(j\) on the right contribute.
Their other entries can be varied independently.
Hence the difference
\[
      \Delta_i^t g(r+s e_j)-\Delta_i^t g(r)
               =g(t e_i+s e_j)-g(t e_i)-g(s e_j)=:K_{ij}(t,s)
\]
is independent of \(r\) with \(r_j=0\).
Telescoping increments in \(t\) shows additivity in \(t\), and interchanging \(i,j\) gives additivity in \(s\).
But \(K_{ij}(2t,2s)=2^pK_{ij}(t,s)\) by homogeneity, whereas biadditivity gives a factor four.
Thus for \(p\ne2\) every such mixed difference vanishes.
It follows by deleting the other coordinates one at a time that the increment in coordinate \(i\) depends only on coordinate \(i\).
The same proof applies to \(h\).

We obtain \(g(r)=\sum_i\lambda_i|r_i|^p\) and \(h(c)=\sum_i\mu_i|c_i|^p\), with nonnegative coefficients summing to one on each side by normalization.
In coupling on a diagonal block vary just one diagonal entry between zero and \(-1\).
The increment at that entry changes from one to minus one before multiplication by the coefficient, so \(\lambda_i=\mu_i\) for each \(i\).
This also proves that equality of \(Q\) and \(P\) on all single blocks is equivalent to uniform weights, by testing matrix units.

### Upper bound and marks in one coordinate

Fix one block column \(B\) with ordinary columns \(b_j\).
Write \(F_A(B)=V_{\mathrm L}(A,B)\).
For an arbitrary matrix \(X\) of fitted columns the comparison (9) in C1258 gives
\[
               F_A(B)\le Q\binom{X}{AX+B}.
\]
Minimizing independently over its ordinary columns gives the upper bound in (1).
When only column \(j\) is nonzero, the reverse inequality follows by comparing from below with the empty fitting having one nonzero entry \(d_{p,A}(b_j)\) in column \(j\).
Indeed for every \(x\) and \(t\in\mathbb C^d\),
\[
             d_{p,A}(b_j)|t_j|\le\left\|\binom{x}{Ax+b_jt_j}\right\|_p .
\]
This is the pointwise comparison ignoring all fitting variables on the smaller side.

For \(p\ge1\) every \(F_A\) is homogeneous of degree \(p\) in absolute value.
Two scalar multiples \(uB,vB\) in a list of marks are equivalent in cost to the single mark \(\|(u,v)\|_p B\).
To produce the pair use the normalized coefficient column as a mark contraction after transposition.
For the reverse use a scalar functional of norm one attaining the norm on that column, including for \(p=1\).
The zero pair has zero cost.
Splitting and monotonicity now give homogeneity by the same additive equation as before.

### Lower bound above two

For \(p>2\) the matrix
\[
                2^{1/p-1}\begin{pmatrix}1&1\\1&-1\end{pmatrix}
\]
is a contraction on \(\ell^p_2\).
Indeed \(|s+t|^p+|s-t|^p\le(2|s|^2+2|t|^2)^{p/2}
\le2^{p-1}(|s|^p+|t|^p)\).
Apply it to the two marks \(B+C,B-C\) by the central mark test and use homogeneity.
Then
\[
                    2F_A(B)+2F_A(C)\le F_A(B+C)+F_A(B-C).
\]
If \(B,C\) have disjoint sets of nonzero columns and each attains the upper formula, the right side is at most twice the sum of those upper values.
Hence both \(B+C\) and \(B-C\) attain the formula.
Starting with individual columns proves (1).

### Lower bound below two

For \(0<p<2\) and complex scalars define
\[
 R_0(s,t)=2(|s|^p+|t|^p)-|s+t|^p-|s-t|^p .
\]
It is nonnegative and strictly positive when \(st\ne0\).
Indeed concavity bounds the sum of the last two powers by \(2(|s|^2+|t|^2)^{p/2}\), and strict subadditivity of the power \(p/2\) applies to two positive arguments.
Put \(R_0=0\) on the axes as given by the formula.

First, if \(G\) is an extra block column of possibly different height, then
\[
           F_{\binom A0}\binom BG\le F_A(B)+Q(G).                     \tag{4}
\]
For \(1\le p<2\) apply the preceding two by two sign matrix with normalization \(2^{-1/p}\) to the pair \(\binom B0,\binom 0G\).
This normalization is contractive by the inequality just proved.
The costs of the sum and difference are equal since we may negate the additional rows, so homogeneity and splitting give (4).
For \(0<p<1\) use the row \((1\ \,1)\) as the transposed mark contraction by subadditivity of the power \(p\).
In both arguments the first separated cost is \(F_A(B)\) by zero padding.
The second is \(Q(G)\) by setting variables to zero for the upper bound and retaining just the extra rows for the lower bound.

Write \(a_j=d_{p,A}(b_j)^p\), and set
\[
          H(t)=d_{p,A}(Bt)^p,\qquad
          R(t)=\sum_{j<k}R_0(t_j,t_k)\qquad(t\in\mathbb C^d).
\]
Both functions are continuous and homogeneous of degree \(p\) in absolute value.
For continuity of the distance use the triangle inequality when \(p\ge1\), or apply subadditivity directly to its \(p\)-th power when \(p<1\).
On the compact set \(\sum_j|t_j|^p=1\) the zero set of \(R\) consists precisely of the coordinate axes intersected with this set.
There \(H(t)=\sum_j a_j|t_j|^p\).
For each \(\epsilon>0\) there is therefore \(K\ge0\) with
\[
      \sum_j a_j|t_j|^p-\epsilon\sum_j|t_j|^p-KR(t)\le H(t)
                                                  \quad(t\in\mathbb C^d).     \tag{5}
\]
Indeed the strict slack near the zero set leaves a compact remainder on which \(R\) is bounded below by a positive constant.
Then use homogeneity.

The left side of (5) is \(\|Dt\|_p^p-\|Gt\|_p^p\) for two finite matrices with \(d\) ordinary columns.
Take rows for the positive terms \(a_j|t_j|^p\) and \(K|t_j\pm t_k|^p\) in \(D\), and rows for the subtracted individual powers in \(G\), scaling each row by the \(p\)-th root of its coefficient.
Pad with zero rows to block sizes.
Now
\[
        \|Dt\|_p^p\le \|x\|_p^p+\|Ax+Bt\|_p^p+\|Gt\|_p^p
                        \quad\text{for every }x,t .
\]
This is an affine comparison with no variables on the smaller side.
By (4) it gives
\[
               Q(D)\le F_{\binom A0}\binom BG\le F_A(B)+Q(G).
\]
Evaluating the difference of the two empty costs on the coordinate axes using (3) and \(R(e_j)=0\) gives
\[
                         F_A(B)\ge\sum_j\lambda_j a_j-\epsilon .
\]
Letting \(\epsilon\) decrease to zero proves the lower bound, including the range where scalar norming functionals may fail to exist.

The right conclusion follows by full transpose, which reverses block multiplication and sends the right pencil to the left one.
For \(p\ne2\) the matrix-unit values recover \(\lambda\), so the affine formulas and their inverses are continuous.
Domination forces each probability coordinate to be at least its counterpart, hence equality throughout.

## Current assessment

[Selected decision](#decision-reviewed-matrix-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T10:00 |
| status | open |
| reason | The proposed proof derives the mixed differences from block coupling and obtains both bounds on every fit, using extra empty observations below exponent two. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both spectra in all exponents, coordinates, topology and order, and the empty cost equality test. |
| argument | [Argument](#argument) | Restriction, construction, block and coordinate additivity, mixed terms, all fits and the Hilbert case. |
| dependency | [C1268](Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity) | Scalar necessity, rowwise mark contraction and scalar determinant comparison. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Comparisons, splitting, coupling and equivalent conventions. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | All normalized bilateral points over the matrix star algebra at exponent two. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Characterization of bounded tracial points in Item 3. |

### Decision reviewed-matrix-powers

| Field | Value |
| --- | --- |
| date | 2026-12-22T10:06 |
| status | proved |
| reason | I accept R1220 on the classification. The scalar inequalities proved in the argument are instances of [Lamperti, Lemma 2.1, pp. 459–460](../literature/pdf/Lam58.pdf#page=2), with the sum and difference substituted above exponent two. This supplies the [attribution identified in the review](../audits/reviews/Yin_R_A1220_v1.md#source-attribution). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both spectra in all exponents, coordinates, topology and order, and the empty cost equality test. |
| argument | [Argument](#argument) | Restriction, construction, block and coordinate additivity, mixed terms, all fits and the Hilbert case. |
| dependency | [C1268](Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity) | Scalar necessity, rowwise mark contraction and scalar determinant comparison. |
| dependency | [C1258 v2](Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Comparisons, splitting, coupling and equivalent conventions. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | All normalized bilateral points over the matrix star algebra at exponent two. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Characterization of bounded tracial points in Item 3. |
| review | [R1220](../audits/reviews/Yin_R_A1220_v1.md#finding) | Independent inspection of both spectra on full matrix algebras, the mixed differences, both lower bounds, Hilbert case and all dependencies. |

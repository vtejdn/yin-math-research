---
author: Yin
---
# A rank criterion and the integral determinant bound in size three for ordered products

Suppose \(u,v\) generate a group mapping onto the restricted wreath product of two infinite cyclic groups, with \(u\) at the origin and \(v\) acting by shift.
For three by three matrices on \(u^i v^j\), a nonzero commuting determinant already forces injectivity.
There is an exact rank criterion even for a zero commuting determinant.
In either case Gaussian integer coefficients give a nonnegative logarithmic integral omitting the kernel.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It extends the [two by two calculation of C1550](Yin_C_A1550_v1.md#statement) under the stronger height assumption.
A separate step is needed when two leading rows lie on the same constant line.

## Statement

Let \(\langle u,v\rangle\) be torsion-free and map onto
\[
             \Lambda=\left(\bigoplus_{j\in\mathbb Z}\mathbb Z\right)
                                      \rtimes\langle v\rangle
\]
by sending \(u\) to \(X_0\) and \(v\) to the indicated shift, where \(X_j\) generates the \(j\)-th summand and \(v^{-1}X_jv=X_{j+1}\).
We distinguish the original group and the quotient by specifying the evaluation.
Use regular traces summed on matrix diagonals.
Let
\[
 Q(a,b)=\sum_{ij} Q_{ij} a^i b^j,\qquad
                   Z=\sum_{ij} Q_{ij}u^i v^j
\]
for a three by three Laurent polynomial matrix with constant complex coefficients.
Call the ranks of the horizontal and vertical coefficient arrays in [C1550](Yin_C_A1550_v1.md#statement) \(r_a,r_b\), respectively.
Let \(\rho\) be the regular rank, \(\ell\) the full logarithmic determinant and \(\mathcal P\) the logarithmic integral omitting zero.

* If \(r=\min(r_a,r_b)\le2\), then \(\rho(Z)=r\).
* If both ranks are three, then \(\rho(Z)=2\) exactly when there exist
  \[
                 L\in\mathrm{GL}_3(\mathbb C(a)),\qquad
                 R\in\mathrm{GL}_3(\mathbb C(b))
  \]
  such that the commuting matrix \(L Q R\) has a two by two zero submatrix.
  In all other cases with both ranks three, \(\rho(Z)=3\).

In particular \(\det Q\ne0\) implies \(\rho(Z)=3\).
Always \(\mathcal P(Z)>-\infty\), and for Gaussian integer coefficients
\[
                                  \mathcal P(Z)\ge0.                  \tag{1}
\]

## Argument

Write \(u_j=v^{-j}uv^j\).
Projection to the shift gives a height with \(v\) at one and all \(u_j\) at zero.
Any finite list of distinct \(u_j\) has independent integer heights on its subgroup by the images \(X_j\).
The shift and the coordinate sum give independent heights for \(v,u\), and \(u^k\) cannot commute with \(v^j\) for \(kj\ne0\) by the same quotient.

Thus C1550 gives the results when \(r\le2\).
If \(r=3\) it gives at least rank two and a two by two submatrix of finite full logarithm, nonnegative in the arithmetic case.
If \(\rho(Z)=2\), the logarithmic assertions follow by the [same singular value comparison](Yin_C_A1550_v1.md#selecting-rows-and-columns).
A two by two zero submatrix after the indicated changes forces rank at most two.
Indeed multiplying by \(L(u)\) on the left and \(R(v)\) on the right evaluates the commuting entries in precisely that order, so zero entries remain zero by clearing the separate denominators on the two sides.
Both changes are invertible in the logarithmic ring by one-variable determinants, and the remaining support is contained in one row and one column.

We now assume \(r=3\) and prove that either such a zero submatrix exists or \(Z\) has finite full logarithm, nonnegative in the arithmetic case.

### Two calculations of the costs

Perform the operations below over the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
For Gaussian integer input perform them also on the image of the original matrix over the skew Laurent series of [C1554](Yin_C_A1554_v1.md#statement), in the shift variable \(v\) with coefficient field \(\mathbb Q(i)(X_j:j\in\mathbb Z)\).
All choices before this second calculation can be made over \(\mathbb Q(i)\) in the arithmetic case, as detailed below.

The operations are shears, permutations, invertible constant matrices, invertible rational matrices in \(u\) alone, and multiplication of individual rows or columns by powers of \(v\).
The changes of the full logarithm on the original group are the same as the changes of \(b\) from C1554 whenever the formal matrix is invertible.
Indeed the costs are zero for shears, permutations and shift powers, and agree for one-variable matrices by the circle mean of their determinants, including constant matrices.
The shears will involve only sums and products of shift powers and rational functions of the individual \(u_j\).
All such functions have their stated interpretations in both calculations when their one-variable denominators are nonzero.

We will reach a matrix with nonnegative shift heights, with height zero matrix \(N\) and its commuting counterpart \(N_{\rm c}\) obtained by sending the \(u_j\) to \(X_j\).
We check in each successful case that \(\det N_{\rm c}\ne0\), \(\ell(N)>-\infty\) and in the arithmetic case
\[
                            \ell(N)\ge\beta(\det N_{\rm c}).          \tag{2}
\]
This suffices.
In the original group the height zero inequality gives at least \(\ell(N)\).
In the arithmetic case C1554 (2) gives formal invertibility and value \(\beta(\det N_{\rm c})\) for the final matrix.
Inverting the operations gives formal invertibility of the original image as well.
Cancelling the identical costs in (2) and applying C1554 (3) to that Gaussian integral image gives (1).
In the complex case all costs are finite.

### Preparing the first rows

Multiply by a common power of \(v\) on the right so that \(Q\) is polynomial in \(b\).
As long as the coefficient of \(b^0\) has a common nonzero constant kernel vector, use an invertible constant column change to put such a vector last and divide the last column on the right by \(v\).
All powers stay nonnegative.
Each division lowers by one the vanishing order at zero of a fixed nonzero three-row minor of the vertical stack, by the [column preparation of C1550](Yin_C_A1550_v1.md#two-by-two-matrices).
The required changes can be chosen over the coefficient field by ordinary elimination on all the constant coefficient rows.
At termination the coefficient rows in powers of \(a\) of the \(b^0\) matrix span the three-dimensional constant row space.
These operations preserve both coefficient ranks.

Use left row changes over the rational function field in \(a\) to choose a basis of the three rows adapted to their orders in \(b\).
Specifically, in their span filter by vanishing of the first \(j\) coefficients in \(b\), and choose bases for successive quotients with lifts to that span.
Rows starting at the same order then have independent leading rows over the rational function field.
At least one starts at zero.
Their order zero rows still have no common constant kernel since the change is invertible on the left.
In particular, if there is only one row starting at zero, its three entries at that order are linearly independent over the constants.

If a row starts at \(j\) with leading vector \(p(a)\), multiplying it on the left by \(v^{-j}\) gives height zero row \(p(u_j)\).
For the moment examine just the determinant with a separate \(X_j\) at each distinct order.
If this determinant is nonzero, perform the indicated shifts.
At most one of the variables can be used by more than one of three rows.
Place it last and apply [C1555 (1)](Yin_C_A1555_v1.md#statement) using the independent heights.
This gives finiteness and (2).

### Two leading rows in a common constant line

Suppose that determinant vanishes.
Before performing any left shifts we can obtain three rows \(P,Q',R'\) starting respectively at \(0,j,k\), with \(0\le j<k\), and leading rows
\[
                        p(a),\qquad e_1^t,\qquad e_1^t ,
                  \qquad p_2(a),p_3(a)\text{ independent over constants}. \tag{3}
\]
Here \(e_1^t=(1,0,0)\).

If all orders are zero, their independence excludes vanishing.
If two are zero, the plane of their leading rows over the rational function field in \(X_0\) must contain the leading row of the third in a distinct variable.
Consequently it contains the constant coefficient vectors of that third row after clearing its denominator, by comparing powers of the distinct variable in the determinant.
They span a line, since a constant plane would give a common constant kernel at order zero.
Use a constant column change sending this line to the first coordinate, choose a leading basis containing \(e_1^t\) by rational row operations within the two earlier rows, and normalize the later leading vector by a rational multiple.
The remaining leading row projects to a pair of linearly independent functions by the same exclusion of a common constant kernel.

If only one order is zero, linear independence of its three entries over the constants persists after adjoining independent variables.
Vanishing therefore requires the other two leading rows to be proportional.
Equal orders contradict their independence in the filtration.
For distinct orders, comparing the ratios to one nonzero entry in separate rational function fields forces those ratios to be constant.
Thus the two vectors lie in a common constant line, and the same column change and normalizations give (3).
All choices use the field of the data by linear elimination and comparisons of coefficients.

### The first differing coefficients

For each of \(Q',R'\), take the pair of ratios of its last two entries to its first as formal power series in the commuting variable \(b\) over the rational function field in \(a\).
These series have zero constant term by (3).
If the two pairs coincide with one pair of series having constant scalar coefficients, the pair belongs to \(\mathbb C(b)^2\).
Indeed specialize \(a\) to avoid the finitely many poles of the row coefficients, using that the initial first component after division by the starting power is one.
This gives the same series by formal division, now from rational functions in \(b\) alone.
Subtracting the two multiples of column one from columns two and three on the right gives a two by two zero block.
Up to this point all row changes are over \(\mathbb C(a)\) and all column changes over \(\mathbb C(b)\), so this is precisely the obstruction in the statement.

Otherwise let \(l\ge1\) be the first degree at which the two coefficients are not the same constant pair, and denote them by \(q(a),r'(a)\), respectively.
Subtract from the last two columns the first column times the common truncated series of degrees below \(l\), acting on the right in \(v\).
This preserves the leading rows (3).
The last two entries of \(Q',R'\) now start no earlier than \(j+l,k+l\) with coefficient pairs \(q(u),r'(u)\) at those degrees, writing powers of \(v\) on the right.
Indeed this column operation involves only powers of the second variable on the right, and the leading first entries were normalized to one.
The ratio calculation used no division by a two-variable operator.

Multiply the rows \(Q',R'\) on the left by \(v^{-j},v^{-k}\).
Their first entries start at height zero with one.
Subtract a left multiple of the shifted \(Q'\) from the shifted \(R'\) to make the first entry vanish through height \(l\).
The multiplier has constant one and only nonnegative heights through \(l\).
It is obtained recursively, at each step adding the homogeneous discrepancy to the multiplier since the leading entry of the shifted \(Q'\) is one.
This finite shear requires no inverse beyond the single-variable fractions.
Finally shift the difference row on the left by \(v^{-l}\).
All heights are nonnegative, and the rows of the height zero matrix \(N\) are
\[
               p(u),\qquad (1,0,0),\qquad (0,D_2,D_3),\qquad
          (D_2,D_3)=r'(u_{k+l})-q(u_{j+l}).
\]
Only the constant of the shear multiplier contributes to the last two components there.

The commuting determinant is, up to sign,
\[
      (r'_3(X_{k+l})-q_3(X_{j+l}))p_2(X_0)
              -(r'_2(X_{k+l})-q_2(X_{j+l}))p_3(X_0),                \tag{4}
\]
indexing the two components by columns two and three.
The three variables are distinct.
The pair difference is nonzero by the definition of \(l\), since equality in distinct variables would force constant values.
By (3) the determinant is nonzero.
Eliminating the unit row and then the one-variable unit \(p_2(u)\) gives
\[
                           \ell(N)=\ell(D_3 p_2(u)-D_2 p_3(u)).
\]
Indeed the second pivot is \(D_3-D_2 p_2(u)^{-1}p_3(u)\), and multiplication by \(p_2(u)\) on the right restores the first pivot cost.
The scalar in the last logarithm is the ordered rational evaluation of (4) at \(u_{k+l},u_{j+l},u_0\) in that order.
By [C1555 (2)](Yin_C_A1555_v1.md#statement) its logarithm is finite and (2) holds in the arithmetic case.
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-ordered-three)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:56 |
| status | open |
| reason | The necessity of the zero block, both cases of coincident leading rows and the comparison of the formal and analytic calculations await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact rank criterion, finite logarithm and the Gaussian integer sign for ordered matrices of size three on a group mapping onto the shifted free abelian group. |
| argument | [Argument](#argument) | Prepare the leading rows, separate a repeated constant direction by comparing two series and use the analytic weight to recover the formal coefficient costs. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Lower rank two, positive singular comparison and column preparation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and height zero comparison. |
| dependency | [C1554](Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Formal coefficient weight over the wreath product, elementary costs and Gaussian integer nonnegativity. |
| dependency | [C1555](Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | Analytic bounds for rows in one variable each and for ordered rational products. |

### Decision reviewed-ordered-three

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:59 |
| status | proved |
| reason | I accept the proof after checking both cases of coincident leading rows, the first different coefficient of the two ratios, the order of the last scalar and the matching of all logarithmic costs against R1515. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact rank criterion, finite logarithm and the Gaussian integer sign for ordered matrices of size three on a group mapping onto the shifted free abelian group. |
| argument | [Argument](#argument) | Prepare the leading rows, separate a repeated constant direction by comparing two series and use the analytic weight to recover the formal coefficient costs. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Lower rank two, positive singular comparison and column preparation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, shears and height zero comparison. |
| dependency | [C1554](Yin_C_A1554_v1.md#decision-reviewed-first-weight) | Formal coefficient weight over the wreath product, elementary costs and Gaussian integer nonnegativity. |
| dependency | [C1555](Yin_C_A1555_v1.md#decision-reviewed-factor-costs) | Analytic bounds for rows in one variable each and for ordered rational products. |
| review | [R1515](../audits/reviews/Yin_R_A1515_v1.md#finding) | Independent review of the entire rank criterion, both leading row cases, the formal and analytic costs and the arithmetic sign. |

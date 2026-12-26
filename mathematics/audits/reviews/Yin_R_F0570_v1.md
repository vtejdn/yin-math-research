---
author: Yin
---

# Principal deletions for exact transpose forms and the even-rank skew comparison

## Finding

At 2026-12-26T07:47 an isolated agent independent of proof development reviewed both statements and the entire argument of [the fixed candidate of 2026-12-26T07:43](../../claims/Yin_C_F0567_v1.md#decision-forms-candidate).
The initial inputs were that candidate, its specified mathematical dependencies, the relevant Task and array definitions, the cited Youla source unit and the applicable rules.
The reviewer received no development discussion, author defense or prior review conclusions.
The review checked the use of the fixed results at the scopes below, without a new full proof audit of those inputs or of Youla's original article.

**Both statements follow under the stated hypotheses.**
I found no gap requiring repair.
The projected conclusion uses an admissible pair chosen to satisfy both inclusions and concerns the field-invertible sizes on the qualifying paths.
When the least active rank is two, the cutoff is zero and one common scalar per size remains.
The review does not address completion of the unrestricted planar problem.

### Selection and scale

Freezing the data in the specified order fixes the sites, the correction and the eligible graph before the remaining independent marks.
The cut losses are exponentially small, so a probability greater than \(n^{-6}\) jointly with the member tests leaves a conditional event of probability at least \(n^{-8}\) for some frozen data.
The form, invertibility and observation tests can all be imposed on that event.
No lower bound on the probability of the form by itself is needed.

For \(L=X\operatorname{diag}(s_a)Y^*\) in increasing order we have \(L^{-\mathsf T}e=\bar X\operatorname{diag}(s_a^{-1})Y^{\mathsf T}e\).
With \(a\) singular values at most \(e^{-b^4}\) among the first \(r\), the first \(a\) columns of \(Y\) satisfy the frame hypothesis.
Their site determinant and the force estimate therefore give a lower bound
\[
 e^{-b^3} n^{-4(r-a)}\prod_{j\le a}s_j^{-1}
\]
for the full \(r\)-volume outside the permitted fraction, including \(a=0\) by the empty product.
The remaining inverse factors cost at most \(e^{(r-a)b^4}\), and transposition changes the inverse only by the sign.
This proves the designation bound at each successful member.

The ordered marked cut supplies enough edges from designated centers.
After removing the center and changed leaves, the box argument gives a common positive fraction of bad sites, with fixed source counts and disjoint nonempty changes on the retained axes.
Maximizing \(H_r\) before dividing by \(\det E\) gives (3) at every corner.
The invertible active block preserves a lower bound \(c/n\) on the joint stretch of the disjoint residuals.
The force estimate then gives \(c n^{-5}\) for the column list, so each raw derivative costs at most \(C n^5\) after the change of variables.
This uses only one frame and requires no separation test.

### Elimination at the zero corner

The signs in (4) follow from \(C(x)^{\mathsf T}=\tau B(x)\) and \(E^{-\mathsf T}=\tau E^{-1}\).
In particular the two signs cancel in the transpose of the \(F\) observation.
Before using the actual \(R\), expansion in its formal minors gives a separate degree \(2(r-s)\) for every column of order \(s\), including order zero.
At a given site the chosen columns span the entire nonempty table there.
Replacing the last column by the actual determinants and bounding its cofactors by the maximal minor proves (5), also at rank zero.

The selected rows use at most \((2r+1)l\) axes.
Each nonzero corner on the remaining \(2r+1\) chosen axes has a variable differentiating only the appended row.
The total degree in those axes is bounded by the \(r\) top rows and \(r\) leftmost columns, with their intersections charged twice.
Consequently the alternating difference recovers the differentiated value at zero as in (6), even if the undifferentiated zero row was already selected.
Differentiation here precedes the substitution \(F=0\).
The inverse of the leading block at zero gives the Schur term \(FdF^{\mathsf T}-QF^{\mathsf T}-\tau FQ^{\mathsf T}\), confirming (7).

For the symmetric case the determinant differential alternates in the column indices of the \(r\) factors.
A quadratic factor contracts two such indices against symmetric \(d\) and vanishes.
In degree \(r\) every term using \(R\) has such a factor.
The substitution \(G=FQ^{\mathsf T}\) contributes \(\det Q\).
Each permutation cycle has two consistent orientations with the same sign, including multiplicity two for loops and two-cycles.
Insertion in \(r-1\) existing positions or as a singleton of weight two gives the multiplier \(r+1\), hence (8).

For the alternating case Youla's unitary congruence applies to the complex skew matrix \(d\).
Its nullity is even, so complementary choices of columns in the pairs give two isotropic half-dimensional spaces even when \(d\) is singular.
Their image volumes under \(U\) have product at least the full volume by orthogonal projection.
For the larger choice the direction \(P W^{\mathsf T}\) kills the quadratic term, and the top coefficient is the determinant of the congruence of the standard skew matrix by \([QW,P]\).
This proves (9) including singular \([QW,P]\).

In both cases the calculation holds for unrestricted formal \(R\), whose distinct minors have disjoint monomial supports.
Only the coefficient of the empty minor survives the derivative at zero.
Testing the isometry variables on an orthonormal basis of the range of \(U\), or on the first \(k\) rows using the range of \(UW\), yields the required full volume or the square of the half-volume.
The fixed-degree product bound and (6) thus give a nonzero polynomial for some fresh corner whenever the selected minor is nonzero at the site.
All possible table choices form a fixed finite family.
The simultaneous frame test leaves a common site where the lower bound exceeds (5), since \(e^{b^4-b^3}n^{-C}\) diverges.

Summability of the joint failure and eventual validity of the tests suffice for arbitrary couplings.
Measurability and Fubini give vanishing exceptional area with the finite sheet maximum.
At a passing site the response numerators have orders \(N-r\) and \(N-r+k\), respectively.
Dividing the corresponding products of largest singular values by the deletion bound gives both claimed estimates.
A scalar addition to a symmetric principal block preserves symmetry, which passes to its Schur complement whenever the changed block is invertible.
For odd \(r\) a principal deletion of an invertible skew matrix has odd size and vanishes.

### Projected comparison

The bounded degree of \(S^{-1}\) places the columns of \((S^*)^{-1}W_0\) in the span of a fixed number of coefficient columns per basis vector of \(W_0\).
Including their conjugates in \(V\) enforces the second inclusion without losing the first.
For a constant basis matrix \(F\) of the enlarged \(V\), the rows \(F^{\mathsf T}S\) have exterior degree \(O(\dim V)=o(n)\).
Adding the omitted axes in both spaces therefore preserves the comparison hypotheses.

On the ordinary coordinates \(S\) maps \((S^*\bar V)^\perp\) bijectively onto \(\bar V^\perp\).
Thus the singular values of the true compression and of \(D=P\mathcal B S^{-1}P^{\mathsf T}\) compare in the two directions with the stated multiplier norms.
The skew part of \(D\) has equal singular values at the odd index \(p=r-1\) and its successor, including a possible zero pair.
The perturbation in each comparison costs at most half the norm of the symmetric sum in the multiplier hypothesis.
The enlarged spaces retain the vanishing normalized positive logarithm at \(r\), so the inequality gives convergence at \(p\) in area.
The difference \((J_p-J_{p-1})/n\) has centered exponential bounds by Hölder, with \(J_0=0\).
The fixed exponent criterion yields all finite local powers and subtraction keeps the same prescribed minor term.

In the signed case congruence gives the full left multiplier \(U^2\otimes S_0\).
It and its inverse satisfy the degree and size conditions, and the ordinary restriction of the inverse of the multiplied full matrix is exactly \(\mathcal B S^{-1}\).
This justifies the skew assertion independently of how the auxiliary principal block was changed.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Deletion statement](../../claims/Yin_C_F0567_v1.md#statement) | All hypotheses, parity, exterior scale, exceptional sets and responses. |
| [Finding](#finding) | [Skew statement](../../claims/Yin_C_F0567_v1.md#skew) | Even least rank, true inverse, pathwise multiplier, norms and signed specialization. |
| [Finding](#finding) | [Full argument](../../claims/Yin_C_F0567_v1.md#argument) | Whole proof of both assertions, including the cube, list and all sections below. |
| [Finding](#finding) | [Minor table](../../claims/Yin_C_F0567_v1.md#table) | Border signs, rank, fresh axes and derivative interpolation. |
| [Finding](#finding) | [Symmetric calculation](../../claims/Yin_C_F0567_v1.md#symmetric) | Alternation, multiplicities and full volume. |
| [Finding](#finding) | [Alternating calculation](../../claims/Yin_C_F0567_v1.md#alternating) | Isotropic directions, squared determinant and volume. |
| [Finding](#finding) | [Deletion conclusion](../../claims/Yin_C_F0567_v1.md#finish) | Formal independence, simultaneous polynomial test, probability, area and responses. |
| [Finding](#finding) | [Projection conclusion](../../claims/Yin_C_F0567_v1.md#pairing) | Both inclusions, pairing, logarithm removal and the full signed case. |
| [Finding](#finding) | [Planar objective](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg condition, truncated diagonals and coupling. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Exposure data, ordinary ranges and transpose convention. |
| [Finding](#finding) | [Correction class](../../claims/Yin_C_F0563_v1.md#statement) | Frozen correction and regular evaluations. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0563_v1.md#argument) | Conditional event, grouping and common sites at zero preliminary deletion. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0563_v1.md#border) | Formula (5) with the whole central block. |
| [Finding](#finding) | [Frame substitution](../../claims/Yin_C_F0563_v1.md#frames) | One list and inverse change of variables. |
| [Finding](#finding) | [Minor expansion](../../claims/Yin_C_F0563_v1.md#elimination) | Homogeneity and the maximal minor argument. |
| [Finding](#finding) | [Exceptional sets](../../claims/Yin_C_F0563_v1.md#area) | Summability and Fubini with the single-frame test. |
| [Finding](#finding) | [Response statement](../../claims/Yin_C_F0563_v2.md#statement) | Scale and the two response estimates. |
| [Finding](#finding) | [Designation](../../claims/Yin_C_F0563_v2.md#argument) | Leading singular minors and maximizing the exterior scale. |
| [Finding](#finding) | [Response proof](../../claims/Yin_C_F0563_v2.md#response) | Cramer and Schur minor bounds. |
| [Finding](#finding) | [Single frame](../../claims/Yin_C_F0539_v1.md#statement) | Simultaneous fixed widths, homogeneous degrees and sparse sources. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0539_v1.md#area) | Frame and polynomial tests over sheets. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | One active color, increment bounds and ordered cuts. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_F0442_v1.md#statement) | Common center with disjoint nonempty changes. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Grouped corner selection. |
| [Finding](#finding) | [Force](../../claims/Yin_C_F0523_v1.md#statement) | Available sources and stretch in either orientation. |
| [Finding](#finding) | [Youla, equations (2)–(3)](../literature/You61/Yin_U001.md#skew-congruence) | Complex skew congruence, kernel parity and paired positive singular values. |
| [Finding](#finding) | [Projected hypotheses](../../claims/Yin_C_F0511_v1.md#statement) | Multiplier hypotheses (1), conclusion (2) and exact signs (4). |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_F0511_v1.md#pairing) | Restricted bijection and two singular value comparisons. |
| [Finding](#finding) | [Signed form](../../claims/Yin_C_F0511_v1.md#forms) | Full multiplier and true ordinary inverse corner. |
| [Finding](#finding) | [Shortened comparison](../../claims/Yin_C_F0542_v1.md#statement) | Both inclusions and minor normalization at cutoff \(r-1\). |
| [Finding](#finding) | [Enlargements](../../claims/Yin_C_F0542_v1.md#area) | Normalized positive log at index \(r\) on the true projection. |
| [Finding](#finding) | [Coefficient spaces](../../claims/Yin_C_F0544_v1.md#transfer) | Conjugate monomial expansion enforcing the second inclusion. |
| [Finding](#finding) | [Exterior bounds](../../claims/Yin_C_F0508_v1.md#statement) | Adjoint rows, scalar replacement and centered bounds for both logarithm sums. |
| [Finding](#finding) | [Norm upgrade](../../claims/Yin_C_F0506_v1.md#limit) | Hölder and passage from area to finite local powers. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition (1) only. |
| [Finding](#finding) | [Algebraic tuple](../../claims/Yin_C_F0493_v1.md#statement) | Field and regularity convention for the ordinary tuple. |
| [Finding](#finding) | [Comparison notation](../../claims/Yin_C_F0509_v1.md#statement) | Trace normalization, projected spaces and singular logarithms. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0540_v1.md#ordinary) | Scalar change and ordinary Schur complement convention. |

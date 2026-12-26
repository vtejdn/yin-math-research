---
author: Yin
---

# Fitting the phases in a scalar row comparison before testing independent entries

<a id="statement"></a>
## A diagonal selected from the full sample

Let \(X\) be a zero-diagonal Hermitian triangular array with [centered independent strict uppers of second absolute moment \(1/n\) and (L-off)](../tasks/Yin_T_F0013_v2.md#input-model).
Assume
\[
                        n^{-1}\mathbb E\|X+X^{\mathsf T}\|_{\rm HS}^2
                                                           \to 0 .      \tag{1}
\]
A deterministic diagonal unitary \(Z_n\) depending only on the entry laws can be chosen as follows.
Let \(C\) be any complex matrix independent of \(X\) at this size, \(\|C\|\le K\) for any fixed \(K\).
Put
\[
                     U=X+C,\qquad V=-U^{\mathsf T}.
\]
Write \(\nu_t\) for the number of singular values strictly above \(t\), and take any deterministic \(M_n\ge1\) with \(\log M_n=o(n)\).
For fixed \(a>0,\ 0<\delta<1/10\), there is a constant \(\beta>0\) and at most a fixed number of deterministic sets \(I\) of sites, each of size at most \(\delta n\), depending on the tolerances but independent of \(K\), such that the following holds except with exponentially small probability on the event \(\|X\|\le n^2\).
This means the probability of failure together with this norm event is at most \(e^{-c n}\) for some \(c>0\) for all large sizes.
The event itself holds eventually almost surely in any coupling by the expected squared Hilbert–Schmidt norm and Markov.

Suppose \(P=\operatorname{diag}(p_i)\) satisfies \(\|P\|,\|P^{-1}\|\le M_n\) and \(0\le t\le e^{-a n}\), and assume
\[
                 \nu_t\binom{U_{I,:}}{(VP)_{I,:}}
                                    \le |I|+\beta n
                                     \qquad\text{for all listed }I.    \tag{2}
\]
Then there is a scalar \(z\) with \(1/(2M_n)\le|z|\le 2M_n\) such that
\[
    \#\{i:|p_i-z(Z_n)_{ii}|>L_n t\}\le\delta n,\qquad
                  \nu_{L_n t}(V Z_n-Z_n U)\le\delta n ,                \tag{3}
\]
where \(L_n\ge1\) is deterministic with \(\log L_n=o(n)\).
This is simultaneous over all \(P,t\), which may use the full sample.
The test matrices and \(\beta\) can be chosen without knowing \(M_n\).
The conclusion also holds along deterministic subsequences with (1).
For measurable pointwise choices of the independent \(C\) on a bounded patch with a fixed number of sheets and the same bounds, the implication is valid almost surely off area tending to zero, for every coupling across sizes.

For \(D_n\) diagonal unitary with \(D_n^2=Z_n\), the second matrix in (3) is unitarily equivalent on the two sides, up to sign, to
\[
                      D_n U D_n^{-1}+(D_n U D_n^{-1})^{\mathsf T}.
\]
Thus (2) forces a small numerical transpose defect in a gauge fixed before seeing \(C\), \(P\) or the spectral level.
The result concerns the [unmodified planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Direction data and the choice of cells

Use the [weighted direction medians](Yin_C_F0414_v1.md#directions) with one color, conjugating the directions in that convention.
Explicitly for an upper entry use the direction \(\omega\) of its independent difference, weighted by the squared length on the cutoff interval \([1/n,2\eta_n]\) there and normalized.
Take \(a_{il}\) to be the nearest unit number to the coordinate medians of \(-\bar\omega^2\), with fixed choices in ties and \(a_{li}=\bar a_{il}\).
Put one on excluded pairs and the diagonal.
There are \(o(n^2)\) excluded pairs.
The cutoff mass before normalization is \((2+o(1))/n\) on the good pairs and \(a_{il}=1+o(1)\) uniformly outside \(o(n^2)\) pairs by (1).

Define \(Z_n\) by the [threshold-independent gauge construction](Yin_C_F0412_v2.md#gauge) with these \(a_{il}\).
Minimize the \(0.99\) quantile of \(|\alpha_i-a_{il}\alpha_l|\) over unit numbers \(\alpha_i\), using order \(\lceil0.99n^2\rceil\).
Use as \((Z_n)_{ii}\) the unit projection of the two coordinate medians of \(a_{il}\alpha_l\) over \(l\), with choices fixed in advance.
The construction is deterministic, and the proof below needs no asymptotic choice of this quantile.

An error bound \(O_*(t)\) in norm below means \(t\) times a deterministic factor bounded by a fixed polynomial in \(n,M_n,1+K\) with constants depending on fixed tolerances.
It is zero at \(t=0\).
Use the same notation for absolute scalar bounds.
We say a matrix has rank cost \(b\) at this error if it differs from a matrix of rank at most \(b\) by such a norm error.
Costs add under sums.
Restriction and multiplication by matrices with the stated polynomial bounds preserve the form of the error.
We display the ranks separately to avoid any dependence of the choice of small fractions on matrix norm bounds.

Take a small fraction \(\epsilon>0\), sufficiently small in terms of \(\delta\), to be specified at the end.
Partition the sites into \(m\) nearly equal main cells \(I\).
Use a disjoint training set \(J_I\) of \(\lfloor\epsilon n\rfloor\) columns for each cell, disjoint from that cell, allowing reuse between cells.
Choose \(m\) sufficiently large that \(2/m<\min(\epsilon/100,\delta/10)\).
We may increase it further for the rectangular estimates below.
Use a small \(\rho>0\) with
\[
                            10^6 m\rho<\epsilon,\qquad
                              1000\rho<\epsilon^2 .
\]
For each \(I\) choose a separate set \(S\) of \(\lfloor\zeta n\rfloor\) rows disjoint from \(I,J_I\).
Here \(0<\zeta<\rho\) is sufficiently small to use the [diagonal uniqueness theorem](Yin_C_F0553_v1.md#statement) on \(S,S^c\) with exception fraction \(\rho\).
Use all \(I\)'s and their sets \(S\) as the list in (2), and take \(0<\beta<\zeta/100\).
All integer rounding losses below can be absorbed at large sizes by the strict margins.

We recall two rectangular tests in use.

* For \(U_{S,S^c}\) and \(U_{I,J_I}\) there are at most \(\beta n\) row singular values below a sufficiently small fixed \(c_0>0\), except with exponentially small probability.
* For any prescribed subset of the rows of \(I\) and validation columns
  \[
                          H= [n]\setminus(I\cup S\cup J_I),
  \]
  the independent difference rectangle on those rows and \(H\) has at most \(\rho n/10\) row singular values below a sufficiently small fixed \(c_1>0\) with the same probability convention.
  Here the row subset may be selected before exposing the validation entries.

Indeed the [translated rectangle proof](Yin_C_F0553_v1.md#argument) uses only that the column fraction is fixed and sufficiently larger than the row fraction.
For the first test use the corresponding column fractions at least \(\epsilon/2\) and \(1/2\), and replace the discarded count \(k/16\) by \(\beta n\) when the row count is \(k\).
The same trace argument on a bad subspace then uses a fixed smaller positive coordinate fraction, and the copied-column estimate is still exponential by \(2k/n\) below half the column fraction.
For the second test, if the number of rows is below the allowed loss there is nothing to show.
Otherwise use the same proof at discarded count \(\rho n/10\) and condition on the second copy.
The first lower bound of (2) there needs no norm bound on the translation, which was used only for the upper count and the later uniqueness test.
The estimates also follow with an arbitrary fixed exponential rate in these lower counts by first increasing the number of copies and then reducing the fixed singular tolerance.

<a id="independent"></a>
## Fitting a diagonal without using the validation edges

Fix one cell \(I\) and its \(S\).
Condition first on \(C\).
All statements about the data off this conditioning use the original independent unordered pairs.
We will use the uniqueness theorem for \(V_{S,S^c}\), which is a translated negative conjugate rectangle.
A common sign does not change any conclusion of that theorem.

We give a rank calculation for use twice.
Let \(A\) have \(k\) rows and \(R\) be a right inverse from a training submatrix truncated below \(c_0\), embedded in the full column set, so that \(AR=I-Q,\ RQ=0\) for an orthogonal projection \(Q\) of rank at most \(\beta n\).
Suppose the vertical stack of \(A,Y\) has rank cost \(k+b\) at error \(O_*(t)\).
All matrix norms in this calculation are polynomially bounded as above.
Multiply the stack on the right by \([R,\ I-RA]\), then subtract \(YR\) times the first row block from the second.
The result is
\[
                 \begin{pmatrix}I-Q&QA\\0&Y-YRA\end{pmatrix}.
\]
Thus \(Y-YRA\) has rank cost at most \(b+2\beta n\) at the same error convention, by removing the upper right block and counting the \(k-\operatorname{rank}Q\) singular values one.
The errors can be taken below \(1/2\) by the exponential restriction on \(t\).

From just the two rectangles on \(S,S^c\), choose a diagonal \(P^0\) on \(S^c\), with entries and their reciprocals bounded by \(M_n\), minimizing
\[
           s_{|S|+\lfloor\beta n\rfloor+1}^\downarrow
                             \binom{U_{S,S^c}}{V_{S,S^c}P^0}.
\]
This choice uses no threshold.
For example choose the lexicographically first minimizing real and imaginary coordinates on the compact domain.
It is Borel by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field).
If (2) holds then the minimum is at most \(t\).
Apply the preceding calculation to \(A=U_{S,S^c}\) and each of \(V_{S,S^c}P^0,V_{S,S^c}P_{S^c}\), where \(P_{S^c}\) denotes the diagonal restriction.
Together the two lower blocks have rank cost at most \(|S|+6\beta n\) since their fitted parts use the same row space.
Multiply the stacked lower blocks on the right by \((P^0)^{-1}\).
As \(6\beta n<|S|/2\), the uniqueness theorem gives a scalar \(z_I\) with
\[
                    |p_l-z_I p^0_l|=O_*(t)
                          \quad(l\notin S\text{ off }\rho n\text{ sites}).        \tag{4}
\]
On a retained site the ratio bounds give \((2M_n^2)^{-1}\le |z_I|\le 2M_n^2\) for large \(n\).
The norm restriction on \(X\) is used only to bound the matrix products in deterministic deductions, never to condition the tested rectangles.

Use \(U_0=U_{I,S^c},\ V_0=V_{I,S^c}\).
By (2) and (4), the stack of \(U_0,V_0P^0\) has rank cost at most \(|I|+\beta n+\rho n\), absorbing the exceptional columns and dividing the lower row block by \(z_I\).
Use the same rank calculation with the right inverse \(R\) from \(U_{I,J_I}\).
We obtain
\[
              V_0P^0-LU_0\quad\text{of rank cost at most }2\rho n
                    \text{ at }O_*(t),\qquad L=V_0P^0 R.                \tag{5}
\]
Crucially \(P^0\) and \(L\) are specified without the entries on \(I,H\).
The minimizer used the entries meeting \(S\), and \(R\) uses only the training columns, on which the entire product defining \(L\) is supported.
Use the truncated choices even on samples where (2) fails.

<a id="cuts"></a>
## Removing mixing among the fitted rows

Set \(r=\lceil 2\rho n\rceil\).
In the training data maximize the \(j\)-th decreasing singular value of \(L_{I_1,I_2}\) over disjoint subsets of \(I\), where \(j=\lceil 10\rho n\rceil\).
Let \(u\) be the maximum, with a fixed maximizing choice.
We claim that except with exponentially small failure, on \(u>0\),
\[
                  s_{r+1}^\downarrow((V_0P^0-LU_0)_{:,H})
                                                   \ge c_1 u/4 .       \tag{6}
\]
Indeed resample just the rows \(I_2\) in the validation rectangle \(I,H\).
Condition on the training data and use the square of the probability of failure as a lower bound for two failures with shared remaining validation entries, by Jensen.
The difference of the two residuals on \(I_1,H\) is, up to sign,
\[
                     L_{I_1,I_2}(X_{I_2,H}-X'_{I_2,H}) .
\]
The term from \(V_0 P^0\) on these rows is unchanged since \(H\) is disjoint from \(I\).
The second rectangle test gives at least \(j-\rho n/10\) singular values of this product at least \(c_1 u\), except with exponentially small probability, by restricting the adjoint to the leading directions and imposing orthogonality to the lost intermediate ones.
Two failures would give an approximation of rank at most \(2r\) with norm error below \(c_1u/2\).
This contradiction proves (6).
In particular on all successes of (2) we have \(u=O_*(t)\), including when \(u=0\).

Apply the [disjoint pivot argument](Yin_C_F0414_v2.md#pivot) to \(L\).
For \(u>0\) maximize the absolute determinant times \(((|I|+1)u)^{-k'}\) over square submatrices of order \(k'\) with disjoint row and column sets, including the empty determinant.
The inverse entry bound by deleting one row and column gives least stretch greater than \(u\) on a nonempty maximizing pivot.
Its size is therefore less than \(j\).
For \(u=0\) use the largest order nonzero pivot with those disjoint sets.
Subtract the rank-\(k'\) cross product through this pivot, with zero convention for the empty choice.
Adjoining an off-diagonal entry away from the pivot sites bounds the remaining entry in modulus by \((|I|+1)u\), including zero in the exact case.
Keeping only the residual diagonal away from the pivot sites costs rank at most \(4k'\) more for the discarded sites and norm at most \(|I|(|I|+1)u\) for the discarded off-diagonal entries.
Set the resulting diagonal entries above \(\|L\|+1\) in modulus to zero.
On the successes under consideration this costs at most another \(5k'\) in rank by singular comparison since the norm error tends to zero.
These choices use only the training data.
Thus there is a training diagonal \(D_I\) with
\[
                    V_0P^0-D_I U_0\quad\text{of rank cost at most }
                            110\rho n\text{ at }O_*(t) .                 \tag{7}
\]
The norm of \(L\) on the norm event is polynomially bounded, and the same is true of \(D_I\).

<a id="validation"></a>
## Validation on the remaining columns

We use the [relative matching comparison](Yin_C_F0414_v2.md#validation) on \(I,H\).
In the training data take \(v\) to be the \(\lceil\epsilon n^2/m\rceil\)-th largest of
\[
                         |(D_I)_i-a_{il}p_l^0|
\]
on the good validation pairs, with zero padding.
For \(v>0\), on at least this many pairs the independent difference in
\[
                     -\bar X_{il}p_l^0-(D_I)_i X_{il}
\]
has modulus greater than \(v/(10n)\) with probability at least \(c'/(n\eta_n^2)\).
Indeed under the weighted direction law at least \(1/4\) of the mass has
\(|(D_I)_i+\bar\omega^2 p_l^0|>v/10\).
Otherwise both coordinate medians of \(-\bar\omega^2\) lie within \(v/(10|p_l^0|)\) in their respective coordinates of \((D_I)_i/p_l^0\).
Projection to the unit circle would then cost at most an additional \((1+\sqrt2)v/(10|p_l^0|)\) by comparison to an actual unit direction in this disk, contradicting the tested distance.
Use the lower length \(1/n\), upper length \(2\eta_n\) and the mass bound for the unweighted probability.
Translations by \(C\) have canceled.

With exponentially small failure a matching of at least \(\lfloor \epsilon n/(8m)\rfloor\) such differences is available in two fresh copies.
Indeed a smaller maximal matching would give an endpoint cover of size at most \(\epsilon n/(4m)\), leaving at least \(\epsilon n^2/(2m)\) tested pairs and costing at most \(2^{2n}\exp(-c'\epsilon n/(2m\eta_n^2))\).
Switch independent fair choices on the matching, keeping the entries elsewhere fixed at independent fair choices between the copies too.
Take two versions sharing everything except the matching bits.
The conditional square argument applies again since the choices are independent of each other given the two copies and off-matching bits, and each realization has its original single law.
Except with exponentially small probability at least \(\epsilon n/(32m)\) bits differ.
The two residuals of (7) on \(I,H\) would then differ in that many separate singular values greater than \(v/(10n)\).
Since \(\epsilon/(32m)>220\rho\), this proves, outside exponentially small failure on \(v>0\),
\[
             s_{\lfloor 110\rho n\rfloor+1}^\downarrow
                    ((V_0P^0-D_IU_0)_{:,H})\ge v/(30n).
\]
In particular (7) implies \(v=O_*(t)\).
There was no union over thresholds or a sample-dependent \(P\) in these validation arguments.

Define \(d_i=z_I(D_I)_i\) for \(i\in I\), using a choice from (4).
Returning to \(P\) in (7) costs at most \(\rho n\) additional columns, plus the omitted \(S\) of size below \(\rho n\) when extending to the full column set.
Thus, putting \(D_*=\operatorname{diag}(d_i)\), the matrix \(VP-D_*U\) has rank cost at most \(112m\rho n\) at \(O_*(t)\), by stacking the fixed number of cells.
Also
\[
                         d_i=a_{il}p_l+O_*(t)                          \tag{8}
\]
off at most \(6\epsilon n^2\) ordered pairs eventually.
Indeed the training columns, cells themselves and omitted sets cost at most \((\epsilon+2/m+\rho)n^2\) together, the exceptions in (4) cost at most \(\rho n^2\), the quantiles cost at most \(\epsilon n^2+O(m)\), and only \(o(n^2)\) pairs were excluded by the law.
All simultaneous estimates follow by the finite union over cells.

<a id="gauge"></a>
## Recovering the deterministic phases

Keep pairs satisfying (8) both ways and \(|a_{il}-1|\le1/100\), dropping self pairs.
The discarded fraction is at most \(13\epsilon\) eventually by (1).
Remove sites missing more than \(4\sqrt\epsilon n\) neighbors.
At most \(4\sqrt\epsilon n\) sites are removed.
Take \(\epsilon\) so small that each retained vertex has at least \(0.99 n\) retained neighbors.
Write \(r_i=d_i/p_i\) on the retained sites.
Each ratio and its reciprocal is \(O_*(1)\) since \(d_i\) differs from a unit times \(p_l\) by an exponentially small error and \(|p_l|\ge 1/M_n\).
By conjugacy \(r_i r_l=1+O_*(t)\) on retained pairs.
Every retained vertex is on a triangle, so \(r_i^2=1+O_*(t)\) there.
The distance from \(r_i\) to one of \(1,-1\) is \(O_*(t)\) by factoring, and all choices agree by connectivity and the product test.
The negative choice is impossible.
Indeed multiplying (8) on a triangle after dividing at each vertex by the next \(p_l\) would make the product of its three \(a_{il}\)'s exponentially close to \(-1\), whereas each is within \(1/100\) of one.
Thus \(d_i=p_i+O_*(t)\) and on retained pairs
\[
                              p_i=a_{il}p_l+O_*(t).                    \tag{9}
\]
In particular the moduli agree to \(O_*(t)\) across retained vertices by the two-step paths, and (9) holds also for their unit phases \(\beta_i=p_i/|p_i|\).
Assign any phases on the discarded vertices.

For sufficiently small \(\epsilon\) the last phase relation holds on at least \(0.995 n^2\) pairs.
Thus the minimizing quantile in the definition of \(Z_n\) is \(O_*(t)\).
The ratios \(\alpha_i/\beta_i\) at the ends differ by \(O_*(t)\) on at least \(0.98n^2\) pairs.
Taking a row of that density gives one unit \(\lambda\) within this error of \(\alpha_l/\beta_l\) on at least \(0.98n\) sites.
For every retained \(i\), on at least \(0.97n\) sites \(l\) we therefore have \(a_{il}\alpha_l=\lambda\beta_i+O_*(t)\).
The two coordinate medians and unit projection give \((Z_n)_{ii}=\lambda\beta_i+O_*(t)\) there.
Take \(z\) equal to the modulus of any one retained \(p_i\) times \(\bar\lambda\).
This gives the first assertion of (3).
Substitution of \(zZ_n\) for \(P,D_*\) in the stacked estimate costs at most \(8\sqrt\epsilon n\) in rank and norm error \(O_*(t)\), retaining all columns and rows on the good sites.
Division by \(z\) preserves the error convention.
Take \(\epsilon\) small enough also that \(112m\rho+8\sqrt\epsilon<\delta\), using the prescribed upper bound on \(m\rho\).
A deterministic common bound for the polynomial factors gives \(L_n\) as required.
All arguments include \(t=0\) by the exact forms of the rank and uniqueness tests.
The area assertion follows by [finite-dimensional Borel tests](../audits/literature/Cos00/readme.md#ordered-real-field), Fubini, integration of the exponential failure bounds and the almost-sure common norm event.

## Current assessment

[Selected decision](#decision-phases-reviewed)

## Assessment history

### Decision phases-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:19 |
| status | open |
| reason | The second set of rows is intended to identify the unknown diagonal without reading the validation block. The quantifiers and scale-preserving rank estimates await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fitted phases](#statement) | All sample-dependent diagonals, thresholds, conditional norm event, gauge and area version. |
| argument | [Data](#argument) | Weighted direction medians, quantile fitting, training sets and both rectangle bounds. |
| support | [Independent specification](#independent) | Training outside validation using the uniqueness estimate, singular value truncation and rank accounting. |
| support | [Cuts](#cuts) | Row resampling, disjoint pivots and a diagonal selected before validation. |
| support | [Validation](#validation) | Matching, thresholds, cell ranks and pair counts. |
| support | [Gauge](#gauge) | Two-way comparison, sign by triangles and deterministic common phases. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Independent entries and truncations. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar sufficiency question. |
| dependency | [Direction law](Yin_C_F0414_v1.md#directions) | Good pairs, normalized difference weights, concentration at one. |
| dependency | [Gauge quantiles](Yin_C_F0412_v2.md#gauge) | Deterministic two-stage construction. |
| dependency | [Uniqueness](Yin_C_F0553_v1.md#statement) | Simultaneous test on the translated negative conjugate rectangle. |
| dependency | [Large restrictions](Yin_C_F0553_v1.md#argument) | Wide singular count and independent differences, with changed fractions. |
| dependency | [Pivot](Yin_C_F0414_v2.md#pivot) | Disjoint maximal minor and rank approximation. |
| dependency | [Matching](Yin_C_F0414_v2.md#validation) | Relative scale by validation switches. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel selection and area tests. |

### Decision phases-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:24 |
| status | proved |
| reason | The independent review verifies that the unknown diagonal can be fitted without the validation rectangle. It checks rank costs, independent switches, the sign selection, the threshold-independent gauge and the simultaneous and area quantifiers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fitted phases](#statement) | All sample-dependent diagonals, thresholds, conditional norm event, gauge and area version. |
| argument | [Data](#argument) | Weighted direction medians, quantile fitting, training sets and both rectangle bounds. |
| support | [Independent specification](#independent) | Training outside validation using the uniqueness estimate, singular value truncation and rank accounting. |
| support | [Cuts](#cuts) | Row resampling, disjoint pivots and a diagonal selected before validation. |
| support | [Validation](#validation) | Matching, thresholds, cell ranks and pair counts. |
| support | [Gauge](#gauge) | Two-way comparison, sign by triangles and deterministic common phases. |
| support | [Model](../tasks/Yin_T_F0013_v2.md#input-model) | Independent entries and truncations. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar sufficiency question. |
| dependency | [Direction law](Yin_C_F0414_v1.md#directions) | Good pairs, normalized difference weights, concentration at one. |
| dependency | [Gauge quantiles](Yin_C_F0412_v2.md#gauge) | Deterministic two-stage construction. |
| dependency | [Uniqueness](Yin_C_F0553_v1.md#statement) | Simultaneous test on the translated negative conjugate rectangle. |
| dependency | [Large restrictions](Yin_C_F0553_v1.md#argument) | Wide singular count and independent differences, with changed fractions. |
| dependency | [Pivot](Yin_C_F0414_v2.md#pivot) | Disjoint maximal minor and rank approximation. |
| dependency | [Matching](Yin_C_F0414_v2.md#validation) | Relative scale by validation switches. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel selection and area tests. |
| review | [Independent review](../audits/reviews/Yin_R_F0557_v1.md#finding) | Independent review of phase fitting on separate rectangles with a diagonal selected from the full sample. |

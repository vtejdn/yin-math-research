---
author: Yin
---

# Hermitian Wigner pencils with a definite constant matrix at an axial substitution

<a id="statement"></a>
## Ordinary determinants and arbitrary original upper laws

Take the [original F0013 model](../tasks/Yin_T_F0013_v1.md#contract), including arbitrary coupling across dimensions and genuine centered real diagonals with finite second moments.
Let \(D,A_1,\ldots,A_g\) be complex Hermitian matrices of size \(q\) and \(L_N=D\otimes I_N+\sum A_j\otimes W_{j,N}\).
Suppose \(M=D+\sum t_iA_i\) is strictly positive or strictly negative for real scalars \(t_i\), with \(t_i=0\) on each purely imaginary strict-upper law.
There is no restriction on the other original upper laws beyond the fixed centered unit second absolute moment.
Then the ordinary log \((qN)^{-1}\log|\det L_N|\) converges in probability through all dimensions, and almost surely along all dyadics, to the finite free log \(\tau_q\log|L_{\rm f}|\).
The full almost-sure limsup equals this value under each coupling.
In particular, at every prescribed nonzero real spectral point of every homogeneous Hermitian pencil \(\sum A_i W_i\), these conclusions hold for every original law.
The point may lie in the free spectrum.

<a id="argument"></a>
<a id="reduction"></a>
## Strict blocks and the actual low spaces

Change the overall sign if necessary so \(M>0\).
Congruence by \(M^{-1/2}\) on the coefficient channels normalizes the combination to the identity.
It changes finite and free normalized logs by the same fixed constant.
The congruence is only an auxiliary matrix operation; the sampled Wigner matrices retain their initial centered laws.
A tight subspace for the combined tuple equals its own image since the identity belongs to the span.
All Hermitian coefficients preserve this subspace and its orthogonal complement.
Split orthogonally into irreducible common reducing blocks, so every nonscalar block strictly expands all nonzero proper subspaces under the combined tuple. The normalized definite combination restricts to the identity on each block.
Blocks with an active upper law of planar covariance or on an oblique line are covered by the [ordinary block theorem](Yin_C_F0385_v12.md#decision-combined-blocks-reviewed), or its cited scalar positive-frame case.
It suffices to treat the remaining blocks, whose strict-upper laws lie on the two standard axes.

Each nonscalar block has both physical low-frame estimates, with uniform positive margins after a small fraction of adaptive input exclusions, by the [combined fixed-drift comparison](Yin_C_F0385_v12.md#low).
For a scalar block with some nonzero noise coefficient the same estimate follows directly.
For a fixed small set \(S\) of inputs and outside \(S\) and a small set of erased outputs, the raw cross rows against a unit vector on \(S\) are independent with a constant complex singular width before the original normalization.
The [true support projection and full-channel rounding](Yin_C_F0385_v10.md#cross) give a constant rectangular floor on all these sparse inputs with exponentially small failure: there are no remaining old columns to eliminate, the cross-row Hilbert--Schmidt energy is handled by the same extra erasures, and the support and vector grid entropies are small since \(|S|/N\) is small.
The same native proof applies at every prefix \(N/2\le m\le N\).
Outside the [simultaneous row norm erasures](Yin_C_F0385_v9.md#argument) the remaining input has norm cost at most \(C\|f_{S^c}\|\).
A unit low vector therefore has a fixed amount of mass off \(S\).
This gives the scalar observation since at least one scalar coefficient is nonzero.
A block with no active noise has an invertible constant determinant.

<a id="positive"></a>
## Detecting positive tests with true signed upper edges

In a standard-axis block let \(\epsilon_i=1\) on the real axis and \(-1\) on the imaginary axis.
Use one genuine upper support phase at both ends of a pure \(j\)-color matched pair.
All matched outputs on one new physical site are Hermitian on the actual finite pencil, including signed top inverses at a gap.
For a Hermitian test \(C\), the matched old limiting physical kernel is, up to a common positive constant,
\[
 F_j(s)+\overline{F_j}(\epsilon s),\qquad
 F_j(x)=\operatorname{Tr}_q(C A_j (D+\textstyle\sum_i A_ix_i)^{-1}A_j).
\]
Here the bar conjugates scalar coefficients.
This is the [signed original-field formula](Yin_C_F0385_v7.md#argument) for \(j=k\): the support phase and its conjugate cancel, and adjunction of the swapped entry gives the same Hermitian trace term.
If the kernels between two distinct prescribed periodic site labels vanish for every active \(j\), their entries are scalar affiliated functions by the same separate label computation, here in the single free semicircular field.
They consequently obey rational scalar identities.
Let \(\mathcal K\) be the real space of such \(C\).

There is no nonzero \(C\ge0\) in \(\mathcal K\).
Evaluate the identities at the base \(t\), where \(M=I\) after congruence and \(\epsilon_i t_i=t_i\) for the active axial inputs.
Along a real increment in variable \(i\), the quadratic term of \(F_j\) is \(\operatorname{Tr}(CA_jA_i^2 A_j)=\|A_i A_j C^{1/2}\|_{\rm HS}^2\).
The conjugated signed term has the same real value because \(\epsilon_i^2=1\).
Thus the quadratic coefficient of the scalar identity forces \(A_iA_jC^{1/2}=0\) for all \(i,j\).
The noise common kernel is zero in every nonconstant block: for nonscalar blocks a noise-kernel line would have combined image of dimension at most one, and for a nonconstant scalar block this is immediate.
Applying this twice gives \(C=0\).
There is therefore a positive definite \(T\in\mathcal K^\perp\).
Indeed if this subspace missed the open convex cone of positive definite matrices, finite-dimensional real separation from the subspace would give a nonzero annihilating functional positive on that cone; its representing Hermitian matrix is positive semidefinite and in \(\mathcal K\).

At the old inverse cutoffs the bounded-height and small-rank comparisons in the [true supported terminal](Yin_C_F0385_v5.md#return) apply on all the actual axes, using the signed limiting covariance only in the bounded comparisons.
For completeness, on the unit sphere of \(\mathcal K^\perp\) some pure source has a fixed positive fractional singular count on the prescribed old cross panel, uniformly by compactness, truncation in measure and a finite net.
Remove the large singular ranges of all the finitely many source kernels first to work at bounded norm, losing less than that fractional margin.
For a basis of \(\mathcal K\) the corresponding true finite kernels have arbitrarily small norm after further erasing arbitrarily small fractional rank, since their limits on that panel vanish.
Taking these rank losses sufficiently small preserves the positive margin, also after the additional \(o(N)\) ordered earlier probes and low-frame equations.
Convex duality on \(\mathcal K^\perp\) now gives bounded-weight sums of genuine signed matched probes whose projection is exactly \(T\); their \(\mathcal K\) component has norm bounded by the fixed weight bound times the chosen small tolerance.
Fix this tolerance so each actual matrix so obtained is \(\ge a I\) for one fixed \(a>0\).
All finite outputs are genuinely Hermitian, even on purely imaginary strict upper inputs with noisy real diagonals.
This construction remains available for each successive late pair with its prescribed earlier exact mixed and linear zeros, as in the [finite sparse probes](Yin_C_F0385_v1.md#terminal).
If different subsequent constraints occur for different terms of an earlier convex representation, use the same fixed finite linear list of all earlier probes when constructing the next representation.
A real matrix space of bounded dimension requires only boundedly many terms by convexity, so the extra lists remain within the original physical support and rank budgets.

<a id="mixed"></a>
## Positive coefficients at the initial signed gap

Take a signed bottom frame \(V\) of dimension \(r\le2H\) at the [largest old gap](Yin_C_F0385_v1.md#terminal) and \(r\) distinct new physical sites, one per desired active column.
Choose the same genuine early test twice at each new site in disjoint exact sparse representations of its entire bottom observation \(Y_j=V^*\mathcal Z(g_j)\), of size \(r\)-by-\(q\).
The uniform low observations let one require \(|\det(Y_1e,\ldots,Y_r e)|\ge N^{-Cr}\) for a fixed unit vector \(e\), as in that proof, taking successive perpendicular directions on the true supports.
Take \(q-1\) matched late pairs on each site, with all earlier and unmatched ordered mixed entries killed as there. Each summed matrix \(T_{j,a}\) is positive definite with \(T_{j,a}\ge a_0 I\) for fixed \(a_0>0\).
After setting the old signed bottom to zero, its \(r\) old rows and columns require all \(2r\) early slots.
Identifying the two copies of each early vector and then polarizing back gives only a fixed nonzero factorial factor per site.
The remaining coefficient has a common sign times a sum of squares. Here is the full mixed-minor calculation.

On site \(j\) use the matrix polynomial \(S_j=\sum_{a=1}^{q-1} u_{j,a}T_{j,a}\) and put \(S=\operatorname{diag}_j S_j\), \(Y=[Y_1,\ldots,Y_r]\).
In \(\det\left(\begin{smallmatrix}0&Y\\Y^*&S\end{smallmatrix}\right)\) extract the monomial containing each \(u_{j,a}\) once.
The two early slots at each site force exactly one column and one row from that site's \(Y_j,Y_j^*\): before identifying the early slots their total degree is two per site, and \(q-1\) same-site late entries leave exactly one domain and one range position available there.
Expand each \(T_{j,a}\) into rank-one positive terms by spectral decomposition.
Multilinearity in the selected slots expresses the coefficient, up to the single sign \((-1)^r\), as a sum of squared determinants. In detail the rank-one columns are supported on their corresponding sites, and the degree-\((qr-r)\) coefficient of the lower block bordered by \(Y,Y^*\) equals the Gram determinant of the square matrix formed by stacking the \(r\) rows of \(Y\) above the conjugate rows of the \(qr-r\) selected rank-one vectors.
This follows by Cauchy--Binet or by taking the top-degree part of the determinant after Schur elimination of the signed regularization of the zero block and then passing to zero.
Thus the coefficient is separately nondecreasing in each \(T_{j,a}\) in the positive-semidefinite order.
In each slot use \(T_{j,a}=a_0 I+(T_{j,a}-a_0I)\) and retain only the positive terms \(a_0I\).
In an orthonormal basis starting with \(e\), choose the \(q-1\) complementary basis vectors on each site.
One retained square is then \(a_0^{(q-1)r}|\det(Y_1e,\ldots,Y_r e)|^2\).
It gives the required inverse-polynomial-per-site lower bound, including \(q=1\) with no late slots.
At a regular site with no bottom, \(q\) positive definite matched matrices have mixed determinant at least \(q!\,a_0^q\) by the same rank-one expansion.
These estimates need no exact finite matched target having a prescribed one-dimensional kernel.

The signed gap restores the omitted bottom eigenvalues at the [original cost](Yin_C_F0385_v1.md#terminal): each term using an additional bottom entry requires one more early--early quadratic, whose bound is polynomial times \(\max(1,s_{r+1}^{-1})\); \(s_r<N^{-AH}s_{r+1}\) and the uniform bounded coefficients and polynomial sparse weights absorb the sum after \(A\) is fixed large.
The fixed-height [paired principal trims and true terminal probabilities](Yin_C_F0385_v9.md#trim) now apply on each irreducible block, since the low estimates hold on all needed native prefixes, and the invertible real substitution rescales with each native coefficient dilation.
Use \(H=\lceil\log^2(N+3)\rceil\); the terminal uses inverse-polynomial-per-site widths as above.
The free logarithm is finite by the uniform small-mass estimate there.
Convergence in probability on all dimensions and almost surely along all dyadics follows, and the full pathwise upper bound gives the limsup.
All finitely many reducing blocks use the same dimensions, and their finite and free logs add with channel weights.

## Current assessment
[Selected decision](#decision-positive-mixed-reviewed)

## Assessment history

### Decision positive-mixed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:31 |
| status | open |
| reason | A repeated second variation at a common definite substitution detects every positive test. Positivity of the mixed bordered determinant controls the actual finite polarizations with arbitrary upper laws. Whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Definite substitution and arbitrary genuine upper laws](#statement) | Every indicated Hermitian pencil, all nonzero real levels of a homogeneous pencil, actual two moments and coupling. |
| argument | [Physical singular spaces](#reduction) | Congruence, reducing blocks, sparse scalar inputs and both genuine low-frame estimates. |
| support | [Positive test directions](#positive) | Signed limiting rational identity, definite second derivative and bounded-weight positive finite targets. |
| support | [Initial and regular positive polarizations](#mixed) | True bottom-frame minor, mixed Gram lower bound, exact constraints and ordinary schedules. |
| dependency | [Exact recursion and terminal inputs](Yin_C_F0385_v12.md#decision-combined-blocks-reviewed) | Strict blocks, true low vectors, free and finite truncation interfaces and nonaxial cases. |
| dependency | [Actual signed polarization](Yin_C_F0385_v7.md#argument) | Standard-axis field and genuine diagonals at bounded cutoffs. |

### Decision positive-mixed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:34 |
| status | proved |
| reason | The independent review verifies definite normalization, the two identical nonnegative second variations, true positive late responses and the mixed bordered Gram coefficient on every singular frame. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Hermitian ordinary determinants](#statement) | All original supports and true two-moment diagonals at the stated definite substitution, including every nonzero real level of homogeneous Hermitian pencils. |
| argument | [True low vectors and scalar sparse inputs](#reduction) | Congruence, common reducing blocks, actual scalar rectangles and native prefix tests. |
| support | [Positive finite targets](#positive) | Real signed covariance identities, two second derivatives and approximate positive definite targets on actual finite arrays. |
| support | [Positive bordered determinant](#mixed) | Initial and regular genuine coefficient bounds, signed gap, all-size probability and whole-dyadic convergence. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0391_v1.md#positive-mixed-whole-proof) | Complete fixed proof and application to arbitrary homogeneous Hermitian coefficient tuples at nonzero real energies. |

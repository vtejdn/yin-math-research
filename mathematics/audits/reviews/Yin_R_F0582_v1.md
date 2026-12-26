---
author: Yin
---

# Exterior heights for adjacent principal orders and a common block in a nonprincipal minor

## Finding

At 2026-12-26T09:24 UTC I independently reviewed the complete [candidate of 2026-12-26T09:16](../../claims/Yin_C_F0579_v1.md#decision-auxiliary-candidate) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed statement and argument, the listed inputs at the uses below and the relevant array and expansion definitions.
I received no proof-development discussion, defense or earlier review findings.

**Verdict.** The argument proves (1) for the principal order selected by parity under the common output hypotheses, the additional positive-sign choice and the nonprincipal triples under the separate ordinary hypotheses.
The subsequent trial and its pointwise height comparisons are valid.
I found no remaining mathematical gap in this scope.

The following qualifications matter for use.

* Both estimates are on **invertible** evaluations of \(L\), as in the cited full exterior estimate.
  The principal statement says this explicitly.
  In the nonprincipal section it is implicit in \(a_1,H_{2r}\) and \(E^{-1}\).
  There is no singular convention for \(0\cdot\infty\) here.
  The nonprincipal assertion removes the sign and joint observation requirements.
* For \(r=1,\ R=2\), the option to vary two complete marked blocks refers to the two-site deletion.
  If \(q>1\) and both coordinates are taken at one site, its second channel is unmarked and only one star changes.
* The pointwise estimates allow an arbitrarily large correction fixed by the prescribed exposure.
  The fixed-field degree statement uses the algebraic bordered realization in the cited result.
  Measurability of a general correction in the evaluation alone gives no degree bound.

### Frames, orders and selection

For the common test, \(M_0=\tau M_0^{\mathsf T}\) modulo \(\mathcal E\) converts the transposed residual into an ordinary one after multiplication by \(\tau\).
Both correction ranges disappear in this quotient.
The test for the enlarged range implies the test for the smaller sum of the two frozen ranges, since distance decreases upon enlargement.
The trace removal uses the smaller range, known before the product is drawn.
It bounds the projection on every required union of source blocks and avoids any use of an adaptive choice of trial sites to define the product.
In the exact sign case, subtracting two successful corners gives signed differences.
The weakened case expressly requires those differences.

For \(h>0\), the gap gives \(\nu_h<e^{-2b^4}\) and \(\nu_h/\nu_{h+1}<e^{-2b^4}\).
The two leading restrictions supply the factor \(e^{-2b^3}\) in the leading exterior coordinate, dominating the entire remainder.
This gives (2) by complementation and handles \(h=r\) directly.
When \(p>0\), subtracting the padded inverse of \(E\) from \(L^{-1}\) leaves a map of rank at most \(h\) by block inversion.
Intersecting the leading \(R\)-space of \(L^{-1}\) with the kernel of this difference gives a space of dimension at least \(p=R-h\) on which the padded inverse has minimum stretch \(\nu_R^{-1}\) or greater.
If \(a_R>e^{b^4}\), pad the frames for the \(p\) smallest singular values of \(E\) and \(E^{\mathsf T}\) by zero.
Both have the required residuals off the first center.
For \(h>0\) the frames can be fixed before testing the second site because \(E\) depends only on the first site in this choice.
For \(h=0\) the determinant on the chosen \(p\) coordinates is homogeneous in each site separately, including \(p=r+1\).
The restricted frames are contractions, so a lower bound on the determinant bounds the least stretch from below.
This proves (3) by projecting the inverse expansions.
In the other regime the complementary projection retains at least half the norm of the force on \(H\cup P\), and its \(P\) part has the prescribed norm.
The resulting \(1/(2n^3)\) suffices.
All comparisons from \(h+1\) through \(R-1\) are available, even for \(R=r+1\), so their product gives (4).

The cuts can be imposed at exponentially small cost before averaging over the frozen data.
All remaining member tests, including the sign and the stratum, are restrictions on success in the untouched product.
The two disjoint rows of packets give a nonempty change at each center on every axis, with stretch at least \(c/n\) in each orientation.
At most \(2+4km'\) sites are used.
Removing these sites costs \(O(n^{d-1})\) target lists.
The box bound applies after giving inadmissible tuples weight zero, and the coincidence loss leaves \(\alpha n^d\) common lists.
Maximizing \(H_R\) after grouping and applying (2) at that base gives (5) without comparing inverse norms at different corners.

### The table and the principal derivatives

In the enlarged determinant for (6), the extra \(P\) slots first remove the copies of \(P\) in \(E\).
The target slots remove the prescribed columns by restriction on the left and rows by insertion on the right.
This verifies the order of the two target maps even when they differ.
Expanding in unrestricted minors of \(R_I\) leaves one observation per unused target row and column.
The degrees are fixed by the column of the table, so its minors remain homogeneous in each variable site block after the linear frame substitution.
At the actual list the selected columns span the nonempty columns.
Replacing the appended column by the actual determinant values preserves the determinant, and each cofactor is bounded by the maximal minor.
This proves (8), including the rank-zero convention.

The residuals of the padded constant columns vanish off \(H\) because \(C(0)J=Ee\) and \(J^{\mathsf T}B(0)=e^{\mathsf T}E\).
In (7) the two signs cancel on each transposed difference, whereas the transposed \(e\) term carries one sign.
The forces on \(H,P\) and the separate leaf sets have disjoint supports.
Projecting off \(\mathcal E\) bounds their joint norm by \(2n^3\|v\|\).
In particular the sum of coefficients on each pair of differences is determined by \(v\), with norm bound \(O(n^4)\).
This implements the equal translations while fixing the old rows even if the combined list is dependent.
Its span has width at most \(2t(m+2)\) and zero residual modulo \(\mathcal E\) off the sources.

The power \(\zeta^{2h}\) forces both copies of the indicated identity block.
The remaining trial corner has determinant of modulus one and the inverse displayed before (9).
Its Schur complement has two positive linear terms and the negative quadratic term in (9).
For the isotropic plane, invertibility of \(B_0-B_0^{\mathsf T}\) excludes eigenvalue one.
The nonzero eigenvalue makes the two orthogonality hyperplanes identical, and the eigenline lies in their common radical after restriction.
The quotient has dimension \(2s-2\), and compactness of the orthonormal frames extends the induction to singular forms.
Thus \(W=J_0W_0\) cancels the quadratic term while retaining (3).
The top coefficient of the remaining linear pencil factors by the block swap in (10).
Its independence of \(R_I\) annihilates every nonempty minor coefficient because different unrestricted minors have disjoint monomials.
The two factors can be tested at different formal row values to bound their individual coefficient norms.
The fixed-degree product bound then applies in the same polynomial ring to both factors and \(\Delta^\circ\).
The two volumes contribute at least \(e^{-2p b^4}a_R^p\), yielding (11).

For odd \(p\) the space of dimension \(r+p\) admits the extra unit vector after the \(3s\) linear constraints.
Only a \(y^2\) term can survive in the quadratic part, so \(z^{2s}y\) requires all \(p\) linear factors.
For \(\tau=1\) the \(P\) force extracts \(u+\tilde u\), so the simultaneous prescription of \(Q_1,T_1^{\mathsf T}\) costs \(O(n^3)\).
The off-diagonal identity blocks and the middle \(2y\) give coefficient of modulus two, including \(s=0\).
The resulting polynomial loss suffices since \(\Lambda\le e^{p^2 b^4}\) in this stratum.

### The nonprincipal derivative and the probability bound

For \(h=0,\ t=R=2r\) each orientation separately supplies the designation of all \(2r\) singular values.
For \(\nu_i\le e^{-b^4}\), the restricted determinant of the paired frame bounds the product of the leading stretches, and the individual upper bounds \(\nu_j^{-1}\) cancel the preceding ones.
Otherwise the force bound \(n^{-4}\) suffices.
The kernel of \((DW)^{\mathsf T}\) has dimension at least \(r\).
The leading \(r\) singular values of \(U\) and the last \(r\) of \(\widetilde U\) therefore give (12) with the full product \(\Lambda\).
Orthonormalizing \(UW\) and \(\widetilde U W'\) preserves zero residual off the two centers in the respective equations.
Discarding fewer than \(\alpha n/2\) common sites for the two determinant tests loses at most \(\alpha n^3/2\) triples.

Fixing the resulting \(i\) leaves only the rows at \(k\) of the first frame and at \(j\) of the second frame variable.
In each list the forces of \(U\) or \(\widetilde U\) and the individual differences have joint minimum stretch \(c/n\), so the inverse substitution costs \(O(n^5)\).
The padded constant columns vanish here and are omitted from the lists.
With \(F\) shifted using \(W'\) and \(Y^{\mathsf T}\) using \(W\), the quadratic term contains \((W')^{\mathsf T}DW=0\).
The degree-\(2r\) coefficient uses only the first \(r\) rows of \(QW\) and \(T^{\mathsf T}W'\) because the complementary columns are \(P_0\).
It is therefore the stated product of the two already tested determinants at \(i\), up to sign.
Both formal variations are available without varying any observation at \(i\).
The extracted lower bound is \(e^{-2b^3-2r(b^4+4b)}\Lambda|\Delta^\circ|_c\).

In all cases the extraction at zero is formal.
At each nonempty fresh corner it can be implemented through one active difference untouched by the old rows.
The extracted polynomial has degree at most \(2t\) in the axes, by counting the first \(t\) rows and columns, and the \(2t+1\) fresh axes exist by the choice of \(m\).
The vanishing alternating difference transfers the lower bound to some nonempty appended determinant with only a polynomial loss.
The site tests apply to the **unextracted** determinants, of degree at most \(2R(l+1)\).
For two sites, testing one coefficient and then the specialized polynomial costs at most the two exceptional fractions and yields the \(e^{-3b^3}\) bound even with different frames.
The finite union over possible choices leaves a common list with \(|\Delta^\circ|_c>0\).
Since \(C_r>\max\{p(p+1),p^2,2r\}\), the lower bounds contradict (8) for large \(n\).
The \(n^{-6}\) bounds with the member tests sum over the finitely many cases and all sizes without independence across sizes.
Measurability and integration of the pointwise failure indicators give vanishing base area over the finitely many sheets.
This requires no summable failure rate for the polynomial tests themselves.

### Subsequent trial and scope of the inputs

For the three-site trial the disjoint sets leave more than \(10^{-3}n^3\) eligible choices after the degree tests.
The tuple choice costs at most \(n^3\).
Averaging fixes the two auxiliary stars at no additional cost, and the collision estimate leaves exterior mass at least \(n^{-(B_0+4)2^m}\).
The ordered comparison uses the inherited cuts at its own required fractions on the remaining product.
Only the common star needs to vary, so \(D_*\) stays fixed across corners.
Each Cramer numerator is a minor of order \(N-R\) and has modulus at most \(H_R\).
The inverse of the Schur complement restricts \(L^{-1}\) with row and column roles interchanged, so its \(j\)-th decreasing singular value is at most \(\nu_j^{-1}\).
This gives the intermediate bounds of the cited argument with loss \(C_r b^4\).
Keeping the remaining \(R-a\) slots on both sides restores the principal deletion of the common \(a\) coordinates.
At a gap the leading-coordinate proof applies with the additional leading frame designation, independently of the positions of the other slots.

I checked the cited project inputs at their stated interfaces and the adaptations above.
I found no missing substantive external premise or unresolved source attribution in this argument.
This review takes the underlying array, mark and polynomial estimates as established project inputs and does not re-audit their full proofs.
Outside the positive-sign improvement, these estimates leave the prescribed principal order \(r\) open when parity selects \(r+1\).
They do not resolve the planar convergence question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0579_v1.md#statement) | Both deletion estimates on invertible evaluations, the two sign hypotheses, site choices and exceptional sets. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0579_v1.md#argument) | Whole argument, including gap selection, padded inverses and (2)–(4). |
| [Finding](#finding) | [Common lists](../../claims/Yin_C_F0579_v1.md#cube) | Exposure, grouping, maximizing base and border quotient. |
| [Finding](#finding) | [Shared forces](../../claims/Yin_C_F0579_v1.md#forces) | Combined span, quotient equations and translation cost. |
| [Finding](#finding) | [Principal extraction](../../claims/Yin_C_F0579_v1.md#derivative) | Table minors, bilinear isotropic subspace, interpolation and probability estimate. |
| [Finding](#finding) | [Odd remainder](../../claims/Yin_C_F0579_v1.md#odd) | Additional positive-sign order at bounded last scale. |
| [Finding](#finding) | [Nonprincipal triples](../../claims/Yin_C_F0579_v1.md#different) | Separate volume and polynomial tests, distinct directions and both row and column orders. |
| [Finding](#finding) | [Trial](../../claims/Yin_C_F0579_v1.md#trial) | New cube, Cramer bounds, intermediate heights and common principal pivot. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Array and coupling scope only. |
| [Finding](#finding) | [Ordinary setting](../../claims/Yin_C_F0502_v1.md#statement) | Ordinary sites, input normalization and correction ranges. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Candidate law, edge bounds, counts and cuts. |
| [Finding](#finding) | [Force test](../../claims/Yin_C_F0523_v1.md#statement) | Two original orientations and supported residuals. |
| [Finding](#finding) | [Available sites](../../claims/Yin_C_F0523_v1.md#proof) | Trace removal, projection and norm bounds. |
| [Finding](#finding) | [Enlarged preparation](../../claims/Yin_C_F0545_v1.md#statement) | Frozen subspace and exposure with zero rank parameter. |
| [Finding](#finding) | [Enlarged test](../../claims/Yin_C_F0545_v1.md#visibility) | Residual modulo the output space. |
| [Finding](#finding) | [Single-frame test](../../claims/Yin_C_F0539_v1.md#statement) | Widths, sources, homogeneous degrees and area scope. |
| [Finding](#finding) | [Full height](../../claims/Yin_C_F0563_v2.md#statement) | Invertible evaluations and exceptional-set conventions. |
| [Finding](#finding) | [Ordinary exposure](../../claims/Yin_C_F0563_v1.md#argument) | Product after fixing the correction. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0563_v1.md#border) | Partial deletion and separate target slots. |
| [Finding](#finding) | [Padded lists](../../claims/Yin_C_F0563_v1.md#frames) | Force identities and inverse substitutions. |
| [Finding](#finding) | [Maximal minor](../../claims/Yin_C_F0563_v1.md#elimination) | Linear expansion and cofactor bounds. |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0563_v1.md#area) | Summability, measurability and passage to sheets. |
| [Finding](#finding) | [Center cube](../../claims/Yin_C_F0572_v1.md#cube) | Packet estimates and mass after fixing stars. |
| [Finding](#finding) | [Paired tests](../../claims/Yin_C_F0572_v1.md#tests) | Successive site tests and singular-value designation. |
| [Finding](#finding) | [Paired elimination](../../claims/Yin_C_F0572_v1.md#elimination) | Sizes, common lists and separate degrees. |
| [Finding](#finding) | [Paired derivative](../../claims/Yin_C_F0572_v1.md#isotropic) | Fresh-axis interpolation and coefficient comparison. |
| [Finding](#finding) | [Later cube](../../claims/Yin_C_F0572_v1.md#primary) | Auxiliary stars and exterior product after deletion. |
| [Finding](#finding) | [Intermediate heights](../../claims/Yin_C_F0572_v1.md#heights) | Singular-value comparison and grouping at a good trial point. |
| [Finding](#finding) | [Gap pivot](../../claims/Yin_C_F0571_v1.md#primary) | Common principal coordinate under the gap and leading tests. |
| [Finding](#finding) | [Bordered degrees](../../claims/Yin_C_F0504_v1.md#heights) | Different index sets for the algebraic Schur realization. |

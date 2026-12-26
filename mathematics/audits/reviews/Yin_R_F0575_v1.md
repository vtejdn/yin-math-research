---
author: Yin
---

# Independent review of even principal deletions and paired changes

## Finding

On 2026-12-26T08:35 UTC a separate agent for Yin independently reviewed the complete [candidate dated 2026-12-26T08:30](../../claims/Yin_C_F0572_v1.md#decision-paired-candidate).
The reviewer took no part in development and received the fixed candidate, its mathematical inputs, the indicated Task scope and the applicable rules without proposer discussion, defenses or prior findings.
I checked the statements, argument and uses of the fixed results below, including the changes to their proofs needed here.

**Verdict.** The argument establishes all four stated conclusions at their specified scopes.
I found no mathematical gap requiring repair.
The deletion estimate applies to a prescribed measurable frozen correction with both range conditions.
The transfer of algebraic projection estimates uses the particular changed principal block, and the disk comparison uses points good for the indicated heights at every corner.
The result gives no control of the remaining projected logarithms sufficient to settle Brown convergence.

### Parity and ordinary estimates

For two choices on one eligible edge to satisfy full alternation, subtraction gives \(C^{\mathsf T}=-(\bar d/d)C\).
Transposition squared forces the scalar to be \(1\) or \(-1\) since \(C\ne0\).
For a coefficient of neither type there is at most one success per edge, with the other colors and candidates fixed.
The cut supplies order \(n^2\) distinct unordered edges, so the resulting bound \(e^{-c n b_n}\) and the cut failure are summable.
For either type the left and right radicals coincide and the restriction to any complement is nondegenerate.
An invertible congruence preserves the dimensions in strict expansion, and splitting off a nondegenerate plane at each step gives even rank for an alternating form.

When the full pencil \(M\) is alternating and invertible, \(qn\) is even.
An odd \(q|T_0|\) forces \(q\) odd, so adding \(p\) makes both block orders even.
The old erasure \(T_0\cup(E\cup\{p\})\) has exactly the required complement and its order statistic is at least the new one on \(E\).
The extra position fits even for \(l=1\) in the first range and for \(l+O(1)\) in the second, including the capped frame with bounded additional sources.
The remaining tests admit the enlarged erasure and arbitrary correction inputs there.
In particular the new site projection discards at most \(4r_n g|T|=o(n)\) sites for sufficiently slow \(r_n\to\infty\).
A force supported on a fixed number of retained sites loses at most half its norm under projection off the correction range, giving the \(n^4\) bound in either orientation.
The choice of \(p\) precedes exposure beyond \(A\), so the remaining edge laws used for the tail estimate are unchanged.

The determinant of the perturbed principal block is monic in the perturbation parameter, also for the empty block.
The full determinant has nonzero constant term on the event in use.
Fubini therefore permits deterministic perturbations avoiding the exceptional roots almost surely.
At an invertible full evaluation continuity controls the inverse corner even if the unperturbed principal block is singular.
At each fixed \(n\), bounded convergence sends the expected failure area on the disk of radius \(n\) to zero with the perturbation.
It can therefore be made small enough for a probability loss of at most \(n^{-3}\) at area threshold \(1/n\), also accommodating the additional fixed point requirement.
The Schur correction is alternating by transposition and has both ranges by Hermitian reflection of the inputs.
For the alternative frame transfer, the old equation on \(O\) acquires only columns through \(T_0\) after inserting the eliminated \(p\)-rows.
The additional site is an allowed source and the extension has Gram matrix at least the identity.
Normalization thus contracts the residual, and the inverse change of variables has norm at most one, costing at most a fixed factor on polynomial coefficients.
Compression and the two approximation errors of norm at most one also preserve the tail bound up to a bounded additive error in positive logarithms.

For the least active rank, adjoining the changed principal block still clears the denominator of each minor by one factor \(\det H\), with degree \(O(n)\).
In the comparison of stars the reflected term vanishes by \(R_i a_i=0\).
The adjugate leaves the witness determinant times \(B\sum_l\Delta_{il}R_la_i\).
Removing \(B\) costs a bounded factor on the enlarged chart, also with \(B^{\mathsf T}\) in the transpose calculation.
The ordered scalar menus, pivot estimates and recovery losses thus stay valid, and \(a_{h+1}\le e^{O(b^2)}\) suffices for the same descent.
Including all enlarged omitted axes retains the old axes and permits inclusion of both the old and transferred level-independent spaces at the stated dimension cost.

### Two stars and common bad lists

For a leaf set of size \(\lfloor n/5\rfloor\) the two cut lower bounds give averages at least \((0.08-o(1))n\) and \((0.06-o(1))b_n\) on any failing set of size at least \(n/1000\).
These exceed \(n/20\) and \(b_n/25\), respectively.
At most \(160b_n\) centers exceed the upper marked degree \(n/40\).
Thus the product of the passing sets exceeds \(10^{-3}n^d\), so designation survives the tuple choice at cost at most \(n^d\).

The rows toward the two leaf sets use disjoint unordered edges and the mutual edge is fixed.
Revealing the degrees, ordered tails and remaining incident marks leaves independent uniform injections with at least \(n/40\) positions per row and the original exterior product, before restricting to success.
The partition requirement has the same positive probability for each injection.
Taking both rows of each part as one coordinate gives box mass at least \(n^{-(B_0+d)2^m}\) after averaging over that exterior.
The collision bound \(dm n^{-k/2}\) is negligible at this scale.
Thus fixing whole stars retains the claimed exterior mass, and each changed center has a separate leaf with stretch at least \(1/(3n\|B^{-1}\|)\).
Distinct grouped strings preserve this disjointness and stretch.

The one-site polynomial test applied first to a coefficient of norm at least \(c|p|_c\), then to the second polynomial after fixing the first site, gives \(ce^{-2b^3}|p|_c\) outside the sum of the two exceptional fractions.
This suffices for (2), including zero degree in one block.
For \(\nu_i\le e^{-b^4}\), projection of the first \(i\) columns of \(U\) onto the first \(i\) output singular directions of \(L^{-1}\) has determinant modulus
\[
  \left|\det(e_{[i]}^{\mathsf T}\widetilde Y_i)\right|\prod_{j\le i}\nu_j^{-1},
\]
where \(e_{[i]}\) denotes the first \(i\) columns of the insertion \(e\) and \(\widetilde Y_i\) the paired right frame of \(L^{\mathsf T}\).
The selected frame determinant uses distinct formal rows and has coefficient norm at least one.
The frame residual is at most \(\nu_i\), so (2) or its one-site version gives modulus above \(e^{-3b^3}\) apart from the chosen exceptional fraction.
The exterior norm bounds the projected determinant by \(\prod_{j\le i}\lambda_j\).
Using \(\lambda_j\le\nu_j^{-1}\) for \(j<i\) now gives \(\lambda_i\ge e^{-3b^3}\nu_i^{-1}\), sufficient for (3).
At larger \(\nu_i\) the right side of (3) is at most \(n^{-4}\), supplied by the force bound on the whole insertion.
These checks require no gap at a tie.

Removing all centers and changed leaves costs \(O(n^{a-1})\) ordered targets.
The second box argument counts invalid choices as zero among \(n^a\) choices, so subtracting \(m2^{-L_0}\) still leaves the asserted fraction \(\alpha\).
Maximizing \(H_R\) on this cube gives (4) without comparing individual singular values across corners.
The force blocks of the list of width \(t(m+1)\) have disjoint supports on at most \(d+2dkm'\) sites, giving minimum stretch \(c n^{-5}\) and an inverse substitution of norm \(O(n^5)\).

### Elimination at unequal orders

Expanding along the coordinate insertions removes exactly the disjoint central and target slots of \(E\), leaving the varying central border and the required complement.
Eliminating \(E\) gives (5) with \(F^{\mathsf T}\) and \(-Q^{\mathsf T}\) by the two skew transpose identities.
The central coefficients are common across targets.
For an unrestricted target minor the unused target rows and columns contribute exactly \(2h-u-v\) observed entries at a site with \(h\) slots.
Right multiplication preserves those degrees, and the appended determinant has total degree at most \(2R(l+1)\).
At the actual rank the chosen columns span all nonempty columns, so replacing the last column by the actual determinants changes no value.
Every cofactor of that last column is bounded there by the maximal minor, giving (6) even if some formal minor columns become dependent.

Within the first \(2i-1\) right singular directions of \(U\), Hermitian orthogonality and bilinear \(D\)-orthogonality to earlier columns impose at most \(2i-2\) complex linear equations.
The new unit column has distance one from the preceding span, and on this whole subspace \(U\) stretches by at least \(\lambda_{2i-1}\).
Multiplying the squared distances after application of \(U\) gives at least
\[
 e^{-Rb^4-4Rb}\prod_{i=1}^{s}A_{2i-1}^2
 \ \ge\ e^{-(R+1)b^4}\Lambda .
\]
This only requires \(t\ge R-1\), also for \(t=1,\ R=2\).

The selected rows use at most \((2t+1)l\) axes, leaving at least \(2t+1\) fresh axes.
At a nonzero fresh corner the translation acts on a single unused raw block, hence costs at most \(C n^{5R}\) after substitution.
Counting the first \(t\) rows and columns gives degree at most \(2t\) in the axes, so the full alternating difference vanishes.
At zero, taking the coefficient before evaluation is essential.
The Schur complement of the upper block is \(R_I-FDF^{\mathsf T}+QF^{\mathsf T}-FQ^{\mathsf T}\).
The quadratic term vanishes along the chosen direction, leaving the coefficient \(\det[QW,P]^2\) up to the fixed upper determinant sign.
All nonempty minor coefficients vanish because the unrestricted minors have disjoint monomial supports.
Testing the surviving factor at the bounded rows \(Y^* Z\) and zero rows realizes the squared volume in (7).
Compactness of the fixed-degree coefficient spheres bounds the product with \(\Delta^\circ\) below by a fixed multiple of the product of norms.
The finitely many possible appended polynomials can all be tested with total loss below \(\alpha/2\).
At a remaining bad list the ratio of lower to upper estimates grows at least as \(c n^{-C}e^{b^4-3b^3}\), contradicting (6).

Only failure together with the member tests must have probability at most \(n^{-6}\).
Cut failures are exponentially small, and a larger joint probability would leave at least \(n^{-8}\) after exposure.
Summability and eventual validity of the tests suffice for any coupling of sizes.
Measurable frozen data, finite choices and the frame tests on rank strata permit Fubini and bounded convergence on the finitely many sheets, giving vanishing exceptional area.

### Subsequent trials and heights

For the new experiment the passing pairs are imposed as a member test at sufficiently small exceptional fraction.
Fixing the two stars freezes the border across exterior members and the deletion is unchanged across corners of each member.
The padded list sees its constant coefficients in its central rows and its positive coefficients through the disjoint complementary forces.
The two bounds give joint stretch \(c'n^{-5}\).
The determinant of \(2r^2\) distinct vectorized blocks is nonzero as a formal polynomial, and the inverse substitution costs only a polynomial factor, absorbed by the second \(b^3\) in the threshold.
With one auxiliary channel only the \(r\) active columns change, including when a second site is frozen.
That site can be chosen from a disjoint set at tuple cost \(n^2\).
After removing both centers, each half of the exterior has size at least \(0.45n-O(1)\), enough for the eligible neighbor bound by the smaller cut.
The ordered packets and preassigned menus apply to the unconditioned exterior product.
An exceptional exponent greater than \(12\cdot2^m+2\) is sufficient even after the fixed finite choices.

Cramer's rule and bordering use minors of orders \(N-R\) and \(N-R+j\), giving the stated upper bounds.
Compression of \(L^{-1}\) to \(S^{-1}\) gives \(u_i\ge\nu_i\).
The determinant bound then gives \(u_i/\nu_i\le e^\gamma\) for each index.
The norm of the \(j\)-th exterior power lies between \(\prod_{i=R-j+1}^R\nu_i\) and \(\binom Rj M_j(S)\).
This proves the lower bound in (8) since \(A_i\nu_i\ge1\), including the empty and full orders.
The loss \(\gamma+\log\binom Rj=o(w)\) gives (9) at the good point.
A maximizing order-\(j\) minor has degree at most \(2j\) on the cube, so its mean square is at least \(M^2/D\).
Splitting at \(M/\sqrt{2D}\) gives the claimed fraction.
The collision probability decays exponentially in the group length while the required box mass has a polynomial lower bound for fixed output dimension.
Successive restrictions preserve earlier comparisons and the common factors \(\det H,\det D_*\), with the original axis count used in the probability estimate.

### Sources and limits

I found no missing substantive source for the new steps.
I used the proved fixed inputs below at their indicated interfaces and checked the relevant proof passages for the extensions.
This review does not certify their full ancestral chains or any external source proofs.
In particular the isotropic selection here follows from the dimension count directly, and the exact reflection and separation assumptions of earlier deletion theorems are unnecessary for the calculations reused here.
The almost-sure planar question remains open at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Principal estimates](../../claims/Yin_C_F0572_v1.md#statement) | All list types, frozen corrections, response bounds and quantifiers. |
| [Finding](#finding) | [Alternating approximation](../../claims/Yin_C_F0572_v1.md#ordinary) | Parity, transfer of array tests, principal approximation and projections. |
| [Finding](#finding) | [Trial cube](../../claims/Yin_C_F0572_v1.md#primary) | Two complete stars, auxiliary channel, padded lists and exterior selection. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_F0572_v1.md#heights) | All orders in (8) and (9) and simultaneous grouping. |
| [Finding](#finding) | [Complete argument](../../claims/Yin_C_F0572_v1.md#argument) | Full proof of the four conclusions through the height comparison. |
| [Finding](#finding) | [Common assignments](../../claims/Yin_C_F0572_v1.md#cube) | One or two centers, exterior mass and disjoint changes. |
| [Finding](#finding) | [Site tests](../../claims/Yin_C_F0572_v1.md#tests) | Bihomogeneous observations and all leading stretches. |
| [Finding](#finding) | [Border table](../../claims/Yin_C_F0572_v1.md#elimination) | Common targets, raw variables, degrees and cofactor estimates. |
| [Finding](#finding) | [Isotropic directions](../../claims/Yin_C_F0572_v1.md#isotropic) | Volume, derivative, interpolation, contradiction and area transfer. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Array and coupling scope only. |
| [Finding](#finding) | [Array definitions](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, off-diagonal and diagonal conditions. |
| [Finding](#finding) | [Coefficient field](../../claims/Yin_C_F0493_v1.md#statement) | Strict tuple convention on the sheets. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition under invertible channel changes. |
| [Finding](#finding) | [Alternating precedent](../../claims/Yin_C_F0567_v1.md#statement) | Previous parity and reflection restrictions. |
| [Finding](#finding) | [Ordinary setting](../../claims/Yin_C_F0502_v1.md#statement) | Two ranges, orientations, point and area tests. |
| [Finding](#finding) | [Common bad sites](../../claims/Yin_C_F0563_v1.md#argument) | Measurable frozen correction and grouping. |
| [Finding](#finding) | [Quantifiers](../../claims/Yin_C_F0563_v2.md#statement) | Pointwise and exceptional-area conventions. |
| [Finding](#finding) | [Central response](../../claims/Yin_C_F0563_v2.md#response) | Cramer and bordered numerator orders. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Single-color law, cut constants, counts and weights. |
| [Finding](#finding) | [Exterior bound](../../claims/Yin_C_F0502_v1.md#ordinary) | Erased set and order statistic in (4). |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Source locations and erased sizes in both ranges. |
| [Finding](#finding) | [Tail bound](../../claims/Yin_C_F0502_v1.md#tail) | Remaining edge law, erasures and cutoff. |
| [Finding](#finding) | [Capped frame](../../claims/Yin_C_F0539_v1.md#whitening) | Extra fixed sources and correction inputs. |
| [Finding](#finding) | [Partial recovery](../../claims/Yin_C_F0495_v1.md#statement) | Uniformity over small omitted sets. |
| [Finding](#finding) | [Force and recovery](../../claims/Yin_C_F0523_v1.md#statement) | Available sources, both orientations and scalar recovery. |
| [Finding](#finding) | [Available sites](../../claims/Yin_C_F0523_v1.md#proof) | Dimension loss and projection off the correction range. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic perturbation and inverse corner comparison. |
| [Finding](#finding) | [Projection bounds](../../claims/Yin_C_F0540_v1.md#ordinary) | Least rank cutoff and precise bounds (2)–(4). |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_F0540_v1.md#columns) | Degree, determinant witnesses and chart bounds. |
| [Finding](#finding) | [Star identity](../../claims/Yin_C_F0540_v1.md#stars) | Reflected term and removal of the active matrix in (8). |
| [Finding](#finding) | [Column recovery](../../claims/Yin_C_F0540_v1.md#recovery) | Scalar menus, residual thresholds and dimensions. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_F0540_v1.md#projection) | Tail input, one-sided transfer and channel changes. |
| [Finding](#finding) | [True inverse](../../claims/Yin_C_F0540_v1.md#statement) | Required inclusions and dimension bounds. |
| [Finding](#finding) | [Successful cube](../../claims/Yin_C_F0442_v1.md#statement) | Original one-row conclusion and probability exponent. |
| [Finding](#finding) | [Ordinary exposure](../../claims/Yin_C_F0542_v1.md#central) | Order of frozen choices and the remaining product. |
| [Finding](#finding) | [Uniform injections](../../claims/Yin_C_F0442_v1.md#proof) | Revealed tails and independent packet partitions. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Product coordinates and averaging over common exterior data. |
| [Finding](#finding) | [Polynomial tests](../../claims/Yin_C_F0539_v1.md#statement) | Widths, degrees, exceptional fractions and simultaneous observations. |
| [Finding](#finding) | [Erasure uniformity](../../claims/Yin_C_F0539_v1.md#cross) | Use of the enlarged set in the polynomial test. |
| [Finding](#finding) | [Border expansion](../../claims/Yin_C_F0563_v1.md#border) | Central and target coordinate slots. |
| [Finding](#finding) | [Observation variables](../../claims/Yin_C_F0563_v1.md#frames) | Inverse cost of raw substitution. |
| [Finding](#finding) | [Alternating border](../../claims/Yin_C_F0567_v1.md#table) | Transpose signs, derivative order and fresh axes. |
| [Finding](#finding) | [Coefficient table](../../claims/Yin_C_F0563_v1.md#elimination) | Unrestricted minors and maximal cofactors. |
| [Finding](#finding) | [Product bound](../../claims/Yin_C_F0567_v1.md#finish) | Coefficient norms at bounded degree. |
| [Finding](#finding) | [Frame measurability](../../claims/Yin_C_F0539_v1.md#area) | Rank strata and quantification over corrections. |
| [Finding](#finding) | [Area transfer](../../claims/Yin_C_F0563_v1.md#area) | Joint failure event and integration. |
| [Finding](#finding) | [Disk experiment](../../claims/Yin_C_F0566_v1.md#primary) | Member tests, central freezing and height grouping only. |
| [Finding](#finding) | [Ordered selection](../../claims/Yin_C_F0523_v1.md#selection) | Original removal limit and event restrictions. |
| [Finding](#finding) | [Halving argument](../../claims/Yin_C_F0523_v1.md#packets) | Conditional cross rows and ordered alternatives after two removals. |
| [Finding](#finding) | [Ordered packets](../../claims/Yin_C_F0497_v1.md#statement) | Disjoint center and leaf sets with the prescribed neighbor count. |
| [Finding](#finding) | [Marked graph](../../claims/Yin_C_F0522_v1.md#statement) | Fixed menus and exceptional probability on the exterior product. |
| [Finding](#finding) | [Grid heights](../../claims/Yin_C_F0524_v1.md#heights) | Complementary minor indexing and good point tolerance. |

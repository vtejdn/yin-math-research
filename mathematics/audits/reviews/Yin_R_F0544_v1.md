---
author: Yin
---

# Independent review of the matrix response tests at two sites

## Finding

At 2026-12-26T03:29 UTC an isolated agent who had no part in developing the proof checked the whole statement and argument of Yin C F0541 v1, dated 2026-12-26T03:26.
The initial inputs were the fixed candidate, the Task scope and the mathematical inputs identified below, without proposer discussion, defenses or prior findings.
I checked the established estimates at their points of use without repeating their proofs.

The kernel alternative, the rational test under its basis hypotheses, the exclusion at \(3\eta n\) common sites and the two forward force tests hold.
The final sentence on the other orientation requires care.
The hypothesis on \(b\) gives the first transposed test.
If the sentence asserts both tests for the transposed changes on that additional hypothesis alone, the second is false, as shown below.
This issue does not enter the proof of the exclusion under its stated tests.

### Kernel and coordinates

Write \(\epsilon=e^{-t+o(n)}\).
Polarization costs a constant by homogeneity, and \(\|HD\|_{\rm HS}\ge s_{\min}(H)u\) provides the required row.
To test the two right inverses one may prescribe \(G(y)=b^*a\) for any unit row \(a\), and separately \(F(y)=zw^*\) for any unit column \(z\).
The supremum of \(\|aD\|\) is at least \(u/\sqrt r\).
The resulting lower bound for \(s_{\min}(D)\) absorbs the error because \(\epsilon/u^2\le e^{-2\delta n+o(n)}\) for fixed \(\delta>0\), regardless of the upper size of \(t\).
Multiplication by \(D^{-1}\) after bounding \(H\) costs at most \(e^{o(n)}/u\), giving the advertised exponent.
Composing the approximate identity \(G=(X\mapsto BXC)F+\text{error}\) with the two right inverses bounds the multiplication map and its inverse, since the error after composition is \(o(1)\).
The bounds for \(C,C^{-1}\) then give both bounds for \(B\).
Transposition exchanges the ordered pairs \((G,F)\) and \((U,V)\) with \((F^{\mathsf T},G^{\mathsf T})\) and \((V^{\mathsf T},U^{\mathsf T})\), respectively.

Each scalar entry at the corners is a sum of \(2r\) products, so its symmetric rank is at most \(4r\).
The mixed coefficients cost at most four times the corner bound, and strict diagonal dominance excludes \(4r+1\) large positive diagonals per entry.
The union of the deletions therefore costs at most \(4r^3\) axes.
This yields (1) on the retained space, where any needed surjectivity must still be checked.

Normalizing by the first value reduces the exact action to conjugation.
Subexponential bounds for the bases and their inverses preserve the exponent when comparing coordinates and structure constants, including the coordinates beyond the basis.
Conversely the resulting \(T\) has multiplicative defect \(e^{-cn+o(n)}\) on the unit ball.
For a unit column \(z\) choose \(|z_b|\ge r^{-1/2}\).
Then \(T(E_{1b})Sz\) differs from \(z_bT(E_{11})v\) by that error, so the chosen \(v\) gives the lower bound for \(S\).
Applying the same multiplication estimate to \(E_{ab}E_{j1}\) establishes the conjugacy in the stated order and with the same exponent.

### Five changes

Both resolvent identities in (6) have the indicated signs and factor order.
The twenty forms impose at most \(20r^2\) linear conditions.
The determinant on \(r^2\) common orthonormal directions has coefficient norm bounded below by evaluation on the map taking those directions to the matrix units and vanishing on their orthogonal complement.
This polynomial is common to the sites, so one exceptional set suffices.
The bounded responses and the resulting inverse basis bound allow passage from agreement on the common directions to (7), with no separate identification of left and right factors.

The column span discarded for each change is common to all sites and has dimension at most \(2r\), even after multiplication on the right by \(C_i^{-1}\).
For an orthonormal triple the sum over \(i\) in the matrix-unit computation gives the Gram matrix \((\operatorname{Tr}(Y_a^*Y_b))_{a,b}=I_3\) for each \(j\).
Testing at \(J_s(E_{ij})\) thus bounds the minimum stretch of the \(3r\) columns from below.
Some unit combination lies in \(\mathcal L_s^\perp\), so the sum of the three squared projected norms is at least \(e^{-o(n)}\).
For the bottom triple this bounds the third smallest singular value from below.

The truncated inverses express the retained components as linear images of one common \(B_iH_i\) up to the stated error.
Adding the two discarded coordinates per change costs ten dimensions.
Allowing a further common left multiplier gives at most \(2r^2+10\) parameters, strictly fewer than \(5r^2\) even at \(r=2\).
The homogeneous substitution count therefore works for a sufficiently large fixed degree.
Only \(M_i^s\) and its approximant must be bounded in evaluating the polynomial difference, which follows from (8) and the inverse bound for \(B_i\).
Setting the formal \(H\) block to zero retains the entire coefficient norm of \(p\).
The second polynomial is common to all sites, so the two exceptional sets together cost fewer than \(2\eta n\) sites.
This argument concerns \(BFC\) and gives no exclusion for \(BF^{\mathsf T}C\).

### The two force lists and transposition

For either forward list, zero padding adds only \(j\) to the allowed residual support.
The force bound gives minimum stretch of the padded columns at least \(n^{-4}\) times that of the list.
The inverse of the right factor in the polar decomposition thus costs \(e^{o(n)}\).
In fixed degree the inverse polynomial substitution has the same type of bound.
Viewing the polynomial on the first \(r\) rows as a polynomial on all \(q\) rows preserves its coefficient norm.
The polynomial estimate applies to the isometry with zero residual off the allowed sources at the evaluation in question.
Its sheet version retains the exceptional area.

For the transposed changes the two lists are the flattened \(b^{\mathsf T}\) and
\[
                  [\,\iota_k\ U_1^{\mathsf T}\ \cdots\ U_5^{\mathsf T}\,].
\]
The same proof works when each list has the stated sparse support and minimum stretch.
The original condition on the \(V_s\) gives no such control of the second list.

For a counterexample to the broader reading, take \(q=r\), \(K=0\), drift \(\mathrm i I_r\) and constant Hermitian noise matrices spanning \(M_r(\mathbb C)\) over \(\mathbb C\).
This tuple sends every nonzero subspace onto the full space in the expansion test.
Use independent real Rademacher variables above the diagonal with the prescribed normalization and zero diagonals.
Fix a regular point outside the finite exclusions and a realization satisfying the cited eventual estimates in both orientations for the required fixed tests, with \(0<\eta<1/10\).
The ordinary matrix and its principal deletion \(D_0\) at an available \(j\) are Hermitian matrices plus \(\mathrm i I\), so their inverse norms are at most one.
At distinct other available sites \(a_p\) take \(c(e_p)=b(e_p)^{\mathsf T}=\iota_{a_p}\) for \(1\le p\le m\).
Both flattened lists are isometries.
Apply the first test in each orientation to the determinant of the first \(r^2\) values.
The preceding force and polynomial bounds give determinant moduli at least a constant times \(n^{-4r^2}e^{-(\log n)^3}\) off the two exceptional sets.
Choose an available \(k\) outside these sets and the specified sites.
The value matrices are bounded, so the basis inverse norms are at most \(e^{O((\log n)^3)}\).

Take \(U_s=0\) and \(V_s=e^{-\sqrt n}\iota_{l_s}\) at five further distinct available sites.
The forward second list has minimum stretch \(e^{-\sqrt n}\).
The inverse perturbations have norm at most \(2e^{-\sqrt n}\) by the Neumann series, preserving the response bounds and surjectivity at \(k\) with subexponential cost.
Yet the second transposed solution list has five zero blocks of columns.
A degree-\(d_r\) power of any one of their entries vanishes at every site.
Thus even with the additional condition on \(b\) this transposed test can fail.
The review establishes no general planar convergence conclusion or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0541_v1.md#statement) | Both alternatives, exponents, uniformity and orientation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0541_v1.md#argument) | Polarization, conditioning, transposition and corner reduction. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0541_v1.md#coordinates) | Both implications under the specified basis and first-value bounds. |
| [Finding](#finding) | [Experiment](../../claims/Yin_C_F0541_v1.md#experiment) | All six members, fixed degrees and common-site threshold. |
| [Finding](#finding) | [Agreement](../../claims/Yin_C_F0541_v1.md#agreement) | Resolvent identities, determinant and agreement of maps. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_F0541_v1.md#dimension) | Projection estimate, bounded differences and polynomial contradiction. |
| [Finding](#finding) | [Sparse forces](../../claims/Yin_C_F0541_v1.md#use) | Both forward tests, first transposed test and the limitation on the second transposed test. |
| [Finding](#finding) | [Task contract](../../tasks/Yin_T_F0012_v4.md#contract) | Scope and distinction from completion. |
| [Finding](#finding) | [Planar problem](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Triangular-array application only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Array assumptions and normalized Rademacher example. |
| [Finding](#finding) | [Remaining indices](../../claims/Yin_C_F0540_v1.md#ordinary) | Context of the first active-rank directions. |
| [Finding](#finding) | [Scalar corners](../../claims/Yin_C_F0473_v1.md#proof) | Rank and diagonal-dominance antecedent. |
| [Finding](#finding) | [Force bound](../../claims/Yin_C_F0523_v1.md#statement) | Available sites, both orientations and estimate (1). |
| [Finding](#finding) | [Polynomial observations](../../claims/Yin_C_F0539_v1.md#statement) | Widths, degrees, exceptional sets, corrections and source restrictions. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Ordinary matrices, allowed corrections and site counts in the example. |
| [Finding](#finding) | [Regular charts](../../claims/Yin_C_F0492_v1.md#statement) | Regular evaluation convention only. |
| [Finding](#finding) | [Coefficient field](../../claims/Yin_C_F0493_v1.md#statement) | Strict tuple over the coefficient field. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition (1) for the example. |

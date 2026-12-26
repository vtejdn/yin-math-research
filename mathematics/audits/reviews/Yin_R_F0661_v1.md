---
author: Yin
---

# Independent review of marked solution columns with noiseless triangular factors

## Finding

At 2026-12-26T19:57 UTC I reviewed the [statement](../../claims/Yin_C_F0657_v1.md#statement) and [whole argument](../../claims/Yin_C_F0657_v1.md#argument) of the version dated 2026-12-26T19:50 UTC.
I was a separate agent acting for Yin and took no part in developing the proof.
For this initial review I received the fixed candidate, the indicated dependency and Task scopes and the governing rules.
I checked those inputs and the linked chart and oscillation facts without development discussions, author defenses or prior review findings.

**Verdict.** The proof establishes (T), including the alternatives (2a)–(2c) and the uniform spread assertion through (8).
I found no remaining mathematical gap or further condition for acceptance of this Claim.
For each admissible pool at a passing test point, at least \(c n^{d_0}\) ordered site tuples work.
Each such tuple is fixed on the disk and has an exceptional set of relative area \(O(w/g_1)\) common to all its ordinary target sites and stacked solutions.
The exceptional set can depend on the tuple.
The conclusion concerns the prescribed solution columns and leaves the general convergence question of Axis B open.

### Stable channel actions

The two sums \(\sum_j L_{j,U_jD}\) and \(\sum_j(N_j\otimes DU_j)U^{-1}\) both equal \(I\otimes D\).
Thus multiplication on both sides by auxiliary matrix units recovers arbitrary individual blocks in \(\mathscr I_\infty\) and in \(\mathscr I_\infty U^{-1}\).
Right multiplication of the latter space by \(N_j\otimes I_b\) lands in \(\mathscr I_\infty\), including for \(j=0\).
Conversely, in \(\mathscr I_\infty\mathscr I=\mathscr I_\infty\) one can expand the right factor in words each containing a noise generator.
After eliminating the drift, the last such generator absorbs all following auxiliary factors on the right, and its left multiplier stays in the stable ideal.
This proves (2) with the indicated order of multiplication and gives the drift inclusion needed for (6).

In (4) the forcing substitution gives multipliers \(U^{-1}(P^{\rm out}\otimes I_b)U L_{j,I_b}\) in the stable ideal.
Every term still awaiting a forcing substitution gains one noise factor per iteration.
The stabilization index is fixed, so the coefficients of (3) have the stated polynomial bound and are common to the copies.
Under (2b) a single application after left multiplication by \(N_*\otimes I_b\) suffices.
Only the target row is used in this application, even when some input sites have unbounded or incorrectly signed diagonals.
The signed identities on the crossing entries remain exact.
Without that shortcut the iteration uses all equations and the stated diagonal growth bound controls its cost.

### Uniformity of the sparse estimate

Every \(R'\in\mathfrak R\) meets every spanning set in (2a), since retaining a spanning set would retain the whole image.
Thus the columnwise hypothesis on \(\mathcal J_h\) supplies at least \((n-1)\min(C_0'\log n/n,\alpha_n)\) before the division by \(\log n\) in (2c).
Conjugating an entry preserves its concentration function.
For the aggregate version, the cap makes \(p'\le1/4\) eventually.
When a closed ball of radius \(e^{-v_n}/2\) carries half the mass or more, the two disjoint submeasures have the required masses and separation.
Otherwise the conditioning event for two independent draws has probability at least \(1/2\), so the average endpoint law is dominated by twice the original law.
Assigning it mass \(2p'\) leaves a nonnegative residual.
The fair alternatives therefore realize the prescribed marginals independently on unordered pairs and colors.

Write \(\tau=e^{-v_n}n^{-K_0}\).
Conditional on the candidate pairs, a signed difference vector on \(d+1\) specified rows has norm at least \(e^{-v_n}/2\).
The restriction of \(d\) independent full Gaussian columns has a uniformly distributed orthogonal complement line in \(\mathbb C^{d+1}\).
The probability that the distance of the vector to the column space is at most \(4\sqrt{d+1}\,\tau\) is at most \(64d(d+1)n^{-2K_0}\) by the displayed Gaussian ratio law in the proof.
The bound is summable after the row, column, color, sign and list counts, and width zero is immediate by separation.
If both candidates are bad with opposite mask bits, subtracting and dividing by the fixed witness coordinate at \((h,j)\) requires this approximation with the same vector \(u\) on every such row, up to the allowed signs.
The same bit for both candidates is impossible since their coordinate difference exceeds \(e^{-v_n}/2>2\sqrt2\,\tau\).
At most \(dg'l\) retained rows therefore permit both fair outcomes to be bad, uniformly even for coefficients chosen from the data.

For fixed support and witnesses each exterior row uses distinct unordered pairs from every other exterior row.
The choice of which fair bit to retain uses the indicators alone.
With other variables frozen, the affine comparisons for both outcomes and mask bits use \(O(m')\) hyperplanes in \(O(l)\) real variables.
Contracting all coefficients together preserves the closed comparisons and sufficiently small contraction preserves every strict violation.
Counting regions after contraction and imposing admissibility on the original patterns gives the stated \(\exp(C_\lambda l+\lambda m')\) bound.
In particular there is no separate factor counting arbitrary masks.
Multiplying by \(2^{dg'l-m'}\), dropping the Gaussian event only after this estimate, and averaging the independent row indicators gives the factor
\[
   \prod_{i\in I'}\big(1-(1-e^\lambda/2)q_i\big).
\]
The diagonal and sign restrictions defining \(I'\) are independent of these edge indicators.
They remove at most \(\eta n\) rows eventually almost surely by truncated negligibility, the independent diagonal tail bound and the assumed sign count.
It suffices to sum the joint failure probabilities on this good diagonal event, even if the probabilities of too many sign failures are themselves nonsummable.

Take \(c>2\) below the liminf in (2c).
The cap bounds the total loss from the diagonal and sign exclusions and \(E'\) by \(C_2'(\eta+\xi)l\log n\).
For \(b'=C_2'l\log n/n\le\delta\), the negative exponent before counting supports has coefficient at least
\[
 (2-e^\lambda)(1-2\delta)(c-C_2'(\eta+\xi))>2+2\epsilon
\]
on \(l\log n\), possible since \(c>2\).
After the support and witness counts the sum over \(l\) is \(O(n^{-1-\epsilon})\).
For \(b'>\delta\), concavity gives \(\sum q_i\ge(1-e^{-2\delta})(c-C_2'(\eta+\xi))n/C_2'\).
This absorbs the entropy and \(O(\xi n)\) terms on decreasing \(\xi\).
The allowed logarithmic powers of the list count preserve summability.
The estimates transfer from the auxiliary draws to each original size marginal, so arbitrary coupling across sizes and restriction to deterministic subsequences are valid.

### From exterior rows to reproducing sites

The rows of the \(D_j\) in each spanning set give all coordinates in the basis of \(N_*\mathcal V\).
The finitely many injective stacks have a common positive lower bound on the regular compact set after the indicated pivot exclusions.
Consequently the colors below \(c'r_l\) at any top-\(l\) site cannot span when \(r_l>0\).
In (6) the site-independent forcing coefficients retain the common mask after applying the row and channel maps.
Testing both bits in (5) now yields \(c'r_l\tau\le C n^4 r_{l'+1}\), since the good exterior row has bounded diagonals and the probability of any off-diagonal entry exceeding \(n^3\) is \(O(n^{-5})\).
This rules out a zero tail with positive \(r_l\).
The index \(l'+1>(1+\epsilon)l\) gives (7) in \(O(\log n)\) steps and the bounded basis changes give (8) for every row, including data-dependent rows.
All input sites have been retained.

At a test point of positive generic rank \(l\), factor the full matrix as \(M=BZ\) with \(B\) injective on \(\mathbb C^l\) and \(ZZ^*=I_l\).
For any unit direction orthogonal to the preceding columns of \(Z\), its row on \(Z\) has norm one and is a row test of (8) by a left inverse of \(B\) and the common scalar \(\Delta\).
After the pool exclusions and the previously used sites, at least \(\xi n/5\) sites remain with a column of residual length at least \(b'=e^{-\ell_n}/\sqrt{n|\mathcal B|}\).
Fixing one witnessing basis element per site and prefix gives distinct site tuples, and padding with unused sites gives at least a constant times \(n^{d_0}\) tuples.
The first \(l\) residuals give a volume at least \((b')^l\), and \(\bigwedge^l B\) scales both exterior norms equally.

For each rank, cleared minors have degree \(O(n)\) since the stack size and field generators are fixed.
The integrated estimate for a normed target applies to the whole minor vector even as its length grows.
The enlarged grid disk lies within distance nine grid radii of any test point in the disk.
Thus the oscillation estimate on fixed charts, bounded overlap and averaging over the \(O(n^{d_0})\) restricted lists give area cost \(O(n^{1-1/400}/w)\) at any fixed positive tolerance on the proportion of deficient lists.
This tends to zero even multiplied by \(1+(\log n)^{22}\).
The basis labels add only a fixed factor, so the tolerance can leave a fixed positive fraction of the tuples satisfying the volume bound for every pool.
All these tests precede the choice of pool.

For each retained tuple \(H\), submean on the disk of twice the grid radius centered at the test point bounds the mean deficit there by \(w\).
Except on relative area \(O(w/g_1)\), the ratio of full to selected exterior norms is therefore at most \(e^{w+g_1/1000}(b')^{-l}\).
The largest selected pivot loses only a fixed factor since \(M_H\) has fixed size.
Every replacement minor belongs to the full list up to sign or vanishes, giving (9) simultaneously for all sites since \(w,\ell_n,\log n=o(g_1)\).
Generic rank zero gives the zero representation.
Inserting (9) in the marked expansion and resolving each \(D_\nu\) by (2) adds \(o(g_1)\) to the log cost, within the margin \(g_1/60-g_1/100\).
Any imposed size indicator restricts these implications without conditioning the probability estimates on that indicator.

**Source scope.** I found no missing substantive source input in the inspected argument.
I checked the cited local constructions and the stated chart and oscillation estimates at the scopes below.
I did not re-audit the underlying general subdisk estimate, the other conclusions of those Claims or any external source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0657_v1.md#statement) | All assumptions, (T), spread, list counts, disk tests and probability quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0657_v1.md#argument) | Whole proof, including the stable ideal identity, forcing substitution and all subsequent sections. |
| [Finding](#finding) | [Weaker hypotheses](../../claims/Yin_C_F0657_v1.md#partial) | Conditions (2a)–(2c), exceptional diagonals, equations on ordinary rows and (3)–(4). |
| [Finding](#finding) | [Sparse estimate](../../claims/Yin_C_F0657_v1.md#sparse) | Uniform masked test, capped probabilities, summability and (5)–(7). |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0657_v1.md#visibility) | All-site estimate (8), selection, area, rank and replacement bounds in (9). |
| [Finding](#finding) | [Representation](../../claims/Yin_C_F0657_v1.md#representation) | Common channel coefficients and final exponent in (T). |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluation context only. |
| [Finding](#finding) | [Arrays](../../claims/Yin_C_F0628_v1.md#statement) | Independence, scaling, truncation, coupling and sheet convention. |
| [Finding](#finding) | [Channel actions](../../claims/Yin_C_F0643_v1.md#actions) | Normalized generators, stable power and specialization. |
| [Finding](#finding) | [Auxiliary blocks](../../claims/Yin_C_F0643_v1.md#prescription) | Matrix units on the two sides and channel block spaces. |
| [Finding](#finding) | [Primary sites](../../claims/Yin_C_F0643_v1.md#sites) | Selection by minors, padding and disk estimates. |
| [Finding](#finding) | [Signed arrays](../../claims/Yin_C_F0645_v1.md#statement) | Deterministic conjugation, exact off-diagonal signs and exceptional diagonals. |
| [Finding](#finding) | [Hyperplane count](../../claims/Yin_C_F0398_v1.md#spread) | Region count and contraction for closed thresholds. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Diagonal omissions and conjugation, without discarding any input site in (6). |
| [Finding](#finding) | [Height deficits](../../claims/Yin_C_F0641_v1.md#disk) | Grid radius, minor vectors, averaging and submean passage. |
| [Finding](#finding) | [Local oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | The cited estimate (4) for arbitrary finite-dimensional normed targets. |
| [Finding](#finding) | [Regular charts](../../claims/Yin_C_F0492_v1.md#statement) | Linked finite-extension degree convention and stated uniform subdisk bound. |

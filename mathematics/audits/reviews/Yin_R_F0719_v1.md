---
author: Yin
---

# Bounded signed entries and simultaneous prescriptions at several levels

## Finding

On 2026-12-27T08:22 a separate agent reviewed the complete [statement](../../claims/Yin_C_F0715_v1.md#statement) and [argument](../../claims/Yin_C_F0715_v1.md#argument) for Yin, as fixed in the [candidate decision](../../claims/Yin_C_F0715_v1.md#decision-bounded-signs-candidate) of 2026-12-27T08:15.
I took no part in development and received the fixed candidate, the specified dependencies and Task scope, the review instructions and the applicable rules.
I formed the finding without development discussions, defenses or prior review conclusions.
I checked the cited arguments at the interfaces used below, treating their unchanged underlying results as inputs.

**Verdict.** The proof establishes the simultaneous prescription for each fixed support bound with all ordinary leaves allowed and the stated almost sure conclusion for bounded signed entries.
I found no outstanding mathematical gap at this scope.
In particular the two-point example retains the sign condition after the common site change.
The result concerns the specified realization with Moore–Penrose evaluation at every size and free injectivity of the denominator.
It leaves the general [Axis B question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) open.

### The two scalar estimates

For almost every tuple of translated levels, distinct levels have no equivalent nonconstant factors, including signed partners.
Indeed, fixing one factor makes equivalence a rank test on the other level, and an identically successful test would give a constant representative.
The simultaneous algebra projects onto each single-level algebra.
A lifted selector for one such class vanishes on the other levels by triangular nilpotence and idempotence.
Its image generates the required ideal on its own level since the two selectors agree modulo the strictly triangular ideal.
This gives independent target actions even with common sources and arbitrary multiplicities.

For (2) I checked the trace argument on the full joint identity drive, inserting zero cross blocks.
Membership of the selected ideal in every noise power puts these actions in the surviving trace test.
The scalar test uses the stretch of the common sparse sources and their separation from the enlarged omitted range.
It precedes both the width estimate for a right inverse and the matching condition on a marked coefficient.
Thus increasing the number of levels does not require more primary axes.
The drift maps the target into the noise image span by the ideal calculation.
Maximizing over the finitely many noise restrictions of a row therefore gives (2), allowing the stated loss in its exponent.

In the transposed ordinary equations the sign multiplies the noise coefficient.
The zero diagonals for negative signs on ordinary sites give precisely this convention, and the conjugated crossing columns differ only by signs.
The physical border contributes the columns of \(U\) in one direction and of \(\bar V\) in the other.
They are independent circular lists on the deterministic full prefixes, shared over levels and used once in the enlargement.
The omitted initial sites permit their realization as off-diagonal columns of extra independent Gaussian colors with zero retained coefficients.
This leaves the combined noise kernel and the two-type dimension inequalities unchanged.

For (4), the \(D\) copies with weights \(\lambda_j\) fix the trace row before the data are chosen.
After moving \(P\) into the omissions, the first finite noise row space recovers the quotient by \(K_0\) at regular evaluations.
The vector estimate works on the entire indicated \(J\).
In the omitted-column argument the cap uses a subset of \(J\) of fixed positive fraction and the rank budget uses \(|J|/n\) in the full interval \([\rho,1-\rho]\), counting omissions as type zero.
Thus the proof of that estimate allows this larger \(J\) even though a smaller observation set sufficed in its original application.
The projected drift loses precisely the unobserved kernel term.
With residual zero and observation norm \(O(\sqrt n\,v)\), homogeneity bounds the first quotient by \(O(v)\) except on \(\delta n/8\) sites.
On the remaining observed sites \(b_0\) detects \(K_0\) by minimality, hence the whole reduced vector is \(O(v)\).
The complement has size at most \((\delta/3+\delta/8)n+1\).

For (5), fixing this complement in advance gives independent rows, unit second moment after scaling and a uniform fourth moment for every unit column argument.
The fourth moment gives a fixed positive success probability per row.
The exponential lower tail absorbs a fixed mesh in \(g_0|F|+o(n)\) complex dimensions and the cost of all \(F\) for small \(\delta\).
The norm bound used for the mesh follows from the bounded real entries and Gaussian tails, with the two reflected terms grouped before testing a bilinear form.
Consequently (5) applies also to the selected complement.
Its columns control both the exceptional noise coefficients \(L_jy_l\) and all correction coefficients on \(T\cup P\) and the Gaussian lists, in total norm \(O(\sqrt n\,v)\).
The bounded ordinary diagonals multiply those same noise coefficients.
The equations recover \(L_0 y\) with the same bound, and joint injectivity follows from the invertible substitution.
This proves the relative norm estimate even for rows vanishing on the target.
Only (2) requires the actual prescribed drives.

### Normalization and independent copies

Removing the bounded source support from (2) leaves a positive fraction.
Annihilators therefore give \(\mathscr U\subset B\), and the quadratic bound on \(M\) controls the whitening map on \(\mathscr U\) by duality.
For (6) one noise letter carries at least \(1/g_0\) of the row energy, so (4) supplies the count even if \(M\) is poorly conditioned on the rest of \(B\).
Whitening gives total squared norm \(nr\).
Discarding large sites and then the centers and their leaves preserves a fixed positive count in every direction.
A fixed net suffices after this truncation.
Sampling without replacement has variance \(O(n)\) for each count, so a subset of the required fixed fraction exists, with covariance bounded below.
The final rescaling in (7) costs a fixed factor.
A zero target needs no inverse estimate.

For fixed site sets the fresh rectangle uses each unordered entry once.
Reversal only changes the sign of a real raw variable in the negative case.
Every assigned edge is old and the Gaussian lists are independent of the rectangle.
No conditioning on success of the original tests is needed.
The real covariance in (8) is common to the rows by the variance normalization.
Recombining the real eigenvectors as complex columns gives complex covariance \(I_r\).
The discarded part has trace at most \(2r n^{-1/4}\), so the retained map has a bounded complex right inverse even at deficient real rank.
Division by the retained standard deviations costs at most \(n^{1/8}\), giving the bound \(O(n^{-3/8})\) on each coefficient of the standardized sums.

The small-frequency estimate follows by symmetrizing each bounded variance-one variable and multiplying the resulting characteristic function bounds using \(\sum a_{lj}a_{lj}^{\mathsf T}=I_R\).
At frequency \(d_n G\) for a standard Gaussian \(G\), the complement of the controlled ball costs \(O(\exp(-c n^{3/4}/d_n^2))\).
The Gaussian majorant therefore gives (10) for nonidentical laws.
With \(d_n^R\) independent copies, expected occupancy of an enlarged cube is bounded.
The binomial tail at \(\lceil(\log n)^2\rceil\) absorbs the polynomial grid.
Together with the tails in (9) this gives row failure at most \(\exp(-c(\log n)^2)\).
Across \(\delta_1 n\) rows this dominates every fixed \(\exp(Cn\log n)\) net cost.
The mesh \(n^{-3}\) displaces all sums by \(O(n^{-5/2})\) deterministically, within the cube and tail margins.
This uniformity covers witness-dependent lists.

### Rank and probability

The greedy choice of \(S\) works because each induced graph has average degree at most \(2k_0\).
The adjoint failure test uses the kernel of all conditions, including the actual leaf rows.
Normalizing by one target basis vector and subtracting \(v_i\Psi_i\) makes (3) exact without moving any leaf or multiplying the residual by the unbounded multipliers.
Its image in the old equations lies in \(\mathscr U\) and after whitening has norm \(O(\sqrt n\exp(4(\log n)^3-\gamma n/200))\).
The complex right inverse of \(L\) absorbs this error and the contribution from the discarded covariance directions within the tolerance in (11).

The signed stack has nullity \(o(n)\) by the weak singular estimates on its diagonal factors, since the exceptional diagonal changes have rank \(o(n)\).
Deleting rows and columns gives the first term of (14).
With multipliers fixed, independent variations \(v_i w\) yield arbitrary rows \(w\) in (3) while changes in (12) can all be canceled by the independent \(u_i\) variations.
This also works for centers outside \(I_0\).
These variations increase the differential rank by \(hb|S|\).
The matrix \(P_0\) and common conditions have fixed size, the corrections cost \(o(n)\), and only the retained list enters (16).
The witness need not satisfy any extra polynomial relation defining its normalization.
The common equations have degree at most two with no conjugated unknowns.

At each witness all columns of (16) use the same list of centers from that witness.
Scaling by \(H_n\) keeps the real parts within \(1/2\) and the imaginary parts \(O(n^{-1/8})\).
Since \(d_n n^{-1/8}\to0\), the removable value at zero and the bounded derivative of the local inverse sine give (15).
The diagonal factors exceed \(1/2\) in modulus eventually.
Summing the squared decay over translated cubes costs \(O(H_n^R(\log n)^2)\) per site.
The trace bound after diagonal division thus loses only \(\exp(O(n\log\log n))\) in rank, allowing repeated centers.
For a common independent equation subset, the least Taylor degree in a dependence among the products with \(f^\nu\) forces each coefficient combination to vanish on all retained witnesses.
Surjectivity of the differentials and independent evaluated columns justify these two separate steps.
The total degree \(O(nd_n)\) then gives (18).

The restriction to good rows subtracts \(R|I_0|\log d_n\) from the logarithmic count after allowing every extension.
It cancels exactly the new row variables.
The remaining coefficient of \(\log d_n\) is at most
\[
 -hc_*|S|+D(|I|-|I_0|)+(D+Rg_0)|J_1|+o(n).
\]
Choose the two small fractions after \(\tau\), using \(R\le 2D\).
The discarded tables have arbitrarily large fixed decay exponent at scale \(n\log n\).
Each word has the required conditional law before any witness is sought.
After averaging, the leaves cost \(k_0|S|\log n\) only once across all levels.
The inequality \(ahc_*>4(k_0+1)\) leaves summable bounds including the exponential counts of sets, menus, deletions and equation subsets.
The original eventual tests need no quantitative rates.

### Area and the signed comparison

Existence at fixed levels uses finite real polynomial tests with the evaluated coefficients as parameters.
The [recorded quantifier elimination theorem](../literature/Cos00/readme.md#ordered-real-field) applies, so the tuple test can use the separate levels without a measurable selection of the joint algebra.
Fubini and dominated convergence force its product area to vanish almost surely.
If \(\eta_0 n\) sites each fail for one fixed assignment on relative area greater than \(\epsilon_0\), the expected simultaneous count is at least \(\eta_0\epsilon_0^h n\).
The count is at most \(n\), giving the asserted positive lower bound on product area.
This proves the required uniform statement with a separate exceptional area per assignment.

I checked the signed application in [the several-level proof](../../claims/Yin_C_F0681_v1.md#ordered).
Its two cuts need only the array hypotheses and the independent candidate records.
The auxiliary tables above are absent when taking sections.
The primary width precedes the packet length, which fixes the leaf support before the number of levels is chosen.
The stronger prescription covers every change in each conditional alphabet, with \(2d^2\) additional rows and the same common conditions at the alternative.
Equal nullities keep the same Gaussian border.
The two extra responses cancel \(uG_{t'}\beta\) and \(\alpha G_{t'}v_0\) in the two resolvent identities.
With \(\sigma Z_i^-=K_-\) and \(\bar d_{il}=\sigma d_{il}\), both terms acquire the sign in (Y).
The two replacements isolate the distinguished coefficient, and the disk estimate upgrades the separate leaf errors to the fixed prediction space.
Reversing the endpoints preserves the hypotheses.

With \(A_n=\lfloor\sqrt n\rfloor\) and \(B_*=12\), the disk failures summed over \(k_n\) probes are summable.
The transfer loses \(O(k_n n A_n^{-1/6})=o(n)\) dimensions beyond the common allowance.
The filter exponent \(g l_n\) dominates \(n\log A_n\), and \(k_n/l_n\to\infty\) absorbs the coefficient meshes.
The finite floor removal, common real compression and signed determinant comparison thus apply unchanged, including the empty comparison when there are no nonconstant types.
Taking a countable sequence of tolerances tending to zero and applying the first Borel–Cantelli lemma requires no independence across sizes.
The actual eigenvalue probabilities depend only on the original samples.
The cited centered kernel bound gives the asserted local finite-power and moment conclusions, and bounded convergence gives the mean weak limit.
The sparse example violates (5) since a pair of columns agrees off their two sites and their \(o(n)\) successes with probability tending to one.
It leaves the spectral question for those laws undecided.

**Source scope.** I checked the fixed references at the uses specified below and the recorded statement of Cos00, Theorem 2.6, printed page 28.
The covariance comparison and Fourier argument are justified directly here by the candidate's calculations.
The abstract return example concerns the limits of counting alone.
I found no missing substantive source for the new steps.
I did not re-audit the original external proofs or the entire earlier determinant theory.
This finding covers C0715 v1 and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Bounded signed arrays](../../claims/Yin_C_F0715_v1.md#statement) | All hypotheses, examples, normalizations, coupling and asserted limits. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_F0715_v1.md#argument) | All steps from the simultaneous prescription through convergence on the original samples. |
| [Finding](#finding) | [Levels](../../claims/Yin_C_F0715_v1.md#levels) | Stacking, scalar visibility and normalization of the dual failure. |
| [Finding](#finding) | [Relative estimate](../../claims/Yin_C_F0715_v1.md#cap) | Equations (4) and (5), including unbounded corrections. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0715_v1.md#whitening) | Actual span, target bound and common subset. |
| [Finding](#finding) | [Copies](../../claims/Yin_C_F0715_v1.md#table) | Real covariance truncation and uniform occupancy. |
| [Finding](#finding) | [Equations](../../claims/Yin_C_F0715_v1.md#equations) | Complex lift, parameter count and differential rank. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_F0715_v1.md#rank) | Kernel bounds, evaluated rank and Taylor argument. |
| [Finding](#finding) | [Probability](../../claims/Yin_C_F0715_v1.md#probability) | Conditional expectation, counting and summability. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0715_v1.md#conclusion) | Area, comparison parameters, limits and sparse obstruction. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Pseudoinverse and affiliated realization scope only. |
| [Finding](#finding) | [Conventions](../../claims/Yin_C_F0681_v1.md#statement) | Array, flag, normalization and centered limits. |
| [Finding](#finding) | [Previous restriction](../../claims/Yin_C_F0681_v1.md#remaining) | Single-entry hypothesis bypassed here. |
| [Finding](#finding) | [Return example](../../claims/Yin_C_F0630_v1.md#obstruction) | Scope of the abstract obstruction only. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0681_v1.md#width) | Quantifiers, common conditions, deletions and edges. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_F0626_v1.md#linear) | Trace on copies and testing the actual sparse forces. |
| [Finding](#finding) | [Covariances](../../claims/Yin_C_F0539_v1.md#gaussian) | Real rank versus complex span. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_F0681_v1.md#grid) | Products with independent equations. |
| [Finding](#finding) | [Physical system](../../claims/Yin_C_F0681_v1.md#targets) | Signs, sources, border, correction ranges and targets. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_F0681_v1.md#levels) | Separation and the joint action of the selected ideals. |
| [Finding](#finding) | [Identity drives](../../claims/Yin_C_F0643_v1.md#prescription) | Scalar observation and drift containment. |
| [Finding](#finding) | [Signed action](../../claims/Yin_C_F0655_v1.md#actions) | Common sources and transpose before matching. |
| [Finding](#finding) | [Enlargement](../../claims/Yin_C_F0631_v1.md#gaussian) | Availability and joint unmasked prefixes. |
| [Finding](#finding) | [Dual test](../../claims/Yin_C_F0626_v1.md#failure) | Normalization and exact target correction. |
| [Finding](#finding) | [Leaf equations](../../claims/Yin_C_F0681_v1.md#parameters) | Shared assignments and equation (10). |
| [Finding](#finding) | [Row pair](../../claims/Yin_C_F0622_v1.md#argument) | Fixed trace and reduced substitution. |
| [Finding](#finding) | [Noise kernel](../../claims/Yin_C_F0622_v1.md#noise) | Injectivity and weighted inequality. |
| [Finding](#finding) | [Finite rows](../../claims/Yin_C_F0622_v1.md#reconstruct) | First quotient recovery. |
| [Finding](#finding) | [Vector estimate](../../claims/Yin_C_F0494_v1.md#statement) | Equation (2) on the whole admissible interval. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_F0495_v1.md#omissions) | Free columns before the inverse bound. |
| [Finding](#finding) | [Gaussian columns](../../claims/Yin_C_F0623_v1.md#spread) | Extra colors on the omitted interval. |
| [Finding](#finding) | [Fourier estimate](../../claims/Yin_C_F0351_v6.md#border-tests) | Gaussian majorant only. |
| [Finding](#finding) | [Weak singular estimate](../../claims/Yin_C_F0626_v1.md#variables) | Nullity and the cost of deleted columns. |
| [Finding](#finding) | [Stacked rank](../../claims/Yin_C_F0681_v1.md#rank) | Repeated levels and signed diagonal exceptions. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0583_v1.md#convention) | Real polynomial tests with parameters. |
| [Finding](#finding) | [Product area](../../claims/Yin_C_F0681_v1.md#area) | Per-assignment exceptional sets. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_F0681_v1.md#ordered) | Derivative target and required widths. |
| [Finding](#finding) | [Two cuts](../../claims/Yin_C_F0681_v1.md#cuts) | Exposure and finite conditional alphabets. |
| [Finding](#finding) | [Primary choices](../../claims/Yin_C_F0681_v1.md#disk) | Nullity labels and primary cube. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_F0681_v1.md#packets) | Support size, positive labels and common pool. |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_F0681_v1.md#prediction) | Both identities, signs and disk estimate. |
| [Finding](#finding) | [Disk bounds](../../claims/Yin_C_F0681_v1.md#limit) | Summable probe loss and passage in area. |
| [Finding](#finding) | [Derivative transfer](../../claims/Yin_C_F0681_v1.md#filters) | Menu size, meshes and dimension costs. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_F0681_v1.md#determinants) | Floor, signed compression and almost sure limits. |

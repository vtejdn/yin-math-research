---
author: Yin
---

# Independent review of almost sure convergence with a marked letter absent from the denominator

## Finding

At 2026-12-26T17:02 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [Yin_C_F0637_v1](../../claims/Yin_C_F0637_v1.md#statement) as submitted at 2026-12-26T16:55 UTC.
The reviewer had no part in development and received the fixed candidate, the applicable rules and the scope of the requested checks.
The inspection used the indicated Task question, fixed mathematical inputs and their necessary definitions, without development discussion, author defenses or other review findings.

**Verdict.** The proof establishes (1), the mean convergence and the centered potential conclusions in the stated class.
There is a local missing index in [display (4)](../../claims/Yin_C_F0637_v1.md#heights).
The vector to compare with \(V\subseteq\mathbb C^{J'}\) is
\[
                  \big((\delta_j(z))_1\big)_{j\in J'} .
\]
The unsubscripted list has the wrong dimension for \(r_*>1\).
The sentence following (4), the first entry of \(Y_j\) and the final trace row all specify this same scalar coordinate.
Inserting the index in place makes the display agree with the argument.
No simultaneous approximation of the \(r_*\) components by that space is needed or proved.
I found no remaining mathematical gap.

The result concerns each fixed realization under the stated array assumptions and each given coupling, on the full sequence or on the specified deterministic subsequence with the two-sign separation.
Singular denominator samples use the Moore–Penrose convention throughout.
This covers part of Axis B, leaving general numerators and the other denominator and convergence questions outside the finding.

### Visibility of the two pivots

In the right physical system the first component belongs to \(\ker Q^*\).
The projection \(P_X^* I^*\) kills every fixed channel image of this component by the definition of \(X_1\).
Consequently (10) of C0623 with \(\rho v\ne0\) gives the projected lower bound, losing only the polynomial norm of \(P_X\) and bounded channel factors.
The analogous projection on the other side kills the images of \(\ker Q\) in the adjoint equations.

For the full norm, \(\pi U^{-1}(d\otimes e_s)\) in the lifted action of C0623 is the inverse middle substitution applied to \(d\otimes e_s\), since the first block vanishes.
It has full column rank, whereas \((\rho\otimes e_r^{\mathsf T})\iota\) is a nonzero row.
Thus an arbitrary middle action between them gives each required standard row in (3).
In the product \(D'U^{-1}(A\otimes E_{sr})\) acting on each copy, factor the last matrix as \((d\otimes e_s)(e^{\mathsf T}\otimes e_r^{\mathsf T})\).
Summing the trace over the copies weighted by \(\rho_l\) places \(\rho\otimes e_r^{\mathsf T}\) on the left, so (3) recovers the \(j\)-th row of \(e^{\mathsf T}\) on the same input.
The word lengths in noise generators can exceed the number of successive kernel removals, so these rows factor through the final quotient with bounded coefficients on the regular compact set.
Transposition exchanges \(d,e\) and reverses the triangular order.

Writing \(M\) for the corresponding maximum in (2), the squared quotient tail starts at least at \(n^{-C}M^2\).
The two masked probes vanish on the first range of test rows.
Removing the reserved rows in the second range loses \(o(n)\) dimensions in a fixed positive fraction of singular directions.
On the remaining sites the extra Gaussian columns can be supplied on the initial omitted sites by independent additional colors, as in C0623 and C0631.
The recurrence therefore retains at least \(e^{-O((\log n)^2)}M^2\) beyond a fixed positive fraction of sites, using \(1+c_\sigma^{-1}\le\log n\).
The upper vector test on a fixed fraction of small observations would bound this tail by \(Cn e^{-2(\log n)^3}M^2\), even after discarding the \(o(n)\) reserved sites.
This is impossible for \(M>0\), and the zero case is immediate.
The proof uses no bound on the auxiliary components.

### Disk heights and choice of members

The determinant and the products of the determinant with the solution vectors and the projected entries have degree \(O(n)\).
The integrated logarithmic deficit divided by \(w\) is \(O(n^{-1/400+1/1000})\), also after averaging the site tests.
At a height comparison point a largest cofactor supplies variance at least \(e^{2(v_1-w)}/n\) in a coordinate for each Gaussian test, before choosing marks.
The two failure probabilities sum to at most \(2n e^{-2w}\).
The pivot deficits then give the submean estimate on the disk of twice the radius about \(z_*\), which contains \(D\) and lies in \(8D\).
In particular the logarithm of each ratio of a full norm to its pivot norm is at most \(w+(\log n)^3+g_1/200<g_1/100\) eventually.
The pivot lower bounds use the upper bound on the determinant, so they also hold for negative \(t\).

The initial interval, omitted sites and available sites can be determined before revealing the two cut products.
The coefficient in \(Q\) vanishes, keeping the kernels, dimension labels, projections and supplementary slots unchanged on these products.
At each cut fewer than \(n/100\) centers can miss the eligibility threshold by the cut estimate and the available size.
The binomial exclusions for a fixed fraction of retained rows cost \(e^{-c n b_n}\) by independence within that cut.
If the joint failure probability exceeded \(n^{-6}\), the graph and degree losses would leave a conditional event of mass at least \(n^{-8}\) for some exposure.
Even subtracting the three site losses and the degree losses leaves more than \(10^{-3}n b_n\) primary designations.
The successful cube at exponent eight gives exterior mass at least \(n^{-12\cdot 2^{m'}}\).
The grouping uses the full coordinate lists and yields both height comparisons at every retained corner.
Indeed at \(z_*\) the base maximizes determinant modulus on the grouped cube and has maximum cofactor modulus within a fixed factor of the largest over the cube.
The deficits at the corners thus raise each logarithmic supremum by at most \(w+O(1)\) over the base height.
Only finitely many groupings and bases need be distinguished.
Fixing these and the remaining exterior marks leaves at least \(n^{-12\cdot 2^{m'}-1}\) mass on the secondary product.
This dominates the sum of the ordered packet exception and the prescribed-coordinate exception, measured on that product before restriction to \(\mathcal F\).

The grouped primary differences have disjoint nonempty supports, so both orientations have scalar least stretch at least \(1/(3n)\).
The drives \(d,e\) have full column rank in the middle channels, and multiplication by \(e^{\mathsf T},d^{\mathsf T}\) gives both full square response spaces there.
The axis counts in C0636 allow the extra row on \(x\) and all the permitted deletions on \(y\).
The finite intersection over deletions is taken by decreasing the site tolerance.
At a secondary member the common \(y\) equations use that member alone.
Integrating the site exceptions costs at most \(\epsilon_1 n/\epsilon_2<n/100\) negative labels.
Thus the two alternatives at each selected packet have their own positive labels.
Their exceptional sets need not coincide.
The \(n/6\) positive centers of admissible degree yield at least \(n b_n/(600 k_2)>4\theta n b_n\) distinct distinguished marks eventually.

### Fixed lists and the scalar observation

The constants \(M_0,M_1\) for the first member are fixed across the disk.
The finite pivot and column choices of C0636 therefore give degree \(O(n)\) after clearing denominators, including every scalar row of the two vector equations.
The same choice of \(\Gamma_s\) works at a point for all centers and alternatives.
The extra row from \(\ell=(1,l)\) is used only to exhibit a direction in the existing kernel.
For each such row the lower bound is \((1+2K^2H^2)^{-1/2}>e^{-g_1/20}\) eventually, since \(K,H\le e^{g_1/100}\).
This gives precisely the order of quantifiers in C0635, allowing a different exceptional set for each row.

The leaf vectors have common denominator \(\Delta^2\).
At each passing alternative the choice \(a=E_{l1},c=0\) in C0636 leaves exactly \(\gamma[l]\sum_j d_{ij}\xi^{\mathsf T}Y_j\).
The matching equations at \(s\) cancel the other two responses for the entire kernel.
Dividing the derivative bound by the largest pivot entry costs at most \(C\sqrt{r_*}\exp((5+2+1/100)g_1)\) in total, below \(e^{8g_1}\) eventually.
Subtracting the functionals and dividing by the distinguished weight costs a further factor at most \(6n\).
The two choices cancel the original row and leave only the distinguished position and at most \(2k_2\) signed positions in the common pool.
All possible coefficient ratios thus fit the polynomial menus known before marking, and one fixed candidate per distinguished pair suffices after selection.
The signs come from the row increments, with the conjugate column term killed by \(c=0\).

Each pair loses at most \(2\epsilon_2\) relative area beyond the common exclusions.
Outside a further \(4\epsilon_2\) at least half the pairs work.
C0635 with threshold \(-9g_1\) gives error \(e^{19g_1}\), dimension at most \(n^{2/100}\) and \(O(n^{2/100})\) families, within the bounds of (4).
The remaining area losses vanish because \(w/g_1\to0\) and the recovery exponent is positive.
This contradicts disk failure at the selected base itself.

### Almost sure passage through both estimates

The uncovered area test is measurable by lower semicontinuity after clearing the determinant and minimization over compact projection spaces at each fixed rank.
Finite spectra are null for area.
For fixed tolerances, integrating the joint \(n^{-6}\) bound gives summable expected area over the bounded-overlap grid.
On disks at least half good, failure of (4) costs at least half the disk area in this integral once the simultaneous tests hold.
Those tests hold eventually almost surely, and the other disks have vanishing total area by the goodness estimate.
This uses only probability bounds at individual sizes and eventual estimates under the given coupling.

For the second estimate take the output projection in C0633 before the \(r=2D_0\) fresh columns.
Conditionally, the Gaussian inverse failure is \(O(n^{-6})\) at each level, giving \(O(n^{-4})\) probability after integration on a fixed disk and the \(n^{-2}\) area threshold.
The fourth moment of the norm of the fixed number of columns is bounded uniformly.
Hence (9) there holds almost surely off vanishing area, uniformly in the subsequent projection chosen using the columns.
The scalar trace recovers the projected middle columns because the masked sources lie in the omitted ranges and the first kernel contribution is killed.
Its error factor \(e^{O((\log n)^2)}\) fits within \(e^{21g_1}\) after (4).
One common space of arbitrarily small dimension fraction suffices, with additional cost \(O(r n^{0.16})\).
Equations (8) and (9) of C0633 now bound the final norm by
\[
                 n^4\sqrt r\,e^{21g_1}+(1+n^5)e^{2n/(\log n)^4}.
\]
Here the added spaces are projected into the earlier output range, and \(P_Y\) acts identically on the remaining input.
The last two kernel exclusions only decrease singular values.
The first \(r\) logarithms divided by \(n\) vanish, the next \(O(\log n)\) terms cost \(O((\log n)^{-3})\) after normalization by (23), and C0623 controls the tail through \(h+k\).

On each integer disk the fixed losses can be chosen arbitrarily small before excluding neighborhoods of the remaining finite exceptional sets.
A single grid has total area bounded in terms of the outer radius.
Intersecting countably many such eventual assertions allows increasing the stage pathwise after its estimates hold for every subsequent size.
This gives level-independent spaces of dimension \(o(n)\) and vanishing normalized loss locally in area on the whole indicated sequence.
C0506 applies to the compressed middle inverse by the affine border in C0621, yielding vanishing local \(L^1\) oscillation.
The pathwise comparison then gives the weak limit with the factor \(m\) offset by the eigenvalue normalization \(1/(mn)\).
This event concerns the original arrays alone.
The centered kernel of C0510 is bounded and continuous into every finite disk norm.
Integer radii and integer powers suffice on one event by restriction and Hölder's inequality.
The deterministic bounds give convergence of all positive finite moments of each error, and bounded continuous tests give the weak convergence of the means.

**Source scope.** I checked the fixed project inputs at their uses below.
The earlier convergence in probability serves as a source of constructions and estimates only.
I found no unresolved source requirement in the new argument.
This finding does not re-audit the entire ancestry of the fixed inputs or certify completion of F0012.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0637 statement](../../claims/Yin_C_F0637_v1.md#statement) | All hypotheses, singular sizes, deterministic subsequences, weak limit, means and centered powers. |
| [Finding](#finding) | [C0637 argument](../../claims/Yin_C_F0637_v1.md#argument) | Whole proof from the relative pivot estimate through the almost sure conclusion. |
| [Finding](#finding) | [Disk tests](../../claims/Yin_C_F0637_v1.md#heights) | Goodness, scalar interpretation of (4), measurability and joint failure probability. |
| [Finding](#finding) | [Member selection](../../claims/Yin_C_F0637_v1.md#cube) | Exposure, surviving mass, axis counts, height ratios and labels. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0637_v1.md#direction) | Polynomial choices, unbounded normalized rows, signed differences and area costs. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0637_v1.md#assembly) | Both full-sequence transfers, cutoffs, exceptional spaces and centered conclusions. |
| [Finding](#finding) | [F0012 Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose subcase and normalized finite and free traces only. |
| [Finding](#finding) | [C0623 hypotheses](../../claims/Yin_C_F0623_v1.md#statement) | Array, pencil, initial projections and tail (2). |
| [Finding](#finding) | [C0561 separation](../../claims/Yin_C_F0561_v1.md#statement) | Both transpose signs at generic levels on active colors. |
| [Finding](#finding) | [C0633 argument](../../claims/Yin_C_F0633_v1.md#argument) | Fixed probes and reused estimates, excluding the return argument. |
| [Finding](#finding) | [C0636 mixed estimate](../../claims/Yin_C_F0636_v1.md#statement) | Conditions, deletions, common polynomial list and ordered cancellation. |
| [Finding](#finding) | [C0635 recovery](../../claims/Yin_C_F0635_v1.md#statement) | Both pointwise tests, menu uniformity, rational denominator, signed threshold and family bounds. |
| [Finding](#finding) | [C0624 square system](../../claims/Yin_C_F0624_v1.md#pencil) | Fixed input and output slots, physical forces and projected inverse. |
| [Finding](#finding) | [C0633 probes](../../claims/Yin_C_F0633_v1.md#probes) | Probe law, site restrictions and height tests. |
| [Finding](#finding) | [C0636 directions](../../claims/Yin_C_F0636_v1.md#directions) | Factorization, widths, costs and lower bound (7). |
| [Finding](#finding) | [C0623 trace](../../claims/Yin_C_F0623_v1.md#active) | Lifted actions and final quotient in both orientations. |
| [Finding](#finding) | [C0625 projections](../../claims/Yin_C_F0625_v1.md#oblique) | Projected norm lower bound and smaller observation fractions. |
| [Finding](#finding) | [C0623 visibility](../../claims/Yin_C_F0623_v1.md#spread) | Recurrence (15), vector test (18) and omitted columns. |
| [Finding](#finding) | [C0631 Gaussian sources](../../claims/Yin_C_F0631_v1.md#gaussian) | Masks, available sites and both orientations of sparse forcing. |
| [Finding](#finding) | [C0500 oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Degree and radius dependence of (4). |
| [Finding](#finding) | [C0441 marks](../../claims/Yin_C_F0441_v1.md#statement) | One color, weight bounds, eligible cuts and incidence. |
| [Finding](#finding) | [C0633 primary cut](../../claims/Yin_C_F0633_v1.md#primary) | Cut geometry, conditioning and height propagation. |
| [Finding](#finding) | [C0624 grouping](../../claims/Yin_C_F0624_v1.md#selection) | Simultaneous determinant and cofactor comparisons. |
| [Finding](#finding) | [C0442 cube](../../claims/Yin_C_F0442_v1.md#statement) | Designations and common exterior exponent. |
| [Finding](#finding) | [C0497 packets](../../claims/Yin_C_F0497_v1.md#statement) | One packet per group, labels, differences and common pool. |
| [Finding](#finding) | [C0631 prescriptions](../../claims/Yin_C_F0631_v1.md#statement) | Joint matrix targets with common conditions, deleted axes and explicit precision. |
| [Finding](#finding) | [C0633 projection](../../claims/Yin_C_F0633_v1.md#sketch) | Pre-probe projection, Gaussian matching and later compression. |
| [Finding](#finding) | [C0622 reconstruction](../../claims/Yin_C_F0622_v1.md#reconstruct) | Scalar trace, omitted sources, common space and precision. |
| [Finding](#finding) | [C0625 cutoff](../../claims/Yin_C_F0625_v1.md#statement) | Term \(2D_0+1\) before the final kernel enlargements. |
| [Finding](#finding) | [C0621 comparison](../../claims/Yin_C_F0621_v1.md#statement) | Pathwise spaces, cutoff, normalization and oscillation criterion. |
| [Finding](#finding) | [C0506 area criterion](../../claims/Yin_C_F0506_v1.md#limit) | Uniform centered exponential control for projected inverse sums. |
| [Finding](#finding) | [C0510 centering](../../claims/Yin_C_F0510_v1.md#centering) | Centered kernel continuity and deterministic disk bounds. |
| [Finding](#finding) | [C0502 ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Information defining omissions and the two-range schedule. |
| [Finding](#finding) | [C0504 exposure](../../claims/Yin_C_F0504_v1.md#application) | Order of revelations used in C0633. |
| [Finding](#finding) | [C0626 targets](../../claims/Yin_C_F0626_v1.md#statement) | Full-rank middle drives used in the specialization of C0636. |

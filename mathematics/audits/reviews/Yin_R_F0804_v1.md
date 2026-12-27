---
author: Yin
---

# Independent review of the almost sure sparse Brown limit

## Finding

At 2026-12-27T18:59 UTC an isolated agent for Yin reviewed the complete statement, argument and example of [Yin_C_F0800_v1](../../claims/Yin_C_F0800_v1.md#statement) as fixed in the [candidate decision](../../claims/Yin_C_F0800_v1.md#decision-slow-sparse-candidate).
The reviewer took no part in development and received the candidate and the specified mathematical inputs without development discussions, defenses or prior review findings.
I checked the cited results at their uses, including the parts of the earlier comparison whose hypotheses or conclusions could be affected by the new exceptional sets.
I used the remaining fixed results as inputs without a separate audit of their full ancestry.

**The proof establishes the proposition and the stated general sufficient conditions.**
I found no mathematical gap or unresolved source identification at this scope.
The result concerns each fixed realization and every cross-size coupling, including singular samples with the actual Moore–Penrose convention.
It leaves the general F0012 question open, in particular the removal of both the orientation and graph restrictions under qualitative Lindeberg decay.

### Forcing and propagation

On undoing the triangular channel changes for a middle source, the last right-hand component vanishes.
Projection onto the kernel in that outer equation kills the transverse border coefficient.
The reversed transpose equations give the other orientation in the same way.
Consequently the equations use all input sites, with raw forcing fixed by the sum \(P\) of nonconstant output selectors.
The normalized input idempotent \(U^{-1}(P\otimes I_b)U\) belongs to every noise power by the common units, also on the signed pair with a missing partner.
An input selector on a marked type witnesses \(N_*\mathcal V\ne0\).
The factorization \(\mathcal V=\sum_{j>0}\mathcal T N_j\) follows by absorbing terminal auxiliary units at the last noise letter in the stable power.
Stability under the normalized drift gives the expansion of \(C'_\mu N_0\) used in (6).

In the downward induction for (4), the part containing the idempotent is already stable.
For the complementary part,
\[
 H'(N_j\otimes I_b)=(N_*\otimes I_b)A
 \big(I-U^{-1}(P\otimes I_b)U\big)L_{j,I_b}.
\]
For \(j>0\) the product after \(N_*\otimes I_b\) belongs to \(\mathscr I^{l+1}\).
This verifies the hypothesis on each block \(H N_j\) of the recurrence, while \(HP=0\) eliminates the forcing exactly.
With a reduced set of letters the explicit membership test is essential, since the omitted products must vanish.
Each substitution uses at most one graph edge and retains a diagonal term at its current site.
Off \(N_R(E\cup J_n)\) every required equation and terminal expansion is valid, including the signed equations.
The off-diagonal maximum exceeds \(n^3\) with probability \(O(n^{-5})\), and the remaining diagonal terms cost at most \(e^{v_n}\) per step.
Fixed depth therefore adds \(o(g)\) to the logarithm of the coefficient bound even after summing all paths.

### Uniform comparison of order statistics

The truncated difference bound yields at least \(1/(8nu_n^2)\) mass outside each \(n^{-4}\)-ball on a good pair.
The column deletion costs \(o(n)\), so slowing \(\lambda_n\) makes that cost at most \(a_n\).
This verifies the qualitative assertion for (1) alone.

In (8) the selected \(l\) sites lose at most \(a_n\le l/2\) of their number to \(B_n\).
For a fixed selection the exterior rows use disjoint unordered pairs.
The passing row set can be defined using only diagonal tests before exposing those pairs, even if the set \(J_n\) in (2) is larger.
The cap on \(p'_{ihj}\) bounds the loss per retained column from the omitted rows by \(d(\eta+\xi)\lambda_n\).
Thus the lower bound on \(\sum s_i\) survives also for the aggregate color hypothesis.
Dividing by \(\max(1,d\lambda_n l/n)\) bounds \(\sum\min(s_i,1)\) from below by a constant times \(\min(\lambda_n l,n)\).

The two-point construction works separately at the capped masses, leaving a nonnegative residual law.
Conditional on the candidate differences, the orthogonal complement of the column space of a Gaussian list of width \(b\) on any \(b+1\) specified rows is a uniformly distributed complex line.
The vector of signed differences has norm at least \(e^{-v_n}/2\), so the probability of the indicated approximation is \(O_b(n^{-2K})\).
This absorbs the \(O_b(n^{b+2})\) row and column choices and the polylogarithmic lists, with width zero immediate.
Both choices at one row cannot pass the small thresholds for one mask bit.
For opposite bits division in the fixed witnessing coordinate produces one common Gaussian coefficient vector for that site and color, leaving at most \(O(l)\) doubly bad rows.
The threshold patterns depend on \(O(l)\) real parameters even for unbounded coefficients.
Contraction avoids equalities while preserving each closed test, and the bound on doubly bad rows applies to the original admissible patterns.
Dropping the Gaussian event only after the fair-choice estimate permits averaging over the independent existence indicators.

The selection entropy \(O(l\log(en/l))\) is \(o(\lambda_n l)\) in the first range and arbitrarily small compared with \(n\) in the second by decreasing \(\xi\).
The remaining bounds are summable since \(a_n=n^{1-o(1)}\).
This gives a test on the arrays and original probes uniform over all rows, masks and coefficients, without conditioning the later marked experiment on the auxiliary fair choices.
Repeated signed probes enter by ordinary transpose, so each distinct Gaussian column is counted once.
The finite spanning families have uniform lower singular bounds on each regular compact set.
For the largest \(l\) sites this forces the large colors to meet the removal test, hence \(r_l\le e^{v_n}n^{O(1)}r_{2l+1}\) by the full exterior equation.
Iteration through the target index proves (7), including when the lower quantile vanishes.

### Simultaneous selection on a disk

At each step the missing pool and all removed groups together cost less than \(\xi n/2-1\) sites eventually.
At step \(k\) all columns at surviving sites have residual length at most \(b_k\), since the entire group of largest site maxima was removed.
At early termination all surviving columns have zero residual.
Applying (7) to the orthonormal residual rows therefore loses at most \(2d_0a_n\) sites in total.
After division by the positive pivot lengths the triangular matrix has unit diagonal and entries of modulus at most one above it.
Back substitution in fixed dimension costs only a constant factor, and the zero residual rows enforce exact span membership.

For each order \(r\) there are \(O(n^r)\) cleared minors of degree \(O(n)\).
The integrated deficit per minor is \(O(n^{1-1/400})\), giving \(O(n^{-1/1000})\) area after division by \(w\nu_n\), still vanishing after the probe union.
A deficient pivot has \(O(n^{d_0-r})\) completions and a deficient replacement permits one further free site.
The excluded fraction is \(O(\nu_n(1+n/a_n))=o(1)\).
This leaves a positive fraction of the padded choices, with at most \(a_n\) additional exceptional sites per chosen list.
Vanishing larger minors at the tested point vanish identically, including the entries in rank zero.
For positive rank the common pivot has log deficit at most \(w\) there.
Submean on the disk of twice the grid radius centered at that point gives relative loss \(O(w/g)\) for the one denominator.
The replacement numerators use the same clearing and cost \(w+o(g)\) in logarithm.
This proves (10) with one exceptional set per member and list throughout the retained disk.

### Marked comparison and transfer

Partitioning a set of size \((2d_0+1)a_n\) into boundedly many pieces gives the required \(o(n)\) neighborhood bound uniformly over the choices just made.
Equation (11) then follows from the path expansion and factorization with common actions on the entire stack.
For separated lists the opposite target can be zero, and for signed lists the reflected scalar weight contributes precisely the sign in \(N_j\).
The full stable prescriptions cost \(\exp(O((\log n)^3))\) in addition to the bound in (11).
Imposing the common equations and one extra row on each list gives a vector \((1,x)\) of norm at most \(1+e^{g/100}\) on which \((1,\ell')\) takes value one.
Normalization gives the first marked test.
Its exceptional centers may depend on the row, and the new neighborhood costs less than \(\kappa n/3\) once the packet length, mark fraction and tolerance are fixed.

The graph and quantile requirements are tests on each member in the product event.
Fixing the primary indices and nullity costs only the original polynomial factor.
Neither the exceptional set nor any reproducing coefficient is a label to be fixed across corners.
The kernel equations use neither quantity, so their finite polynomial lists and the common base survive.
The ordered subtraction cancels the two unspecified leaf responses for every vector in the kernel.
Each positive alternative needs only its own second prescription with the permitted deletions.
The difference of the two bounds therefore controls the full kernel ball even at centers with zero first projection.
The count of distinguished marks, candidate menus and second row estimates are unchanged.

Integration of the joint \(n^{-6}\) bound at the test point and Markov at area \(n^{-2}\) cost \(O(n^{-4}(1+(\log n)^{22}))\) in probability.
The simultaneous tests need only hold eventually on the original extension.
The fixed recovery spaces for each menu still precede the probes, and their selected sums cost \(O((1+(\log n)^{22})n^{16/100})\) beyond the common exclusions.
The discarded centers have no role in the final compression.
The signed derivative retains its original probe balls and allows one unrestricted endpoint as required by the paired determinant criterion.
Thus the two transfers in the earlier comparison apply with the same ranks and area exhaustion, including repeated types.
For an empty nonconstant list the comparison has no inverse remainder.
Removing auxiliary randomness gives the stated almost sure limit with weights \(1/(mn)\) and normalized free trace.
The centered kernel is bounded and continuous in every finite local disk norm, and subtracting the unit disk average is continuous on a larger disk.
This gives the centered modes and all positive moments by bounded convergence, as well as weak convergence of the means.

### Entry laws and example

For any fixed \(l\)-set the crossing count has exponential moment at one at most \(\exp((e-1)lD_n)\).
After the union over sets of size \(l\ge a_n\) the neighborhood bound fails with probability at most \(\exp(-c l(1+t_n+D_n))\) for an absolute \(c>0\).
Padding and iteration give \(O(a_n)\exp(o(t_n))=o(n)\) at each fixed depth, also for sets chosen from the data.
For the three-point laws the atom spacing exceeds \(2n^{-4}\) eventually and the mass outside any such ball is at least \(p_{j,ih}/2\).
Below \(8\log n\) the degree bound gives \(\log(2+D_n)=o(\sqrt{\lambda_n})\).
At or above that threshold the older test holds with \(n\alpha_n/\log n=4\).
The more general small-degree choice of \(t_n\) lies strictly between the two required scales in asymptotic order.

In the thirteen-letter example the first row and column units and the drift plus \(E_{22}\) give strict expansion, and preserving those units forces inverse scalar changes, so the level cannot be removed.
The quadratic \(ZY\) term in the cited kernel calculation obstructs the static identity at every mark, also for the indicated literal replacements.
The first semicircle has no atom at zero and the remaining diagonal blocks of \(Q\) are identities.
Every isolated site of the first letter gives an independent kernel vector.
Here \(m_n=n^{1-o(1)}\), while the sum of the martingale variance bounds is \(O(nd_n)\) because a single edge changes at most two isolation indicators.
Both exponents in the displayed tail bound grow as \(n^{1-o(1)}\) for fixed positive tolerance, proving the almost sure lower bound without independence over sizes.
Even the sum of all color concentration contributions is at most \(13d_n=o(\log n)\).
The dense-letter example illustrates the need to control propagation in this argument and supplies no counterexample to convergence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sparse limit](../../claims/Yin_C_F0800_v1.md#statement) | Fixed realization, actual singular samples, all couplings, normalized weak and centered limits. |
| [Finding](#finding) | [Sufficient conditions](../../claims/Yin_C_F0800_v1.md#conditions) | Signs or separation, aggregate alternatives, scales and uniform graph estimate. |
| [Finding](#finding) | [Qualitative input](../../claims/Yin_C_F0800_v1.md#rates) | Difference truncation and the exceptional deterministic columns. |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_F0800_v1.md#argument) | Stable power, reduced letter test, signs and cost of finite paths. |
| [Finding](#finding) | [Order statistics](../../claims/Yin_C_F0800_v1.md#quantile) | Full solution equations, fair choices, Gaussian masks, entropy and uniform iteration. |
| [Finding](#finding) | [Selection on a disk](../../claims/Yin_C_F0800_v1.md#selection) | Residual directions, all minor counts, exact spans and exceptional sites. |
| [Finding](#finding) | [First matching](../../claims/Yin_C_F0800_v1.md#matching) | Reproduction, admissible center losses, kernel tests, product events and transfer. |
| [Finding](#finding) | [Entry laws](../../claims/Yin_C_F0800_v1.md#graph) | Adaptive neighborhoods, low and high degree regimes and the alternative scales. |
| [Finding](#finding) | [Growing nullity](../../claims/Yin_C_F0800_v1.md#example) | Numerator, static obstruction, isolation tail and scope of the dense example. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Affiliated inverse and Moore–Penrose convention for the fixed realization. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, variance normalization and both truncations. |
| [Finding](#finding) | [Stable actions](../../claims/Yin_C_F0657_v1.md#statement) | Substitution, spaces, stack conventions and scope of the previous maximum estimate. |
| [Finding](#finding) | [Marked coordinate](../../claims/Yin_C_F0635_v1.md#statement) | Order of tolerance choices, row-dependent exceptions and full kernel ball. |
| [Finding](#finding) | [Concentration theorem](../../claims/Yin_C_F0659_v1.md#statement) | Two orientation regimes and use at high degree. |
| [Finding](#finding) | [Joint comparison](../../claims/Yin_C_F0628_v1.md#statement) | Flag equivalences, level conventions, normalized trace and completed matrix. |
| [Finding](#finding) | [Empty list](../../claims/Yin_C_F0627_v1.md#assembly) | Determinant comparison without an inverse remainder. |
| [Finding](#finding) | [Spanning](../../claims/Yin_C_F0657_v1.md#partial) | Color deletion sets for each marked tuple. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_F0441_v1.md#sampling) | Difference estimate (5) and independent candidate law on the marked cuts. |
| [Finding](#finding) | [Dense propagation](../../claims/Yin_C_F0663_v1.md#dynamic) | Scope of the failure of first matching from an isolated site. |
| [Finding](#finding) | [Physical equations](../../claims/Yin_C_F0659_v1.md#slots) | Transversality, raw middle probes and both forcing orientations. |
| [Finding](#finding) | [Signed units](../../claims/Yin_C_F0653_v1.md#signed) | Simultaneous stable selectors in (S4) with possibly missing partners. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_F0657_v1.md#forcing) | Absorption at the final noise generator in (2). |
| [Finding](#finding) | [Common units](../../claims/Yin_C_F0628_v1.md#units) | Input and output selectors and the transpose convention. |
| [Finding](#finding) | [Prescribed lists](../../claims/Yin_C_F0659_v1.md#stacks) | Stack widths, Gaussian usage and the range of target sites needed in (4). |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_F0657_v1.md#sparse) | Mixture, signed Gaussian differences, mask counting and exterior equations. |
| [Finding](#finding) | [Threshold patterns](../../claims/Yin_C_F0398_v1.md#spread) | Closed tests and real hyperplane region count. |
| [Finding](#finding) | [Minor selection](../../claims/Yin_C_F0643_v1.md#sites) | Pool, rank zero, padding, Cramer bounds and submean. |
| [Finding](#finding) | [Integrated deficit](../../claims/Yin_C_F0500_v1.md#oscillation) | Degree and radius dependence of (4) on regular charts. |
| [Finding](#finding) | [Second directions](../../claims/Yin_C_F0659_v1.md#second) | Unchanged second rows, cut sizes, costs and packet count. |
| [Finding](#finding) | [Identity drives](../../claims/Yin_C_F0643_v1.md#prescription) | Whole stable targets, widths, common restrictions and inverse cost. |
| [Finding](#finding) | [Paired polynomial](../../claims/Yin_C_F0655_v1.md#polynomials) | Shared variables, signs, first equations and one unrestricted endpoint. |
| [Finding](#finding) | [Mixed equations](../../claims/Yin_C_F0636_v1.md#statement) | Common conditions, homogeneous kernels and permitted deletions. |
| [Finding](#finding) | [Primary product](../../claims/Yin_C_F0643_v1.md#selection) | Selection on individual members before fixing indices and taking sections. |
| [Finding](#finding) | [Ordered cancellation](../../claims/Yin_C_F0636_v1.md#cancellation) | Both unspecified responses on the full kernel. |
| [Finding](#finding) | [Signed selection](../../claims/Yin_C_F0655_v1.md#selection) | Positive labels, heights and subtraction of alternatives. |
| [Finding](#finding) | [Separated selection](../../claims/Yin_C_F0647_v1.md#cubes) | Fixed slots and height comparison in the separated construction. |
| [Finding](#finding) | [Integration](../../claims/Yin_C_F0637_v1.md#heights) | Joint disk probability and eventual simultaneous events. |
| [Finding](#finding) | [All multiplicities](../../claims/Yin_C_F0659_v1.md#conclusion) | Preservation of observation menus, level-independent spaces and final compression. |
| [Finding](#finding) | [Paired determinant](../../claims/Yin_C_F0654_v1.md#statement) | Insertion endpoints, probe domains and unchanged nonvanishing hypothesis. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Disk continuity and boundedness for centered norms and moments. |
| [Finding](#finding) | [Thirteen letters](../../claims/Yin_C_F0663_v1.md#obstruction) | Strictness, level dependence, kernel formula and literal affine obstruction. |
| [Finding](#finding) | [Task scope](../../tasks/Yin_T_F0012_v4.md#contract) | Subregime and remaining generality only. |

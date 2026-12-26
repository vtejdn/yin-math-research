---
author: Yin
---

# Independent review of polynomial frequencies with two orientations

## Finding

At 2026-12-26T13:58 UTC, an isolated Codex reviewer for Yin checked the full statement and argument of [the frequency estimate](../../claims/Yin_C_F0609_v1.md#statement) as submitted in the [candidate decision](../../claims/Yin_C_F0609_v1.md#decision-frequencies-candidate).
The reviewer took no part in developing the proof and received the fixed candidate, its specified mathematical inputs, the relevant Task scope and the review instructions.
No development discussion, author defense or prior review finding was used.

**The proof establishes (3)** with the stated simultaneous quantifiers and joint exceptional probability.
I found no mathematical gap requiring repair.
The old tests hold almost surely eventually through the even prefixes in each coupling.
The \(O(n^{-D_1})\) estimate bounds failure together with those tests for each admissible independent source law.
It gives neither that rate for failure of the old tests themselves nor a simultaneous event for sources chosen from the old matrix.
The result supplies a frequency estimate for Axis B, leaving the last-site comparison and the Task conclusion outside this review.

### The two interval norms

The identity \(\Pi_o M=M'\Pi\) passes the equations to the quotient without enlarging the source support.
On the output rows the projections \(Q_i\) remove the image of \(K_H\) under the actual shift, and the noises kill \(K_H\).
Inside \([a,b]\) the joint lower bound on both signs controls \(P_H\Pi y\).
The restricted whole letters and their conjugates then bound this part of the projected operator, with the raw diagonal terms bounded wherever \(Q_i\ne0\).
Each exterior side uses a single ordering throughout its crossing rectangle, so extraction of the real coordinates there costs only fixed factors in the same row bound.
This accounts for an exterior state of arbitrarily large norm in directions invisible from the interval.

For a fixed sparse input with inner norm at least \(1/2\), one of the two oriented lists in that norm has squared norm at least \(1/8\).
Every exterior row in the corresponding gap receives every coefficient in that list.
The projected squared coefficient sum is bounded by the original sum and has expectation at least a fixed fraction of it by (13) of the scaled construction.
With fixed positive probability in the diagonal draw it therefore retains a fixed fraction.
Dividing by the total projected coefficient norm, including the other incident edges, gives a unit sum of squared coefficient norms.
The two-copy truncation applies to the full real coordinate blocks, since on the supported span their covariance is positive definite.
Discarded differences just translate the retained symmetric sum.
Rows outside the prescribed support use disjoint unordered edges and independent diagonal draws.

For a support of size \(m\), on two samples the component tests have \(O(n)\) affine boundaries in \(O(m)\) real variables.
Contraction resolves threshold ties, so the pattern and support costs together are at most \(\exp(O(m\log(en/m)))\) for \(m\ge1\).
The independent copy and row swaps give an exponential bound in \(n\) for the discrepancy, since the gaps have fixed positive length.
The strict threshold loss in rational approximation preserves a positive floor after small row deletions.
The sparse contribution thus survives removal of the regularization rows and the source support.
The remaining contribution is bounded by the outer norm off the sparse set times the restricted row constant.
This proves (4) with the source fraction fixed before the output period.

### Revealed data and the polynomial block

The old tests can be phrased entirely on the prefix.
Restriction of an admissible full row deletion gives an admissible prefix deletion with a smaller initial budget, and singular values cannot increase under row and column restriction.
The sample power bound controls the large letter counts, and the binomial tail controls the large raw diagonal counts.
For the threshold \(2n^{-\epsilon'}\) the low count at exponent \(\epsilon'/2\) suffices for large \(n\).
The positive inverse counts are simultaneous on the channel spheres for each of the finitely many fixed interior intervals.

One can sample \(\mathcal H\) independently of the entire auxiliary construction because its required joint law with the old inputs is a product.
Each edge and color receives at most one mark, including where both rectangles are eligible.
Each individual rectangular mask has independent entries, although the masks for different choices can be dependent.
The independence of the changes across groups is conditional on the revealed data.
The fresh blocks occupy disjoint positions, and differencing two versions cancels the shared base draw.
The centered walk estimate applies unconditionally to each mask and each scalar replacement array before fixing the base.
For a trace moment of order \(q\) the bound \(O_q(nd^q)\) before normalization gives \(O_q(n^{1-2q\epsilon})\) at the indicated cutoff, sufficient for arbitrary fixed \(D_1\).
The proof uses the fresh norm bounds inside the events being estimated.

The unscaled \(B_0\) carries the intersection \(K\cap K_d\) into \(E\cap E_d\), and equality of their dimensions and invertibility give an isomorphism there.
Thus the scaled constant block has invertible fixed diagonal blocks and a bounded off-diagonal block.
After normalization, the two-sided scalings conjugate the old normalized noise matrices by the domain change of basis.
Reconstructing the third family with the clipped raw diagonals only takes linear combinations of those noises.
Every product of \(r_*\) factors consisting of a hatted inverse followed in the matrix product by an edge change contains at least \(r_*\) normalized noises in each expanded term on the polynomial block.
It vanishes there.
The finite expansion also gives the claimed norm of (5) for sufficiently small \(\epsilon'\).
Replacing \(B,D\) by their clipped versions costs \(O(\eta n/\log n)\) ranks, and each defect of (5) on that replacement factors through the corresponding defect of \(G'\).
The inverse subtraction identity therefore loses only those ranks and \(O(n^{-1/4+3\epsilon})\) in norm, uniformly on unit input columns.
The resulting base margins are measurable before the fresh draws.

### Frequencies and signed sums

Both endpoints of every marked edge supply the required coordinates of (1).
Since \(\Pi G_*=G'\Pi_o\), the change of the feature list from \(y\) to \(w\) costs \(O(n^{-1/4+3\epsilon})\) under (2), even when the full norm is of order \(n^A\).
The identity \(w=G_*My+(I-G_*M_*)y\) places it in a revealed subspace of dimension \(O(1+\eta n/\log n)\).
The net in that subspace and its spread filter can consequently be fixed before using the fresh product law.

Consecutive exponent windows meet at their endpoints.
Their first lower endpoint is \(r_*/4+3/8<r_0\), and their last upper endpoint is \(l/4+3/8>B_1\) whenever the requested interval is nonempty.
On the requested interval the two mesh errors after observation are \(O(n^{B_1}n^{-B_1-3}+n^A n^{-A-3})\).
If \(B_1<r_0\) or the feature list is identically zero the assertion is vacuous.

Successive conditional squaring bounds the probability of the full cube below by the single-event probability to power \(2^k\).
Every surviving word has length at least \(k\ge r_*+1\), leaving at least \(r_*\) factors to kill the omitted polynomial output of the first inverse.
Only these long words need the replacement identity.
The shorter \(v_S\) are the recursively defined factors in that expansion.
The first inverse with its change costs \(O(n^{3\epsilon})\) on the retained feature list and each additional pair costs \(O(n^{2\epsilon})\).
After multiplying by \(r\) and dividing by \(n^\xi\), the remainder and lattice error are bounded by
\[
 O_l\big(n^{-1/4+(2k+3)\epsilon}+n^{-1/8}\log n\big)=o(1).
\]
The nearest integer vector has squared norm at most four times that of the tested vector, hence \(O_l(n^{3/4+(4l+2)\epsilon})=o(n)\).
It is supported on \(o(n)\) sites even for complex observations with the real integer lattice.

### Induction and the two orientations

At each step the removed short intervals and large features leave room to delete another half of the preceding allowance.
An arbitrarily small average of the norms would then contradict the preceding squared norm floor.
The Hilbert–Schmidt ball used in separation is admissible because each of its component maps has operator norm bounded by the same radius.
Selecting one component of the dual vectors with positive real contribution retains a lower bound for \(\|P_H\Pi z\|\), while its conjugate weights give the corresponding row of the dual error matrix up to conjugation.
This yields (6).
At step one the selected sign has all its remaining nonzero features in the corresponding \(V_s^\pm\).
At later steps the retained interior sites belong to both possible input sets.

Products missing \(D_s\) contribute a translation.
Splitting the other products at their unique \(D_s\) leaves only one leading feature with all earlier indices on the right.
The empty right set uses the oriented extraction, and every nonempty right set uses the already defined full vector.
The first observation is nonfinal because \(k\ge2\).
At intermediate steps the quotient observation uses \(G'\) and contains the injection subinterval in its output interval.
At the final step \(\|A^\pm_{j\nu}z\|\ge\|A^{\prime\pm}_{j\nu}\Pi z\|\) permits the full inverse test on the periodic output.
The unit-column margins apply by homogeneity even when the chosen column depends on the revealed data and earlier differences.

The column compression has norm at most \(\sqrt3\) by disjointness and the degree bound.
The mask estimate is deterministic on the revealed event, so the later choice of weights need not be independent of that mask.
The root mean square bound loses \(o(n)\) columns at threshold \(n^{-1/8}\).
The forward error, the earlier-feature error for \(s\ge2\), and the centered return error have respective exponents bounded above by
\[
 -1/8+2l\epsilon+L_s,\qquad
 (4l+1)\epsilon+L_s-L_{s-1},\qquad
 -1/4+(5l+4)\epsilon+L_s .
\]
All are strictly negative under the specified \(\epsilon\).
The mean return matrix has bounded rank, and each deleted output site removes only a fixed number of rows.
Stacking real and imaginary parts loses at most \(\sqrt2\) in the singular threshold, so the complex compression detects a positive fraction of real singular directions.

The real projection estimate uses the entire independent bounded difference blocks with positive covariance, allowing dependence within each planar block.
The squared distance to any translated target has expectation at least a constant times \(n\).
Convex concentration bounds the second moment around the median by a constant and gives the exponential lower tail.
This pays for small enough deletion fractions and polynomial meshes of the added maps before imposing the new norm tests.
The next interval lengths can be chosen from the preceding deletion fractions, taking minima over the finite possible stages.
The last floor contradicts the lattice estimate off its \(o(n)\) sites.
Taking the \(2^k\)-th root retains exponential decay, so choosing \(\eta\) last absorbs the source and frequency nets, followed by the finite union over interval pairs.

### Source scope

I checked the cited project inputs at the uses below and found no unresolved source issue for this proof.
For bounded-product concentration I used the [recorded theorem and locator](../../claims/Yin_C_F0187_v2.md#argument), equation (9), citing Götze, Naumov and Tikhomirov, Theorem 3.7 and Corollary 3.8, PDF page 30.
The variables here are independent bounded Euclidean blocks and the translated projection distance is convex and 1-Lipschitz.
I relied on that recorded source check and the fixed input results without re-auditing the external proof or the full dependency chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0609_v1.md#statement) | All interval pairs, states, frequencies, old tests and joint probability for each independent source law. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0609_v1.md#argument) | Whole proof, including the projected sparse estimate and its deletion budgets. |
| [Finding](#finding) | [Base](../../claims/Yin_C_F0609_v1.md#base) | Exclusive masks, conditional product law, hatted inverse and truncation ranks. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_F0609_v1.md#difference) | Revealed nets, frequency windows, polynomial cancellation, remainder and lattice support. |
| [Finding](#finding) | [Induction](../../claims/Yin_C_F0609_v1.md#induction) | Spread after deletions and separation with earlier feature maps. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0609_v1.md#compression) | Both rectangles, leading observation, reflected terms and real singular directions. |
| [Finding](#finding) | [Return](../../claims/Yin_C_F0609_v1.md#return) | Projection estimate, parameter order, uniformity and unconditional errors. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the rational-function application only. |
| [Finding](#finding) | [Laws](../../claims/Yin_C_F0604_v1.md#statement) | Fixed raw laws, independence, ambient normalization and coupling convention. |
| [Finding](#finding) | [Schur system](../../claims/Yin_C_F0607_v1.md#statement) | Pencil, supported directions and observation row. |
| [Finding](#finding) | [Polynomial block](../../claims/Yin_C_F0607_v1.md#polynomial) | Invertible constant and common vanishing length. |
| [Finding](#finding) | [Scaling](../../claims/Yin_C_F0607_v1.md#gscale) | Adapted coordinates, both signs, joint kernel and projected shift expectation. |
| [Finding](#finding) | [Inverse tests](../../claims/Yin_C_F0608_v1.md#statement) | Uniform unit columns on interior intervals and periodic outputs. |
| [Finding](#finding) | [Low counts](../../claims/Yin_C_F0608_v1.md#counts) | Small singular counts at the two cutoff scales. |
| [Finding](#finding) | [Row restriction](../../claims/Yin_C_F0385_v11.md#regularization) | Simultaneous retained row norms for all colors. |
| [Finding](#finding) | [Sitewise decision](../../claims/Yin_C_F0385_v12.md#decision-sitewise-drift-reviewed) | Applicability of the retained row estimate to the prefix. |
| [Finding](#finding) | [Two copies](../../claims/Yin_C_F0396_v1.md#spread) | Truncated symmetric differences for a fixed exterior row. |
| [Finding](#finding) | [Pattern count](../../claims/Yin_C_F0399_v2.md#proof) | Two samples, row swaps, threshold ties and unbounded sparse states. |
| [Finding](#finding) | [Letter counts](../../claims/Yin_C_F0393_v1.md#paths) | Sample power bound for fixed laws. |
| [Finding](#finding) | [Earlier frequency statement](../../claims/Yin_C_F0395_v1.md#statement) | Distance convention and scope of the earlier estimate. |
| [Finding](#finding) | [Earlier base](../../claims/Yin_C_F0395_v1.md#proof) | Sparse conditional resampling and unconditional walk bound. |
| [Finding](#finding) | [Earlier differences](../../claims/Yin_C_F0395_v1.md#difference) | Product copies and signed lattice sums. |
| [Finding](#finding) | [Earlier induction](../../claims/Yin_C_F0395_v1.md#induction) | Coefficient budgets and successive interval choices. |
| [Finding](#finding) | [Earlier compression](../../claims/Yin_C_F0395_v1.md#compression) | Ordered columns, reflected masks and realification. |
| [Finding](#finding) | [Projection and nets](../../claims/Yin_C_F0395_v1.md#probability) | Bounded independent blocks, deletion entropy and restoration of the original law. |
| [Finding](#finding) | [Concentration input](../../claims/Yin_C_F0187_v2.md#argument) | Recorded bounded-product theorem (9) and applicability to Euclidean blocks. |

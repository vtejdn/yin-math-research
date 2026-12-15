---
author: Yin
---

# Independent review of recovery from the second singular logarithm

## Finding

At 2026-12-15T21:30 UTC an isolated Codex reviewer for Yin checked the full [candidate of 2026-12-15T21:27](../../claims/Yin_C_F0452_v1.md#decision-spaces-candidate).
The reviewer had no role in proof development and formed the findings from the statement, argument, necessary mathematical inputs and Task scope before consulting the inputs' assessments.
No development discussion, defense or prior review was used.

The argument establishes (1) for both orientations, with a separate space for each, simultaneously over the retained disks for each admissible lattice selection.
In particular the exponent at \(i=1\) uses \(\ell_2\).
For \(2\le i\le h\) the bound supplies the distance test in (3) of the projected measurements, since whenever \(\ell_i>0\) the residual on \(Y_i\) is at most \(e^{-\ell_i}\).
The space can be enlarged to dimension at least \(h\) while keeping dimension below \(N\).
This finding leaves the separate first-logarithm test and Task completion outside its scope.

### Precision and probability

The signed offsets use a fixed number of terms with polynomial coefficient bounds, so the enlarged row bound costs at most \(e^{3b^3}\) in the offsets and \(e^{4b^3}\) in the multipliers on the retained graph.
The two-line determinant there is bounded away from zero, and the one-edge formula for a strong arrow retains the extra factor \(e^{-\sigma}\) in its denominator.
Thus \(Q=e^{C b^3}\) suffices in both error recurrences.
For the graph threshold \(\tau\) in the permitted range, \(H_1=O(b^{18}\log b)\) and \(\sigma=g/(100H_0)\).
Hence \(H_1\log Q=o(\sigma)\), while \(H_0(\sigma+\log Q)=g/100+o(g)\).
The long iteration has \(H_1\sigma\ge2\tau\), and both branches meet the intermediate accuracy tests and the final \(e^{-\tau+g/5}\) tolerance including extension.
Wedge errors gain at most \(e^{O(b^3)}\), harmless before the \(g/2\) sign threshold.
The rational degrees, root and pool variable counts and common label choices are unchanged.
Only good rows enter the finite nets.
The split probabilities and the counts of missing or lost moves use no row bounds, so the source restriction, labels, allowed losses and second graph validation survive.
The analytic step uses polynomial weight ratios and the separately bounded column and basis matrices.

Here \(\tau=t-G/10\) lies in \([n/b^3,nb^2]\) for each predetermined triple.
After revealing candidates and diagonals, each further exposed edge set is determined by previous revelations.
In particular \(T\) is known after the edges touching \(A\), and \(V_0\) after those touching \(T\).
The induced eligible graph inherits the cut lower bound, and the remaining marks have their product law with the Schur correction frozen.
The bound \(n^{-20}\) concerns the mass of failure intersected with (3) in that law.
The typical lower bounds and normalization estimates are imposed only on the actual sample afterwards.
Constant labels and identical copies with no losses suffice.
The implication covers every pivot and pair at once, with the finite choices, continuous minor tests and Borel area integrals giving measurable tests.
Summing over \(n^{1/100+o(1)}\) specifications and both orientations gives a summable error, including the separate site and eligibility failures.
The auxiliary variables at each size can be sampled given the original entries, all in finite products of standard Borel spaces.
The summability argument uses only single-size laws and allows the final lattice choices to depend on the sample.

### Columns and row changes

The largest entry modulus of the exterior matrix is at least its operator norm divided by \(\binom Nj\).
The logarithmic loss is \(o(w)\), giving the pivot at a central good point.
The signed minors of orders \(N-j,N-j+1\) give (4) including the polynomial continuation through poles.
The disk of twice the radius centered at that point covers \(D\) and lies in \(D^+\) eventually.
The mean deficit of \(\log|p|\) there gives an exceptional fraction \(O(w/l)\).
On the remainder \(pI_j\) gives the lower singular bound \(e^{-l}\), so the relative residual is below \(\delta_n\).
The two normalization costs are bounded by \(e^{2b^3+\max(l,2w)}\), and the unit singular vector coordinate threshold \(ce^{-b^3}/\sqrt n\) exceeds \(e^{-l}\).
Four exceptional sets of at most \(\kappa n\) sites each and the complement of \(V_0\) fit the graph allowance.
The directional estimate uses one unit column per direction without a union over directions.

Deleting coordinate \(i\) retains on each leading exterior vector the norm of the projection of \(e_i\) onto the corresponding bottom \(j\)-space.
The product is at least \(e^{-2l}\), dominating the relative error \(e^{-G+4w}\).
The deleted block is unchanged by either alternative.
If \(A'\) denotes the volume of \(S'U_*\), then \(A'|q_i|=\|\bigwedge^{N-j}Y^{(i)}\|\) and \(A'\|q^*S'\|\le\|\bigwedge^{N-j+1}S'\|\).
Thus (3) suffices even for singular alternatives.
The vanishing \(u_i=0\) removes every changed entry off row \(i\) in the product with \(u\).
The two contributions after division by \(|q_i|\) are each at most \(e^{-t+15l}\).
Subtracting alternatives and dividing by the distinguished weight fits the margin \(G/10\).
The analytic estimate applies since \(\Omega\) has relative area tending to one, the enlargement factor is \(n^{1/400}\) and the basis exponent \(3l\) covers (4).
Transposition exchanges the directed weights and preserves the determinant and singular value tests.
The left singular vector test for the transpose also follows by conjugating a right singular vector of \(S\).

### Common spaces and subtraction

The lift on \(T\) costs no distance since \(T\subset E\), and its residual is supported on \(O\).
The initial set \(T\) includes the required diagonal sites and has size \(o(n)\).
The exterior estimate permits this sample-dependent choice.
After its common enlargement the remaining exceptional axes per pair number at most \(4\eta n\), within the removal allowance.
The dimension exponent \(1/100+\log_4 3+1/10<1\) leaves room for \(m^2\) and the common axes within \(25\eta n\).
Projection to \(O\) contracts distances and the logarithmic cost \(O(b^2)\) is \(o(G)\).
Bounded overlap turns the \(o(1/b)\) area loss into \(o(1)\) total area of dropped disks.
The further point losses are uniformly \(O(1/b+b^{-60}+mb^{-15})\) with a single pivot per index and orientation.

At a jump the lattice errors of at most \(2w\) in each logarithm preserve (2), using \(\ell_j\le nb^2/2\).
The coefficient cost \(e^l\) and the factor \(\sqrt j\) for combining columns fit (6).
The component outside \(Y_j\) is at most \(e^{-2G+4l}\), giving the inverse bound two by equal dimensions.
The strict gap makes this projection independent of basis choices even if there are ties inside the flag.
Between consecutive jumps every intervening drop is below \(2G\) by monotonicity.
After jump \(j'\), orthogonality to \(Y_{j'}\) bounds the remainder norm by its residual norm times \(e^{\ell_{j'+1}}\).
For a residual bound \(A\) the pre-subtraction norm at the next jump is therefore at most \(A e^{\ell_j+2Gd}\).
At the first step \(A=e^{-t_i}\) gives the same bound because \(t_i-\ell_j\le 2G(j-k)\).
Equation (6) therefore multiplies the residual bound by at most \(3e^{4l+2Gd}\), with total \(d\le m\).
In the distance estimate the factor \(e^{\ell_j}\) cancels and \(\ell_j/b\le t_i/b\).
The endpoint \(\ell_{m+1}\le nb^2/(m+1)\) controls the final interval and the case without a jump.
Since \(mG=o(n/b^2)\), the sum including the last remainder has precisely the asserted precision.

The fixed project inputs below cover the substantive source uses.
I checked their applicability and the proof steps affected by the changed row bounds and precision, accepting unchanged project results at their stated scopes.
I found no missing substantive source for the new argument.
This review does not recertify the earlier results' entire dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Recovery statement](../../claims/Yin_C_F0452_v1.md#statement) | Both flags, every ordered basis, disk and selection quantifiers and the second-logarithm floor. |
| [Finding](#finding) | [Full argument](../../claims/Yin_C_F0452_v1.md#proof) | Entire proof beginning with the larger row bounds and both recovery recurrences. |
| [Finding](#finding) | [Pivot tests](../../claims/Yin_C_F0452_v1.md#pivot) | Exposure, unconditional failure costs, uniformity, adjugates, area and normalization. |
| [Finding](#finding) | [Row changes](../../claims/Yin_C_F0452_v1.md#row) | Exterior volumes, cancellation and analytic compression for each orientation. |
| [Finding](#finding) | [Common spaces](../../claims/Yin_C_F0452_v1.md#common) | Lifts, dimensions, area, jump selection, subtraction and endpoints. |
| [Finding](#finding) | [Schur model](../../claims/Yin_C_F0451_v1.md#statement) | Common sites, conventions and integrated bound for the total negative logarithm. |
| [Finding](#finding) | [Disk tests](../../claims/Yin_C_F0451_v1.md#disks) | Cover, lattice range and cardinality, enlargement, levels and losses. |
| [Finding](#finding) | [Projected measurements](../../claims/Yin_C_F0448_v1.md#statement) | Higher-index test as intended use and distinction from the first-index requirement. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar linear setting and arbitrary couplings only. |
| [Finding](#finding) | [Graph estimate](../../claims/Yin_C_F0449_v1.md#statement) | Fixed threshold and uniform constants, labels and allowed losses. |
| [Finding](#finding) | [Analytic estimate](../../claims/Yin_C_F0449_v1.md#analytic) | Test copies, holomorphic inputs, dimensions and exponent. |
| [Finding](#finding) | [Iterations](../../claims/Yin_C_F0449_v1.md#proof) | Strong and weak branches with enlarged one-step costs. |
| [Finding](#finding) | [Intersection formulas](../../claims/Yin_C_F0429_v1.md#formulas) | Determinants, multiplier bounds and required input errors. |
| [Finding](#finding) | [Sign count](../../claims/Yin_C_F0449_v1.md#count) | Threshold margins and unchanged degrees, variable counts and validation. |
| [Finding](#finding) | [Ordinary normalization](../../claims/Yin_C_F0450_v1.md#statement) | Site selection, one-vector lower tests, pairs and orientations with empty forcing set. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Product law on eligible edges, polynomial weights and uniform cuts. |
| [Finding](#finding) | [Event argument](../../claims/Yin_C_F0435_v1.md#marks) | Conditional finite-family use with fixed Schur correction. |
| [Finding](#finding) | [Adjugate columns](../../claims/Yin_C_F0435_v1.md#pivot) | Signed minor identities and common pivot. |
| [Finding](#finding) | [Projected volumes](../../claims/Yin_C_F0435_v1.md#row) | Deletion and volume inequalities for each star alternative. |
| [Finding](#finding) | [Exterior rows](../../claims/Yin_C_F0434_v1.md#random) | Uniform enlargement from the actual initial set. |
| [Finding](#finding) | [Removal](../../claims/Yin_C_F0434_v1.md#statement) | Per-family error and dimension bounds with unbounded lifts. |
| [Finding](#finding) | [Source graph](../../claims/Yin_C_F0438_v1.md#graph) | Retained graph geometry and the fixed nets on good rows. |
| [Finding](#finding) | [Move convention](../../claims/Yin_C_F0430_v1.md#statement) | Distinguished edge, signed lists and offsets. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within a size, active colors and normalized Lindeberg and diagonal conditions. |

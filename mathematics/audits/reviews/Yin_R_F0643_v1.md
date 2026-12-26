---
author: Yin
---

# Fixed rank for common perturbations of repeated strict factors

## Finding

At 2026-12-26T17:35 UTC I completed an initial independent review for Yin of the [statement](../../claims/Yin_C_F0639_v1.md#statement) and [entire argument](../../claims/Yin_C_F0639_v1.md#argument) in the 2026-12-26T17:18 candidate.
I worked in a separate agent context without participating in the proof, using the fixed candidate, its indicated inputs and necessary linked definitions and source facts.
I received no development account, defense or earlier review conclusions.

**Verdict.** The argument establishes (1), the common determinant comparison at rank \(M(d_0-1)\) per type, its centered criterion and the fixed number of successive tests.
I found no mathematical gap requiring repair at this scope.
This is a reduction of the [Moore–Penrose part of Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The oscillation of the remaining joint test still needs to be settled before this route can establish weak convergence for general regularized evaluations.

### Matrix criterion and two configurations

For the common restriction in (2), truncating the coefficient sublevel set by a ball gives a basis with replacement coefficients bounded by two.
Intersecting the minimizing right spaces and taking a limit of the projections works in operator norm, including on the zero set by rescaling.
The total rank lost is at most \(\sum_{a,b}m_a m_b^2(\nu-1)\), within \(M^4\nu\).
Testing the restricted blocks on unit vectors and using a basis of maximal volume bounds the conjugated block norm by a dimension constant times the largest conjugated coefficient matrix norm.

If the positive series diverges, a normalized subsequential limit gives \(\Phi(G)\ge uG\).
Its square roots form an admissible tuple even when some \(G_a\) have kernels.
For the row in (2), the \(k\)-th column test on type \(b\) restricts that very operator to one input copy.
The common restriction thus bounds each entry of \(r A_{abj}G_b^{1/2}\) by \(2m_a m_b H\), regardless of the size of \(r\).
This forces \(u\le C_M H^2\).
Above that threshold the series gives \(G\ge I\) and \(A_{abj}G_b A_{abj}^*\le uG_a\).
Conjugation and passage down to the threshold give the stated infimum, even for \(H=0\).

In (3) the prescribed physical complement removes the middle kernel filling and the outer kernel components.
The auxiliary homogeneous variables can supply the correction in \(V_0^{p'}\), conjugated for the transpose.
In particular the uncorrected active transpose output, transposed back and multiplied on the right by \(P_Y\), gives \(G_{\rm L}^{\mathsf T}\mathcal B\).
For equal dimension labels the two projections for a given side have the same kernel, so \(P_1P_2=P_1\) and \(P_2P_1=P_2\).
In (4) the products reduce using \(P_{X,2}^*P_{X,1}^*=P_{X,1}^*\) and \(P_{Y,2}P_{Y,1}=P_{Y,2}\).
No equality of the moving \(V_0\)'s is needed.
The common Gaussian cuts have polynomial projection norms on the original samples by the square column distance estimate, including the trivial cut at dimension zero.
After solving the original middle equations, the resolvent of \(R\) is the only sample-dependent inverse needing a level denominator.
Multiplication by \(\Delta\) therefore gives the stated degree bound.

### Uniform interpolation on the left

The complementary forward square in the inverse compression differs by rank \(o(n)\) and \(o(n)\) extra axes from the triangular constant part.
Each constant diagonal factor has free kernel zero by strict expansion and hence nullity \(o(n)\) by the weak singular laws.
The free assertion is the part used from the fixed-law theorem.
The same nullity bound follows for \(\mathcal B\) by the complementary kernel identity and the two oblique cuts.
For fixed data and level this leaves at least \(\lfloor n/2\rfloor\) singular directions on every unit multiplicity vector of a type, with positive minimum stretch on that many directions by compactness.
The Gaussian small ball exponent exceeds the combined real dimensions of both unit spheres in the net argument.
This gives the simultaneous rank assertion almost everywhere without needing a deterministic lower bound on that stretch.

The drift calculation on the stacked columns of the selector gives (7) with the same channel maps on all probes.
Indeed a row vanishing on all the noise images of the invariant span kills the drift on words containing a noise generator, and the selector itself is such a sum fixing the starting columns.
For a row \(\ell\), multiplying the trace row by \(C E^{\rm common}_{i_a j}\) survives all the quotient steps since these operators lie in every power of the noise ideal.
Contracting the resulting site values with the corresponding column of \(P_Y\) gives \(\ell C u_{a,l}\) up to the fixed nonzero pairing scalar.
The column norm costs a polynomial.
For the upper vector test the reserved interval can be omitted and the Gaussian right sides supplied by independent colors on the first \(s\) omitted sites.
In the exterior recurrence the terms from \(T\) enter as free inputs.
The extra Gaussian columns vanish on the reserved interval in the first range, and masking deletes \(o(n)\) rows of the Gaussian test in the second.
Starting at index zero costs \(e^{O((\log n)^2)}\).
Thus small scalar values on \(n/3\) sites would contradict a positive maximum in (8) at the indicated scale, using (7) also for the drift.

The two successive determinant choices bound every row of \(D_i^{-1}\) on the weighted source columns by \(O(\sqrt n)\).
Failure of (6) makes the corresponding weighted responses at that site at most \(O(\sqrt n)e^{-200(\log n)^3}\).
For one pair \(a,k\) there are \(d_1+2\) inverse rows giving the identity on the selected target vectors by the exact copy pairing.
These vectors can start the local basis even if they have very large norms.
The correction to enforce (9) is small in their coefficients.

After selecting the cross columns by (8) and deleting sparse directions, the complementary equations kill all target coefficients, drift included.
Deleting the outside columns costs at most \(bD(\lvert T\rvert+\lvert J_1\rvert)\) ranks besides the full nullity.
The free omitted and Gaussian columns cost \(o(n)\) variables.
The pivot denominator uses only common parameters and has degree \(O(n)\).
The \(d_1\) entries of the site's tuple together with one reciprocal determinant replace \(d_1+2\) solved coordinates.
The remaining dependence on old variables has bounded degree independent of interpolation degree, with no conjugates of these variables.
This last distinction matters because the weighted cardinal polynomial uses a complex square in its evaluation variable.
Its weights may use conjugates of the cross and target lists.
The derivative bounds for the interpolation determinant control the mixed principal minors and hence the scaled cycle products used to form those weights.
The error \(e^{-64(\log n)^3}\) is smaller than the required \(e^{-32(\log n)^3}\).

The old variable count saves at least \(3\tau n/4\) in the coefficient of \(\log L\), whereas discarding rows and separating the words loses at most \(3\delta bD n\).
Taking \(3\delta bD<\tau/4\), then large fixed \(L\), then a small cross fraction pays for the conjugated lists and the fixed exponential number of choices.
The positive fraction in the two fresh row counts can be chosen after the cross fraction.
The simultaneous table estimate permits the lists to depend on the fresh rows.
Freezing the Gaussian data and taking a union over site sets leaves the original product law on each tested rectangle.
This proves (6) with a single good set of sites for all tuples, including site-dependent choices witnessing failure.

### Varying subspaces and several colors

On the first grid the \(t\) scaled adjugate columns from one regular point span every successful direction at any other regular point of the same small disk.
The appended rows ensure invertibility even with zero differences.
The determinant ratio costs at most \(e^{h_0}\) in the coordinates, while maximality and the oscillation of \(Z_0\operatorname{adj}H\) control all residuals on the enlargement.
The direction count is at most \(2t n b_n/a_0\), covered by \(\kappa_p\delta_p n b_n\) by choosing \(L_p\) after \(k_p\).
One violating marked pair costs at most one disjoint test.
For each dimension \(d\) it suffices to keep the first \(d+1\) packets in each such test.
The first-component version uses the reciprocal of \((Z^{-1})_{11}\) as the minimum quadratic form.
The invertible matrix \((T^*B_l^*B_l T)^{1/2}\) implements exactly the restricted norm, and \(T\) preserves the prescribed component.
Simultaneity in the leaf matrices thus permits a new subspace at each point.

On the second grid the maximal stack \(B_*\) bounds \(\|B_*y\|\) and every transition \(H_l^{-1}B_*^{-1}\).
There are \(O_t(N^{t^2+t})\) numerator and denominator tests, within the oscillation allowance by the choice of \(\chi\).
Comparing at regular points costs at most \(e^{2g}\) in the transitions.
Consequently the same \(y\) works after the leaf set is enlarged and one admissible basis per leaf is fixed.
Grouping by these bases gives dimension at most \(tN^t n^\xi\) and absorbs the coefficient and Euclidean norm factors within \(30g\).
The two grids and stack choices cost \(O(n^{5\lambda_0})\) possibilities.
A single pair is specified by the leaves, their classes and their ordered menu choices, of polynomial count per leaf.
This gives \(\exp(O(n\log n))\) individual pairs before the probes, even though the selected list can depend on them.

The eligible cuts allow a common positive fraction of centers with enough neighbors of every chosen color.
After the prescribed exposure the remaining marks are independent.
Conditioning on degrees and outside positions gives a product of uniform injections with disjoint color alphabets.
The loss in the lower count of failing words for one label stays bounded in the exponent.
In the word construction the number of packets of a part is multiplied by a fixed color count, affecting subsequent length choices only.
The record estimate for the common pool applies to the combined distinct symbols.
The one-color sampling events can be intersected, including the union over possible pools, before selecting any successful subfamilies.
Positivity on the fixed chart and integration over the bounded number of alternatives per group suffice to obtain simultaneous pointwise successes off vanishing area.

The \(D+b\) row constraints leave at least \(D+1\) dimensions for \(R_0\).
They kill the reflected changes and the original value in (4).
The remaining term uses only the alternative member's bound in (6).
A common detecting functional exists by the finite Gaussian test.
The positive minimum in the rank assertion, over unit rows and normalized tuples at a retained point, justifies the common norm cutoff after the extra area loss.
Appending \(\epsilon\rho\) preserves the affine differences and bounds the minimizing row.
If every part had a violating choice, the cube of those choices from the maximizing base would contradict the derivative bound on the determinant of order at most \(D\).
The projected range has dimension at most \(D\), so an annihilating column can be supported on the original \(D+1\) coordinates.
On subtracting alternatives of the same packet, only its color remains.
Division by its distinguished weight costs at most \(3n\), and some functional (11) has modulus at least \(1/\sqrt{Mh}\).
This gives a witness in \(S(U)\) for the original raw data.
The height correction and the initial tolerance cost at most \(2w=o(g)\) together.
The \(O(n^{1/100})\) height disks give the list length in (12), and the area saving survives the polylogarithmic number of probes.

### Recovery with unbounded coefficients

For a fixed level and frozen families the filter has norm at most one and satisfies \(\|Fx\|\le\|Ax\|/(2H)\).
Entry comparisons at mesh \(e^{-2g}\) have degree \(O(n)\) and yield at most \(\exp(4p_n g)\) boxes by the polynomial sign bound, including ties by small translates.
The operator error is at most \(e^{-g}\).
For a representative with \(d\)-th singular values at least \(1/3\), the probability of image norms at most \(e^{-g/2}\) on \(m\) independent Gaussian vectors is bounded by \((9n e^{-g})^{dm}\).
With \(d=h_n\) and one vector this absorbs the individual pair count and all probes since \(g h_n\ge n(\log n)^3\).
Thus (14) applies to any selected witness.

Removing also the component in \(V\) costs at most \(\dim V\) more dimensions in the source.
On a sparse input in the resulting space \(\mathscr D\), omit its support in the upper vector test, keeping a fixed fraction of \(J_0\).
The sparse forcing misses the reserved rows, and above \(m_n\) the extra sites fit in the exterior estimate since \(H_n+1=o(m_n)\).
The recurrence on all of \(O\) now gives (17).
For a channel with \(cn\) singular directions above \(c\), the coordinate selection loses at most the factor \(\binom n{H_n+1}^{1/2}/c=e^{o(g)}\).
The selected span in that channel intersects \(\mathscr D\) nontrivially.
Applying this first to projection off \(\mathcal J\) bounds the terminal forcing by \(e^{57g}\).

Substitution in the upper triangular equations leaves the observed polynomial \(P_\theta\), terms through \(x_1\) bounded by (17) times a polynomial in \(n\), and errors in \(\mathcal J_1\) of dimension \(o(n)\).
This gives (18).
For unit coefficient polynomials, free injectivity and weak convergence give a lower singular threshold outside \(\eta n/4\) directions for each fixed polynomial.
Deleting the high right singular spaces of the finitely many words costs \(o(n)\) dimensions and gives operator norm continuity on the remaining space.
A deterministic finite cover then gives a uniform threshold with loss at most \(\eta n/3\).
The rank changes from restriction to \(O\), omission of further inputs and projection off \(\mathcal J_1\) are \(o(n)\).
Even losing \(n-\lvert J_0\rvert\) output directions leaves a positive fraction.
Applying the coordinate selection again to each normalized nonzero entry bounds the coefficients of \(P_\theta\) by \(e^{59g}\).

The subtracted upper solution can itself be unbounded.
Its observed contribution costs at most \(e^{60g}\|f\|\), and the active target rows all factor through the unchanged last quotient.
On omitting \(T\cup A_{\rm res}\), the contributions of the newly omitted coordinates belong to the free column ranges.
The minimal system has full minimal pair by lifting, so recovery applies with exponent \(1/10\).
Taking constant channel units and applying \(P_X^*\) preserves the common small dimension allowance up to fixed factors and gives (15).
For every candidate pair this construction uses only data available before drawing the right probes.

### The projection chosen with the probes and the final passage

The selected spaces beyond the common part cost \(O(k_n n^{0.18})=o(n)\).
For a fixed type occurring at least \(k_n/\lvert\mathcal A\rvert\) times, the basis choice in (22) uses at most \(t\) pairs, so there are still only \(\exp(O(n\log n))\) possible sums \(E_\circ\).
The linear combinations of rank-\((h_n-1)\) approximants have rank below \(t h_n\).
The common restriction argument on the adjoints gives a space \(L\) of dimension at most \(t^2h_n\) fixed for each such sum at the tested level.
The Gram matrix identity on \(L\) incorporates the remaining projection by one matrix \(R\).
The approximation error \(2t^2e^{130g}\), even multiplied by the probe norm bound \(n\), fits both margins in the test at \(e^{145g}\).

Allowing arbitrary \(R\) and unrelated coefficients for \(m_I=\lvert\mathcal I\rvert\) probes gives
\[
  4p_n-\nu m_I/2\le -(42t+50)m_I+8t^4 h_n^2 .
\]
Here \(h_n^2=o(k_n)\) and \(k_n g/(n\log n)\to\infty\).
This pays for all sums, types and index sets with summable failure.
It avoids conditioning on the observed list or on \(E_*\) and proves (21) simultaneously in the original weights.

Restricting to the input singled out by (11) gives (2) with row norm against \(U_a\) at least one.
On the final physical complements the input projection and the projection on output test vectors act as identities.
All further common compressions intertwine the multiplicity actions.
Thus \(C_M e^{150g}<e^{151g}\) gives (1).
The finite tests permit measurable choices, and the area tests use integration followed by a finite list choice.
The two probability bounds at a level give summable failures at area threshold \(n^{-2}\).
For each finite stage of the exhaustion the eventual area and dimension bounds allow deterministic starting sizes with summable stage failures.
Taking the sums of the spaces for the retained compact pieces yields a single level-independent sequence of dimension \(o(n)\) on the auxiliary extension, with no independence assumption across sizes.

Eventually \(L_n\ge M(d_0-1)\), and the rank comparison costs at most \(M L_n(151g+\log 6)=o(n)\) in logarithms.
The earlier logarithmic cutoff and ordinary singular tail bounds persist for the enlarged common spaces by pathwise restriction.
Multiplication of either maximum by the absolute forward determinant gives a norm of a nonzero vector of algebraic expressions of degree \(O(n)\), using the space of restrictions to the admissible perturbations.
The centered exponential bounds and convergence in area therefore give convergence of the normalized difference in all finite local powers with the maximum over sheets.
This preserves the comparison with \(m U_\mu\) and the unit disk centering criterion.
The successive argument uses fresh draws after fixing the spaces and now has only a fixed number of additions.
The strictly upper spike remains strictly upper after a common compression, consistent with this conclusion.

### Source scope

I checked the fixed project inputs at the uses below and found no outstanding source issue in the new argument.
For the finite real tests I used the recorded statement of [Coste, Theorem 2.6, October 2002 text, p. 28](../literature/Cos00/readme.md#ordered-real-field) through the cited convention.
Real and imaginary coordinates and cleared nonzero denominators give first-order tests with numerical parameters, and a point in a nonempty fiber can be chosen one coordinate at a time from its points and intervals.
I did not re-audit the original source proof, the transitive proofs of all earlier Claims or the full Task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0639_v1.md#statement) | Full scope of (1), the common fixed rank, the potential comparison and the open oscillation problem. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0639_v1.md#argument) | Entire argument from the singular weight criterion through the successive tests. |
| [Finding](#finding) | [Left tests](../../claims/Yin_C_F0639_v1.md#left) | Uniformity over weights, drift, target correction and interpolation count. |
| [Finding](#finding) | [Restricted observations](../../claims/Yin_C_F0639_v1.md#subspaces) | First component constraint and arbitrary subspaces with common lists. |
| [Finding](#finding) | [Common comparison](../../claims/Yin_C_F0639_v1.md#grid) | Color exposure, labels, bilinear changes, normalization and (12). |
| [Finding](#finding) | [Filter estimate](../../claims/Yin_C_F0639_v1.md#transfer) | Probability and parameter bounds in both applications. |
| [Finding](#finding) | [Source terms](../../claims/Yin_C_F0639_v1.md#forcing) | Sparse estimates, polynomial contribution and recovery for all inputs. |
| [Finding](#finding) | [Joint probe estimate](../../claims/Yin_C_F0639_v1.md#many) | Choice of the projection after the probes and (19)–(22). |
| [Finding](#finding) | [Fixed rank](../../claims/Yin_C_F0639_v1.md#return) | Exhaustion, rank comparison, centering and successive additions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of regularized rational evaluations only. |
| [Finding](#finding) | [Joint logarithmic cutoff](../../claims/Yin_C_F0632_v1.md#statement) | Array, coupling, flag, spaces, similarities and previous cutoff. |
| [Finding](#finding) | [Common determinant](../../claims/Yin_C_F0628_v1.md#statement) | Completed matrix, common widths and comparison with the Brown potential. |
| [Finding](#finding) | [Product of choices](../../claims/Yin_C_F0625_v1.md#cube) | Maximal nuisance volume and the contradiction using one change per part. |
| [Finding](#finding) | [Common restriction](../../claims/Yin_C_F0632_v1.md#balance) | Truncated sublevel bases and limits of intersections in (5). |
| [Finding](#finding) | [Positive conjugation](../../claims/Yin_C_F0127_v1.md#a-positive-stability-certificate-on-the-full-hermitization) | Related calculation only. The finite positive map argument is local. |
| [Finding](#finding) | [Enlarged equations](../../claims/Yin_C_F0632_v1.md#sources) | Deterministic stages, auxiliary kernel images, equations (7) and extraction (8). |
| [Finding](#finding) | [Gaussian cuts](../../claims/Yin_C_F0624_v1.md#pencil) | Square transversality and polynomial projection norms. |
| [Finding](#finding) | [Common pairing](../../claims/Yin_C_F0628_v1.md#units) | Exact repeated coefficient in (13) and transpose algebra. |
| [Finding](#finding) | [Fresh rows](../../claims/Yin_C_F0626_v1.md#fresh) | Two count conditions, derivative estimates and interpolation nodes. |
| [Finding](#finding) | [Free matrix assertion](../../claims/Yin_C_F0385_v15.md#statement) | Free finiteness for constant strict factors only. |
| [Finding](#finding) | [Weak singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Almost sure fixed polynomial limits under both array conditions. |
| [Finding](#finding) | [Scalar observation](../../claims/Yin_C_F0632_v1.md#observations) | Common units on the enlarged tuple and quotient coordinates in (13). |
| [Finding](#finding) | [Drift](../../claims/Yin_C_F0626_v1.md#algebra) | Invariant span proof of (4) applied to selector columns. |
| [Finding](#finding) | [Masked columns](../../claims/Yin_C_F0625_v1.md#oblique) | Single column test with the reserved interval and omitted coordinates. |
| [Finding](#finding) | [Exterior tests](../../claims/Yin_C_F0623_v1.md#spread) | The two ranges, recurrence (15) and vector estimate (18). |
| [Finding](#finding) | [Cross columns](../../claims/Yin_C_F0626_v1.md#rectangle) | Sampling, sparse deletions, complementary equations and directional errors. |
| [Finding](#finding) | [Adaptive tables](../../claims/Yin_C_F0626_v1.md#adaptive) | Uniformity over the cross and derivative lists. |
| [Finding](#finding) | [Cardinal polynomials](../../claims/Yin_C_F0626_v1.md#weights) | Mixed derivatives, cycle products, weights and holomorphic evaluation. |
| [Finding](#finding) | [Word count](../../claims/Yin_C_F0626_v1.md#rank) | Hamming separation, discrete choices and the two log rank bounds. |
| [Finding](#finding) | [Loss scale](../../claims/Yin_C_F0626_v1.md#precision) | Exponents for the derivative and directional error tests. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0501_v1.md#statement) | Choices of menus and groups and the disk coverage objective. |
| [Finding](#finding) | [Component normalization](../../claims/Yin_C_F0625_v1.md#direction) | First diagonal cofactor and the common normalized direction. |
| [Finding](#finding) | [Sampling events](../../claims/Yin_C_F0501_v1.md#events) | Union over pools, threshold choice and disjoint packet positions. |
| [Finding](#finding) | [Direction sampling](../../claims/Yin_C_F0499_v1.md#statement) | Simultaneous tests with several directions per group. |
| [Finding](#finding) | [Disjoint tests](../../claims/Yin_C_F0498_v1.md#statement) | All invertible leaf matrices and the unused position argument. |
| [Finding](#finding) | [First grid](../../claims/Yin_C_F0501_v1.md#regular) | Regularity of fixed degree expressions for each group. |
| [Finding](#finding) | [Fixed observation sets](../../claims/Yin_C_F0500_v1.md#statement) | Short list hypotheses and fixed sublists. |
| [Finding](#finding) | [Second grid](../../claims/Yin_C_F0500_v1.md#oscillation) | Relative control of all nonzero numerators and denominators. |
| [Finding](#finding) | [Leaf grouping](../../claims/Yin_C_F0500_v1.md#space) | Common coefficients and the dimension and error bounds. |
| [Finding](#finding) | [Candidates](../../claims/Yin_C_F0441_v1.md#statement) | Common marking probability, eligible cuts and distinguished weights. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0504_v1.md#application) | Independence of unexposed interior marks. |
| [Finding](#finding) | [Ordered grids](../../claims/Yin_C_F0497_v1.md#statement) | Permitted choices, label count and order of packet parameters. |
| [Finding](#finding) | [Signed ratios](../../claims/Yin_C_F0503_v1.md#grids) | Menus and simultaneous degree bounds. |
| [Finding](#finding) | [Word distribution](../../claims/Yin_C_F0497_v1.md#fiber) | Disjoint alphabets and fixed record probabilities with several colors. |
| [Finding](#finding) | [Common base](../../claims/Yin_C_F0497_v1.md#base) | Label loss and union over groups. |
| [Finding](#finding) | [Record pool](../../claims/Yin_C_F0497_v1.md#pool) | One set of leaves for the combined records. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0623_v1.md#row) | Nuisance elimination in (5) with the added constant component. |
| [Finding](#finding) | [Height disks](../../claims/Yin_C_F0504_v1.md#heights) | Area loss for the characteristic determinant. |
| [Finding](#finding) | [Rational filter](../../claims/Yin_C_F0632_v1.md#transfer) | Bounded singular filter and approximation by an entry grid. |
| [Finding](#finding) | [Sign count](../../claims/Yin_C_F0409_v2.md#signs) | Dependence on the real parameter count in (2). |
| [Finding](#finding) | [Minimal recovery](../../claims/Yin_C_F0622_v1.md#statement) | Free inputs on omitted columns, common space and cost per observation space. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_F0622_v1.md#reconstruct) | Triangular kernel removal, residuals and independence of level. |
| [Finding](#finding) | [Ordinary norm](../../claims/Yin_C_F0495_v1.md#exterior) | Polynomial bound for the restricted arrays. |
| [Finding](#finding) | [Free scalar assertion](../../claims/Yin_C_F0385_v15.md#scalar) | Injectivity of a nonzero polynomial including nonzero constants. |
| [Finding](#finding) | [Finite real tests](../../claims/Yin_C_F0583_v1.md#convention) | Quantifiers and measurable selection at each fixed size. |
| [Finding](#finding) | [Exhaustion](../../claims/Yin_C_F0507_v1.md#columns) | Decreasing losses and common enlarged spaces. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_F0632_v1.md#rank) | Rank reduction (3) for the infimum over similarities. |
| [Finding](#finding) | [Combining cutoffs](../../claims/Yin_C_F0632_v1.md#assembly) | Passage from admissible widths to logarithmic rank and then fixed rank. |
| [Finding](#finding) | [Area convergence](../../claims/Yin_C_F0506_v1.md#limit) | Uniform centered exponential control and finite local powers. |
| [Finding](#finding) | [Successive tests](../../claims/Yin_C_F0632_v1.md#bounded) | Formula (24) with a fixed number of independent additions. |
| [Finding](#finding) | [Repeated spike](../../claims/Yin_C_F0628_v1.md#example) | Triangular cancellation after common compression. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Definition of the reserved interval, schedule and allowed exterior sets. |
| [Finding](#finding) | [Middle inverse](../../claims/Yin_C_F0628_v1.md#middle) | Extraction under triangular changes and the unitary kernel filling. |
| [Finding](#finding) | [Trace quotients](../../claims/Yin_C_F0623_v1.md#active) | Survival of words with sufficiently many noise letters. |
| [Finding](#finding) | [Old variables](../../claims/Yin_C_F0626_v1.md#variables) | Pivot parameter count and common rational denominator. |
| [Finding](#finding) | [Scalar concentration](../../claims/Yin_C_F0398_v1.md#proof) | Good rows and the translated small ball estimate (6). |
| [Finding](#finding) | [Boolean derivative](../../claims/Yin_C_F0570_v1.md#statement) | Degree and deletion hypotheses without quadratic terms. |
| [Finding](#finding) | [Finite vector estimate](../../claims/Yin_C_F0494_v1.md#statement) | Positive site fraction and the two output components. |
| [Finding](#finding) | [Free omitted inputs](../../claims/Yin_C_F0495_v1.md#omissions) | Simultaneity in the omitted sets and arbitrary column coefficients. |
| [Finding](#finding) | [Ordinary products](../../claims/Yin_C_F0627_v1.md#ordinary) | Pathwise tail comparison under further restriction. |
| [Finding](#finding) | [Potential](../../claims/Yin_C_F0628_v1.md#joint) | Normalization and algebraic expression degree for the maxima. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_F0628_v1.md#random) | Applicability of (10) at fixed rank. |

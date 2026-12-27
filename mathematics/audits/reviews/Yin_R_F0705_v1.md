---
author: Yin
---

# Adaptive diagonal corrections and conditional changes of entries

## Finding

At 2026-12-27T06:26 UTC a separate agent for Yin independently checked the full statement and argument of [the finite diagonal test](../../claims/Yin_C_F0701_v1.md#statement) as fixed in the [candidate decision](../../claims/Yin_C_F0701_v1.md#decision-finite-diagonals-candidate).
The reviewer took no part in developing the proof and received only the fixed candidate, the indicated inputs and rules, without development discussions, defenses or prior findings.

**Verdict.** The equivalence and the conditional reduction hold at the stated fixed \(g,h\), with the coordinate omissions in the compression understood as orthogonality to the omitted axes, as in the cited scalar construction.
There is no outstanding mathematical step for this reading.
The distinction between orthogonality and trivial intersection is material and is made explicit below.
The reduction leaves the convergence of the particular statistic to be proved and supplies no completion finding for the singular problem.

### Deterministic signs and off-diagonal medians

Changing a whole upper row group changes a defect only on a row and a column.
Comparing at the same diagonal correction in each direction shows that the normalized minimum changes by at most \(2/n\), even if all the minimizing labels move.
The bounded differences estimate gives a two-sided tail at most \(2\exp(-nu^2/2)\) at deviation \(u\).
The difference between the random minimum of maxima and the minimum of maxima of the individual expectations is bounded by the largest individual deviation over the \(2g\) letter and sign pairs.
Thus the deterministic optimum tends to zero and a deterministic optimizer works.
For positive sign, transposition cancels every real diagonal correction in the antisymmetric part, at a rank cost of at most a factor two.

For a fixed selected sign, suppose the deletion cost for copy differences is at least \(\epsilon n\).
The probability of finding a set of at most \(2\gamma n\) vertices covering all differing pairs is bounded by
\[
  \exp(-(\epsilon-2\gamma)n)
  \sum_{s\le 2\gamma n}\binom ns .
\]
This is exponentially small for sufficiently small fixed \(\gamma>0\).
The endpoints of a maximal matching cover the graph, so at least \(\gamma n\) disjoint pairs are available outside this exceptional event.
Conditioning on the two copies and selecting the matching before the fair bits preserves the independent bits on these pairs.
The matched row and column lists are disjoint, excluding every diagonal correction and the reflected copies of the free entries.
Given a rank \(k\) pivot location, specify the at most \(2k\) bits indexed by the union of its row and column indices.
The entries in all those rows and columns are then known, so vanishing of the Schur complement determines the other bits uniquely if a completion exists.
At rank zero all entries must vanish.
Writing \(H\) for binary entropy with natural logarithms, the exponent in the fraction of admissible choices is at most
\[
 n\big(2H(\beta)+2\beta\log 2-\gamma\log 2+o(1)\big)<0
\]
for a sufficiently small fixed \(\beta>0\).
The sampled square would therefore have rank above \(\beta n\) with probability tending to one, contradicting (1) even for a correction selected from the full sample.

For any median on the specified line, conditional on a value strictly on either side, the independent copy lies on the opposite closed side with probability at least \(1/2\).
This gives (2) after taking the union of the minimizing deletion sets and covers atoms and nonunique medians.
If the sum of the failure probabilities outside that union is \(\mu_n=o(n)\), the probability of more than \((e-1)\mu_n+3\log n\) failures is at most \(n^{-3}\).
Each failure contributes at most two endpoints.
The bound \(2|T_*|+|P_*|\) for the rank of the replacement error follows by first removing the rows and columns in \(T_*\), then restricting the remaining error to \(P_*\times P_*\).

### Labels, large classes and conditioning

For the median matrix with its actual diagonal, the normalized optimum now tends to zero in expectation by boundedness.
Changing one independent diagonal variable costs at most one unit of rank, so concentration gives summable tails at each positive fixed normalized tolerance.
These estimates and the endpoint bound hold in every coupling by the first Borel–Cantelli lemma.
Conversely adding the same replacement error to (3) gives an admissible test in (1) whenever each letter has at most \(h\) values.

For each label map the optimal rank is attained because possible ranks are a nonempty finite set.
The minimizing parameter set is closed by the minor conditions, so a least norm exists and the successive coordinate minima on that compact norm level give a unique vector.
These finite comparisons and the test for the first optimal map are first-order real conditions, using real and imaginary parts of minors.
Projections of the resulting graph onto the inputs with a coordinate constrained by any real threshold are semialgebraic, which gives Borel measurability.
I checked the statement of [Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field) in the October 2002 text, printed p. 28, PDF p. 29, and accept it for this application without auditing its proof.
The joint labels are tuples of the individual labels, so each letter still has at most \(h\) values.
No optimal label for the original unmodified sample has to be retained.

The expected count of discarded upper entries in a letter is at most \((n-1)\Lambda^{\rm off}_{j,n}(1)/2=o(n)\).
The diagonal condition controls the sum of the expectations of \(\min(|W_{j,ii}|^2,1)\), including the discarded sites.
Exponential Markov bounds for the independent variables in \([0,1]\) give both sublinear deletion counts and a sublinear truncated diagonal sum of squares almost surely.
The retained upper squared moduli have total mean at most \((n-1)/2\), yielding the stated \(O(n)\) squared Hilbert–Schmidt bound after reflection and the defect operation.
This argument needs no moment bound on an untruncated diagonal spike.

Let \(q_n=o(n)\) bound the rank of the truncated defect minus the chosen correction, using (3), the replacement error and the deletions.
For every class of size at least \(\delta n\) with constant correction \(v=(\sigma_j-1)t_{a,j}\), the Hermitian principal block has at most \(q_n\) eigenvalues different from \(v\).
Consequently
\[
 (\delta n-q_n)|v|
 \le \sum_i |(X_j^0)_{ii}|+\sqrt{q_n}\,\|X_j^0\|_{\rm HS}=o(n).
\]
The right side is common to all these blocks.
This proves the simultaneous subsequence assertion, with zero shifts already chosen for positive signs.
Although truncation uses the full sample, the conclusion about the selected shifts and proportions depends only on the diagonals.

Use the product across sizes solely to evaluate one-size probabilities.
For almost every diagonal path the empirical truncated diagonal second moment tends to zero, the rank bound holds and the preceding simultaneous assertion applies.
The conditional strict upper laws are unchanged on these paths.
For each fixed path and each subsequence, finiteness of the sign lists and compactness of the simplex provide a further subsequence with constant signs and convergent proportions.
Reassigning the vanishing classes to a retained class costs rank \(o(n)\) and preserves the per-letter cap.
Zeroing shifts on omitted sites need not preserve that cap if zero is a new value.
For a use requiring the cap one can always use the reassignment in the proof.
For each fixed error tolerance, the conditional failure probabilities are numbers in \([0,1]\).
If every subsequence has such a further subsequence on which they vanish, the entire sequence vanishes on that path.
Dominated convergence applies to the original measurable probabilities, independently of any choice of further subsequences.
This yields neither a path-independent rate nor an almost sure transfer for general statistics across couplings.

### Retained changes and compression

Once the diagonal path is fixed, the class projections, the additional omissions and the ranges of the \(C_j\) and their conjugates are deterministic for the off-diagonal arrays.
The output spaces have sublinear dimension and endpoint membership in an initial interval is detectable on the incident edges.
These are the relevant auxiliary data conditions for the [output spaces](../../claims/Yin_C_F0419_v1.md#statement) and [ordinary preparation](../../claims/Yin_C_F0545_v1.md#sites) in the scalar proof.
For the marked letter, the probability of choosing a failing candidate at an eligible pair with either candidate failing is at least \(\min(p_n,1-p_n)\), conditional on the candidates.
Thus the expected number of discarded pairs is \(o(n^2/b_n)\) for \(p_n=b_n/n\).
After resolving discarded and ineligible pairs and the prescribed incident records, no remaining mark can affect the failure endpoints.
The retained product laws therefore survive the choice of available sites.
On each of the [two cuts](../../claims/Yin_C_F0633_v1.md#primary) the available leaf interval has size \(n/4-o(n)\).
If \(n/100\) centers each retained fewer than \(n/20\) neighbors, the [uniform cut estimate](../../claims/Yin_C_F0441_v1.md#statement) of \(0.4\) times the product of the two set sizes would force deletion of a positive fraction of all pairs.
This has probability tending to zero.
The subsequent binomial degrees have means between \(b_n/20\) and \(b_n\), so the expected fraction outside \([b_n/50,2b_n]\) tends to zero without conditioning the product law on success.
Subtracting the two passing equalities gives \(\bar d=\sigma_jd\) exactly, including for nonzero medians and the prescribed deterministic gauge.

In the compression let \(B^*e_i=0\) on the initial omissions and failure endpoints and \(B^*C_j=0\).
The residual minus \(C_j\) is then killed on compression by its support, and reality of \(B\) permits transposition through the compression.
Each \(B^*\Pi_aB\) is a real positive contraction.
The phrase “misses the indicated site axes” should be read as the vanishing of these rows of \(B\), as specified by \(E^\perp\) in the scalar test.
Mere trivial intersection with the span of the axes would be insufficient.
For instance take one negative sign, zero diagonal, independent symmetric choices of \(\pm i/\sqrt n\) above the diagonal except for \(\pm1/\sqrt n\) at \((1,2)\), and zero medians and shifts.
Then \(C=0\), \(T_*=\varnothing\) and \(P_*=\{1,2\}\).
The line spanned by \((e_1+e_2+e_3)/\sqrt3\) intersects the exceptional coordinate plane trivially, yet its scalar compression is \(2W_{12}/3\ne0\).
The orthogonal omission used by the cited construction excludes this case.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0701_v1.md#statement) | Adaptive rank test, deterministic signs, diagonal choices, converse and conditional reduction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0701_v1.md#argument) | Whole proof including exact rank, exposure, compression with orthogonal omissions and limits. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_F0701_v1.md#choice) | Measurability, rank concentration, truncation and simultaneous control on large classes. |
| [Finding](#finding) | [Conditional laws](../../claims/Yin_C_F0701_v1.md#reduction) | Pathwise extraction, retained product laws and one-size probabilities. |
| [Finding](#finding) | [Singular evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of pseudoinverse evaluation and distinction from full-sequence almost sure convergence. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg and truncated diagonal conditions. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_F0697_v1.md#statement) | Deterministic gauges, subsequences and range convention. |
| [Finding](#finding) | [Retained cuts](../../claims/Yin_C_F0697_v1.md#cuts) | Eligibility, exposure and orthogonal compression with the new conditional spaces. |
| [Finding](#finding) | [Real formulas](../../claims/Yin_C_F0583_v1.md#convention) | Quantifier elimination for Borel tests and selections only. |
| [Finding](#finding) | [Row concentration](../../claims/Yin_C_F0697_v1.md#shift) | Bounded differences for row groups and individual diagonal variables. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0676_v1.md#matching) | Copy pairs and disjoint endpoint sets at zero threshold. |
| [Finding](#finding) | [Median test](../../claims/Yin_C_F0697_v1.md#median) | Closed half-lines and summable bounds for the failure count. |

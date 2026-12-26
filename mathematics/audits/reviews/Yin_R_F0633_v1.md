---
author: Yin
---

# Independent review of sparse two-direction tests for Moore–Penrose evaluations

## Finding

At 2026-12-26T16:16 UTC an isolated agent working for Yin reviewed the complete [statement](../../claims/Yin_C_F0629_v1.md#statement), [argument](../../claims/Yin_C_F0629_v1.md#argument) and example of the physical version dated 2026-12-26T15:59.
The reviewer had no part in developing the proof and received the fixed candidate, the indicated Task scope and the mathematical inputs identified below, without proposer discussion, defenses or prior review findings.
I checked the cited results at their uses and followed the projection and visibility arguments through the needed row and vector estimates.
The review takes the underlying fixed theorems as inputs and does not repeat the audits of their entire dependency chains.

**Verdict.** The proof establishes the full stated sufficient condition in both modes, including the mean probabilities, centered disk norms and their moments.
I found no mathematical gap requiring repair.
The result concerns a fixed nonconstant strictly expanding numerator and the specified sparse components on an active color.
For other laws, the argument still needs the population and sampling assertions and control of the aggregate derivative failures.
The review gives no conclusion about arbitrary reducible numerators, necessity of the hypothesis, ordinary uncentered potentials or completion of Axis B.

### Detecting a large entry in both orientations

Write \(K=\ker Q\) and \(L_Q=\ker Q^*\).
The restrictions of the two spaces of channel images to \(O_1\) are \(X_1=I^*\mathcal D\ker Q_b^*\) and \(Y_1=I^*\mathcal D\ker Q_b\).
Adjoining all omitted axes to \(I X_1,I Y_1\) gives \(X,Y\).
Rank convergence gives \(k=\dim K=o(n)\) almost surely, so both restricted dimensions are at most \(pq k=o(n)\).
Conditionally on the arrays, projecting the corresponding Gaussian prefixes onto the image spaces gives square Gaussian matrices.
The column distance estimate in the square system gives summable failure of a fixed polynomial norm bound, with the identity projection when the dimension is zero.

In the right equations the projection onto \(K\) forces the border term to vanish, whence \(r\in L_Q\).
The adjoint equations give \(u'\in K\) by the other border projection.
The source equations for the copies impose \(I P_Y e_b\) on the right and \(I P_X e_a\) in the adjoint, for maximizing indices \(a,b\).
The constraints on the output give \(P_X^*I^*c\) and \(P_Y^*I^*c'\), respectively.
Since \(P_X^*I^*\) annihilates \(X\), the component of \(c\) in \(X^\perp\) has norm at least \(H n^{-C}\).
The analogous component of \(c'\) in \(Y^\perp\) has the same lower bound.
Conjugating the adjoint solution gives the transpose solution in (5).

The trace observation uses a **fixed** row on the copies with weights put into the input vectors.
Thus (10) of the logarithmic cutoff applies even to a row \(\rho\) chosen from the realized solutions.
Its term \(E_r r\) lies in \(X\) and the corresponding term from \(u'\) lies in \(Y\) before conjugation.
On a regular compact set the preceding bounds therefore give the claimed lower bound at zero for the squared tail \(f\) of the final quotient.

The recurrence runs on \(T_0^c\), retaining the reserved rows for its first range.
There both the point source and the masked Gaussian columns vanish.
In the second range the point costs at most one extra site and the mask costs \(o(n)\) directions in the fixed positive fraction of singular directions used for the Gaussian estimate.
A deterministic \(s_n=o(n)\) dominating \(pqk\) eventually suffices because the estimates allow the entire Gaussian column spans.
The factors in (15) have log sum \(O((\log n)^2)\) by the ordinary schedule.
For the upper test omit the reserved rows and the point source as well.
The first \(s_n\) omitted sites supply the Gaussian columns from additional independent colors.
The two-type vector estimate allows any fixed positive observation fraction by taking its proportion parameter smaller, and its free omitted columns absorb the source and removed inputs.
The finite evaluation off the observed sites still determines the final quotient through restriction to the noise row span.
Consequently if (3) fails at \(\eta n\) sites, then \(\lfloor\eta n/2\rfloor\) observed sites suffice to bound the tail at \(\lfloor\xi_* n\rfloor\) by
\[
 C n H^2|\rho v|^2 e^{-2(\log n)^3}.
\]
Indeed, if at least \(\xi_* n/16\) retained sites exceeded a sufficiently large fixed multiple of \(H|\rho v|e^{-(\log n)^3}\), (18) would contradict the upper bound \(\sqrt n H|\rho v|e^{-(\log n)^3}\) for the observation norm.
The omitted sites cost only \(o(n)\) further exceptions.
This contradicts the iterated lower bound when \(H|\rho v|>0\).
The transpose uses the conjugate column spaces and \(w_*\).
Zero right sides in (3) need no test.

The outer components of the two lifts give zero in their noise pairing by their opposite zero slots.
The middle pairing is a fixed nonzero constant on the chosen color.
Using the left observation first and a separate right row for each surviving \(i\) loses at most \(2\eta n^2\) ordered pairs.
The two direction rows have determinant of modulus at least \(2e^{-b_n}\), so their larger response has modulus at least \(e^{-b_n}|Y_{ij}|\).
With \(\eta<\delta/16\) more than a quarter of the tests qualify.
Zeroing both vectors off \(O_1\) preserves the count and forces every subsequent success to be interior.

### Uniform sampling

The two block polynomials have degree at most four in at most \(4D_0n+1\) real variables, including \(H\).
For \(H>0\) a block missing (6) throughout is strong.
One population success forces the reverse inequality because the ratio of the two squared thresholds grows as \(c_0^2 e^{2(\log n)^3+2b_n}\).
Thus a weak block has probability at most \(1/(2M)\) with the stated fixed \(L_0\).

For each word the witness depends only on its selected blocks, so the unused copies give the factor \((1-1/(2M))^{k(M-1)}\ge e^{-k}\).
After division by the Hamming ball bound, the log count is at least \(k(3\log M/4-A_*-1-\log 2)>k\).
At each differing letter the selected and unselected factors together cost at most \(e^{-200}\) relative to the diagonal, which is nonzero.
The resulting strict diagonal dominance contradicts the monomial bound since \(x(1+\log(1+4M/x))\to0\) as \(x\downarrow0\), with \(x=h/k\le(4D_0+1)/K\).
This verifies the fixed ratio needed here.
Fewer than \(k\) successes among \(2k\) blocks would give at least \(k\) wholly failing blocks, at cost at most \(4^k e^{-10k}\).
The event is simultaneous over all parameter points, allowing the inverse to depend on the sampled labels.

Writing \(N=|\mathcal E_n|\) and \(r=2kL_0\), the probability of distinct positions is at least \(\exp(-r(r-1)/N)\) for large \(n\), since \(r/N=o(1)\).
This is bounded below independently of \(n\).
Conditioning preserves the independent fair direction choices.
Splitting off exactly \(a_*/n\) of each component gives a binomial position count of mean \(2a_*N/n\), at least \(2r\) for \(a_*>2(K+1)L_0/\delta\).
For count \(N_s\) and mean \(u\), \(\Pr(N_s<r)\le 2^{u/2}\mathbb E 2^{-N_s}\le \exp(-(1-\log 2)u/2)\).
Given a count at least \(r\), a uniformly ordered prefix of length \(r\) has exactly the preceding law without replacement.
These choices depend only on \(m,q,\delta\).

### Conditioning and frozen dimensions

For an interior position the ordinary set is fixed from the diagonals and edges touching the deterministic reserved interval.
One may condition at this size on all other independent entries, the Gaussian lists, the component and the offset.
Adding the mixture variables conditionally on the original entries preserves any cross-size coupling.
The rank increment on stacking \(I^*\mathcal D\) below \(U\) is the dimension of \(I^*\mathcal D\ker U\).
For \(Q,Q_b,Q_b^*\) and the stacked matrices, a nonzero maximal attainable minor has degree bounded by the rank of the change, since dependent derivative columns give zero determinants.
Hence all three dimensions take their generic values outside a bounded number of points, of total conditional probability \(O(q_n)\).
No conditioning on those dimensions or on good projections is required.

At the generic labels the auxiliary slots and the probes are constant in the real parameter.
Only the two Hermitian orientations on \(D_0\) channels vary, so every determinant and cofactor has degree at most \(2D_0\).
The scalar logarithmic derivative bound excludes at most \(d\) intervals per coordinate.
Maximize the absolute determinant over bases in the unit ball of the coefficient span.
Replacing one basis vector by any unit vector bounds its corresponding coordinate by one in modulus.
There are at most \(d+1\) coordinates, giving (7) independently of the size of the adjugate.
Identically zero polynomials cause no failure.
The quotient rule with the maximum entry norm gives (8) simultaneously for every maximizing entry wherever the denominator is nonzero.
The real derivative has the two terms in (5) with an overall minus sign because the reflected variation is \(\bar\omega_{er}\).
This calculation differentiates a fixed affine system and remains valid at singular samples of \(Q\).

### Area, local powers and the example

At a fixed level the expected failure count is at most \(2N(a_*/n)Cq_n=O(nq_n)\).
One can test the actual Borel inequalities on the invertible locus, since each realized square determinant has only finitely many singular levels almost surely.
After integration on a disk and division by \(n\), summability gives almost sure decay.
For \(q_n\to0\) every subsequence admits a further one with summable \(q_n\), simultaneously usable on all integer disks.
Where the failure count is less than \(c_1n\) and \(H>0\), at least one success satisfies (8), giving \(\log^+ H\le 3(\log n)^3+3b_n+O(1)=o(n)\).
The area where the count reaches \(c_1n\) is bounded by the integrated count divided by \(c_1n\), and \(H=0\) gives the bound directly.

On \(X^\perp,Y^\perp\) the matrix elements of the orthogonal compression agree with those of the embedded oblique matrix because both original projections act identically on their ranges.
Its norm is at most \(pnH\).
The final enlargements, including \(P^*\ker Q\) on the output side and \(J\ker Q^*\) on the input side of \(G_z\), preserve this upper bound.
Take the larger of \(\lceil 400p^2\log n\rceil+\dim\ker Q\) and \(\lceil C_0\log n\rceil+1\) as upper cutoff.
After division by \(n\), the first \(2D_0\) terms vanish in area measure, the next logarithmically many cost \(O((\log n)^{-3})\) by (23), and the remaining sum vanishes by the logarithmic cutoff.
Exhaustion away from finitely many points gives convergence in measure on each disk.
The whole sum is covered by the centered exponential estimate using the affine bordered matrix \(H_E(z)\) and level-independent multipliers.
Convergence in measure bounds its centering constants, hence yields convergence in every finite local power.

The comparison leaves \(m\) times the ordinary potential difference up to a scalar, since each eigenvalue has weight \(1/(mn)\).
The Laplacian removes that scalar and full limiting mass gives weak convergence.
This conclusion depends only on the original arrays, so the auxiliary extension can be dropped, and the subsequence argument gives convergence in probability in the decay case.
Bounded tests give the mean limit.
Continuity and boundedness of the centered kernel into each disk norm give the asserted potential convergence and all positive moments of the error.

In the product example the noise images span on every line with nonzero second coordinate, and the drift completes the image of the first line for \(z\ne0\).
Normalizing any alleged constant equivalence at one regular point gives a stabilizer of the three matrix units, forcing reciprocal scalar maps and leaving the varying drift unchanged.
The semicircle density gives injectivity in both cases and an unbounded inverse exactly for the displayed choice \(c=0\).
The exceptional edges contribute at most \(k_n/n\) to (L-off) and have total nonzero probability at most \(n^{-3}\) per size.
The deterministic diagonals cost at most \(k_n/n\) in (D-trunc).
The two determinant specializations certify eventual invertibility of the remaining continuous block.
The grid spacing \(\sqrt{12/(n(n^6-1))}\) exceeds \(2n^{-5}\) eventually, giving the stated summable concentration bound with variance \(1/n\).
Thus the prescribed nullities and discrete tests are compatible.

### Source scope

The substantive comparisons and sampling mechanism have fixed project locators below.
The maximum-volume step in (7) is the usual finite-dimensional Auerbach basis construction, proved directly in the candidate.
The supplied inputs give no bibliographic locator for that attribution.
For attribution, verify and record a reference for the complex finite-dimensional construction.
The mathematical estimate uses only the determinant replacement argument checked above.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0629_v1.md#statement) | Complete hypotheses, full sequence in both modes, means and centered potentials. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0629_v1.md#argument) | Entire proof from the lifted observations to the spectral conclusions, including (3)–(8). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0629_v1.md#sample) | Fixed ratio, simultaneous witnesses, distinct positions and random count. |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_F0629_v1.md#derivative) | All three dimensions, degree and conditional failure estimates. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0629_v1.md#assembly) | Area, singular logarithms, subsequences, weak limits and moments. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0629_v1.md#example) | Both free inverse regimes, prescribed sublinear nullities and discrete components. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Rational pseudoinverse question and normalized multiplicities only. |
| [Finding](#finding) | [Arrays and potentials](../../claims/Yin_C_F0592_v1.md#statement) | Normalized input hypotheses, coupling and centering. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Generic numerator and line test in the example. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Omission data and both recurrence ranges. |
| [Finding](#finding) | [Square system](../../claims/Yin_C_F0624_v1.md#pencil) | Labels, Gaussian gauges, both orientations and physical change. |
| [Finding](#finding) | [Middle inverse](../../claims/Yin_C_F0621_v1.md#border) | Rank, kernel constraints and polynomial bordered representation. |
| [Finding](#finding) | [Full comparison](../../claims/Yin_C_F0621_v1.md#statement) | Allowed enlargements, upper cutoff and determinant normalization. |
| [Finding](#finding) | [Logarithmic cutoff](../../claims/Yin_C_F0623_v1.md#statement) | Nonconstant single block and sum above the logarithmic threshold. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_F0623_v1.md#certificates) | Deterministic schedule, physical copies and kernel images. |
| [Finding](#finding) | [Lifts](../../claims/Yin_C_F0623_v1.md#active) | Trace observation (10) and pairing (12). |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0623_v1.md#spread) | Final quotient, recurrence and vector bound for a single column. |
| [Finding](#finding) | [Coordinate version](../../claims/Yin_C_F0625_v1.md#oblique) | Masked sources, arbitrary fixed observation fraction and compression. |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0625_v1.md#statement) | Index and exceptional area in (23). |
| [Finding](#finding) | [Final projection](../../claims/Yin_C_F0625_v1.md#last) | Level-independent spaces and division of the sum into three ranges. |
| [Finding](#finding) | [Words](../../claims/Yin_C_F0498_v1.md#words) | Separated products and rank comparison adapted to a constant ratio. |
| [Finding](#finding) | [Exponential estimate](../../claims/Yin_C_F0506_v1.md#inverse) | Compressed inverse minors at a varying cutoff. |
| [Finding](#finding) | [Local powers](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in measure bounds the centers. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Laplacian, full mass and deterministic norm control. |
| [Finding](#finding) | [Rank limit](../../claims/Yin_C_F0477_v1.md#arrays) | Sublinear denominator nullity and free log moment used in the comparison. |
| [Finding](#finding) | [Row quotient](../../claims/Yin_C_F0622_v1.md#reconstruct) | Finite evaluation on the noise row span in (18). |
| [Finding](#finding) | [Two-type estimate](../../claims/Yin_C_F0494_v1.md#statement) | Arbitrary fixed small observed fraction in the vector test. |
| [Finding](#finding) | [Free columns](../../claims/Yin_C_F0495_v1.md#omissions) | Simultaneous omission and unrestricted extra inputs in that test. |

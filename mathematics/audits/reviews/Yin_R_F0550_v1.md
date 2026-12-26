---
author: Yin
---

# Independent review of joint observations for two scalar systems

## Finding

At 2026-12-26T04:33 UTC an isolated Codex reviewer for Yin checked the full [candidate](../../claims/Yin_C_F0547_v1.md#decision-joint-candidate) dated 2026-12-26T04:30 UTC, including (1)–(16) and the area assertion.
The reviewer had no role in the proof development and received the fixed mathematics, its specified dependencies, the two Task scopes and the governing rules.
No development discussion, author defense or prior review finding was supplied or used.

**Verdict.** The argument establishes (2) and (3) on one erasure for each admissible pair, simultaneously over the stated list and all such pairs.
The proportionality consequence uses the theorem with \(h\ge4\) and \(D\ge2\), as required by the two column pairs and their quadratic.
I found no unresolved proof obligation for these conclusions.
The equations must use the same noise with the specified conditioning.
Applying the result to particular Schur systems, including a transpose, still requires verifying those hypotheses.
This review establishes no Task completion or general Brown measure convergence.

### Frozen estimates

The zero diagonal satisfies the diagonal hypothesis of the weak singular law.
The limiting law of the absolute value of a standard semicircular element is supported in \([0,2]\).
Changing one independent group of strict upper entries in a row changes the reflected matrix by rank at most two, giving exponential concentration of the count at fixed fractional tolerance.
The count also bounds those on all principal submatrices by singular value comparison.
The scalar leakage bound follows with arbitrary fixed tolerance by using the independent rows of each triangle separately, then taking a union for the two real components and the two triangles.
The deletions can depend on the input vector.
Both whole-array estimates are charged once.

For (7), the frozen information includes the independent data and all entries meeting \(I\), including the edges from \(I\) to \(J\), as well as the principal submatrix on \(J^c\).
This leaves independent entries between \((I\cup J)^c\) and \(J\).
For positive \(s_l^\downarrow(D_0)\), violation forces the length in the leading \(l\) right directions below \(c_0\).
After projecting off the image of the other directions, the target space, the high singular directions and the deleted coordinates, the rank is at least
\[
 n-|I|-|J|-(n-l)-\dim\mathcal W-4\tau n
 \ \ge\ \xi n-|J|-4\tau n .
\]
The projected old operator has norm at most \(3+K\), so no bound on \(z_I\) enters.
For a net center \(y\) on \(J\), the scaled fresh Gaussian has complex covariance \(\|y\|^2 I\).
Its projected real covariance has trace at least \(\xi n s_0/4\) and norm at most \(2s_0\), hence a positive fraction of \(n\) eigenvalues of order at least \(s_0\).
In a direction of variance \(v\), a shift \(b\) multiplies the Laplace transform of the square at \(t>0\) by \(\exp(-tb^2/(1+2tv))\le1\).
This verifies the arbitrary exponential rate at sufficiently small relative radius even with the drift.

In both fresh-row comparisons the cap bounds each scaled summand by a fixed multiple of the modulus of its normalized array entry.
The averaged tail condition gives uniform Lindeberg tails outside \(o(n)\) rows by discarding rows above the square root of the average tail at a slowly decreasing cutoff.
Along a convergent subsequence of covariances, projections of positive limiting variance can be normalized and those of zero limiting variance vanish in mean square.
Coupling on a finite partition as in the cited comparison then gives error probability tending uniformly to zero at each fixed accuracy.
Independence gives any fixed exponential rate for exceeding a fixed positive fraction of failures.
Erasures are enumerated without conditioning on their selection.
For (7) the net costs \(O(s_0\log(1/s_0)n)\) in logarithmic size at fixed \(d\), and the mesh and old errors fit the unscaled radius of order \(\sqrt{s_0}\) on taking \(s_0\) and then \(c_0\) small.

For (8) a positive order statistic can be scaled to one.
At most \(n/9\) residuals can reach \(3c_1\) if their squared sum is below \(c_1^2 n\), leaving the stated half of the rows after the exclusions.
With the relaxed input threshold, the disk bound on good rows holds uniformly for each fixed input and translation before choosing the countable witness.
On the copies its expected success count is at most a quarter of the selected row count.
Given a pattern with at most twice that row count in successes, independent permutations give the stated bound by the arithmetic-geometric mean inequality.
The output tests are homogeneous linear forms in the input and translation parameters compared with positive thresholds.
For strict tests a small common expansion removes boundary ties without changing successes.
The logarithmic pattern cost is at most \((n/5)\log(L_0+1)+O(n)\), against a saving of \(\lfloor n/2\rfloor\log(L_0+1)-O(n)\).
This pays for any fixed list exponent by choosing \(L_0\) first.

### Cancellation and the common erasure

The \(m\) coordinates in \(J\) dominate every coordinate of \(f_2\) outside \(I\), so (8) gives the cap needed in (7).
For the projection in (11), the tested index plus the lost dimension is at most
\[
 |I|+|E|+2\dim\mathcal S+2\theta n+1\le k+1 .
\]
Thus the projected singular value dominates \(\sigma\).
Modulo \(D_0'\mathbb C^I+\operatorname{ran}D_{\rm hi}\), only \(D_{\rm lo}\) applied to \(f_2\) restricted to \(I^c\) remains, with norm bounded by (11).
In particular the last application of (8) no longer uses \(\mathcal V_1\), which can depend on the very rectangle being tested.
For prescribed sets the new space uses only independent data and entries meeting \(Q\).
Its dimension plus \(|E|\) is bounded by \(2\delta n+2|E|+|I|+\theta n+k<n/10\), also sufficient for the earlier rectangle.
The argument includes zero exterior norm and \(\sigma=0\).

The rank drops and the final \(m\) deletions cost at most \(\delta n+(h+1)m\).
For positive remaining rank, the determinant minimum is positive and \(p(m'-1)<m\) for large \(n\).
Thus one deleted row is small in every normalized column by the smaller order statistic in (9).
The determinant comparison under a swap and \(\log x\le x-1\) give the cap everywhere on the complement.
For zero rank both conclusions are vacuous there.
Applying (7) again with this fixed cap and \(I=E\) yields (13).
Since \(s\le\sigma\le2K\), the triangle inequality gives (3).
In (14), applying (13) to the columns combined with any unit vector bounds \(\sigma\|H_2\|\) because \(Z_{E^c}\) is isometric.
If \(\sigma=0\), the low part vanishes identically.
The constants require no lower bound on the angle between the two spaces or on a positive discrepancy.

### Polynomial and area conclusions

The sampling variance in (15) is bounded by \(n^{-2}\sum_l\|z_l\|^4=O(1/n)\).
In addition to the old principal submatrix one retains the initial conditioning on the independent data and all entries meeting \(Q\), including \(Q\times J\).
These determine the two matrices and the restricted output space in (14) while leaving (16) fresh.
After fixing the bounded matrix mesh, the old map is complex affine.
The leading coefficient on the chosen line is uniformly bounded away from zero for all unit polynomial centers by compactness in fixed dimension.
The product of root moduli therefore permits the simultaneous moves on \(S\) using one center.
The old input blocks at discarded output rows still satisfy their constraints.
In particular
\[
 s'-|S|-N\le p(\delta n+2|E|+k+3\theta n)-\lfloor\eta n/2\rfloor
 \le -\eta n/4
\]
for large \(n\), using \(p\le h\) and the prescribed choice of \(\theta\) independently of \(K\).

The tube estimate applies to precisely these disjoint blocks and unrestricted affine coefficients.
Its volume comparison retains the factor \(\delta_{\rm tube}^{\,l}\) from the thin imaginary directions, giving a real covering cost proportional to \(\delta_{\rm tube}^{-l}\) up to an exponential factor for complex dimension \(l\).
The Gaussian extension selects an invertible complex basis from the real Gaussian coefficients in each row by Cauchy–Binet.
After scaling by \(1/\sqrt{s_0}\), (15) makes the inverse bounds uniform even for singular real covariance.
The error relative to \(\sqrt N\) is \(O(u/\sqrt{s_0})\) and the cross net costs \(O(s_0\log(1/u)n)\) in logarithmic size.
Taking \(u=c_3s_0\) allows the required union after the rate is fixed.
The transpose of the restricted isometry maps the unit ball onto the unit ball, with right inverse its complex conjugate.
Homogeneity and the fixed-dimensional coefficient bound yield exactly (2), including the trivial zero restriction.

At least \(\eta n\) of the specified wedge sites survive.
The strict inequality in (2) therefore bounds the quadratic supremum by \(n\epsilon/c\), also for \(\epsilon=0\).
Polarization against right inverses of norm at most \(1/\lambda\) bounds the orthogonal residual.
The three coefficient bounds in the diagonalized basis control \(a_1H_{12}\), \(a_2H_{21}\) and \(a_2(H_{22}-H_{11})\) by \(O(n\epsilon/\lambda)\).
This gives (4), and testing (3) on \((-zb,b)\) uses \(\|G_{E^c}b\|\ge\mu\) for unit \(b\) to give (5).

### Source checks and limits

I checked the cited project arguments at the interfaces below and verified the relevant statements in [Bai, Cui and Hu, pp. 9–11](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9), [Chin, Theorem 3, p. 4](../../literature/pdf/Chi21--arxiv-v1.pdf#page=4) and [Coste, October 2002, Theorem 2.6, printed p. 28](../../literature/pdf/Cos00--october-2002.pdf#page=29).
I accept those inputs at the uses above and below, without a separate audit of their underlying proofs or the entire predecessor Claims.
I found no outstanding source issue for the inspected uses.
At fixed size the maxima, singular values, projections and quantified solution conditions are expressible by real polynomial equalities and inequalities with quantifiers, hence define Borel tests by Coste.
For the fixed array the probability estimate is uniform over measurable admissible data at each point.
On a bounded patch Markov's inequality at area threshold \(e^{-\gamma n/2}\) gives a summable bound per sheet, also after a fixed finite union.
The first Borel–Cantelli lemma requires no independence across sizes.
This leaves an exceptional area tending to zero and gives no uniform assertion at every point.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0547_v1.md#statement) | Full list, data dependence, adaptive solutions, common erasure, (1)–(3) and area scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0547_v1.md#argument) | Whole proof with the sections below, including common input bounds and (7) for arbitrary bounded drift. |
| [Finding](#finding) | [Wedge](../../claims/Yin_C_F0547_v1.md#wedge) | Width two in each system, quadratic test and (4)–(5). |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0547_v1.md#exterior) | Copied rows, dimensions, (8)–(11) and removal of the intermediate projection. |
| [Finding](#finding) | [Frame](../../claims/Yin_C_F0547_v1.md#frame) | Rank selection, (12)–(14), simultaneous bounds and zero discrepancy. |
| [Finding](#finding) | [Tube argument](../../claims/Yin_C_F0547_v1.md#tube) | Sampling, conditioning, nets, dimension deficit, relative scaling and area. |
| [Finding](#finding) | [Array input](../../tasks/Yin_T_F0013_v2.md#input-model) | Single zero-diagonal color, normalization, independence and averaged tails. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope and arbitrary coupling only. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Uniform scalar bound with vector-dependent deletions. |
| [Finding](#finding) | [Weak law](../../claims/Yin_C_F0397_v1.md#weak) | Identity polynomial and high singular count. |
| [Finding](#finding) | [Frozen test](../../claims/Yin_C_F0409_v1.md#test) | Cross selection and projected old operator. |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_F0409_v1.md#comparison) | Real covariance, Gaussian lower tail and fixed exponential rates. |
| [Finding](#finding) | [Coupling](../../claims/Yin_C_F0399_v1.md#cross) | Fixed-dimensional Lindeberg comparison and erasures. |
| [Finding](#finding) | [Disk bound](../../claims/Yin_C_F0398_v1.md#proof) | Estimate (6) on disjoint rectangular rows. |
| [Finding](#finding) | [Triangles](../../claims/Yin_C_F0398_v1.md#spread) | Independent rows within each triangle for leakage. |
| [Finding](#finding) | [Copies](../../claims/Yin_C_F0419_v1.md#direction) | Countable witness and independent row permutations. |
| [Finding](#finding) | [Patterns](../../claims/Yin_C_F0401_v1.md#linear) | Real hyperplane count for linear output tests. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_F0539_v1.md#volume) | Affine images of disjoint polynomial zero sets at fixed dimension deficit. |
| [Finding](#finding) | [Gaussian covariance](../../claims/Yin_C_F0539_v1.md#gaussian) | Uniform complex bases with arbitrary real rank. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0539_v1.md#cross) | Nets, zero moves, Gaussian coupling and erasure union. |
| [Finding](#finding) | [Real formulas](../literature/Cos00/readme.md#ordered-real-field) | First-order definability and measurability. |

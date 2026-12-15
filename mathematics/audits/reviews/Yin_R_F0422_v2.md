---
author: Yin
---

# Independent review of the skew obstruction for Brown convergence with truncated diagonals

## Finding

At 2026-12-15T17:40 UTC I independently checked both statements and the complete argument of the [F0418 v2 candidate dated 2026-12-15T17:36](../../claims/Yin_C_F0418_v2.md#decision-skew-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, the necessary mathematical inputs, the Task scope and the applicable rules before consulting the selected reviews of the inputs.
I received no proposer discussion, defense or previous verdict on the candidate.

The argument proves the sufficient tests and all the stated limits, as well as the necessary approximation on **all** ordinary sites along the specified extraction.
The odd vertical dimension concerns an approximating isotropic space, and existence of a compatible skew form alone gives no failure criterion.
Only the centered potential errors have the asserted unconditional moment conclusion under the tests.
This is an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#contract), with no almost sure or Task completion finding.

### Levels, signs and the deleted pair

The flag gives finitely many constituents counted with multiplicity, and identity blocks have zero loss.
For every sample the restricted characteristic polynomial on \(T\) has nonzero leading coefficient by R1.
The common restriction and the flag therefore give invertible eliminated blocks almost everywhere, also for the sample-dependent choice of sites.
The expected fraction of initial sites above one is bounded by the sum of the truncated averages.
The ordinary diagonal blocks on a bounded coefficient patch are uniformly bounded with vanishing normalized squared sum in probability.

Conjugation using square roots of the minimizing phases gives expected squared off-diagonal defect \(2N d_N\) summed over active colors.
For two limiting zero distances with opposite signs in one color, let \(\lambda_i\) be the ratio of the two squared gauges at site \(i\).
The two gauged pseudovariances approach their respective signs in mean square, forcing \(\bar\lambda_i\lambda_h\) to approach \(-1\) in mean square over pairs.
Including the diagonal changes the average by \(O(1/N)\) and makes it equal to \(|N^{-1}\sum_i\lambda_i|^2\).
This proves uniqueness along each subsequence of convergent distances.
At zero coefficient distance, invert the nonzero intertwiner in the definition of \(r\) to get the stated orientation of \(S\).
Irreducibility makes this possible and makes the intertwiner line unique, so transposition acts on it by a sign.
Measurable normalization and countable exhaustion give the bounds on \(S^{\pm1}\), the active norms and both joint kernel margins.

One may prescribe the independent uniform laws on those patches for every compatible constituent before the common extraction.
The lists use the planar level only through its prescribed law, and the choice of \(T\) precedes every actual level draw.
A fixed bounded patch in the obstruction assertion is covered up to arbitrarily small area by finitely many of the prescribed patches or separated cases.
On a further subsequence a fixed intersection therefore retains positive probability.
Changing to the uniform law of its covering patch costs only a fixed area ratio when the intersection is retained in the event.
Inequivalence permits a further exhaustion by \(r\) bounded below, so the second test in F0417 excludes all separated cases.

Each full ordinary correction space at fixed \(l\) has dimension \(o_{\mathbb P}(N)\) bounded by \(qN\).
Thus the sum over sites of its expected squared frame row norms is \(o(N)\).
This also holds for both frames in the bounded enlargement, and the sum of the probabilities of membership in \(T\) is \(o(N)\).
Taking the sum of these costs over a slowly increasing finite list still allows the choice of two deterministic sites of vanishing total cost among the \(N-o(N)\) good sites outside \(A\).
The rest of the ordered deletion list can be chosen by the same bound.
The extra mean defect requirement follows by two successive averages over rows and their incident edges.

At a good position the centered difference has second moment \(2/N\).
The lower cutoff loses at most \(N^{-2}\), and the upper cutoff loses \(o(1/N)\) uniformly by independence and the row tail bound.
Weighting the squared phase error by \(|\Delta|^2\) gives \(|\Delta-\sigma_j\bar\Delta|^2\).
The median choices thus approach one outside \(o(n)\) deterministic sites.
The second conjugation rotates the chosen phases by \(\bar u_i^2\), making the first one exactly one.
It preserves (2) because the additional squared error per edge is bounded in expectation by \(C|u_i^2-u_h^2|^2/N\).
The phases are defined before any random omissions and the change preserves every frame row cost.

### Conditional probability and old equations

The initial exposure determines \(T\) using only independent data and edges incident to \(A\).
Revealing edges incident to \(T\) then determines the Schur correction and the added coordinates.
The remaining old edges, internal pair and excluded positions can be frozen without changing the product law at the \(N-o(N)\) eligible positions.
The large singular part enters the enlarged matrix through its inverse and the two frames, so the frozen offsets admit polynomial bounds.
The full-space trace tests can depend on fresh entries and are imposed only after the conditional argument.
The old erasure estimates use inputs zero on the pair and outputs avoiding the pair.
The tests on the old principal arrays and the restricted enlargement are consequently frozen.

If the event has probability at least \(p\), its intersection with the set of conditional probability at least \(p/2\) has probability at least \(p/2\).
The finite initial segments of old tests cost less than a fixed smaller budget.
Lifting to the enlarged matrix keeps the residual and weakly increases the input norm.
With the old second value bounded below subexponentially, failure of a uniform first exponent would give a sequence with subexponential old inverse, excluded by the zero-count pair test.
At count one, failure of uniformity of the probe estimate would allow a sequence revisiting each reciprocal integer exponent infinitely often with its own positive lower success probability.
An exponent below the one supplied on this sequence contradicts the pair implication.
The argument allows a zero first singular value.

The two restricted frames have Gram matrices at least \((1-o(1))I\).
Solving the additional equation exactly costs at most twice the original residual, and the other frame bounds the additional coordinate by a polynomial times the ordinary norm plus twice the residual.
This gives the polynomial lower bound on the ordinary norm on either side, including when the extra space is empty.
Extension through \(T\) solves the eliminated equations exactly.
In particular \(U_1z=\tau M_0^{\mathsf T}\bar W'\), and the restricted residuals are those of \(SL_{I,I}\) and its transpose.
These residual estimates require no control on the extension norm or the eliminated inverse.

The probe transformation uses \(B_j^{\mathsf T}S^{\mathsf T}=\tau\sigma_j K_j\).
The ordinary vector corrections preserve both basis estimates at every sufficiently small fixed exponent and the joint failure estimate at a smaller fixed exponent.
For a lower basis with inverse cost \(e^{\epsilon n}\), the ratio of volumes bounds the distance of a further column to its span by \(O(e^{-(c_0-q\epsilon)n})\) on failure of the enlarged test.
Averaging permits choosing that basis with conditional failure tending to one.
Applying \((1,-G)\) loses at most another \(O(e^{\epsilon n})\).
A separate upper basis then bounds \(G^{-1}\) by perturbation.
Taking \(\epsilon\) slowly to zero preserves a fixed exponential error.
Off \(o(n)\) sites the good directions have mass at least \(3/4\) in each color.
The diameter of the corresponding phases \(\sigma_j\bar\theta^2\) times the comparison vector norm is at most twice that error.
Undoing the rotation, taking coordinate medians and projecting to the circle therefore costs only a constant factor, also with ties.
A zero comparison vector needs no phase estimate.
The common left inverse of the vertical stack of \(K_j\) now gives (3).

### Simultaneous constraints and the rank test

The width-one tail bound after a sufficiently small fixed erasure loses \(e^{o(n)}\) in normalization.
In the product minimum the exterior estimate gives an erased site with summed normalized squared norm \(O(1/n)\).
Swapping with any retained site bounds the latter by the same quantity since the log product ratio is nonnegative and at most the difference of the two sums.
The retained diagonal contribution to the squared residual is \(o(1)\) by the cap and (D-trunc).
The width-one covariance test permits the unrestricted coordinates on \(T\), giving the claimed \(E_0,r,\kappa,L_0\).

The reciprocal rescaling preserves \(M_0\) and gives variance \(1/n\) on a deterministic restriction, with both average conditions preserved.
The tests use F0409 (3) for \(M_0^{\mathsf T}v\) in the ambient law.
Its singular count formulation has no global bound on \(v\).
All candidate sets cost at most \(2^n\) and the mesh costs \(e^{O(n)}\) in fixed dimension.
For the empty frozen row set, zeroing the candidate exceptional blocks makes the mesh error depend only on \(\|v_I\|\) at the actual set.
The summed image bound is \(e^{-v_0 n+o(n)}\).
Each large remaining site block would contribute a distinct large singular value, so taking the excess fraction slowly to zero gives (4) after removing \(S^{-\mathsf T}\) and reducing the exponent.

For cell \(J\), the covariance loss is at most \(L_0^2|J|/n<\kappa/2\) eventually.
Both projected row groups at each center depend only on the independent specifications, diagonals and edges incident to \(J\).
The right channel factors and site maps preserve support on \(F\).
Projecting off **both** column ranges in each group therefore kills all \(F\)-inputs at every center, including changed diagonal blocks on \(J\cap T\).
Off \(F\) the cut and original columns coincide since \(T\subset F\).
At \(G\) the projected outputs are exactly those in the proof, with the discrepancy on \(F^c\) multiplied by a polynomially bounded matrix.
Moving to the mesh costs at most its width times \(e^{o(n)}\) using only \(v_I\).
The resulting \(e^{-v_0 n/2}\) bound fits the threshold \(e^{-v_0 n/4}\) for every fixed positive tolerance in F0409.
Removing the projections costs at most \(4q|F|\) in rank.
The bounded right change, mesh removal in the cut pencils and subexponential left multiplier preserve (5), for example at \(v_2=v_0/8\).

The first row system has off-diagonal coefficients \(\sigma_j\overline{(W_j)_{ih}}K_j\).
In the second the replacement uses the column phase \(p_{hj}\), with error off \(F\) bounded by a polynomial times \(\|G^{-1}\|e^{-v_1 n}\).
The exceptional columns cost at most \(q|F|\) in rank.
The two systems have subexponential norms, and the simultaneous diagonal freedom of F0414 permits the chosen completion.
The mean and phase errors survive the deterministic restriction and reciprocal rescaling.
Returning to the cut product gives the required rank bound and site estimates together.
The transpose signs, \(p_{i1}=1\) and the cut norm bounds now give the same pair \(R_0,G_0'\) in both conclusions of F0415.

Restoring the diagonal changes only columns over \(T\), and adding the pair to the rank comparison costs at most \(4q\) more in rank by zero padding and adding its rows and columns.
This restores the full test even with arbitrarily large entries.
The vector comparison uses only \(z_I\), and dividing both vectors by \(\|y_I\|\) costs a polynomial.
The fixed exponent can be decreased to absorb these costs and the change from \(n\) to \(N\).
All exceptional counts and subexponential bounds admit deterministic envelopes by the uniform tests and slow choices.
Intersecting their ambient high probability events preserves a positive lower probability of the original events with the same witnesses.
This verifies all hypotheses of F0421 and excludes the symmetric sign.

### Restoring the graph and taking limits

For the skew sign fix an admissible \(l\) after obtaining the exponent.
Positive lower probability forces its inclusion in the prepared lists.
The low-rank test on the full inputs and the diagonal shifts give the channel estimate on the entire ordinary square, where the inputs have polynomial norm.
The canonical \(C\) uses only the coefficients, diagonals and deterministic data.
The skew part \(P_0\) restricts exactly.
Subtracting it by a shear on \(I\) costs only a polynomial factor in projection distance, and subtracting the restricted error costs at most its norm by keeping the first graph coordinate fixed.
This gives the approximation for the compression of the **full** \(H\), without identifying two differently compressed corrections.

The deletion bound gives \(\|1-J^*J\|=o(1)\) on \(\mathcal D\) in probability.
Conjugation invariance permits real orthonormal bases of the complementary spaces, whose dimensions agree after padding.
The extended map \(J_e\) is thus real with both norms at most two.
The range bounds on \(H,H^*\) give
\[
                  H_{I,I}\oplus 0_{2q}=J_e H J_e^* .
\]
The zero graph summand adds no vertical dimension.
Since \(J_e^*=J_e^{\mathsf T}\), the displayed change of graph coordinates in the candidate preserves the bilinear form and the vertical subspace and takes this graph exactly to the graph of \(H\).
Its condition number bounds the loss in each directed distance independently of \(\|H\|\).
The last shear and norm perturbation give the desired estimate on \(O\).

An invertible skew form requires even dimension.
For size two with limiting real axes, uniqueness leaves only the plus pattern, for which every \(SB_j\) would be a scalar multiple of \(S\).
This contradicts irreducibility.
In general a limiting zero distance on an extraction has zero liminf on the original sequence.
Thus the no-skew condition excludes the obstruction, and the exact-axis alternative uses the full sign identities including the diagonals.
Exhaustion and the finite block count give \(Z_N\to0\) with the same \(T\) at both levels.
The two-level theorem then gives the weak, mean and centered norm conclusions and \(\ell(\mu_N)-\ell(\mu)=b_N+o_{\mathbb P}(1)\) for this extraction.
Subtracting centered and ordinary errors on one disk recovers the scalar criterion, since the norm of a constant is its modulus times a fixed positive factor.
Only assertions independent of the chosen elimination are passed to the original sequence by the subsequence criterion.
No step compares samples at different sizes.

### Source scope

I found no outstanding source or attribution issue in the new argument.
I checked the fixed inputs at the interfaces below, including the [two-level](Yin_R_F0422_v1.md#finding), [enlargement](Yin_R_F0421_v1.md#finding), [reserved row](Yin_R_F0423_v1.md#finding) and [alignment](Yin_R_F0425_v1.md#finding) findings.
The earlier logarithmic diagonal assumption in F0406 is unnecessary for the specific algebra, phase and probe steps reused here.
After real projection and rescaling, the pair proof uses a fixed-degree multilinear polynomial in independent fair signs with a growing matching, as required by the [recorded matching theorem](../literature/MNV16/Yin_U001.md#matching-rank).
I did not re-audit the underlying publications or the complete antecedent chains of the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0418_v2.md#statement) | All hypotheses, examples, sufficient tests, couplings and convergence modes. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_F0418_v2.md#obstruction) | Common extraction, scalar offset and necessary odd vertical dimension on all ordinary sites. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0418_v2.md#preparation) | Entire proof from common preparation through restoration and the limiting assertions. |
| [Finding](#finding) | [Old equations](../../claims/Yin_C_F0418_v2.md#conditional) | Conditional lower probability, uniform probe tests, correction and extension. |
| [Finding](#finding) | [Constraints](../../claims/Yin_C_F0418_v2.md#constraints) | Original residual and simultaneous site and projected cell tests with unbounded extensions. |
| [Finding](#finding) | [Common channels](../../claims/Yin_C_F0418_v2.md#channel) | Cut products, low-rank test on full inputs and simultaneous alignment witnesses. |
| [Finding](#finding) | [Returning to all sites](../../claims/Yin_C_F0418_v2.md#return) | Real extension, graph distance, parity and passage to limits. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_F0418_v1.md#statement) | Array and output hypotheses, principal invertibility and joint probability formula. |
| [Finding](#finding) | [Exact axes](../../claims/Yin_C_F0418_v1.md#classes) | Full signs with deterministic conjugation and diagonal requirements. |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_F0418_v1.md#coefficient) | Definition and normalization for the actual eliminated set. |
| [Finding](#finding) | [Equivalences](../../claims/Yin_C_F0418_v1.md#two) | Same-sample cancellation, centered moments, mean and ordinary norms. |
| [Finding](#finding) | [Sign test](../../claims/Yin_C_F0418_v1.md#last) | First loss for exact input signs. |
| [Finding](#finding) | [Distances](../../claims/Yin_C_F0406_v3.md#statement) | Mean defect identity and equivalence via inverse intertwiner. |
| [Finding](#finding) | [Uniqueness](../../claims/Yin_C_F0406_v4.md#axes) | Pairwise phase comparison along convergent subsequences. |
| [Finding](#finding) | [Forms](../../claims/Yin_C_F0406_v2.md#exact) | Measurable intertwiner and transpose sign. |
| [Finding](#finding) | [Patches](../../claims/Yin_C_F0394_v4.md#compression) | Measurable flag and compact exhaustion with fixed margins. |
| [Finding](#finding) | [Alignment](../../claims/Yin_C_F0421_v1.md#statement) | Common choice for countably many specifications, two deletions and both signs. |
| [Finding](#finding) | [Gauge](../../claims/Yin_C_F0421_v1.md#gauge) | Deterministic choice at a fixed admissible rate. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0421_v1.md#preparation) | Inclusion forced by positive probability and the rank comparison on full inputs. |
| [Finding](#finding) | [Correction space](../../claims/Yin_C_F0421_v1.md#channel) | Channel choice and both ranges on the whole ordinary square. |
| [Finding](#finding) | [Graph transfer](../../claims/Yin_C_F0421_v1.md#extension) | Isotropic approximation, shear and additive error bounds. |
| [Finding](#finding) | [Compatibility](../../claims/Yin_C_F0419_v1.md#compatibility) | Original elimination and fresh laws with the additional lists. |
| [Finding](#finding) | [Separated cases](../../claims/Yin_C_F0417_v1.md#statement) | First-index coefficient test and general second index. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0417_v1.md#border) | Lifting, bounded inverse block and restricted frames. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0417_v1.md#restore) | Deterministic deletion list, offsets and prefix second value. |
| [Finding](#finding) | [Signed proof](../../claims/Yin_C_F0417_v1.md#signed) | Pair application, erasure, product minimum and covariance before using separation. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0417_v1.md#adjust) | Exact last equation, ordinary norm and adjoint bounds. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_F0406_v4.md#phase) | Second rotation and deterministic medians. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0405_v1.md#signs) | Truncated difference normalization at eligible positions. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0406_v4.md#old) | Positive frozen sets and repeated exponent selection. |
| [Finding](#finding) | [Offsets](../../claims/Yin_C_F0410_v1.md#pair) | Pair conclusions at counts zero and one for the enlarged matrix. |
| [Finding](#finding) | [Bases](../../claims/Yin_C_F0407_v1.md#witnesses) | Separate spanning with arbitrarily small exponential cost. |
| [Finding](#finding) | [Graph recovery](../../claims/Yin_C_F0406_v4.md#graph) | Basis volumes, inverse bound and weighted median conversion. |
| [Finding](#finding) | [Frozen constraints](../../claims/Yin_C_F0409_v1.md#statement) | Transpose singular count with no vector norm bound outside the cap. |
| [Finding](#finding) | [Stacked rows](../../claims/Yin_C_F0414_v1.md#statement) | Simultaneous diagonal completions at fixed deterministic partition. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0406_v4.md#finish) | Column phase replacement and reciprocal scaling only. |
| [Finding](#finding) | [Common map](../../claims/Yin_C_F0415_v1.md#statement) | Uniform deterministic implication for the cut pencils. |

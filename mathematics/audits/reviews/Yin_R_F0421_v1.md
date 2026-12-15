---
author: Yin
---

# Independent review of the singular logarithms of a Schur complement with an unrestricted correction

## Finding

At 2026-12-15T17:04 UTC I checked the [F0417 v1 candidate](../../claims/Yin_C_F0417_v1.md#decision-border-candidate) for Yin as an isolated Codex reviewer outside proof development.
I formed my initial findings from the statement, proof, Task and necessary mathematical inputs without prior review conclusions, development dialogue or proposer defenses.
I then compared the applicable findings on the [elimination estimates](Yin_R_F0420_v1.md#finding), [restoration](Yin_R_F0414_v1.md#finding), [pair identities](Yin_R_F0411_v1.md#finding), [marginal spread](Yin_R_F0415_v1.md#finding), [site relations](Yin_R_F0412_v1.md#finding) and [common phases](Yin_R_F0410_v3.md#finding).
I rechecked the clarified singular-value order, joint independence of the auxiliary data including \(S\), and the distinction between frozen pencil data and independent input arrays.

The argument proves (1) from index two and the improvement to index one under either stated test, with the first test restricted to the specified event when appropriate.
The general assertion leaves the largest negative logarithm uncontrolled.
This is an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), with no Task completion conclusion.

### The enlarged matrix and its low spaces

The common channel change preserves the range restriction on \(K\) and leaves the adjoint range inside the same space.
Physical diagonal conjugation commutes with site restrictions and changes each tested block by a unit scalar.
The dimension of the selected left space is at most \(qg|T|\).
For a signed \(K'\), transposition identifies the right spectral projection above one with the conjugate of the left projection.
Hence \(B=\tau U^*K'\bar U\) has singular values greater than one, \(B^{\mathsf T}=\tau B\), and \(UBV^*\) gives precisely the selected part for \(V^*=\tau U^{\mathsf T}\).
The complementary part has norm at most one, including ties at one.
The choice depends only on frozen data.
The inverse block gives the claimed Schur complement after every restriction, and lifting preserves the residual norm while weakly increasing the input norm.
This direction of the comparison needs no upper bound on \(B\).

Removing sites of combined squared frame norm \(o(1)\) leaves both restricted Gram matrices at least \((1-o(1))I_h\).
For \(r\) further sites the conditional mean removed squared norm over ordered lists is at most \(2rh/|I|\).
Markov's inequality and \(|A|=o(N)\) give the stated exceptional fraction, with no additional loss at \(r=0\).
For a unit input and residual at most \(e^{-aN}\), a left inverse off the sources gives \(\|y\|\le 2e^{-aN}+2\|P'-K_0\|\|x\|\).
Thus \(\|x\|\) has a polynomial lower bound on the common norm event.
Correcting \(x\) by at most \(2e^{-aN}\) makes \(y=-BV^*x'\) exactly, at a polynomial multiple of the original residual cost in the top equation.
The adjoint interchanges the two frames and uses \(B^*\).
These checks include \(h=0\).

The correction is linear with the lower bound on all unit combinations, so it preserves dimension and costs only a polynomial factor on taking the polar frame.
For the adjoint of the multiplied pencil, applying \(S^*\) to the corrected ordinary input restores the original equation.
The dual of the sitewise change and the right Gram factor has least singular value bounded below by the product of the two lower bounds.
Thus the visibility at \(e^{-aN/2}\) survives this cost and the \(O_d(e^{-2aN})\) correction at threshold \(e^{-aN}\).
With no sources the same argument passes the count at exponent \(a\) to the original restriction at \(a/2\).
The latter retains both range conditions, and the F0416 tail forces \(x_{l_q}/N\to0\) in probability there.

### Fresh entries, finite counts and the two transpose signs

The total site cost is \(\mathbb E(|T|+2h)=o(N)\) by the uniform dimension bounds.
Among the \(N-o(N)\) good sites outside \(A\), the least costly \(m_N\) have total cost bounded by \(m_N\) times the average.
Choosing \(m_N\to\infty\) slowly gives a single deterministic list with the required probability and leverage bounds for all fixed deletions.
The list uses only distributions.
The choice of \(T\) precedes revelation of edges disjoint from \(A\).
After revealing edges meeting \(T\), the decomposition, coefficients and extra coordinates are fixed.
Freezing the old entries, the new internal block and the excluded edges therefore leaves independent edges on \(N-o(N)\) sites for each fixed restoration.
The row and column use conjugate entries with the same channel coefficient.
Both kernel margins persist under the bounded invertible multiplier, and the frozen offsets are polynomially bounded outside vanishing probability by the frame bounds and second moments.
Neither a small singular value nor the sign of the full pencil enters this conditioning.

At fixed list lengths the positive fractions and extension counts in the linear and paired experiments use the same powers of \(N\) after these omissions.
The variance \(1/N\), difference cutoff \(1/N\) and thinning probability \(1/(8N\eta_N^2)\) still give a diverging expected number of accepted positions.
The offsets leave the highest degree coefficients unchanged.
The ordered return witnesses use only ordinary sites, and their forced frames retain all extra coordinates in the equations off the sources.
Thus the selected spread tests give both linear ranks and the paired tests at each fixed prefix.

For fixed \(b>0\), at each of \(m+1\) restrictions at most \(l_q-1\) losses exceed \(bN/4\) with probability tending to one.
An independent cut in the stated interval loses probability at most \(8\delta(m+1)l_q/b\), which can be made arbitrarily small after fixing \(m\).
Infinite losses enter the count and exclude no cut.
For an old count \(k\), the two kernel restrictions cost \((q-k)^++(k-q)^+\) dimensions.
At cut \(t\) the first observation controls the new component by \(O(e^{-(t+\delta-\xi)N})\), with \(\xi=\delta/10\), or forces it to vanish when \(k=0\).
The complementary old inverse costs at most \(e^{(t-\delta)N}\).
The second observation then bounds the remaining old low component by \(e^{-(2\delta-2\xi)N+o(N)}\), excluding a unit vector.
The resulting count bound \(|k-q|\) reaches at most \(q\) in the prescribed number of steps.
This verifies the replacement for the total loss hypothesis of F0410.

Subsequential limits of the first \(q+1\) scaled old losses now leave \(k\le q\) separated directions, so \(q\) pairs suffice to exclude two small values.
For the skew sign both \(q\) and \(h\) are even by invertibility of \(S\) and \(B\), giving even total dimension and paired singular values including zeros.
For the symmetric sign the event argument in F0410 applies to the actual enlarged matrix.
A conditional probability at least \(p>0\) of symmetry and one small value bounds the sum of the cross-block failure probabilities at each new site by \(-\log p\).
Copying a color cancels the offsets, and weighting the differences costs \(O(\eta_N^2)\) times that sum.
Thus the probe return relation has the positive transpose sign, contrary to the negative sign forced by the graph identity at \(k=1\).
The case \(k=0\) is excluded by the invertible pair test.
Lifting and bounded multiplication transfer the required indices to \(L\) at any smaller exponent.
The intervening finitely many losses divided by \(N\) consequently vanish in probability, and the F0416 tail proves the excess estimate.

### The coefficient test after elimination

The two deleted sites are deterministic.
With \(n=N-2\), reciprocal rescaling of entries and coefficients preserves \(M_0\), the pseudovariances and the maps \(T_i(H)\).
The Lindeberg and truncated diagonal averages increase at most by bounded factors at a smaller fixed cutoff.
Restriction and extension of phases change the first distance by \(O(1/N)\), and the second is multiplied by \(n/N\).
The old separation is therefore at least \(c/2\) eventually on the selected data.
The site tests concern the full old pencil, including \(T\).
They are measurable from the old zero-diagonal arrays, coefficients and revealed diagonal blocks.
Their probability estimates use independence of the coefficients from the original input arrays before selection.
The recurrence tests need only inputs zero on the two omitted sites and outputs avoiding them, so these too are frozen.
Imposing slowly growing finite initial segments of the countable tests preserves positive conditional failure probability and permits choosing the gap afterwards.

The second-index result and the zero-count pair test leave precisely one exponentially small old singular value along a further subsequence.
If (5) had positive limsup success probability for arbitrarily small positive exponents, the finite witness choices in F0407 could include repeated independent \(q+1\) column tests at the same site.
At each fixed stage collision probability vanishes and all distinct-label coefficients required to vanish still do so in the exponential quotient, by the offset argument.
The resulting observation space would have dimension at least \(q+1\), whereas (11) of the rank proof makes it a graph of dimension \(q\).
The two components in (5) differ from the paired convention by a permutation.

The corrected vectors extend on \(T\) by solving the eliminated equations for \(M_0,M_0^*\), with residual supported on the ordinary sites.
The size of this extension never enters the ordinary normalization.
At width one the exponent loss in (8) of F0416 is \(o(N)\), so both retained masses are at least \(e^{-o(N)}\) after the stated deletions.
At \(l=\lfloor\theta_0 N/2\rfloor\) the full exterior inequality applies with \(l+2\le4l\) listed sites and zeros on the omitted pair.
The two exterior masses are one and the stacked output has bounded norm, giving a site of summed squared norm \(O(1/l)\) in \(J\).
The logarithm of the product swap ratio lies between zero and the difference of the summed squared norms, yielding the common cap.
The retained diagonal error squared is bounded by \(L^2n^{-1}\sum_{i\notin T}\|D_i\|^2=o(1)\).
The two width-one tests with zero prescribed space give (6) independently of the cap, and conjugating the adjoint equation gives the transpose residual for \(v\).

At each fixed cap the \(o(n)\) sites excluded from the probe law outside \(E\) cost \(o(1)\) in the second moments.
The two diagonal blocks are uniformly positive by (6) and the joint kernel bounds.
A positive lower bound on the \((q+1)\)-st eigenvalue would give \(q+1\) successive distances bounded below with positive probability by the cap and the second moment in the remaining leading space.
For a lower bound \(c_1>0\) on the resulting least singular value, the original columns have least singular value at least \(c_1\min(r_1,r_2)/\sqrt n-O(e^{-a_0N})\).
This exceeds \(e^{-c_0N}\) eventually and contradicts (5).
Every limit covariance thus has rank \(q\) and invertible lower block, hence zero Schur complement.
The fitted \(H\) has a common bound independent of the fraction.
The mean of \(\bar\theta^2\) is \(\bar\rho_{ai,j}+o(1)\) by the two cutoffs and centering, so taking the conditional mean and the stacked left inverse gives the asserted fit.
The site maps are uniformly Lipschitz on each fixed parameter ball.
The site estimate supplies a uniform positive lower mass before the accuracy is chosen.
Compactness and irreducibility in F0406 v3 force a positive energy lower bound at that mass and the retained separation.
Taking the accuracy below it, then the erasure fraction sufficiently small, then the corresponding fixed cap gives the contradiction even with unrestricted values on \(T\).

### Sources

I found no unresolved source or attribution issue in the new reasoning.
The recorded matching theorem applies to real projections of the fixed-degree sign polynomials with growing disjoint matchings after rescaling.
The recorded skew congruence covers complex transpose-skew matrices in even dimension.
I used the source inspections at these scopes and the reviewed estimates above without a new audit of the original publications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0417_v1.md#statement) | Full hypotheses, singular order, probability limits, both tests and event restriction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0417_v1.md#border) | Complete argument starting with the signed decomposition, bounded enlargement, restrictions and lift. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0417_v1.md#adjust) | Linear correction, dimension, polar change, adjoints, source lists and finite counts. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0417_v1.md#restore) | Deterministic list, frozen offsets, parameter size, common threshold, pairs and transpose signs. |
| [Finding](#finding) | [Coefficient criterion](../../claims/Yin_C_F0417_v1.md#signed) | All old tests, extensions, cap, probe law, covariance, fitting and energy contradiction. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0416_v1.md#statement) | Choice of sets, permitted data, both ranges and tail from the fixed index. |
| [Finding](#finding) | [Exterior bounds](../../claims/Yin_C_F0416_v1.md#choice) | Restricted and full outputs, frozen tests and enlarged erasure sets. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0416_v1.md#visibility) | Equation (8) at width one, both orientations and ordinary mass after erasure. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0416_v1.md#joint) | Fixed widths, finite sources, adjoints and all functionals. |
| [Finding](#finding) | [Good sites](../../claims/Yin_C_F0406_v1.md#selection) | Joint cutoff and selection of typical frozen data. |
| [Finding](#finding) | [Restoration hypotheses](../../claims/Yin_C_F0410_v1.md#statement) | Extra coordinates, offsets and event interpretation, with the stated count replacement. |
| [Finding](#finding) | [Linear observations](../../claims/Yin_C_F0410_v1.md#linear) | Countable tests and simultaneous ranks at all bounded counts. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_F0410_v1.md#threshold) | Finite cut and dimension recurrence including zero count. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0410_v1.md#pair) | Old gaps, leading coefficients with offsets, return witnesses and first-index test. |
| [Finding](#finding) | [Symmetry](../../claims/Yin_C_F0410_v1.md#symmetry) | Symmetric event and even skew case. |
| [Finding](#finding) | [Probes](../../claims/Yin_C_F0407_v1.md#statement) | Weighted direction law and necessary condition (3). |
| [Finding](#finding) | [Field](../../claims/Yin_C_F0407_v1.md#field) | Extra lists at arbitrarily small exponents and surviving observation dimension. |
| [Finding](#finding) | [Pair graph](../../claims/Yin_C_F0407_v1.md#rank) | Equation (11) at one exceptional direction and ranks for larger counts. |
| [Finding](#finding) | [Signed distances](../../claims/Yin_C_F0406_v3.md#statement) | The two definitions in (1) and the common phase convention. |
| [Finding](#finding) | [Old data](../../claims/Yin_C_F0406_v3.md#selection) | Deletion, scaling, parameter tests and order of selection. |
| [Finding](#finding) | [Covariance fit](../../claims/Yin_C_F0406_v3.md#fit) | Eigenvalue test, bounded regression and conditional averaging. |
| [Finding](#finding) | [Phase identification](../../claims/Yin_C_F0406_v3.md#algebra) | Uniform positive energy from mass, active norms, irreducibility and separation. |
| [Finding](#finding) | [Extension](../../claims/Yin_C_F0403_v2.md#gaps) | Exact eliminated equations and preserved exterior residual. |
| [Finding](#finding) | [Product minimum](../../claims/Yin_C_F0406_v2.md#normalize) | Separate normalization and simultaneous site cap. |
| [Finding](#finding) | [Rectangular test](../../claims/Yin_C_F0411_v1.md#flat) | Width one, zero prescribed space, unrestricted erased coordinates and cap-independent constants. |
| [Finding](#finding) | [Site relation](../../claims/Yin_C_F0408_v1.md#statement) | Full old pencil, both residuals, uniform mass, energy accuracy and simultaneous parameters. |
| [Finding](#finding) | [Weighted signs](../../claims/Yin_C_F0405_v1.md#signs) | Difference truncation and second moments at permitted positions. |
| [Finding](#finding) | [Matching theorem](../literature/MNV16/Yin_U001.md#matching-rank) | Journal PDF p. 3, Definition 1.5 and Theorem 1.6 in the inherited sign estimates. |
| [Finding](#finding) | [Skew pairing](../literature/You61/Yin_U001.md#skew-congruence) | Printed p. 694, equations (2)–(3), including the zero multiplicity in even dimension. |

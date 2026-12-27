---
author: Yin
---

# Independent review of the signed rank condition with unrestricted diagonal corrections

## Finding

At 2026-12-27T09:21 UTC I completed an independent mathematical review for Yin of the [candidate dated 2026-12-27T09:11](../../claims/Yin_C_F0723_v1.md#decision-many-diagonals-candidate).
I worked in a separate agent context with no part in development, using the fixed statement and proof, their specified inputs, the linked definitions and source facts, and the applicable rules.
I received no prior findings or development dialogue.

**Verdict.** The argument establishes the full stated conclusion under the displayed signed rank hypothesis.
I found no unresolved mathematical step or required repair at the inspected inputs.
This includes all strict flags, arbitrary coupling over sizes, the finite Moore–Penrose convention, convergence in probability, convergence of the means and the stated moments of the centered errors.
The finding concerns this Claim within Axis B.
It supplies neither an almost sure assertion for arbitrary couplings nor a resolution of the full Task.

### Diagonal data and two scales

Changing an upper row group still costs rank at most two under minimization over the whole diagonal.
The finite sign selection by concentration and the matching square use this bound and disjoint row and column sets, respectively.
The matched bits survive every diagonal choice.
After replacing the off-diagonal entries by their medians one may minimize over all \(n\) diagonal parameters by closed rank strata and compact least-norm tie breaking.
Antisymmetrization at positive sign costs a factor two.
At negative sign, on any principal block of size \(b\) with correction at least \(\epsilon\), the truncated matrix has at least \(b-o(n)\) eigenvalues at least \(\epsilon\).
The remaining absolute sum is bounded by \(\sqrt{o(n)}\,O(\sqrt n)=o(n)\), while the absolute diagonal sum is \(o(n)\).
This forces \(b=o(n)\), also for the other tail by negation.
Reassignment changes only a sublinear rank and preserves the strict upper product law conditional on the diagonal path.
Dropping a vanishing fraction at each loss of affine dimension terminates in at most \(g\) steps.
A single remaining value gives exactly the scalar hypothesis.

For positive affine dimension the lower bound on the loss from the largest singular direction of \(M\) grows as \(2\delta\log\|M\|+O_n(1)\), allowing a slight reduction of \(\delta>r\epsilon\).
The determinant reward is at most \(2r\epsilon\log\|M\|\) at large norm.
Projection of the center permits unconstrained stationarity at a minimum in the hull.
The translation and left matrix variations give (1), including the scalar mass by taking the trace.
Conjugating the covariance by \(M^{-1}\) bounds \(\epsilon M^{-1}M^{-\mathsf T}\) by the squared diameter times the identity.
No uniform lower bound on the original distances is needed.
Rebasing at a regular site preserves both covariance bounds by an invertible shear.
The finite pool construction then gives the same positive lower bound up to the interval fraction on the ordered initial segments, by rounding separately on the finite common refinement.

On \(J\) the regularity loss and at most \(r\) hyperplane reductions leave the asserted fraction.
The second normalization in its own hull gives bounded \(M\tau'_b\) by the diameter bound in global normalized coordinates.
A singleton hull uses the scalar mask alone.
Only signed factors without an ordinary prefix require this restricted list.
For the identity drives the preliminary global second moment survives deletion of a sufficiently small fixed fraction by boundedness.
For the two positive fractions of observations used later, the comparison scale can instead be chosen after those fractions are known.

### The rectangular estimate and equality in the dimension test

In (3) on a line, projecting away the single drift image at each site leaves at least the excess above one of its high spectral dimensions.
Summing gives (5) with lower bound \(\lambda\nu\).
Boundedness and double counting on the largest input sites give linearly many receiving rows with linearly many visible coefficients in a single component and color per row.
The component and color may differ by row.
One can fix the subset of such rows by an exponential union.
The coefficient condition for a witness is unchanged by permuting copies within a row, and the output patterns have only the input and translation parameters of the cap proof.
The scalar clipped estimate is applied to each input coordinate before the bounded receiving maps.
This gives the same cap without a bound on the exceptional inputs.

For the resulting common plane of dimension \(r'\), the old image costs at most \(r'|O|\).
The discarded rows, sites of arbitrarily large inputs, translations and high singular spaces cost less than half the margin after choosing their fractions small.
Applying this count to the spectral projection gives (6).
The old drift identity uses the common plane projection commuting with the scalar site matrices before application of the block diagonal \(N_j\).
It bounds the projected noise trace below by the right side of (6) divided by \(1+9g\).
On fresh rows the covariance on that plane is transported by the actual \(B_{ij}\), with uniformly bounded net error.
The real Gaussian comparison therefore has the same positive fraction of directions even for degenerate pseudovariances.
At fixed deleted sets one conditions only on the independent data and incident records.
Both copied-row and fresh Gaussian exponents can pay for the prescribed exponential menus, with the marginal estimates imposed once.
The exceptional input set can depend on the input, which suffices for the later simultaneous exterior inequalities.

In (9), applying the equation first to \(G_h F_{aa}\) and expanding \(F_{aa}D\) yields the indicated two opposite noise signs.
The final drift there and the even contribution to the odd equation each cancel a pair of orientation signs and tend to zero in list coordinates.
The finite word bounds give bounded maps between the quotient spaces, even if numerical ranks vary.
The silent coordinate makes the observed scalar independent of the positive words.
The amplified substitutions and restriction to the ordinary equations have the bounded inverses and right inverse needed to pass the spanning identities to a limit.

At positive \(\alpha\), projection to the ordinary equations has invertible triangular substitution.
Thus the dimension gain is nonnegative there.
If its mean were nonpositive, the possible deficit on mass at most \(2r\epsilon\) could not pay even a gain of one on every doubly positive observed row.
At an equality row the amplified image of the plane fills the amplification of the coefficient image, so each single noise image has a preimage in the plane satisfying the bare equations too.
For pure even input, the odd inverse gives zero.
The scalar of the extended inverse vanishes on the preimages, testing all \(F_{uv}N_j\) and then all positive words by invariance.
Their uniform spanning bound eliminates the pure even part.

The plane is now a graph over an odd plane \(K\).
The odd substitution precludes a negative gain even at \(\alpha=0\), forcing equality almost everywhere.
Projection to the odd image is then bijective.
Hence the same preimages \(y_u(H)=y(HF_{uv}N_j)\) in \(K\) and their graph lifts work at almost every row for a fixed \(y,j,v\).
This permits separation of the mask coefficients by their two respective second moments.
For the \(\beta_h\) coefficient the three evaluations in the proof combine by the exact identity
\[
  G_h(I-F_{aa}D)F_{uv}N_j
  -G_h F_{aa}(\delta_{uv}I-DF_{uv})N_j
  +\delta_{uv}G_h F_{aa}N_j
  =G_h F_{uv}N_j .
\]
The combined relation holds before taking limits, requiring bounds only on the original evaluated products and the result.
The ordinary rows give \(\mathscr B\Lambda\mathscr B\) by further right actions.
The bare rows supply \(\Lambda'\mathscr B\), and \(\mathscr B\Lambda'\mathscr B\) already has bounded global expansions.
This exhausts the odd list and forces \(K=0\).
Fixed dimensions, compactness and lower semicontinuity of the counts above open thresholds give uniform positive thresholds and gain.

### Exterior recovery and terminal factors

With \(B_i=\mathcal U^{-1}(N(t_i-s)R\otimes I)\), (7) uses the left factorization of \(I-B_i^2\) by \(I-B_i\), and (12) follows on subtracting the auxiliary noises.
In (10) the coefficient of \(-\beta_{ih}\) in each noise coordinate is exactly the second entry of (11), including the sum over the inner auxiliary index.
For the smaller list, expanding the second copy of \(e_s^2\) leaves a positive final generator after a retained selector.
In (13), removing a final generator of \(W\) stays in the enlarged list, and for empty \(W\) the contracted second entry itself suffices.
Right multiplication by the ordinary products in \(B_i^2\) preserves the list.
The forces remain in (8) since a second sign cancels the first.
These checks do not separate the summands of the contracted entry.

For a large selected site in its own witness, summing its variances over the reserved interval gives at least the minimum eigenvalue of the interval mask sum times its stacked squared norm.
Each row contributes at most a constant times that same squared norm.
Thus a fixed positive fraction of rows have a positive lower bound in some color.
At a fixed stage the loss from the final support can be made smaller than this fraction, and the bad incidences cost \(o(n^2)\).
Independence of the Gaussian columns for different witnesses prevents variance cancellation even on earlier omitted inputs.
This verifies the truncated energy test in both ranges.
The fixed extra mask coordinates cost only a fixed factor in the pattern dimension and the clipped estimate.
A common omission is available by retaining a single violating mask family with a fixed fraction of the accumulated orders.
The translation span remains the same under rebasing.
The probes vanish on the reserved interval, so this choice is available before probing.
The two exterior inverses then halve the remaining support at polynomial cost per step, giving the asserted \(e^{C(\log n)^2}\) loss, including the terminal forces on sparse sites.

For (14)–(15) the identity \(B_s^{\,c}=-B(I+B)^{-1}\) makes the correction to the first \(K_j(s)\) start with at least two factors \(B\).
An odd surviving power has at least three, allowing the sign to be kept on the second.
The inverse in \(e e_s e\) is uniformly bounded in the \(e\) corner by convergence to its unit.
Inserting the retained \(e_s\) there splits the expansion of \(H_s A\).
Before it, a surviving global sign has an ordinary positive prefix.
After it, the only possible surviving sign comes from a block of \(B K_j(s)\) with its internal index still summed, because the remaining factors are ordinary at \(c\) or copies of \(e_s\).
This is precisely (13).
For the force transfer, \(T^\sharp p=Tp\) follows by multiplying the corner inverse by \(p p_s p\).
The positive output expansions and the initial noise of \(\mathsf D_s\) ensure that every \(F(c)\) before the retained \(e_s\) is followed by a noise.
A bare initial \(F(s)\) thereby gains an ordinary factor, and an initial sign already present in \(T\) is an observed one.
The remaining \(\mathsf T_s\) is ordinary.
This accounts also for silent layers on which there is no positive expansion of the full identity.

### Sparse input and the identity prescription

For the operator estimate, greedy projection off the enlarged translation space and previously chosen coordinates costs \(o(n)\) dimensions.
On \(D'=(r+1)(k+1)\) coordinates the compressed projection has Gram determinant at least \(4^{-D'}\) and eigenvalues at most one.
The tuple-constant subspace has dimension \(k+1\), so a unit input in the required subspace exists.
After projecting away translations, invert the tuple masks and sum squares, using that the squared moduli of the common entries sum to \(1/(r+1)\).
This bounds each constant force coefficient on \(p\).
The subsequent full test uses the predicted \(Z'\) only in the first estimate, leaving no output projection.

For the identity estimate each axis instead has a whole tuple of nonzero weights of modulus at least \(1/(3n)\) on disjoint supports.
Removing translations and dividing by these weights gives the constant target list for the directional count.
The omitted fraction for this count can be fixed small enough for the preliminary covariance to persist.
In (16) one must multiply the entire amplified \(P\) before extracting its designated block.
Indeed
\[
  (D_i\otimes I)(I-B_i^{\,c})P
   = \mathcal U(c)(I-(B_i^{\,c})^2)P
     -\sum_j (N_j\otimes U_j)(I-B_i^{\,c})P .
\]
The first term has the positive initial noise expansion through \(e\), and the second uses the observed initial signed factors at the preliminary scale.
Thus all drift and noise images of the particular correction have bounded coefficients in the fixed tested span.
The first basis vector at a failing site can be the target itself, with the separating row normalized to one on it.
Only its designated axis coordinates need to be absent in the complementary equations.
The other basis coordinates may enter the elimination.
The error bound uses the scalar correction directly and requires no division by the target norm.
The site dependence is affine in the given coordinates with common parameters, so the elimination determinant still has degree \(O(n)\) in a fixed number of parameters.
Independent cross columns can avoid both changed leaves, and the reverse weight \(O(1/(n b_n))\) per row is paid with the required old mark of probability \(b_n/n\).
The two signed identities therefore hold together at the alternative.

### One derivative test and the final comparison

The initial inverse uses the actual width, both Gaussian prefixes and the fixed channel coordinates at \(c\).
The median defect in the transposed equation lands in the translated ranges for arbitrary solution size.
Its rank is sublinear, preserving the needed full nullity bound.
The unprobed source coefficients are site independent and fixed by \(p\).
All incident menus, ordinary estimates, reverse tests and the Gaussian implication can be imposed on the original samples before taking sections.
The primary row argument uses full rows including both orientations.
Choosing successively among a fixed top fraction gives bounded representations on a positive fraction by triangular substitution, also when the span stops growing.
The same observed set then gives one \(s_R\) for the finite right list.

The product alphabet takes one exchange per direction pool in each position.
Its injection loss is \(O(1/n)\) at fixed counts, and the rank charge is per star.
The residue modulus exceeds \(2q(h_2+1)\), ensuring actual equality of border widths on the compared members.
Grouping the cleared coefficients and determinant at the prescribed point bounds both ratios on the retained cube, including a zero coefficient maximum.
The reverse losses can be chosen for the whole finite set of middle maps and primary rows.
The two edge changes at one secondary center use the same \(K(i)\).
Its affine formula defines the columns in (17) for every center and leaf, including unsuccessful pairs.
With the labels \((a,h)\) taken together, the common direction estimate gives a single \(i_0,J,Z'\).
The coefficients of the prediction use only the two edge records, the given directions and the replacement choice.
The exposed center set costs \(O(n/b_n)=o(n)\) sites.

The sparse test on this \(J\) supplies one \(s_L\) for all left multipliers and all rows.
For \(k'\le\lceil(\log n)^9\rceil+\dim Z'\) both the support bound and \(k'\log n=o(g_0)\) hold.
The observation menus may be exponential, since the singular value filter pays their logarithm.
For coefficient recovery only polynomially many polynomials occur, since (15)–(16) use the chosen site values and common data and there are at most \(n^3\) triples per letter.
The filter is simultaneous in the rows, so at zero coefficient norm one may send the auxiliary positive normalization to zero on the same event.
Block diagonality leaves opposite groups paired, as required for multilinearity.
Failure of all common triples would persist on the positive section giving (17), contradicting the implication at its base.

After removing the scalar sign, (18) has the prescribed active supports by \(H_s e=H_s\) and the flip.
The difference between the resulting marked sum and \(D_*\) is uniformly \(o(1)\).
Regularity of \(i_0\) at the comparison scale also bounds the coefficients of its signed insertion in the global directions.
In \(T_*\widetilde D\) any single remaining sign is internal, and the corner inverse has bounded coefficients by its characteristic polynomial.
Thus right multiplication by \((T_*\widetilde D)^{-1}T_*C\) gives exactly \(C\).
This also works for its flip before undoing polarization.
The triples can vary between multilinear parts since the final direction is the same.

The real compression annihilates the median defect and the excluded coordinates.
On its support the extra normalized diagonal matrices are bounded and real symmetric.
The channel sign changes under the flip cancel for negative letters, so the paired center is fixed.
Products and reversals stay in the two finite lists, and individual components remain in the unshifted corners.
The single-class stack estimate applies on the original letters with its own initial omission.
Channel changes have identity diagonal layers, preserving the complementary minor count, and the added bounded diagonal factors preserve the tail bounds.
The fixed formulas leave the inverse polynomial degree \(O(1+\dim E)\) after clearing.
No invariance under the individual diagonal values enters the compression.
If there are no active channels the empty comparison applies directly.

The preliminary scale fixes the cut and identity constants before the section and incidence tolerances.
The comparison scale can then meet both observation fractions and the dimension loss requirement.
At each fixed tolerance, the pointwise argument integrates on each compact and its finitely many sheets by bounded reverse Fatou and Markov.
A slow diagonal choice retains vanishing shifts and normalized direction lengths, with level-independent site exclusions.
The two rank costs remain \(o(n)\) in logarithms, in particular \(O((1+g_0)\log n)=o(n)\) at the last ranks.
The determinant comparison gives the potential in area up to one scalar with factor \(m\) in normalization by \(n\).
The disk-centered kernel bound gives a uniform local \(L^2\) bound after centering.
Convergence in area to a finite function bounds the remaining constants, so uniform integrability gives local \(L^1\) convergence for the Laplacian argument, with \(2\pi m\) restoring probability normalization.
Conditional subsequences and bounded convergence return the one-size conclusions in any coupling.
Bounded continuous tests and bounded continuity of the centered kernel into each disk space give the mean and moment conclusions.

**Source scope.** I checked the fixed mathematical inputs at their uses below.
For measurability, [Coste, October 2002, Theorem 2.6, printed p. 28](../literature/Cos00/readme.md#ordered-real-field) applies to the rank and choice formulas with real parameters, since rational scale parameters allow the exponentiated objectives to be compared by polynomial inequalities on the invertible domain.
I relied on the recorded source statement and the indicated fixed input results.
I found no missing substantive source for the new steps.
This review does not re-audit the underlying literature proofs or all earlier Claims recursively.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full statement](../../claims/Yin_C_F0723_v1.md#statement) | Signed diagonal condition, realizations, flags, coupling and all probability and centered limits. |
| [Finding](#finding) | [Complete proof](../../claims/Yin_C_F0723_v1.md#argument) | Entire argument through the limit at the dated candidate revision. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0723_v1.md#normalization) | Diagonal selection, affine dimension and both weighted normalizations. |
| [Finding](#finding) | [Receiving maps](../../claims/Yin_C_F0723_v1.md#finite) | Site-dependent cap, projected covariance, sample menus and fixed threshold estimate. |
| [Finding](#finding) | [Reference lists](../../claims/Yin_C_F0723_v1.md#words) | Local hull, permissible signed factors and bounded expressions. |
| [Finding](#finding) | [First recovery](../../claims/Yin_C_F0723_v1.md#system) | Equation (9), equality on the two systems and uniform dimension gain. |
| [Finding](#finding) | [Exterior recovery](../../claims/Yin_C_F0723_v1.md#exterior) | Equations (10)–(13), summed auxiliary index and masked inversion in both ranges. |
| [Finding](#finding) | [Reference transfer](../../claims/Yin_C_F0723_v1.md#transport) | Equations (14)–(16), sparse and identity tests and interpolation with varying targets. |
| [Finding](#finding) | [Center](../../claims/Yin_C_F0723_v1.md#comparison) | Signed corner algebra, actual compressions and degree bounds. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0723_v1.md#incidence) | Pointwise comparison, common labels, operator test and exact recovery of the directions. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0723_v1.md#limits) | Order of tolerances, area, rank reduction and probability conclusions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation and trace convention only. |
| [Finding](#finding) | [Array definitions](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments, (L-off) and (D-trunc). |
| [Finding](#finding) | [Finite diagonal theorem](../../claims/Yin_C_F0703_v2.md#statement) | Realization, flags and conclusion conventions. |
| [Finding](#finding) | [Matching test](../../claims/Yin_C_F0701_v1.md#off) | Disjointness from every diagonal and deterministic signs. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0701_v1.md#choice) | Measurable rank minimization and uniform truncated estimates. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_F0701_v1.md#reduction) | Conditional law, rank cost and signed increments. |
| [Finding](#finding) | [Scalar case](../../claims/Yin_C_F0698_v1.md#statement) | Remaining affine dimension zero. |
| [Finding](#finding) | [Rectangular hypotheses](../../claims/Yin_C_F0700_v1.md#statement) | Common input dimension and scalar array assumptions. |
| [Finding](#finding) | [Largest sites](../../claims/Yin_C_F0700_v1.md#cap) | Copied rows, clipped complement and cost. |
| [Finding](#finding) | [Conditional tests](../../claims/Yin_C_F0716_v1.md#rectangle) | Incident records and exponential union. |
| [Finding](#finding) | [Covariance plane](../../claims/Yin_C_F0700_v1.md#planes) | Trace-one normalization and small sampled set. |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0700_v1.md#old) | Rank cost and Hilbert–Schmidt comparison. |
| [Finding](#finding) | [Fresh covariance](../../claims/Yin_C_F0700_v1.md#cross) | Independence, realification and net bounds. |
| [Finding](#finding) | [Moving selectors](../../claims/Yin_C_F0694_v1.md#selectors) | Fixed channels, positive words and the two changes at the reference. |
| [Finding](#finding) | [Physical equations](../../claims/Yin_C_F0707_v1.md#observations) | Actual doubled sources, transpose errors and compression. |
| [Finding](#finding) | [Finite generation](../../claims/Yin_C_F0695_v1.md#lists) | Bounded word lists and exposing a first or last noise. |
| [Finding](#finding) | [Observed extension](../../claims/Yin_C_F0706_v1.md#compact) | Intertwining, bounded inverses and spanning at limits. |
| [Finding](#finding) | [Scalar error](../../claims/Yin_C_F0695_v1.md#statement) | Observation and force distances with arbitrary rows. |
| [Finding](#finding) | [Silent coordinate](../../claims/Yin_C_F0706_v1.md#lists) | Distinction of the observed scalar from positive words. |
| [Finding](#finding) | [Common direction](../../claims/Yin_C_F0720_v1.md#statement) | One index and incident menu for all labels. |
| [Finding](#finding) | [Exterior tests](../../claims/Yin_C_F0419_v1.md#exterior) | Accumulated witnesses and both support sizes. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0419_v1.md#direction) | Variance, truncated energy and cost with bounded masks. |
| [Finding](#finding) | [Site schedule](../../claims/Yin_C_F0706_v1.md#preparation) | Single omission and additional masked probes. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0680_v1.md#exterior) | Recovery by successive exterior inverses. |
| [Finding](#finding) | [Marked identification](../../claims/Yin_C_F0694_v1.md#words) | Supported inverse pair and repeated letter. |
| [Finding](#finding) | [Sparse forcing](../../claims/Yin_C_F0706_v1.md#operator) | Recovery of source coefficients on a restricted input space. |
| [Finding](#finding) | [Signed exchange](../../claims/Yin_C_F0698_v1.md#observation) | Two identities at the alternative and contraction at the base. |
| [Finding](#finding) | [Identity sources](../../claims/Yin_C_F0695_v1.md#drives) | Supported projection and directional count. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0696_v1.md#correction) | Unit normalization on a possibly small target. |
| [Finding](#finding) | [Complementary equations](../../claims/Yin_C_F0696_v1.md#rectangle) | Exact annihilation and fresh rectangle exposure. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0696_v1.md#count) | Common parameters, designated coordinates and rank gap. |
| [Finding](#finding) | [Reverse cost](../../claims/Yin_C_F0696_v1.md#reverse) | Weight of a prescribed exchange with two additional leaf conditions. |
| [Finding](#finding) | [Physical ranges](../../claims/Yin_C_F0703_v2.md#directions) | Median and omitted images as translations. |
| [Finding](#finding) | [Stack estimate](../../claims/Yin_C_F0705_v1.md#statement) | Original letters, one class and further compressions. |
| [Finding](#finding) | [Rank and limit](../../claims/Yin_C_F0703_v2.md#limit) | Both rank reductions, conditional convergence and centered potentials. |
| [Finding](#finding) | [Flip](../../claims/Yin_C_F0707_v1.md#paths) | Substitution change and reversal of inverse blocks. |
| [Finding](#finding) | [Individual spaces](../../claims/Yin_C_F0694_v1.md#fixed) | Both fixed corner memberships. |
| [Finding](#finding) | [Paired algebra](../../claims/Yin_C_F0694_v1.md#algebra) | Anti-involution, numerical basis and symmetric center. |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_F0694_v1.md#polynomial) | Flag balance including off-diagonal entries. |
| [Finding](#finding) | [Logarithmic tails](../../claims/Yin_C_F0694_v1.md#tails) | Bounded increments and retained singular products. |
| [Finding](#finding) | [Spectral dependence](../../claims/Yin_C_F0694_v1.md#degree) | Common clearing and degree after the new factors. |
| [Finding](#finding) | [Derivative implication](../../claims/Yin_C_F0720_v1.md#derivative) | All three hypotheses on the original balls. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_F0698_v1.md#inverse) | Actual Gaussian prefixes and complementary ranks. |
| [Finding](#finding) | [Nullity](../../claims/Yin_C_F0626_v1.md#variables) | Uniform singular bound before completion. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0703_v2.md#sites) | Two products, omissions and probe ranges. |
| [Finding](#finding) | [Primary comparison](../../claims/Yin_C_F0703_v2.md#primary) | Signed contraction on a single member. |
| [Finding](#finding) | [Product alphabets](../../claims/Yin_C_F0713_v1.md#argument) | Simultaneous exchanges in the independent primary pools. |
| [Finding](#finding) | [Positive section](../../claims/Yin_C_F0664_v1.md#positive) | One common primary tuple and section mass. |
| [Finding](#finding) | [Probe filter](../../claims/Yin_C_F0720_v1.md#probe) | Order of conditioning, zero norm and polynomial coefficient test. |
| [Finding](#finding) | [Full rows](../../claims/Yin_C_F0698_v1.md#primary) | One representation for both orientations and all occurrences. |
| [Finding](#finding) | [Border width](../../claims/Yin_C_F0630_v1.md#dimensions) | Residue bound for all compared stars. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0630_v1.md#grids) | Injection replacement and fixed positive mass. |
| [Finding](#finding) | [Pointwise grouping](../../claims/Yin_C_F0720_v1.md#corner) | Determinant and coefficient heights at a fixed level. |
| [Finding](#finding) | [Positive returns](../../claims/Yin_C_F0716_v1.md#argument) | Common replacement leaf for a positive fraction of marks. |
| [Finding](#finding) | [Empty comparison](../../claims/Yin_C_F0627_v1.md#assembly) | Zero active order and the determinant normalization. |

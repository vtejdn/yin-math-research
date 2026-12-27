---
author: Yin
---

# Rotating upper entries with a bounded part of the fluctuations

## Finding

At 2026-12-27T12:03 UTC an isolated Codex reviewer for Yin checked the whole statement and argument of [the 11:56 candidate](../../claims/Yin_C_F0743_v1.md#decision-rotated-subpower-candidate), including the examples.
I had no role in developing the proof.
I read the fixed candidate, its indicated inputs and the linked definitions and facts needed to check the applications, without development discussions, defenses or prior review findings.

**Verdict.** The proof supports the stated almost sure weak convergence, convergence of the means and all the centered potential conclusions on the specified coupling.
I found no remaining mathematical gap requiring closure for this Claim.
The size assumption on that coupling matters to the proof.
An application to every coupling needs the assumption on every such coupling, as in the two sufficient cases given.
The result leaves the wider Axis B problem and ordinary uncentered convergence outside its affirmative conclusion.

### The event on the original samples

At each size it suffices to retain the joint law of \((\xi,b)\) from the conditional experiment, since \(\mathbb E(\xi\mid b)=b\).
One can therefore lift the original sample by a conditional distribution on finite-dimensional real coordinates.
Independence of the records across unordered pairs is a property of the single-size law.
The conditional covariance may vanish on some records.

For the norm test, centering the clipped entries on the matrix scale costs a mean matrix of Frobenius norm \(O(\ell^{-C_0})\), since each removed mean is at most \(\mathbb E\|\xi\|^2/(n\ell^{C_0})\) on this scale.
After division by \(2\ell^{C_0}\) the independent centered entries have modulus at most one and second moment \(O(1/n)\).
For \(k=\lceil\ell\rceil\) the trace moment bound gives failure probability at most \(n(4Ck/\ell^2)^{2k}\) at \(\ell^2/4\), which is summable.
Restoring scale and means leaves room in \(\ell^{C_0+2}\).
Eventual equality to the original triangles uses (2) only after this estimate.

For the fixed-input Fourier and squared norm tests, two copies with the same offset differ by bounded centered fluctuations with unconditional difference covariance at least \(2ce^{-2a_n'}I\).
The fourth moment estimate uses independence across columns and the bound on each such difference.
The full entry can remain unrestricted in both calculations.
The triangle bound is used to approximate witnesses on the norm event, with nets fixed before the tested pairs.
Projecting the independent Gaussian lists conditional on the arrays also preserves the required law.
This proves the extension to (2) without requiring summable exceptions for (2) itself.
The rate gives \(h(v+a_n')=o(s)\), \(h\rho=o(1)\) and \(v+a_n'=o(\rho s)\), including when \(h\) stays bounded.

### Simultaneous substitutions and forces

The two orders on the first component give the positive reference by addition and the negative reference with its factor \({\rm i}\) by subtraction.
For the chosen sign the real divisor has modulus at least \(2|a_j|/\sqrt 2\ge1\).
In one order alone each orientation rescales the letters by nonzero scalars.
At a common multiple of the needed orders, the product of the finitely many determinant polynomials for the groups and orientations is nonzero and cannot vanish on all real matrix entries.
Thus the two one-order summands and the reference can all use real matrices.
A finite cover of the compact phase, weight and regular level data supplies the uniform choices on the subdivided charts, including the disks used in the comparison.
This avoids any reliance on pathwise convergence inferred just from a subsequence of phases.

At fixed order the real amplified substitution bounds the singular value on every real plane by the projection argument.
The kernel test then gives \(O(\rho n)\) nullities before stacking.
The [actual width](../../claims/Yin_C_F0681_v1.md#targets) is \(\dim\ker Q(W)\).
Splitting the two independent border lists into site columns, conjugating the second list for transpose forces, costs a fixed multiple of this width.
A deterministic \(O(\rho n)\) prefix therefore suffices for the full forces.
The [ordinary switching schedule](../../claims/Yin_C_F0730_v1.md#statement) can dominate that sublinear bound and the probe requirements.
Stacking incurs \(O(h\rho n)=o(hn)\) nullity and Gaussian coefficient costs.

The extra inverse blocks preserve each orientation and its flag.
Changing an order still multiplies the noise by the same commuting phase square and its conjugate, even for arbitrarily small amplitudes.
The reference blocks themselves are unchanged.
Hence the reference polynomial acts invertibly on each noisy diagonal factor, while all positive generators vanish on noiseless factors and padding.
Identical repetitions give only \(O(h)\) dimensions in the weighted spaces.
The two-level minors use the fixed reference alone.
Their sublevel loss at \(n^{-C h}\) is bounded by a fixed constant times \(h^2\max(1,V)^h n^{-C\zeta h}\) for chart area \(V\) and fixed \(\zeta>0\).
Taking \(C\zeta>3\) suffices.
Multiplication over the other levels retains positive length, costs \(\exp(O(h^2\ell))\) in coefficients and uses \(O(h)\) symbols.

### Observations and the quotient

For \(U\) in (3) write \(Q_U:\mathbb C^D\to\mathbb C^D/U\) for the quotient map.
For a row \(f=\bar f Q_U\), every short measurement \(f\mathbb N_\lambda^\sigma T_w x_l\) vanishes at \(l\in P\), including the empty word there.
Each word and placement at a source site gives one stacked vector, so the loss is at most \(K\) independently of the level count.
The left pool supplies the minus observation and the right pool the plus observation.
After at most \((D+1)m'\le\lambda_0 n/8\) exceptions in total, each still supplies at least \(\lambda_0 n/2\) observations outside \(P\).
The recovery bound has \(H_*\le\sqrt n\), giving the asserted \(n^2\) bound since \(s\le\ell\).
It also bounds terminal words at the source sites precisely because the selectors use positive lengths.
The weight cost \(\omega^{-O(h)}\), Gaussian subtraction and polynomial inverse of the joint scalar drive matrix preserve the stated exponential bound on individual targets.
The [first-noise inclusion](../../claims/Yin_C_F0695_v1.md#lists) extends it to drift images.
If every listed noise image vanished on a level, every listed drift image there would vanish as well.
The invertible substitution would then force every target on that level to vanish.
The separate axis and level placements give the required dimension, with zero targets requiring no prescription.

A functional vanishing on the surviving quotient columns may be multiplied by any scalar in this test, so their span contains \(Q_U\mathcal U\).
Its dimension is at least \(hb_0-K>0\).
The determinant-maximizing rows detect every unit row at size at least \(1/\sqrt D\) on at least \(m'+1\) sites.
The Gram lower bound after another \(m'/2\) deletions follows, and the column norm bound gives initial regularized log determinant \(O(h\ell)\).
The leverage deletion count divided by \(m'\) is \(O(h^2\ell e^{-s/2})=o(1)\).
Normalizing by the surviving Gram sum divided by \(n\) gives the required covariance identity and \(\max_{l\in J_1,\lambda}\|\Lambda w_{l\lambda}\|/\sqrt n=O(e^{s/4}/\sqrt n)\).
On the full preimage \(B\) the kernel is exactly \(U\).
No bound on a section of \(Q_U\) is used.

### The rank loss and the area estimate

All selected centers and leaves lie outside \(E\).
Choosing centers disjoint from the union of their assigned leaves costs only the fixed graph fraction since every induced graph has average degree at most \(2k_0\).
For fixed sets the rectangle \(I\times J_1\) uses distinct pairs, and the sign at each column is independent of the receiving row.
Conditional on the exposed offsets the remaining draws are independent by pair.
Concentration over the offset records supplies the conditional covariance test for the lists before sampling the table.
Its exponent \(e^{6as-2a_n'}\) dominates every power of \(\ell\).
The real width satisfies \(r_0\le R\le2r_0\) because the discarded trace is \(O(h e^{-4as})=o(1)\).
The copy count has logarithm \(O(hs)=O(\ell)\), and the occupancy loss adds \(O(Ra_n')\) per row.

The old system retains all \(Dn\) inputs.
For its rank one may ignore the input columns \(J_1\), leaving the full square restricted to \(I_0\) and \(J_1^c\).
The reflected fresh positions have their rows in \(J_1\), so this restriction is exposed.
Deleting the rows and columns loses at most \(D(n-|I_0|)+D|J_1|\) from the full rank.
The equations themselves keep the offsets on \(J_1\) and the original contributions of \(E\setminus J_1\).
No correction moves those columns or the assigned leaves.
Every variation in a failed slot along its normalized target changes the old sides in \(B\), where the lifted real list, viewed over \(\mathbb C\), and the kernel basis span \(B\).
Thus the \(b_0\) residuals per failed pair vary independently with the old equations fixed.
The normalized change at the original witness is smaller than every inverse polynomial by (4), the triangle bound and the factor \(\exp(-n/\ell^7)\).

After cancellation of \(R|I_0|\) by word averaging, the extra cost apart from the failure multipliers is at most
\[
 Kn+D(n-|I_0|)+(D+Rg)|J_1|+o(hn)
 \le Kn+B_*hn[\delta_1+(4+4g)\lambda_0]+o(hn).
\]
Here the kernel costs at most \(K\) per row, the common lifts cost \(O(h^2)\), and the list coefficients cost \(Rg|J_1|\).
The [width surplus](../../claims/Yin_C_F0727_v1.md#prescription) uses \(d_*=2td^2\) for \(t=1,2\) drives with one parameter per axis.
After paying \(d_*-1+s_0+m_0+s_1\) multipliers per failure, the gain is at least \(c_*\lfloor\tau n\rfloor\theta h/2\ge\gamma hn\) eventually.
The chosen \(A\) ensures \(K/h\le K/A<\gamma/8\) even at \(s=\ell\).
The relaxed witness on all rows can be restricted to the good rows of its own table, losing at most \(D\) equations per deleted row.
This permits the polynomial evaluation count with error \(O(hn(v+a_n'))=o(hns)\).
The leaves are assigned once over the levels, so \(aA\gamma/4>k_0+2\) absorbs their count.
The resulting bound times \((nV)^h\) is summable.
The loss \(O(n^{-h})\) is negligible against \(\pi^h n^{-h/2}\), uniformly over the required disks.

### Passage to the spectra and boundary cases

The marginal Lindeberg tests give the corresponding physical test by the finite sum bound, and perpendicularity gives variance \(1/n\).
The ordinary interior estimate and the primary candidate tests use these marginal hypotheses and the full covariance bound.
They require no former fixed-power fluctuation estimate.
An unused coordinate at zero weight may be dropped by projection, which preserves (1)–(2).
The two-drive least stretch comes from the [normalized transverse pools](../../claims/Yin_C_F0713_v1.md#records) before the weights are applied.
The label at each alternative uses its own simultaneous prescription on the original sample, with a fixed primary list over its disk.
The rare sections use the original product law of marks.
There is no conditioning of that law on eventual size control or on table success.

The two replacements compare sums at the same base with coefficients \(\chi^2,\bar\chi^2\) in the two orientations.
The determinant of their two-coordinate matrix at the distinguished leaf is \(a_j^2r_l^2+b_j^2s_l^2\), bounded below by the first-coordinate eligibility test.
For one drive the scalar divisor is \(r_l\).
Neither calculation divides by the transverse weight.
The height cost \(\exp(n/\ell^7)\) fits the fixed-width comparison, whose probes, degrees and common real exclusion do not involve \(h\).
The actual bordered inverse and the paired strict triangles thus give the two-level potential comparison, including the empty active case by the constant-factor argument.
Dividing by \(m\) restores the probability normalization.
Uniform local \(L^2\) bounds on differences upgrade convergence in product area to \(L^1\), and the Laplacian gives vague convergence to a probability, hence weak convergence.
The uniformly bounded [centered kernel](../../claims/Yin_C_F0510_v1.md#centering) in each finite disk norm then gives the centered limits and all asserted moments.
Integer radii and exponents suffice for a common event.
Bounded continuous tests give the mean limit.

For the standardized Bernoulli example the largest absolute coordinate is \(\sqrt{(1-p)/p}\le\sqrt n e^{-s/2}\).
The fixed vector length costs only a constant, \(a_n'=0\) works and \(\ell^{1-2\alpha}v\to0\).
The fair signs in the divergence example also permit \(a_n'=0\) and \(s=\ell\).
For \(n\equiv3\pmod4\) a primitive integer kernel vector of the skew matrix is odd in every coordinate.
Thus the pairing of its unit normalization with the first letter is real, nonzero by parity and at most \(\sqrt n e^{-n^2}\) in modulus.
The second component of every solution with input \((f,0)\) is the corresponding reciprocal times the kernel projection of \(f\), including for the minimum norm solution.
The trace therefore forces an eigenvalue of modulus at least \(e^{n^2}/n^{3/2}\), confirming the divergence of the disk averages.

**Source scope.** The fixed project estimates below supply the inputs used at their indicated interfaces.
I found no missing substantive source for the new argument.
This review takes the underlying fixed results as inputs and does not repeat their entire proof chains or audit their primary literature.
It supplies no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rotating components](../../claims/Yin_C_F0743_v1.md#statement) | All hypotheses, coupling, convergence assertions and both examples. |
| [Finding](#finding) | [Full argument](../../claims/Yin_C_F0743_v1.md#argument) | Whole proof from the eventual triangle test through the limiting measures. |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_F0743_v1.md#substitution) | Simultaneous real matrices, nullity, Gaussian widths, flags and level selection. |
| [Finding](#finding) | [Both pools](../../claims/Yin_C_F0743_v1.md#columns) | Short observations, quotient dimension, targets and Gram normalization. |
| [Finding](#finding) | [Sampling and comparison](../../claims/Yin_C_F0743_v1.md#count) | Old variables, rank losses, incidence, area and spectral transfer. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation question and output normalization only. |
| [Finding](#finding) | [Rotating realization](../../claims/Yin_C_F0732_v1.md#statement) | Fixed realization, component assumptions and change of the fluctuation hypothesis. |
| [Finding](#finding) | [Record law](../../claims/Yin_C_F0739_v1.md#statement) | Unconditional fluctuation covariance and rate. |
| [Finding](#finding) | [Divergence](../../claims/Yin_C_F0732_v1.md#example) | Zero-diagonal laws, singular inverse block and disk averages. |
| [Finding](#finding) | [Record extension](../../claims/Yin_C_F0739_v1.md#inputs) | Conditional realization on the original coupling. |
| [Finding](#finding) | [Ordered estimate](../../claims/Yin_C_F0741_v1.md#statement) | Two signs, visibility and fixed-order kernel alternative. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0742_v1.md#statement) | Weighted product hypotheses, width and both bounds in (2). |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0738_v1.md#clip) | Centering, trace moment and conditional copies. |
| [Finding](#finding) | [Fourier test](../../claims/Yin_C_F0741_v1.md#fourier) | Original pair laws in the fixed-input probability. |
| [Finding](#finding) | [Squared norm test](../../claims/Yin_C_F0742_v1.md#squares) | Fourth moments and nets on the norm event. |
| [Finding](#finding) | [Ordered nets](../../claims/Yin_C_F0741_v1.md#nets) | Uniformity and amplified kernel bound. |
| [Finding](#finding) | [Paired directions](../../claims/Yin_C_F0732_v1.md#directions) | Ordered generators, reference and repeated marker. |
| [Finding](#finding) | [Fixed orders](../../claims/Yin_C_F0737_v1.md#bounds) | Realification and simultaneous substitutions. |
| [Finding](#finding) | [Selectors](../../claims/Yin_C_F0737_v1.md#separate) | Reference expressions, pair minors and product area. |
| [Finding](#finding) | [Ordered prescription](../../claims/Yin_C_F0731_v1.md#statement) | Required targets, shared parameters and interior supports. |
| [Finding](#finding) | [Ordered columns](../../claims/Yin_C_F0731_v1.md#columns) | Two signs and enlarged reference target list. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_F0737_v1.md#scalar) | Source extraction, drift inclusion and independent slots. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_F0742_v1.md#quotient) | Joint short products, annihilator, surviving images and lift. |
| [Finding](#finding) | [Incidences](../../claims/Yin_C_F0736_v1.md#choices) | Selection fractions and choice of level count. |
| [Finding](#finding) | [Gram estimate](../../claims/Yin_C_F0736_v1.md#columns) | Quantile rows, leverage cutoff and normalization without subsampling. |
| [Finding](#finding) | [Conditional tables](../../claims/Yin_C_F0739_v1.md#table) | Real list widths, random covariances and occupancy. |
| [Finding](#finding) | [Offsets](../../claims/Yin_C_F0739_v1.md#count) | Corrections with offset columns retained. |
| [Finding](#finding) | [Differentials](../../claims/Yin_C_F0736_v1.md#equations) | Failed variations, unrestricted kernel variables and row restriction. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_F0736_v1.md#rank) | Polynomial rank bound and precision in growing width. |
| [Finding](#finding) | [Word count](../../claims/Yin_C_F0736_v1.md#probability) | Word averaging, assignments, measurability and relative product area. |
| [Finding](#finding) | [Sample preparation](../../claims/Yin_C_F0732_v1.md#sample) | Ordinary hypotheses, marks, primary packets and actual widths. |
| [Finding](#finding) | [Phase squares](../../claims/Yin_C_F0732_v1.md#weights) | Common base and elimination with one or two real drives. |
| [Finding](#finding) | [Spectral transfer](../../claims/Yin_C_F0732_v1.md#transfer) | Probe costs, real compression, volume and centered probability limits. |

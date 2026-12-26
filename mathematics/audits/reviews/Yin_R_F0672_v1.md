---
author: Yin
---

# Sparse derivative tests on a full flag with a possibly singular denominator

## Finding

At 2026-12-26T20:59 UTC I independently reviewed the full [statement](../../claims/Yin_C_F0668_v1.md#statement) and [argument](../../claims/Yin_C_F0668_v1.md#argument) in the [candidate of 2026-12-26T20:54](../../claims/Yin_C_F0668_v1.md#decision-sparse-candidate).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I received the fixed candidate, the scope of the Task and mathematical inputs, and the points to test.
I used those materials, the directly linked definitions and source facts needed below, and the applicable rules, without development discussions, defenses or prior review findings.

**Verdict.** I find the proof sufficient for both alternatives and all the stated convergence modes.
The signed product uses either of the two identities immediately **after** (S9) in the cited passage.
The reference to the multipliers “at (S9)” would be clearer with that specification, since using both inverse factors together would be incorrect.
The desired product is already given explicitly at the cited anchor, so I find no outstanding mathematical gap.
This review covers the sparse sufficient conditions on a fixed realization and flag, including noiseless factors and arbitrary extensions.
It gives no necessity result or completion judgment on the broader Task.

### Stable observations and residuals

With \(D\) channels the \(D\) copies have the fixed row \(a=(e_1^{\mathsf T},\ldots,e_D^{\mathsf T})\).
Applied to the stacked column \(b\), the row \(a(I_D\otimes R_0)\) gives precisely \(\sum_\nu\rho_\nu R_0 x_\nu\).
For the amplified minimal system the input row space times the inverse substitution is the output row space by the inclusions and equal dimensions.
Right multiplication by a normalized generator therefore preserves the input row space.
The images of the input row space under all noise generators span the annihilator of the common noise kernel in this system.
After each quotient the same argument applies, since the drift maps the removed kernel isomorphically to the removed output space.
Consequently a word with at least as many noise letters as removal steps takes the trace row into the final input row space.
Auxiliary matrix units allow extraction of any required block.
The stable power gives such words for \(R_0\), so the multiplied row is a bounded row on the final coordinates \(v\) on each regular compact set after the indicated exclusions.
This also gives zero on an empty quotient and needs no survival of \(a\) itself.

Let \(S\) collect the boundedly many sparse source sites.
First restrict to \(O\setminus S\).
The new missing terms use the free columns on \(T_0\cup S\), since the drift and site diagonals have no crossing terms.
Keep \(\lceil\rho n\rceil\) observed sites with \(0<\rho<\min(\eta/3,1/4)\).
In the finite system of C0622, projection off the finite common kernel at unobserved sites preserves every noise image, and the output projection there kills the resulting drift difference.
Restriction to the finite noise row span still determines \(v\) by bounded maps.
The two outputs of the vector estimate have norms bounded by \(CE\) and \(C\sqrt n L\), respectively.
The first bound uses exactly the residual **after** forming the weighted copies.
The free omitted columns in the estimate absorb the omitted forces regardless of their norms.
For a fixed small \(\xi>0\), scaling the vector test at fraction \(\xi/4\) bounds all except at most \(\xi n/2\) site norms of \(v\), including the sites in \(S\) among the possible exceptions, by \(C_\xi(E+\sqrt n L)/\sqrt n\).
For zero output, apply the test at every positive threshold.
Thus the squared tail past \(\lfloor\xi n\rfloor\) is \(O(E^2+n L^2)\).

Now work on all of \(O\) with the final quotient equations.
In the exterior estimate put the stacked noise images on \(O\) and cancel the omitted forces by inputs on \(T_0\).
Use the largest \(l\) sites, adjoining \(S\) only in the second range since \(S\) misses the reserved rows.
There \(l>m_n\to\infty\), so the enlarged set has at most \(4l\) sites.
If \(u_i\) are the decreasing site norms, injectivity of the stacked noise maps bounds the tested \(l\)-th norm below by \(c u_l\).
On the tested rows the remaining output consists of bounded drift and diagonal terms and the projected residual.
Hence
\[
                c_l l u_l^2\le C\left(E^2+\sum_{i>l}u_i^2\right).
\]
The recurrence for the tail plus \(C_0 E^2\) costs at most \(\exp(C(\log n)^2)\) because \(1+c_l^{-1}=O(\log n)\).
This proves (3), absorbing the factor \(\sqrt n\), with no dependence on the sizes of the rows or the sparse forces.

For (4) at least \(\eta n/2\) first sites each have at least \(\eta n/2\) admissible second sites, by counting pairs.
Apply (3) at fraction \(\eta/2\) first with rows \(a_\nu y_\nu(i)^{\mathsf T}A\), fixing the first site.
The resulting bound holds for every \(l\) at all those first sites.
For each such choice of \(l\) use the transposed system with rows \(a_\nu(A R_0 x_\nu(l))^{\mathsf T}\).
The transposed substitution places \(L_0^{\mathsf T}\) in its stable input ideal.
Conjugating the Hermitian letters transfers the ordinary estimates, and transposing the resulting scalar gives the order \(L_0 A R_0\).
Both applications have zero residual and are simultaneous in the rows, even for sample-dependent scalars.

### The inverse and the two orientations

In the original three groups the last equation for a middle source has zero right side even after undoing the upper triangular output change.
For the Gaussian border \(UV^*\), projection onto \(\ker Q\) forces the coefficient \(V^*u\) to vanish because the projection of \(U\) is bijective there.
The reversed transpose uses the conjugate of \(\ker Q^*\) and the other transverse list.
Thus the unbordered equations hold on both sides before restriction, with only coordinate sources in the changed bases.
The omitted columns have the required form after restriction.
The ordinary schedule can include all exceptional negative diagonals before the enlargement.
The expected exceptional fraction tends to zero by bounded convergence, so concentration of the independent site indicators gives exponentially small failure at each fixed stage.
The schedule can be delayed deterministically, and the choice of sites uses only diagonals and edges touching the reserved interval.

At fixed width, differentiating the inverse gives the minus sign and the two coefficients \(\omega,\bar\omega\) of (5), including changes of letters in \(Q\).
In a fixed probe monomial, assigning the factors to the slots of the differentiated and undifferentiated pairings leaves only a bounded number of terms.
The undifferentiated entries supply scalars independent of the two tested site indices for that monomial.
The remaining two columns are the raw inverse and its transpose applied to coordinate sources.
This expansion preserves all variable identifications.
For two directions the modulus of the determinant of their scalar system is \(2|\operatorname{Im}(\omega_1\bar\omega_2)|\).
The inverse therefore costs at most \(e^{b_n}\) in maximum norm.
The designated product (13) on the chosen mark gives exactly the repeated coordinate insertion, up to a nonvanishing field scalar with bounded reciprocal on the regular compact set.

In the signed case the direct sum with reversed columns solves the combined equations and their transpose on the ordinary rows, including contributions from omitted sites.
Its observation is \(U_{il}+\sigma_*U_{li}\), controlled by one direction since \(\bar\omega=\sigma_*\omega\).
For clarity, let \(B_a=\mathbf D_{a,h}N_*\mathbf C_{a,t}\) at the marked nonzero entry.
The first product following [C0653 (S9)](../../claims/Yin_C_F0653_v1.md#recovery) reads
\[
  (\mathbf C_{a,j}\mathbf D_{a,h})N_*
  (\mathbf C_{a,t} B_a^{-1} S_a\mathbf D_{a,k'})
       =\mathbf C_{a,j} S_a\mathbf D_{a,k'} .
\]
Both outside factors are stable, the left one by (S4).
Taking instead the two inverse factors displayed in (S9) together would give \(S_a B_a^{-1} S_a\) in the corner.
The second component of the correct product contracts \(x_\nu(i)\) against \(y_\nu(l)\).
Transposing that scalar reverses both the channel coordinates and the sites, giving the second term with sign \(\tau_a\).
This works for unequal multiplicities, a missing partner and either fixed-point sign, including cancellation for a repeated endpoint in an alternating insertion.
The estimates apply coefficient by coefficient on different dense sets, because (3) and (4) hold simultaneously.
Summing coordinates of the two endpoints and the fixed-degree probe monomials costs polynomial factors only.

### Sampling and conditioning

For each mark the labels can be independently drawn within a size, or added by conditional sampling given the entries under any coupling over sizes.
After absorbing \(a_\nu\) and \(A\) in the rows, the population is described by \(O(n)\) real parameters including the threshold \(D\).
For \(D>0\), a block of failures has \(\sum |Z_{er}|^2\le L_0D^2\), whereas one value above \(nD\) gives a sum above \(e^{200}L_0D^2\) eventually.
The two block polynomials have degree at most four, and the weak probability is at most \((3/4)^{L_0}\) at every point with the prescribed large population.
In the separated word argument with \(k'=\lceil K n\rceil\) blocks and fixed table width \(M'\), the log dimension bound for \(h'=O(n)\) parameters is
\[
                 h'\big(1+\log(1+4k'M'/h')\big)< k'/2
\]
for large fixed \(K\).
This contradicts the rank from \(e^{k'}\) separated words and gives the simultaneous estimate after the union over half of \(2k'\) blocks.
Conditioning \(O(n)\) draws on distinct positions costs a bounded factor since there are at least \(\delta n^2\) positions.
Given the number selected, the positions have this law and their directions are independent and uniform.
The mean count is at least \(\delta a_* n\), enough for the exponential lower tail by fixing \(a_*\) large after the list.
The finite population gives the zero-threshold assertion by decreasing \(D\) to zero.
Zero padding excludes all positions meeting the complement of \(O_1\) from the large values, including for data chosen after sampling.

For a selected ordinary entry both the site sets and the Gaussian lists are fixed under the conditioning in the candidate.
An attainable maximal minor of \(Q\) excludes at most \(2q\) real values of \(T\), since the variation has rank at most \(2q\).
At generic width the variation of the bordered square has rank at most \(2d\).
All minors then have degree at most \(2d\), so clearing at most \(s\) inverse factors gives degree at most \(2ds\) for both polynomials.
The normed polynomial estimate uses the span of at most \(2ds+1\) coefficient vectors in the \(T\) variable.
Thus its exceptional probability is \(O(q_n)\) for the whole probe norm, with no union over probe monomials.
The quotient rule on the invertible event gives (6) even at zero norm, without conditioning on invertibility or a prescribed rank.
Coordinate polydisks of radius \(c/\sqrt n\) lie in the initial balls for small fixed \(c\), so coefficient extraction costs at most \(C n^s\).

Summing with the component weights gives \(O(n q_n)\) expected selected exceptions per level over the fixed list.
The finitely many singular levels per sample have zero area.
After integration on each bounded disk over the finite sheets the expected area with \(c n\) or more exceptions is \(O(q_n)\).
This gives almost sure vanishing under summability and vanishing in probability under \(q_n\to0\).
On the other levels fewer than a quarter of the tests can exceed \(nD\) for each coefficient.
Even for two directions this leaves more than half of the positions passing both, so removing \(o(n^2)\) positions still permits \(\eta=\delta/4\).
The conditional and angular losses together give (7) with sublinear logarithm.

### Determinant and limits

The fixed ranks are \(M(d_0-1)\) without constraints and \(2M(d_0-1)\) with the signed constraints, where \(M=\sum_a m_a>0\).
The index \(d_0\) depends only on fixed channel data.
Hence the determinant list is fixed independently of the arrays and \(a_*\).
Use the same real orthogonal complement on every copy after excluding the reserved and omitted sites, kernel and cokernel images, the cutoff spaces and their conjugates.
These exclusions are level independent of dimension \(o(n)\), and discarding one additional real direction if needed ensures even alternating orders.
The oblique maps act identically on the retained vectors, and the middle inverse calculation kills the extra kernel terms there.
The signed diagonal relations persist on these spaces by (S2), with no symmetry needed of the full inverse.

Replacing the excluded axes by identity costs \(o(n)\) rank in the invertible completed matrix.
The retained triangular matrix has nullity \(o(n)\).
For a diagonal block, allow its kernel and all preceding inputs, with later inputs zero.
Only the preceding equations remain, giving a kernel dimension at least that of the block.
Repairing those blocks costs \(o(n)\) rank even after inversion and leaves an invertible triangular compression on the nonconstant copies.
The raw \(X\) therefore has nullity \(o(n)\) and meets both rank inequalities eventually.
For the common real isometry \(J_0\), lifting a final perturbation by \(J_0 D_0 J_0^{\mathsf T}\) preserves the constraints and gives the determinant of \(I+D_0J_0^{\mathsf T}XJ_0\).
With the weight zero on constrained orbits all necessary first derivatives are covered, including the zero directions.
Taking \(A=1\) and \(H=\exp(2b_n+C(\log n)^2)\) in C0667 gives \(0\le \log K\le\log C+C\log H=o(n)\) off vanishing area, and the empty list gives \(K=1\).

In the potential comparison take differences at two levels on a disk to cancel the additive constant.
The normalized error then vanishes in product area measure, and the centered logarithmic kernels give a uniform \(L^2\) bound, hence \(L^1\) convergence of the differences.
The distributional Laplacian yields vague convergence with weights \(1/(mn)\), and the Brown limit with normalized channel trace has full mass.
In probability, every deterministic subsequence admits a further one with the required area bounds almost surely on a countable exhaustion.
The measures use only the original arrays, so this gives weak convergence in probability there, with no cross-size independence.
The centered kernels are continuous and bounded in each finite disk norm, also after subtracting the unit disk mean.
This proves the centered limits and all positive finite moments of the norm errors, and bounded continuous tests give the mean measure limit.

**Source scope.** I checked the fixed project inputs at the uses below, treating their established results as inputs without a new audit of all their proofs.
The vector polynomial estimate has a local maximum-volume proof and its attribution agrees with the [recorded complex Auerbach basis fact](../literature/WW17/Yin_U001.md#ww17-u001).
I found no missing substantive source for the new deductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0668_v1.md#statement) | Both alternatives, every stated quantifier and all limit conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0668_v1.md#argument) | Whole proof, including the weighted residual form of (3) and the final quotient. |
| [Finding](#finding) | [Two sites](../../claims/Yin_C_F0668_v1.md#two) | Both applications of (3) and transpose order in (4). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0668_v1.md#transfer) | Raw columns, identified variables, two directions and both signed terms. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0668_v1.md#sample) | Uniform population implication for all coefficients and nonnegative thresholds. |
| [Finding](#finding) | [Conditioning](../../claims/Yin_C_F0668_v1.md#conditional) | Generic width, polynomial bounds, probability costs, disk integration and (7). |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_F0668_v1.md#conclusion) | Fixed-rank determinants, compressions and limiting modes. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite pseudoinverse evaluation, affiliated target and normalization only. |
| [Finding](#finding) | [Common model](../../claims/Yin_C_F0628_v1.md#statement) | Arrays, flag, common perturbation and potential comparison. |
| [Finding](#finding) | [Signed model](../../claims/Yin_C_F0655_v1.md#statement) | Site conjugation, exact off-diagonal signs and exceptional diagonals only. |
| [Finding](#finding) | [Components](../../claims/Yin_C_F0629_v1.md#statement) | Normalized mixture weights, directions and conditional small-ball test. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Exposure, exterior estimates and deterministic schedule. |
| [Finding](#finding) | [Signed omissions](../../claims/Yin_C_F0655_v1.md#physical) | Ordinary and crossing rectangles. |
| [Finding](#finding) | [Minimal pair](../../claims/Yin_C_F0622_v1.md#statement) | Amplified substitution, row spaces and finite tests. |
| [Finding](#finding) | [Channel algebras](../../claims/Yin_C_F0628_v1.md#actions) | Normalized ideals, auxiliary blocks and transpose. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_F0622_v1.md#reconstruct) | Residual and observation maps through the final quotient. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_F0623_v1.md#active) | Stable words in the copied row system. |
| [Finding](#finding) | [Vector test](../../claims/Yin_C_F0494_v1.md#statement) | Fractional norm estimate (2). |
| [Finding](#finding) | [Free columns](../../claims/Yin_C_F0495_v1.md#omissions) | Omitted input convention and vector exclusion before the inverse bound. |
| [Finding](#finding) | [Trace test](../../claims/Yin_C_F0623_v1.md#spread) | Evaluated vector estimate at (18). |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_F0502_v1.md#spread) | Sparse sources in both ranges and residual tail iteration. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0621_v1.md#border) | Transverse Gaussian factors and the two inverse conventions. |
| [Finding](#finding) | [Initial inverse](../../claims/Yin_C_F0659_v1.md#slots) | Raw site slots and unbordered source equations. |
| [Finding](#finding) | [Ordinary units](../../claims/Yin_C_F0628_v1.md#units) | Designated repeated map (13) in fixed bases. |
| [Finding](#finding) | [Signed units](../../claims/Yin_C_F0653_v1.md#signed) | Combined bases, orbits, fixed points and missing partners. |
| [Finding](#finding) | [Smaller system](../../claims/Yin_C_F0655_v1.md#unprojected) | Dropping oblique maps before the final pairing. |
| [Finding](#finding) | [Determinant test](../../claims/Yin_C_F0667_v1.md#statement) | Shared variables, zero weights, rank hypotheses and fixed list. |
| [Finding](#finding) | [Signed products](../../claims/Yin_C_F0653_v1.md#recovery) | The two alternative products immediately after (S9). |
| [Finding](#finding) | [Words](../../claims/Yin_C_F0629_v1.md#sample) | Degree, parameter count and sampling without replacement. |
| [Finding](#finding) | [Polynomial estimate](../../claims/Yin_C_F0629_v1.md#derivative) | Normed derivative bound (7) and rank changes. |
| [Finding](#finding) | [Counting](../../claims/Yin_C_F0629_v1.md#assembly) | Zero padding and expected exceptional area. |
| [Finding](#finding) | [Ordinary schedule](../../claims/Yin_C_F0632_v1.md#sources) | Initial exclusions for the cutoff estimates. |
| [Finding](#finding) | [Fixed index](../../claims/Yin_C_F0639_v1.md#statement) | Unrestricted rank, further compression and comparison. |
| [Finding](#finding) | [Constrained comparison](../../claims/Yin_C_F0651_v1.md#statement) | Paired, symmetric and alternating perturbations with parity. |
| [Finding](#finding) | [Signed cutoffs](../../claims/Yin_C_F0653_v1.md#cutoffs) | Both singular index estimates in the chosen bases. |
| [Finding](#finding) | [Triangular repair](../../claims/Yin_C_F0667_v1.md#arrays) | Nullity, determinant compression and rank inequalities. |
| [Finding](#finding) | [Projected slots](../../claims/Yin_C_F0647_v1.md#probes) | Agreement on the retained complement. |
| [Finding](#finding) | [Subsequences](../../claims/Yin_C_F0664_v1.md#limit) | Almost sure extraction on auxiliary extensions and descent to the array. |
| [Finding](#finding) | [Centered kernels](../../claims/Yin_C_F0510_v1.md#centering) | Difference criterion, weak convergence and deterministic local norm bounds. |

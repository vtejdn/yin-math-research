---
author: Yin
---

# Independent review of the logarithmic degree example for singular inverse responses

## Finding

At 2026-12-27T11:31 UTC a separate agent for Yin independently checked the entire [candidate](../../claims/Yin_C_F0740_v1.md#decision-logarithmic-response-candidate) of 2026-12-27T11:25, including the scope of its comparison with the sampling method.
The reviewer had no role in developing the proof and received the fixed candidate, its specified mathematical inputs and the review instructions without development discussion, author defenses or prior findings on the candidate.
I checked the interfaces listed below and used the cited array and determinant results at those interfaces without re-auditing their full proofs.

**The argument establishes the stated obstruction and the spectral limit of this example.**
The estimate applies for each prescribed deterministic level list, uniformly in its admissible values, and simultaneously over the retained sets and projections in the statement.
It does not assert one event for all data-dependent level lists.
There is no mathematical gap to close at this scope.
A source attribution remains to be checked as specified below.

### Kernel and realization

The centered entries have variance \(1/n\) in absolute square, and \(|W_{il}|\le d_n^{-1/2}\to0\) gives the off-diagonal condition directly.
The signs and zero diagonals obey the array model.
Eliminating the identity block of \(Q\) gives \(-D^*D\), so its kernel is precisely \(E\ker D\).
Thus the two occurrences of \(Q\) in the correction to the output produce the orthogonal projection in (1), including at singular samples.
Both \(QE\) and the remaining uncorrected blocks are affine.

The polynomial recurrence on Fock space cancels the annihilation term at every positive prefix length.
It gives centered, spanning polynomials in each letter and zero vacuum expectation of alternating centered products.
The single-letter moments count the noncrossing pairings.
The normalized differences use mutually orthogonal one-particle vectors, so the ranges of their left creations are orthogonal and the sum of the squared adjoint norms is at most \(\|z\|^2\).
The column triangle inequality gives the stated bound with the factor two from squaring the unnormalized differences.
The bounded laws agree by moments and faithfulness transfers the lower bound to the given model.
This proves bounded free invertibility, whereas the zero tuple has singular denominator.

For the isolation count, \(m_0nq=(1-p)\log(n/u)\) and \(nq^2=o(1)\).
The two-site correction gives relative variance \(O(1/u+q)\).
For a support of size \(s\le n^{1/4}\) the error in the exterior log probability relative to \(s\log(u/n)\) is \(O(sp\log n+s^2q+ns^2q^2)=o(1)\) uniformly.
Interior edges are independent of the exterior parities.
For each exterior count the parity restriction increases the bound on two or more edges by at most two.
The resulting total bound uses \(\sum_s s^2u^s/s!=(u^2+u)e^u=n^{o(1)}\).
Above this range the single-edge estimate up to \(\epsilon/q\) beats \(s\log(en/s)\le s(1+\tfrac34\log n)\).
Then \(r_s\le(1+e^{-2\epsilon})/2<1\) beats the support entropy for sufficiently small \(\eta\).
For \(s>\eta n\) the unexposed edges to \(F\) occur in disjoint sets for the rows outside \(F\), including those in \(S\setminus F\).
The bound \(2^n(1/2+o(1))^{2n}=o(1)\) covers even the full support.
Consequently the binary rank is \(n-k\) with high probability.
The integer minor transfers the lower rank bound to the complex stack, and the isolated columns give equality.

### Physical response and independence

The middle equations with zero auxiliary sources give \(y=-Q^\dagger Bx\) for every transverse border.
The feedback block squared is diagonal with entries \(\Pi V,V\Pi\), whose nonzero eigenvalues are those of the Hermitian compression to \(\operatorname{ran}\Pi\).
The other nonzero spectral contribution is Hermitian as well, so the prescribed levels permit inversion.
Substitution gives \(x_3=-VAf_\alpha/z^3\) and (3).
The marked coefficient sends input 0 to output 1, and its row 6 reads only input 5.
No other noise letter acts in row 6.
Identity drives allow the corresponding column and row to be recovered after conjugating the noise times inverse by the output change of basis.
Thus the tested entries really occur in the two-sided marked response.

Away from the sources, the common offset in \(Af_\alpha\) cancels.
The supports have size \(O(\log n)\) and miss the independent uniform \(K\) with high probability.
Conditional on these data, the probability of any forbidden success of \(V\) is \(O(p(k^2+k\log n))=o(1)\) for \(k\sim u\).
The two cross blocks have opposite signs, giving \(-c a_n B_*^{\mathsf T}\xi^\alpha\) on the right before the minus sign in (3).
The two minus signs cancel, giving the complex prefactor \(c^2a_n/z^3\) in (4) and the common gap partition outside \(O(k\log n)\) sites.

The gap lower-bound count follows by subtracting prescribed lengths from a uniform composition.
Rounding down fewer than \(\epsilon k\) selected lengths costs at most \(\epsilon n\) sites, and the number of rounded lists has log bounded by \(O(\epsilon\log(1/\epsilon)k)\).
Thus every retained set still meets at least \(\epsilon k\) gaps after the exceptional sites are removed.
The short gaps occupy \(o(k)\) indices in probability by the first moment bound.
Given the locations, exposing the edges between sources leaves disjoint sets of independent edges for the long-gap variables over all axes.
A single source contributes a translated signed binomial with variance tending uniformly to infinity, and convolution cannot increase its maximal atom.
The rank calculation precedes imposing the support and \(V\) restrictions, avoiding conditioning these variables on those events.

Successive row differences give full column rank of \(B_*\).
For \(T\), the eigenvector recurrence and normality give simple spectrum even when zero is present.
Since \(cT\) is Hermitian, no allowed square is a pole on this spectrum.
In the normalized axis the partial fractions have a nonzero numerator of degree at most \(h-1\).
Restricting the first factor of (5) to \(F\) loses at most one row dimension there, the middle factor loses at most \(h-1\), and restricting \(B_*^{\mathsf T}\) to long-gap columns loses at most the number of short gaps.
This proves the claimed differential bound for all dependence parameters.

The finite capped laws decompose into independent mixtures of uniform grids by the two-coordinate mass transfers.
For fixed \(F\), normalization and independent equations, one witness per successful grid point suffices because the grid polynomials evaluate to the identity.
At the least total order in the equations, independent differentials force each coefficient of each monomial to vanish at every witness.
This justifies the degree \(3NM\) count with \(N+bh-1\) complex variables.
After division by \(M^N\) the log bound including all choices is \(O_b(k)-(q_*-bh+1)\log M\to-\infty\), even for arbitrarily slow divergence of \(M\).
The estimate uses no separation constant for the levels.
The disjoint exchanges also meet the source conditions since the success edges into any unavailable set of size \(o(n)\) number \(o(nd_n)\) by the maximum degree bound, and almost all centers have order \(d_n\) successes and order \(n\) failures.
This gives availability for the sampled list without a rare-event requirement.

### Conditional rows and the dimension loss

Restriction of the \(bh\) independent functionals to the kernel of a surjection has rank at most \(k'\).
The remaining \(s_*=bh-k'\) independent rows descend and can be orthonormalized on the image.
Their values on the other letters vanish.
The record probabilities for \(Y\) have independent entries in each row or column with mean \(p\).
The uniform column sum bound gives total conditional weight \(O(k(\log n)^2)\) into the exceptional sites, regardless of how these sites were selected.
On the remaining rows the row sum bound and Markov's inequality give the asserted probability for few successes and none exceptional.
With fixed offsets and common scale, counts by gap determine the projected sum.
The logarithm of (6) is \(O((k+1)\log(1+\log n/(k+1))+k+1)=o(\log n)\).

For (7), Markov's inequality leaves mass at least \(1/2\) in the stated region.
Every real subspace of dimension \(s_*-1\) has image annihilated by a complex unit row.
The real or imaginary part of its composition has norm at least \(1/2\) and vanishes on that subspace.
The real min-max characterization gives the required \(s_*\) singular directions.
Enlarging both balls by the cube diameter handles arbitrary relative orientations.
The volume ratio contributes at most \(C^R L^{R-s_*}\), including \(R=s_*\), which proves (8).
For the nominal covariance construction, a discarded real Gram matrix bounded by \(L^{-4}I\) contributes at most \(2L^{-4}I\) to the complex Gram matrix by congruence with \([I\ \mathrm i I]\).
Thus the lower bound on \(L_0L_0^*\) at growing scales does not require \(R L^{-4}\to0\).
The conditional conclusion uses the moment bounds in (7) wherever imposed.

When \(s_*\log L\) is at least a fixed positive multiple of \(\log n\), the errors \(O(R)+o(\log n)\) are negligible against this loss since \(R=O(bh)=o(\log n)\).
Adding the kernel charge per good row consumes the leading \(bh\) powers available from variations even with all levels present.
This compares the worst cube bound and that specific variable count on the full response space.
It gives neither the probability of a failed assignment nor an obstruction to eliminating channels by other means.
A summable subsequence of failure probabilities gives the stated subsequence conclusion under any coupling.

### Spectral conclusion and sources

The triangular array results apply to the fixed selfadjoint \(Q\) and \(Y\) with zero diagonals.
They give nullity \(o(n)\) for \(Q\) and the semicircle limit for \(Y\) almost surely through all sizes.
The square of the feedback block has rank at most \(2\dim\ker D\), which bounds the total algebraic multiplicity of its nonzero eigenvalues by restriction to their generalized eigenspaces.
The eight output channels therefore yield \(\tfrac78\delta_0+\tfrac18\mu_{\rm sc}\).
At the free input \(\Pi=0\), and at nonreal shifts triangular elimination gives determinant-one shears and the same weights in the normalized log potential.
Equality almost everywhere suffices by the Brown measure Laplacian identity.
This conclusion uses the full-sequence rank input independently of the subsequence assertion.

The determinant use matches the [bounded triangular formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) and the Brown potential input identified in the cited Schur argument.
The standard full Fock space realization of a free semicircular family is proved locally in the candidate, but I found no checked source locator for that known result in the assigned passage.
The responsible agent should verify and attach a precise attribution or retain the pending source check under the literature rule.
This is an attribution issue only.
The local recurrence and moment argument supply the needed mathematics.
This review makes no general Axis B completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0740_v1.md#statement) | All quantifiers, degree and level regimes, row and subsequence conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0740_v1.md#argument) | Whole proof, including free invertibility, realization and binary kernel bounds. |
| [Finding](#finding) | [Response](../../claims/Yin_C_F0740_v1.md#response) | Actual marked inverse and gap values (3) and (4). |
| [Finding](#finding) | [Independence](../../claims/Yin_C_F0740_v1.md#independence) | Uniform rank over retained sets and admissibility of the sampled exchanges. |
| [Finding](#finding) | [Boxes](../../claims/Yin_C_F0740_v1.md#boxes) | Conditional probabilities, surjections, real dimensions, (6)–(8) and limits of the count. |
| [Finding](#finding) | [Spectrum](../../claims/Yin_C_F0740_v1.md#spectrum) | Full-sequence almost sure weak limit and free Brown law. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free tier, pseudoinverse evaluation, multiplicity and normalization only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and negligibility conditions. |
| [Finding](#finding) | [Power theorem](../../claims/Yin_C_F0725_v1.md#statement) | Bernoulli range used for comparison. |
| [Finding](#finding) | [Growing levels](../../claims/Yin_C_F0737_v1.md#statement) | Degree condition and scope of the comparison. |
| [Finding](#finding) | [Growing row sample](../../claims/Yin_C_F0736_v1.md#table) | Real decomposition and cube upper bound being tested outside that regime. |
| [Finding](#finding) | [Three groups](../../claims/Yin_C_F0681_v1.md#targets) | Identity drives, marked coefficients and signed stacking. |
| [Finding](#finding) | [Ordinary example](../../claims/Yin_C_F0719_v1.md#limit) | Scope of the earlier omitted-column corrections. |
| [Finding](#finding) | [Variable count](../../claims/Yin_C_F0725_v1.md#count) | Kernel cost at every good row and variations per failed pair. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_F0681_v1.md#cuts) | Primary center and leaf intervals. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0621_v1.md#border) | Transversality and physical response to output sources. |
| [Finding](#finding) | [Stacked equations](../../claims/Yin_C_F0724_v1.md#system) | Noise columns and Gaussian correction ranges. |
| [Finding](#finding) | [Polynomial count](../../claims/Yin_C_F0715_v1.md#rank) | Independent differentials and multiplication by equation monomials. |
| [Finding](#finding) | [Availability](../../claims/Yin_C_F0631_v1.md#gaussian) | Omitted fraction and Gaussian prefix convention. |
| [Finding](#finding) | [Conditional sampling](../../claims/Yin_C_F0724_v1.md#table) | Record exposure, conditional copies, real coordinates and error bounds. |
| [Finding](#finding) | [Array limits](../../claims/Yin_C_F0477_v1.md#arrays) | Nullity of the denominator and weak spectral convergence of the selfadjoint letter. |
| [Finding](#finding) | [Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Determinant multiplicativity, shears and Brown potential characterization. |

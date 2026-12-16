---
author: Yin
---

# Independent review of local determinant comparison for a strict pencil

## Finding

At 2026-12-16T02:20 UTC I checked the full argument of the [F0509 v1 candidate of 2026-12-16T02:15 UTC](../../claims/Yin_C_F0509_v1.md#decision-fixed-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, necessary mathematical inputs, applicable rules and Task scope before consulting the reviews of those inputs.
I received no development discussion, strategy notes or proposer defenses.

The comparison, both choices of cutoff, the option under (2) and the numerical equivalence hold at the stated scope.
The limit runs through field-invertible sizes on the path and imposes no condition if there are only finitely many.
The proof leaves the first \(p\) projected losses uncontrolled and gives no general eventual invertibility theorem.
This is an intermediate result for F0012 v4 and F0013 v2.

### The principal perturbation and the conditional law

For each sample the polynomial \(\det(H+\delta I)\) is monic, including the empty determinant.
On the event of full field invertibility the polynomial \(\det M'\) in \(\delta\) has nonzero constant coefficient.
Thus the forbidden real parameters form a finite set for each sample.
One can test field vanishing by countably many regular evaluations and test the inverse inequality on finitely many sheets in measurable charts.
For fixed \(n\) and such a sample, at almost every base point the evaluations of \(M\) on all sheets are invertible and the changed full inverses converge to the original ones.
Bounded convergence of the failure indicators on the radius \(n\) disk gives convergence of their area to zero.
Setting that area to zero off the event, the probability of exceeding \(1/n\) tends to zero as well.
Intersecting a sufficiently short positive interval with the full-measure parameter set from Fubini supplies a deterministic \(\delta_n<1/n\) with failure probability at most \(n^{-3}\).
Summability suffices for every coupling.

For the changed pencil the correction is \(M_{O,T}(H')^{-1}M_{T,O}\).
Hermitian reflection puts its range and the range of its adjoint in \(\mathcal J\otimes\mathbb C^q\), without any norm bound.
The zero extension at singular evaluations still uses only the permitted data for the ordinary tail estimate.
Off these evaluations Schur inversion identifies the ordinary inverse with the ordinary block of \(M'^{-1}\).
The tail estimate applies to this one measurable correction.

I checked the extension of the projection proof through the [height comparison](../../claims/Yin_C_F0504_v1.md#heights) and [mark exposure](../../claims/Yin_C_F0504_v1.md#application).
The bordered products through \(h+1\) are minors of \(M'\), of degree \(O(n)\) in fixed generators, and the order-one products are signed adjugate entries.
Field invertibility ensures nonvanishing of each list of minors.
The normalized adjugate still has both residuals equal to the normalized full determinant times the identity.
Revealing first the marks at the initial interval fixes \(T\), and revealing those at \(T\) freezes all three blocks in the correction, including the deterministic change.
The remaining graph retains its conditional product law.
Field invertibility, the score and the choice of witness can all be tested on each member separately in the [reflected change test](../../claims/Yin_C_F0503_v1.md#statement).
No conditioning on the score or invertibility of the sampled member is needed.
The transpose visibility test still gives at least \(n/4-n/100>n/5\) positive centers, and [partial recovery](../../claims/Yin_C_F0495_v1.md#statement) still applies to the unchanged ordinary equations modulo the correction range.
The degree and dimension costs and the summable per-disk failure bound remain unchanged.
The order \(h\) interpolation uses the same replacement and bordering ratios, with the last height increment bounded by \(O(b^2)+w/4\) off the shrinking area.
This gives the \(n/b^4\) bound for the changed inverse in both orientations.

The exhaustion and decreasing dimension fractions give a single pair of spaces per size with total dimension \(o(n)\).
Transposing a left projection on the transpose gives a right projection off the conjugate space, as required for \(W\).
By (5), each decreasing singular value, also after either compression, increases by at most one on transfer back.
This shifts the excess threshold in (3) by at most \(\log 2\) and raises the bound in (4) by at most \(\log 2\).
The additional exceptional area vanishes on every fixed disk.

### Regularized limits and the two cutoffs

At each regular evaluation the weak singular comparison applies to the fixed affine amplification.
Fubini with a countable determining class gives one event for almost every point on all sheets.
Zeroing the specified rows and columns costs rank at most \(2q|T|=o(n)\).
Strict expansion excludes a shrunk subspace, so the free log is finite there by the coefficient criterion, which is independent of the array laws.
The singular probability has normalization \(1/(qn)\), explaining the factor \(q\) in (1).

The sample power estimate applies to the zero-diagonal arrays before any projection or choice of spaces.
Principal compression decreases singular values, tensoring multiplies them by the \(q\) coefficient singular values, and the sum inequality bounds each pair of consecutive singular values of a sum by the sum at the corresponding half index.
Thus the normalized half-power sum stays bounded uniformly on each regular compact after adding the bounded terms.
Under (2), the number of diagonal entries of modulus above two in color \(j\) is at most \(\sum_i\log^+|W_{j,ii}|/\log 2\).
Their contribution after tensoring to the sum of \(\log(1+s_i)\) is bounded by a fixed multiple of this count plus the positive log sum, hence is \(o(n)\).
The same pairing inequality gives uniform integrability of the positive logs in either case.
This proves \(H_d(P)=o(n)\) and permits removal of the upper clip at fixed \(t>0\).
The regularized integrand is bounded below by \(\log t\), and the regularized free integrals decrease to the finite free value.

Both site inclusions annihilate the difference \(M-P\) between the complementary projections.
With (2) one uses \(P=M\) directly.
Eventually \(d\le qn\) and the binomial cost for \(d>0\) is at most \(\log(d+1)+d\log(eqn/d)=o(n)\), with zero cost at \(d=0\).
Hence the prescribed minor comparison has normalized error tending to zero for fixed \(t\).

For \(k\ge h\) the site inclusions make \(C\) a compression of the ordinary inverse block.
Without these inclusions the difference between \(M^{-1}\) and that block extended by zero has rank at most \(2q|T|\), so the shifted cutoff \(h+2q|T|\) suffices.
For \(p\le k<h\) with both site inclusions, either further inclusion bounds every term from \(k+1\) through \(h\) by (4), with normalized cost at most \(2h/b^4=o(1)\).
The first \(k\) terms cost at most \(k(1+|\log t|)/n\) in the comparison with \(J_k/n\).
Beyond both \(k\) and the relevant ordinary cutoff the normalized cost is at most \((q/2)\log(1+t^2e^{2A})\) plus the excess in (3).
Taking \(A\) large, then \(t\) small and fixed, then \(n\) large proves convergence in measure on the exhaustion and hence on bounded disks.

### Moving spaces, local powers and the numerical test

After fixing the path, the column and adjoint-row representatives are common across levels and sheets.
The fixed list of generators can include the coefficient entries.
The normalized minor log therefore differs from one scalar by \(O_{D,v}((1+d+u)/n)\) in every indicated norm.
Subtracting that scalar preserves the centered exponential estimate for \((\log|\det M|+J_k)/n\).
Convergence in measure bounds the new centers on one disk of positive area, so the fixed exponent controls every finite local power on all disks, including the sheet maximum.
Restoring the original minor log and subtracting the scalar versions give both comparisons of choices.
All steps after the input events and the common projection construction are deterministic and work on further subsequences, so the universal quantifier over sample-dependent choices requires no intersection of uncountably many events.

For constant coefficients and constant spaces the functions are constant in the unused parameter.
With \(X=Y=0\) one has \(B=1\).
Convergence of the full normalized log determinant to the finite free value forces eventual invertibility, and (1) then makes the vanishing of the indicated loss necessary and sufficient.
Dividing by \(q\) restores the matrix Task's normalization.

### Source scope

I checked the interfaces above against the independent findings on [ordinary sites](Yin_R_F0506_v1.md#finding), [projection](Yin_R_F0511_v1.md#finding), [prescribed minors](Yin_R_F0512_v1.md#finding), [area bounds](Yin_R_F0510_v1.md#finding), [weak singular convergence](Yin_R_F0401_v1.md#finding), [free finiteness](Yin_R_F0395_v2.md#finding) and [sample powers](Yin_R_F0397_v1.md#power-tests).
I found no outstanding source issue for the new argument.
I used the established inputs at those scopes without re-auditing all their proofs or their external sources.
This review does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0509_v1.md#statement) | All hypotheses, quantifiers, cutoffs, scalar comparisons, diagonal option and numerical criterion. |
| [Finding](#finding) | [Principal perturbation](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic choice, extension of both ordinary estimates and transfer to the original inverse. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_F0509_v1.md#ordinary-limit) | Weak limits, positive tails, prescribed minor inequality and inverse tails in all cases. |
| [Finding](#finding) | [Local powers](../../claims/Yin_C_F0509_v1.md#norm) | Centering, simultaneous pathwise use, comparisons of spaces and numerical equivalence. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Model, two ranges, exposure, simultaneous visibility and measurable correction for the tail. |
| [Finding](#finding) | [Prescribed minors](../../claims/Yin_C_F0508_v1.md#statement) | Projection condition, deterministic error, exterior conventions and both algebraic conclusions. |
| [Finding](#finding) | [Matrix Task](../../tasks/Yin_T_F0013_v2.md#contract) | Array assumptions and normalization of the strict numerical criterion only. |
| [Finding](#finding) | [Potential Task](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure strict block comparison under the stated input model only. |
| [Finding](#finding) | [Common projection](../../claims/Yin_C_F0507_v1.md#statement) | Rank cutoff, both orientations and common spaces through the exhaustion. |
| [Finding](#finding) | [Heights and witnesses](../../claims/Yin_C_F0507_v1.md#scale) | Degree, normalization and residuals after changing the principal block. |
| [Finding](#finding) | [Conditional test](../../claims/Yin_C_F0507_v1.md#observation) | Frozen correction, member-dependent choices, probability and recovery costs. |
| [Finding](#finding) | [Column interpolation](../../claims/Yin_C_F0507_v1.md#columns) | Replacement and bordering estimates with the new minors and tail. |
| [Finding](#finding) | [Weak singular convergence](../../claims/Yin_C_F0397_v1.md#weak) | Fixed amplifications, diagonal negligibility and arbitrary coupling. |
| [Finding](#finding) | [Free finiteness](../../claims/Yin_C_F0385_v17.md#statement) | Nonshrunk coefficient criterion only. |
| [Finding](#finding) | [Sample powers](../../claims/Yin_C_F0393_v1.md#paths) | Exponent one half for the zero-diagonal inputs. |
| [Finding](#finding) | [Fixed exponent](../../claims/Yin_C_F0506_v1.md#limit) | Upgrade from convergence in area to all finite local powers with sheet maximum. |

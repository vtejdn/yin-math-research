---
author: Yin
---

# Linear constraints determined by incident edges

<a id="finding"></a>
## Independent review of the exclusion and its consequences

At 2026-12-15T15:48 UTC I completed an independent mathematical check of the [statement](../../claims/Yin_C_F0409_v1.md#statement) and [whole argument](../../claims/Yin_C_F0409_v1.md#test) through (7) in the 2026-12-15 candidate.
I worked in a separate agent context with no role in developing the proof.
I formed my findings from the candidate, the relevant Task scope and its mathematical inputs before consulting the earlier findings on [input estimates](Yin_R_F0412_v1.md#finding) and [cross rows](Yin_R_F0403_v1.md#finding).
I received no development discussion or defense.

**Mathematical conclusion.**
The exclusion, its simultaneous singular value formulation and the exceptional column consequence hold with the stated quantifiers.
The probability error is uniform over prescriptions, with the cap \(L\) fixed after choosing \(\gamma\).
This intermediate estimate in probability leaves almost sure convergence over sizes and [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) completion outside the review.

### Selection and projection

Condition on the independent specifications first.
For each witness the size of the Bernoulli sample of \(E\) has mean and variance at most \(sn\).
The sample matrix sum has mean \(s\sum_E u_lu_l^*\), and its expected squared Hilbert–Schmidt deviation is \(s(1-s)\sum_E\|u_l\|^4\le qL^2/n\).
At fixed \(s,\kappa,L\) the two bounds give a choice satisfying (4) and the size restriction.
Only its set \(J\) enters the subsequent union, so \(E\) and the witness may depend on the entire matrix.

For each fixed disjoint pair \(I,J\), the principal array on \(J^c\) and the prescribed space and retention test are measurable before exposing \(H\times J\).
Every cross entry uses a separate unordered edge and color, even when the upper representative is conjugated.
In particular, the projection for each fixed erasure set can be formed without using these entries.
The high singular counts for the zero-diagonal matrices follow already from weak convergence and the gap between two and three.
Restriction and projection cannot increase singular values, and (D-trunc) bounds the expected number of large diagonal sites by \(o(n)\).
These bounds cost \(o(n)\) dimensions with probability tending to one.
After removing the image of \(\pi_{J^c}V\) and the erased coordinates, at least \((\delta-2qs-3q\tau)n-o(n)\) dimensions remain.

Removing each restricted high left singular space in all channels kills its contribution even after multiplication by the channel matrix.
The projected operator on \(J^c\) thus has norm at most \(1+4\sum_j\|B_j\|\).
Subtracting a nearest vector of \(V\) in this term costs at most that bound times \(\gamma\), regardless of the size of \(u\) off \(E\).
The two triangular row estimates apply to zero extensions of the net errors, with the row allowance divided among the finitely many colors and channels.
This gives the common clipping bound simultaneously for data-dependent vectors.

### Covariance and probability

If the adjoints shared a nonzero kernel vector, its orthogonal hyperplane would contain all the coefficient ranges and be invariant.
Nonvanishing makes that hyperplane nonzero, contradicting irreducibility.
Compactness makes the lower bound uniform.
The factor \(\sqrt n\) in the cross sum exactly cancels the variance normalization, so (4) gives the asserted complex covariance bounds for each center.
For the centered matching Gaussians, the real covariance trace after projection is \(\mathbb E\|Pg\|^2\ge cs\operatorname{rank}P\), while every real unit functional has variance at most \(Cs\) by the squared modulus bound.
Eigenvalues below \(c\delta s/(8q)\) contribute at most \(c\delta sn/4\) to that trace, leaving a linear number at or above this threshold even for singular row laws.
The Gaussian Laplace transform in (6) follows on scaling the squared norm by \(1/s\).
Choosing \(t\) first and then \(d\) yields any fixed exponent \(K\) independently of \(s,L\).

The row sums of the normalized tail second moments over all columns and colors have vanishing average at a sufficiently slowly decreasing cutoff.
Outside \(o(n)\) deterministic rows the sums tend uniformly to zero, hence so do the tails of the scaled summands at every fixed positive threshold by the bound \(CL|W_{j,il}|\).
Along any sequence of centers the bounded real covariances have a convergent subsequence.
Scalar projections with positive limiting variance can then be normalized to unit variance, and projections with zero limiting variance vanish in mean square.
The common weak limit with the matching Gaussians permits coupling on small continuity cells uniformly at the fixed accuracy \(d\sqrt s/4\).
Independent row couplings with failure probability at most \(p\) give a bound \(2^n p^{\tau n/2}\) for more than \(\tau n\) failures including the discarded rows, for large \(n\).
Thus the exponent \(K\) is available here too.

For each center the event to bound concerns the actual cross sum after some erasure.
The common input bounds imply this event from a witness without conditioning the cross law on those bounds.
On the coupling, erasing failed and clipped rows leaves the stated Gaussian error after division by \(\sqrt n\).
The union over fixed erasure sets therefore works even if the chosen erasure depends on the coupling.
With \(\eta,\gamma\) sufficiently small fixed multiples of \(s\), the width fits (6) and the log packing cost is at most \(4qsn\log(C/\eta)<n\) for small enough \(s\).
The remaining error beyond the single common failure probability is bounded by \(2\exp((A+1+\log 4-K)n)\).
All constants can be fixed before taking \(n\) large for the given cap.
Conjugation preserves the array assumptions, and the transpose and adjoint families retain irreducibility by duality.

### Singular values and site equations

If \(h=\lceil q|I|+\delta n\rceil\) exceeds the input or output dimension the contrary count is impossible.
Otherwise a single measurable choice of the first \(h\) right singular directions works for every \(r>0\), including ties.
The complementary space has the required dimension and the two half-width bounds give (2).
Finite-dimensional spectral selections and compact exhaustion of the vector variable suffice for measurability.

The parameter mesh costs at most exponentially many centers in fixed dimension, including the choices of \(I\).
Its block error is at most \(e^{-(C_1+2b)n}\), hence the output error is at most \(e^{-2bn}\).
If (7) fails, the selected site directions have mutually orthogonal images of norm at least \(r=e^{-bn/2}/2\) before projection.
Requiring those images in combination to lie in \(U_I^\perp\) leaves dimension at least \(\epsilon n-C_2|I|>q|I|+\epsilon n/2\).
This forces the forbidden count in (3) since \(2e^{-bn}/r\to0\).
Adding the erased output coordinates costs at most \(q|I|\) more dimensions, covered by the stated adjustment of \(C_2\).

**Sources.**
I found no unresolved source use in the new argument.
I checked the triangular adaptation of the symmetrization estimate in [BCH24, arXiv v2, §4.2, Lemma 4.1](../literature/BCH24/Yin_U001.md#bch24-u001) and the normalized scalar hypothesis of [Chi21, arXiv v1, §3, Theorem 3](../literature/Chi21/Yin_U001.md#lindeberg-array) against the recorded source inspections.
I used those inspections at their stated scope without re-auditing the original papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0409_v1.md#statement) | All hypotheses and quantifiers in (1)–(3), frozen tests, extra randomness, transpose and adjoint. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0409_v1.md#test) | Whole proof through (7), including witness sampling, conditioning, rank and projected norm. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0409_v1.md#comparison) | Full real covariance, arbitrary fixed exponent, coupling, adaptive erasures, entropy and uniformity. |
| [Finding](#finding) | [Site equations](../../claims/Yin_C_F0409_v1.md#sites) | Parameter mesh, singular count, exceptional columns and output erasure. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence by unordered edge and color, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Input estimates](../../claims/Yin_C_F0408_v1.md#input) | High singular counts, large diagonals and simultaneous clipped cross images. |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_F0399_v1.md#cross) | Uniform coupling with matching real covariance, including singular limits. |
| [Finding](#finding) | [Clipped images](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 for all vectors at a fixed small erased fraction. |
| [Finding](#finding) | [Triangle estimates](../../claims/Yin_C_F0398_v1.md#spread) | Independent rows within each triangle and the symmetrization estimate. |
| [Finding](#finding) | [Weak convergence](../../claims/Yin_C_F0397_v1.md#weak) | Zero-diagonal single inputs and the count above three. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Section 4.2, Lemma 4.1, clipping mechanism. |
| [Finding](#finding) | [Chi21](../literature/Chi21/Yin_U001.md#lindeberg-array) | Unit-variance scalar Lindeberg theorem for real projections. |

---
author: Yin
---

# Site relations between approximate kernels of a Wigner pencil and its transpose

<a id="finding"></a>
## Independent finding

At 2026-12-15T15:33 UTC I completed an independent check of the [statement](../../claims/Yin_C_F0408_v1.md#statement) and the [entire proof](../../claims/Yin_C_F0408_v1.md#input) through (15) and the final expected energy bound in the 2026-12-15 candidate.
I was a separate Codex reviewer with no role in developing this argument.
I formed my findings from the candidate, Task and necessary mathematical inputs without development discussion, proposer defenses or prior review conclusions.
I then compared the applicable earlier findings on [weak convergence](Yin_R_F0401_v1.md#finding), [mean tails](Yin_R_F0397_v1.md#power-tests), [scalar clipping](Yin_R_F0402_v1.md#finding) and [cross rows](Yin_R_F0403_v1.md#finding).

I find both conclusions of (3) proved with the stated order of quantifiers.
For a given array sequence the probability estimate is uniform over separate deterministic choices of the coefficients and Lipschitz families with the stated bounds.
The event works simultaneously for \(t,F,u,v\), including data-dependent choices, at each fixed \(L\).
The size from which a given probability tolerance holds can depend on \(L\) and the array tails.
This necessary condition in probability for the proposed kernel relations does not by itself settle the [F0012 convergence questions](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

### Inputs and covariances

The common kernel is invariant, and the span of all coefficient ranges is invariant and nonzero.
Thus irreducibility and compactness give both uniform lower bounds, including for \(q=1\).
The two marginal lower bounds in (6) use \(\kappa\sum_j B_jB_j^*\) and \(\kappa(\sum_j B_j^*B_j)^{\mathsf T}\), respectively.
The auxiliary diagonal terms keep these marginal formulas exact in every row.
The difference \(C_i-G_iV_iG_i^*\) has only its upper left block possibly nonzero and that block is the positive semidefinite Schur complement.
This gives the graph bound even for singular joint covariance.

The input estimates for singular values apply to the zero-diagonal matrices, which satisfy the raw diagonal moment bound in the mean tail argument.
For fixed \(K>3\) the normalized squared mass on \((3,K]\) is bounded by \(K^2\) times a vanishing fraction, and the expected mass beyond \(K\) vanishes in the iterated limit.
This gives (4) by Markov's inequality.
The sum in (D-trunc) controls both the count of irregular sites and the squared diagonal mass retained on regular sites.
No large diagonal is estimated by its untruncated moment.

Hermitian reflection puts \(\overline{(X_j)_{il}}B_j^{\mathsf T}\) in the transposed block, and independent centered colors remove the mixed terms in the expectation in (5).
Grouping the two orientations before truncation gives independent nonnegative contributions of total mean \(O(n)\).
On exceeding one, a contribution is bounded by a constant times the largest squared entry, itself above a fixed positive threshold.
The omitted expectation is therefore \(o(n)\) by (L-off), while the variance after truncation is at most the total mean.
The random Lipschitz bound is \(O(n^{-1}\sum_j\|X_j\|_{\rm HS}^2)=O_{\mathbb P}(1)\), so a finite mesh suffices even when \(t\) is chosen after seeing the data.

In (7), independent Bernoulli sampling has expected sum of discrepancy norms \(O(L\sqrt n)\) since \(\sum_l\|x_l\|^4\le 2qL^2/n\).
The probability of exceeding \(2sn\) sampled sites is at most \(1/2\), leaving a choice with both required bounds.
The sampled trace is independent of the row index by unit second moments and controls \(\|x|_J\|^2\) from below by the kernel margins.
Consequently (7) bounds that squared norm by \(Cs+o(1)\).
Changing to a center within \(\eta\le s\) gives the operator bound in (10), and expanding the quadratic difference costs \(O(\eta)\) per row.

### Projection and probability

For fixed \(J,F,t'\) and erased sites, \(P\) depends only on the principal inputs over \(I\).
The graph image costs at most \(q|I|\) dimensions, exceptional columns at most \(2q|F|\), and erased sites at most \(6q\tau n\).
Compression cannot increase the count of singular values above three.
Removing the corresponding left singular spaces in both orientations and the large diagonal coordinates therefore costs \(o(n)\) dimensions on the common events and gives the norm bound in (8).
The unrestricted part on \(F\) vanishes under \(P\mathcal M_{I,I}\).
On the other sites the distance to the graph at \(t'\) is at most \(\gamma+C\eta\) in total norm by (2).

If (9) fails, taking traces against the diagonal blocks of \(P\), each of Hilbert–Schmidt norm at most \(\sqrt{2q}\), gives (11) from (10) for \(\eta\) sufficiently small relative to \(as\).
Only (11) and the center covariance upper bound are needed in the probability test.
Distinct cross rows use disjoint unordered edges independent of the principal inputs.
Each edge contributes the pair involving \(w,\bar w\) as a single independent real vector.
For the matching real Gaussian, the trace after projection is exactly \(\mathbb E\|Pg\|^2=\operatorname{Tr}(P\operatorname{diag}(C'_i))\).
Each real unit functional has variance bounded by its complex second moment, hence by \(C's\).
The at most \(4qn\) eigenvalues below \(as/(16q)\) contribute at most \(asn/4\), leaving at least \(an/(4C')\) eigenvalues at or above that threshold.
The lower tail of their independent Gaussian squares gives an exponent bounded away from zero independently of \(s,L,\delta,\tau\).

For the row comparison, (L-off) gives a common \(b_n\downarrow0\) for which the sum of normalized entry second moments above \(b_n\) tends uniformly to zero off \(o(n)\) deterministic rows.
At every fixed projection threshold and fixed \(L\), the real projected tail sum is bounded there by \(CL^2\) times this row sum.
On any subsequence with convergent real covariances the positive limiting variance projections admit normalization to unit variance, and the zero variance limits follow by the second moments.
Matching masses on small continuity cells as in the cited comparison thus gives the uniform fixed-accuracy coupling, even for singular covariances.
Independent row couplings with failure probability at most \(p\) give a bound \(2^n p^{\tau n/2}\) for exceeding \(\tau n\) failures including the deterministic exclusions, for large \(n\).
Choosing \(p\) small gives the claimed \(e^{-n}\).

Clipping applies to the zero extension of the cross net error and to its conjugate, with the row fraction divided over finitely many colors and channels.
The surviving unscaled error is at most \(C_\tau\eta\).
The projection kills the union of the clipped and failed coordinates, leaving coupling error at most \(d_a\sqrt s/4\) after division by \(\sqrt n\).
The Gaussian bound is applied for each fixed erasure set before taking the union, so choosing that set from the data introduces no conditioning on success.
For each fixed center the coupling bounds a probability for the actual cross sum, and the union bound counts common input failures only once.
Choosing \(\delta,\tau\) sufficiently small makes the log count of exceptional and erased sets less than \(\min(e_a,1)n/4\).
With \(\eta,\gamma\) sufficiently small fixed multiples of \(s\), the remaining errors fit the Gaussian radius and the remaining log cardinality is \(O_{a,\tau}(sn\log(1/s))+O_{a,\tau,s}(1)\).
Packing within the capped ball costs no factor depending on \(L\).
Thus \(s\) can be chosen small enough before \(L\) is fixed.

### Identification and scope

Since \(G_i^*G_i\succeq I_q\), the graph projection is bounded above by \(G_iG_i^*\).
Expanding the squared Hilbert–Schmidt distance between \(P\) and \(\Pi\) now gives (12) using (8) and (9).
The trace against \(\Pi\) is \(O(\sqrt a\,n)+o(n)\) by Cauchy–Schwarz.
The top marginal trace summed over \(I\) is at least \(q\kappa c_1(1-2s)n\), whereas the trace contributed by \(H_i y\) is bounded by \(C\sum_{i\in I}\|H_i\|_{\rm HS}^2\).
This yields (13) with a uniform positive constant for all sufficiently small \(a\).

In (14), use \(\Pi-P\) on the product with regular columns, bounding this difference in Hilbert–Schmidt norm on the bounded part and in operator norm on the remainder.
Applying \((I_q,-H_i)\) to block row \(i\) then reads \(T_i(t')-H_i\) on its regular diagonal up to the negligible diagonal terms.
The mesh error costs \(O(\eta^2n)\) in squared norm, and the bounded graph factors cost \(o(n)\) on the other diagonal sites.
Thus (15) and (13) give, for example, \(c=c_3/4\) for all sufficiently small \(a\), independently of the final tolerance.

The same row map reads \(Z_{il}T_l(t')-H_i Z_{li}^{\mathsf T}\) off the diagonal.
Replacing \(H_i\) uses (15) on the bounded part and the uniform operator bounds on the Hilbert–Schmidt remainder.
Restoring at most \(2sn+o(n)\) sites on each side costs \(O(\sqrt{sn})+o(\sqrt n)\) by the rank and norm of the restricted bounded part and (4).
Since \(s,\eta,\delta,\tau\le a\), (5) gives the claimed energy tolerance by decreasing \(a\) with constants independent of \(a\).
Compact exhaustion on \(F\) and countably many positive margins for a strict violation of (3) give measurability.

### Source coverage

I checked the two-triangle argument in [F0398](../../claims/Yin_C_F0398_v1.md#spread) and the use of [Bai, Cui and Hu, arXiv v2, Section 4.2, Lemma 4.1](../literature/BCH24/Yin_U001.md#bch24-u001) for the symmetrization estimate within each triangle.
The variance bound on a unit vector remains at most \(1/n\) there.
The normalized scalar projections above meet [Chi21, arXiv v1, Section 3, Theorem 3](../literature/Chi21/Yin_U001.md#lindeberg-array).
I used the recorded source inspections at these scopes without reauditing the original papers.
I found no unresolved attribution or external input in the new argument.
This finding covers the intermediate Claim and its interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Site relations](../../claims/Yin_C_F0408_v1.md#statement) | Both conclusions, deterministic families, cap order, random exceptional sites and simultaneous witnesses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0408_v1.md#input) | Entire proof from (4) and (5) through the final expected energy and measurability. |
| [Finding](#finding) | [Row covariances](../../claims/Yin_C_F0408_v1.md#covariance) | Both marginals, Schur complement, auxiliary diagonal and common sampling. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0408_v1.md#projection) | Rank and norm, center covariance, full real coupling, erasures and probability costs. |
| [Finding](#finding) | [Identification](../../claims/Yin_C_F0408_v1.md#identify) | Graph distance, uniform mass, diagonal and off-diagonal identification, restoration and constants. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, orientation, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Compact family](../../claims/Yin_C_F0404_v1.md#statement) | Nonzero irreducible tuples and site convention only. |
| [Finding](#finding) | [Weak convergence](../../claims/Yin_C_F0397_v1.md#weak) | Single zero-diagonal input and singular counts beyond the semicircle support. |
| [Finding](#finding) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Expected second-power tails for zero-diagonal inputs. |
| [Finding](#finding) | [Clipped rows](../../claims/Yin_C_F0399_v1.md#proof) | Item 1 for arbitrary cross vectors, both orientations and fixed row fractions. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_F0399_v1.md#cross) | Real projections, singular limits, cell coupling, independent failures and adaptive erasures. |
| [Finding](#finding) | [Triangle bounds](../../claims/Yin_C_F0398_v1.md#spread) | Scalar clipping within independent triangular rows. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Section 4.2, Lemma 4.1, symmetrization and contraction. |
| [Finding](#finding) | [Chi21](../literature/Chi21/Yin_U001.md#lindeberg-array) | Scalar Lindeberg theorem for normalized real projections. |

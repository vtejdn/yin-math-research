---
author: Yin
---

# Uniform recovery with two site types

## Finding

At 2026-12-16T01:10 UTC I found the [two-type test](../../claims/Yin_C_F0494_v1.md#statement) proved in full, including the simultaneous choice of the event for (2) and (3).
I reviewed the 2026-12-16T01:06 candidate as an independent agent outside its development.
I formed my findings from the statement, proof and necessary inputs without development dialogue, defenses or prior review conclusions.
I then compared the applicable input checks in [R0403](Yin_R_F0403_v1.md#finding) and [R0432](Yin_R_F0432_v1.md#finding).
The weighted inequality is a hypothesis throughout.
This review covers neither its construction from a pencil nor completion of the [almost-sure problem](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

### Normalization and quantifiers

If both site spaces vanish, only observed inputs remain and injectivity of \(T\) gives a bounded left inverse there.
Otherwise \(K\cap\ker T=0\) gives a fixed lower bound for the maximum of the noise and observation norms on the unit sphere, and the noise alone suffices on \(V_0\).
Among the largest \(\lfloor\delta n\rfloor\) inputs the residual thus permits at most \(c^2n/(c_0a)^2\) failures of the noise threshold.

In the [rectangle estimate](../../claims/Yin_C_F0428_v1.md#rows), use \(F\) for the counted columns, the remaining columns outside \(I\) for the free set, and \(q=\dim H\).
The coefficient space before choosing the vector is deterministic of dimension at most \(|F|\dim V\).
The estimate permits fixing \(\gamma\) before the count fraction \(\delta/2\), hence \(\delta\dim V\le\gamma\) is compatible with the later choice of threshold.
Multiplication by \(a\sqrt n\) restores the row threshold \(ha\).
The cost \(4^n\) for the two sets fits the exponent 10, including choices made from the data.
Since \(P_1=I\) and \(|J\setminus F|\ge\lfloor\beta n\rfloor\) for small \(\delta\), some successful row survives both exclusions of \(\beta n/8\) rows.
It gives \(ha\le C_\beta(c+\|x_{F^c}\|/\sqrt n)\).
Thus the cap \(1/b\) can be fixed after \(\delta\), then the residual tolerance in (4), then \(c\).
The later integer \(h\) counting groups is independent of this rectangle threshold.

### Projection and covariance

The ranges of \(C_s\) are exactly the projected sums in the weighted inequality.
Finite rank lists give a common positive margin at the two endpoints, and positive eigenvalues on a limiting pair of planes persist above every sufficiently small threshold nearby.
This proves (5) even with one zero plane or one negative gain.
The distance to \(V_1\) on the observed sites is bounded in total norm by \(C\|Tx_J\|\), using the restriction of \(T\) to \(V_1^\perp\).
The direct sum covariance therefore has trace at least \(1/2\) for small \(a_*\).
The first gap exists by the top eigenvalue bound and the appended zero, and its leading spectral projection splits by type.
For the group average, a convex representation of minimal support has affinely independent terms, since otherwise varying weights along a dependence until one vanishes reduces the support.
Hence \(d^2+1\) groups suffice.
Their unweighted sum dominates the average by positivity.
Adding the block inequalities inside \(V\) preserves order even for overlapping planes.
Changing the columns from \(y_U\) to \(w\) changes their covariance by at most \(2\|y_U-w\|\), giving (6).

Start with the threshold projection of the full direct sum in (5).
Removing \(U\) costs at most \(\zeta n\) dimensions, annihilating the plane images costs at most the original sum of input ranks, and all other removals cost at most \(\zeta n\).
Taking the trace against \(\mathcal P\) leaves at least \(2\zeta n\) of the threshold projection.
The high left singular spaces are removed after applying \(P\), so both \(\mathcal P A\) and the drift identity use only the parts of the old arrays of norm at most 3.
For each type, right multiplication by \(W_{j,I}^{\rm low}M_s\otimes I_V\) increases the Hilbert–Schmidt norm by a factor of at most 3.
Squaring the sum costs a factor \(g\), and summing in \(s\) gives exactly the two contributions to \(\Phi'\).
Thus (7) holds with \(c_2=2\zeta\lambda/(1+9g)\).
No bound on \(x_F\) enters, since the old column images and all diagonal outputs there vanish under the projection.

### Simultaneous probability bound

The fixed center uses disjoint unordered cross edges independent of the frozen principal block.
The factor \(\sqrt n\) cancels the variance normalization in its complex covariance.
Bounded norm and (7) give a linear eigenvalue count, and (6) costs only \(O(\epsilon+a_*)\) in operator norm.
For the real covariance \(\Sigma\) of the projected Gaussian, \(\Sigma+\mathcal J\Sigma\mathcal J^*\) is the realification of the projected complex covariance, where \(\mathcal J\) represents multiplication by \(i\).
Intersecting the low spectral spaces of the two summands proves the stated half-height count even for real line supports.
For a sum of \(k\ge c_3n/2\) independent standard Gaussian squares the lower tail at \(2c_5^2 n/c_4\) is at most \(\exp(2tc_5^2n/c_4)(1+2t)^{-k/2}\).
Choosing \(t\) large and then \(c_5\) small gives exponent 12 uniformly in the tier.

At a slowly decreasing cutoff the total normalized second moment in the off-diagonal tails is \(o(n)\).
Removing \(o(n)\) deterministic rows makes every remaining row sum \(o(1)\).
The fixed cap transfers this to all tested centers.
Along a converging covariance subsequence, real projections of positive limiting variance admit scalar Lindeberg normalization and the others converge to zero in second moment.
Matching masses on small continuity cells therefore gives the uniform fixed-accuracy coupling.
With failure probability \(p\) per good row the large count costs at most \(2^np^{\tau n}\), so exponent 12 is again available.

The uniform leakage and diagonal events are used in the implication from a witness, without conditioning the cross edges on those events.
For a fixed test the four erasures fit \(4\tau n\) and the Gaussian estimate is summed over deterministic erasure sets.
Relative to \(\sqrt{\eta_r/h}\), the discarded covariance tail in the input norm costs \(O_\tau(\sqrt{d/h})\).
The mesh and \(a_*\le\epsilon\) cost \(O_\tau(c_1\sqrt{\eta_r/h})\).
After fixing the rank allowances, the choices of \(c_1,h,a_*\) therefore work for all finitely many tiers and allow net cost at most \(e^n\).
The remaining factor \(2^{4n}\) fits both exponents.
The common input failures are paid once, including the principal singular bounds from the full zero-diagonal arrays and the diagonal counts from (D-trunc).
Existence of a witness to (4) is measurable by imposing integer norm bounds on \(x_F\), projecting each closed test over compact input sets and taking a countable union.

### Recovery

Use the event for \(\theta/8\), which also gives (2) for \(\theta\).
For each block let \(X\) be its squared output norm on a standard complex Gaussian, with mean \(m\).
Diagonalizing gives \(\mathbb E X^2\le2m^2\), so \(3m/4\le(\mathbb E X^2\,\mathbb P(X\ge m/4))^{1/2}\) yields the claimed \(9/32\) when \(m>0\).
If at least \(\theta n\) blocks exceed the threshold, the expected success count exceeds \(\theta n/8\) by at least \(5\theta n/32\).
Since the count is at most \(n\), at least \(\theta n/8\) successes occur with probability at least \(5\theta/32\).
On that event (2) scaled by \(n/2\) forces squared residual at least \(c^2n^3/4\), contradicting the mean \(\|AB\|_{\rm HS}^2=\operatorname{rank} A=O(n)\).
This argument is deterministic in \(A,t\) and needs no independence across blocks.
Taking \(t\) large captures every nonzero kernel row in one set, leaving \(L_J=\pi_{R_J^c}A^\dagger\) of norm at most \(\sqrt{n\cdot n^2}\) for all admitted inputs simultaneously.

### Source scope

I checked the scalar concentration and triangular leakage arguments through [the row estimates](../../claims/Yin_C_F0398_v1.md#proof) and the high singular count through [the single-color comparison](../../claims/Yin_C_F0397_v1.md#weak).
I accept [BCH24, arXiv v2, §4.1 (4.8) and §4.2](../literature/BCH24/Yin_U001.md#section-by-section-verification) for the independent summands and triangular symmetrization, and [Chi21, arXiv v1, §3, Theorem 3](../literature/Chi21/Yin_U001.md#lindeberg-array) for normalized scalar projections, without re-auditing their original proofs.
For the finite convex hull step I checked [Borwein and Lewis, UCF typescript, §2.2, Exercise 5(c), p. 33](../../literature/pdf/BL00--ucf.pdf#page=33) in the real space of Hermitian matrices of dimension \(d^2\).
I checked the Hermitian sum inequality in [Meckes, 27 April 2019, Theorem 3.6, pp. 22–23](../../literature/pdf/Mec19.pdf#page=22) and the rectangular inverse identities from [§2.2 (4)–(5), p. 9](../../literature/pdf/Mec19.pdf#page=9).
The second moment calculation is the Paley–Zygmund bound used at threshold \(1/2\) in [Rudelson and Vershynin, arXiv v2, proof of Lemma 2.6, p. 12](../../literature/pdf/RV08--arxiv-v2.pdf#page=12).
That display needs \(\lambda^2\le \mathbb E S^2\) for its first lower bound, despite its wording for all positive \(\lambda\).
Here \(S=\sqrt{X/m}\) and \(\lambda=1/2\) meet this restriction, and the calculation above verifies the bound directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two site types](../../claims/Yin_C_F0494_v1.md#statement) | Full assumptions, all admitted inputs and all allowed \(J\) on one event for (2) and (3). |
| [Finding](#finding) | [Large sites](../../claims/Yin_C_F0494_v1.md#cap) | Complete argument from the large-site reduction through inverse recovery. |
| [Finding](#finding) | [Weighted surplus](../../claims/Yin_C_F0494_v1.md#ranks) | Gaps, covariance groups, dimension margins, drift and high singular directions. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0494_v1.md#cross) | Real covariance, fixed-accuracy coupling, erasures, errors and uniform exponential bounds. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0494_v1.md#inverse) | Gaussian test of the concatenated inverse and kernel projection, exceptional set and norm. |
| [Finding](#finding) | [Hermitian arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Centering, variances, independence, reflection, (L-off) and (D-trunc). |
| [Finding](#finding) | [Weighted inequality](../../claims/Yin_C_F0493_v1.md#statement) | Hypothesis (2), its spaces and the interface of the stated maps only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Input regime and application scope only. |
| [Finding](#finding) | [Uniform input bounds](../../claims/Yin_C_F0399_v1.md#proof) | Items 1 and 3 for the zero-diagonal model and principal restrictions. |
| [Finding](#finding) | [Independent rectangle](../../claims/Yin_C_F0428_v1.md#rows) | Conditional estimate (2), coefficient space, count and exponent order. |
| [Finding](#finding) | [Rectangular projection](../../claims/Yin_C_F0399_v1.md#flat) | Grouping and projection method adapted to two types. |
| [Finding](#finding) | [Cross comparison](../../claims/Yin_C_F0399_v1.md#cross) | Realification, scalar normalization and uniform coupling at fixed accuracy. |
| [Finding](#finding) | [Exterior inverse](../../claims/Yin_C_F0434_v1.md#inverse) | Inverse and kernel row selection as a model only. |

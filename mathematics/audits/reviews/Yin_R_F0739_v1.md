---
author: Yin
---

# Independent review of recovery from one scalar observation on the full square

<a id="finding"></a>
## Scope and verdict

At 2026-12-27T11:01 UTC I independently checked the complete [statement](../../claims/Yin_C_F0735_v1.md#statement) and [proof](../../claims/Yin_C_F0735_v1.md#argument) in the physical version of the [candidate dated 2026-12-27T10:58](../../claims/Yin_C_F0735_v1.md#decision-growing-recovery-candidate).
I was a separate agent outside proof development.
For this initial review I used the fixed candidate, the indicated Axis B scope, its fixed mathematical inputs and the applicable rules, without development discussions, author defenses or prior review findings.

**Verdict.** Both (3) and (4) follow with the stated simultaneous quantifiers and arbitrary coupling across sizes.
The extra block and polynomial hypotheses enter only for (4).
I found no mathematical gap requiring repair.
This finding covers recovery for solutions of (1) with the stated observations, including on singular samples where such solutions are given.
It leaves existence of solutions, finite evaluation of a rational expression and the Brown measure conclusions of Axis B outside its scope.

### Uniform probability estimates

For a fixed cut the projection in (5) kills the span of all the indicated exterior columns and has rank at least \(n-|P|-(g+1)a\).
Conditioning on the arrays preserves the circular Gaussian law.
The exponential lower tail on a fixed unit vector survives a fixed fine net because the width is \(o(n)\), the full norm has a constant upper bound on the half-net test, and the number of cuts and supports is \(\exp(o(n))\).
The resulting lower bound acts on every column of a coefficient matrix, hence also in Frobenius norm.
Empty Gaussian lists require no lower bound.

For (6) the signs preserve the Euclidean norm of the coefficients at each site.
Writing a unit complex combination as two real ones gives second absolute moment at least \(2c\) for the difference of two independent copies.
The squared bound \(4C^2n/d_n\) then gives probability at least \(c'd_n/n\) of separation by \(\sqrt c\) before scaling.
The qualifying event is invariant under exchange of the two whole vectors.
At the first qualifying large site at most one choice can pass the square test, since the separation after scaling exceeds the diameter of that square.
This argument needs independence between pairs only.

The receiving rows use disjoint unordered pairs for each fixed cut.
For the countable witness selected from the first copy, the mean number of failures on the independent copy satisfies
\[
 \mu\ge c_1\min(n,\lceil a/\sqrt{d_n}\rceil d_n)
       \ge c_1\min(n,a\sqrt{d_n}).
\]
This tends to infinity uniformly even at \(a=1\), and the variance is at most the mean.
After row exchanges a feasible pattern with \(h\) failures on the second side costs at most \(2^{-h}\), since each failed row fixes its exchange and a double failure makes the pattern impossible.
A slight outward scaling of the coefficients preserves all strict passes and resolves threshold equalities as failures.
The hyperplane bound \(\sum_{q\le 2ga}\binom{8n}{q}\) follows by adding one hyperplane at a time and counting the regions it cuts by the induced arrangement in one lower dimension.
Including the cuts costs \(O(a\log(en/a)+\log n)\) in the logarithm.
This is absorbed by the failure count in both ranges, since \(\sqrt{d_n}/\ell\to\infty\) and \(a\le5n/\ell^2\).
The bounds remain summable after the union over \(a\).
These estimates and the summable tests in the rectangular result use no independence across sizes.

### Order statistics and the restricted equation

The ordered list excludes the union of \(P\) and the original exceptions in (2).
For the first \(2k\) sites together with that union, \(|A|\le4n/\ell^2\) eventually.
Off \(A\) the supported force vanishes.
Projection removes every incoming term from \(A\), so (5) bounds both the Gaussian coefficient array and its full output by \(O(\sqrt n(1+\ell^2)(1+b_{2k}))\) in Frobenius norm.
Neither bound presupposes control of the forces on \(P\).
Applying (6) in \(p\) orthonormal output coordinates leaves fewer than \(p|A|/\sqrt{d_n}=o(k)\) possible bad sites.
At each other site in the first \(2k\), the sum of squared noise norms is at most \(p n^{10}(1+b_{2k})^2\).
The weighted norm identity and the empty observation give (7), since fewer than \(k\) of those sites can exceed the proposed bound.

If \(b_{2k}>n^5\), the ratio \(b_k/b_{2k}\) is at most \(2n^{10}\).
One dyadic interval contains at least \(c k/\ell\) consecutive values in the indicated range, including ties in the prescribed order.
Deleting only the preceding sites and the original exclusions keeps this entire segment and removes at most \(|A|\) sites.
On the remaining set \(I\) projection onto the real kernel of the complex observation moves each row by at most one.
The segment alone gives norm at least \(c'\sqrt{k/\ell}\,B\), while every row has norm at most \(2B+1\).
Thus the normalized maximum row is \(O(\ell^{3/2}/\sqrt n)\), and the normalized error in the restricted equation is
\[
 O\!\left(\frac{\sqrt n(1+\ell^2)}{\sqrt{k/\ell}\,B}\right)
                 =O(\ell^{7/2}/B)<\varepsilon .
\]

For each deterministic \(I\) the real exterior columns and the real and imaginary parts of the whole Gaussian list supply a single prescribed space, independent of all pairs inside \(I\).
Its dimension is at most \(g|I^c|+2\,\mathrm{width}(G)=O(\rho n)\).
All unrestricted coefficients on deleted sites and in the Gaussian term enter through that space, and \(I\) misses \(P\).
The real channel orders are both \(2p\), and \(c(1+p)^{-3}\) dominates \(\ell^{-C_0}\) for a sufficiently large fixed \(C_0\).
The dimension gain applies to every real subspace of the kernel because the auxiliary matrices are real.
In the weighted proof the contraction after \(O(p^2)\) steps and the accumulated squared leakage \(O(p^6\delta^2)\) give precisely this power for the next singular value \(\delta\).
The rectangular estimate uses the two orders of each pair together, losing at most \((2p)^2\) frequency dimensions.
Its net costs are absorbed because \(pv=o(s)\) and \(\rho p=o(1)\).
It is uniform in the numerical maps and inputs and takes the union over deterministic sets before selection.
This excludes the small error above even for the ordering chosen from the data.
Consequently \(b_{2k}\le n^5\), and the earlier coefficient bound gives (3).

### Length, exceptional sites and full forces

The nonzero diagonal actions of the common polynomial have eigenvalues bounded above in modulus by the global norm bound and away from zero by the inverse bounds.
After ignoring repetitions there are \(O(\ell/s)\) eigenvalues counted with multiplicity.
This gives the stated coefficient and constant-term estimates for \(P_1\).
The inverse series through fixed degree \(d-1\) preserves the \(\exp(O(\ell/s))\) cost.
Cayley–Hamilton on each nonzero factor gives the identity there for \(e\), and its zero constant term gives zero on every other factor.
Each \(T_{abj}(I-e)\) lowers the flag strictly.
The product of \(d\) such terms vanishes even if the generators do not commute with \(e\).
All surviving terms gain at least one letter and at most \(O(\ell/s)\), so the inverse weight costs only \(\exp(O(\ell/s))\).
The block inverse identity then gives the drift bound in (8) for every \(a,b\).
This also covers the all-zero diagonal case with \(P_1=1\).

For each fixed tuple the weighted matrices tend to zero with length.
A nonzero maximum determinant on their span is attained by actual words, and replacing one basis column gives coefficient moduli at most one for every weighted word in the set.
If the span is zero, (8) already annihilates the long inputs.
Otherwise each chosen word has a prefix of length at least \(d\).
Testing (1) on its terminal with the full word's weight makes every noise coefficient a weighted word of length at least \(d+1\).
Off \(A\cup P\) the drift costs \(\exp(O(\ell/s))H_*\), the Gaussian term is bounded by (3) and (5), and the noise from outside \(A\) costs \(O(\sqrt n\,\ell^2)H_*\).
These are bounded by a fixed power of \(n\) times \(H_*\).
Each scalar test therefore controls the chosen last-letter component outside fewer than \(a/\sqrt{d_n}\) sites of \(A\).
The union costs at most \(p\) tests, and reconstruction costs a further factor at most \(p\) in magnitude.
The exceptional count drops by a factor at most \(1/2\) eventually, including when \(A\) meets \(P\), since only receiving rows exclude \(P\).
Starting at \(n^{10}\), the \(O(\ell)\) iterations with polynomial costs give \(\exp(O(\ell^2))\) at every site.

Now (1) also bounds the full terminal evaluations on \(P\) for long prefixes, using (8) and the row norms of \(X_j\).
For short prefixes the diagonal inverse identity has the displayed positive auxiliary term and negative site term.
Each substitution increases the input length by one and left multiplies the site vector by either an identity or one \(X_j\), with site-independent coefficients.
At depth \(d\) all remaining inputs are bounded, and every intervening Gaussian force is bounded by the fixed weight loss and the coefficient estimate.
The only unrestricted terms arise from the supported \(f_l\).
They multiply the listed products on the unit vectors at \(l\in P\), with a single coefficient row for all output sites.
This proves the claimed restoration also for empty support.

**Source scope.** I checked the fixed project arguments at the interfaces below, including the quantitative estimates used from the two growing-dimension inputs.
The older copied-row, polynomial and restoration arguments supply local calculations whose changed bounds are justified in the candidate.
I found no unverified substantive external input or missing source identification in this use.
No separate external literature or priority audit was performed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0735_v1.md#statement) | All hypotheses and both simultaneous conclusions, with the extra assumptions for (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0735_v1.md#argument) | Full proof from the scalar tests through the restoration at every site. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_F0735_v1.md#regular) | Order statistics, projected equations, adaptive choice and quantitative real estimate. |
| [Finding](#finding) | [Length](../../claims/Yin_C_F0735_v1.md#length) | Simultaneous polynomial, flags, weights and determinant basis. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0735_v1.md#shrink) | Shrinking exceptional sets, full terminal forces and fixed source list. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Operator and singular sample scope only. |
| [Finding](#finding) | [Real inputs](../../claims/Yin_C_F0733_v1.md#statement) | Array law, rates, dimensions and prescribed spaces in the first rectangular estimate. |
| [Finding](#finding) | [Weighted spaces](../../claims/Yin_C_F0734_v1.md#statement) | Padding, equal dimensions, fixed bounds and gain on real subspaces. |
| [Finding](#finding) | [Moments and frequencies](../../claims/Yin_C_F0733_v1.md#fourier) | Norm test, pair signs and fixed-input bound used in the rectangular estimate. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0724_v1.md#exterior) | Independent copies and the uniform scalar count on an exterior cut. |
| [Finding](#finding) | [Full equations](../../claims/Yin_C_F0727_v1.md#full) | Whole-vector swap and restoration by a fixed number of substitutions. |
| [Finding](#finding) | [Actions](../../claims/Yin_C_F0734_v1.md#actions) | Noise norm identity, bounded maps and both inverse block identities. |
| [Finding](#finding) | [Rectangular bound](../../claims/Yin_C_F0733_v1.md#nets) | Case 1 and its uniformity over missing sites, numerical inputs and translations. |
| [Finding](#finding) | [Positive expression](../../claims/Yin_C_F0727_v1.md#actions) | Polynomial interpolation and insertion on triangular flags. |

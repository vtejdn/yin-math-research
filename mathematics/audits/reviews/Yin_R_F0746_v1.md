---
author: Yin
---

# Independent review of recovery from a positive fraction on ordered arrays

## Finding

At 2026-12-27T11:53 UTC an isolated Codex reviewer for Yin checked the complete [candidate of 2026-12-27T11:49](../../claims/Yin_C_F0742_v1.md#decision-rotated-observations-candidate).
The reviewer had no role in developing the proof and received the fixed candidate, the scoped mathematical inputs and the governing instructions without development dialogue, author defenses or prior review findings.

**Verdict.** The argument proves both bounds in (2), including their simultaneous and arbitrary-coupling assertions, and the conditional quotient and dimension conclusions at the stated scope.
I found no outstanding proof gap in this version.
The measurements at the primary sites and the positive observing fraction for each required order in the quotient application are essential to the argument.
This review covers the use of the dependencies below and the full local reasoning, including the example.
It supplies no ordered sampling theorem, construction of the assumed target representations, spectral comparison or completion decision for the Task.

### Real projections and the exterior estimate

The scalar padding makes \(\ker b_0\) the orthogonal complement of \(\mathbb C e_0\).
In real coordinates the first gain in the ordered estimate is at least \(c(1+p)^{-3}\) by the product-space estimate with \(2g\) noises.
For the second, the inverse bound gives
\[
 \operatorname{dist}(\mathcal D x,(\mathbb C D e_0)^r)
 \ge c\,\operatorname{dist}(x,(\mathbb C e_0)^r)=c\|x\|
 \qquad(x\in V_0^r).
\]
Projection of the output of \(\pi M_E\) to its first \(k-1\) real singular directions leaves an amplified map of rank at most \(r(k-1)\) on \(E^r\) because the auxiliary coefficients are real.
Its error is bounded by \(C s_k(\pi M_E)\), which verifies the required stretch on a unit kernel vector.
For the Gaussian test the removed complex dimension is at most \(2g|A|=o(n)\).
The exponential lower tail at a sufficiently small fixed threshold absorbs \(4^n\) set choices and the net in complex dimension \(O(\rho n)=o(n)\).
Conditioning on the arrays at fixed sets leaves the Gaussian law unchanged.

In (3), dropping \(b_*-1\) largest columns leaves each normalized column of norm at most \(e^{s/10}/\sqrt{b_*}\) in the nontrivial case, including ties.
When the tested set has fewer than \(b_*\) columns its entirety fits the strict exception bound.
The tested pairs form a rectangle disjoint from all exposed pairs because the receiving rows exclude \(A\).
Thus even under reflection the remaining rows are independent, and the exposed column space absorbs arbitrary coefficients of either order on the other columns.

For the conditional copies the offsets cancel and the variance of a complex linear form in their difference uses the sum of the variances for its real and imaginary parts.
Averaging over the offset records gives \(V'_i\ge c e^{-2a_n}/n\).
The squared bound per summand is \(C e^{-s}e^{s/5}/b_*\), so division of the fourth moment by \((V'_i)^2\) costs at most
\[
 C\left(1+\frac{n e^{2a_n-4s/5}}{b_*}\right)\le 2C/q .
\]
Truncation at \(C_2 V'_i/q\) loses at most \(V'_i/2\) by this estimate.
For a smaller threshold, the truncated variable retains at least the ratio of the thresholds times its former value.
The two equal marginals therefore give the stated truncated lower bound about every fixed center, without a conditional covariance assumption.
The Laplace bound then yields (4) by choosing \(c_3^2/C_1<c_2\).

On the triangle norm event the nearest point of the exposed space has polynomial norm in \(\ell\).
The two nets give error \(O(e^{-a_n}\ell^{-4})\), smaller than the radius in (4) even at \(|R|=n/\ell\).
The probability estimate for a fixed representative uses no conditioning on that norm event.
For \(q<1\), \(q|R|\ge a e^{3s/10-2a_n}/\ell\) dominates \(a\ell+\ell\) since \(v+a_n=o(s)\).
For \(q=1\), the logarithmic count is \(O(n(v+a_n+1)/\ell^2+\ell)=o(n/\ell)\) uniformly up to the largest allowed \(a\).
Both margins give summable failure probabilities, including the choices of the band, discarded columns and direction.

### Visibility and the length iteration

Prefix multiplication preserves the equations and selects a subset of the weighted positive coordinates for \(x_i^u\).
Failure of (5) forces \(\mathcal N\ge c e^{-s'/40}S\), so the row cap holds and the residual after normalization is \(O(e^{-7s'/40})\).
Strict separation allows at most one partition interval to meet both the observing group and the tested columns.
Every observing row outside that interval sees the full tested mass in the appropriate sign, so its normalized trace exceeds \(e^{-s'/20}\).
For fixed \(I,J_*\) the two restrictions of the outside triangles and the real and imaginary Gaussian columns furnish a menu independent of the interior pairs.
Their dimension is \(O(n/\ell^2+\rho n)\), and projection outside \(J_*\) removes the unseen empty drift.
The ordered bound applies at each of the finitely many fixed multiples of \(s\) with real dimension \(2p=O(\ell/s)\).

Observations to the right of the left band first control minus images on that band, which then supply observations for the plus test to its right.
The right band exchanges these roles.
For words of length at least \(g+2\), changing one or both of two matching signs in the initial \(g+1\) letters uses the polynomial identity for the two conjugate unit phases and leaves the final sign fixed.
The finite prefix choices preserve the squared norm estimate over suffixes, even at coinciding phases or zero amplitudes.

At an interior receiving row, a column to the right supplies plus and lies outside the left region, and a column to the left supplies minus and lies outside the right region.
Both signs are available for the same-site drift there.
This verifies the projection giving (8) and the residual bound on each next band.
For \(\Gamma_{k_*+t}\) the last-letter identity (7) reads precisely the words of length at least \(k_*+t+1\).
Taking the union of the scalar exceptions costs at most \(2p\) times the scalar size bound.
Taking the Euclidean norm over orthonormal coordinates in (3) costs no such factor in the error, since the total corresponding input norm is at most \(S/\omega\).
Columns inside the next left band need no new plus estimate, and those inside the next right band need no new minus estimate.
The other direction at each of these columns is tested from the opposite band.

The widths exceed the required minimum after deletions and the total end regions avoid \(P\).
As \(\log(2p)=O(v)\), the final exceptional size is at most \(n e^{-r_0 s/3}<1\).
Iteration of (9) amplifies the initial estimate and the accumulated \(e^{-s/10}S\) errors by at most \(\exp(O(h(v+a_n)))\), with \(h(v+a_n)=o(s)\).
At the left end the minus substitution in (11) leaves only runs of plus inputs within that end.
At the first repeated component both switched terms end in minus.
The plus substitution at the right end leaves runs of minus inputs, and the switched terms end in plus.
Each run uses at most \(g+1\) triangle operators with site restrictions of norm at most one.
For a fixed run, appending its letters is injective on the original words, so the sum over paths is controlled by operator norms without a factor counting the sites.

### Short lengths and completion of the estimate

The roots of \(q\) have a fixed upper bound from \(L\) and a positive lower bound from its diagonal inverses.
For \(m_q>0\) and \(0\le j<k\), \(\binom{m_q+j-1}{j}\le 2^{m_q+j}\), so even with the growing cutoff the coefficient and weight costs are \(\exp(O(h))\).
The polynomial \(1-qQ\) vanishes to order at least \(k\) at zero.
Its evaluation on noisy diagonal factors is the identity by their characteristic polynomials.
The all-\((I-e)\) term vanishes after \(d\) strictly triangular factors, including when there are no noisy factors.
Every other term has the requisite length, with an injective suffix map for each fixed replacement.
Thus (13) requires no uniform conditioning of a word basis.

For \(t<d\) the ordering of disjoint groups is possible for every sign path by acyclicity.
The bound \(e^{-s'/40}\le e^{-s'/80}\) propagates the observation at the next scale.
In (15) both the inverse correction and the off-site noise append one letter.
The Gaussian lower bound on the final group controls the common coefficients and the upper bound propagates the result to \(P^c\).
The short measurements cover \(P\) directly.
Only a fixed number of powers of \(\ell\) occur in this descent, which is empty for \(d=1\).
Under the contradiction hypothesis all contributions to \(S_1/S\) tend to zero.
This also rules out \(H_*=0<S\).
For the remaining bounds one uses \(G\) on \(J\) for the full coefficients, then (7) and the inverse identity for positive terminal coordinates everywhere and empty coordinates off \(P\).
This argument also applies when \(S=0\) or the Gaussian list is empty.
All probability exclusions used above are summable or covered by the simultaneous ordered estimate, so independence across sizes is unnecessary.

In the example the two phase vectors have determinant \(2{\rm i}\) and all products of two noises vanish.
The only transmitted nonzero term is the plus image of the middle site, canceled exactly by the drift to its left.
Taking \(M\ne0\) leaves \(S=\omega|M|\) with identically zero observations to the right.

### Quotient and scope of the application

The bound \(K\) counts one stacked vector per support site, short word and ordered component.
For a row killing \(U\), (16) supplies the support observations and also the empty values on \(P\).
Off \(P\), \(\ell^{C'}e^{s/5}\sqrt n\le n^2\) eventually.
For the target estimate the positive terminal expressions control the full forces even at \(P\), and the coefficient bound and \(\|G\|\) control the Gaussian part there.
Subtracting it and applying the assumed source left inverse incurs the stated costs.
This use presupposes the ordered conversion for the enlarged target list, including the drift images via the noise images as in the scalar test.

Every multiple of a quotient row annihilating the surviving span meets the observation tests for each order.
Scaling forces it to vanish on the projected targets and, by the same uniform site bound, on the projected columns of both orders at every site.
The latter observation also covers an old row seeing the opposite order from the one selected in the pool.
The loss in target dimension is at most \(\dim U\).
The determinant normalization in the quotient has the original quantile lower bound, since after the span deletions each nonzero row has positive quantile and the row replacement argument acts entirely in \(\bar B\).
For \(B=Q_U^{-1}(\bar B)\), the surjection \(\bar\Lambda Q_U|_B\) has kernel \(U\).
Subtracting any lift of a prescribed projected right side therefore leaves a free vector in \(U\).
Its coordinates cost \(\dim U\) per row and its basis costs \(D\dim U\) common entries, independently of the choice of lift.
This argument requires the declared observing fractions after deletions and a fixed auxiliary order before choosing the lower bound on the level count.

**Source scope.** The cited fixed mathematical inputs supply the interfaces used in the proof.
I found no unresolved source identification for the local estimates.
The signed target construction and sampling count were checked for their stated uses only.
Their further extension to ordered arrays remains outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0742_v1.md#statement) | Full hypotheses, simultaneous estimates (2) and fixed dimension allowance. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0742_v1.md#argument) | Complete proof from the real projection through the final quotient lift. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0742_v1.md#squares) | Conditional copies, fourth moments, unrestricted exposed columns and summable nets. |
| [Finding](#finding) | [Directional tests](../../claims/Yin_C_F0742_v1.md#visible) | Prefix contraction, observations, menus and phase switches. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0742_v1.md#iteration) | Terminal norm, both bands, exceptional sizes and rate losses. |
| [Finding](#finding) | [End regions](../../claims/Yin_C_F0742_v1.md#ends) | Restoration of both signs in squared norm. |
| [Finding](#finding) | [Short products](../../claims/Yin_C_F0742_v1.md#flags) | Polynomial insertion, bounded descent, remaining estimates and example. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_F0742_v1.md#quotient) | Conditional target testing, quantiles, dimension loss and lifted kernel. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation context only. |
| [Finding](#finding) | [Ordered assumptions](../../claims/Yin_C_F0741_v1.md#statement) | Array law, rates, observations, trace threshold and independent menus. |
| [Finding](#finding) | [Ordered norms](../../claims/Yin_C_F0741_v1.md#fourier) | Strict triangle bounds and reflected pairs. |
| [Finding](#finding) | [Ordered uniform estimate](../../claims/Yin_C_F0741_v1.md#nets) | First version of (3) at finitely many fixed scale ratios. |
| [Finding](#finding) | [Padded spaces](../../claims/Yin_C_F0734_v1.md#statement) | Norms, real gain and bounded auxiliary inverse. |
| [Finding](#finding) | [Block actions](../../claims/Yin_C_F0734_v1.md#actions) | Drift and last-letter identities. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_F0731_v1.md#statement) | Two physical orientations of a component. |
| [Finding](#finding) | [End elimination](../../claims/Yin_C_F0731_v1.md#shrink) | Substitution choice and termination of each directional run. |
| [Finding](#finding) | [Flags](../../claims/Yin_C_F0735_v1.md#statement) | Bounded triangular blocks and common positive polynomial. |
| [Finding](#finding) | [Gaussian projection](../../claims/Yin_C_F0735_v1.md#exterior) | Independent list on projected row sets. |
| [Finding](#finding) | [Positive words](../../claims/Yin_C_F0735_v1.md#length) | Flag argument with increased truncation length. |
| [Finding](#finding) | [Phase identity](../../claims/Yin_C_F0726_v1.md#most) | Equation (6) on two matching occurrences. |
| [Finding](#finding) | [Quantile construction](../../claims/Yin_C_F0736_v1.md#columns) | Span deletion, determinant normalization and lower Gram bound in a quotient. |
| [Finding](#finding) | [Old equations](../../claims/Yin_C_F0736_v1.md#equations) | Common basis and unrestricted kernel coordinates in (9). |
| [Finding](#finding) | [Terminal expressions](../../claims/Yin_C_F0737_v1.md#separate) | Length and coefficient requirements for the assumed ordered representations. |
| [Finding](#finding) | [Scalar test](../../claims/Yin_C_F0737_v1.md#scalar) | Source subtraction, individual drive and axis placement, and drift inclusion at the conditional interface. |

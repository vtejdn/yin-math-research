---
author: Yin
---

# Independent review of the quadratic converse with three positive and two negative squares

## Finding

At 2026-12-27T22:36 UTC an isolated agent for Yin reviewed the complete [candidate of 2026-12-27T22:32](../../claims/Yin_C_F0839_v1.md#decision-degree-profiles-candidate).
The reviewer took no part in developing the proof and received the fixed candidate, scoped inputs and rules without development discussion, defenses or prior review conclusions.

**Verdict.** The proof establishes the per-letter converse, the stated mode implications and the consequence for at most five pure squares.
Two constant terms in the displayed expansion of \(V\) need local correction before adoption.
They affect neither the derivatives used in the proof nor the endpoint values computed from (5).
I found no missing mathematical step or unresolved source input.

### Table reduction and the rectangle estimate

For the replicated graph the bias of a normalized degree is at most \(1/N\) and its variance at most \(1/(4N)\).
The resulting deterministic mean-square approximation controls both density and objective by Cauchy–Schwarz and boundedness of \(\phi'\), with \(p\) fixed throughout the approximation.
At fixed edge count transferring an edge to a vertex of at least the same degree that lacks this edge strictly increases either objective by strict convexity.
For an edge \((i,k)\), \(i<k\), nesting first connects each earlier vertex to \(k\), then to each distinct vertex through \(i+1\).
This forces the initial clique, independent remainder and decreasing rows used in (3).
Adding the clique diagonal changes each degree by at most \(1/N\).
Integrating each initial column from zero to its height gives exactly the last term of (3), including where \(\phi'\) is negative.

The row optimization may relax the grid since it gives an upper bound.
Two interior plateaus can be varied in both directions preserving area until a merger or bound, and convexity ensures that one endpoint suffices.
With one interior plateau, the clique contribution is convex by the perspective inequality.
The column contribution is \(v\phi(w)+(L-v)\phi(u)\).
Its secant representation in the candidate is convex in \(u\) because \(Lw-a\ge0\) and the slope of \(\phi'\) is constant or drops from 20 to 8.
If \(w=a/L\) the rectangle already has full width.
Otherwise both endpoints in \(u\) give rectangles.
For (4) the quotient is affine below \(p\) for the weighted objective, and above \(p\) the variable part is \(4aw+a(4a-6p^2)/w\).
A negative reciprocal coefficient makes this increasing, while a nonnegative one gives convexity with matching derivative at the join.
For the ordinary square the quotient is linear throughout.
Empty and full diagrams pose no division problem by direct evaluation.
The limits \(c^2\le p\le2c-c^2\) keep \(c\) and \(1-c\) positive for fixed interior density, justifying passage to (5).

### Arithmetic and strictness

For the square the derivative of \(U\) has the sign of \(3c^2-p\) in the interior, and complementing changes the average squared degree by \(1-2p\).
This gives (1), including the constant endpoint tables.
For the weighted \(U\), both displayed branches agree with (5).
On \(c\le p\) its second derivative is at least \(2/p-12p>0\).
On \(c\ge p\) the concave derivative vanishes at \(\sqrt p\), so once nonnegative it stays nonnegative up to that endpoint.

For \(V\), put \(s=1-c,\ q=1-p,\ h=1-s/2-q/(2s)\).
The average squared degree is
\[
 M=1-2q-s^3/4+qs+q^2/(4s).
\]
Since \(h\le p\), the weighted average in (5) is \(10M-6p^2-6q^2h\) for \(c\le p\), and \(4M+6s(p-h)^2\) for \(c\ge p\).
Thus the terms independent of \(s\) in the [two branches](../../claims/Yin_C_F0839_v1.md#objectives) must be \(4-8q-12q^2\) and \(4-8q-6q^2\), respectively.
The submitted \(4-10q-6q^2\) and \(4-14q\) give branch values \(342/125\) and \(-58/125\) at \(c=p=1/5\), where (5) gives \(62/125\) for both.
Replacing just those two terms closes the discrepancy.
All terms depending on \(s\) are correct.

The first derivative factorization for \(q\le s\le\sqrt q\) is nonnegative since \(q^2-q/3-2q^2/5>0\).
On \(s\le q\), \(V'''=3-15q^2/s^4<0\) in this coordinate and \(V'(q)=(1-q)(9q-5)/2>0\).
Hence there is no interior maximum above the endpoints and \(V(p)\) in the original coordinate is bounded by the star value.
Directly from (5), the star, clique and \(U(p)\) give
\[
 4c_0+4(1-c_0)c_0^2+6c_0^2(1-c_0)^3,\qquad
 4p^{3/2}+6p^2(1-\sqrt p),\qquad p+7p^2-4p^3.
\]
Subtracting these from \(2p+3p^2\) gives the three printed gaps.
Their minimum is positive on each compact subinterval of \((0,1/4)\).
At \(p=1/4\) the clique gap vanishes, and the proof correctly changes estimates.

### Covariance and the variance deficit

The two single-site centered projections of \(D/p\) are orthogonal with squared norms \(v\), leaving squared residual at most \(A\) after also removing the constant.
The analogous projections for \(H/q\) give a combined inner product \(1-2C\) before the residuals.
Nonnegativity of the original inner product and Cauchy–Schwarz give both parts of (7).
For \(p<1/4\), \(C_+\le E(1-s)_+t\) in the normalized degree notation.
The uniform gap in (2) divided by \(p^2\) preserves the strict bound at every positive limiting \(p<1/4\).

For larger limiting \(p\), applying Cauchy–Schwarz to \((\sqrt{1+w},\sqrt{2B})\) and \((1/\sqrt{1+w},\sqrt{A/2})\) gives (8).
Failure of (6) forces \(C>0\) and (9).
For \(p\le1/2\) the star dominates by concavity of the difference in (1), so \(A\ge(1-p)/(1+\sqrt{1-p})^2\).
On \([1/4,3/10]\) this exceeds \(1/5\), so \(2v=1/p-1-A<14/5\) and (9) requires both \(w<1/5\) and \(w>1/5\).
On \([3/10,1/2]\) it exceeds \(1/6\), yielding \(6v<13/2\) and \(w>8/31\), incompatible with \(1/(1+w)>29/36\).
For \(p>1/2\), \(v<1/2\) forces \(w>1/2\) and \(w\le1/2\).
These contradictions use only closed estimates before splitting at the limiting \(p\), including when a mean tends to one.

### Application and scope

The diagonal rank and norm comparison and exclusion of fixed amplitude bands on square letters precede any coefficient test.
In the band argument independent successes within each row give a positive fraction in expectation of rows of large squared norm.
The compression \(G\) of \(X^2\) to those rows after an upper cutoff has expected squared Hilbert–Schmidt norm \(\mathbb E\operatorname{Tr}G^2=O(n)\) by the distinct two-step paths.
Cauchy–Schwarz and interlacing then bound the expected spectral mass beyond each fixed threshold away from zero along the subsequence.
Given that letter, with probability at least one half the other letters are controlled on a subspace of at least half the spectral rank.
For a sufficiently large threshold the nonzero square term then forces positive mean mass beyond the support of the target law.
The common slow cutoff then loses negligible rank, and centering costs vanishing normalized Hilbert–Schmidt norm.
In the second moment calculation the alternating two-color trace costs \(O(1/n)\), the repeated single edge on a square letter costs \(O(\eta_n^2)\), and a nonsquare letter occurs at most twice.
Thus arbitrary pseudovariances are allowed.
The bounded second moments pass the first moment to the limit and lower semicontinuity gives exactly the direction in (10).

Vanishing mean deficit removes that letter's degree in mean square.
For positive limiting means the finite normalizations are valid eventually.
The diagonal cost divided by \(\beta_i^2m_i^2\) is \(2/m_i-1-v_i=1+3v_i+2A_i\), and likewise on the negative side.
Centering \(T\) costs a vanishing squared mean.
Within each sign Cauchy–Schwarz uses factors at most three and two.
If any square deficit survives, balance ensures both signs, and (6) makes every cross estimate strict with the factors \(1/2,1/3\) since their product is \(1/6\).
The multiplicities exhaust at most the remaining costs, contradicting (10).
This applies after extraction from every subsequence.
The square tails are bounded by \(n m_j/(n-1)\) eventually at each fixed threshold in the Task normalization.

All deficits now vanish in mean, including the \(1/n\) on nonsquare letters, giving convergence of the second moment about the target mean.
For an active nonsquare letter \(X\) this supplies the uniform projection estimate (7) of the conditional argument.
Its estimate (8) uses the linear conditional mean or a mixed partner \(Y\) with \(\operatorname{tr}_n(I-\mathbb E Y^2)\to0\).
The cross term is negligible because \(\|\mathbb E_Y YXY\|_{\rm HS}\le\|X\|_{\rm HS}/n\).
A fourth moment bound is needed only for a truncated square partner.
Taking the spectral projection above large fixed \(L\) excludes fixed bands and controls entries above \(2L\) by the row inequality there.

Weak sufficiency uses the selfadjoint comparison under (D-trunc) on the active letters, with summable concentration at each fixed tolerance.
Necessity uses only the law at each size.
Testing the distributional Laplacian against smooth compactly supported functions and averaging the bounded spectral integrals gives vague convergence of the mean measures from local potential convergence in probability.
The limit has mass one, so convergence is weak.
The bounded centered kernel gives all finite local norms and positive moments under weak convergence almost surely.
The ordinary potential sufficiency invoked here uses the additional bounded average raw diagonal second moments.
These implications survive deterministic subsequences and invertible complex affine output changes by pushing the laws forward or back and applying the same potential arguments to the transformed law.

For a common sign the balanced subset distribution in the four-square test charges only the empty set.
With at most two of either sign the subset sum squared is bounded by twice the sum of squares.
With three against one, balance bounds the sum of squared positive mean contributions by the square of the single negative mean contribution, proving the claimed nonnegative test.
After combining repeated letters and discarding zeros, these cases and the fixed weighted four-to-one mean converse cover the remaining pure-square cases up to reversal and permutation.
The latter input is used for necessity alone, with the same mode argument thereafter.
This review checks its statement and applicability without a fresh audit of its third moment proof.
It gives no general mixed four-to-one converse or completion of Axis A.1.

### Sources

I checked the cited secondary account in Ábrego et al., arXiv:0808.2234v2, pp. 2–3 and §2.1, pp. 5–6.
Theorem 2 [AK] there concerns squared degrees of finite simple graphs at fixed edge count.
Dividing by \(N^3\) gives the clique and complementary clique limits in (1) when \(2e/N^2\to p\).
The threshold comparison matches the nested neighborhoods.
The source attribution is adequate at this scope.
I did not inspect the original 1978 proof.
Both table estimates and the covariance inequality have local proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0839_v1.md#statement) | Sign counts, active letters, modes and pure-square consequence. |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_F0839_v1.md#degrees) | Both table estimates, replication and nested graph reduction. |
| [Finding](#finding) | [Rectangles](../../claims/Yin_C_F0839_v1.md#rectangle) | Plateau reduction, convexity, degeneracies and limiting parameters. |
| [Finding](#finding) | [Objectives](../../claims/Yin_C_F0839_v1.md#objectives) | Both extrema, two local constant corrections above and uniform gaps. |
| [Finding](#finding) | [Covariance](../../claims/Yin_C_F0839_v1.md#covariance) | Strict inequality and positive limiting means. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0839_v1.md#application) | Entire variance and per-letter argument through all mode implications. |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of necessity for active letters only. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (D-trunc) and (L-off). |
| [Finding](#finding) | [Quadratics](../../claims/Yin_C_F0823_v1.md#statement) | Polynomial and array conventions, convergence modes. |
| [Finding](#finding) | [Moment reduction](../../claims/Yin_C_F0823_v1.md#argument) | Reduction through (2), endpoint orthogonality and four-square test interface. |
| [Finding](#finding) | [Four squares](../../claims/Yin_C_F0823_v1.md#four) | Four or fewer and common-sign coefficients. |
| [Finding](#finding) | [Weighted squares](../../claims/Yin_C_F0838_v1.md#statement) | Fixed mean converse with four positive and one negative weight. |
| [Finding](#finding) | [Inherited conventions](../../claims/Yin_C_F0837_v1.md#statement) | Array and mean-law hypotheses of the weighted input. |
| [Finding](#finding) | [Modes specified](../../claims/Yin_C_F0537_v1.md#statement) | Active-letter definition, weak and potential implications. |
| [Finding](#finding) | [Bands](../../claims/Yin_C_F0537_v1.md#tails) | Diagonal removal and fixed-band implication. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_F0537_v1.md#squares) | Spectral exclusion and common centered cutoff. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_F0537_v1.md#moments) | Two moment identities before the subset test. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0537_v1.md#mixed) | Estimates (7) and (8) and both tail regimes. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0537_v1.md#modes) | Weak and local potential comparisons. |
| [Finding](#finding) | [Weak comparison](../../claims/Yin_C_F0397_v1.md#weak) | Selfadjoint sufficiency and diagonal removal. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded continuous kernel in finite disk norms. |
| [Finding](#finding) | [Ordinary potentials](../../claims/Yin_C_F0393_v1.md#statement) | Fixed polynomial and bounded average raw diagonal second moments. |
| [Finding](#finding) | [Degree source note](../literature/AFNW09/readme.md#yin-degree) | Secondary attribution and edition. |
| [Finding](#finding) | [Quoted theorem](../../literature/pdf/AFNW09--arxiv-v2.pdf#page=3) | Theorem 2 [AK] and the two finite degree maxima. |
| [Finding](#finding) | [Threshold comparison](../../literature/pdf/AFNW09--arxiv-v2.pdf#page=5) | Section 2.1 on pp. 5–6. |

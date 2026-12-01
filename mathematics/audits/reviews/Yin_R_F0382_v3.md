---
author: Yin
---

# Independent review of the fourth-moment alternating determinant at zero

<a id="fourth-real-alternating"></a>
## Finding on the original real entry laws

Review performed on 2026-12-01T19:19 UTC for Yin.
The reviewer worked outside development of this version, from its fixed statement, proof and necessary fixed dependencies, without access to its working draft, author explanations or prior findings on v3.
The complete statement holds for fixed centered real upper laws of variance one with finite fourth moment and fixed centered independent real diagonal laws with finite second moment, including a zero diagonal.
For \(U_N=(3N)^{-1}\log|\det H_N|\) the value \(u=(\log 2-1)/2\) is the even marginal limit in probability and the dyadic almost-sure limit under every coupling.
Odd sizes have \(U_N=-\infty\), and the all-size almost-sure limsup equals \(u\) under every coupling.

### Transfer of the prefix guards

The physical covariance is \(S(T)=(\operatorname{Tr}T)I-T^{\mathsf T}\), and \(I+S/2\) is invertible at the physical root \(iI/\sqrt2\).
Only the local block conclusion of the fourth-moment physical theorem is invoked.
Each native prefix threshold is \(\epsilon_M\sqrt M\ge\epsilon_N\sqrt n\).
The dominated tail estimate and geometric sum inside the fourth upper or second diagonal moment give both \(o(1)\) marginal probability and dyadic summability for the full-array exception at each fixed relative cutoff.
Delaying the successive decreasing cutoffs as in the claim preserves both estimates for their diagonal sequence, with the factor-two reserve covering \(\sqrt{n/N}\).
The sole union over prefixes in this transfer uses the polynomial bounds of the individually censored models.
Rescaling the resolvent window by \(\sqrt{M/N}\) gives the low site masses and eigenvalue count on the common physical normalization.

For the separate full-array norm comparison the number of upper edges above \(T\) incident to a site is bounded by a fixed constant with arbitrary polynomial confidence, using independent flags of probability \(O(N^{-2}\log^{12}N)\).
On the common exception's complement the uncentered tail has small maximum absolute row sum, its centering costs \(O(\sqrt N/T^3)\), and the true diagonal has norm \(O(\epsilon_N)\).
In a contributing intermediate trace walk with \(e\le s\) edges, the contribution per pattern is bounded by
\[
 N^{e+1}(C/(N\log^4N))^e(C/\log^3N)^{2s-2e}
 \le N(C/\log^2N)^{2s}.
\]
The pattern count and \(s=\lceil\log N\rceil\) then give the claimed superpolynomial probability bound at norm \(\log^{-1/2}N\).
All three full-part bounds pass to principal restrictions.

I checked assumptions (1)–(5) and Theorem 2 on printed p. 4 of Anderson's fixed arXiv-v3 PDF as an established external result.
For its use alone the three original upper laws have zero diagonals, real and constant imaginary parts are independent, and the laws may differ across colors.
The rotated sum of squares is a polynomial of the original independent colors.
The two orthogonal creation ranges give a free stacked norm lower bound \(\sqrt2-1\).
Anderson therefore supplies variance-independent marginal quantiles for the channel gap and for the single-color norm edges at any chosen sequence of prefix sizes.
In the centered core the minimizing vector has stacked norm \(O(L)\) by the normalized trace.
The squares of the positive changes of the minimum under independent coordinate replacements sum to \(O(L^4/M)\) by expanding at this minimizing vector.
For a single upper or lower spectral edge the corresponding maximizing-vector calculation gives \(O(L^2/M)\).
Exchangeability and Efron–Stein yield the variance estimates, so the marginal quantiles and Chebyshev bound each bad prefix by \(O(L^4/M)\) at a fixed slack.
A fixed channel net suffices on the operator-norm guard.
For each balanced split a single nontrivial upper law supplies \(cM^2\) raw entries of magnitude above a fixed positive number except with probability \(\exp(-cM^2)\).
Orthogonality of the coefficient matrices prevents other colors from canceling this Hilbert–Schmidt contribution.
The union over splits and prefixes preserves the macroscopic singular-count estimate.

### Predictable observations and the ordinary logarithm

For each projected real frame of dimension \(l=2,3\) the one-direction characteristic function has Gaussian decay on the ball of radius \(cM^{31/64}\), by the uniform small-argument estimate for the three upper laws and the cutoff on the site masses.
The compact Fourier support after smoothing at \(\epsilon=M^{-1/4}\) fits inside this ball.
Each test entry has bounded second moment given the past, so the loss to the test norm cutoff \(M^{1/16}\) is \(O(M^{-1/8})\).
The sphere net contributes at most \(CM^{(l-1)/16}\epsilon=O(M^{-1/8})\) after using the \(l\)-dimensional small-ball bound.
The projected frames and the switch from the initial gap construction are predictable.
At remainder one the odd prefix has a positive product away from its simple kernel.
At remainder two singular-value compression transfers the even minor missing one channel to the actual odd prefix, retaining its full physical site for the next fresh draw.

In the later odd-to-even Pfaffian the independently exposed diagonal adds terms of degree one, and in the even-to-odd two-channel Pfaffian it adds degree zero.
Balanced cross-block singular counts for the true old matrix transfer through the inverse commutator; deleting the kernel direction or \(O(\sqrt M)\) sites leaves the rank margin.
The three-channel coefficient recovery therefore supplies the original v2 matching of \(c\sqrt M\) distinct-site quadratic or cubic monomials before the new draw.
For every endpoint law two independent copies differ by a fixed positive amount with positive probability, uniformly over the finitely many colors.
Disjointness gives a constant-fraction surviving matching except with exponentially small failure in \(\sqrt M\).
Conditional on the endpoint pairs the selectors are independent fair signs; each indicated multilinear coefficient is scaled by the product of half-differences, independently of lower-degree terms and repeated variables.
After border normalization the coefficient floors exceed twice the tested interval radii for large \(N\).
The fixed-degree MNV interval theorem then gives \(M^{-1/4+o(1)}\) conditional failure.
These applications use the stated external sign theorem and its applicability, without auditing its source proof anew.

The full-array exceptional probability is charged once; all remaining prefix and observation costs are bounded by \(O(kL^4/n+h n^{-1/8})+k n^{-1/4+o(1)}\) and negligible terms.
These costs are summable at \(N=2^j\).
The comparison loses \(O(h^3\log N+k\log N)=o(N)\) and retains the old \(3n-2h\) factors above \(C_0n^{-31/32}\).
Counting these values below a fixed clip \(d\) costs \(O(d)\) after normalization by \(3N\).
Padding and fixed clipping transfer the ordinary lower bound to the even full model, while the pathwise positive-log control and fixed clips bound its upper limsup at all sizes.
No cross-size independence is used, and this proof supplies neither an original-law polynomial failure estimate nor a polynomial floor for the last singular value.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Exact theorem](../../claims/Yin_C_F0376_v3.md#statement) | All model, normalization, parity, limit and coupling quantifiers. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Full proof](../../claims/Yin_C_F0376_v3.md#argument) | Whole original-law extension and its necessary fixed inputs. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Common cutoff](../../claims/Yin_C_F0376_v3.md#common) | Every native prefix, rescaling, one original-array tail and dyadic summability. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Channel estimates](../../claims/Yin_C_F0376_v3.md#channel) | Three cuts, core variances, free gap and all balanced splits. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Fresh site estimates](../../claims/Yin_C_F0376_v3.md#fresh) | Raw covariance, sphere net, original diagonal and paired selectors. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Ordinary comparison](../../claims/Yin_C_F0376_v3.md#return) | Predictable gap restoration, real-site Pfaffians and clipping. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Fourth-moment physical theorem](../../claims/Yin_C_F0374_v2.md#statement) | Local physical block bounds for native high-censored prefixes. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Native coupling](../../claims/Yin_C_F0374_v2.md#replacement) | Slow cutoff, independent sparse flags and original replacement. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Physical and channel estimates](../../claims/Yin_C_F0376_v2.md#guards) | Root, creation ranges, normalized site masses and channel net. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Initial gap](../../claims/Yin_C_F0376_v2.md#gap) | All three remainders and true odd or even product restoration. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Terminal transfers](../../claims/Yin_C_F0376_v2.md#cubic) | Pfaffians, commutator, coefficient recovery and matching thresholds. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Clipped comparison](../../claims/Yin_C_F0376_v2.md#ordinary) | Old retained product and full normalized ordinary logarithm. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [No-outlier input](../literature/And13/Yin_U001.md#and13-u001) | Anderson Theorem 2 and its five Wigner hypotheses on printed p. 4. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Matching theorem](../literature/MNV16/Yin_U001.md#matching-rank) | Real fair-sign fixed-degree interval bound at the specified coefficient threshold. |
| [Fourth-moment alternating determinant](#fourth-real-alternating) | [Logarithmic statistics](../../claims/Yin_C_F0186_v4.md#log-statistics) | Original-law fixed clipping and pathwise positive-log tails for all couplings. |

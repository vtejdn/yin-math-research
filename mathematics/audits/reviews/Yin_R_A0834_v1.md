---
author: Yin
---
# Equivariant descent of weights and increasing cuts in C877

## Finding

At 2026-12-20T06:17 UTC a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A0877_v1.md#statement) and [argument](../../claims/Yin_C_A0877_v1.md#argument) registered at [06:13 UTC](../../claims/Yin_C_A0877_v1.md#decision-initial).
I had no part in developing the proof.
I received the fixed claim, the applicable rules and the human scope, then inspected its mathematical inputs without proposer discussion, defenses or prior verdicts on C877.
After forming my findings I compared the relevant checks of C875 in [R832](Yin_R_A0832_v1.md#finding) and of simultaneous averaging in [R829](Yin_R_A0829_v1.md#simultaneous-averaging-and-the-metric).

Both conclusions follow with the stated quantifiers.
In particular, one family of weights works for all the tests, with no action on the ambient algebra and no amenability or countability assumption on the group.
This review makes no completion finding on [A0009](../../tasks/Yin_T_A0009_v1.md#contract).

### The conditional equation and the endpoint in (1)

Trace preservation and faithfulness give normality by comparing a supremum of projections with the image of the supremum.
Thus the fixed algebra \(D=\mathcal M^G\) is a von Neumann subalgebra, and spectral truncation commutes with the action.
The normal inclusion preserves spectral tails and hence the measure topology on the smaller affiliated algebra.

I checked the [conditional construction of C875](../../claims/Yin_C_A0875_v1.md#a-conditional-resolvent) with \(D\subseteq\mathcal B\).
The decreasing positive iterates start at \(I\), remain boundedly invertible at each finite step, and give \(E R_{H_n}(v^2)\ge\gamma I\) by bimodularity and order reversal of inversion.
For \(X_s=\max(v^2,s^2 I)\), the inverse identity bounds the rank of the resolvent change by \(\tau(1_{[0,s)}(v))\).
The difference has norm at most one because both resolvents are positive contractions.
The new resolvent for a weight square \(P\) is \(P^{1/2}(P+X_s)^{-1}P^{1/2}\le P/s^2\).
Testing first with the kernel of \(H\), sending \(n\) to infinity and then \(s\) to zero proves injectivity.
Continuity in measure now applies to the inverses, and the bounded resolvents converge in \(L^2\), giving \(E(I-T)=\gamma I\).
The same comparison at \(P=H\) is valid with the inverses in the affiliated algebra.
On the closed cut of (1), \(H/s^2\le\gamma I/2\), and the change of \(v^2\) costs nothing at \(v=s\).
This verifies both endpoint conventions for every \(s>0\).

### Moving singular subspaces

With \(Y=w^{-1}v^2 w^{-1}\), the inequality \(T=Y(I+Y)^{-1}\le Y\) gives \(L^*L\le I\) by congruence, and \(T\) is injective.
Cancellation in the affiliated algebra gives the asserted compression identity because \(\alpha_g(w)=w\).

In the [two support cuts of C875](../../claims/Yin_C_A0875_v1.md#transferring-a-moment-bound), take \(r=\alpha_g(r_s)\), \(l=\alpha_g(l_s)\) and \(Z=\alpha_g(z)r=lZr\).
The left support follows by polar decomposition at the same strictly positive threshold.
For \(d=l,r\), the polar factor of \(T^{1/2}d\) has initial projection \(d\).
Consequently \(T^{1/2} Z T^{1/2}\) and \((lTl)^{1/2}Z(rTr)^{1/2}\) recover each other by contractions on both sides.
If \(d'\) is the retained projection in \(d\), then
\[
  \tau(d-d')\le 2\tau(d(I-T)d).
\]
The two summands in \(Z-l'Zr'=(l-l')Z+l'Z(r-r')\) cost at most the sum of these losses in rank, also when a support vanishes.
The inverse square roots on the retained corners reduce the comparison threshold from \(4s\) to \(2s\).
The remaining bounded part costs at most \(s\) after compression.
A bounded summand of norm at most a threshold agrees with the full operator on the kernel of its error, which meets the strictly higher singular subspace trivially.
The [rank splitting estimate](../../claims/Yin_C_A0869_v1.md#root-distributions-under-changes-of-coordinates) and contraction by \(L,L^*\) give (3).
At this stage the moving supports need only belong to \(\mathcal M\), and their individual trace losses still depend on \(g\).

### Summation and absorption

The integral of the left side in (3) is \(4^{-q}J_{4R}(z)\).
Normal positive trace pairings integrate the two high projections to the two terms in (4), even for \(0<q<1\).
Polar decomposition gives \(J_R(z^*)=J_R(z)\).
For a finite set of indices, invariance puts the single test \(\alpha_g(a)\) in \(\mathcal F\), so the entire first sum on the right is bounded by \(K\) before averaging.

As in [C873](../../claims/Yin_C_A0873_v1.md#centering-without-an-invariant-mean), the joint orbit has a closed convex hull with a unique least norm vector, by completeness and the parallelogram identity.
Here each simultaneous translate is unitary on the Hilbert direct sum by trace preservation and the inverse action.
The minimizer is fixed, and each component agrees with a bounded ultraweak cluster point by pairing against the dense bounded vectors.
Its pairings with \(D\) identify it with the expectation of the corresponding input.
Thus one sequence of convex combinations works across this finite set, and pairing with \(I-T_j\in L^2(\mathcal B)\) is continuous.
Uniqueness gives the same expectation by restriction from \(\mathcal B\), so each averaged error is \(2\gamma\tau(Z_j)=4\gamma J_R(z_j)\).
Since \(4\gamma=4^{-q}/2\), the finite truncated sum is bounded by \(2\cdot4^q K\) before either limit.
Monotone convergence and the supremum over finite subsets give (1), uniformly in \(a\), including \(K=0\).

### Increasing projections

The trace cost forces \(e_j\uparrow I\) as \(j\to+\infty\), so the positive coefficients summing to one give a contraction with zero kernel and \(v_j e_j=e_j\).
Both factors in a mixed compression lie below \(e_{j+\max(l,m)}\).
The convexity estimate therefore holds for the partial sums with zero added for missing mass.
Measure continuity and [lower semicontinuity](../../claims/Yin_C_A0875_v1.md#truncation-and-weights) pass the bound to the product.
Reindexing the nonnegative sum over all integers contributes \(2^{(2-p)\max(l,m)}\), with total coefficient at most
\[
  2\sum_{l\ge0}c_l 2^{(2-p)l}=\frac{3}{2(1-2^{-p})}.
\]
At \(q=2\) the threshold is \(1/16\), so the cost is \(256\) on complement traces and \(256^2\) on squared compression norms after the moment factor \(32\).
The complement of \(h_j\) is contained in the closed lower cut of (1) at \(s=1\).
The tail meets belong to \(D\), increase and lie below \(h_j\).
Subadditivity on joins and normality give the geometric cost \((1-2^{-p})^{-1}\) on traces without commutation between the \(h_k\).
Both constants are finite throughout \(0<p<2\).

### Sources and limits

I found the source coverage sufficient at these uses.
I checked [AP18, Definition 9.1.1](../../literature/pdf/AP18.pdf#page=145), [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146), printed pp. 139–140, and accept the bimodular trace-preserving expectation and its \(L^2\) characterization for both inclusions into tracial algebras.
The [proof of Lemma 14.3.3](../../literature/pdf/AP18.pdf#page=254) cited through [C867](../../claims/Yin_C_A0867_v1.md#averaging-the-second-moments) supplies the averaging precedent for conjugation.
The argument above checks the extension to general trace-preserving actions.

I accept the [FK86 source check](../literature/FK86/Yin_U001.md#measure-topology-interface) on closed products and convergence in measure.
I checked the [inversion estimate](../../claims/Yin_C_A0869_v1.md#error-of-the-disk-cut) used by [C872](../../claims/Yin_C_A0872_v1.md#tail-control-and-covariance) and [BHL21, Proposition 5.7](../../literature/pdf/BHL21--arxiv-v2.pdf#page=37) for continuous calculus.
The sequence of positive contractions and its limit generate a subalgebra with separable tracial Hilbert space, as required by the [source convention](../../literature/pdf/BHL21--arxiv-v2.pdf#page=24) and [sequential reduction](../literature/BHL21/Yin_U001.md#separability-in-the-applications).
The [corrected tail estimate](../literature/BHL21/Yin_U001.md#continuous-functions-in-measure) still tends to zero.
These established external inputs were checked for applicability without a full audit of their original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C877 statement](../../claims/Yin_C_A0877_v1.md#statement) | Both weight bounds for all positive finite exponents and finite or countable lists, and simultaneous increasing cuts for the full range of \(p\). |
| [Finding](#finding) | [C877 argument](../../claims/Yin_C_A0877_v1.md#argument) | Whole argument including moving supports, common translates, absorption, both limits, weighted smoothing and countable meets. |
| [Finding](#finding) | [C875](../../claims/Yin_C_A0875_v1.md#decision-reviewed-weight-descent) | Conditional equation and contraction, support losses before expectation, rank and moment truncation. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and Remark 9.1.3 on the two tracial inclusions with fixed subalgebra. |
| [Finding](#finding) | [C873](../../claims/Yin_C_A0873_v1.md#centering-without-an-invariant-mean) | Simultaneous convex combinations for a finite tuple and identification by fixed pairings. |

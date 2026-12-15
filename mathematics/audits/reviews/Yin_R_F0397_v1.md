---
author: Yin
---

# Independent review of power tests and local logarithmic potentials

<a id="power-tests"></a>
## Finding

At 2026-12-15T11:20 UTC I checked the whole [F0393 v1 argument](../../claims/Yin_C_F0393_v1.md#proof) independently of its development.
I formed my first findings from the claim and its mathematical inputs before consulting earlier review findings.
I rechecked the clarification restricting the unconditional scalar application to the original centered diagonals.
The argument establishes all three conclusions and the stated sharpness under their respective hypotheses.

### Model and prior results

In the [array model](../../tasks/Yin_T_F0013_v2.md#input-model) all upper triangular entries, including the diagonal, are independent within each size.
Each raw strict-upper entry has mean zero and second absolute moment one.
The additional bound on average raw diagonal second moments makes the diagonal contribution to the expected normalized squared Hilbert–Schmidt norm \(O(N^{-1})\), even with nonzero means.
The fixed-law endpoint uses one common law per entry type and color across sizes.
Every pathwise implication starts with a weak convergence event for the fixed polynomial and the chosen coupling.

I checked the [fixed scalar theorem](../../claims/Yin_C_F0186_v47.md#statement) and its [planar conclusion](../../claims/Yin_C_F0186_v47.md#area), reusing the [completion](Yin_R_F0190_v46.md#all-supports-completion) and [subsequent inspection](Yin_R_F0190_v47.md#postcompletion-whole-chain) at their original scope.
This supplies the simultaneous weak test event with centered fixed diagonal laws, including zero diagonals in the examples.
Uniqueness of the local \(L^1\) limit also identifies the limiting potential with the free logarithm there.
I did not repeat that theorem's internal proof review.
The [earlier small-power bound](../../claims/Yin_C_F0186_v4.md#small-power-tightness) is a comparison only.

### Tail estimates

Since \(B\ge m\), the blocks starting at \(1+B(i-1)\) cover all \(mN\) indices with \(i\le N\).
Each replaced letter changes the evaluation by a matrix of rank at most \(m(i-1)\).
The normalized output tail at \(M>C_P\) is thus at most \(BC_P^r/m\) times the sum of input tails at \((M/C_P)^{1/k}\) with exponent \(a=kr\).
Triangularization and singular value decomposition on the exterior power give the stated product comparison, including the empty product.
For \(x>2M\), scaling the logarithmic integral gives the lower bound \(x^r\int_{1/2}^1 t^{r-1}\log(1/t)\,dt\), while the full integral is \(x^r/r^2\).
This proves the eigenvalue tail transfer for every \(r>0\), including in mean.

Centering the discarded off-diagonal entries only decreases their second moments, so the normalized mean square remainder is bounded by \(\Lambda_N^{\rm off}(1)+O(N^{-1})\).
The fourth-moment walk count uses at most three vertices and only absolute second moments on doubled edges.
On a quadrupled edge the bound follows from the normalized entry bound \(2\).
Pairing singular values thus costs a fixed factor times the fourth-moment bound divided by \(M^2\) plus the negligible mean square.

For the pathwise argument the diagonal of \(HH^*\) averages its eigenvalues with squared unitary weights.
Concavity of the power \(a/2\) followed by scalar subadditivity gives the required upper bound by \(S_N\).
For the two Bernstein estimates the centered summands are independent within size, with total variance \(O(N^{-1})\) and bounds \(O(N^{-\gamma})\) for \(\gamma=1\) and \(\gamma=a\delta\), respectively.
Indeed for a centered summand \(Z\) and \(|tZ|\le1\), \(\mathbb E e^{tZ}\le\exp(2t^2\mathbb E Z^2)\).
Taking \(t=\pm c_\varepsilon N^\gamma\) with sufficiently small \(c_\varepsilon>0\) gives summable fixed-tolerance bounds.
The discard exponent is strictly below \(-1\) for the stated \(\delta\).
At \(a=1\), summing the discard counts at raw modulus \(x\) costs \(O(x^2)\), and the centered fourth-moment single-index term costs \(O(x^4/(1+x^2))\) after summation.
The paired term is summable separately.
This uses only the fixed second moments and no independence between sizes.
Continuous cutoffs give mean absolute convergence by bounded convergence and vanishing mean tails.
The endpoint or a countable cofinal sequence of exponents suffices for the common pathwise event, since smaller powers are dominated outside the unit disk.

### Potentials and sharpness

Local finite-power integrability of the logarithm controls translations even at atoms.
The bound at infinity makes the centered kernel continuous on the one-point compactification with value zero there.
Uniform finite-dimensional approximation therefore gives norm convergence under weak convergence alone for this centered part.
The remaining constant has \(L^1(D_R)\) norm equal to its modulus times \(\pi R^2\), proving the claimed equivalence.
It suffices to consider integer radii and exponents by restriction and Hölder's inequality.
Jensen's inequality and the uniform bound on the expected \(2/k\) moment control every positive integer moment of the logarithmic shift.
Choosing an integer moment strictly above each requested power gives uniform integrability of the corresponding norm power.

For \(x^k\) a single raw entry of size \(CN^{1/2+1/a}\) forces the test statistic to be at least \(C^a>2^a\).
The interval \(2<\alpha<3/(1/2+1/a)\) is nonempty exactly when \(a>1\), and the independent-size exceedance probabilities then have divergent sum.
For \(a>2\) the separate choice \(\alpha<a\) gives infinite mean from one entry.
In the array example \(p_N C^2 N^3=C^2/\log N\) tends to zero, ensuring positive background variance and (L-off).
Single-spike occurrences have divergent probability sum while the probabilities of two or more are summable.
The [Hermitian rank bound](../../claims/Yin_C_F0186_v4.md#rank-stability) applies before taking the power, so the semicircle limit for the signs survives scaling by \(b_N\) and the eventual rank-two perturbation.
Continuous pushforward proves weak convergence on the same event.

The source checks concern the project inputs above and the elementary estimates used here, including the bounded-sum argument also used in [BCH24, Lemma 3.1](../literature/BCH24/Yin_U001.md#section-by-section-verification).
No circular-law conclusion is invoked.
This finding covers [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) for the stated polynomial regimes only.
It leaves general array and matrix weak convergence, rational evaluations and prescribed-point limits outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Power tests](#power-tests) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Power tests](#power-tests) | [Statement](../../claims/Yin_C_F0393_v1.md#statement) | All three conclusions, hypotheses, common events, fixed scalar corollary and uniform sharpness. |
| [Power tests](#power-tests) | [Argument](../../claims/Yin_C_F0393_v1.md#proof) | Whole proof through the counterexamples, including the rank and exterior-power comparisons. |
| [Power tests](#power-tests) | [Mean tails](../../claims/Yin_C_F0393_v1.md#mean) | Centering, fourth moments and the second-power endpoint. |
| [Power tests](#power-tests) | [Pathwise tails](../../claims/Yin_C_F0393_v1.md#paths) | Arbitrary coupling, strict array range, fixed-law endpoint and cutoffs. |
| [Power tests](#power-tests) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Local norm equivalence, simultaneous exponents and all finite positive moments. |
| [Power tests](#power-tests) | [Sharpness](../../claims/Yin_C_F0393_v1.md#sharp) | Both heavy-tail choices and the array endpoint with preserved weak convergence. |
| [Power tests](#power-tests) | [Fixed scalar input](../../claims/Yin_C_F0186_v47.md#statement) | Applicability to the original centered fixed laws and the examples. |

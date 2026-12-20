---
author: Yin
---

# Two-sided powers and the weighted shift on the circle

## Finding

At 2026-12-20T06:36 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A0882_v1.md#statement) and [argument](../../claims/Yin_C_A0882_v1.md#argument) of C882 v1 as [registered at 2026-12-20T06:32 UTC](../../claims/Yin_C_A0882_v1.md#decision-initial).
I had no role in proof development and received the fixed claim, its necessary inputs, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#orientation-and-flexible-milestones) without proposer discussion, defenses or prior findings on this claim.
I find the argument complete for this spectral integration test.
This review makes no completion judgment on A0009.

### Powers and real parameters

Write \(A_m(s)\) for the normalized sum in (1).
The [rank cuts](../../claims/Yin_C_A0868_v1.md#common-cutoffs-and-weights) at \(s\) leave a product of norm at most \(s^2\) and an error of rank at most the sum of the two discarded tails.
For each fixed \(l\ge0\), either sign gives \(N_{a^{\pm l}}(s^2)\le m A_m(s)/(m-l)\) for every \(m>l\).
Since \(0\le A_m\le2\), the lower limit is independent of \(l\), so the supremum over all powers may be taken afterwards.
Conversely \(A_m\) is at most twice the uniform tail.

The interval or box averages count multiplicities even for a noninjective homomorphism.
Each generator shifts a box by a vanishing relative boundary, and compactness of the space of means gives a right invariant mean for all translations by finite intersection.
This includes finite cyclic and uncountable abelian groups.
In [C873](../../claims/Yin_C_A0873_v1.md#means-and-orbits), both \(g^*g\) and its inverse are bounded in measure as families by the product estimates and closure of the group under inversion.
Right translation acts by congruence, so [C872](../../claims/Yin_C_A0872_v1.md#center-of-a-family-of-positive-affiliated-units) gives an invariant metric whose square root unitarizes the group.
Fixed conjugation of the unitary group gives the converse bound.

For bounded units, [C874 v2](../../claims/Yin_C_A0874_v2.md#the-equality-test) with congruence by \(a^*\) sends \(V=|a^k|^2\) to \(|a^{k+1}|^2\) and adds \(2\tau\log|a|=0\) to the traced logarithm.
Thus the negative logarithmic part has integral bounded by \(\log C\), including \(C=1\).
The inverse tail corresponds to singular values strictly below \(1/s\), giving the claimed estimate for \(s>1\).

Splitting off the fractional part of any real time leaves an integer power and a factor bounded by \(e^{\|T\|}\).
For the resulting common unitarizer write \(B=STS^{-1}\) and \(V(t)=S e^{itT}S^{-1}\).
The [measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) transports the original difference quotient through the fixed factors.
Differentiating \(V(t)^*=V(-t)\) gives \(-iB^*=-iB\).
The [normal image bound](../../claims/Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) applies since \(T\) is bounded and \(B\) is now self-adjoint.
Its [corner comparison](../../claims/Yin_C_A0869_v1.md#intertwiners-and-corners) uses bounded spectral truncations and equal support traces of the affiliated bijection.
Conversely the conjugated exponential series converges in measure to the exponential of the bounded self-adjoint image.
In each commuting case a fixed finite number of factors suffices for the combined group, so the same product estimate and invariant mean give one similarity.

### Full sequence and spectral laws

For \(j\ge8\), \(2^j/j^2\ge4\), so rounding down preserves the stated lower bound for \(b_j\) and \(\|h_j\|_\infty\le2j^{-2}\).
Over a period each signed part has total magnitude \(2^j(1-b_j)j^{-4}\), bounding any remainder after cancellation of complete periods.
The summable uniform tail then gives \(\|H_n\|_\infty=o(n)\).
Throughout \(2^k\le n<2^{k+1}\) one has \(n2^{-J}\le4/\sqrt{k}\) and \(2^J\le n\sqrt{k}\).
The interval of residues grows by at most \(n-1\) under the indicated shifts even with wraparound, so the union bound requires no independence.
Off this exceptional set the tail is at most \(-n/(3(J+1)^3)\) by integral comparison.
The earlier contribution is \(O(2^{J/2}+2^J/J^4)=o(n/k^3)\).
This verifies (3) for every fixed \(0<c<1/3\) along the whole sequence.

The product \((U^m f)(U^r g)=U^{m+r}(f\circ R^r)g\) checks the trace on opposite degrees by invariance of \(R\).
The two actions are bounded on the orthogonal sum of degree spaces, and right cyclicity gives separation as in [C844](../../claims/Yin_C_A0844_v1.md#which-germs-occur).
The same product gives \(|W^n|=e^{H_n}\) and \(|W^{-n}|=U^n e^{-H_n}U^{-n}\).
These formulas verify the zero logarithmic means, both opposite tail limits and norm convergence of both roots.
Convergence in measure controls all sufficiently late positive powers, and each finite initial segment is bounded.

The two spectral radii are one by the root limits, so reciprocity confines both nonempty spectra to the circle.
The degree action sends \(W\) to \(\zeta W\) and \(W^{-1}\) to \(\bar\zeta W^{-1}\), giving the entire circle in each case.
Trace preservation leaves the Brown logarithmic potentials unchanged under the automorphisms, while multiplication by a phase rotates the argument.
Thus both laws are rotation invariant and the support inclusion below makes each the uniform probability.

By (3) the negative part of \(H_n\) has diverging integral, equal to that of its positive part.
The bounded difference from \(2x^+\) for fixed \(u>0\) and the uniform sublinear estimate give both logarithmic limits.
On the circle \(|z^{n+1}-z^n|=|z-1|\), so the scalar sequence even fails to be Cauchy in measure.
The scaled inverse test tends uniformly to zero there while its singular values exceed every fixed threshold on mass tending to one, by the remaining factor \(e^{cn/(2k^3)}\) in the reciprocal law.

### Source scope

I checked [CDSZ20 U001](../literature/CDSZ20/Yin_U001.md#cdsz20-u001) against the third arXiv version, [p. 34](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=34) and [Proposition 8.6, (43), pp. 37–38](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=37).
For either bounded singleton with this faithful normal tracial state the asserted left Harte spectrum lies in the ordinary spectrum, since an inverse supplies a left inverse.
I accept this input at that scope.
[Bartholdi, Proposition 6.9, p. 44](../../literature/pdf/Bar17.pdf#page=44) identifies the abelian amenability fact proved directly here.
I found no missing source input at the stated uses.
The review checks the cited interfaces and uses the established finite-trace foundations without a new full audit of their original proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0882_v1.md#statement) | All two-sided tests, finite commuting families, the full sequence example, spectral and logarithmic assertions and both polynomial tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0882_v1.md#argument) | Whole proof including the lower limit, derivative, invariant means, all period estimates, crossed product, Brown support and each cited input at its use. |

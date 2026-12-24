---
author: Yin
---
# Full logarithms under affiliated similarity and the mass of an intertwiner

## Finding

At 2026-12-23T23:48 UTC I independently checked the entire statement and argument of [C1504 v1](../../claims/Yin_C_A1504_v1.md#statement) as submitted at the [initial decision](../../claims/Yin_C_A1504_v1.md#decision-initial) of 2026-12-23T23:46 UTC.
I worked in an isolated agent context outside proof development, reading the submission and then its cited mathematical inputs without proposer discussion, defenses or prior findings on this submission.
The proof establishes both conclusions, including divergent negative logarithms and arbitrary rectangular affiliated intertwiners.

Products and sums are those of the affiliated algebra, with closure understood.
Ranks cannot increase under multiplication on either side by inclusion of range supports or kernels and equality of the two support traces.
Consequently one may first fix bounded truncations of the limits in a product and then send the norm errors to zero, with the sum of discarded ranks arbitrarily small.
The two spectral displacement inequalities give convergence of the distribution functions at continuity points.
For a decreasing integrable upper bound \(h(u)\) on \(F_{Z_j}(e^u)\) for \(u\ge0\), the integral of the positive logarithm above level \(a>0\) is at most
\[
                  a h(a)+\int_a^\infty h(u)\,du .
\]
The first term is at most \(2\int_{a/2}^a h(u)\,du\), and each proposed rescaled tail is integrable by translation in \(u\).
Thus clipping below gives (2) even for a limit law charging zero or having infinite negative log integral without an atom there.

The polar unitary of the affiliated unit reduces the problem to positive injective \(S\).
For (3), taking the Gram of \(SX=YS\) and sandwiching the expansion of \(X^*P^2X\) by \(P^{-1}\) gives the claimed equality in the affiliated algebra.
On the intersection projection \(e\) of the two stated kernels, the column restricted on the right by \(e\) has bounded entries of norm at most \(t\), and \(\tau(1-e)\le F_Y(t)+F_X(t)\).
Compressing (3) by \(e\) gives \((Ze)^*(Ze)\le 2t^2e\).
Since a closed operator composed on the right with a bounded projection is closed on its natural domain, the bounded product \(Ze\) puts the entire range of \(e\) in the domain of \(Z\).
This justifies the singular projection test without a common domain assumption on the original products.

The second intertwining identity is \(P^{-1}X^*=Z^*P^{-1}\).
At threshold \(\sqrt{2}\,t\) the second estimate gives \(F_{W_\varepsilon}(2t)\le F_Z(\sqrt{2}\,t)+F_X(\sqrt{2}\,t)\), yielding the stated uniform bound.
The functions \(((s^2+\varepsilon)^{-1}+\varepsilon)^{\pm1/2}\) are bounded for each fixed \(\varepsilon>0\) and converge to \(s^{\mp1}\) on \(s>0\), a set of full spectral mass.
Hence \(W_\varepsilon\) converges in measure to \(Y\).
Only \(Q,Q^{-1}\) need finite two-sided logarithms for cancellation, so multiplicativity gives \(\ell(W_\varepsilon)=\ell(X)\) even at zero determinant.
The reverse argument and all scalar shifts have the same hypotheses.

For the rectangular map, multiplication by the affiliated inverse between supports gives \(pX(1-p)=0\) and \((1-q)Yq=0\).
Thus the source uses the complementary block of an invariant projection and the target uses the invariant block itself.
Both compressions belong to their logarithmic rings by multiplication by projections.
Transport by the polar partial isometry leaves \(|D|\) as an affiliated unit on \(p\).
The normalized probabilities therefore agree, and the two decompositions assign the common measure mass \(\tau_\Sigma(p)=\tau_\Sigma(q)\) for the summed trace \(\tau_\Sigma\).
Full supports require only the corresponding single block, while zero mass forces zero supports by faithfulness.
Mutually singular measures cannot dominate any common nonzero measure.

I checked the cited units against the [HS07 author edition](../literature/HS07/readme.md#yin-author-edition), Definition 2.1 on p. 3, Propositions 2.5–2.6 on p. 7, Theorem 2.7 on pp. 7–8 and Proposition 2.24 on pp. 22–23.
The full logarithm convention, scalar shifts, potential uniqueness and normalized corner weights agree.
I accept these external results at statement and applicability depth and checked the triangular factorization and its use for shifts.
This finding covers C1504 only, without a fresh audit of the full external proofs or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1504_v1.md#statement) | All shifts, arbitrary affiliated units, rectangular supports, domination and mass. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1504_v1.md#argument) | Entire proof including measure convergence, both regularizations, extended logarithms and corner transport. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, determinant including kernels and multiplicativity for the bounded similarities. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness from all shifted potentials and additivity over invariant corners with their trace weights. |

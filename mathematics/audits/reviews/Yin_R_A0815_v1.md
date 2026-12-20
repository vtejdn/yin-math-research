---
author: Yin
---

# Optimal similarities for affiliated idempotent measures

## Finding

At 2026-12-20T04:15 UTC a separate agent for Yin independently checked the full statement and argument of [C859 v1 as submitted at 2026-12-20T04:12 UTC](../../claims/Yin_C_A0859_v1.md#decision-initial).
The agent took no part in development and received the claim, its mathematical inputs, the applicable rules and the [A0009 milestone](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope.
This was an initial review without proposer discussion, defenses or prior findings on C859.

The argument proves the equivalence, the optimum and all minimizers, the two estimates and the calculus through (4).
Uniqueness of the positive metric refers to the optimum with both traces equal to \(v(E)\).
The theorem starts with \(E\) and leaves open when a Cauchy transform determines such a measure with a prescribed first moment.

### The finite calculation and the limit

Countable additivity on the repeated empty set forces \(E(\varnothing)=0\) by taking differences of consecutive partial sums.
Thus each partition gives disjoint idempotents summing to \(I\).
At finite variation, adding the complement to any finite disjoint subfamily bounds every partial sum of norms by \(v(E)\).
Absolute convergence in \(L^1\) and uniqueness of the measure limit then give norm additivity.

The polar identities \(e_jV_j^*=|e_j^*|\) and \(|e_i|V_i^*=e_i^*\) give the stated order of the factors in \(G_\pi H_\pi\), including zero cells.
The diagonal terms sum to \(I\), and taking adjoints gives the reverse product.
The intertwining identity makes the conjugates self-adjoint in the affiliated algebra, where the equation \(p^2=p\) restricts the spectral support to \(\{0,1\}\).
Their disjointness therefore gives orthogonal projections.

For any admissible finite similarity the squared \(L^2\) norms of the \(A_i\) sum to \(\tau((G')^{-1})\) and those of the \(B_i\) to \(\tau(G')\).
This gives (5) even before integrability of the \(e_i\) is known.
Both cross terms in the squared distance have trace \(\tau(|e_i|)\), and \(\|A_i^*V_i\|_2\le\|A_i\|_2\).
Factoring \(G'-G_\pi\) as \(\sum_i B_i^*(B_i-A_i^*V_i)\) thus gives exactly (6).

For a refinement \(\rho\) the fine similarity orthogonalizes every coarse sum.
The squared bound becomes \(2v_\rho(v_\rho-v_\pi)\le 2v(v-v_\pi)\), also for the adjoint family.
The triangle inequality through a single near-maximizing partition controls any two of its refinements.
This proves both net limits without countable generation.
The positive \(L^1\) limits retain the traces, and joint continuity in measure retains both inverse identities.
For each set the partitions splitting it from its complement contain a tail of the same net.
Consequently one metric works for every set.
Normality gives convergence to the join in \(L^2\) for disjoint projections, identifying it with the conjugated sum in measure.

Balancing an optimizer by a scalar makes the two traces equal to \(v\), so (6) forces its squared modulus to equal \(G\).
Invertibility makes its polar isometry unitary.
Conversely all listed rescalings and left unitary factors preserve the product and orthogonality.
The one-cell partition gives \(v\ge1\), and the squared distance \(2v-2\) forces \(G=I\) at equality.
As a boundary check, take a two-point resolution in \(L^\infty(0,1)\overline\otimes M_2(\mathbb C)\) with Lebesgue measure and normalized matrix trace, allowing affiliated values.
The two idempotents \(e(t)=\left(\begin{smallmatrix}1&t^{-1/2}\\0&0\end{smallmatrix}\right)\) and \(I-e(t)\) each have nonzero singular value \(\sqrt{1+t^{-1}}\).
Their total variation is finite despite unbounded operator norms.

### Calculus and ranks

Uniform approximation gives (3) by the stated two-factor estimate.
Cyclicity applies to \(S^{-1}P(f)\) and \(S\) in \(L^2\).
Faithfulness gives \(P(B)=0\) for every null set \(B\).
For finitely many functions a common truncation leaves a projection of arbitrarily small trace on which the values may differ.
This proves independence of truncation and permits passage through sums and products in measure with the same similarity.

For bounded \(F\), polynomial approximation of \(x/(x+\delta)\) on a common bounded spectral interval transfers the summed trace through the orthogonal calculus.
Normality and bounded convergence as \(\delta\downarrow0\) give the trace of the initial support and the integral of the pointwise rank.
For \(n\) columns, the difference from a common truncation on an exceptional set \(B\) has initial support dominated by the \(n\)-fold diagonal of \(P(B)\), so rank subadditivity bounds the error by \(n\mu(B)\).
The pointwise rank discrepancy is at most \(n\mathbf{1}_B\), giving the same bound after integration.
The right factor in the similarity acts bijectively on the input columns.
On the output, the inverse similarity maps the image module bijectively to the new one, preserving dimension by polar decomposition on that summand.
This verifies (4) at every finite rectangular size.

### Sources and limits of inspection

The stated inputs are sufficient.
I checked [FK86, §§1.2 and 1.4–1.5, pp. 271–272](../../literature/pdf/FK86.pdf#page=4) against the [measure topology record](../literature/FK86/Yin_U001.md#measure-topology-interface).
All affiliated operators are measurable here.
Spectral cutoffs give the required large projections, and conversely \(\|Tp\|<a\) implies \(p\wedge 1_{(a,\infty)}(|T|)=0\), bounding the tail trace by \(\tau(I-p)\).
Thus the complete topological algebra applies with the stated convention.
[AP18, Lemma 7.4.3, Remark 7.4.4 and Theorem 7.4.5](../../literature/pdf/AP18.pdf#page=119) supply the product, cyclic pairing, positive cone and Banach space assertions in the tracial standard representation.
I accept these established inputs at statement and applicability level.

I checked the [C837 column argument](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and its [image calculation](../../claims/Yin_C_A0837_v1.md#dimension-and-a-quantitative-two-scale-limit), including the [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) covered by [R791](Yin_R_A0791_v1.md#finding).
The identities \(XX^\dagger\) and \(X^\dagger X\) for the final and initial projections identify the whole image on affiliated columns, even for nonclosed Hilbert space range.
No logarithmic hypothesis enters.
[Schultz, Definition 3.1 and Theorem 3.2](../../literature/pdf/Sch06--arxiv-v1.pdf#page=9) give the affiliated convention and the factor example.
[DKU21, Definition 3.1 and Proposition 3.2](../../literature/pdf/DKU21--arxiv-v2.pdf#page=7) use \(L^2\) additivity and uniform operator bounds and give bounded similarity.
Both comparisons are accurate.
This review covers the cited statements and their uses without a fresh audit of the external proofs or a completion judgment for A0009.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0859_v1.md#statement) | All hypotheses and conclusions, including arbitrary measurable spaces, unbounded idempotents, optimality, uniqueness, measurable calculus and summed ranks. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0859_v1.md#argument) | Whole proof through (1)–(6), both refinement limits, simultaneous conjugation, truncations, source comparisons and dependency interfaces. |

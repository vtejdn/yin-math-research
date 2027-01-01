---
author: Yin
---

# Orbit averages, the abelian part and moving lamps in C2897 v1

## Finding

At 2027-01-01T09:05 UTC I independently reviewed the entire [statement](../../claims/Yin_C_A2897_v1.md#statement) and [argument](../../claims/Yin_C_A2897_v1.md#argument) for Yin.
I worked in an isolated agent context and took no part in developing the proof.
I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the permitted mathematical inputs identified below, without the assessment, earlier review findings or development discussion.
I checked the cited upstream results for applicability, taking them as given.

The proof supports the stated estimates, the moving lamp application and the exclusion of (7).
I read \(W\) as a subset of the formal words, counting distinct words with equal images separately, and (4) with the same \(T\ge\log(4Cm)\) as (3).
The effective uniform conclusion uses an energy constant bounding \(2^{\sigma n}e_{W_n}(H)\) over all \(n\), or equivalently a bound with an effective uniform starting index and control of the finite initial range.
An unspecified onset of an asymptotic estimate alone would only justify the individual conclusion.
The order hypotheses remain essential to the scope reviewed here, which leaves both unrestricted torsion-free questions of the contract undecided.

### Average and spectral test

For the cyclic stabilizer \(J\), the coset lifts have disjoint supports and unit norms.
For each fixed translation by a power of the generator of \(J\), the squared intertwining error is the relative size of a symmetric difference tending to zero.
This suffices for each finite sum before taking the norm bound.
The [accepted Haagerup inequality](../literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) applies at reduced length \(n\) with counting norm \(\sqrt N\).
This proves (1) directly for \(n\le l\).
For \(n>l\), pairs sharing a prefix of length \(n-l\) contribute at most \(N(l+1)^2\|f\|_2^2\) to the unnormalized squared norm.
For the other pairs the reduced word \(u^{-1}v\) sends \(y\) to \(x\), hence lies in a left coset of the stabilizer of \(y\).
Its two length-\(j\) halves determine the pair, and the exponents in that coset have diameter at most \(4j\).
The \(2^{n-j}\) prefixes give the factor \(2^{-j}\) after division by \(N\).
The remaining coefficient loss is bounded by \(M(4l+9)2^{-l}\), uniformly bounded for the chosen \(l\).
Entrywise absolute values dominate each subsum, and summing squares uses the stated matrix trace.

The [word inequality in C2773](../../claims/Yin_C_A2773_v1.md#making-the-fourth-moment-large) gives (8) since \(P^{1/N}\) is at most \(e^{-T}\) on \(Q\).
For the full set, \((\delta/2)\mathrm t Q\le\sqrt{\mathrm t Q}\|{\cal A}_{W_n}(P-P_e)\|_2\) forces the kernel trace to vanish, also for empty \(S\).
Compression preserves strict positivity of the quadratic form, and right cosets give copies of that compression for \(Y\) on \(G\).
No invariance of \(H\) enters.

The scalar fourth moment counts the ordered equal differences with weight \(N^{-4}\), giving \(e_W(x)/N\).
The matrix factor contributes at most \(k\), and two tracial Cauchy–Schwarz inequalities give the factor \((\mathrm t Q)^{3/4}\) before division in (9).
If the right side exceeds \(1/(4m)\), raising to the fourth power gives the energy term with coefficient \(4^4 k|S|^4\).
Otherwise (8) supplies the other \(1/(4m)\), so the polynomial lower bound gives at least \(\theta\,\mathrm t Q/2\).
Removing the identity coefficient costs at most \(\theta\,\mathrm t Q/4\) by Parseval.
Squaring the resulting estimate from (1) gives the coefficient \(16C_0^2\).
This also covers \(S\subset H\), and the claim is immediate for \(\mathrm tQ=0\).

### Uniformity and determinants

The [restriction in C2896](../../claims/Yin_C_A2896_v1.md#full-restriction) multiplies the summed trace by \(j\) through identical diagonals at the coset representatives.
Successive left multiplications from the identity coset record at most \(j(|S|+1)\) possible transition labels, whose multiplicities and final coset suffice because the labels commute.
The restricted entries use only a finitely generated torsion-free abelian subgroup, with unchanged regular law by right cosets.
Thus [C1746 (2)](../../claims/Yin_C_A1746_v1.md#statement) applies with no free letters, and injectivity removes the zero atom.
Integrating \(e^{-2my}\) by parts gives exactly the endpoint term \(k e^{-2m}\) and the integral bound for \(u_m\).
In general, polynomial growth of \(M_m\) together with the power bound on small singular mass gives the same conclusion by (3).

With the specified \(m\), the gain in the exponent is \(\eta=\min(\beta\sigma/8,\sigma/2)>0\).
On each successive interval the bound for \(t^{1+\eta/2}p(t)\) is at most a constant times \((1+n)^{3+\eta/2}2^{-\eta n/2}\).
The integral tail is bounded by a constant times the sum of \((1+n)^3 2^{-\eta n}\).
For integral inputs the coefficient sum bounds the number of products by \(c^2\), and the restricted shapes and rational coefficient choices range over an effectively bounded finite list.
The algebraic-input constants in C1746 therefore suffice uniformly.
Polar decomposition for square matrices in the finite algebra identifies the two support traces, giving injectivity of \(A\) and the [summed logarithm formula of C2773](../../claims/Yin_C_A2773_v1.md#determinants) with \(k\log c\).

### Lamp counts and source checks

The matrices preserve the half-integral coset and intertwine translations.
Projection to \(\mathbb Z^2\) followed by the coordinate projections on its kernel rules out torsion.
The [two domains in C2856](../../claims/Yin_C_A2856_v1.md#size-of-the-exceptional-summand) prove freeness for exactly this pair.
I checked the attribution in [Morris, PDF p. 92](../../literature/pdf/Mor15.pdf#page=92), printed p. 76, exercises 4 and 5 on ping-pong and the Sanov subgroup.
The integral shear description gives cyclic point stabilizers, so the [coset and axis arguments in C2773](../../claims/Yin_C_A2773_v1.md#cyclic-stabilizers) give the two-word bound and cyclicity also for the finite-support stabilizer via its normal pointwise kernel.
The invariant translation subgroup has a singleton commensurability orbit under both the full action and its subgroup \(\Lambda\), confirming the comparisons with [C2774](../../claims/Yin_C_A2774_v1.md#hypotheses-on-the-action) and [C2776](../../claims/Yin_C_A2776_v1.md#a-necessary-finite-orbit).

For zero translation any isolated support would contribute a lone nonidentity lamp.
Each spanning forest therefore needs at most two free root words, with at most \(2|V|^2\) choices per edge.
For nonzero translation an intersecting first pair costs at most \(2|V|^2 N\) choices and leaves at most \(2N\) choices by (10).
For a disjoint pair, the lamp product at \(s\) on the other side is \(f_3(s+c_3)^{-1}f_4(s+c_3)\).
One factor must be nonidentity, so either \(s\) or \(s-(c_4-c_3)\) is the corresponding image of \(v-c\ne0\).
This leaves at most \(4|V|\) choices of an indexed word and two for its partner.
The resulting \(O_{|V|}(N^2)\) count yields \(\sigma=1\) even for noncommuting lamps.

Finally the [Gram calculation in C2771](../../claims/Yin_C_A2771_v1.md#the-gram-equation) uses \(\alpha=a^{-1},\ \beta=b^{-1}\) and the stated normalization of \(AA^*\).
Injectivity of the square makes \(AA^*\) injective, so its identity compression is positive definite.
The bound \(\liminf_{t\to\infty}t p(t)\ge k\log|\lambda|>0\) contradicts (5).
I found no missing source support for these uses.
The original proof of Haagerup's lemma and the proofs behind the supplied upstream results were outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2897 v1 statement](../../claims/Yin_C_A2897_v1.md#statement) | All hypotheses and conclusions, including uniformity, the moving lamps and (7). |
| [Finding](#finding) | [C2897 v1 argument](../../claims/Yin_C_A2897_v1.md#argument) | Entire proof and the applicability of the cited inputs at the scopes above. |

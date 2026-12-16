---
author: Yin
---

# Independent review of invariant subspaces and the minimax identity

## Finding

At 2026-12-16T01:40 UTC I completed the independent mathematical review for Yin of the [initial C729 v1](../../claims/Yin_C_A0729_v1.md#decision-initial) at Git blob `a06b21e7598040631e3df5303afcc0ec1c371ea6`.
I worked in a separate agent context with no role in proof development or repair.
I received the fixed proposal, scope, contract versions and applicable instructions without drafts, development discussions, defenses or prior verdicts.
I formed and reported my initial findings from the proposal, contracts, necessary arguments and original sources before consulting earlier independent findings on those inputs.

**The proof establishes (1)–(3) with the stated quantifiers.**
The projection assertion uses a faithful normal finite trace, summed over matrix diagonals.
The conclusion over \(E_K(G)\cap Z\) is unconditional, while the passage to \(E_K(L)\) and the stated fraction field specialization use \(D(G)\) on this one group.
The determinant convention omits zero singular values.

### The lattice and the estimate for near minimizers

The valuation gives \(\rho(x,y)=d(x\vee y)-d(x\wedge y)\), so strict increase gives separation and the interval bound.
The join of \(x\wedge y\) and \(y\wedge z\) lies below \(y\), and their meet lies below \(x\wedge z\), proving the triangle inequality.
Also \(\lvert d(x)-d(y)\rvert\le\rho(x,y)\).
For a sequence with summable successive distances, adjoining the next element to a tail join increases its dimension by at most that successive distance.
Intersecting the tail meet with the next element costs at most the same distance since the current meet lies below the preceding element.
The gap between the full tail join and meet is thus at most twice the remaining sum.
Monotone continuity and strict increase give one limit between these endpoints, and the interval bound yields convergence.
A Cauchy sequence admits such a subsequence and hence converges.

Arbitrary joins and meets of fixed elements remain fixed because each automorphism preserves the order in both directions.
Zero gives a finite upper bound for the infimum on both lattices.
After subtracting the infimum the cost is nonnegative, so the loss at a finite join is at most the sum of the losses.
For losses below \(2^{-i}\) the full tail join has loss at most \(2^{1-i}\) by rank convergence of the increasing finite joins and lower semicontinuity.
Their decreasing tail limit minimizes, and the net of finite joins of minimizers gives the largest one.
The argument permits infinite costs elsewhere, since finite positive averages are lower semicontinuous by the lower bound and the minimizing trials have finite costs.
An order automorphism preserving \(d\) is an isometry, and adding the continuous valuation \(t d\) preserves submodularity and lowers any given lower bound by at most \(n|t|\).

At \(s<t\) replacing finite-cost trials \(v,w\) by their join at \(s\) and meet at \(t\) changes the sum by at most
\[
 -(t-s)\bigl(d(w)-d(v\wedge w)\bigr).
\]
Optimality gives nesting, and total loss at most \(r\) bounds the parenthesis by \(r/(t-s)\).
For \(z=x_\mu(t-h)\ge x=x_\mu(t)\ge w=x_\mu(t+h)\), the two comparisons with \(y\) therefore bound \(d(y)-d(y\wedge z)\) and \(d(w)-d(y\wedge w)\) each by \(r/h\).
Moving the first meet to \(y\wedge x\) costs at most \(d(z)-d(x)\) by adjoining \(y\wedge z\) to \(x\).
The second deficit increases by at most \(d(x)-d(w)\) since \(y\wedge x\ge y\wedge w\).
This proves (4), also at ties.

### A single limit for arbitrary groups

The minimum functions are finite and \(n\)-Lipschitz by testing the same trial at two parameters.
For two measures the minimizer at their midpoint has finite cost for both and its two losses sum to the nonnegative difference \(r(t)\) in the proposal.
Every distance integrated in the comparison is measurable by monotonicity of the dimensions of the two chains and their pointwise meet.
For a decreasing dimension function the translated integrals cancel on the overlap, leaving an upper bound \(2nh\) on their difference.
All chains are defined even outside the integration interval.
The triangle inequality and (4) thus give the bound \(4h^{-1}\int r(t)\,dt+4nh\), with the integral tending to zero by the defining supremum.
Taking the upper limit for fixed \(h\) and then letting \(h\) decrease to zero proves (5).
Right translation of the law by \(u^{-1}\) replaces the objective at \(x\) by the old one at \(u^{-1}x\).
It takes the largest minimizer to \(u a_i(t)\) and leaves the integral deficit unchanged, proving the uniformity in (6).

Summability along one subsequence gives almost everywhere summability of pointwise successive distances, so completeness gives the common set \(T\).
The identity \(\rho(x,y)=d(y)-d(x)\) characterizes \(x\le y\), so the limit family is still decreasing.
For each fixed \(u\), the displacement on \(T\) is the pointwise limit of measurable displacements bounded by \(n\) and has integral zero by (6).
The left and right limits of the decreasing dimension on the dense set \(T\) differ at most countably often since the corresponding open gaps are disjoint.
At each remaining point both the limit and its translate are continuous on \(T\), since distance along a chain is the absolute dimension difference.
For each \(u\) its own full-measure equality set is dense there, so equality holds at this point for every \(u\).
No simultaneous intersection of uncountably many full-measure sets is required.

At every such \(t\), \(\rho(g a_i(t),a(t))=\rho(a_i(t),a(t))\) for all \(g\).
Any strict real lower bound at \(a(t)\) therefore bounds all summands eventually by lower semicontinuity, even with changing supports.
The upper bound \(f(0)\) on the minima excludes \(f(a(t))=+\infty\).
Since the dimension term also converges, we obtain
\[
 \min_{x\in\mathcal L^\Gamma}\bigl(f(x)+td(x)\bigr)
 \le f(a(t))+td(a(t))\le\liminf_i m_{\mu_i}(t)\le\sup_\mu m_\mu(t).
\]
Testing fixed elements gives the opposite inequality between the two outer functions.
Both are \(n\)-Lipschitz, so equality on the dense set gives equality at zero, even if zero is exceptional.
Every finite average is bounded by the orbit supremum, and a fixed minimizer attains the intermediate infimum.
This proves (1), including the singleton lattice and a cost finite only at zero.
The join of \(p\wedge x\) and \(p\wedge y\) lies below \(p\wedge(x\vee y)\), while their meet is \(p\wedge(x\wedge y)\).
Thus \(x\mapsto d(p\wedge x)\) is supermodular, making distance to \(p\) submodular.
The identity \(\rho(p,gx)=\rho(g^{-1}p,x)\) gives (2) by testing \(x=p\).

### Orbit sums and coefficient descent

I checked [C417 with R359](Yin_R_A0359_v1.md#rank-filtrations) on operations and limits and the extension to conjugation-stable fields in [C725 with R676](Yin_R_A0676_v1.md#interchanging-inputs-and-trials).
The [regular closure definitions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) apply to the involutive group ring with positive definite involution inherited from the affiliated algebra.
Each term of C417 (8) costs at most the rank of the difference, so relative inverses, supports and finite joins stay over the rank closure.
Increasing finite joins converge to their ambient join at rank distance equal to the trace deficit, and complements give arbitrary meets.
For two projections a vector in the kernel of their difference splits as the common image of that vector plus a vector in both kernels.
These summands are orthogonal, giving the asserted rank metric by the dimension formula.

For \(b\in\mathbb ZG\cap J\) and an integer \(c>\|b\|\) the norm series gives a bounded inverse of \(c+b\) in \(J\), which also belongs to the regular closure by relative inversion.
Each word and its inverse carry a range to a closed range with projection the left support of the corresponding product.
Polar decomposition identifies its dimension with the original dimension by injectivity on that range.
Conjugation in the group basis fixes each generator and hence every word including inverses, so the coefficients are real.
Commutation with \(A\) forces constancy on its conjugacy orbits, and square summability kills all infinite orbits.
Finite truncation by orbits and rational approximation of the remaining real coefficients give convergence in trace \(2\)-norm even for uncountable \(G\).
Clearing denominators preserves rank, and diagonal amplification in a fixed size and compression by the two projections preserve this convergence.

For \(X_i\to X\) in this norm and \(v>0\) let \(e=1_{(v,\infty)}(|X|)\) and \(k_i=e\wedge P_{\ker X_i}\).
The dimension formula gives \(d(e)\le\operatorname{rk}X_i+d(k_i)\), while
\[
 v^2d(k_i)\le\|Xk_i\|_2^2=\|(X-X_i)k_i\|_2^2\le\|X-X_i\|_2^2 .
\]
Taking the lower limit before sending \(v\) to zero proves the required rank bound for each word with the same \(\eta(P)\).
The kernel of \(1-P\) on \(gp\) is \(p\cap gp\), so the compressed rank is exactly half the displacement.
Applying (2) gives \(q\) within \(2\eta(P)\), including \(q=p\) at zero defect.
Invariance under \(c+b\) implies invariance under \(b\) by subtraction, and the generators for \(b^*\) give reduction.
The same Fourier truncation with complex coefficients gives density in \(J\), so commutation passes to every element by bounded multiplication by \(Q\).
Since \(A\) is abelian its elements occur among the integral tests, placing every entry in \(J\) and hence in \(Z\).
This reasoning needs the supremum over all the indicated integral tests.

By [C724 with R675](Yin_R_A0675_v1.md#finding), \(L\) is locally virtually abelian independently of \(D(G)\).
Under that bound each entry belongs to \(E_{\mathbb C}(G)\cap U_Z\), so C724 (1) puts it in \(E_{\mathbb C}(L)\).
Part 2 of [C476 with R418](Yin_R_A0418_v1.md#finding) compares the identity with each automorphism fixing \(K\) on the finite coefficient data, giving C725 (1).
Thus C725 (3) for \(H=L\) gives membership in \(E_K(L)\) entrywise without any separate filtration hypothesis.
When \(Z=M_A\), the Fourier supports lie in \(A\) and include each element of \(A\).
For torsion-free \(A\) every nonzero polynomial is supported on a finitely generated free abelian subgroup and has full rank by the Laurent polynomial zero-set argument in C725.
Consequently distinct fractions have distance one and the fraction field is already regular and rank closed.

### Evidence and scope

I checked the cited independent relationships and versioned bindings at the uses above.
Restoring only the initial selector and omitting the later decision reproduced the candidate hashes in R418, R676 and [R663](Yin_R_A0663_v1.md#finding) with LF endings.
For R675 the additional difference was the clarification from finite to finitely generated groups of frequencies in the introduction.
I compared the applicable arguments of C417 and [C459 with R401](Yin_R_A0401_v1.md#coefficient-descent) with the corresponding findings.
C459 gives the finite permutation average and C712 gives the lower semicontinuous tail-join argument.
I reused earlier coverage only for the unchanged inputs and checked the new minimax argument and its application directly.

I checked the Anantharaman and Popa author draft, [Propositions 2.4.2 and 2.4.5, pp. 36–37](../../literature/pdf/AP18.pdf#page=42), including the support calculation for the second proposition.
Taking traces of its equivalent projections gives the required valuation in every finite matrix amplification.
The conjugacy calculation in [the proof of Proposition 1.3.9, p. 9](../../literature/pdf/AP18.pdf#page=15) applies here with the conjugating elements restricted to \(A\).
I accept these passages at those uses.

For comparison I checked Polishchuk and Ryan, arXiv:2612.00906v1, [Theorem 3.1, pp. 6–7](../../literature/pdf/PR26--arxiv-v1.pdf#page=6), [Theorem 4.3, p. 9](../../literature/pdf/PR26--arxiv-v1.pdf#page=9) and [Lemma 5.1, pp. 10–11](../../literature/pdf/PR26--arxiv-v1.pdf#page=10).
The first uses a finite orbit average and the second uses a circumcenter in the finite-rank orthoscheme complex.
For their positive integer one-sided bound \(r\) these give \(2r-1\) in the indicated cases, whereas the last inequality in (2) alone gives \(2r\) for equal ranks.
Their common-measure lemma uses a finite sum of minima and integer gaps to force singleton sets of near minimizers at selected levels.
These comparisons supply attribution only.
I did not undertake a full audit of either source or companion code.
I found no unresolved mathematical dependency or substantive attribution gap at this scope.

The result gives no general rank denominator, decision on deleting the local commutation test for division closure, direct-product permanence or modular characterization.
This finding compares the three contracts only to delimit the Claim and assesses no Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0729_v1.md#decision-initial) | Initial proposal and its selections at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0729_v1.md#statement) | All assumptions, quantifiers, (1)–(3), projection and subgroup specializations. |
| [Finding](#finding) | [Width](../../claims/Yin_C_A0729_v1.md#averages-and-the-width-of-near-minimizers) | Completeness, attainment, largest minimizers, nesting and both deficits in (4). |
| [Finding](#finding) | [Averages](../../claims/Yin_C_A0729_v1.md#a-common-sequence-of-finite-averages) | Integrated comparison, (5)–(6), common fixed points, limiting inequalities and (1)–(2). |
| [Finding](#finding) | [Displacement](../../claims/Yin_C_A0729_v1.md#uniform-displacement-under-an-algebra-of-orbit-sums) | Units, real orbit sums, lower semicontinuity, (3), centrality and coefficient descent. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Relative inversion, supports, matrix projection lattices and arbitrary joins and meets. |
| [Finding](#finding) | [C417 extrema](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Tail joins and order comparison for distinct parameters. |
| [Finding](#finding) | [C724](../../claims/Yin_C_A0724_v1.md#statement) | Support group, local virtual abelianness and (1) under the determinant sign. |
| [Finding](#finding) | [C724 orbit sums](../../claims/Yin_C_A0724_v1.md#filtrations) | Generation of the relative commutant and reduction. |
| [Finding](#finding) | [C725](../../claims/Yin_C_A0725_v1.md#statement) | Rank invariance hypothesis, intersection (3) and fraction field for torsion-free abelian groups. |
| [Finding](#finding) | [C725 lattices](../../claims/Yin_C_A0725_v1.md#interchanging-the-lattices) | Applicability of the operations of C417 to conjugation-stable fields. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 for arbitrary coefficient embeddings under the single-group bound. |
| [Finding](#finding) | [C712](../../claims/Yin_C_A0712_v1.md#exact-invariance-of-the-approximants) | Lower semicontinuous minimization precedent. |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#repeating-one-choice-at-different-sizes) | Finite permutation average precedent. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure and matrix involutions. |
| [Finding](#finding) | [Anantharaman and Popa](../../literature/pdf/AP18.pdf#page=43) | Proposition 2.4.5 and the other original passages identified above. |
| [Finding](#finding) | [Polishchuk and Ryan](../../literature/pdf/PR26--arxiv-v1.pdf#page=10) | Lemma 5.1 and Theorems 3.1 and 4.3 for comparison. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Scope relative to the bounded-order denominator question. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Scope relative to the deletion criterion. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Omitted-zero convention, product and modular scope. |

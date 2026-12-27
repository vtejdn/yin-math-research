---
author: Yin
---

# Positive singular products and the kernel of four sparse differences

## Finding

At 2026-12-27T20:32 UTC an isolated agent for Yin independently reviewed the whole statement and argument of [the candidate dated 2026-12-27T20:28](../../claims/Yin_C_F0820_v1.md#decision-positive-products-candidate).
The reviewer took no part in development and received the fixed candidate, its input scopes and applicable instructions without prior findings or proposer discussion.

**Verdict.** The proof establishes (3), the asserted kernel support and the polynomial norm bounds for \(\Gamma^\dagger,A^\dagger,Q^\dagger\) for each homogeneous sequence in the stated range and every coupling across sizes.
At \(p=7\log n/(64n)\) it also establishes \(\dim\ker\Gamma\sim n^{1/8}\) and the eventual bound of one excess dimension above the isolated sites.
I found no gap requiring repair.
The result concerns the denominator in tier (R2).
This finding does not decide eigenvalue or potential convergence of \(R_t\) or give a uniform estimate on pseudoinverses of \(S_tQ\) as \(t\) varies.

### Normalizations and limit input

The longer chain has eight denominator channels with the stated \(X,Y,Z\) and a scalar output.
For the four free differences the creation operators on the normalized difference vectors have orthogonal ranges.
Their stack multiplies norms by two and the stack of their adjoints has norm at most one.
Restoring the factor \(\sqrt2\) gives \(\Gamma(s)^*\Gamma(s)\ge 2I\), by the moment identification and faithfulness in the cited proof.
Thus the Schur complement in \(A(s)\) is invertible, triangular solution gives a bounded inverse for \(Q(s)\), and \((S_tQ(s))^{-1}S_t=Q(s)^{-1}\) for each \(t>0\).

The finite letters have variance \(1/n\) off the diagonal, modulus at most \(a=o(1)\) there and zero diagonal.
They meet both triangular array conditions.
The weak limit needed from the rectangular statement counts the \(n\) input dimensions.
Equivalently apply its polynomial case directly to \(\Gamma^*\Gamma=\sum_{j=1}^4(W_{2j-1}-W_{2j})^2\).
In the linked moment proof, after expansion in the original letters, each colored edge of multiplicity \(l\ge2\) costs at most \(a^{l-2}/n\), and singleton edges vanish.
Only double traversals of trees survive, giving the free moments.
Higher even moments give tightness and passage of moments to limits, with compactly supported free law.
Changing all upper entries starting at one site changes each difference by rank at most two and the sum of squares by rank at most sixteen.
Consequently normalized integrals of compactly supported piecewise linear tests change by at most \(16/n\) times their total variation.
Bounded differences over the independent site groups give summable exponential tails at fixed tolerance, sufficient on a countable determining class.
This use requires no convergence theorem for nonsymmetric eigenvalue laws.

### Norm and support estimates

Symmetrizing each centered letter by conditional Jensen gives the stated trace bound.
The mismatch indicators have parameter \(q=2p(1-p)\) with fair independent signs conditional on their support.
A contributing walk of length \(2r\) uses every edge an even number of times and has at most \(r+1\) vertices, so every label factor after the first in the Gaussian comparison is at least \(m-r\ge nq\).
Each Gaussian even moment contributes at least one.
The variance bound for a unit quadratic form follows from \(4\sum_{i<j}x_i^2x_j^2\le2\).
Above a large multiple of \(\sqrt m\) the displayed net tail is bounded by \(2e^{-u^2/32}\), whose integrated moment is bounded by \(2\cdot32^r r!\).
Since \(r\le m\) and \(a\sqrt m=O(1)\), a sufficiently large fixed norm cutoff absorbs the factor \(n\) and gives summability for all 25 letters.

For the low degrees the exterior edges of a fixed set are distinct, and the exponent \(2c\) exceeds the support entropy coefficient \(\delta\).
The upper degree estimate follows by using the positive exponential moment and a sufficiently large multiple of \(d\).
In (4) the exterior row counts are independent, while twice the internal edge count bounds the entire dependent part.
Their log moment costs are respectively \(O_b(ns^2q^2)\) and \(O_b(s^2q)\).
Choosing \(b\) before \(\zeta\) leaves failure at most \(n^{-5s}\) per set.
Doubling a nonempty \(B_0\) would still lie within (4) and would increase the excess by at least \(\rho d|B_0|/2\), exceeding its allowed total.
An empty set has no neighboring rows to permit an addition.
This gives the asserted sizes and retained column degrees.

### Uniform vector estimates

In the small range of (5) at least \(\rho ds/4\) retained incidences start at large coordinates.
Collisions lose at most \(2\Delta(F)\), and \(a^2d\ge 1/c_+\).
In the other range the mean number of hits on large coordinates is at least \(c\zeta/2\).
The two second moment tests therefore give a fixed positive success probability, using \(a^2q=2/n\) and the conditional fourth moment bound for fair signs.
The witness chosen from the first sample is independent of the copied rows.
There are at least \(19n/20\) exterior rows, so the copy succeeds at least \(\omega n/2\) times with probability at least one half eventually.
For the swaps the difference \(3\omega n/8\) costs an exponential tail per pattern.
A sufficiently small outward scaling moves threshold equalities to strict successes and preserves all strict failures.
Thus open cells suffice even for discrete rows.
The combined support and pattern entropy is \(O(s\log(en/s))\), absorbed by choosing \(\xi\) after \(\omega\).
Deleting \(o(n)\) rows afterwards preserves the required positive fraction.

The first estimate in (6) uses the leading \(s\) coordinates, and the next follows by bounding the omitted half by \(\sqrt{s}\,u_{\lceil s/2\rceil}\).
For \(r<\epsilon f(m)\) the normalized tail has maximum at most \(C_6/\sqrt n\) by (6), and its complementary image has norm at most \(1+C_8\).
Crucially one takes a union over deterministic \(B_*,L,F\) without conditioning on their selection or on the good norm event.
The net for the image uses only edges touching \(F\).
The other net lies inside the admissible unit vectors, each with at least \(3n/(4C_6^2)\) coordinates of modulus at least \(1/(2\sqrt n)\).
Thus \(J\) can be fixed before exposing the edges from it to the tested sites.
Those unordered edges are disjoint between tests, including under symmetric reflection, with at least \(4(1-\xi-\alpha)n-o(n)>7n/2\) available tests.

Conditional on enough hits, covering the translated interval of length \(12\epsilon\) by intervals of length \(a/2\) costs \(O(1+\epsilon/a)\).
Strict inclusion increases the signed sum by at least \(a\), so the permutation-chain bound gives a total probability \(O((1+\epsilon/a)/\sqrt d)=O(\epsilon)+o(1)\), uniformly in the shift.
The hit deficit adds \(o(1)\) per row for fixed \(\alpha>0\).
The norm constraint forces at least \(3n\) successes, leaving the power \(3n-(n+m)\) of \(\epsilon\) after both nets.
This absorbs all exponential set counts for fixed sufficiently small \(\epsilon\).
The summable estimate bounds the intersection of failure with the preceding good events.

### Singular values and volume

A vertex in the real \(j\)-dimensional section of the cube saturates at least \(j\) coordinates since a nonzero direction fixing fewer would allow both displacements.
After normalization at most half the mass squared lies in the largest \(\lfloor j/2\rfloor\) coordinates.
Halving from \(m\) in (6) until the index is at most \(\lfloor j/2\rfloor\) costs \(O(\log(2n/j))\) iterations, including \(j=1\) and allowing zero iterations.
Hence \(1/\sqrt2\le (1+C_5)(1+C_4)^{O(\log(2n/j))}s_j(H)\), as needed for (7).
Real singular bases suffice.
The padded matrix differs by rank at most \(|B_*|+|L|=o(n)\).
For the unpadded matrix (7) bounds the negative log losses on the first \(\lfloor\theta n\rfloor\) indices by a constant times \(\sum_{j\le\theta n}\log(2n/j)\).
Dividing by \(n\) gives the claimed vanishing tail, so the weak limit and norm bound give the log limit for \(H^*H\).

Restriction to \(L^c\) forces the \(I\) coordinates of a kernel vector to vanish.
On the orthogonal complement of this kernel, eliminating \(V|_{(\ker V)^\perp}\) in the Gram determinant leaves a projected Gram matrix dominating \(H^*H\) because \(\operatorname{ran}V\) is supported on \(L\).
The squared minors of order \(\operatorname{rank}V\) of \(V/a\) sum to a positive integer, including the empty minor in rank zero.
Thus the normalized lower estimate loses only \(O(n^{-\delta}\log d)\).
For the upper estimate the correction for zeros is \(-k\log(\epsilon)/n=o(1)\) at each fixed \(0<\epsilon<1\).
The free lower bound permits the final cutoff removal.

### Positive singular space and isolated coordinates

For a fixed connected family of \(r\) low vertices, the paths use at most \(4(r-1)\) distinct edges.
The degree tests to sites outside the whole pattern are independent of its required edges.
Thus \(e\ge v-1\) yields the indicated summable bound for \(cr>1\).
The pairwise shared-row count omits both endpoint sites and uses independent trials, giving total failure \(O(d^8/n^2)\).
All low columns meeting a given exterior column lie in one component, so that column meets at most \(3(r-1)\) rows of \(N(B_0)\).
This rules out a first addition eventually.
Distinct components are orthogonal on the output side.
On each nonzero component the minor bound and fixed norm bound give a smallest positive singular value at least a constant times \(a^r\).
Combining this with (7) on \(L^c\) controls \(\Gamma^\dagger\) polynomially, since \(x\perp\ker\Gamma\) implies \(x_{B_*}\perp\ker V\).

For compatible data \(A(u,v)=(y,z)\) the minimum norm solution satisfies
\[
 u=(\Gamma^*\Gamma)^\dagger(\Gamma^*z-y),\qquad v=z-\Gamma u .
\]
Indeed the kernel is \(\ker\Gamma\) in the first channel only, and the inverse factor has norm \(\|\Gamma^\dagger\|^2\).
The last three equations of \(Q\) determine their unknowns by bounded triangular substitution.
The remaining data are compatible for \(A\), and its minimum norm solution is orthogonal to the whole kernel of \(Q\) after adjoining the determined coordinates.

At the specified probability \(4(n-1)\log(1-q)=-(7/8)\log n+o(1)\).
In the distinct-site centered moment, inclusion and exclusion cancel every edge set leaving a vertex uncovered.
Each repeated indicator power contributes a bounded centered coefficient and a constant \(O_l(\pi)\).
Consequently the grouped terms are bounded by \(C_l\Lambda^l(\Lambda q)^{s/2}\), and \(l>8\) gives summable relative deviations at every fixed tolerance.
A countable sequence of tolerances suffices.
With \(c=7/128\) the exponent from the moment at \(-5\) exceeds \(0.8\) per marked vertex.
The powers of \(n\) for a linked triple and two disjoint linked pairs are respectively \(-1.4\) and \(-1.2\), still summable with the logarithmic factors even when the witnessing paths overlap.
Only one pair can contribute beyond the zero columns, with at most one relation since its nonzero columns can be proportional only up to sign.
All summability arguments use only within-size laws.

### Sources and limits

The recorded inspections of Bandeira and van Handel and Erdős match the walk labeling and signed interval arguments at their cited passages.
The candidate proves the needed estimates locally, including the signed comparison and the shorter interval after rescaling.
I found no missing source input in this scope.
I used the linked source records without a new audit of the papers and checked the earlier Claims only at the interfaces below.
This finding addresses no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0820_v1.md#statement) | Homogeneous model, all coupling quantifiers, log volume, kernel and polynomial bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0820_v1.md#argument) | Whole proof through the final isolation estimate, including (3)–(7) and the minimum norm solutions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Tier (R2) and the scope of singular finite evaluations. |
| [Finding](#finding) | [Longer chain](../../claims/Yin_C_F0804_v1.md#statement) | Letter and block choices for the longer realization with \(X=W_1\). |
| [Finding](#finding) | [Four differences](../../claims/Yin_C_F0740_v1.md#pencil) | Free lower bound, Schur complement and leading kernel. |
| [Finding](#finding) | [Walk shapes](../literature/BvH16/readme.md#yin-walks) | Attribution to the comparison count on pp. 9–10 of arXiv v4. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0416_v1.md#choice) | Paired samples and uniform row patterns, checked with the candidate's thresholds. |
| [Finding](#finding) | [Signed intervals](../literature/Erd45/readme.md#interval-theorem) | Theorem 1, p. 898, and the antichain argument. |
| [Finding](#finding) | [Array limit](../../claims/Yin_C_F0477_v1.md#arrays) | Domain normalization and weak singular convergence for the fixed stack. |
| [Finding](#finding) | [Polynomial case](../../claims/Yin_C_F0477_v1.md#limits) | Reduction to the selfadjoint polynomial comparison. |
| [Finding](#finding) | [Weak comparison](../../claims/Yin_C_F0397_v1.md#weak) | Tree moments and site concentration specialized to the squared stack. |
| [Finding](#finding) | [Input conditions](../../tasks/Yin_T_F0013_v2.md#input-model) | Variance normalization, (L-off), (D-trunc) and arbitrary coupling. |

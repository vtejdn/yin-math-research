---
author: Yin
---

# Integer recovery from small spectral tails over sofic groups

## Finding

At 2026-12-29T17:44 UTC I found the full statement and argument in the [initial decision of C2396 v1](../../claims/Yin_C_A2396_v1.md#decision-initial) valid.
I reviewed the fixed proposal for Yin in a separate agent context with no role in its development.
I received the proposal and its scope, inspected the required inputs at the interfaces below and formed the finding without development discussion, author defenses or prior review findings.
This review covers (1)–(6), the support and ring assertions and the cyclic example.
It does not establish a Task completion.

### Residues and restriction

For products the second integrality requirement is a subgroup condition of index at most \(q(M)\) inside the first subgroup, by pulling back along \(N\).
In (7) the rational projection maps the original lattice onto \(J\) and its \(B\)-image onto \(BJ\).
Both the kernel lattice and the \(B\)-image give integral outputs under \(D^\dagger\).
The index bound therefore uses the full determinant on the image, including the empty determinant one.
Transposing the integral leaves preserves their positive singular values.

Under (8) the expected off-diagonal squared norm is at most \(8\cdot10^{-12}pNd^2\).
The joint probability that \(m\ge pN/2\) and the required off-diagonal bound fails is at most \(1.6\cdot10^{-5}\), while the probability of \(m<pN/2\) tends to zero.
On the centered cube the mean squared error is one quarter of that squared norm.
The greedy bound gives rate \(\log 2-(\log 7)/8-\log(8/7)>1/5\).
Differences are integral, so the possible residues lie in a translate of a group of order at most \(q(M)\).
The separation \(d\sqrt m/4\) exceeds the covering ball diameter \(d\sqrt m/5\).
The discarded axes cost at most \(d/20\) after rescaling, and the retained ellipsoid contains the radius \(d/20\) ball in its span, justifying the volume comparison also for a singular matrix.

In the Gram inequality, rotating \(A\) conjugates its Gram matrix and leaves the determinant with identity added unchanged.
The mixed Gram determinant then equals \(\det(I+a|Y_S|)\).
The principal minor average is taken over all samples before restricting the lower bound to the good event.
Thus each nonnegative minor of order \(k\) receives weight at most \(p^k\).
Jensen's inequality gives the factor \(p\) inside the logarithm in (9), with \(60/d=120/\eta\).

### Approximation and logarithms

Right cosets give copies of the subgroup operator, preserving the trace at the identity, supports and affiliated products.
Coefficients outside the subgroup vanish.
Inverting the right permutations gives the left word convention with the same simultaneous fixed-point tests.
With trace divided by \(N\) only, the squared diagonal error is bounded on average by the corresponding normalized squared Hilbert–Schmidt error, also after permuting rows.
The integer product bound controls the positive singular mass near zero uniformly, so continuous cutoffs recover the kernel mass before the logarithm is truncated in (11).
For fixed regularization all polynomial approximations use common norm bounds.
If regularization changes \(T\) by normalized rank \(r\), the dilation resolvent difference has rank at most \(2r\) in the same normalization and operator norm at most two, hence squared \(L^2\) norm at most \(8r\).
The resolvent approximation therefore works uniformly for the compactified tests and the fixed cutoff block, even when the inverses themselves have unbounded norms.

For sums and products the respective thresholds \(2K\) and \(K^2\) both tend to infinity in the definition of \(e\).
The exterior power inequality uses only indices up to the rank of the product and works for rectangular factors.
On the common subsequence the clipped positive-spectrum logarithm minus the actual logarithm gives exactly the excess for each inverse.
For \(s>K>2R\), \((1+as)/(1+aK)\le s/K\), so clipping the error term in (9) costs at most \(e(T)\) in the limit.
Each occurrence consequently costs at most \(2b_D+\mathcal P(D)-b_D\le2\mathcal P(D)\).
For fixed \(R,\eta,p\), choosing one coefficient at distance greater than \(3\eta/4\) from the integers suffices for the diagonal separation by mean square convergence.
The total squared norm bound gives (8) for the selected block.
This proves (6) without interchanging an unbounded logarithm with a weak limit.

### Recovery and strictness

For \(p=\alpha/R\), the scaled tail integral has boundary term tending to zero and integrand bounded by \(aK/(u(1+au))\) on \([1,\infty)\).
This yields the asserted uniform rounding error along the selected scales.
In \(L^1\), uniform convergence preserves vanishing at infinity and normality gives uniqueness from the coefficients.
Under (5) the dyadic increment and both rounding errors together are eventually less than one uniformly, so the rounded matrices stabilize.
Finite convolution and trace norm convergence identify the same product for each fixed multiplier, and the common kernel condition forces the range support of the difference to vanish.
Taking adjoints preserves the positive singular distribution and gives the right-hand version.

With \(\mathcal P(D)=0\), both support projections qualify for (4) before any tail assumption.
Their integral diagonal traces and the complementary column norms force coordinate projections.
Equality of support traces leaves a square affiliated unit after deleting zero coordinates, including the empty case.
Under (1) the convolution error after multiplication by the fixed remaining matrix tends uniformly to zero even along a sparse sequence.
Thus the rounded product is exactly the identity, and affiliated invertibility gives the other side.
The converse uses reciprocal positive spectra, which also give the open interval \((0,1/s)\) in (1).
For \(1-s\) the circle law gives \(d_{(1-s)^{-1}}(t)=2\arcsin(1/(2t))/\pi\) for \(t>1/2\), agreeing with the stated obstruction and the integrable logarithm of mean zero.
In (3) the \(L^2\) hypothesis supplies \(L^1\) convergence and the row bound makes the rounded product error at most \(1/2\) under the proposed coefficient bound.
The chosen \(p\) meets the norm condition of (6) for every \(R\), and separation holds for all large \(R\).
The integrable tail vanishes, giving \(c=10^{-12}/512\).

### Source scope

I checked the cited conventions against [affiliated operations](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [polar supports](../literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) and [finite word tests](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
The stronger results of C764 and C974 are unnecessary.
The recorded passages for [Chung and Li](../literature/CL15/readme.md#yin), [Hayes on strictness](../literature/Hay17/readme.md#yin), [Hayes on convolution](../literature/Hay21/readme.md#yin) and [Elek and Szabó](../literature/ES05/Yin_U001.md#es05-u001) support the comparisons at their stated scopes.
I found no missing substantive source input and did not re-audit the external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2396_v1.md#statement) | All conclusions and hypotheses, including rectangular supports, (1)–(6), the ring intersection and both multiplier versions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2396_v1.md#argument) | Whole proof from residues through restriction, approximation, logarithmic losses, rounding, the cyclic example and the quantitative bound. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated calculus, subgroup inclusion and rank conventions only. |
| [Finding](#finding) | [C974](../../claims/Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Finite permutation approximation convention and simultaneous word tests only. |

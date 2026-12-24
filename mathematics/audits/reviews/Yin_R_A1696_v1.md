---
author: Yin
---

# Independent review of the logarithmic comparison with free colors

## Finding

At 2026-12-24T18:27 UTC I independently checked the full [C1736 proposal](../../claims/Yin_C_A1736_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the argument.
I read the fixed proposal and the invoked mathematical inputs without proposer discussions, defenses or prior findings on the submission.
The proof establishes (1) unconditionally and (2)–(3) with the linear counting estimate of [C1735](../../claims/Yin_C_A1735_v1.md#statement) as an input.
I checked that interface under both path hypotheses, leaving the proof and acceptance of C1735 to separate review.

### Moment comparison

The value \(q(it)=(-1)^L\cosh(2L\operatorname{arsinh}(t/K))\) is real and nonzero.
The numerator is even and vanishes at \(\pm it\), so division leaves a polynomial in \(s^2\) of degree at most \(2L-1\), including when \(L=1\).
Subtracting its common integral leaves two nonnegative errors.
Discarding the error for \(\nu\) gives the upper bound for the resolvent difference in the stated direction.
The level sets of \(t/(s^2+t^2)\) are initial intervals, giving the factor \(C\pi/2\), and the change of variable \(u=\sqrt2 Lt/K\) gives the remaining factor \(\pi K/(4\sqrt2 L)\).

At the upper cutoff the common \(\log R\) cancels and the remainder is uniformly \(O(K^2/R^2)\).
The lower cutoff enters with a minus sign, so the resulting upper bound is for the logarithmic integral of \(\nu\) minus that of \(\mu\).
The negative part for \(\mu\) has integral at most \(\int_0^\infty Ce^{-u}\,du\).
Thus the separate monotone limits are legitimate even if the logarithmic integral of \(\nu\) is \(-\infty\).
The reverse bound uses the second counting hypothesis.

### Matrix and free group comparisons

For the graph assertion \(L\ge2\) as in C1735.
The opposite arcs of any cycle of length at most \(4L\) would give distinct paths of length at most \(2L\) with the same ordered endpoints starting at a column.
Each closed walk of length \(2j<4L\) therefore reduces to the empty walk, so inserting the free factors leaves its trace contribution unchanged.
Normalizing the summed trace by \(n\) gives probability laws, and the color isometries give the common upper endpoint \(K\).
Dividing the weights by \(c\) and using the product trace for the tensor labels gives \(C=10/c\) in both cases.
Neither the graph nor its multiplicities change, including in the alternative with reciprocal sum at least two.
This proves the error constant in (2) and excludes a kernel for both matrices by faithfulness.

Each injection leaves exactly \(|J|-n\) unused rows, so the separate completions work even with isolated rows.
For powers of \(Z^*Z\) the free trace retains precisely the trivial words, and the corresponding \(W_i\) and \(W_i^*\) cancel in the same order.
Uniform approximation therefore gives the stated scalar partial trace for the regularized logarithm.
Writing \(D+t\) in blocks \(A,B,B^*,F\) relative to \(E\), the upper left block of the inverse is \((A-BF^{-1}B^*)^{-1}\ge A^{-1}\) when the complement is nonzero.
Consequently \(E(D+t)^{-1}E\ge(EDE+tE)^{-1}\) in the corner.
Integration gives the claimed sign for the logarithm since the inverse enters with negative sign.
The compressed scalar identity has trace \(n\) times its scalar, giving precisely the normalization \(1/(2n)\).

Changing the phase of a single generator preserves the trace and fixes the other generators.
For \(\epsilon>0\) the local resolvent bound permits differentiation, and the mixed derivative is the trace of the product of the positive operators \(D^{-1}\) and \(B^*\epsilon(XX^*+\epsilon I)^{-1}B\).
It is nonnegative by cyclicity.
For the radial trace function \(h\), this gives \((rh'(r))'\ge0\) with \(rh'(r)\to0\) at zero.
One can thus set every weight except a largest one to zero.
The resulting finite lower bound in the limit \(\epsilon\downarrow0\), together with bounded positive parts, gives log integrability and zero kernel for \(X\) and permits passage to the limit in the compression inequality.

With three unit weights the alternating words of the selfadjoint dilation return exactly by edge cancellations, giving the cubic tree moments.
The two diagonal blocks of the squared dilation have the same moments by traciality and compact support determines their laws.
In [C1484's tree calculation](../../claims/Yin_C_A1484_v1.md#computing-the-tree-value), substitution of \(r=1/\sqrt2\) gives \(-\log r-\tfrac12\log(1+r^2)=\tfrac12\log(4/3)\) in this normalization.
Subtracting the error in (2) yields exactly the strict threshold in (3), which is constant for fixed integral weights of the indicated support.
The introductory comparison also applies to the cubic bipartite examples of C1484.
Their edges split into three matchings by successively taking a perfect matching, since regularity gives the neighbor bound by counting incident edges at each stage.
Every admissible color sequence then occurs from every column, while the logarithmic loss in C1484 contradicts eventual positivity under a girth condition alone.

### Source scope

The two project inputs match their stated uses.
The compression step is the logarithm case of the operator Jensen inequality for compression.
Its local resolvent proof is sufficient for the mathematics.
The proposal gives no external locator for that established inequality, and the isolated inspection did not verify an attribution outside the supplied inputs.
The responsible author should check and cite a matching source for attribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1736 statement](../../claims/Yin_C_A1736_v1.md#statement) | All quantifiers, one-sided and two-sided bounds, injectivity, integrability and positivity including the integral-weight consequence. |
| [Finding](#finding) | [C1736 argument](../../claims/Yin_C_A1736_v1.md#argument) | Entire proof from the even polynomial through the short walks, unitary completion, compression, weight monotonicity and cubic reduction. |
| [Finding](#finding) | [C1735 initial decision](../../claims/Yin_C_A1735_v1.md#decision-initial) | Statement (2) as an assumed input for both labelings under either path hypothesis, with the rescaling by \(c\). |
| [Finding](#finding) | [C1484 reviewed decision](../../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Cubic tree integral and its normalization, and the cubic examples as a comparison only. |

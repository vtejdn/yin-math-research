---
author: Yin
---
# Independent review of polynomial substitution over the center

## Finding

At 2026-12-24T01:18 UTC I independently checked the full statement and argument of [C1530 v1 through its initial decision](../../claims/Yin_C_A1530_v1.md#decision-initial).
I was the separate reviewing agent for Yin and took no part in developing the proof.
I read the fixed submission and its mathematical inputs in isolation, without development discussion, defenses or prior findings on the submission.
The argument passes with [C1529 v1](../../claims/Yin_C_A1529_v1.md#statement) as a stated premise.
I checked its application only, so acceptance of the unconditional conclusion requires separate resolution of that premise.

### Partition models and ranks

Each \(p_j\) commutes with every \(N_i\), so compression is a unital representation into the corner even if \(p_j\) is not central in \(A\).
The normalized trace on its image gives exactly the potential in (2).
The lower bound is finite everywhere, including at the roots of the additional tests because \(p(0)\ne0\) for those tests.
Thus each Brown probability is atomless, and boundedness gives compact support.
In separate tensor positions the coordinate Brown projections commute and their meet has product trace, which identifies the joint law on rectangles by C1510.

For each normalized part, C1512 gives rank \(\rho_j/r_j\) both at the tensor tuple and at almost every scalar point for its product law.
Indeed successive conditioning excludes the zero set of any nonzero polynomial by retaining one nonzero coefficient at each step.
This also applies to Haar coordinates, so a common full measure set realizes all the maxima and their sum is \(\rho\) after restoring weights.
The rank equality needed for C1521 (2) holds on each part.
When \(\rho=0\), faithfulness makes all scalar evaluations zero, hence all polynomial coefficients vanish.

### The aggregate estimate

The central substitution \((u,u^*)\) gives \(D=|A_0|^{2m+3}\) on \(e\).
It also works after compression by \(p_j\), so the arbitrary substitution bound in C1512 gives full generic rank on every nonzero corner.
The inherited trace gives \(F=\sum_j F_j\) without another factor \(r_j\).
Clipping and the slice argument of C1521 give Borel functions bounded above on compacts and the two mass bounds \(\rho_j(m+1)d_i,\rho_j m d_i\), allowing identically minus infinite slices and zero mass.
Conjugating a test conjugates its coefficients and preserves the weights, root convention and cost.

The directional argument of C1525 and C1527 applies to \(B=eBVV^*\) over the enlarged group before any central compression.
In particular, clearing Laurent powers works also for zero components of a direction, and the independent Haar phases give atomless fiber laws at time zero.
This supplies full rank for the amplified polynomial at \(1\).
Cyclic permanence and Gaussian integer realification apply to the rectangular sections, whose output Gram matrices are unchanged by the fixed copies of \(V\).
For amplification size \(q\) and clearing exponent \(a\), the circular logarithm is \(q f_{\mathbf p}(tv)-q\rho a t\).
Thus the section correction \(+\alpha t\) gives the finite slope parameter \(\alpha/q-\rho a\) for the sum, with a nonnegative corrected lower bound including at time zero.
No integrality of \(p_j B\) is required.

These are precisely the hypotheses of C1529 in \(2b\) coordinates.
Summing the mass costs gives (4), and boundedness above makes every integrated corner logarithm finite.
This forces the product to have full corner rank, while C1512 supplies the same rank for each factor on that part.
For \(W\) of reflected law, \(P^\sharp(W)=P(\bar W)^*\) gives the required equality of positive singular laws.
C1523 therefore counts two copies of the fixed logarithm and \(2m+1\) copies of the variable logarithm.
Neither can be minus infinity, and only the fixed contribution disappears on division and passage to the limit.

### Recovery of the original law

For \(a_i\in N_i\), bimodularity gives \(b_i=E_M(a_i)\in Z(M)\).
The averages \(b_i'\) are the trace orthogonal projections of \(b_i\) onto the spans of the partition projections since \(\tau(p_jb_i)=\tau(p_ja_i)\).
Finite joint spectral partitions approximate any finite list of the real and imaginary parts in square norm.
Refinement retains these approximations, so the countable family of words for a fixed \(P\) needs no separability hypothesis.
Commutation of the algebras permits grouping the adjoints as well.
Uniform bounds on the factors and telescoping give \(\tau(a\prod_i b_i')\to\tau(a\prod_i b_i)=\tau(aa_1\cdots a_b)\), using (1) for the equality.
Thus the moments of the absolute square converge, giving weak convergence of the singular laws on one compact interval.

For \(k\) input columns and a uniform norm bound \(K\ge1\), the model singular laws \(\sigma\) satisfy
\[
 \sigma(\{0\})=k-\rho,\qquad
 \sigma((0,\epsilon])\le
 \frac{k\log K+\rho\sum_i d_i c_i}{|\log\epsilon|}
 \qquad(0<\epsilon<1).
\]
The numerator bounds the integral of the negative part of the logarithm over all positive singular values.
Passing to the limit on \([0,\epsilon]\) at positive continuity thresholds and decreasing them to zero gives exactly \(k-\rho\) at zero.
The clipped integral minus \((k-\rho)\log\epsilon\) therefore passes to the limit and then decreases to the desired omitted logarithm.
This proves (3), including the zero cost case, and (1) is tautological for one variable.

### Source scope

I found no missing source input in this deduction.
I used the recorded statement of Haagerup and Schultz, Theorem 2.7, pp. 7–8, for the full potential of a bounded operator in a corner with faithful normal tracial state.
I checked the cited project results at their invoked interfaces without reauditing the source proof or the full prerequisite chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1530 statement](../../claims/Yin_C_A1530_v1.md#statement) | All hypotheses, generic rank and omitted logarithm, including one variable and zero costs. |
| [Finding](#finding) | [C1530 argument](../../claims/Yin_C_A1530_v1.md#argument) | Whole proof through (4) and the limiting law with C1529 as a premise. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint Brown law on independent tensor positions. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Scalar and tensor ranks and the upper bound at the dependent Haar substitution. |
| [Finding](#finding) | [C1515](../../claims/Yin_C_A1515_v1.md#decision-reviewed-square-test) | Iterated cyclic permanence for the group extensions. |
| [Finding](#finding) | [C1521](../../claims/Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Equal-rank comparison and the logarithmic slice classes. |
| [Finding](#finding) | [C1523](../../claims/Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Equal-rank product inequality for the rectangular factors. |
| [Finding](#finding) | [C1525](../../claims/Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) | Fixed supports, fiber directions, infinity and removal of the fixed logarithm. |
| [Finding](#finding) | [C1527](../../claims/Yin_C_A1527_v1.md#decision-reviewed-nonmonic-tests) | Additional Gaussian integer tests, negative powers and reflected laws. |
| [Finding](#finding) | [C1529](../../claims/Yin_C_A1529_v1.md#decision-initial) | Statement only, applied to the aggregate directions and separate product integrals. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential formula under the normalized corner traces. |

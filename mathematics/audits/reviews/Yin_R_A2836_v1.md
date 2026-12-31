---
author: Yin
---

# Independent review of rank comparison with tracial images

## Finding

At 2026-12-31T23:37 UTC an isolated agent with no role in developing the proof independently checked the entire statement and argument of [C2847 v1](../../claims/Yin_C_A2847_v1.md#statement).
The agent received the fixed mathematical text, the inputs identified below, the Task contract and the applicable rules, with no development discussion, author defenses or prior findings.
The argument establishes the stated conclusions with those inputs.

On a marked ball, the inverse tests and the successive prefixes of each word recover every identity test through its radius.
Conversely the marks for a finite set need only finitely many tests of equality, inequality and multiplication.
Subgroup restriction preserves regular ranks, and adjoining independent factors successively proves the finite product assertion, so finitely many separating maps suffice.
The trivial group covers the case of a singleton identity set.
By C2845 (2) the models are locally indicable.
Failure of indicability for a nontrivial subgroup on \(d\) marks would give \(d\) relators whose exponent vectors span \(\mathbb Q^d\), together with a nonidentity mark.
These tests persist together and preclude any surjection of the corresponding model subgroup onto \(\mathbb Z\).
For a matrix on \(L\) take the finitely generated support subgroup and use it as both groups in C2835 (3).
Local indicability gives the short subgroup condition and equality on all replicated tests gives zero error, hence integral rank for arbitrary complex coefficients.
Restriction of the regular trace preserves that rank in \(L\).

For the twist put \(c(g,k)=u_g u_k u_{gk}^*\in A\).
Then \((a u_g)(b u_k)=a(u_g b u_g^*)c(g,k)u_{gk}\) and \(u_g^*=u_{g^{-1}}c(g,g^{-1})^*\).
Normalization of \(A\) therefore gives the product and adjoint degrees in \(G/N\).
Cross terms between distinct cosets have zero trace after taking the adjoint of the first factor, so faithfulness ensures uniqueness of the components.
The same calculation applies with scalar coefficients and trivial twist.

For fixed inputs a single finite set contains their degrees, inverse degrees and required products.
On its tail every defect is a finite sum of component defects tensored with unitaries, which preserve the individual ranks.
The sum of entry ranks bounds matrix rank, and multiplying by further bounded factors cannot increase error rank.
Injectivity on the support together with the identity removes all nonidentity terms from the trace.
For each fixed power the uniform norm bounds and \(|\mathrm t(E)|\le \|E\|r(E)\) now give moment convergence with summed traces.
For a common positive upper bound \(B\) on the positive squares, the polynomials \(1-(1-t/B)^m\) increase on \([0,B]\) to the positive support indicator as \(m\) increases.
Taking the lower limit for each fixed \(m\) and then increasing \(m\) confirms the lower rank inequality, including at a kernel.

After selecting the subsequence for the one matrix \(X\), a single ultrafilter containing the product tails works for every fixed matrix, even for uncountable \(L\).
The bounded ranks retain normalization and the block axioms exactly in the limit, and the vanishing product defects give the product inequality.
This Sylvester rank dominates the analytic rank everywhere.
On the coefficient subalgebra tensoring with the identity preserves each approximating rank, so the assumed matrix rank convergence there gives equality.
C2578 (1) applies in the crossed product case.
In the group algebra case local indicability puts \(L\) in \(\mathcal R\), and C2497 (1) uses the assumed denominator on \(G\).
Thus the common limit equals the analytic rank, whereas (1) of C2847 bounds it below on \(X\) by the selected upper limit.

For a fixed star homomorphism in the stated tracial setting, coefficient trace preservation gives equality of all positive-square moments there, hence equality of ranks by the same polynomial test.
This covers unitary representations when \(G=L\).
For \(L\in\mathcal F\) the trivial action in the regular tensor product satisfies the crossed product hypotheses, and augmentation fixes the bounded coefficients.
Cutting each affiliated coefficient to zero above singular value \(K\) costs at most the trace of its spectral tail in either sum.
The finite sum of these errors tends to zero, proving the claimed extension.

The cited project inputs suffice at the indicated interfaces.
Their proofs and underlying sources were taken as given.
This comparison supplies no uniform logarithmic estimate or completion of the determinant contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2847 statement](../../claims/Yin_C_A2847_v1.md#statement) | All approximation hypotheses, both tracial settings and all conclusions. |
| [Finding](#finding) | [C2847 argument](../../claims/Yin_C_A2847_v1.md#argument) | Entire proof, including the limits, maximality and affiliated coefficients. |
| [Finding](#finding) | [C2578](../../claims/Yin_C_A2578_v1.md#groups-and-crossed-products) | Twisted realization and relative maximality (1). |
| [Finding](#finding) | [C2497](../../claims/Yin_C_A2497_v1.md#statement) | Quotient class and relative maximality (1) under the denominator hypothesis. |
| [Finding](#finding) | [C2845](../../claims/Yin_C_A2845_v1.md#two-comparisons) | Rank property (2), its permanence and local indicability. |
| [Finding](#finding) | [C2840 comparison](../../claims/Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate) | Scope and normalization of (1). |
| [Finding](#finding) | [C2840 truncation](../../claims/Yin_C_A2840_v1.md#erasing-a-coordinate-with-arbitrary-coefficients) | Rank error for bounded truncations in both sums. |
| [Finding](#finding) | [C2835](../../claims/Yin_C_A2835_v1.md#tests-against-a-model) | Alternative (3) and zero-error integrality in (2). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Scope distinction between rank comparison and the requested determinant bounds. |

---
author: Yin
---

# Independent review of finite kernel columns and rank increase

## Finding

At 2026-12-31T23:12 UTC an isolated agent for Yin reviewed the entire [statement](../../claims/Yin_C_A2841_v1.md#statement) and [argument](../../claims/Yin_C_A2841_v1.md#argument) of C2841 v1.
The reviewer took no part in developing the proof and received the fixed mathematics, the [statement of C2835 v1](../../claims/Yin_C_A2835_v1.md#statement) as a given input and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
No earlier findings, development discussion or author defenses were consulted.
The argument establishes all three parts of C2841 v1 with the stated input.
This review covers the use of C2835, leaving its proof and the literature attributions outside the review.
The rank conclusions do not decide either determinant bound in the contract.

**Descent over a field.**
Removing zero components preserves independence of the remaining augmented columns.
Replacing \(y_j\) by \(a_j^{-1}y_j\) and \(B_{\cdot j}\) by \(B_{\cdot j}a_j\) preserves the equation and all the differences \(s^{-1}t\) within that component.
Taking \(a_j\) in its support makes each new label one of the tested differences.
The equations separated by left cosets are valid because the normalized vector is supported in the generated subgroup, and summing the augmented equations recovers the old ones.
A maximal column minor nonzero at \(t=1\) gives injectivity over \(k(t)\) in every characteristic.
For a lift \(x\) of one, the coefficient carrying height \(u\) to \(u+\phi(g)\) is \(x^{-u-\phi(g)}g x^u\) in the kernel of the height map \(\phi\).
Augmenting these coefficients and retaining every reached output gives precisely the restriction of the injective Laurent polynomial map.
Splitting preserves the total support size, and each new difference within a component was already tested because the corresponding height slice undergoes a common left translation.
At least one normalized component meets distinct heights since their supports contain the identity and together generate a group mapping onto the integers.
This verifies the strict decrease down to singleton supports, where the normalized vector gives a nonzero scalar kernel vector.
For the initial splitting over \(\ker p\), left translation by \(s_h^{-1}\) likewise preserves exactly the differences within each fiber.
The scalar kernel vector then indexes the allowed pairs \((j,h)\), so (1) needs no nonvanishing assumption on \(p(v)\).

**Ranks and deletions.**
Here the differences are \(h'h^{-1}\), invariant under common right translation.
The normalized support generates a subgroup to which \(P_l\) applies, and the least height part is a proper subset to which induction applies with the same bound.
Right coset decomposition preserves the rank and injectivity on passage to the subgroup.
After shifting the least height to zero, the first occupied input level proves injectivity on \(m\) successive levels.
By polar decomposition the projection onto the closure of this restricted range has trace \(m\) over the height kernel.
It is dominated by the compression of the full range projection to the \(m+d\) output levels, since its range lies in both closed subspaces.
The diagonal traces there give \(m\le (m+d)r_H(f)\), hence rank one.
This argument requires no closedness of the operator image itself.

If deleting a target column preserved rank, monotonicity on the source would preserve the strict increase.
The same reasoning applies to rows via adjoints.
A kernel component of rank one has dense image, so the associated matrix column has image in the closed span of the other images, contradicting minimality.
For a torsion-free target the two-term case follows from absence of square-summable eigenvectors on each infinite shift orbit, and a single term is invertible.
For source rank \(n-1\), deleting a redundant target column already bounds the target rank by \(n-1\).
The scalar injectivity hypothesis excludes every nonzero finite kernel column on the target, hence also every source witness by (1).
Each shared output keeps all its contributing vertices in one component, and \(h'h^{-1}=(g')^{-1}g\) along an edge.
Multiplication in reverse path order telescopes these differences, giving diameter at most \(2b(q-1)\) on \(q\) vertices, including isolated vertices.
Equality with \(l\) still forces a dense component, so the inequality in (2) is strict.

**Limits and finite relations.**
Strict increase puts the source rank below both dimensions.
In the diagonal marked limit, failure of local indicability would give finitely many relations of full rational exponent rank on a finitely generated subgroup with a surviving nonidentity generator.
These same tests would contradict local indicability along the subsequence.
In C2835 one can take the limit itself as its own model at zero error.
Its finite rank rule therefore agrees with all sufficiently late locally indicable sources on the fixed submatrix with the same coefficients.
Both regular kernels persist, whereas a nonzero finite kernel column on either side would persist by finitely many product equalities and support distinctions, contradicting (2) as \(l_i\) grows.

For (3), agreement on the ball means agreement on identity tests through length \(a\).
Equality of arbitrary pairs of words of length \(a\) is unnecessary.
The chosen product comparisons lift each equation to \(U\), and projection to \(L\) preserves the nonvanishing of the chosen column.
Every nontrivial subgroup generated by a subset of its fiber differences has a nonidentity generator represented within the tested length, hence a nontrivial finitely generated image in \(L\).
Composing with a surjection of that image onto the integers proves exactly the hypothesis of (1) for \(U\to\langle h\rangle\).
The resulting column remains a kernel column in \(H\).
Minimality compares only the ranks of corresponding word submatrices in \(L\) and \(H\), so it requires no map between them and no rank comparison with \(U\).
The number of target vertices cannot exceed the original total support size, giving the stated common \(l\) on either side.
With no deficient submatrix, strict increase is already impossible.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2841_v1.md#statement) | All hypotheses and conclusions of (1), the rank restrictions, the limit assertion and (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2841_v1.md#argument) | Entire proof, including both splittings, the compression, deletion and graph arguments, and the finite tests. |
| [Finding](#finding) | [C2835 statement](../../claims/Yin_C_A2835_v1.md#statement) | Applicability of the given zero-error rank rule to the fixed word matrix in the marked limit. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of the rank assertions relative to the determinant questions only. |

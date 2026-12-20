---
author: Yin
---

# Stationary means and unitarization of groups bounded in measure

## Finding

At 2026-12-20T07:34 UTC I independently reviewed the full statement and argument of [C894 v1 as registered at 2026-12-20T07:31 UTC](../../claims/Yin_C_A0894_v1.md#decision-initial).
I was a separate review agent for Yin and took no part in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria) for scope.
I formed my findings from the claim and the arguments at its dependency interfaces before consulting the reviews of C872 and C873.
I received no proposer discussion, defense or earlier review of C894.

I find the proof valid for arbitrary subgroups, with the stated normalization and both spectral bounds.
For a finitely generated group every mean stationary for the specified right convolution gives the same center, even if the support generates only as a group.
This finding concerns the unitarization theorem and makes no completion judgment on A0009.

### The algebra, the orbit and stationary means

The [rank cuts of C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) apply with fixed trace and arbitrary indices.
For two factors the error after taking bounded parts \(X_0,Y_0\) is \((X-X_0)Y+X_0(Y-Y_0)\), with rank at most the sum of the discarded ranks.
This gives necessity for \(S^{-1}U_g S\) and permits a factor converging to zero in measure among families bounded in measure.
For sufficiency, \(A_g=|g|^2\) and \(A_g^{-1}\) is unitarily conjugate to \(|g^{-1}|^2\) by polar decomposition.
Inversion permutes the group, giving both uniform tails.

In the finitely generated case the polar unitaries and rational spectral cuts form a countable generating set for the required tracial subalgebra.
Star words span a dense subspace in its \(L^2\), since an orthogonal vector gives a normal functional vanishing on an ultraweakly dense algebra.
Rational complex linear combinations suffice for separability.
Each interval \([I/k,kI]\) thus has a countable dense subset in \(L^2\), and clipping a positive affiliated unit to these intervals costs vanishing rank.
These tests are dense in measure.
The predual definition of an operator mean commutes with the inclusion by restriction of normal functionals.
Consequently [C872](../../claims/Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) identifies each center computed here with the unique center in the original algebra.

Right convolution of the average of the first \(N\) convolution powers leaves only the endpoint difference divided by \(N\).
The resulting error on a test \(f\) is at most \(2\|f\|_\infty/N\), so a weak-star cluster mean is stationary.
For any stationary mean, applying its identity to \(g\mapsto f(gw)\) yields translates evaluated at \(ghw\).
Thus the next letter acts on the left of \(w\).
Separately, \(A_{gw}=w^*A_gw\), so the center for the translated mean is \(w^*Hw\) by covariance.
Equation (1) averages resolvents at a fixed test, with no averaging of the centers themselves.

### A common path and a common limit

Positive contractions have \(L^2\) norm at most one, so the sum of the squared weighted bounds is \(\sum_{j\ge1}2^{-j}=1\).
Conditional averaging over the independent next letter gives the earlier vector.
Iterating this identity gives \(\mathbb E\langle V_{w_l},V_{w_n}\rangle=e_n\) for \(l\ge n\), hence the stated difference of squared norms.
At the selected indices the expected successive distances are at most \(2^{-2k}\), and for each \(h\) in the support,
\[
  \mathbb E\|V_{h w_{n_k}}-V_{w_{n_k}}\|^2
  \le 2^{-4k}/p(h).
\]
Thus the sum of successive distances and all the sums of squared neighbor distances are finite on a single event of probability one.
Completeness gives a norm limit there and each neighbor difference tends to zero.
This also covers constant energy and a single supported letter.
Every coordinate has nonzero weight, so one path suffices for all tests.

A subnet suffices for the weak-star cluster mean of the translates.
For every bounded density \(x\), pairing with \(\tau(x^*\,\cdot\,)\) gives the pairing of the full coordinate limit along that subnet and also the evaluation by the cluster mean.
Density identifies the two \(L^2\) vectors.
No sequential compactness of the space of means is required.

For \(Z_i\to Z\) in measure among positive units, inversion followed by square root gives \(Z_i^{-1/2}\to Z^{-1/2}\) in measure.
Subtracting the outside factors successively in the relative operator gives uniform convergence in measure over \(g\) by the product estimate.
The inverse identity preserves it for the resolvents, since both outside inverses there are contractions.
For their difference \(T\), \(-I\le T\le I\) gives
\[
  \|T\|_2^2\le \delta^2+\tau(1_{(\delta,\infty)}(|T|)).
\]
Testing the mean against its own \(L^2\) vector bounds its norm by the supremum of the input norms.
Thus the approximation of a fixed \(Z\) by dense tests costs arbitrarily little simultaneously for all translates and the cluster mean.
This permits evaluating the two limits at the center \(K\) chosen after the path and subnet, even for finitely additive means.

### Return to the fixed equation

Write \(u=v_k\) or \(u=h v_k\), \(V=u^{-1}\) and \(B=V^*KV\).
Then \(V^*A_{gu}V=A_g\).
By [C872 covariance](../../claims/Yin_C_A0872_v1.md#tail-control-and-covariance) the unitary \(W=B^{-1/2}V^*K^{1/2}\) is independent of \(g\), and
\[
   m_g R_B(A_g)-I/2 = W\bigl(F_u(K)-I/2\bigr)W^*.
\]
Unitary invariance and \(\|\cdot\|_1\le\|\cdot\|_2\) give trace norm convergence to zero.
Both \(V^*KV\) and \(uK^{-1}u^*\) are bounded in measure uniformly, since the group contains \(u\) and its inverse.
The inputs \(A_g\) and the original mean \(m\) stay fixed, exactly as required by [C872 stability](../../claims/Yin_C_A0872_v1.md#stability-and-limits).
Hence both sequences converge to \(H\).
Since \((hv_k)^{-1}=v_k^{-1}h^{-1}\), the second sequence is the congruence of the first by \(h^{-1}\).
Continuity of multiplication gives invariance under \(h^{-1}\), hence under \(h\) and all words in the generators and their inverses.
For \(H^{1/2}gH^{-1/2}\), the adjoint is now a left inverse and the element already has an affiliated inverse.
Its modulus is \(I\) and it is a bounded unitary.

### Normalization, unions and source scope

An \(L^2\) separating functional would be normal on the algebra and could not separate the resolvent mean from its orbit's closed convex hull.
This verifies the second condition of [C873](../../claims/Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization).
Its uniqueness argument uses a single mean realizing the conditional expectation onto the commutant in unitary coordinates.
Pairing the equation of any invariant competitor with that commutant removes the conjugations, so the competitor satisfies the equation for that same mean.
This identifies the stationary centers across choices of mean and law.

For [directed unions](../../claims/Yin_C_A0873_v1.md#directed-unions), the common group tail bounds control both the subgroup metrics and their inverses.
A mean giving each tail of subgroups mass one preserves the resolvent averages under any fixed group element, since the inputs agree eventually.
This gives a common unitarizer.
C873 then supplies the normalized metric for the full group without requiring the intermediate center itself to be normalized.
In the C872 estimate \(L=s^2\) changes the threshold \(4L\) for \(H^{\pm1}\) to \(2s\) for \(H^{\pm1/2}\), retaining the factor four and the strict tails on both sides.

I found no unresolved source dependency at these uses.
I checked the [BHL21 sequential scope](../literature/BHL21/Yin_U001.md#separability-in-the-applications), [continuous calculus](../literature/BHL21/Yin_U001.md#continuous-functions-in-measure), [C869 inversion estimate](../../claims/Yin_C_A0869_v1.md#error-of-the-disk-cut) and [FK86 finite-trace interface](../literature/FK86/Yin_U001.md#measure-topology-interface).
I used the existing checks in [R828](Yin_R_A0828_v1.md#finding) and [R829](Yin_R_A0829_v1.md#finding) at their unchanged scopes for the center comparison, tracial pairings, functional calculus and simultaneous unitary averaging.
The path argument uses the displayed elementary second moment estimates directly.
This review does not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0894_v1.md#statement) | Equivalence for all subgroups, the normalized metric, both tails and every stationary mean for a finitely supported group-generating law. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0894_v1.md#argument) | Whole argument including the tracial subalgebra, translates, common path, cluster mean, uniform approximation, fixed residual equation, invariance, normalization, directed unions and all direct dependencies at use. |

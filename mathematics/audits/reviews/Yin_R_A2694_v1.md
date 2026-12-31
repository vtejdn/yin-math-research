---
author: Yin
---

# Independent review of projected approximation for a scalar Schur complement

## Finding

On 2026-12-31T08:54 UTC an isolated agent outside proof development checked the whole statement and argument of C2710 v1 against the torsion-free questions in A0006 v2.
The agent received the fixed mathematics and the specified dependency passages without prior assessments, reviews or development discussion.
Both equivalences and the quantitative bounds hold at the stated scope.
The equivalences alone do not decide either universal assertion.

In the one-edge tree presentation of C377 v4 the two edge maps are inclusion and inclusion after \(\theta\).
An alternating product with syllables outside the edge images stays reduced, giving the asserted intersection, and the vertex maps are injective.
Every element is conjugate into a vertex group or to a cyclically reduced word of alternating length at least two whose positive powers stay reduced.
This proves torsion-freeness even without any finiteness assumption.
Subgroup inclusion acts by copies on right cosets, preserving closures of affiliated operations and the trace law.
For a common bounded transform the trace-preserving expectation onto the edge algebra fixes the transform, since it discards only Fourier coefficients outside the intersection.
For this transform \(1-X^*X=(1+R_1^*R_1)^{-1}\) has zero kernel, so affiliated recovery is valid.
In second-copy coordinates the recovered first element on the edge is \(\theta(R)\), forcing \(R=\theta(R)\) if the copies agree.

Elimination over the affiliated ring uses the invertible diagonal pivot and leaves \(Z\ne0\).
The mutually inverse maps between the kernel summands preserve dimension by polar decomposition, hence \(\nu(M)=\nu(Z)<1\).
The two copies use order \(1+2r\) and at most twice the coefficient sum, including the empty-pivot case.
Positive nullity therefore gives an integral matrix with nonintegral nullity, contradicting complex strong Atiyah.
The conditional matrix conclusion of C1114 then gives divergence since the integral of \(t^{-1+10^{-10}}\) diverges at infinity.
No effective construction from that implication is needed.

The fixed \(P,Y\) agree across the copies, so subtracting the two square-integrable errors controls \(ZP\) even if \(YP\) itself has infinite square norm.
Above \(4e^{-t}\) the squared norm bound costs at most \(\tau(P)/4\) in trace, entirely inside \(P\).
For the remaining \(Q\), the graph column has right support \(Q\) and its product with the bounded \(M\) closes to \((ZQ,0,0)^{\mathsf T}\).
On the initial domain its image norm dominates \(\|Q\xi\|\), while the product norm is at most \(4e^{-t}\|Q\xi\|\).
Continuity on the closed image now permits C448 (4) without assuming a bounded inverse pivot or a bounded global \(Z\).
Injectivity excludes an atom at zero, and \(\tau(Q)\ge\tau(P)/2\) suffices for (3).
The supremum involves no simultaneous selection, and shifting \(t\) costs at most \(\log 4\).

Conversely the height-one bounded transform excludes membership in the base whenever \(S\ne0\).
Multiplying the first row by \(z\) leaves both costs unchanged.
With \(Y=0\) the low spectral projection includes the entire kernel at every scale, so finite integral forces full initial support and hence full final support by finiteness.
It also bounds \(L_-(S)\).
Only nonzero residual entries require this test.
Each would extend a maximal invertible corner by one row and column, forcing the residual block to vanish.
This covers the empty corner, and a full corner already has full rank.
For the intermediate column matrix \(D\), the two positive operator inequalities compare dimensions strictly above \(s^2\) by spectral projection, with polar decomposition identifying the positive spectra on either side.
Subtracting from the common rank \(l\) gives the correct punctured inequality.

The first border yields \(e_i^*C^{-1}e_j=X\).
When \(X\ne0\) its test gives invertibility, and a second border reads the first inverse entry \(X^{-1}\).
The borders together add two coordinates and four unit coefficients.
In each input coordinate the low spectral intersection lies in every corresponding entry domain.
On the direct sum \(E\) each output row has norm at most \(\sqrt l\,s\) times the input norm, giving \(ls\) for the matrix.
Projection onto \(E^\perp\) is injective on the spectral subspace strictly above \(ls\), since a nonzero vector in its kernel there would belong to the inverse domain and violate the bound on \(E\).
The dimension of that spectral subspace is thus at most the codimension of \(E\), bounded by the sum of the entry tail traces.
Polar inversion exchanges upper and lower logarithmic tails up to endpoints of zero integrated effect.
The initial interval costs at most \(l\log l\), and at most \(l^2\) entry integrals remain, proving (4).

Only finitely many tests enter for fixed \(A\).
Uniform bounds can be maximized over the finite integer budgets in either direction, preserving effectiveness.
The summed positive log contribution is bounded by \(k\log\max(1,\|A\|_1)\), as required for the contract's omitted-zero convention.
The direct citations supply the inputs used here.
This review accepts C1114's conditional implication as an input and does not independently audit its upstream proof, external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2710 v1 statement](../../claims/Yin_C_A2710_v1.md#statement) | All hypotheses, both equivalences, restricted tests and budgets. |
| [Finding](#finding) | [C2710 v1 argument](../../claims/Yin_C_A2710_v1.md#argument) | Whole proof in both directions, including domains and trace estimates. |
| [Finding](#finding) | [C377 v4 argument](../../claims/Yin_C_A0377_v4.md#argument) | Presentation (G5) for one tree edge. |
| [Finding](#finding) | [C377 v4 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Vertex inclusions and nontriviality of reduced words. |
| [Finding](#finding) | [C448 v1 comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational inequality (4) and the graph argument for (5). |
| [Finding](#finding) | [C1093 v1 subgroup inclusion](../../claims/Yin_C_A1093_v1.md#producing-the-half-projection) | Right-coset amplification and affiliated operations. |
| [Finding](#finding) | [C1114 v1 statement](../../claims/Yin_C_A1114_v1.md#statement) | Applicability of the conditional torsion-free matrix conclusion. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Torsion-free individual and group-uniform bounds and trace normalization only. |

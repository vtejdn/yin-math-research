---
author: Yin
---

# Independent review of the two equations from a cubic coloring

## Finding

At 2027-01-01T22:17 UTC an isolated reviewing agent for Yin checked the full statement and argument of [C2970 v1](../../claims/Yin_C_A2970_v1.md#statement).
The agent took no part in development and received the fixed mathematics, the Task contract and the indicated upstream inputs without development discussion, assessments or prior findings.
The review supports (1)–(4) at their stated scopes.

### The two residuals and the phases

Expanding \(R^*(I+U)-V^*R\) cancels \(V^*(I+U)\) and subtracts \(V^*V=I\), giving the selfadjoint \(F=I+U+U^*\).
For \(j=0,1\) the matrix coefficient of \(FU^j\) at \(\xi\) has absolute value at most \(2\|R\xi\|+\|RU^j\xi\|\le3\epsilon\).
Since \(F\) commutes with \(U\), the two terms from \(UF\) and \(U^*F\) in \(F^2\) have conjugate coefficients.
Thus \(\|UF\xi\|^2\le9\epsilon\), including at zero residual.
No commutation of \(U\) with \(V\) enters.

The sum of the two squared norms for \(\eta\) is at least two, so the chosen vector has norm at least one.
Factoring \(I+U+U^2\) and using \(\|RU\xi-\bar\omega R\xi\|\le\sqrt2\,\epsilon\) gives the two claimed errors.
For a phase permutation \(W\) and \(|z|=1\), the pointwise reverse triangle inequality bounds the absolute difference between \(W_0|\eta|\) and \(|\eta|\) by \(|W\eta-z\eta|\).
The unsigned energy therefore lies between \(2\delta\|\eta\|^2\) and \((20+6\sqrt2)\epsilon\) when \(\epsilon\le1\).
This yields \(\epsilon\ge\delta/15\), also immediate above one, and \(\epsilon^2\) is exactly the quadratic form in (2).
Left multiplication by \(W_i^*\) preserves the Gram operator, and dropping phases after composition gives \((W_i^*W_j)_0=W_{i,0}^*W_{j,0}\).
The unsigned norm thus concerns the sum of the individual permutations before any phase cancellation, for every ordered pair.

### Matchings and the low spectral space

Counting edges with multiplicities gives \(d|A|\le d|N(A)|\) at each positive remaining degree \(d\).
This is the zero-deficiency case of [C442](../../claims/Yin_C_A0442_v1.md#factorizations-and-rank-bounds) used successively as in [C1947](../../claims/Yin_C_A1947_v1.md#consequence-for-the-cubic-matrices).
Indeed a nonempty proper set attaining equality can be matched to its neighbors by induction, and the inequality for its union with a complementary set gives the remaining neighbor condition.
If all such inequalities are strict, deleting the endpoints of any one edge preserves the condition, with the single pair immediate.
Choosing one actual edge per matched pair and deleting it keeps the graph regular, even for parallel edges.
Each lift bijects the two sets of type and group coordinates, since the type permutation and each group translation are bijective.

Both [C2957 templates](../../claims/Yin_C_A2957_v1.md#two-templates) have coefficient \(+1\) on every edge and the required norm bound, unchanged by adjunction.
The [graph step](../../claims/Yin_C_A2957_v1.md#passing-to-the-graph) uses [C2956 (2)](../../claims/Yin_C_A2956_v1.md#the-changed-graph), where the [bounded walks](../../claims/Yin_C_A2956_v1.md#the-two-completions) and [tree energy](../../claims/Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends) give dependence only on \(g\).
This use requires neither injectivity nor the common group translate in C2957 (1).
The second template retains its own input domain.
On the range of \(P\), including \(\ker H\), the upper bound \(H\le(\kappa/4)P+9(I-P)\) and (2) force \(\|(I-P)U\xi\|^2\ge\kappa/18\) for unit vectors.
Orthogonality gives (3), which is automatic if \(P=0\).

### Scalar stack

For \(U=z\lambda(h)\) with \(h\) of infinite order, all nonzero integer moments vanish in the regular trace.
This confirms the Haar probability law from the [cyclic specialization of C552](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups), also with a scalar phase.
Distinct group elements in the torsion-free case ensure this hypothesis for every ratio.
Let \(E=\mathbf1_{[0,t]}(|S|)\) and \(Q=\mathbf1_{[0,3\sqrt t]}(|I+U+U^2|)\).
Since \(S^*S=H+U^*HU\), (1) gives a norm bound \(3\sqrt t\) on the range of \(E\).
Every nonzero vector in the range of \(I-Q\) strictly exceeds that bound after normalization, even without a spectral gap at the endpoint.
Consequently \(QE\) has initial support \(E\) and final support at most \(Q\), giving \(\tau(E)\le\tau(Q)\) by polar decomposition in the group von Neumann algebra.
No commutation of the projections is needed.
At least one root distance is at least \(\sqrt3/2\), so two arcs of chord radius \(2\sqrt{3t}\) suffice, with the whole circle allowed at larger \(t\).
The resulting \(C\sqrt t\) bound excludes a kernel by faithfulness and bounds the negative logarithmic integral by \(\int_0^1 C t^{-1/2}\,dt=2C\).

### Sources and limits

The cited mathematical passages supply the inputs used here.
The real signed angle identity in [C2170 v2 (2)](../../claims/Yin_C_A2170_v2.md#unsigned-nash-differential-inequality-and-signed-trinomial-rigidity) motivates the comparison only.
The review checked applicability of the upstream mathematics as given, with the matching and circle calculations checked directly.
It did not re-audit the upstream constructions or external originals.
The scalar estimate concerns the stack and gives no bound on the negative logarithmic part of \(R_*\) alone.
This finding leaves the lower-bound questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2970 v1 statement](../../claims/Yin_C_A2970_v1.md#statement) | All hypotheses and conclusions (1)–(4), including both orientations, all ordered matching pairs and the infinite-order extension. |
| [Finding](#finding) | [C2970 v1 argument](../../claims/Yin_C_A2970_v1.md#argument) | Whole proof, constants, spectral endpoints, kernel, trace and cited interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction between the stacked estimate and the Task questions. |
| [Finding](#finding) | [C442 v1 matching argument](../../claims/Yin_C_A0442_v1.md#factorizations-and-rank-bounds) | Zero deficiency for finite balanced bipartite graphs. |
| [Finding](#finding) | [C1947 v1 coloring](../../claims/Yin_C_A1947_v1.md#consequence-for-the-cubic-matrices) | Successive perfect matchings in the regular graph. |
| [Finding](#finding) | [C2957 v1 templates](../../claims/Yin_C_A2957_v1.md#two-templates) | Positivity, cubic structure, norm gap and scope of the common translation. |
| [Finding](#finding) | [C2957 v1 graph step](../../claims/Yin_C_A2957_v1.md#passing-to-the-graph) | Use of the C2956 norm bound in both constructions. |
| [Finding](#finding) | [C2956 v1 graph estimate](../../claims/Yin_C_A2956_v1.md#the-changed-graph) | The norm assertion in (2) for the positive cubic graph. |
| [Finding](#finding) | [C2956 v1 walks](../../claims/Yin_C_A2956_v1.md#the-two-completions) | Uniform walk length in terms of the girth parameter. |
| [Finding](#finding) | [C1483 v1 energy](../../claims/Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends) | Norm gap from bounded walks with freely generating products. |
| [Finding](#finding) | [C552 v1 Fourier representation](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Infinite cyclic subgroup and Haar probability. |
| [Finding](#finding) | [C2170 v2 angle calculation](../../claims/Yin_C_A2170_v2.md#unsigned-nash-differential-inequality-and-signed-trinomial-rigidity) | Context of the signed-trinomial comparison. |

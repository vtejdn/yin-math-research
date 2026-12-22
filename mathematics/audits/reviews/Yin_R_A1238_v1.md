---
author: Yin
---

# Independent review of the edge traversal bound in C1287

## Finding

At 2026-12-22T17:16 UTC I completed an independent initial review for Yin of the [C1287 v1 candidate](../../claims/Yin_C_A1287_v1.md#decision-initial) registered at 2026-12-22T17:12 UTC.
I worked in a separate agent context and took no part in development or repair.
I received the fixed statement and argument, the required mathematical inputs and the scope of the review without development discussion, author defenses or prior verdicts on C1287.
I formed my findings on the proof and its interfaces before consulting the earlier reviews of supporting results identified below.

I found the full argument valid on the stated incidence hypotheses, taking [C1286 v1 (2)–(4)](../../claims/Yin_C_A1286_v1.md#metrics-over-a-subgroup) as a separate input.
I checked its applicability and the use of its conclusions here.
For its proof I rely on [R1237](Yin_R_A1237_v1.md#finding), whose bindings cover the subgroup and block assertions in the [reviewed decision](../../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics).
The uniform estimate (1) concerns integral coefficients.
The algebraic extension establishes individual finiteness only, since even a scalar \(1/q\) on the empty path has logarithm \(-\log q\) for positive integers \(q\).
This is a restricted graph result within the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), with no Task completion assessment.

### Incidence algebras and regularization

The placement of C983 sends the upper crossing block to \(a u_e\) and the lower one to \(u_e^{-1}b\), with \(a,b\) in the initial edge image.
The two diagonal blocks lie in the two prescribed images.
An edge letter centered over the base thus has only crossings and vanishes on the private coordinates.
In any entry surviving compression to one base block, the two outside vertices coincide.
At an internal return the intermediate vertex entry is within a single incidence and has zero expectation there.
The edge coefficients can be moved to that vertex by the edge relation and preserve the zero expectation by bimodularity.
For a loop, proceeding in the same orientation passes between distinct incidence blocks and requires no centering at that vertex.
This checks the precise reversal test in [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph), including products with just one crossing or arbitrary endpoint vertex coefficients.
Zero expectation onto the initial vertex suffices for either type of base block.

For an infinite graph any proposed identity of group words uses finitely many relators, which together with the words lie in a finite subgraph connected by finitely many paths in the chosen tree.
The tree restricts there to a spanning tree after including these paths.
The finite reduced path test therefore still excludes the identity and preserves the vertex embeddings.
The trace test extends from group polynomials to bounded von Neumann coefficients by separate normality, subtracting the normal subgroup expectation at each required centered position.
This use of the reduced law agrees with [R793](Yin_R_A0793_v1.md#finding).
No reduction of the input loops of (1) is required.

For fixed \(s>0\), write \(\Phi_i\) for the trace-preserving expectation onto \(W^*(\mathcal B,A_i)\) for this calculation.
In BBL21 (3.7) the limit of the left side at \(-s\) is \(-\Phi_i(R)\), bounded away from zero in modulus by \((\|T\|+s)^{-1}\).
Inversion gives \(H_i=\Phi_i(R)^{-1}-A_i\in\mathcal B\), and order gives \(H_i\ge sI\).
The identity \(E(A_iR)=I-H_i C^{-1}\) gives the sum relation and the asserted order of factors in \(H_1-sI\).
The derivative of the logarithmic expression on the right of (3) is \(\mathrm t(C^{-1}(H_1'+H_2'-C'))=\mathrm tR\).
After scaling the arguments by \(s\) the difference tends to zero at infinity by the order bounds.
Thus only the interior resolvent and traced derivative in C515 are needed.
Neither finite dimensionality nor a lower bound for an expected kernel is used.

The private block is central in the base and \(E_1 A_2=0\), giving the private cancellation in (3).
At \(h_i\) the derivative in an incidence base direction \(L\) is \(\mathrm t(c^{-1}L)\) for both terms.
The second derivative is the negative trace of the square of the direction conjugated by the inverse square root of the positive argument.
Since \(2g=h_1+h_2\), the two upper tangent corrections cancel, proving (4) with the indicated inequality.

### Common projections and the kernel term

For isolated \(A\), centralizing a finite-index subgroup forces \(g a^m g^{-1}=a^m\) for some \(m>0\) for each \(a\in A\).
Isolation places \(gag^{-1}\) in \(A\), where powers are injective.
Centrality gives the same conclusion directly, and torsion-free vertices imply the other condition in (2) of C1286.
The edge group satisfies both conditions over itself and has the determinant sign by ES05 on its finitely generated free abelian support subgroups, using finite reductions and the unchanged subgroup trace.

One fixed height per vertex as in [C731](../../claims/Yin_C_A0731_v1.md#statement) suffices for every scalar exception there, consistently with [R682](Yin_R_A0682_v1.md#finding).
Output unitaries cancel in the Gram matrices, so Fourier selection in the real group basis gives real symmetric scalar metric blocks.
All other incidence blocks allow that same height by C1286.
Conjugating the terminal metric to the initial edge image also transports its minimizing projection, since the two descriptions use the same abstract edge group, metric and trace.
One can therefore choose each incidence family once and take the prescribed block sums on both sides.
For the private metric the full trial has zero height and maximizes dimension, hence minimizes for \(t<-\log s\).
All metrics dominate \(sI\), so choices at the cutoff do not affect the integral.

The two rank terms dominate the rank of the stacked restriction.
Its kernel within \(U_t\) has dimension at most \(\nu\).
Consequently the integral contributes at least \((n_1-\nu)(-\log s)+\int d(S_t)\,dt\).
Adding \(n_1\log s+2\ell_{E_0}(g)-\ell_{E_0}(c)\) and using C1286 (4) leaves \(\nu\log s+\ell_{E_0}(g)-\ell_{E_0}(c)\).
The chord bound applies to \(0\le sc^{-1}\le E_0\).
Trace preservation gives \(\mathrm t(sc^{-1})=\mathrm t(E_0sR)\) without any commutation of \(E_0\) with \(T\).
Bounded convergence on this term and monotone convergence off the kernel on the logarithm give (2), including the factor two from \(Z^*Z\).
With no incidences, zero padding preserves the positive singular values in each vertex.

### Path equations and consequences

A basis of the integral column subgroup gives precisely \(r_\alpha\) columns, including zero width for a zero coefficient.
Reading the auxiliary equations backwards along the path gives \(D_\alpha g_0 u_{e_1}g_1\cdots u_{e_s}g_s C_\alpha x\).
The intermediate vertex rows use a single vertex even at a reversal.
For reverse traversal, multiplication of \(z-u_e^{-1}y\) by the forward \(u_e\) gives \(u_e z-y\), with the same input convention as a forward row.
This output rotation is needed only for identifying the Gram matrix.
The unrotated equations have the asserted unit triangular pivot.
The extra vertex matrix and the shift remain entirely on private inputs.

On the kernel of \(Y\) the shift has one copy of that kernel as nullspace and zero omitted logarithm.
On its orthogonal complement the chain is injective by backward substitution, so the ordinary triangular formula applies there even at logarithm \(-\infty\).
Polar decomposition gives equal positive singular distributions for a rectangle and its adjoint.
The two directions in \(Y\) and two inputs per traversal give \(4hb\) incidence coordinates and hence a loss at most \(2hb\log 2\) in \(\mathcal P(Z_h)\).
Both shears involve only repeated blocks of bounded norm and have ordinary logarithm zero.
C726 (4) charges their summed norm costs against \(\nu(Y)\), independent of \(h\), even for a singular square dilation.
This excludes negative infinity before division by \(2h\) and gives (1) with no residual size term.

Tree paths represent every finite support by loops.
Clearing rational denominators costs only a finite rank times a scalar logarithm.
The multiplication matrices in C516 split by an invertible evaluation matrix at the distinct conjugates, and bounded invertible coordinate changes preserve finiteness on both sides.
Each summand therefore has finite omitted logarithm.
For a tuple with traversal bounds \(L_j\), (1) gives C726's pencil bound with \(C=2(\log 2)\sum_j L_j\), uniformly in the size and coefficients.
I used [R677](Yin_R_A0677_v1.md#finding) for the unchanged C726 theorem on fixed complex polynomial matrices, closed coordinate images, their intersections and the enlarged ranks and moments.

### Sources and limits

I found the source identifications adequate at these uses.
I used the recorded source inspections below for the interior identity, determinant sign, traced derivative, multiplicativity and triangular formula.
I also checked the graph attribution in R793 and the rectangular integer diagonalization in [R687](Yin_R_A0687_v1.md#finding), Vaughan, Theorem 3.18.
I did not re-audit the original source proofs.
The model assumptions of C736 enter only in the comparison with that earlier bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1287_v1.md#statement) | All incidence assumptions, examples, rectangular integral estimate, extra vertex matrix, individual finiteness and convergence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1287_v1.md#argument) | Whole argument from the path rule through (2)–(4), common projections, elimination, constants and consequences. |
| [Finding](#finding) | [C1286](../../claims/Yin_C_A1286_v1.md#metrics-over-a-subgroup) | Interface of (2)–(4), including block sums, height choices and scalar exceptions, taking the result as a separate input. |
| [Finding](#finding) | [C731](../../claims/Yin_C_A0731_v1.md#statement) | Simultaneous fixed height on scalar blocks. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Reduced closed paths, spanning tree convention and group trace. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#realizing-a-matrix-ring-as-a-coproduct) | Incidence blocks and conjugation orientation only. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Regularized expected resolvents and logarithm identity over the present base. |
| [Finding](#finding) | [BBL21 U001](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | ArXiv v2, p. 8, (3.7) for a bounded free pair over a general von Neumann subalgebra. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and multiplicativity on finite tracial supports. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#removing-the-two-private-blocks) | Private cancellation and the tangent inequality (11)–(12). |
| [Finding](#finding) | [ES05 U001](../literature/ES05/Yin_U001.md#es05-u001) | ArXiv v2, Theorem 5, p. 18, summed trace and zero omission on edge groups. |
| [Finding](#finding) | [C736](../../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables) | Chain, integral factorization and elimination from (6)–(7). |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24, (2.60), bounded specialization with inherited corner traces. |
| [Finding](#finding) | [C726 metric change](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Formula (4) for the two shears on the singular dilation. |
| [Finding](#finding) | [C726 tracial limits](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Uniform pencil hypothesis and both conclusions at the scope of R677. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) | Extension of individual determinant class to algebraic coefficients. |

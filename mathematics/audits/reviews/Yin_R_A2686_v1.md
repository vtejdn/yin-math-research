---
author: Yin
---

# Independent review of products of Bernoulli actions with additional labels

## Finding

At 2026-12-31T08:05 UTC an isolated agent for Yin, outside proof development, checked the entire statement and argument of [C2702 v1](../../claims/Yin_C_A2702_v1.md#statement).
The agent received the fixed mathematical inputs listed below and the applicable rules, with no development discussion, author defense or prior assessment of the proof.
I find the proof valid for the stated products of actions.
The constant coefficient bound gives zero as a common lower bound on this class in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
The argument leaves the unrestricted and general torsion-free questions open.

### Paths and vertex models

With rightmost steps first, the symbol acting from the initial to the final incidence is the **inverse** of the symbol in C377 (G5).
This gives precisely \(t_e i_e(a)=j_e(a)t_e\) as in C695, including reversed edges and the identity on the chosen tree.
An identity loop reduces by vertex multiplication, incidence relations and cancellation of reverse steps, since a reduced loop with a remaining edge cannot be trivial.
In particular, no model tree edge must act as the identity on its own.
Only finitely many reductions and incidences are needed for any fixed test.

At each used vertex, the \(V\)-orbits in \(\Lambda\) have the form \(Vb\).
Reading coordinate \(u b\) from the stream for \(b\) at \(u\in V\) gives the exact regular equivariance.
After forming all suffix observables, choosing the edge sets \(F\) and including the coordinates for both directions of (5), only finitely many \(V\)-orbits of \(E\) are needed at that vertex.
For each such orbit the quotient \(V\to Q=V/N\) identifies \(V/S\) with \(Q/D\) for \(D=S/N\).
For a tested move \(a\) at \(s\), put \(d=c_s^{-1}\bar a c_{a^{-1}s}\in D\).
The two selector sets in the shifted field have prefixes \(c_s\) and \(c_s d\), so the probability of distinct selected positions is
\[
                 \frac{|U\triangle dU|}{|U\cup dU|}.
\]
Agreement gives the same value by the inverse shift on coordinates.
The finite union bound gives (4), with \(U=D\) available for finite \(D\).
Finite minima with a fixed tie rule give measurable maps on the countable set of sites.
Conditional on the selectors, distinct cosets read distinct independent uniforms.
Independent streams for the remaining sites therefore give the exact product law, including when there are no tested sites.

### Matching and error bounds

C2586 and C2694 allow all the required free products with \(\mathbb Z\) and unchanged factors in a single finite list with repetitions.
This supplies MDC for the ambient product relation.
Even for trivial vertex or quotient groups the enlarged Bernoulli groups are infinite, so separation of finite cylinders gives ergodicity in each factor.
Invariance under the separate factors then gives ergodicity of the product.
The diagonal vertex moves belong to its full group.
Equal-measure center cells can be matched there by the countable measurable greedy construction of C2695, since a positive remainder on one side would have conull saturation.

For the initial incidence the two lists of potential centers have indices \(F^{-1}\) and \(F^{-1}a\).
Injectivity and the independent regular labels give boundary probability at most \(|F\triangle aF|/|F|\), zero for \(F\) equal to a finite edge group.
Transport by \(t_e\) gives the reverse estimate.
For fixed \(I,f\), translating the union of the refined preimages gives exactly the preimage of \(i_e(f)C_I\) by regular equivariance, and likewise at the other end.
Thus (6) is a measurable bijection modulo null sets even for loop edges.
When the index changes from \(f\) to \(af\) within a part, the model center is unchanged because \(i_e(af)^{-1}i_e(a)y=i_e(f)^{-1}y\).
The same paired center is used, independently of any failure of (4).

For a forward observable \(h\) the required reads at the two translated model centers use \(h\circ t_e\) and \(h\), respectively.
For a backward observable \(k\) they use \(k\) and \(k\circ t_e^{-1}\).
Equality of the true reads follows from the common pattern.
If the simultaneous vertex exceptions have measures at most \(\eta_v,\eta_w\), the edge read error is at most \(|F|(\eta_v+\eta_w)\) by disjointness of center cells and preservation of measure under pairing and translation.
This bound needs no conditional independence.
Choose \(m\) first, then the finitely many boundary tolerances and sets \(F\), then the vertex accuracies.
The suffix lists and preservation of probability let the read errors add along each path.
The fixed point deficit for an identity path is bounded by the sum of boundary errors in its reduction.
For a nonidentity path, the regular coordinates at the identity and at the inverse group element are independent, so the fixed point probability is at most \(1/m\) plus the read error.

### Matrices and scope

Essential freeness permits translation truncation with the same row and column bounds.
For fixed truncations, disjointified cylinder rectangles approximate the coefficient level sets with a common bound on that finite expression.
Both steps give trace square convergence, hence convergence of Gram moments by telescoping.
In each model a term \(h u_T\) sends a column at \(y\) to \(Ty\) with weight \(h(Ty)\), and its adjoint goes back with the same real weight.
Finite sums therefore have bounded integral kernels even when some graphs overlap.
Each diagonal term tests simultaneous return in all blocks and the coefficient reads along the corresponding partial paths.
Finite rectangle tests split into finite lists per block, and the independent initial projections have exactly the required joint law.
The fixed point and read estimates thus give convergence of each moment with trace mass equal to the column count.
The common spectral bound for each passage gives weak convergence.
The logarithm with zero assigned at zero is upper semicontinuous and bounded above there, so its limiting integral dominates the limsup, also for singular matrices.
Halving the Gram integral and passing through the two approximations in reverse order gives MDC.
Constant translations have the regular trace by essential freeness.

For \(gH\) the vertex stabilizer is \(V\cap gHg^{-1}\), trivial if \(H\) acts freely on the tree.
An amenable stabilizer allows \(N\) trivial, and a fixed site allows \(N=V\) after adjoining the trivial group.
No amenability of \(H\) itself is used.

The direct mathematical inputs are identified below and suffice at their stated scopes.
I found no missing source for a substantive step in C2702.
This review checks the use of the cited project results, including the path convention and closure hypotheses, without a new audit of their external sources or their full dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2702 v1 statement](../../claims/Yin_C_A2702_v1.md#statement) | All quantifiers, stabilizers, action products and constant coefficients. |
| [Finding](#finding) | [C2702 v1 argument](../../claims/Yin_C_A2702_v1.md#argument) | Entire proof from finite path tests through the integral kernel limit. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and determinant normalization only. |
| [Finding](#finding) | [C377 v4 presentation](../../claims/Yin_C_A0377_v4.md#quotient-graphs-and-the-equality-of-edge-kernels) | Orientation in (G5). |
| [Finding](#finding) | [C377 v4 path normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Path and tree presentations and reduced loops. |
| [Finding](#finding) | [C695 v1 paths](../../claims/Yin_C_A0695_v1.md#models-at-the-vertices) | Rightmost step first and finite identity reductions. |
| [Finding](#finding) | [C2535 v1 MDC](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Integral kernels, shifts and independent fields. |
| [Finding](#finding) | [C2535 v1 moments](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Free action truncation and trace convention. |
| [Finding](#finding) | [C2586 v1 statement](../../claims/Yin_C_A2586_v1.md#statement) | Product assumption (1), graph products and adding sofic groups. |
| [Finding](#finding) | [C2694 v1 closure](../../claims/Yin_C_A2694_v1.md#closure-under-graph-actions) | Simultaneous enlargement with unchanged factors. |
| [Finding](#finding) | [C2694 v1 product test](../../claims/Yin_C_A2694_v1.md#testing-the-product-of-actions) | Cylinder reduction, path traces and logarithmic limit. |
| [Finding](#finding) | [C2695 v1 common relation](../../claims/Yin_C_A2695_v1.md#finite-reductions-and-one-common-relation) | Ergodicity and equal-measure matching. |
| [Finding](#finding) | [C2695 v1 edge matching](../../claims/Yin_C_A2695_v1.md#matching-both-ends-of-each-edge) | Center partition and incidence errors. |
| [Finding](#finding) | [C2696 v1 lifts](../../claims/Yin_C_A2696_v1.md#choosing-the-group-element-at-a-color) | Selector comparison on left translates in a quotient. |

---
author: Yin
---

# Independent review of the matrix unit tests for logarithmic divergence

## Finding

At 2026-12-22T01:06 UTC I independently reviewed the full [C1190 v1 candidate](../../claims/Yin_C_A1190_v1.md#decision-initial) for Yin at Git blob `a8f016934a4632936fa384097cc9e30272f2ccb5`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without proposer discussion or prior conclusions.
I formed my initial findings from the statement, argument, relevant mathematics of C516 and the template question in A0006 before consulting assessments or prior findings.

**Conclusion.** The argument proves both tests for every fixed \(r\ge2\), including the restriction to entries of relative inverses in the individual and uniform criteria.
The uniform equivalence uses the conjunction of rank continuity and the stated bound on the error integral or on the mean absolute deviation.
The example of translated point masses concerns probability laws alone.
This review makes no decision on the [A0006 questions](../../tasks/Yin_T_A0006_v2.md#contract).

### The joint kernel and small spectrum

On the joint kernel \(W\), applying two successive product rules to \(T_{ij}T_{lm}T_{ab}w\) gives the two Kronecker factors in the proof.
The diagonal sum also fixes \(T_{ab}w\), proving invariance before any decomposition.
On \(W\) the diagonal maps are pairwise annihilating idempotents summing to the identity, and \(T_{ij}\) and \(T_{ji}\) give inverse maps between the corresponding summands.
Their images are the stated intersections of kernels even without selfadjointness.
Each intersection is represented by a finite system over the regular closure.
Subtracting the nullity with designated coordinates set to zero removes exactly the auxiliary kernel of the integral system.
Polar decomposition computes these dimensions on right affiliated modules even for maps with nonclosed Hilbert space range.
Thus \(\dim W=r d\le k\), where \(d\) is the common integral dimension of the summands.
Faithfulness gives injectivity for \(k<r\).

The zero atom consequently vanishes on the left of (2).
The small spectrum comparison of C516 gives the right side since \(u/\sqrt{1+u^2}\le u\).
Closedness extends the stated dense restrictions to the common subspace.
There the squared norm of the stack is at most \((1+r^4)\epsilon^2\) times the squared input norm.
The spectral space of \(|E(T)|\) strictly above \(\sqrt{1+r^4}\,\epsilon\) has trivial intersection with the subspace, so the estimate retains atoms at the endpoint without assuming invariance under the \(T_{ij}\).
For large \(P\) this gives \(L_-(B)\ge a(P-\log\sqrt{1+r^4})\).
Since \(a\le k\) and a fixed word matrix has uniformly bounded positive logarithmic moment, the two conclusions for unbounded \(Pa\) follow at their respective scopes.

### Independent copies and the two gaps

Projection onto \(\mathbb Z\) sends any torsion element to zero, leaving only the direct product to check.
The product trace gives independent coordinate laws, and restriction to the subgroup on each right coset preserves the spectral calculation in the extension.
The \(A_i\) take finite values at least one almost everywhere.
For either sign the denominator is strictly positive almost everywhere, so its affiliated inverse is the relative inverse and the quotients are contractions.
Cyclic conjugation then gives the diagonal sum, and taking adjoints interchanges the two indices.

Writing \(T_{ij}=u^{i-j}p_j\) gives the coefficient \(p_m(p_{m+j-l}-\mathbf1_{\{j=l\}})\) after the common unitary in each error.
Only the coefficient index is reduced modulo \(r\).
For fixed \(m\), each residue occurs \(r^2\) times over \(i,j,l\), giving (7).
For two copies this is \(16p_0^2p_1^2\).
In general each weight is strictly between zero and one, so the stack is injective.
At a maximizing index, \(r^2p_*^2\ge1\) gives the lower bound \((1-p_*)^2\) in (7).
Since \(\sum_{m\ne *}p_m^2\le(1-p_*)^2\), the maximizing summand and the sum of all other summands are each bounded by \(2r^2(1-p_*)^2\).
The second largest weight divided by the largest equals \(e^{-D_\eta}\) even at ties.
This verifies (4) and the bounded additive error after taking the negative logarithmic part.

The upper gap counts levels \(t\) with exactly one observation above \(t\), and the lower gap counts levels with exactly one observation at or below \(t\).
The sum of these two event probabilities is comparable to \(2a(t)(1-a(t))\), also for \(r=2\).
Integration of nonnegative functions allows infinite expectations.
Conditioning and the triangle inequality give the remaining comparison in (5) with factors one and two.
For a single law \(a(t)\to0\), so the upper gap alone tests integrability of \(S\).
The displayed scalar logarithm bounds and C516 therefore give (6), including when \(x\) has a kernel.

### Uniformity and matrix entries

The sum trace preserves the nonzero singular law under zero padding.
Polar decomposition inverts that law for the relative inverse, with zero atoms omitted.
For \(h>0\) entries the low coordinate intersections lie in the entry domains, and the sum of the \(h\) corner norms there is at most \(v\).
Their total codimension bounds the mass above \(v\).
Changing variables in the integrated bound adds at most \(h\log h\) from thresholds in \([1/h,1]\), because each scalar law has mass one.
This verifies the restriction to inverse entries without applying a matrix norm bound to an unbounded inverse.

For either marked space, closedness of the relations defining normal subgroups and of the torsion-free condition gives compactness at each marking length.
Finite word tests give continuous moments, hence weak continuity on the common bounded spectral interval.
The bound \(t b_B(e^{-t})\le L_-(B)\) makes continuous cutoffs at zero approximate the nullity uniformly under the uniform determinant hypothesis.
Conversely, under continuous rank, the excess of the decreasing cutoff integrals over nullity tends to zero uniformly by compactness.
The lower bound \(1/2\) on the shrinking interval then controls precisely the positive small spectrum.
For \(t>0\), the event \(S>t\) uses the singular value threshold \(\sqrt{e^t-1}\), giving the small threshold \(e^{-t/2}\) for the integral matrix in C516.
Consequently rank continuity supplies a common cutoff beyond which \(a(t)\le1/2\) for each fixed expression.
In the forward direction integration of the same bound gives \(\mathbb E S\le2 L_-(B_x)\) uniformly.
Above that cutoff the upper gap integrand dominates \(r2^{1-r}a(t)\).
Below it the tail integral is bounded by the cutoff itself.
Together with (4), (5) and the inverse entry estimate this proves the reverse implication.

### Dependency and source coverage

I checked the [C516 graph argument](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) and [scalar criterion](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) over \(\mathbb Q\).
The relative inverse equations impose the initial support and the prescribed range component even for rectangular blocks.
Clearing denominators before appending coordinate selectors leaves the graph kernel unchanged and uses only the fixed syntax.
The coordinate compressions have equal supports on the two sides of each comparison, and restriction to the graph system kernel retains the whole kernel of each augmented matrix.
Thus both positive spectral comparisons exclude precisely the zero masses, uniformly in the chosen group relations.
The statement and proof at blob `9df7c2db125f591b14e90a7fe2e1490154c0caac` agree with the candidate inspected in [R459](Yin_R_A0459_v1.md#finding).
I checked its coverage of these uses and the finite systems in [C158](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [C399](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
I found no missing substantive source input.
I used the recorded inspections of [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [positive logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the [omitted-zero convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) without a fresh audit of external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1190_v1.md#decision-initial) | Fixed statement, argument and declared C516 input. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1190_v1.md#statement) | Both tests, all fixed orders, individual and joint uniform criteria and inverse entry restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1190_v1.md#argument) | Whole proof, including the kernel modules, spectral estimates, cyclic product, both gap laws, compactness and entry bounds. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated graph systems, fixed integral matrices for both tails and the individual scalar criterion over the rationals. |

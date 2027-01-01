---
author: Yin
---

# Small spectral values and the loss for rectangular factors

## Finding

On 2027-01-01T23:32 UTC an isolated agent for Yin independently checked the full statement and argument of [C2980 v2](../../claims/Yin_C_A2980_v2.md#statement).
The reviewer took no part in development or revision and received the fixed mathematics, the Task contract and the applicable rules without prior verdicts, drafts or author discussion.
The review used no earlier findings.
The proof establishes (5)–(6) under the two tests and (3)–(4), establishes (7a) without the tests, and proves the stated equality and obstruction when the tests apply.
I found no mathematical gap.

### Stabilizers and averages

Intersecting \(H\cap W\) with a finite-index subgroup of \(W\) costs finite index in \(H\cap W\), which proves transitivity of \(\preceq\).
For commensurable groups the ratio \(r\) can be computed over any common finite-index subgroup, so the ratios multiply over a triple intersection.
If \(H\sim J\), replacing \(J\) and its conjugate by \(H\) and its conjugate preserves the antecedent in (1) by transitivity.
Once the reverse comparison holds, the two extra factors \(r(H,J)\) and \(r(uJu^{-1},uHu^{-1})\) multiply to one.
This proves (1) for the intersections with the finite-index kernel \(\Gamma_0\).
Composing strict comparisons up to conjugacy would turn a cycle into a strict comparison with a conjugate, contradicting (1).
After fixing the first subgroup by simultaneous conjugation in (8), any two admissible conjugates of the second member are commensurable with one another and have ratio one.
Finiteness of the list gives the uniform bound even when the indices themselves are unbounded.

The finite-orbit sets are subgroups by taking products and inverses, and \(K\) is invariant under \(\Gamma\).
The ratios of distinct right cosets lie outside \(K\).
On each right coset of \(K_H\) the two coefficient factors preserve that coset, and a label outside \(K_H\) has zero diagonal compression there.
This verifies the restriction rule for bounded coefficients without normality.
Invariant square-summable vectors vanish on infinite orbits, and the retained sum has finite orbit because its coefficients and retained labels do.
This proves (9).
For (10), summing the forms on the \(k\) indicated columns gives the trace against \(Q\) by traciality.
The convex combinations approximating the invariant projection of the triple use common weights, so both applications of Cauchy–Schwarz pass to the limit by continuity of \(\tau(Q\,\cdot)/p\) for fixed \(p>0\).
A vanishing successor expectation forces the current one to vanish.
For finite-index \(H\), compression to the \(K\)-cosets preserves (3) by summing the compressed forms.
An inverse word of length \(j\) gives \(F_0(gh)\ge 2^{-j}F_0(g)-2d\), while (4) supplies one such value at most \(\log(1/\beta)\).
The resulting uniform bound passes to (9), including the case \(S=\varnothing\).

### Covering and counting

On a piece \(g_1J_{T_0}\), the group \(W_1\) has finite index in \(W\), so \(H\prec W_1\) at a continuing step.
Passing to \(J_{T_0}\) preserves the finite-orbit test and fixes all its finite-orbit ratios in \(S\).
Thus the partition and each \(D_C\) are constant, and \(W_1\) fixes their diagonal sum.
Its bound by the identity gives contractive \(V_C\), and the induction bound gives \(m_0\ge p e^{-L}\).
The finite index of \(H\cap W_1\) in \(H\) gives \(K_{W_1}\subseteq K_H\).
Consequently (11) forces the sum of the retained cross terms against \(Q\) to have modulus at least \(m_0/2\).
There are at most \(m^2\) ordered pairs, giving (13) or ruling out the representative if there is no pair.

For each fixed pair the phases can align the traces for any finite set of distinct images, with the same \(V_C,V_{C'}\) throughout.
The correlation bound gives \(\|ZV_{C'}\|_2\ge 2\delta\sqrt{m_0}\).
After removing the part at most \(\delta\), the squared norm left is at least \(\delta^2 m_0\) and at most \((w/k)\tau_G\mathbf1_{(\delta,\infty)}(|Z|)\) by \(V_{C'}V_{C'}^*\le I_w\).
Thus \(c n^\epsilon\le L+\log(1/p)+\log(16m^4wC/k)\), uniformly over all such finite sets.
For a fixed image the representatives in the piece form \(W_2g_2\) with \(W_2=W_1\cap\operatorname{Stab}(y)=g_2J_{T_0\cup\{x\}}g_2^{-1}\).
Since \(y\in K_H\), its stabilizer has finite-index intersection with \(H\), preserving \(H\preceq W_2\).
Each branch adds a new ratio at most \(|S|\) times, so the polynomial bounds on branching give a polynomial total.

On \(Hg\) the uniform average in (9) gives more than half the representatives in (11) when \(F_H>M\).
For each terminal \(Wg_0\), two points \(w_i g_0\) give the same \(H\)-coset precisely when \(w_1w_2^{-1}\in H\cap W\).
In any coset met, the solutions for \(h\) with \(hg\in Wg_0\) form a single right coset of \(H\cap W\) in \(H\).
The finite permutation kernels provide a common finite quotient on that \(Hg\), so the total contribution of the terminal piece is \([W:H\cap W]/[H:H\cap W]\).
The union bound and (8) therefore control \(N\) uniformly.

Capping at \(t\) preserves (10), and subtracting \(M\) and taking the positive part costs at most \(M\) in its lower bound.
The right steps permute the vertices, so \((I-T)f\) has sum zero and its positive part has sum at most \(3(d+M)N\).
The energy is \(4\langle f,(I-T)f\rangle\) even for a nonsymmetric walk.
A shortest path from a maximum to the complement has at most \(N\) edges, each counted in the energy in at least one direction.
Hence a value at least \(t>2M\) forces \(t\le48(d+M)N^2\), excluding infinite values as well.
The subgroup \(gJ_Sg^{-1}\) fixes every term of \(gP\), giving (5).
For the spectral projection in (6) the normalized expectation is at most \(e^{-t}\), which gives the claimed tail, excludes the kernel and yields every positive logarithmic moment by integration.

### Product loss and normalization

All three factors of \(e^{-d}X=(aX)^{1/2}T(bX)^{1/2}\) are square contractions after the indicated scalar rescaling.
Rescaling preserves the polar partial isometries and translates the tail parameter by a constant, leaving the lower limit unchanged.
The cutoff convention of C1327 (3) includes the kernel, with the tracial state in size \(k\).
The two outer losses at cutoff \(v\) are each \(L_{2v}(X)/2\), and the translated product loss at \(v\ge d\) is \(d+L_{v-d}(X)\).
Splitting \(s+M\) as \(s/2,M,s/2\) gives \(L_M(T)\le d+L_{s+M-d}(X)-L_s(X)\).
For fixed \(M\) the difference tends to zero by injectivity, even if the full loss of \(X\) is infinite.
Increasing \(M\) now gives \(\eta\le d\).
The common upper cutoff \(t+d\) gives \(d-\eta\le L_{2t+2d}(X)-L_t(X)\), bounded by the closed tail at \(t\) times \(t+2d\).
This proves (7a) without assuming a finite logarithmic integral for \(X\).

Inverse words realize the finite permutation image, and the empty word may represent the identity.
The compression \(E_K X\) is injective by positivity of \(X\) and strict positivity of its quadratic form on nonzero vectors.
The uniform average makes \(R\) invariant, and the empty word and Cauchy–Schwarz give \(X\le mE_K X\le R^2\).
For each \(D=A_i,A,U,V\), the bound \(DD^*\le R^2\) makes \(R\xi\mapsto D^*\xi\) contractive on a dense domain, independently of the output width.
Right translations give the required algebra membership, using the regular space of \(K\) for \(A_i\).
Uniqueness gives the finite tuple orbit and the sum formula for \(B\).
Cancelling \(R\) on both sides gives the normalized product equations and \(\sum_{h,i}h(B_iB_i^*)=I_k/m\).
This gives exactly \(\beta=1/(m|I|)\), and the product equations give (3) before injectivity of \(P\) is obtained from (6).

All four polar maps for \(U,V,U',V'\) are coisometries since their final Gram matrices are injective.
The equalities \(\ker U'=\ker U\) and \(\ker V'=\ker V\) give unitary \(L=W_{U'}W_U^*\) and \(J=W_{V'}W_V^*\).
In \(LTJ^*\) the two initial projections can be absorbed into the neighboring primed maps separately, giving \(W_{U'}W_{V'}^*\) without any commutation assumption.
Its loss is \(\eta\), hence (6) and (7a) for \(P\) force \(\eta=d\).
Equal initial projections give unitary \(T\), and the square case has both initial projections full by faithfulness and equality of their traces with the final traces.
For the displayed two rows over the trivial group, the only stabilizer test has index one and the orbit test is empty.
The row norms are one and \(UV^*=e^{-d}\), so \(X=1\) and the loss is the length \(d\) of the interval \(0\le s<d\).

### Sources and limits

The cited project arguments apply at their specific steps.
C2977 and C2979 supply the normalization construction, and C2978 supplies the finite support computation.
The normalization uses a finite tuple orbit and finitely many cosets, with no need for finite Fourier support of the coefficients, torsion assumptions or finite point stabilizers.
The energy computation uses a finitely supported function and two permutations on the connected infinite graph.
The dense-range argument also appears in [C2943](../../claims/Yin_C_A2943_v1.md#a-bounded-factor-after-normalization).
For C1327 (3), the bounded invertible comparison uses [C1192 (3)](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) with \(M=Y\) and right multiplier \(e^{-T}(XY)^{-1}\), after normalizing both sides by the same matrix size.
The [trace logarithm calculation](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) applies to bounded positive invertibles, and the continuous truncated loss permits the norm limit from positive floors in C1327.
These checks concern applicability of the indicated upstream passages only.
I did not repeat the search described at the end of C2980 or verify priority.
The identification of \(DD^*\le R^2\Rightarrow D=RD'\) for contractive \(D'\) with one direction of Douglas's factorization lemma is an attribution lead.
Its primary source remains to be checked separately at the upstream construction, outside the permitted inputs here.
The dense-range proof supplies the implication in full.

The tests restrict the ratios, the constants may depend on the fixed data, and the loss charges a kernel.
This review gives no general lower bound for the unnormalized omitted-zero determinant in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2980 v2 statement](../../claims/Yin_C_A2980_v2.md#statement) | All hypotheses and conclusions, including widths, tests, uniformity, (7a) and the rectangular example. |
| [Finding](#finding) | [C2980 v2 argument](../../claims/Yin_C_A2980_v2.md#argument) | Entire proof and the applicability of the cited mathematical steps. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace conventions only. |
| [Finding](#finding) | [C2977 v1 normalization](../../claims/Yin_C_A2977_v1.md#factoring-out-an-invariant-form) | Full set of positions, compression, bounded factorization and cancellation. |
| [Finding](#finding) | [C2978 v1 energy](../../claims/Yin_C_A2978_v1.md#a-dirichlet-estimate-on-the-acting-group) | Finite support computation in (6)–(7) on the infinite connected coset graph. |
| [Finding](#finding) | [C2979 v1 action](../../claims/Yin_C_A2979_v1.md#testing-the-actual-action) | Scope of the earlier finite stabilizer hypothesis. |
| [Finding](#finding) | [C2979 v1 inverse words](../../claims/Yin_C_A2979_v1.md#common-smallness-for-the-finite-list) | Uniform averaging and propagation along inverse words. |
| [Finding](#finding) | [C1327 v1 product bounds](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) | Both inequalities of (3) for three contractions with the normalized trace. |
| [Finding](#finding) | [C1327 v1 argument](../../claims/Yin_C_A1327_v1.md#argument) | Cutoff splitting, opposite order, removal of invertibility and induction giving (3). |
| [Finding](#finding) | [C1192 v1 comparison](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Bounded invertible case of (3) as used by C1327. |
| [Finding](#finding) | [C1192 v1 trace calculation](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Spectral comparison and logarithmic multiplicativity for bounded invertibles. |
| [Finding](#finding) | [C2943 v1 factorization](../../claims/Yin_C_A2943_v1.md#a-bounded-factor-after-normalization) | Dense-range construction behind C2977. |

---
author: Yin
---

# Translation estimates for inverse logarithms in C2915 v1

## Finding

At 2027-01-01T13:03 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2915_v1.md#statement) and [argument](../../claims/Yin_C_A2915_v1.md#argument) of C2915 v1.
I had no part in the development.
I received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified mathematical inputs and the review instructions, without development dialogue, defenses or prior findings on C2915.
I find the proof valid for both choices of translations, including the consequences at the stated cutoffs.
I found no missing source input for these deductions.
I checked the uses of the fixed upstream results without recertifying their full proofs or assessing Task completion.

### Cutoff and order of choices

The [tail inequalities in C1311](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) apply to rectangular affiliated products and horizontal lists with summed trace.
For (4), the [directed area in C1312](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) bounds the increase from \(Y\) to \(YM'\) by \(J(M')=J_T(M)\) even if \(J(Y)=\infty\).
By [C1192 (5)](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction), restoring \(M\) costs at most \(T\mathrm t\mathbf1_{(e^T,\infty)}(|M|)\le J_T(M)\).
Halving the two thresholds for the sum costs only a bounded initial interval.
This retains coefficient one on \(J_T(Y)\), including at \(T=0\).

For fixed words a failure at \(C=j\) for the exhausting list suffices for every fixed sublist eventually.
In the unrestricted case failure at \(C=N=j\) supplies one tuple of data defeating **all** eligible sets at that index.
Thus the later translations can depend on the entire sequence.
Bounded integral coefficient sum permits a fixed coefficient pattern on a subsequence.
In each case \(K\Lambda_j>j\), and clipping \(x_j\) on the right contracts every translated block.
After adjoining the identity and removing repetitions as needed, a bounded numerical replication map restores repeated columns at bounded additive cost by (4).
For each fixed list the clipped norms are \(O(e^{T_j})\), so integrating above \(T_j\) adds only \(O(1)\).
This proves (5) with full logarithms and without a uniform bound on word lengths in the unrestricted case.

### Joint columns and kernel coefficients

The full sum and product inequalities give the stated quotient by \(l=0\) and the actions of multipliers with uniformly bounded \(J\).
In (6) the forms \(I+EE^*\), \(I+EE^*+FF^*\) and \(I+(H_E^{-1}F)(H_E^{-1}F)^*\) are at least \(I\) with finite positive logarithms at each site.
Consequently [HS07, Propositions 2.5–2.6, author edition p. 7](../literature/HS07/Yin_U001.md#affiliated-logarithms) applies to the congruence with normalized trace.
I used this recorded theorem, without a new source proof audit.
Restoring the row factor and using \(0\le\tfrac12\log(1+t^2)-\log^+t\le\tfrac12\log 2\) gives (6) after division by \(\Lambda_j\).
There is no subtraction of infinite logarithms.

Enlarging \(E\) gives \(H_{E'}^{-1}H_E^2H_{E'}^{-1}\le I\).
For (7), with \(b=H_{aE}^{-1}a\) one has \(LL^*=I-H_{aE}^{-2}+bb^*\), so \(J(L)\le J(a)+O(1)\).
Decreasing increments allow a common finite list for finitely many small increments.
Telescoping preserves the finite supremum when passing from \(W\) to \(V\), and adjoining rational combinations costs zero in \(l\).
In particular (7) for \(BE=0\) on lists from \(W\) gives \(BV=0\).

The amenable radical quotient has trivial amenable radical by closure under extensions.
The [sofic determinant argument](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) and [Følner construction](../../claims/Yin_C_A2778_v1.md#coefficient-bounds-and-tests) bound \(J\) of integral relative inverses by the positive logarithm of the original matrix on the indicated kernels.
Right cosets preserve the trace.
The [graph equations of C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) clear fixed denominators and use only the given kernel letters, so [both tail bounds](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) are uniform for each expression under either hypothesis.
The column projection update works also for zero residual columns.
From \(MA=p_{\mathrm{ran}\,M}\) one gets \(M^\dagger=M^\dagger MA=q_0 A\), giving entries in \(D\).

For \(H=a^*a\), inclusion \(HV\subset H^\dagger V\) and the bound on \(J((H^\dagger)^2)\) in the reverse comparison give equal finite suprema.
Each element of \(H^\dagger V\) therefore has arbitrarily small increment over \(HV\subset V\), proving the inverse step.
Conjugation preserves kernel expressions.
The common injective left factor used to separate cosets need only lie in the ambient kernel algebra.
It bounds the coefficients for Fourier orthogonality before any action on classes, so directness requires no faithful action on \(V\).

### Spectral projections and support

For \(M=EL\) with \(L\) uniformly bounded, the low compression of \(MM^*\) is bounded by the corresponding compression of \(\|L\|^2EE^*\).
Each singular value \(u\) contributes at most \(1/2\) to the integral of \(e^{-2s}u^2\mathbf1_{u\le e^s}\) on \(s\ge0\).
Thus the integrated trace norm of \(q-pqp\) is \(O(\sqrt{J(M)})=o(\Lambda)\).
This proves functional domination.
Adjoining an error \(N\) with \(l(N)=0\) preserves mass, hence preserves the dominating functional and gives representative independence in both directions.
For (8) the factor \(e^s E^\dagger p_s(E)\) is contractive, so the count for \(a_0p_s(E)\) above \(e^{-s/2}\) is bounded by the count for \(a_0E\) above \(e^{s/2}\).
The remaining squared singular values contribute at most \(a e^{-s}\) at each level.
Division by \(\Lambda\) gives zero in the ultralimit.

Taking \(n\) diagonal copies of a column list and selecting entries gives \(r(U)\le n r(V)\).
The increasing functionals converge in norm since each positive difference has norm equal to its mass.
Translation permutes the lists in \(U\), giving invariance of the limit.
Diagonal copies of a single row containing all entries give (9).
If a projection of zero functional value fixes a column with entries in \(U\), its high left projections lie under that projection on choosing the projected representative, so the column vanishes in classes.

For the common quotient I checked BKKO17, published edition, [Definition 2.1, boundary existence and Proposition 2.3, pp. 39–40](../../literature/pdf/BKKO17--published.pdf#page=5), [Proposition 2.8, p. 42](../../literature/pdf/BKKO17--published.pdf#page=8) and [Theorem 4.1, p. 49](../../literature/pdf/BKKO17--published.pdf#page=15).
I accept the stated boundary facts for discrete groups without rechecking their underlying sources.
Theorem 4.1 supplies the support argument, while the extension to kernel coefficients is proved locally.
For positive mass, after normalization and state extension, word lifts realize the whole quotient orbit of the boundary measure and preserve the restriction to \(\mathcal M\).
The orbit closure of that measure contains every point mass by Proposition 2.3.
Weak-star compactness gives an extension evaluating at a point \(z\) moved by \(t\), possible by Proposition 2.8.
The diagonal algebra commutes with the kernel and acts by evaluation on either side in this state.
Separating \(z\) and \(t^{-1}z\) proves (10).

For varying groups, a finite conjugacy class would generate a normal subgroup with center of finite index, hence an amenable subgroup.
Arbitrarily many distinct conjugates of each nonidentity label survive in the algebraic ultraproduct.
The row densities are integrable by the full \(J\) bound.
Truncation and finite Fourier approximation give trace norm error \(1/j\), including for uncountable groups.
Choosing conjugates outside the inverse quotient support kills the polynomial pairing.
The error is at most \(\|c\|/j\), and invariance leaves at most \(\|c\|(r(U)-l(E))\) for the limit functional.
This argument uses the freedom to choose translations after choosing the row.

### Splitting and consequences

Common right multiplication preserves annihilating rows by invariance of \(V\).
Choosing \(a_i\ne0\) ensures that the commutator row loses entry \(i\) and gains no new support.
A collision \(sbt=s'bt'\) for different pairs requires \(b(tt'^{-1})b^{-1}=s^{-1}s'\) with both elements nonidentity.
The excluded cosets and their finitely many right translates have infinite-index subgroups.
I checked [LS08, Theorem 1.1, p. 341](../../literature/pdf/LS08.pdf#page=1) as attribution for arbitrary groups.
The local convex hull proof also works since every orbit in the coset representation is infinite and a covering would keep the specified pairing at least one.
For the trivial quotient there are no collisions.

Splitting the shorter row and summing over \(s\) gives (11) since \(h a_{i,t}y\in V\).
For each finite row \(E\) from \(\mathcal R z\), choose one lift \(w\) avoiding all exclusions for the finitely many parts used in that row.
Multiplying \(a_iwE=0\) by \(D_0^\dagger\) yields \(Q_0LwE=0\).
Equation (8) applies to the bounded multiplier \(Q_0Lw\), even when \(D_0^\dagger\) is unbounded.
Invariance and the norm deficit \(r(U)-l(E)\) give \(\varphi_U(L^*Q_0L)=0\).
Off-diagonal terms vanish by (10), as equality on an ultrafilter set suffices for each functional.
Diagonal terms give the summed value of \(Q_0\).
Its entries preserve \(U\), so (9) applied to \(Q_0 e_s u\) for \(u\in U\) gives \(d_{i,s}u=0\).
The range projection of \((d_{k,t})_k\) now kills \(U\) but fixes \(z\in U\).
This closes the induction.
The resulting stack \(R\) uses only kernel letters after removing the lifts on the left.
Since \(Rv=0\) in classes and \(J(R^\dagger)\) is uniformly bounded, \(R^\dagger Rv=0\) there.
The inclusion \(\ker R\subseteq\ker B\) gives \((I-R^\dagger R)v=(I-R^\dagger R)\pi v=0\) by (5), contradicting \(l(v)=1\).

At \(K=2\), (4) absorbs exactly one copy of the input cost in the commutator decomposition.
Telescoping is uniform for the fixed list, and the arbitrary case uses the supremum over \(G\).
For selected columns \(Bx\) is contractive and \(\pi x=0\).
Only the comparison with the full inverse for a single column needs [C1311 minimality](../../claims/Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure) and [C1312 (1)](../../claims/Yin_C_A1312_v1.md#rows-columns-and-parts), whose integrated absolute tail error bounds every truncated difference.
The second absorption uses \(XB=I-\pi\).
The factors \(BP^{-1},\pi P^{-1},Px\) are contractions and \(P^{-1}\) adds only singular values one on the kernel.
This proves the final comparison in (3) by factoring through \(PgP^{-1}\) and using the boundedness of \(P\) for the converse.
Adjoints give the row versions.
Monotone convergence and commuting suprema give the endpoints of (2) and (3), with the individual generator taken in the symmetric marking.

The [slice estimate](../../claims/Yin_C_A1309_v2.md#uniform-estimate-using-the-matrix-equation) and [gap test](../../claims/Yin_C_A2781_v1.md#minimal-failures) are comparisons only.
The [C1114 scalar tail](../../claims/Yin_C_A1114_v1.md#statement) has divergent integral and rules out an unrestricted bound.
At bounded sizes and coefficient sum the original positive logarithm is bounded, so the inverse cost detects precisely unbounded omitted-zero loss.
The result gives neither fixed short words for arbitrary varying markings nor a torsion-free lower bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2915 v1 statement](../../claims/Yin_C_A2915_v1.md#statement) | All hypotheses, both choices of translations, (1)–(3), row and column assertions, endpoints and detection consequences. |
| [Finding](#finding) | [C2915 v1 argument](../../claims/Yin_C_A2915_v1.md#argument) | Whole proof, including full logarithms, module invariance, projection functionals, both support arguments, splitting, cutoff comparisons and applicability of the cited inputs. |

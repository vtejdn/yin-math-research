---
author: Yin
---

# Independent review of the transfer of rank jumps to point stabilizers

## Finding

At 2026-12-16T17:15 UTC I independently reviewed the full [C811 v1 candidate](../../claims/Yin_C_A0811_v1.md#decision-initial) for Yin at Git blob `02bc5e1e5ec40cae91558cb8a817699c4117d43c`.
I worked in an isolated agent context outside proof development and repair.
I read the statement, argument and relevant mathematical inputs and reported my initial findings before consulting the assessment or previous project reviews.
I then checked the selected inputs, including the applicable portions of [R761](Yin_R_A0761_v1.md#finding) and [R762](Yin_R_A0762_v1.md#finding).

The proof establishes all three transfers, the size of the transferred jump, the equivalence for the directed family and the conditional consequences.
The conclusion about [A0003](../../tasks/Yin_T_A0003_v3.md#contract) is equality of the actual division and regular closures for the indicated finitely generated groups, as in [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected).
This review covers no unconditional resolution of a Task.

### The two uses of the window

Each block of \(J_{SF}B_F\) coming from a term \(w\) on column \(c\) has word \(g_b(g_b^{-1}wg_c)=wg_c\) before any group relations.
Thus identifying row indices at the original tuple costs no relation at the substituted tuple, even for terms cancelling only at the original tuple.
The matrix \(B\) on the new letters retains the individual scalar coefficients.
The kernel of \(J_F\) on \(\ker B_F\) is exactly \(\ker W_F\).
Polar decomposition of this restriction therefore gives \(d_t\) as its closed image dimension with the sum trace, including when its image is not closed.
The formal identity places that image in \(\ker X(t)\), proving (5).

At \(s\), the lifted range of the window lies in the global closed range and in the output cosets.
Compressing the resulting projection inequality gives the first estimate of (6), with one copy of the global range trace for each output coset by right translation.
Also \(p_F\) over \(K\) remains the kernel projection after extension to \(\Gamma\) by the decomposition over right cosets of \(K\).
An off-diagonal trace in \(J_Fp_FJ_F^*\) vanishes since \(g_d^{-1}g_c\notin K\) for distinct input cosets.
The positive product has trace \(\nu_K(B_F)\), support of trace \(d_s\) and norm at most \(|F|\) since \(J_FJ_F^*=|F|I_n\).
This recovers [C418, (9)](../../claims/Yin_C_A0418_v1.md#one-window-on-all-central-cuts) on the scalar cut without requiring normality.

The [Følner sum](../../claims/Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) for \(S\subset\Gamma\) bounds the outer boundary and splits over the finitely many occupied \(\Gamma\)-orbits.
One orbit suffices, with stabilizer \(\Gamma\cap G_x\).
The defect \(n-\operatorname{rk}_sX-d_s\) lies between zero and \(n|SF\setminus F|/|F|\).
In the discrete case the defect belongs to the same additive group as the original ranks, including \(1\), so it vanishes for a sufficiently small boundary.
The window and point can otherwise depend on the tolerance, but are fixed through the entire sequence.

### Sequence limits and covers

For \(c\) above the uniform squared norm bound, the powers of \(1-Y^*Y/c\) decrease to the kernel projection.
Their traces at any fixed power converge by expansion into finitely many word traces.
Taking the lower limit of the resulting rank lower bounds and then the supremum over powers gives [C772, (4)](../../claims/Yin_C_A0772_v1.md#integer-ranks-before-imposing-the-relation) without integrality.
In (7) the \(W_F\) contribution consequently has nonpositive upper limit.
The loss in (3) is at most the window defect.
Substituting the fixed words preserves all the required trace tests and the small ranks of true relations, or the marked word tests and any torsion-free restriction.
This excludes every positive upper jump under the corresponding stabilizer hypothesis, while the same moment bound excludes lower jumps.

The fixed column count of \(T\) converts [C809, (3)](../../claims/Yin_C_A0809_v1.md#statement) into a lower bound on the upper rank jump of \(13\limsup_i\delta_i/16\) by taking a subsequence approaching that upper limit of \(\delta_i\).
The constant improvements transfer under their own hypotheses.
With \(\delta_i\to0\) the basic bound alone need not furnish a positive jump.
I used the original-letter estimate checked in R761 only for this application.

For a cover, all negative word tests at the limit persist by the quotient map.
Choosing one sufficiently high moment for each required strict lower bound on \(X,W_F\) thus costs finitely many positive relators.
The subgroup on the substituted words still covers the marked stabilizer subgroup and is torsion-free.
The substituted enumerable list enforces its upper bound on \(B\).
Together the three errors below \(\varepsilon/3\) give the strict upper bound in (1), and the test for \(X\) gives the lower bound.
No algorithm selecting a moment from complex coefficients is required.

Normal closure and extraction of positive roots admit finite derivations enumerable from the relator list.
Every torsion-free quotient satisfying the list kills all these deductions, giving both minimality and directedness.
Conversely, above the proposed stage \(L_0\), an intermediate kernel violating the upper bound supplies a finite moment test forcing rank strictly greater than \(\operatorname{rk}_s X+\varepsilon/2\).
Adjoining its positive tests to the enlarged list and taking root closure stays inside that kernel.
The negative tests therefore survive and the resulting enumerable stage contradicts the tail bound.
This handles even nonenumerable intermediate kernels.

### Sources and conditional conclusions

I checked [Chiodo, arXiv:1107.1489v4, pp. 3–5](../../literature/pdf/Chi14--arxiv-v4.pdf#page=5), including the universal quotient in Proposition 3.8.
In the search in Lemma 3.6 only a positive exponent witnesses torsion, since the convention in §2.1 includes zero in \(\mathbb N\).
C811 already requires positive powers.
I accept [Theorem 3.9, p. 6](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) for a single finitely presented torsion-free overgroup of copies of all the stages.
I checked the free product construction and the preservation of the set of torsion orders in Theorem 2.2, without reauditing the underlying embedding theorem.
Every stage has finitely many generators and an enumerable list of relators, which suffices even when the presentation is infinite.

The right coset decomposition identifies the ranks at each stage with those in this overgroup.
Under [the finitely presented assertion](../../tasks/Yin_T_A0004_v2.md#contract), each stage rank is integral and hence so is the limit.
For a recursively presentable marked subgroup, enumerating derivable relations on fixed representative words gives \(E=N\).
Each finite tuple in a directed union occurs in one member, and passage to subgroups preserves the same tuple tests.
These facts and the three action implications justify iteration at every stage.

For the closure implication of [C810](../../claims/Yin_C_A0810_v1.md#locality-and-the-finitely-presented-assertion), [C399 v4, (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) at the identity expresses the trace of a projection over the regular closure as a difference of group ring nullities by projecting a finite system and subtracting the auxiliary kernel.
Both supports of a nonzero scalar then have positive integral trace at most one, so both are the identity.
Relative inversion is thus ordinary inversion away from zero and the closures coincide.
I reused the [JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions), GAFA 29, pp. 476–481, Propositions 3.2 and 3.4, for relative inverses and the construction of the regular closure, without reauditing those proofs.
I found no unresolved source dependency for these conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0811_v1.md#decision-initial) | Exact statement, argument and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0811_v1.md#statement) | Both fields, all three transfers, quantitative and discrete cases, directed criterion and conditional consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0811_v1.md#argument) | Entire argument from the formal identity through (5)–(7), admissibility, intermediate kernels, iteration and closure equality. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Følner convention and choice of one orbit after restriction. |
| [Finding](#finding) | [C418](../../claims/Yin_C_A0418_v1.md#decision-reviewed-exact-windows) | Scalar trace case of (9) on the original cosets. |
| [Finding](#finding) | [C772](../../claims/Yin_C_A0772_v1.md#integer-ranks-before-imposing-the-relation) | Fixed moment bounds and lower semicontinuity in (4). |
| [Finding](#finding) | [Chiodo](../../literature/pdf/Chi14--arxiv-v4.pdf#page=5) | Proposition 3.8 and Theorem 3.9 on pp. 5–6 for the quotient and common ambient group. |
| [Finding](#finding) | [C810](../../claims/Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit) | The local implication from integral ranks to equality of closures and the division ring conclusion. |
| [Finding](#finding) | [C809](../../claims/Yin_C_A0809_v1.md#decision-reviewed-original-letters) | Application to the original-letter jump in (3), including when the bound is positive. |

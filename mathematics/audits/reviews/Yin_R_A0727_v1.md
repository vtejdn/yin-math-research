---
author: Yin
---

# Independent review of the radical of the division closure

## Finding

At 2026-12-16T12:20 UTC I independently reviewed for Yin the [C775 v1 candidate](../../claims/Yin_C_A0775_v1.md#decision-initial) at Git blob `10ef4e1767bc926a625c776ca4fc72ed35f8d2a4`.
I worked in a separate context and took no part in developing or repairing the argument.
I examined the fixed statement, proof, necessary mathematical inputs and [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) without development dialogue, drafts or defenses.
I formed and reported my initial finding before consulting prior reviews of the inputs.

The [argument](../../claims/Yin_C_A0775_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0775_v1.md#statement) in full, including the weaker denominator hypothesis in (3).
I found no unresolved mathematical dependency at this scope.
The result leaves open whether a finitely generated torsion-free group with finite rank denominator can have nonzero radical, and makes no decision on complete deletion for all torsion-free groups.

### The quotient and the complementary support

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) and [C412](../../claims/Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers) with [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks).
The finite equations describing a projection image still work after cutting every coordinate by the same central projection.
Subtracting the dimension of the auxiliary kernel therefore gives both the scalar trace group and, on the individual blocks, the rank vectors needed to span all coordinates.
Each nonzero principal right ideal contains a projection of smallest positive trace generating a minimal right ideal.
Splitting off these ideals terminates by the scalar gap.
The normalized rank on block \(i\) has step \(1/n_i\), since matrix units identify its \(n_i\) elementary summands.
For simultaneous polynomial compression, the unnormalized rank loss on a block is at most the trace of the intersection of the trial kernel with the initial support of the desired partial isometry.
This trace is bounded by the squared \(L^2\) approximation error, while a positive rank loss costs at least \(\tau_G(e_i)/n_i\).
There are finitely many blocks, and the approximation only involves bounded operators, even for an affiliated input.

For each pair of coordinates the spanning list has a nonzero difference somewhere, so the proposed polynomial in \(N\) is nonzero.
Once \(B\) separates the coordinates, a sufficiently large \(m\) preserves all strict comparisons for \(A\) in \(A^{\oplus m}\oplus B\) and breaks all ties.
The [Schur recursion](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) checked in [R38](Yin_R_A0038_v1.md#whole-argument-finding) works with constant group-ring coefficients at every actual inverse gate.
The pivot contributes exactly \(k\) on every cut, so a square matrix invertible on \(q\) has full rank everywhere.
Every leading set of columns then has an invertible Gram matrix by positive definiteness and finiteness.
Each successive scalar Schur complement is a unit because the two adjacent leading blocks are units, giving the inverse over \(D\) by [C132](../../claims/Yin_C_A0132_v1.md#argument).
Thus any lift to \(D\) of a square matrix over \(qD\) invertible in \(qU_G\) can be inverted before cutting, without assuming \(q\in D\).

In the [C420 construction](../../claims/Yin_C_A0420_v1.md#separating-points-by-ranks), the row compression has initial projection \(P\) below that of \(L\) by kernel inclusion.
Consequently \(L(1-P)\) has initial projection \(\operatorname{rp}(L)-P\), also for \(a=0\).
After integral amplification the remaining positive ranks are at least one.
The two scalar compressions give both supports \(1-e_i\) by faithfulness.
The ordered products thus have the stated supports, including the empty product in \(v_i\) and \(t=0\) for a single block.
Normalizing the \(v_i v_i^*\) in the ring with unit \(q\) recovers each selected identity.
For \(m=n_i r_i(b)>0\), the compressed \(W\) has initial projection \(e_i I_m\) and left support equal to that of \(L\) by inclusion and equality of traces.
The added \(q-e_i\) makes its Gram matrix invertible on the entire cut.
This recovers the left supports and relative inverses in \(qD\), hence the cuts of all finite expressions defining \(R\).

For \(b\) in the kernel every \(1-yb\) is a unit by the rank test.
A maximal left ideal omitting \(b\) would contain such a unit.
The opposite inclusion follows by pulling back maximal left ideals from the semisimple quotient.
The function \(s\mapsto s/(1+s)\) on \(t^*t\) preserves support and gives the bounded witness in the kernel.
Even when \(p\) lies outside \(R\), the image \(pR\) is a quotient of \(R\).
Thus \(pD=pR\) forces \(p x_G=0\), which is exactly \(pc=0\).
Conversely \(p\le q\) permits a further cut of the surjection.
If \(c\ne0\), membership in \(D\) would put \(c\) in the radical and force \(1-c\) to be a unit.

### Transfer through a coamenable subgroup

Subgroup inclusion preserves the trace, supports and relative inverses and reflects units by the right coset decomposition.
In particular \(d(H)\mid d(G)\) for finite \(d(G)\).
The finite joins of the conjugates of \(c_H\) lie in \(R_G\) and have only finitely many traces.
Adjoining any further conjugate to a maximal-trace join leaves it unchanged.
The resulting invariant join is central, and the sum of the corresponding positive conjugates has precisely that support.
This sum fills the complement of \(p\) in the inverse formula, since the kernel of a sum of positive terms is the intersection of their kernels.

I checked the [coset comparison and lifting](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) with [R166](Yin_R_A0166_v1.md#coamenable-subgroups).
The cosets used for the finite windows are left cosets.
Their trace calculation uses right translations, and it bounds the kernel on \(F\) and the image on \(SF\) separately.
The lifted columns applied to \(\delta_e\) and translated on the right by \(H\) span the embedded window kernel after closure.
Separation gives \(YV_F=0\), so the trace loss in the global kernel is between zero and
\[
          \operatorname{rk}_G(Y)\bigl(|SF|/|F|-1\bigr).
\]
The Følner property gives a window with loss below \(1/d(G)\), so the trace gap and inclusion give exact equality of the two projections.
Only the finite set \(S\) from the entries of \(Y\) must be controlled, with no countability requirement.
Only now is \(p\) applied.
It commutes with \(g_u\) and satisfies \(p q_H=p\), so the \(q_H D_H\) representatives suffice even when \(p\) does not preserve single cosets.
On affiliated modules the first coordinate of the Schur kernel has inverse column \(\binom{1}{-Q^{-1}C}\) on \(\ker a\).
Thus \(WW^*\) fills precisely the missing support of \(pa^*a\) and the displayed inverse recovers the cut kernel.
This proves \(pD_G=pR_G\), including the trivial zero cut, and gives \(c_G\le z_G(c_H)\).

For the reverse transfer, centrality of \(q_H\) identifies its action on every coset with the same \(H\)-projection.
An input supported on \(F\) has its entire output on \(SF\).
Thus full column rank on \(q_H\) passes to every window, and the subgroup minimum test gives rank \(n|F|\) there.
Letting \(|SF|/|F|\) approach one in the upper estimate in (8) forces rank \(n\) globally, without any trace gap for \(G\).
Schur elimination extends this to \(D_G\).
Testing \(1-ya\) gives (3), with the reverse inclusion on \(D_H\) using reflection of units.
When \(d(G)\) is finite the support of \(x_H\) gives the reverse inequality in (2).
Normality preserves the strict-minimum condition by permutation of the normalized ranks.
The finite-index comparison follows through the normal core, so for a commensurated subgroup one can apply it inside \(H\) and \(gHg^{-1}\) separately, even at infinite \(d(G)\).

### Fourier support, overgroups and the finite-rank equation

Centrality and square summability exclude every infinite conjugacy class from the Fourier support.
Equality in (2) places each coefficient in the indicated subgroup support.
Finite support would put \(c_G\) in the group ring and force it to vanish.
A nonzero proper projection has a nonidentity coefficient, giving the stated finite-index centralizer.
For torsion-free \(G\) the corresponding \(h\) has infinite order, so the null set of any nonzero Laurent polynomial on the circle gives zero kernel.
In the factorization \(f=t^j(a+tg)\), the constant \(a\) is a central unit and \(a^{-1}xg(x)\) belongs to the radical.
The second factor is therefore a unit globally and \(x\) is a unit on \(c\).
The nonzero cut and commuting evaluations give an injective field map.
The pencil has Schur complement \(x-\lambda\), a unit away from zero.
At zero the first-coordinate isomorphism preserves dimension after every central cut by polar decomposition, giving center-valued dimension \(1-c\).
Pairing with the central \(h^{-1}\) kills the identity term and gives the minus sign in (5).

I checked the two presentation ranges and the intersection in [C746](../../claims/Yin_C_A0746_v1.md#statement) with [R697](Yin_R_A0697_v1.md#finding).
The same embedding preserves the finite denominator through the free quotients and final free product, and the single block gives \(D_P=R_P\).
The filtration comparison yields \(D_P\cap U_G=R_G\) since both regular rings are rank closed.
Thus \(x_G^\dagger\) is available in \(D_P\).
The identities \(j=c_G j=j c_G\) for \(j\in J_G\) give one inclusion on each side of (6), and the two products of \(x_G\) with its relative inverse give the others.
Equivariance extends through each inverse gate by substituting \(a^{-1}v\).
Left linearity and \(r(1)=1\) give \(r(c_G)\in x_G D_G\subseteq J_G\) and \(x_G(1-r(c_G))=0\), forcing \(x_G=0\).
Conversely the first diagonal corner on each semisimple block gives a vector-space retraction which extends by matrix units to the required left module map.

The [C131 v1 decision](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) selected [self-review](Yin_R_A0165_v1.md#group-algebra-criterion).
I checked its equivalence with the later [independent verification](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The [epicity and dominion assertions](../literature/JZ19/Yin_U001.md#epic-rank-linearization) identify the balanced tensor equalizer with \(R_G\).
Generator differences telescope for all words, and clearing both outer legs for the same \(u\) gives the stated commutator sign after negating the tuple.
Conversely finite-rank tensors in two \(L^2\) legs permit outer cancellation after balancing.
This covers unbounded inputs and all finite markings.
In the failure case \(q_G\) lies in \(R_G\setminus D_G\).
In [C174](../../claims/Yin_C_A0174_v1.md#statement), checked with [R176](Yin_R_A0176_v1.md#angular-contractivity), a constant graph lift would recover \(q_G\) in \(D_G\) from its graph projection.
For a nonconstant lift the first varying term confines limiting good directions to the inverse image of a closed semicircle under a positive power map, giving the upper bound \(1/2\).
The Cayley transform of the accretive resolvent compression is contractive on the open right half-plane.
Countably many exceptional parameters have zero angular measure on every circle of positive radius, so the matching lower bound holds at every such radius.

### Source coverage

I found the source coverage adequate for these uses.
I checked the definitions on pp. 1–2, [Theorem 1(a)–(b)](../../literature/pdf/CD93--second.pdf#page=3) and [Corollary 2](../../literature/pdf/CD93--second.pdf#page=5) of Camps and Dicks, second edition.
An element of \(D_G\) invertible in \(R_G\) is an affiliated unit, so its inverse belongs to \(D_G\).
This verifies their local homomorphism hypothesis for the attribution of abstract semilocality.
The proof of (1) derives the quotient directly.
The [C269 comparison](../../claims/Yin_C_A0269_v1.md#fullness-gives-a-finite-intersection) uses norm approximation to produce a unit in the ideal of \(D_G\) generated by an element of \(D_G\) full in the reduced group algebra.
Membership of \(x_G\) in the reduced group algebra remains unspecified.
I used the existing source inspections for the earlier results at their stated scopes, without a new audit of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0775_v1.md#decision-initial) | Exact initial decision, all assertions, reasoning, dependencies and comparisons. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0775_v1.md#statement) | All four parts, (1)–(6), both denominator regimes, the field, pencil, retraction and application to A0003. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0775_v1.md#argument) | Whole proof including (7)–(8), both rank transfers, all cuts and the two angular bounds. |
| [Finding](#finding) | [Trace group and modules](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Subgroup embeddings, scalar gaps, affiliated supports, semisimplicity and module splitting. |
| [Finding](#finding) | [Block ranks](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Normalization, spanning, simultaneous row and column compression and support recovery. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Schur recursion at actual inverse gates with constant coefficients. |
| [Finding](#finding) | [Gram elimination](../../claims/Yin_C_A0132_v1.md#argument) | Inverses of square affiliated units over the scalar division closure. |
| [Finding](#finding) | [Embedding](../../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding) | Countable and recursively presented cases with the actual intersection in part 4. |
| [Finding](#finding) | [Equation](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Both directions on a finite marking, with existential fraction and finite-rank witnesses for the same affiliated input. |
| [Finding](#finding) | [Angular test](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) | Upper limiting probability and attainment for the graph of an input in the regular closure outside the division closure. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_A0420_v1.md#separating-points-by-ranks) | Removing the minimum by a Gram projection and compressing the remaining ranks. |
| [Finding](#finding) | [Coset matrices](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) | Trace comparison and lifting columns with no normality hypothesis, rechecked at arbitrary cardinality. |
| [Finding](#finding) | [Semilocality](../literature/CD93/readme.md#yin) | The second edition's definition of local homomorphism, Theorem 1 and Corollary 2 for attribution. |
| [Finding](#finding) | [Full elements](../../claims/Yin_C_A0269_v1.md#fullness-gives-a-finite-intersection) | Exclusion of full elements of the reduced group algebra from the radical. |
| [Finding](#finding) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Exact scope of the reduction at finite denominator, without a completion assessment. |

---
author: Yin
---

# Independent review of ordered subgroup elimination in C2782

## Finding

At 2026-12-31T17:45 UTC an isolated agent outside proof development reviewed the entire [statement](../../claims/Yin_C_A2782_v1.md#statement) and [argument](../../claims/Yin_C_A2782_v1.md#argument) for Yin.
The initial inputs were the fixed mathematics, the specified supporting passages and the Task contract.
The reviewer received no development discussion, author defense or prior review finding.

The argument establishes (2) and (3), including arbitrary finite trial width, a possibly unrestricted last subgroup and the logarithmic absorption under the additional index hypothesis on that subgroup.
The proof uses the earlier results at the interfaces below.
The review does not certify their full proofs or settle either lower-bound question of A0006 v2 for general groups.

### The covering estimate

In C1928 (5), a term surviving the expansion of the product of the list projections would have a fixed slot from each list.
The difference for the resulting pair kills that term.
Thus (6) costs only the two list errors, bounded here by zero and \(D_s(X-Y)\).
For a pair with empty intersection the two upper right Fourier supports in (7) are disjoint.
For a nonempty pair their intersection is the inverse image of \(F_I\) under deletion of the other lamp coordinates.
In both cases the two Fourier restrictions commute, so their centered spaces are orthogonal over the intersection and C1931 (3) applies.
Compressing the first correction to the upper right corner gives zero in the empty case and a translated affiliated element in the second case, by bounded cutoffs as in C2066 (4).

For each factor removed from \(R\Lambda X\), the expression \(V\) with that factor omitted has no lamps of that index.
Each acting label in \(F_I\) sends the base site of at least one covering coset to its target site.
The corresponding two-sided lamp translation fixes the group element even when other lamps are present, giving \(RV_0=0\).
The commuting involutions give \(R^2=2^h R\), hence \(V=2^{-h}R(V-V_0)\).
The finite sum bound controls this expression at the same scale.
For an empty cover all pair intersections were empty, so the estimate already controls \(X\).

For a nonempty cover let \(N=2^h\).
Off the covering union each label gives \(N\) distinct translates, and distinct original labels have distinct projections to \(G\).
On the union the alternating sum vanishes.
This proves the squared norm identity C1931 (11) in every matrix amplification.
For distinct subsets of the covering lamps the stabilizer of the difference of the base configurations is exactly \(L\).
Consequently the overlap in (12) is \(\|E_L p\|_2^2\) with the full matrix expectation.
Neither argument requires commutativity of \(L\).

With normalized matrix trace the variation in (14) allows the negative sign of the whole matrix difference as direction, a contraction over \(L\).
The trace remainder is bounded independently of matrix size since the resolvent-weighted positive form is a contraction.
For the cut \(p\) above one, \(p\le 2f(Z^*Z)\) gives the overlap bound \(2\epsilon\,\tau p+O(\sqrt\delta)\).
In the join of the other translated cuts, the trace of the squared difference between their sum and its support is bounded by the sum of their pairwise overlaps.
Adjoining the high cut of \(RZ=(RX)b\) costs at most \(D_1(RX)\).
On the complement \(Z\) has norm at most \(N\), so the compression into the cut above \(2N\) has norm at most \(1/2\).
This yields (16) with constants depending only on \(N\).
The bounded Fourier correction remains in the list space after right multiplication by \(b^{-1}\).
The tangent estimate thus absorbs \(C_N\epsilon\,\tau f(Z^*Z)\) for fixed small \(\epsilon\), and (14) controls the penalty term in the final square completion.
Taking \(\delta\) to zero before undoing normalization leaves the same multiplicative constant.
Large right cutoffs change the two tests by at most the discarded rank and \(N\) times that rank.
Zero padding and compression therefore work for all finite rectangles.
For zero error, C1931 (8) gives coordinatewise closedness in measure, enough for each fixed rectangle.
For positive error the infimum suffices after doubling the constant.
The correction may depend on the scale while the constant and covering list stay fixed.

### Elimination and the ambient kernel

The finite-index expansion follows by applying C1931 (8) to differences of bounded cutoffs.
The expansion matrix \(F\) has norm at most \(\sqrt j\) and sends \(\ker(AF)\) into \(\ker A\).
Restriction of the cosets modulo \(H_1\cap H_h\cap P\) to \(H\cap H_h\) gives the index bound for the smaller subgroup.
Each nonempty pair intersection thus splits into at most \(d\) translates of \(H\cap H_h\cap P\).
Enlargement to translates of \(L=H\cap P\) stays inside the same \(u_iH\), so each column block of \(J\) has one nonzero block.
This realizes the entire covering correction as \(WJy\).

For a stack \(E\) of \(r\) blocks over \(H\), its polar column \(C\) gives \(\|WC\|^2\le r\) and \(E_H(C^*W^*WC)=s(|E|)\) by disappearance of the cross terms.
On a nonzero spectral cut of \(|E|\) for \((v,M]\) with \(0<v<M\), the compression of this Gram matrix has mean one and norm at most \(r\).
At least \(1/(2r)\) of the trace of the interval lies above \(1/2\) for the compression.
Transporting this subspace by the inverse of \(|E|\) on the interval preserves its dimension and gives expansion by more than \(v/\sqrt2\) for \(WE\).
Letting \(M\) increase and integrating yields \(D_s(E)\le 4rD_s(WE)\), independently of the width.
The other error in (5) equals \(AZ-WE\).

In C1596 the row count of \(V^*\) is the column count \(a\) of \(J\).
With trivial normal subgroup in the locally indicable \(H\), the index bound is one, so exactly \(a\) copies suffice.
The join of the copied initial projections is \(S^\dagger S=Q\).
Its domination of the first projection gives \(VQ=V\) inside \(H\), hence also in \(G\).
The fold is injective on each conjugate of a factor and has free kernel as in C1596.
Any nontrivial finitely generated subgroup of the amalgam either has nontrivial image in \(H\) or is free, giving local indicability in both cases.
The bounded matrices \(S,D_0\) give positive forms of the type in C1597 (2) with identity weight.
Squaring the singular values doubles the negative logarithm, and the choice of endpoint in its distribution integral has no effect.
The integer parameters have size at most \(B^C\) in boundedly many formats, giving the asserted logarithmic cost.

Here \(y\) actually has coefficients in \(U_L\), so each copied product has the singular law of \(Vy=-(I-D_0D_0^\dagger)E\).
The copy step needs no comparison for more general products over the parent subgroup.
Cutting \(S^\dagger\) leaves norm at most \(1/t\) with rank loss at most \(b_S(t)\), giving (7).
The finite rule of C1596 uses only words in \(L\) and the original parameters.
The inverse graph equations put the output in the image of \(X^*\) and force its image under \(X\) to be the final projection of the input.
They have witnesses over \(U_L\) and determine the same output over \(U_G\).
Consequently the trial has only the two residuals in (8), and every ambient kernel column satisfies \(Qy=0\).
The graph system has bounded size and uses integer coefficients of at most polynomial growth since intermediate operations use separate variables.
Its choice precedes the trial, including the choice of \(y\).

On that kernel \(VQ=V\) implies \(D_0D_0^\dagger Jy=Jy\), so \(q_AU(I-q_{A'})=0\).
The remaining difference in the first block is \((I-D_0^\dagger D_0)x\), annihilated by \(D\).
This proves (9) without requiring \(q_{A'}Z'\) to retain any subgroup restriction.
Each use of the discarded part of \(D_0^\dagger\) costs at most \(b_{D_0}(t)\) in rank even after multiplication.
The retained map in the second term has norm at most \(\max(1,\|J\|/t)\), giving (10) for \(w\ge s\).
An empty cover omits the insertion and its test, and a zero first block can be deleted while retaining any later parent slots.

### Root and finite truncation

For \(A=W_0A_0\), kernel inclusion gives \(q_A=q_Aq_{A_0}\).
The same stack estimate followed by the inverse cut gives the root threshold \(s/t\), including the padded zero case.
Each elimination introduces one factor \(1/t\) in (8) and one in (10).
The inherited format and coefficient bounds allow a fixed power of \(B\) at each step, yielding (2) with exponent \(2l+1\).
Boundedly many left cosets in a block are handled by the same expansion and kernel identity as for \(F\).

Write \(\alpha=C\log B\) and \(\gamma=2l+2\).
The substituted output integral controls the desired height since
\[
 J_T(q_AZ)\le n\alpha+
      \gamma\int_0^T D_{\exp(\alpha+\gamma u)}(q_AZ)\,du .
\]
Indeed the missing initial interval costs at most \(n\alpha\), and \(\alpha+\gamma T\ge T\).
The input integral exceeds \(J_T(AZ)\) by at most \(m/2\) since only positive singular values contribute.
Each inverse count integrates to \(J_T(V^\dagger)\), with zero omitted.
These estimates include \(T=0\) and extend by monotone convergence to \(T=\infty\).
If \(K\) has a locally indicable subgroup of index at most \(j\), C1271 (3) bounds the negative of the omitted-zero logarithmic determinant of \(A_0\) from above.
Adding its positive logarithmic integral, at most its row count times \(\log^+\|A_0\|\), bounds \(J_\infty(A_0^\dagger)\) by \(C\log B\).
For two subgroups condition (1) is automatic with \(d=1\).

### Source scope

C2782 links to “Graph coordinates” in C837 for the graph construction.
The actual [inverse graph equations](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) are in “Systems on affiliated columns”, lines 175–186.
This is a locator issue only, since C2782 also states the equations and their justification.
The review checked the specified local inputs and their applicability.
It did not audit external sources or the full dependency chain of the earlier results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2782 statement](../../claims/Yin_C_A2782_v1.md#statement) | All hypotheses, uniformity, estimates and special cases. |
| [Finding](#finding) | [C2782 argument](../../claims/Yin_C_A2782_v1.md#argument) | Whole proof of (2) and (3) and the root assertion. |
| [Finding](#finding) | [C2066 single lamp](../../claims/Yin_C_A2066_v1.md#one-independent-lamp-and-arbitrary-coefficients) | Correction in (4) and its proof. |
| [Finding](#finding) | [C2066 cover](../../claims/Yin_C_A2066_v1.md#an-auxiliary-cover) | Removal of tuple factors through (10). |
| [Finding](#finding) | [C1928 comparisons](../../claims/Yin_C_A1928_v1.md#elementary-scale-comparisons) | (3) and the tail argument. |
| [Finding](#finding) | [C1928 tuple differences](../../claims/Yin_C_A1928_v1.md#one-independent-coordinate-per-tuple-and-list) | (4)–(8), including empty pairs. |
| [Finding](#finding) | [C1931 conditional cancellation](../../claims/Yin_C_A1931_v1.md#a-choice-for-conditional-cancellation) | (3) for the two corner algebras and matrix trace. |
| [Finding](#finding) | [C1931 coefficients](../../claims/Yin_C_A1931_v1.md#coefficient-recovery-on-one-finite-list-of-d-cosets) | (8) and closedness. |
| [Finding](#finding) | [C1931 differences](../../claims/Yin_C_A1931_v1.md#the-mixed-differences-and-their-common-right-action) | (11)–(12) for a single subgroup. |
| [Finding](#finding) | [C1931 single scale](../../claims/Yin_C_A1931_v1.md#a-bound-at-a-single-scale-for-the-union-of-cosets) | (13)–(16) and the final bound under amplification. |
| [Finding](#finding) | [C2770 separation](../../claims/Yin_C_A2770_v1.md#separating-cosets) | Proof of (7) for blocks of rows. |
| [Finding](#finding) | [C1596 statement](../../claims/Yin_C_A1596_v1.md#statement) | Copy count, initial support and finite expressions over the intersection. |
| [Finding](#finding) | [C1596 copies](../../claims/Yin_C_A1596_v1.md#central-ranks-and-copies) | Local indicability by the fold. |
| [Finding](#finding) | [C1597 statement](../../claims/Yin_C_A1597_v1.md#statement) | (2) on both positive forms. |
| [Finding](#finding) | [C837 graph equations](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverse witnesses and uniqueness on affiliated columns. |
| [Finding](#finding) | [C2517 v2 copies](../../claims/Yin_C_A2517_v2.md#recovering-one-equation-over-the-intersection) | Comparison with (9)–(11) for inputs over the intersection. |
| [Finding](#finding) | [C2517 v2 system](../../claims/Yin_C_A2517_v2.md#an-integral-system-and-the-counts) | Graph construction and trial in (12). |
| [Finding](#finding) | [C1271 statement](../../claims/Yin_C_A1271_v1.md#statement) | (3) for the bounded-format integral root. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison of scope only. |

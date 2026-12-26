---
author: Yin
---

# Independent review of central characters and finite subspaces

## Finding

At 2026-12-26T17:06 UTC I independently reviewed for Yin the entire [C1979 v1 candidate of 2026-12-26T17:02 UTC](../../claims/Yin_C_A1979_v1.md#decision-initial), unfiltered Git blob c74d85f6420a48551aa8d66172f2e88f4d3baa2a.
I worked in a separate agent context and took no part in developing the proof.
I formed my findings from the fixed statement and argument, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the pertinent mathematics of the direct inputs, without drafts, development discussion, defenses or prior verdicts on C1979.
I then checked the selected decisions and the scope of the corresponding independent findings for the ten dependencies.
I used those findings for the established inputs at the interfaces checked below, without repeating their full proofs or auditing the original literature anew.

**The argument proves the statement under its stated hypotheses.**
The repeated optimum uses the group trace and arbitrary finite repetitions.
It leaves single-copy attainment and the universal deletion question open.
The root implication is conditional, and the example separates the representation tests without exhibiting such a root.

### Input and output of the compression

Conjugating the amplified left translation by the diagonal unitary in the proof inserts \(\sigma(g)\), since \(\sigma(gh)\sigma(h)^*=\sigma(g)\).
The resulting normal representation preserves support projections.
On a central cut in \(M_A\) the trace after compression to \(V\) vanishes on each label outside \(A\).
On \(a\in A\) the factor is \(\dim(V)\chi(a)\), giving the stated positive shift of the character argument.
This computation extends by normality and works for each diagonal summand, with equal central traces of the initial and final projections by polar decomposition.

Let \(E,F\) denote the input and output subspace projections and \(p,q\) the twisted initial and final projections.
The positive contraction \(EpE\) kills the kernel of the restriction on \(E\), since the entire image of that restriction lies in \(F\).
Its support is therefore below the restricted initial projection.
The restricted final projection is below both \(F\) and \(q\), hence below \(FqF\).
Tracing these two inequalities on every cut gives exactly the factors \(n,n'\) in (1), including for rectangular matrices.
The trivial representation gives zero in \(W\), conjugation gives inverses and tensoring multiplies the upper bounds for the two expansion ratios.
The tolerances may be chosen so their product bound is strictly below \(1+\varepsilon\).
Each simultaneous central weight space of a finite-dimensional representation is invariant under the whole group.

### The comparison of measures

I checked the point ranks and the countable Boolean algebra against [R740](Yin_R_A0740_v1.md#finding) and the difference of nullities against [R351](Yin_R_A0351_v1.md#nilpotence-index).
The central rank partitions lie in \(M_A\) by hypothesis, so further expectation onto \(M_A\) leaves them unchanged.
For \(C\) with \(l\) rows the error in using \(f_{C_L}/n\) for the shifted rank is between zero and \(l(n'/n-1)\) almost everywhere.
Full support on \(X\) makes the essential norm of each difference of the corresponding continuous functions equal to its supremum norm.
The uniform limit \(F_\chi\) thus satisfies the same comparison against any \(\nu\) from (2) and takes only the essential values of \(f_C\).
Its sublevels at those values are clopen.
The countable choice of rank functions suffices because each central projection is a difference of two group-ring nullities by C409 (7) with both groups equal to \(H\).
Consequently their point values distinguish any two Boolean homomorphisms.

The steps from C790 covered by [R742](Yin_R_A0742_v1.md#finding) apply here directly to the given central subgroup.
In particular the increasing polynomial approximants to the range projection give continuous functions after expectation onto \(M_A\), so each sublevel has a closed representative.
The measure support \(Z_j\) agrees with that sublevel almost everywhere by second countability.
The projection for \(\{F_\chi\le c_j\}\) has measure support \(Z_j-\chi\).
Thus compatibility gives the required implication even at exceptional points.
Countability permits simultaneous evaluation for almost every \(t\), and invariance under the dense countable subgroup forces every nonconstant Fourier coefficient to vanish.
Translates of each positive-measure basic intersection with \(Z_j\) cover almost all of \(K\).
These steps require no action on the point ideals by finite-dimensional twists.

For \(t+\chi\in Z_j\setminus Z_{j-1}\), the preceding equality \(Z_{j-1}+s-t=Z_{j-1}\) excludes \(s+\chi\in Z_{j-1}\) for every \(y\in\operatorname{supp}\nu\) and compatible \(s\).
This yields \(F_\chi(y)\ge c_j\), also true at the first stage by minimality.
The integral upper bound \(F_\chi(x_t)=c_j\) forces equality everywhere on the support by continuity.
Translation by \(s-t\) consequently takes the dense orbit intersection with \(Z_j\) into \(Z_j\), using the preceding stage also on \(Z_{j-1}\).
The translated closed set has the same measure, and every nonempty relatively open subset of \(Z_j\) has positive measure.
This proves equality of the sets and completes the induction.
At \(\chi=0\) the rank equalities give \(\nu=\delta_{x_t}\).
The almost-everywhere conclusion passes through the stated law of \(x_t\).
Indeed the rank comparisons are closed in \(X\times\mathcal P(X)\) and the condition \(\nu\ne\delta_x\) is a countable union of closed sets in that compact metrizable product.
Projecting these compact intersections to \(X\) shows that the set where uniqueness fails is Borel.

By C1974 (1), (3) and its product argument, covered by [R1941](Yin_R_A1941_v1.md#finding), a minimizing probability carried by \(\overline{Y_x}\) exists and satisfies (2).
It must be \(\delta_x\), giving the full point rank and, after integration, (3) of C1979.
For a strict successor the C788 contraction formed from \(b\in P_w\setminus P_x\) belongs to \(D\) and has ranks one and zero at \(x,w\), respectively.
Using this contraction as the scalar input in C1974 gives \(T=I_k-bI_k Z\) with \(r_x(T)/k\) arbitrarily small and \(r_w(T)=k\), writing \(b\) for the contraction.
Zero rank at \(x\) would put all entries in \(P_x\subset P_w\).
The resulting ratios are unbounded with matrix size allowed to vary.

### Unbounded graphs and the root implication

I checked the finite systems in C158 v2 and the rectangular relative inverses in C398 against [R172 v2](Yin_R_A0172_v2.md#whole-finding) and [R340](Yin_R_A0340_v1.md#whole-finding).
Only the elementary matrix and module assertions of C398 are needed here.
The graph has dimension one on the input coordinate, with the auxiliary-only kernel removed, giving \(f_T-f_C=1\).
For unbounded \(u\) the graph projection is the bounded matrix
\[
   \frac{1}{1+|u|^2}
       \begin{pmatrix}1&\overline u\\ u&|u|^2\end{pmatrix}
\]
over \(M_A\).
The normal twist translates this matrix and preserves the closed coordinate image of the original kernel through its range projection.
Restriction of the input therefore puts both displayed coordinates in the translated graph, also after taking the closure.
This argument twists only bounded operators.

For the first two coordinate blocks \(J_1,J_2\) of the compressed kernel projection one obtains \(J_2=u'J_1\) on affiliated columns, \(P=J_1J_1^{[-1]}\) and \(Y=J_2J_1^{[-1]}=u'P\).
The first coordinate is injective on the graph.
Subtracting the auxiliary nullity and using the lower bound for \(C_L\) and upper bound for \(T_L\) gives
\[
 f_P=2n+f_{C_L}-f_{T_L}\ \ge\ n-(n'-n)\theta_\chi f_T.
\]
The row count of \(T\) controls the loss uniformly in the character.
For the row \(J\) listing the entries of \(P\), \(e=JJ^{[-1]}\) satisfies \(P\le eI_n\), hence \(nf_e\ge f_P\).
The corresponding row from \(Y\) times \(J^{[-1]}\) gives \(u'e\) in \(R\).
The rank error is at most \(\tau(1-e)\le\varepsilon\).
Under the two extra assumptions, the central support in C420 (2), covered by [R362](Yin_R_A0362_v1.md#central-rank-tests), belongs to \(M_A\) and dominates \(f_e\).
It must be one for \(\varepsilon<1\).
The finite row of conjugates then has full range and recovers \(u'\) by the same calculation, with \(-\chi\) giving the reverse inclusion in (5).

For the root the ratio \(v=u'u^{-1}\) is finite-valued and a constant value would be one by the nonzero trace.
That would fix every Fourier coefficient, contrary to the moved support, which is automatic if \(\chi(g)\ne1\).
For a nontrivial spectral projection \(q\) of \(v\), interpolation in the corner with unit \(e\) gives \(qe\in R\) because \(v\) is central and \(ve\in R\).
Its conditional dimension \(q f_e\) is zero on one set of positive measure and bounded below by \(1-\varepsilon>0\) on another.
C409 (7) followed by expectation onto \(M_A\) gives a nonconstant group-ring nullity there, hence also a nonconstant full center-valued nullity.
Since \(H\) is torsion-free, this meets the hypothesis of C541 verified in [R484](Yin_R_A0484_v1.md#finding).
The resulting failure of deletion may occur on a different group.
The comparison with C1956 concerns the Fourier support assumption alone.

### The character tests

For the normalized projection onto \(L\) the squared Hilbert–Schmidt displacement is \(2-2\operatorname{Tr}(P_LP_{\sigma(s)L})/n\), at most \(2(n'-n)/n\) by the intersection dimension.
A Kazhdan set for \(H\) yields a nonzero compact commuting operator, and a positive eigenvalue of its modulus yields an invariant finite-dimensional weight space.
Relative property (T) for \(A\) alone imposes no such conclusion on this conjugation action.

In the example, the pairing gives commutator exponent \(x\cdot y'-x'\cdot y\), which detects every noncentral element of the kernel by infinitely many conjugates.
Elements with nontrivial free image already have infinite conjugacy class in the quotient.
The pairing is invariant under all five actions, the extension is torsion-free, and transitivity on the line gives finite generation from the two lamps, the finite coordinates and the free generators.
Every nonempty reduced word of the three involutions occurs in order of application on a segment and moves its initial vertex.
The resulting free product admits no invariant mean by the three disjoint first-letter sets of forced mass \(1/2\).
If \(g\) survives, pairing with the individual dual lamps distinguishes all lamp images, so the subgroup acting on those images has this nonamenable quotient.
This precludes an amenable image detecting \(g\).
On a finite-dimensional weight space with \(\chi(g)\ne1\), subtracting a linear relation among the lamp matrices from its conjugate by one dual lamp isolates the coefficient of the matching lamp.
This would give infinitely many linearly independent matrices in a finite-dimensional space.

The spectral argument for the two shears in C540, covered by [R483](Yin_R_A0483_v1.md#finding), uses only the conjugation relations.
If the distance to the fixed space of a coordinate group stayed bounded below along a subsequence, projecting off that space and normalizing would preserve almost invariance.
The spectral measures would then concentrate near zero without an atom there, and a weak limit of their directions would have to be supported on two distinct fixed lines.
This applies to both the specified shears and their inverse transposes.
Uniformly small displacement on \(X,Y\) therefore controls all \(g^n\) by four factors, giving relative property (T).
For the Hilbert–Schmidt vectors the two coordinate actions commute because their commutators act by scalars before conjugation.
The commuting fixed projections have product tending to the identity on those vectors in norm, even with varying representations.
The modulus argument now gives a nonzero finite-dimensional subspace \(V_0\) invariant under both coordinate groups.
On \(V_0\) the commutator of two paired basis elements equals \(\chi(g)I_{V_0}\).
Taking determinants gives \(\chi(g)^{\dim V_0}=1\).

Conversely the negative phase in the diagonal action gives \(X_xY_y=\omega^{x\cdot y}Y_yX_x\), realizing the cocycle in precisely the stated order.
The changes of indices also implement the dual actions.
Ignoring phases is legitimate for dimensions of coordinate spans.
The normalized site vectors differ by at most \(4/N\) at adjacent sites, since the unnormalized vectors have norm at least \(1/\sqrt2\).
For a matching of edges the product inner product thus loses at most \(O(N)O(N^{-2})\).
The lamp translation fixes the constant factor at zero, and all first-coordinate permutations preserve the uniform vector.
Telescoping works for each fixed finite list of words, including inverses.
Squaring changes the norm error into an \(\ell^1\) error at most twice as large.
Integrating the sum of symmetric differences over the levels gives a nonempty finite set with expansion strictly below \(1+\varepsilon\) by using tolerance \(\varepsilon/2\).
This also covers \(d=1\).
The comparison with C1904 uses only the two representation obstructions.
Finally the free quotient and the kernel are locally indicable by the tree and abelian projections in the proof, and a nontrivial finitely generated subgroup maps onto the integers via its image or inside the kernel.
C513 with complex coefficients, covered by [R456](Yin_R_A0456_v1.md#finding), gives division for this example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1979 v1 statement](../../claims/Yin_C_A1979_v1.md#statement) | All quantifiers and hypotheses of (1)–(5), strict successors, the conditional root obstruction, property (T) and the example. |
| [Finding](#finding) | [C1979 v1 argument](../../claims/Yin_C_A1979_v1.md#argument) | Whole proof, including both compressions, simultaneous measure comparison, graph recovery, both weight inclusions and the group properties. |
| [Finding](#finding) | [C1974](../../claims/Yin_C_A1974_v1.md#decision-reviewed-repeated-kernels) | Existence of the minimizing probability, integration of the pointwise optimum and the square product tests for a strict successor. |
| [Finding](#finding) | [C788](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Countable clopens, full trace support, quotient ranks and ideals, and the positive contraction with central supports. |
| [Finding](#finding) | [C409](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Formula (7) for point separation and for the conditional rank of the cut spectral projection. |
| [Finding](#finding) | [C790](../../claims/Yin_C_A0790_v1.md#decision-reviewed-detection) | Polynomial approximation, compatible points, law of evaluation and the orbit argument applied to the present central subgroup and closed sublevels. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite homogeneous equations realizing an affiliated graph and its projected kernel. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Rectangular relative inverses, supports and images over affiliated column modules. |
| [Finding](#finding) | [C420](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central rank partitions and finite conjugate join in (2) under the scalar nilpotence bound. |
| [Finding](#finding) | [C541](../../claims/Yin_C_A0541_v1.md#decision-reviewed-central-descent) | Nonconstant center-valued kernel dimension on a torsion-free group implies failure of universal deletion. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Spectral measure proof for the two shears, checked for the free action and both paired coordinate groups. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division for the locally indicable example with complex coefficients. |
| [Finding](#finding) | [C1956](../../claims/Yin_C_A1956_v1.md#statement) | Comparison only of centrality with membership in the affiliated algebra of the central subgroup. |
| [Finding](#finding) | [C1904](../../claims/Yin_C_A1904_v1.md#joint-obstruction-and-coverage) | Comparison only with the simultaneous relative property (T) and finite-dimensional kernel conditions. |

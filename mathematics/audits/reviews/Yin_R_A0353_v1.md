---
author: Yin
---

# Independent review of filtrations for amenable actions and graph quotients

## Amenable actions

At 2026-12-13T00:14 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-13T00:09](../../claims/Yin_C_A0411_v1.md#decision-amenable-actions).
I received the fixed candidate, review assignment and human research objective.
I had no part in development or repair and read no drafts, development discussion or author defenses.
I reconstructed the argument and reported my initial findings before consulting prior project reviews.
I then checked the unchanged inputs against the findings identified below.

The [argument](../../claims/Yin_C_A0411_v1.md#argument) establishes all three parts of the [statement](../../claims/Yin_C_A0411_v1.md#statement).
I found no unresolved mathematical dependency.
The support calculation needs a finite denominator only for the subgroup receiving the support.
This distinction permits the proof to establish the rank bound on the amalgam without assuming agreement for the original inclusion.

### Finite windows and restriction

I checked [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [matrix regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The right cosets give copies of the smaller left regular representation, preserving supports, meets and relative inverses and reflecting units.
The trace at the identity is unchanged, with the sum over matrix coordinates.
Hence subgroup rank groups are contained in ambient rank groups, and subgroup denominators divide a finite ambient denominator.
I use [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) with its [independent review](Yin_R_A0341_v4.md#regular-graph-filtrations) for the finite systems, projection traces, lattice comparison and graph theorem.

In [C145](../../claims/Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) the boundary sum and the size of the finite set split over orbits.
A nonempty component has at most the total ratio and its orbit may vary with the tolerance.
Right translation of \(gK\) by \(h\) gives \(gh(h^{-1}Kh)\), with \(h^{-1}Kh=W_{h^{-1}x}\).
Thus the single closed span used for \(p_0\) is right invariant.
The [coset matrix](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) has the stated coefficient because \(sg_c=g_{sc}(g_{sc}^{-1}sg_c)\).
Its entire output lies on \(SF\), so the closure of its range is contained in the closure of the global range and its kernel extends by zero to exact solutions.
Compressing the two resulting projection inequalities gives the upper bounds \(|SF|\operatorname{rk}_W(A)\) on image dimension and \(|F|\operatorname{tr}p_0\) on kernel dimension.
Each diagonal trace is computed at the representative by right translation.
Subtracting the image bound from \(n|F|\) gives (8) and hence
\[
  0\le \operatorname{tr}(p-p_0)
     \le \frac{|SF\setminus F|}{|F|}\operatorname{rk}_W(A)
     \le \varepsilon\operatorname{rk}_W(A).
\]
Here \(1\in S\), and the last bound follows from the boundary sum.
Faithfulness gives equality of the projections.
These estimates use finite lists for each tolerance and apply without a countability restriction.

Choose representatives in \(L\) precisely on the selected cosets.
Then \(L\cap g_cK=g_cB\) for \(B=L\cap K\), and these translates are disjoint.
The first image closure has projection \(q=\operatorname{lp}(JQ)\).
Restriction to \(B\) is bounded, so the closure after that restriction is unchanged by taking the first closure.
The product of \(I^*q\) and its adjoint is \(I^*qI=\mathbb E_B(q)\).
Thus the stabilizer hypothesis applies to the whole selected matrix, retaining correlations between cosets even for infinite \(B\).
Its support \(q'\) is over \(R_B\).
The right \(B\)-translates of the columns evaluated at \(\delta_1\) span its range after closure.
Transport to \(L\) preserves these translates, and all their right \(L\)-translates generate the closure of the range in (9) by [the column calculation](../../claims/Yin_C_A0134_v1.md#lifting-kernel-columns).
An empty selection contributes zero.

Restriction of the global kernel has right \(L\)-invariant closure with projection \(s(\mathbb E_L(p))\) by the same compression identity.
Density gives this projection as the join of the window supports.
Finite joins belong to \(R_L\) by matrix regularity.
Their traces lie in \([0,n]\cap d(L)^{-1}\mathbb Z\) by C399 v4, (8).
A finite join of maximal trace therefore dominates the whole family by faithfulness.
For a general projection over \(R_W\), C399 v4 represents its affiliated image as the coordinate image of a group-ring kernel.
Write \(J_0\) for the coordinate map and \(P\) for the kernel projection.
The affiliated image of \(J_0P\) equals the module of its left support by relative inversion.
This same support projects onto the closure of its Hilbert space range.
Coordinate selection commutes with subgroup restriction, and both are bounded.
Thus the desired support is \(\operatorname{lp}(J_0s(\mathbb E_L(P)))\) over \(R_L\).
This use of finite systems requires no denominator bound for \(W\).

### The separate assertion about division closures

Here \(d(G)<\infty\) and each window projection is over \(D_{G_x}=R_{G_x}\).
Lifting all columns puts them over \(D_G\) by subgroup inclusion.
Their trace vectors solve the equation and right translations span their images, so the columns are killed by \(A\).
Their range supports are over \(R_G\), where the preceding finite-join argument now applies with \(G\).
It gives \(Y\) with \(\operatorname{lp}(Y)=p\), allowing the empty family at \(p=0\).
The positive operators \(A^*A\) and \(YY^*\) have orthogonal supports \(I-p\) and \(p\).
Their sum is an affiliated unit, and \(YY^*\) times its inverse equals \(p\).
Every leading principal block of a positive affiliated unit is injective by applying the square root to the corresponding coordinate inclusion.
It is a unit by finiteness.
Successive scalar Schur pivots are consequently units, so [the inversion argument](../../claims/Yin_C_A0132_v1.md#argument) uses only scalar inverses available in \(D_G\).

In [C12 v1, (13)–(19)](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) use constant coefficients in \(\mathbb CG\).
Every inverse gate of a chosen expression for \(x\in D_G\) is an actual unit where inverted.
For the resulting border the auxiliary coordinate is \(-Q_0^{-1}C_0v\), leaving precisely \(xv=0\) in the affiliated column module.
The bounded projection of the bordered kernel is already over \(D_G\).
Thus its selected rows have left support \(\pi_{\ker x}\) and the same complementary-support formula puts this projection in \(D_G\).
Now \((x^*x+\pi_{\ker x})^{-1}x^*\) is the relative inverse.
This checks [the scalar reduction](../../claims/Yin_C_A0132_v1.md#consequences-for-the-unrestricted-equation) independently of the direct product and countability hypotheses of the fiber theorem.
Neither stabilizer agreement nor a closed Hilbert space range is needed.

### Agreement for the action

For a fixed matrix input the lattice argument of C399 v4 uses finitely many possible traces.
Outside the crossings, supermodularity and the gap to the other traces force near maximizers to coincide, giving the unique maximizer.
In (10) it is fixed by all finite permutations because the input over \(M_H\) is fixed.
Normal form separates reduced words outside \(H\) on disjoint lists of copies.
Every such word thus has infinite orbit, so square summability forces the bounded entries of the maximizer to have Fourier support in \(H\).
The intersection in (10) puts it over \(R_H\), and \(R_G\) is intermediate.
This argument includes \(H=G\) and uses no simultaneous exceptional set over all inputs.

The action via the fold is amenable because the image of a finite testing set is finite and each multiplicity is bounded by the size of that set.
For \(V=f^{-1}(G_x)\), conjugation back by \(u\) identifies the stabilizer at \(uG_j\) with \(G_{f(u)^{-1}x}\) and its incident subgroup with \(H\cap G_{f(u)^{-1}x}\).
Both endpoints use this calculation since the ray letters are trivial.
Thus every incidence has the required agreement and every vertex denominator divides \(d(G)\).
The graph theorem gives the expected support for the identity edge \(H\cap V\le V\).
Applying the window result with \(W=\Omega,\ L=H\) is now justified since \(d(H)\mid d(G)\).

On the original ray the evaluated graph ring contains \(\mathbb C\Omega\) and lies in \(R_\Omega\).
Hence its regular closure is \(R_\Omega\).
The support assertion for every matrix size gives exactly (H) of [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization).
I reuse its [independent finding](Yin_R_A0340_v1.md#whole-finding) for conclusions 1–3.
In particular both surjections in (4) there apply before a denominator for \(\Omega\) has been established.
Extension of projectives preserves split decompositions, so their actual dimension defines an additive map on \(K_0\).
Every vertex class maps into \(\Lambda(G)\) by projection representation and C399 v4, (8).
Even on this infinite ray each class uses a finite sum.
Thus \(\Lambda(\Omega)\subseteq\Lambda(G)\), and a copy of \(G\) gives equality.
For \(z\in R_\Omega\cap U_H\) the graph projection is fixed by \(\mathbb E_H\) and is its own support.
Hence it lies over \(R_H\).
Its first entry \(a=(1+z^*z)^{-1}\) is an affiliated unit, so \((za)a^{-1}\) recovers \(z\) in \(R_H\).
This verifies both premises of (10) without invoking (3) on the original ray.
For a transitive set the argument needs every conjugate stabilizer, whereas equality of the two closures transports by conjugation from one stabilizer.

### The two quotient inductions

I checked [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) with its [independent finding](Yin_R_A0341_v3.md#whole-finding).
The tree presentations there use Diekert and Weiß, arXiv v3, pp. 25–31, in particular Remark 3.13(ii) and Theorem 3.19.
They permit infinite graphs and actions with kernel, without inversions.
Conjugation of actual stabilizers gives the pairs in the presentation.
A finite cyclic subgroup preserves a finite orbit hull and fixes a vertex, since even a central edge of that hull cannot be inverted.

Restriction of a set action preserves the finite-set test and intersects stabilizers with the subgroup.
Restriction on a tree gives the corresponding graph description, and restriction of an extension uses the intersected kernel and the image in the quotient.
These checks prove subgroup closure stage by stage from the two initial classes.
For a directed union there is a common ordinal bound on the stages of the constituent subgroups.
On the disjoint union of the coset spaces the stabilizers are conjugates of the constituent subgroups.
Every finite test set lies in one constituent subgroup and fixes the identity coset there.
The singleton action gives monotonicity.
The regular action includes amenable groups, and the [elementary amenable definition](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) and the shared closure operations put both classes of C399 v3 inside \(\mathcal A^+\).

For the trivial quotient the forward transfer from \(B\le N\) is the original assumption.
For an initial locally indicable quotient in \(\mathcal A^+\), C399 v3, conclusion 2 applies because \(G\) is torsion-free with \(d(G)=1\).
Every subgroup inherits these hypotheses, so its actual division ring is also its regular closure.
Throughout this second hierarchy \(D_G=R_G\) already follows from the ambient assumption.
For an amenable action of the quotient the preimage \(G_x\) contains \(N\) and has quotient \(Q_x\).
Its tested subgroup \(H\cap G_x\) meets \(N\) in exactly \(B\).
Induction followed by part 1 gives each asserted transfer under its own hypothesis.
For \(Q_1\lhd Q\) the intermediate group \(J=\pi^{-1}(Q_1)\) first uses \(J/N\) and \(H\cap J\).
The resulting agreement or equality of closures is the needed premise for \(G/J\).
Limits add no case.

For a graph quotient, the separate transfer of equality of closures uses \(G\) acting on \(X\).
The vertex groups inherit the equality by induction, and the edge stabilizers contain \(N\), so induction at either incidence starts from \(N\le N\).
This suffices for the graph theorem.
For agreement, use instead \(\Omega_x\) acting on \(Y\).
Conjugating back by \(u\) gives \(\pi^{-1}(Q_y)\) at the vertex and its intersection with \(H\) at the edge, with \(y=\rho(u)^{-1}x\).
The former is a subgroup of \(G\), and the latter meets \(N\) in \(B\).
The first induction therefore applies at each incidence.
The graph theorem gives the first localization and \(d(\Omega_x)\mid d(G)\).
In the second hierarchy torsion-freeness follows from the fixed-vertex argument on \(Y\).
Now \(\rho\) maps \(\Omega_x\) onto \(Q_x\) with kernel \(V\), and \(V\le\Omega_e\) at every incidence of \(X\).
The second induction starts from \(V\le V\) in this verified ambient group.
The graph theorem on \(X\) gives the second localization and \(d(\Omega)\mid d(G)\).
Both applications lower the quotient stage, even though the ambient groups change.

### The derivation on the two localizations

I checked the extra argument needed when a stabilizer's two closures might differ.
Balancing \(ah\otimes b=a\otimes hb\) over \(R_H\) is preserved by the signed flip because \(h^*\in R_H\).
Applying the flip twice gives the identity, and it reverses the outer bimodule actions.
Consequently the stated involution respects the opposite product on the square-zero extension.
For \(m^\#=-m\) one has \((am-ma)^\#=a^*m-ma^*\).
The prescriptions vanish on \(\mathbb CH\), so the triangular group homomorphisms glue and take group elements to unitaries.
Writing \(c=uau^{-1}\), expansion gives
\[
  \delta(c)=c(umu^{-1})-(umu^{-1})c+
          \delta(u)u^{-1}c-c\delta(u)u^{-1}.
\]
Thus the minus sign in the implementer is required.
Also \((\delta(u)u^{-1})^\#=u\delta(u^{-1})=-\delta(u)u^{-1}\).
This supplies the inner extensions on the entire vertex regular rings of the first tree, with the required involution.

For two solutions \(b,c\) of the Moore–Penrose equations for \(a\), the products \(ab,ac\) are selfadjoint.
Their products in the two orders give \(ac,ab\) respectively, so taking adjoints yields \(ab=ac\).
The same reasoning gives \(ba=ca\), whence \(b=bab=cab=cac=c\).
This works in the triangular target without properness.
Since the relative inverse in the source satisfies these equations, agreement of two involution-preserving maps extends through every finite expression.
For comparison, [Jaikin-Zapirain, Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) gives the stronger uniqueness for ordinary ring maps on a generated regular closure with involution.
The direct calculation suffices here.

For each stable letter, conjugation by its triangular unitary preserves the involution.
The two edge maps therefore coincide on the full edge regular ring after this conjugation, since they coincide on the group algebra.
For a matrix to be inverted, its diagonal \(T\) has an actual inverse in \(R\) by matrix regularity and preservation of units.
The off-diagonal entry \(-T^{-1}CT^{-1}\) gives a two-sided inverse in the triangular matrix ring.
The localization extension is unique, so taking the two involutions before and after the map recovers it, and its diagonal stays the given inclusion.
This applies first on \(Y\) for each \(\Omega_x\), then on \(X\) with those maps, which still restrict to the same prescription on group elements.

An expression for \(z\in R\cap U_H\) uses only finitely many copies, including through relative inverse gates.
Taking their indices for \(I\) gives derivative \(z\otimes1-1\otimes z\) by uniqueness.
A finite permutation moving them off \(I\) fixes \(U_H\) pointwise, so a second expression for the very same element has zero derivative.
The right \(R_H\)-linear retraction exists since finite \(d(H)\) makes \(R_H\) semisimple Artinian.
The balanced map \(a\otimes b\mapsto r(a)b\) sends the equal tensors to \(r(z)\) and \(z\).
This proves the required intersection and completes the use of (10).

### Converse and applications

For \(B\lhd H\), the quotient \(\pi(H)\) lies in the same class by subgroup closure.
Testing \(B\) starts from \(B\le B\), so the proved direction gives agreement for \(B\le H\).
With agreement for \(H\le G\) this gives it for \(B\le G\), then for \(B\le N\) by the ordered value functions of C399 v4, (9)–(10).
Only finitely many exceptional sets for each fixed input are combined.
That comparison gives (2) by testing the least subgroup projection above the ambient projection.
Taking a graph projection gives the intersection in (5).
For a tensor relation \(Xy=0\) the largest subgroup projection below \(\pi_{\ker X}\) is \(q=I-s(\mathbb E_H(I-\pi_{\ker X}))\).
It fixes \(y\) since the left support of \(y\) is a subgroup projection in the kernel.
Now \(q\) is over \(R_H\) and balancing its entries gives zero by \(Xq=0\).
This proves injectivity for the algebraic tensor product.

With \(N\) trivial, \(p\) itself is admissible and uniquely maximizes on a trivial-group input for \(0<t<1\).
Thus all subgroup inclusions have agreement and the two closures coincide in either indicated ambient regime.
For a torsion-free member of \(\mathcal A\) of finite denominator, a central idempotent commutes with its range projection and is equal to it.
Its constant coefficients on conjugacy classes force Fourier support inside the subgroup \(\Delta\) of finite conjugacy classes.
For each finitely generated \(J\le\Delta\), intersecting the centralizers of the generators gives \(k=[J:Z(J)]<\infty\).
The coset determinant in C399 v4 kills commutators and sends a central \(z\) to \(z^k\).
Hence \(g^{k^2}=1\) for \(g\in[J,J]\) since \(g^k\) is central.
Thus \(\Delta\) is torsion-free abelian, and (5) puts the projection in its field \(R_\Delta\).
Semisimplicity now gives one block of size \(s\).
Equivalent minimal projections have trace \(1/s\), and matrix idempotents over the block have ranks in \(s^{-1}\mathbb Z\) by diagonalization over the division ring.
C399 v4, (8) gives \(s=d(G)\).

Each allowed vertex in (6) supplies both closure equality and agreement for every incident subgroup, including in a graph mixing the two types.
Thus C399 v4, part 1 gives the stated algebraic sum and all its further graph conclusions.
The reciprocal generators for a finite set of vertices generate the reciprocal least common multiple group.
Without a common multiple the sum has no finite denominator.
The support, intersection, tensor, localization, projective and homological conclusions survive in this case.
Agreement for inclusions into the whole graph in that theorem retains its finite ambient denominator condition.

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) and the [independent verification of its required equivalence](Yin_R_A0172_v2.md#whole-finding).
C131's own decision selects self-review.
Epicity and the dominion property in JZ19, Propositions 6.1 and 4.2, identify the tensor equalizer with \(R_\Gamma\).
Word balancing telescopes into generator differences, also for inverses.
Clearing both outer denominators for the same \(u\) and negating the resulting finite-rank tuple gives the commutator sum \(sP_e b-aP_e t\).
Conversely finite-rank operators give algebraic tensors in two \(L^2\) legs, and cancellation of the outer units after balancing gives the equality for that \(u\).
Thus (6) gives the criterion for every finite marking and every affiliated input, including unbounded inputs, with existential witnesses.

The initial groups of \(\mathcal P\) are torsion-free and in \(\mathcal A^+\).
Graph groups remain torsion-free by the fixed-vertex argument.
Directed unions preserve this property, and in extensions any torsion maps trivially to the torsion-free quotient in \(\mathcal Q^+\).
All three operations stay in \(\mathcal A^+\).
For (7), the actual division criterion gives the domain implication and restriction gives the assertion on every amenable subgroup.
Conversely that assertion passes to each vertex, constituent subgroup and extension kernel.
At an amenable initial group any failure of integrality occurs in the finitely generated subgroup of matrix supports, which remains amenable by restricting the finite-set test and taking one orbit.
Rank plus nullity is the number of columns.
For a nonintegral rank, [C1 v2](../../claims/Yin_C_A0001_v2.md#decision-reviewed-complete-localization) and its [independent review](Yin_R_A0002_v2.md#whole-argument-finding) give a scalar zero product there.
Indeed deletion at injective scalar pivots preserves the rank and cannot end in an injective matrix, so finite-support extraction at a noninjective pivot gives the two nonzero factors.
Locally indicable initial groups have integer ranks by Corollary 6.2 cited below.
In the graph step induction now gives denominator one at every vertex, allowing (6) via \(\mathcal A^+\).
This is why (7) needs no advance bound even for a graph of arbitrary torsion-free amenable groups.
Finite support handles directed unions, and C399 v3, conclusion 1 applies to the torsion-free kernel with integer ranks and the prescribed quotient in \(\mathcal Q^+\) without a rank assumption on the extension.
A failure in \(\mathcal P\) therefore gives an amenable subgroup with two nonzero factors of zero product, whose first factor has nullity strictly between zero and one.

### Source coverage and limits

I found the source coverage adequate at these scopes.
I used the cited edition-specific inspections and unchanged independent findings without a new reading of the original papers or a new audit of their proofs.
In particular the [source checks in R341 v2](Yin_R_A0341_v2.md#source-verification-and-limits) cover [Lück and Linnell, arXiv v3, Theorem 2.3(3)](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) and [Jaikin-Zapirain and López-Álvarez, arXiv v4, Corollary 6.2](../literature/JZLA20/Yin_U001.md#atiyah-proof).
The field is \(\mathbb C\), and adjoints convert right row equations to left column equations while preserving the unnormalized projection trace and ranging over all rectangular sizes.
I accept these results for the actual affiliated closure and rank under their respective torsion-free and local indicability hypotheses.
The same source checks and [Bergman and Dicks, §1 and Construction 2.1, (4) and (8)](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) identify the square-zero extension and localization method.
I verified the signed involution and the passage across regular edge rings directly above.

I make no priority determination.
The proof leaves the domain question on arbitrary torsion-free amenable groups open and supplies no general finite-index ascent of integer ranks.
It gives no reduction of all torsion-free groups to \(\mathcal P\) and no completion of [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0002](../../tasks/Yin_T_A0002_v1.md#contract) or A0003.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Amenable actions](#amenable-actions) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Amenable actions](#amenable-actions) | [Statement](../../claims/Yin_C_A0411_v1.md#statement) | All three parts, the hierarchies, (1)–(7), every incidence, the separate rank regimes and each group and marking quantifier. |
| [Amenable actions](#amenable-actions) | [Argument](../../claims/Yin_C_A0411_v1.md#argument) | Whole proof including (8)–(10), all stabilizers, the rank calculation on the ray, both tree actions, the involution and the two localizations, both directions in (4), applications and limits. |
| [Amenable actions](#amenable-actions) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated operations, unnormalized trace, supports and reflection of units. |
| [Amenable actions](#amenable-actions) | [Restriction](../../claims/Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) | Choice of orbit and spanning estimate, with the change in the stabilizer hypothesis checked in C411. |
| [Amenable actions](#amenable-actions) | [Coset matrices](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) | Image and kernel trace comparison in finite windows. |
| [Amenable actions](#amenable-actions) | [Lifting](../../claims/Yin_C_A0134_v1.md#lifting-kernel-columns) | Column span after transport, including the additional restriction in (9). |
| [Amenable actions](#amenable-actions) | [Inversion](../../claims/Yin_C_A0132_v1.md#argument) | Scalar pivots for positive affiliated units over a division closure. |
| [Amenable actions](#amenable-actions) | [Kernel criterion](../../claims/Yin_C_A0132_v1.md#consequences-for-the-unrestricted-equation) | Border projections and scalar regularity, checked at arbitrary cardinality. |
| [Amenable actions](#amenable-actions) | [Schur realization](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant-coefficient construction for an actual scalar rational expression. |
| [Amenable actions](#amenable-actions) | [Graph localization](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Actual rings, (H) on all projections, conclusions 1–3, universal property and both surjections on projective classes. |
| [Amenable actions](#amenable-actions) | [Regular graph filtrations](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension groups and systems, agreements and supports, graph theorem, permutations, semisimplicity, retraction and single block. |
| [Amenable actions](#amenable-actions) | [Relative quotients](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Classes and tree presentations, locally indicable initial quotient in (4), and rank transfer with the designated quotient in (7). |
| [Amenable actions](#amenable-actions) | [Scalar descent](../../claims/Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Noninteger rank in a finitely generated amenable group gives two nonzero group-ring factors of zero product. |
| [Amenable actions](#amenable-actions) | [Locally indicable case](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.2 in the actual complex regular representation. |
| [Amenable actions](#amenable-actions) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3), with torsion-free groups and complex coefficients. |
| [Amenable actions](#amenable-actions) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs for every finite marking, with existential witnesses. |
| [Amenable actions](#amenable-actions) | [Bergman and Dicks](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Attribution for the square-zero extension and localization method. |
| [Amenable actions](#amenable-actions) | [Regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, relative inverses and finite matrix regularity. |
| [Amenable actions](#amenable-actions) | [Epicity](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Propositions 4.2 and 6.1 for the tensor equalizer and comparison with uniqueness on edge regular rings. |
| [Amenable actions](#amenable-actions) | [Elementary amenable groups](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Class definition used for the hierarchy inclusions. |

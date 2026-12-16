---
author: Yin
---

# Independent review of the hyperbolic diffuse examples and the common presentation in C755 v1

## Finding

At 2026-12-16T06:13 UTC I independently reviewed for Yin the [entire C755 v1 proposal](../../claims/Yin_C_A0755_v1.md#decision-initial) at Git blob `0bdb7e5012a2781f6de7ca69c2ae7d838362e1d8`.
I worked in a separate agent context and took no part in development or repair.
I formed my initial findings from the proposal, the two Task contracts, the rules, necessary upstream proofs and the original geometry argument before consulting previous reviews of the inputs and completing the source checks.
I received no proposer discussion, working drafts, author defenses or previous verdict on this proof.

The proof establishes all three parts and the simultaneous assertions for \(P\).
The hyperbolicity and diffuseness argument works both with the specified omissions and with all faces retained.
The matrix obstruction uses the omissions.
The same two-generated finitely presented torsion-free diffuse \(P\) has \(\mathrm{SF}_+^\infty\), fails \(D\) and fails even the inverse clause of \(\mathrm{EF}_p\) for every prime.
This meets the counterexample alternative of [A0008 v2, branch (2)](../../tasks/Yin_T_A0008_v2.md#completion-criteria).
The finding concerns this Claim and makes no Task completion decision.

### The incidence system and the group rings

The ideal of matrices divisible by \(U\) in the truncated ring has zero \((b+1)\)-st power, so every indicated point is invertible.
Writing \(N_t=w_t v_t\) gives \(v_t w_{t'}=t'-t\).
Thus the right multipliers of a fixed color add their parameters, and the \((1,2)\)-entry in degree one recovers the parameter.
Putting \(Z_0=I_2\), we see that the increment in degree \(j\) is \(c Z_{j-1}N_t\) for \(1\le j\le b\).
All coordinates are affine and the three selected increments are \(c,ct,ct^2\), including in characteristic two.
The first coordinate parametrizes each line and the second component of the normalized direction distinguishes colors.
At most one incidence on a given line is removed.

In a simple cycle each successive pair of points on a line determines a nonzero parameter for the step.
The line of a given color through any point is unique, so successive colors differ.
Cancellation of the starting point would give the identity as the ordered product of the steps.
For \(j\le50\) steps its coefficient at \(U^j\) survives truncation and comes from taking the linear term in every factor.
Its \((1,2)\)-entry is the product of the parameters and the consecutive color differences, hence nonzero.
This proves the girth bound before deletion and therefore afterwards.

The inequalities \(q/(8d)\le s\le q/(4d)\) give \(2d(s-1)<q-1\) and \(n/m\ge q/(8d)^d\ge32\).
For a fixed prime the last lower bound tends to infinity as the initial field degree increases.
No assertion of varying that degree inside an already chosen \(H_p\) is needed.
In [C754](../../claims/Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection) only the three projected increments enter the labels.
The variable \(T\) remains untruncated, so the increase of degree at another occurrence of an assigned \(x\)-letter still applies.
Coincident projections elsewhere do not identify the point or line indices in the free group.
The two sections in that proof embed the fundamental group into the semidirect product with free kernel over the label group.
The restriction of that kernel is free and the image inherits separation by finite \(p\)-group quotients.
For any stably finite unital \(R\), such quotients separate the finite support of a reverse matrix defect and their regular representations are over \(R\).
The free kernel has separated augmentation powers by [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers).
An idempotent defect vanishing in the quotient then belongs to every extended power and is zero.

The product of two grid polynomials on a line has degree below \(q-1\), so its sum vanishes by rescaling nonconstant monomials and using \(q=0\) in the field for the constant.
Subtracting the common edge label leaves only the mark on the diagonal grid pair and the column \(v=u+b_0\) for mark \(b\).
The column permutation and right multiplication by \(-g_x^{-1}\) give \(1-h_{b,u}\) as in [C754](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines).
Each \(h_{b,u}\) is conjugate to the inverse of an omitted word and therefore has infinite order.
Distinct pairs remain distinct, since label translation preserves the point and row indices of the corresponding free basis letters, and conjugation preserves their images in the abelianization of the free group.

Restriction of scalars multiplies every size by \(a\).
An embedding over any field of characteristic \(p\) would make every \(1-h_i\) invertible in the division ring on restriction to the prime field.
The resulting bijection in dimension \(an\) cannot factor through \(am<an\).
The integral matrix of [C753 (10)](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) has diagonal blocks after elimination \(pI_{am}\) and \(-(\operatorname{diag}(1-h_i)\otimes I_a)/p\).
Each cyclic shift has Haar spectral measure, and its difference from the identity is injective with dense range and integrable chord logarithm of mean zero.
The eliminating shears have logarithm zero by the triangular rule.
The weak isomorphism product rule therefore yields \(am\log p-an\log p\), finite and strictly negative.
Decomposition into right cosets preserves the spectral measure at the identity, the summed matrix trace and injectivity in every overgroup.

In [C740](../../claims/Yin_C_A0740_v1.md#statement) take the separate cyclic characters sending \(h_i\) to \(1\), total size \(n\), width \(m\) and degree \(a\).
This needs no consistency between characters and works also for \(p=2\).
The section, left-orderable kernel, finite presentation, inheritance of diffuseness and stable finiteness apply to this same \(W_p\).
For the deficient lift, the rank-one blocks contribute \(an\) and the two doubled factorizations of differences contribute at most \(8am\).
Thus \(S\equiv I_{2an}\bmod p\) and its rank fraction is at most \(1/2+4m/n\le5/8<3/4\).

### The links and the length bound

At \(O_z\) the pair \(u,v\) specifies the unique candidate face, so the link is simple bipartite with edge lengths \(\pi/2\).
At \(V_u\) each line has just the germ indexed by \(u\), and at \(W_v\) just the germ indexed by \(v-t\).
Hence both tip links reproduce the actual incidence graph with exactly the chosen deletions.
The three different vertex types give embedded faces even when different edges have the same endpoints.
Flag subdivision distinguishes all such edges and leaves the old angular links unchanged up to subdivision.
New links are circles or unions of semicircles with the same two endpoints.

I checked the cell metric and constants in [Mghirbi and Douglas, arXiv:2611.36189v1, pp. 12–16](../../literature/pdf/MD26b.pdf#page=12), including (5.1), (5.5) and (5.6).
Since \(10<\cosh 3<11\), the tip angle exceeds \(1/12\), so every tip circuit has angular length greater than \(100/12>2\pi\).
The lower bound \(2\pi\) at the other links allows equality.
Writing \(A=\sinh h_*\) and \(B=\tanh(3/2)\), (5.1) gives \(1>A>99/100>\sinh(3/4)\) and \(e^3<21\) gives \(B<10/11\).
Thus \(\eta>0\) and
\[
 A\sin\eta=\frac{A(A-B)}{\sqrt{2(A^2+B^2)}}>\frac{8811}{220000}>\frac1{25}.
\]
It follows that \(\epsilon_*>2/\sqrt{626}>79/1000\) and \(6/\epsilon_*<100\).

The geometric theorems used in [Lemma 5.1](../../literature/pdf/MD26b.pdf#page=13) apply to the subdivided complex and its locally finite universal cover.
I checked the finite-shape completeness statement following Definition 3.5, Theorem 3.6 and Lemmas 3.7 and 3.9 in [Kim and Walsh, arXiv v3, p. 7](../../literature/pdf/KW16--arxiv-v3.pdf#page=7).
For the spherical links I use the usual comparison for triangles of perimeter below \(2\pi\), a restriction implicit in the short formulation of Definition 3.5.
In a metric graph as here, any such triangle is supported on a tree since its image cannot contain a circuit, and the tripod comparison suffices.
The angular circuit test is also used in [Jaikin-Zapirain, Proposition 3.1, pp. 9–10](../../literature/pdf/JZ26.pdf#page=9).
In [McCammond's author manuscript of 9 August 2004, pp. 5–6](../../literature/pdf/McC09--author.pdf#page=5), Theorem 1.14 gives the link test directly for the compact complex at \(\kappa=-1\).
Local comparison passes to the cover by local isometry.
The cover is simply connected and has a complete geodesic metric by the finite-shape result, so [Theorem 1.5, p. 3](../../literature/pdf/McC09--author.pdf#page=3) gives global CAT\((-1)\).
The lifted space is proper by local finiteness and finite shapes, and the deck action is free, proper and cocompact by the finite connected complex and covering construction.
For the orbit argument I also checked [Löh's draft, Corollary 5.4.2, p. 135](../../literature/pdf/Loh17--author.pdf#page=147), [Theorem A.3.27, p. 344](../../literature/pdf/Loh17--author.pdf#page=356) and [Corollary 7.2.13, p. 215](../../literature/pdf/Loh17--author.pdf#page=227).
Uniform slimness transfers from the hyperbolic comparison triangle to each triangle in the cover, and the Cayley graph with unit edges for any finite generating set is quasi-isometric to the cover.
This gives word-hyperbolicity.

I checked the adaptation of [Proposition 5.5](../../literature/pdf/MD26b.pdf#page=15) directly.
An essential loop shorter than three gives endpoints of a lifted path differing by a nonidentity deck transformation at distance below three.
A finite string of cell segments still below that bound suffices by the strict inequality.
The perpendicular from a tip to the opposite leg ends at the apex, giving first exit distance at least three, also along each incident edge.
The facewise radial contractions to the tip agree on shared sides in its open star.
Any visit within \(3/2\) of a tip would therefore put the whole loop in a contractible set by the shorter arcs.
This gives the midpoint window since \(a_*\le6\).

With tips deleted, each hypotenuse in a given block occurs in a unique face there, so radial contraction to the apex is well defined.
An interval along a shared edge may be assigned to either adjacent block used by the loop.
Replacing a return to one edge by its straight segment preserves the relative homotopy class and the midpoint window.
Its lift is geodesic, so length does not increase.
Each replacement or merger reduces the finite cyclic list, and a loop confined to one block contracts.

For distinct crossing edges in a block both radial directions have distance at least \(\eta\) from the endpoints of their respective link edges by the right triangle formula.
The angle is the link distance capped at \(\pi\), hence at least \(2\eta\).
For radii \(R_i\ge h_*\), hinge comparison gives
\[
 \cosh D\ge\cosh(R_1-R_2)+2\sinh R_1\sinh R_2\sin^2\eta
 \ge 1+2\sinh^2 h_*\sin^2\eta .
\]
This gives cost at least \(\epsilon_*\).
On the same line the two row indices differ and addition of the common color is a bijection, so the two link edges have disjoint endpoints.
If link distance is at least \(\pi\), the geodesic through the apex has length at least \(2h_*\).
Otherwise the shortest link arc contains exactly one whole intervening edge of length \(\pi/2\).
Developing the three sectors realizes the actual angle and makes the two midpoint directions opposite.
The two supporting geodesics have their feet on this common perpendicular on opposite sides at distance \(h_*\) from the apex.
Their distance is \(2h_*\), giving the same lower bound by hinge comparison.

The closed incidence walk has length below \(6/\epsilon_*<100\), so its connected image is a finite tree with an edge.
A line leaf forces consecutive blocks equal, which the reduction excludes.
At each of at least two block leaves the passage joins different edges of a single line, giving total cost at least \(4h_*>3\).
Thus all nonidentity displacements are at least three, including for the full incidence system.
I checked the free isometric action and the threshold \(\operatorname{arcosh}3<3\) in [Lemma 5.4](../../literature/pdf/MD26b.pdf#page=14).
It gives diffuseness for left translation, and every nontrivial finite subgroup would have no extremal points, proving torsion-freeness.
The argument uses no assertion about free line entries or concentrated subgroups for the matching.

### Simultaneous tests and the common presentation

The coefficient ring for each new factor is the ordinary group ring of the preceding factors.
The next group commutes with that ring, so the resulting ring is precisely the group ring of the direct product.
Induction using C754 and C740 works for arbitrary lists and repetitions of both kinds of factors, without a general permanence assumption on products.
Extremal points in the projection and then in its fibers give extremal points in the product, using two extremal points in the sole fiber if the projection is a singleton.
If \(a_1b_1=a_2b_2\) is extremal in a product of supports, translation by \(a_1a_2^{-1}\) and its inverse gives both cross products.
Thus the representation is unique and the coefficient is nonzero.
A nonsingleton product has two such points, while a singleton forces both supports to be singletons.
This proves the assertions on domains and trivial units.

By [C747](../../claims/Yin_C_A0747_v1.md#statement) the torsion-free hyperbolic \(H_p\) belongs to \(\mathcal C\).
The full triangle lift belongs by [C750](../../claims/Yin_C_A0750_v1.md#the-coefficient-calculation-for-the-triangle-lift), where the preimage of each infinite cyclic subgroup under the central extension is \(\mathbb Z^2\).
Consequently the free product of the site groups \(B_* *F_2\), the extension \(W_p\), and the restricted product \(G\) belong by free products, extensions and directed unions.
For \(G\) take the least permitted exponent at each prime.
Finding an irreducible polynomial and listing the lines, marks, tree words and individual cyclic generators are finite procedures.
The relations describing each twist need just that generator with degree one.
Enumerating the presentations and the commutators between different factors gives a countably generated recursive presentation.
Every finite set in a power uses finitely many coordinates, which gives diffuseness and stable finiteness over every field by the mixed tests.

For each positive characteristic the rational vanishing of negative groups required by the [embedding assertion of C750](../../claims/Yin_C_A0750_v1.md#statement) holds on every \(G^d\) by C747.
This yields one two-generated finitely presented diffuse \(P\in\mathcal C\) containing \(G^{(\aleph_0)}\), with stable finiteness at all positive characteristics on every power.
For every \(U\le P^j\) and characteristic \(p>0\), C747(ii) applies after inverting \(p\).
It gives zero in negative degrees, a free rank-one module generated by the unit in degree zero and the localized \(k^\times\oplus U_{\rm ab}\) in degree one.

In characteristic zero the entries of a putative failure use only a finitely generated extension of \(\mathbb Q\).
A finite transcendence basis embeds by avoiding the algebraic closure of a countable subfield at each step, and the embedding extends over the finite algebraic extension since \(\mathbb C\) is algebraically closed.
The defect survives by injectivity.
Left convolution is faithful by testing at the identity.
If \(XY=I\), then \(Y\) is bounded below, and its polar partial isometry has initial projection \(I\) and final projection of equal trace.
Faithfulness gives dense range, and boundedness below gives closed range, so \(YX=I\).
For attribution I checked [Steinberg, p. 11](../../literature/pdf/Ste26.pdf#page=11) on Kaplansky's theorem and [Corollary 7.7, pp. 42–43](../../literature/pdf/Ste26.pdf#page=42).
The [discrete one-object groupoid](../../literature/pdf/Ste26.pdf#page=6) is ample with ordinary group algebra, and point mass on its unit space is strongly faithful by [p. 41](../../literature/pdf/Ste26.pdf#page=41).
The polar and rank calculations agree with [Mai, Speicher and Yin, Lemmas 5.1–5.3 and Definition 5.4, pp. 28–29](../../literature/pdf/MSY23.pdf#page=28) and [the source unit](../literature/MSY23/Yin_U004.md#msy23-u004).
The characteristic-zero argument is given directly in the proposal.

Each \(H_p\) embeds in every positive power of \(P\), so the division obstruction persists at that prime.
Already one such subgroup gives the strictly negative logarithm on \(P\).
For each \(p^e\) exactly dividing \(r\), the geometric sum gives \(I-(-pT_p)^e\) with image contained in the original image, also for \(e=1\).
On \(j\) independent commuting copies, density of finite sums of elementary tensors identifies the closure of the product range with the Hilbert tensor product of the individual range closures.
Projection traces multiply, and padding by identities multiplies rank and size by the same factor.
The Chinese remainder coefficient for \(p\) can be taken as \(r/p^e\) times its inverse modulo \(p^e\).
Thus the sum is congruent to the identity modulo \(r\) and has rank fraction at most \(\#\{p:p\mid r\}(3/4)^j\) by subadditivity.
Choosing \(j\) large gives the strict upper bound, and the congruence and faithfulness exclude zero rank.
For \(a'/r\) nonintegral, \(a'\ne0\) and \(S^*S\equiv I\bmod r\), so the displayed selfadjoint matrix is integral with eigenspace exactly \(\ker S\) at \(a'/r\).
The normalized mass is \(1-\operatorname{rk}_P S/h\).
At \(r=p\) and \(\epsilon<1\) the nonzero kernel projection excludes even a left inverse in the affiliated ring.

### Reused coverage and scope

I checked the relationships and relevant bindings of [R691](Yin_R_A0691_v1.md#finding), [R694](Yin_R_A0694_v1.md#finding), [R696](Yin_R_A0696_v1.md#finding), [R698](Yin_R_A0698_v1.md#finding), [R701](Yin_R_A0701_v1.md#finding), [R704](Yin_R_A0704_v1.md#finding), [R705](Yin_R_A0705_v1.md#finding) and [R706](Yin_R_A0706_v1.md#finding).
Restoring the initial selectors and omitting later decisions in memory reproduced the recorded proposal blobs of C740, C743, C745, C747, C750, C753 and C754, respectively, with both R704 and R705 on C753.
I reuse independent coverage of the split extension, the two extrema, the integral product construction, the class and coefficient theorem, the embedding and triangle lift, the field choice and the general projected-line construction at those precise scopes.
This includes the field and coprimality inputs checked in R701 and the free kernel, fixed matrix formulas, covering and determinant inputs checked in R706.
The embedding uses the new \(G\) above and requires no stable finiteness conclusion for the original bases of C743.

I compared the [MD26b source unit](../literature/MD26b/Yin_U002.md#free-line-entries-and-diffuseness) with the original passages and checked the changed links and lengths directly.
I accept the stated general geometry results and Lemma 5.4 at their checked statements and applicability.
I did not re-audit the underlying general curvature theorems, the strong four-point inequality or a formalization.
I found no unresolved mathematical reliance or substantive attribution issue at this scope.
No priority claim is assessed.
The result leaves branch (1) of A0008, sufficiency of \(\mathrm{EF}^\infty\), left orderability of the examples and hyperlinearity undecided.
The finite negative logarithm and varying matrix sizes settle neither individual divergence nor bounds at fixed complexity in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C755 v1 proposal](../../claims/Yin_C_A0755_v1.md#decision-initial) | Fixed proposal, full mathematics and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0755_v1.md#statement) | All three parts and the single group, with all parameters, rings, powers, fields, moduli, sizes and limits. |
| [Finding](#finding) | [Incidence system](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Affineness, directions, degree, girth, omissions, effective choices and size bounds. |
| [Finding](#finding) | [Metric argument](../../claims/Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Statement and proof for both full and punctured systems, including angular links, passage reductions, both length bounds, hyperbolicity and diffuseness. |
| [Finding](#finding) | [Simultaneous tests](../../claims/Yin_C_A0755_v1.md#simultaneous-tests) | Mixed products, common presentation, fields, low degrees, division rings, determinant, congruences, rank and spectral consequences. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0755_v1.md#source-checks-and-limits) | Original passages, attribution, adaptations and limitations. |
| [Finding](#finding) | [C753 v1](../../claims/Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Effective field choice, ordering and interpolation. |
| [Finding](#finding) | [C753 logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Integral matrix, weak isomorphisms and trace normalization. |
| [Finding](#finding) | [C754 v1 lines](../../claims/Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection) | Projected directions, omissions, presentation and labels. |
| [Finding](#finding) | [C754 complex](../../claims/Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Based words, sections, free kernel and stability with arbitrary stably finite coefficients. |
| [Finding](#finding) | [C754 matrices](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Infinite orders, width, scalar restriction, division obstruction, logarithm and split extension. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers) | Augmentation powers for an arbitrary free kernel over any unital ring. |
| [Finding](#finding) | [MD26b](../../literature/pdf/MD26b.pdf#page=12) | arXiv v1, pp. 12–16, (5.1), (5.5)–(5.7), Lemmas 5.1 and 5.4 and Proposition 5.5 at the adapted scope. |
| [Finding](#finding) | [MD26b source unit](../literature/MD26b/Yin_U002.md#free-line-entries-and-diffuseness) | Original links, scope of accepted results and midpoint criterion. |
| [Finding](#finding) | [C740 v1](../../claims/Yin_C_A0740_v1.md#statement) | Separate cyclic characters, coefficient comparison, finite presentation, retraction, order, diffuseness, size and rank. |
| [Finding](#finding) | [C740 action](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) | Free product kernel, triangle lift, generators and action. |
| [Finding](#finding) | [C743 v1](../../claims/Yin_C_A0743_v1.md#the-base-matrix) | Two extremal points, domains, units and torsion. |
| [Finding](#finding) | [C745 v1](../../claims/Yin_C_A0745_v1.md#integral-lifts-on-the-resulting-groups) | Commuting copies, prime powers, padding, simultaneous moduli and spectral mass. |
| [Finding](#finding) | [C747 v1](../../claims/Yin_C_A0747_v1.md#statement) | Class, product closure and field coefficients at both localizations. |
| [Finding](#finding) | [C747 examples](../../claims/Yin_C_A0747_v1.md#extension-examples) | Hyperbolic groups and free product extensions. |
| [Finding](#finding) | [C750 v1](../../claims/Yin_C_A0750_v1.md#statement) | First embedding assertion with recursive presentation, repeated copies and stable finiteness on every power. |
| [Finding](#finding) | [C750 lift](../../claims/Yin_C_A0750_v1.md#the-coefficient-calculation-for-the-triangle-lift) | Membership of the full triangle lift in the class. |
| [Finding](#finding) | [KW16](../../literature/pdf/KW16--arxiv-v3.pdf#page=7) | Finite shapes, link condition and geometric actions in curvature minus one. |
| [Finding](#finding) | [JZ26](../../literature/pdf/JZ26.pdf#page=9) | Comparison only with the metric graph circuit test in Proposition 3.1. |
| [Finding](#finding) | [McCammond](../../literature/pdf/McC09--author.pdf#page=3) | Author manuscript, Theorems 1.5 and 1.14 at curvature minus one. |
| [Finding](#finding) | [Löh](../../literature/pdf/Loh17--author.pdf#page=147) | Orbit quasi-isometry, hyperbolic plane and quasi-isometry invariance for geodesic spaces. |
| [Finding](#finding) | [Steinberg](../../literature/pdf/Ste26.pdf#page=42) | Characteristic-zero attribution and applicability of Corollary 7.7. |
| [Finding](#finding) | [MSY23](../../literature/pdf/MSY23.pdf#page=28) | Polar decomposition, faithful trace, stable finiteness and summed matrix rank. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, direct powers, all primes, omitted zero and the inverse clause. |
| [Finding](#finding) | [A0008 branch (2)](../../tasks/Yin_T_A0008_v2.md#completion-criteria) | Counterexample alternative only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Finite negativity versus divergence and fixed-complexity bounds. |

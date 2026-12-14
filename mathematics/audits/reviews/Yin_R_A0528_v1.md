---
author: Yin
---

# Independent review of the reduction from tailored games to soficity in one group

## Finding

At 2026-12-14T08:40 UTC I completed an independent review for Yin of the entire [C580 v1 candidate](../../claims/Yin_C_A0580_v1.md#decision-initial) dated 2026-12-14T08:25 UTC.
Its unfiltered Git blob hash was `3ac5ad43735cb568079f215c27bb62f8b5e2eb02`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash, input references and scope without the developers' discussion, defenses or prior findings on the candidate.
I formed my findings from the candidate, the contracts, the mathematical inputs and the source passages before consulting any project proof reviews.
I then compared the supporting findings identified below and consulted a format example.
I used no other review of C580.

**The argument proves the statement at the specified external theorem scopes.**
The same torsion-free two-generator group has polynomial-time word problem, fails soficity and satisfies both estimates on every finite power.
The reductions to the radical and subgroup questions, the restriction on the targets, the separate subgroup conclusion inside \(V_*\) and both nonrecognition assertions follow.
I found no remaining mathematical gap.

### The two cases of the game

I checked [BCV24 v1, pp. 15–20](../../literature/pdf/BCV24.pdf#page=15) and the [verifier and threshold argument, pp. 26–33](../../literature/pdf/BCV24.pdf#page=26) against the exact needs of C495.
The constructed verifier has terminating length and constraint procedures on the relevant inputs.
At fixed index one can exhaust the sampler tree, or use the finite seed and both marginals of Remark 4.32, and list the controlled equations for every readable assignment on every sampled edge.
A forced rejection is the inconsistent equation on \(J\).
A repeated question uses one measurement and one answer.
No test of boundedness of arbitrary verifiers enters the algorithm.

In the halting case the perfect strategy is signed, diagonal on the readable observables and commuting along each edge.
The losing joint projections at every edge of positive weight have zero trace and vanish.
Hence each signed basis point has one choice of readable signs working on all these edges, with the sign flip free and central.
This gives the exact input needed for the binary function table.

For nonhalting it suffices to exclude a sequence with values tending to one.
I checked the [BCV24 source unit](../literature/BCV24/Yin_U001.md#bcv24-u001) at unfiltered blob `8e7a24bd1a41662bd6d3ec55cbcb81d9a35ad968`, including the following comparisons.
Use the level-five construction of Theorem 4.34 and Remark 4.35.
The bounded verifier in the question reduction is the original input, used at \(2^n\) for \(n\ge2\), consistently with Definition 2.50 and footnote 28 despite the unrestricted index in Definition 4.33.
The argument on [p. 129](../../literature/pdf/BCV24.pdf#page=129) preserves edge commutation in the perfect case.
All type loops are present before detyping.
Corollary 4.43 at [p. 110](../../literature/pdf/BCV24.pdf#page=110) and [Theorem 4.24(3)](../../literature/pdf/BCV24.pdf#page=94) give a dimension multiplier \(2^k(1-O_h(\sqrt{\epsilon_1}))\) and loss \(O_h(\epsilon_1^{1/16})\), since \(k=2^{\lambda n}\) and \(k/d\) is bounded for the code distance \(d\).
A small fixed \(\epsilon_1>0\) gives multiplier at least \(2^{k-1}\) and success threshold at least \(1/2\) in (225).
This uses neither the stronger linear error in Theorem 4.36 nor the intermediate display omitting the multiplier.

The bounds on the output in Theorem 4.36 give the size and time hypotheses of [Theorem 5.1](../../literature/pdf/BCV24.pdf#page=130) by (222)–(224).
The detyped game has disjoint player copies apart from irrelevant zero-length anchors, so doubling it preserves the threshold dimensions.
With \(x=n\lambda\), take \(C\ge(2c_2/\epsilon_1)^{c_2}\) and \(\epsilon_2=(\epsilon_1/(2c_2x^{c_2}))^{c_2}\).
Each loss term in (226) is then at most \(\epsilon_1/2\).
In [Theorem 6.1, (213)](../../literature/pdf/BCV24.pdf#page=193), \(A=c_3\epsilon_2^{-c_3}=O_h(x^{c_2^2c_3})\).
Since \(T\le 2c_2x^{c_2}\), one can choose \(c_0\) so \(K=c_0x^{c_0}\ge(2+\log_2 A)AT\) for all \(x\ge1\).
Thus \(A2^{-K/(AT)}\le1/4\), sufficient for [the comparison in (227)–(229)](../../literature/pdf/BCV24.pdf#page=202).
Iteration of (11)–(12) forces \(E(G_M,1/2)=\infty\).
This gives a supremum at most \(1/2\) and suffices even if equality is possible.

Indeed near-perfect permutation tests in C495 allow repair of \(J\) to a free involution after doubling the set if needed.
For each question the full finite elementary abelian table holds off vanishing mass by the fixed word tests.
Its good set is invariant by associativity, and the condition that readable letters act as identity or \(J\) is invariant there by commutation.
The complements can therefore use identity letters while retaining the same \(J\) for every question.
All fixed tests still pass off vanishing mass.
On the antisymmetric space of the pairs the readable projections \(P,Q\) are diagonal.
Moving \(Q\) past its own parity operator \(V\) and using the trace gives \(\tau(PUQV)=\tau(QPUV)\) without assuming commutation across questions.
On each selected pair with a passing point the parity product including the sign of \(J\) fixes its difference vector.
The exceptional pairs have vanishing relative mass.
Half the difference of the assignment probability and signed expectation measures violation of that equation.
The fixed finite union bound gives synchronous finite-dimensional strategies of value tending to one, a contradiction.

### What survives in an arbitrary detecting sofic image

The size-seven cover of C558 uses exactly the integer generators and relations (E1)–(E6) of [EJZ10 v2, pp. 39–40](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39).
With the [corrected order of the subgroups](../literature/EJZ10/Yin_U001.md#the-order-of-the-three-subgroups), the orthogonality constants are \(1/2,1/2,1/\sqrt8\) in the order used in Corollary 3.3(b).
This puts the strict parameter below \(8/9\), and the loss in Proposition 6.7 is less than \(26\).
Hence \(1/(200(d_0+1))\) is available on every quotient with the indicated images of the generators.
A single computable even block size satisfies C493 (1).
The matrix units in C494 give all binary additions with seven blocks as well.
The paired diagonal formula uses involutivity only in the perfect model.
Pullback preserves the difference on free \(J\)-pairs, and elementary block additions preserve its nonzero locus.
Thus halting gives an exact nonempty model through \(F(B)\times H_7\).
The bijection \(\xi\mapsto s\xi\) pairs the two occurrence sets in each pruning step, so every realized pattern survives.

Conversely, fix one sofic group generated by a solution of the finite list of C576 with \([x,Z(j)]\ne1\).
The finite integral coordinates at \(j,a_\alpha,s a_\alpha\) are independent before taking the image.
Collection in the presentation of C558 gives a homomorphism of \(B(D_0)\) into this target.
The finite-rank Kazhdan argument in C557 uses the linear subgroup and the finitely many two-coordinate translation planes, with their commutators covering the center.
It applies to \(D_0\) and every cyclic submodule used here, and passes to images.
For a prescribed conjugation \(y\mapsto y'\), all three row generators and the center map to the corresponding generators, with common column and linear groups fixed.
Thus it carries the image on \(\mathbb Zy\) onto that on \(\mathbb Zy'\), even if generators collapse.
Only these smaller images must be conjugate.

I checked the word convention and decomposition in [AT26 v1, pp. 3–4](../../literature/pdf/AT26.pdf#page=3) and the scale and product requirements of [BJ26 v1, Lemma 2.1](../../literature/pdf/BJ26.pdf#page=4).
One approximation suffices, with successive subsequences for the finite list.
A fixed relation survives generator edits since its error costs at most the sum along its fixed path.
For varying powers C556 instead uses representatives of classes in the finite component groups.
Their products cost at most twice the repair and agreement tolerance, uniformly over all pairs of indices.
In the comparison on a smaller component \(D\), \(Q_s\) permutes \(D\) and \(P_h\) is injective on the whole set.
Consequently the translation average in C556 (8) costs at most \(2b_D\) even if \(P_i\) moves \(D\).
Expansion of the agreement set then puts \(q_D(s)\) uniformly near zero or one.
The shifts with \(q_D(s)<1/2\) are closed under addition and contain \(1\).
Taking the order and, when even, its half on each larger component gives divisibility and equality of the two-adic exponents by (9).
Pulling back a conjugate decomposition gives divisibility both ways.
Finite subgroup images use the actual fixed orders.

For the commutator take the image on \(2\mathbb Zj\) as smaller subgroup.
If finite, \(Z(j)\) has finite even order since odd order would make it a power of its square.
Otherwise let \(O\) be the union of retained components where the class of \(Z(j)\) has odd order and put \(X=\tau_x\).
On \(O\) the square of the power family in C553 agrees with the smaller subgroup word for \(Z(2j)\) up to vanishing global error.
The conjugate family has the same property on \(X^{-1}O\) because \(x\) centralizes the smaller subgroup.
Both squares preserve the smaller components up to vanishing error.
In C553 (7) the component comparison gives a subgroup of shifts containing \(2\), hence \(1\) for odd period.
After completion within components, the increment estimates (8)–(10) give a second subgroup of shifts there.
Either it excludes \(2\) and the squares disagree almost everywhere on that component, or it contains \(2\) and hence \(1\), giving agreement of the first powers almost everywhere.
Thus on \(O\cap X^{-1}O\) the first powers agree off vanishing global mass.
Separation of \(xZ(j)\) and \(Z(j)x\) forces this intersection to have vanishing weight.
Thus the even set \(Y\) has weight at least \(1/2-o(1)\).
Neither comparison sums approximation errors over a growing period.

Inverse doubling decrements \(p_\alpha>0\) by one, preserving the threshold \(\max(1,p_\beta)\) for \(\beta\ne\alpha\) or \(\max(1,k(z))\).
Invariance of the uniform law thus excludes positive ties up to vanishing error.
Transport by the shear excludes \(k(a+z)=k(z)>0\) as well.
On \(Y\), first using \(z=j\) and then all residuals yields a unique positive maximum strictly above every residual exponent.
The sum identity \(sa=a+\sum_i r_{s,w,i}\) preserves this maximum across a step.
A subset sum reaches it exactly when the winning pattern belongs to the subset, unchanged by adding a residual.
This gives \(\alpha_{\tau_{g_s}\xi}(w)=\alpha_\xi(ws)\).
Changing the vertex gives the inverse step and removing rightmost letters stays inside the prescribed ball.

Completion on \(Y\) loses a vanishing fraction for each fixed word since its relative size stays bounded below.
In particular the cover letters approximate their actual image \(H_0\) with both identity and nonidentity tests, even when that image is finite.
On adjoining the regular actions of separating finite quotients of \(H_7\), fixed fractions multiply and coloring errors are unchanged.
The resulting approximation is for the infinite diagonal image of the cover, with the required Kazhdan constant, distinct letters and asymptotic commutation with \(B\).
It requires no soficity of the cover.

In C493 the [AT26 groupoid estimates](../../literature/pdf/AT26.pdf#page=11) compare rows uniformly per arrow, while [Proposition 4.5](../../literature/pdf/AT26.pdf#page=14) initially compares each fixed word in vertex weight.
Restricting to arrows with good targets and using the uniform size ratios within one connected family reconcile these estimates.
The difference distribution is asymptotically uniform off zero conditional on positive limiting mass there.
For limiting mass \(p\) off zero, expansion excludes invariant vectors in the span of the centered indicator translates and fixed relations act trivially on these bounded translates.
Thus \(\kappa^2p(1-p)\le2p(2^{a_0}-1)/(2^{7a_0}-1)\), giving zero or \(p>3/4\).
The uniform distance gap and common precomposition give partial bijections of classes.
One witness supplies all loops and the forbidden \(J\)-loop at once.
The number of lost thresholds per class is at most its size minus its surviving arrows for that signed letter.
Averaging and completing the partial bijections now give unweighted finite actions with passing fractions tending to one.
This forces halting for the original machine, with no restriction on torsion in the detecting group.

### The specified group and the mixed products in the halting case

For each nonzero residual of C576 there is a translated basis coordinate of coefficient one outside the identity positions.
This permits the basis changes separately for each incidence, including the doubling and shear inverses over the dyadics.
The \(x\)-edge uses the separate even integer test.
Normal form leaves \(2|a|\) stable letters in the \(a\)-th power of the commutator.
Transversal words for the congruence quotient need no stable letters, so the kernel generators including the marker cost at most two each.
This proves the power length bound used in the amalgams.
The linear congruence kernels admit no torsion by the depth increase under cubing and preservation under powers prime to three, followed in the polynomial factor by the lowest nonconstant homogeneous term.
The projection onto the additive row and column coordinates has torsion-free central kernel in the Heisenberg group.
Together with the tree action this gives torsion-freeness of \(K_e\).
If \(K_e/N\) detects the marker, intersecting the finitely many conjugates of \(N\) in \(P_e\) preserves detection.
The kernel quotient embeds in a finite product of the original images and its extension by the finite quotient is sofic when those images are sofic.
Hence the preceding obstruction passes to the specified kernel.

In the halting case C577 proves soficity of the **whole** \(P_e\).
The finite acting images retain the exact coloring and eventually separate all positions of any finite set of normal forms, including the positions needed for the edge membership tests.
The vertex retains the original \(\Lambda\)-coordinate.
In the kernel of the finite action, moving transversal elements to the right gives the translated loops, and projection forces equal representatives in any prospective pinch.
For the level-three kernel the linear representatives commute with every loop.
These give the two different kernel descriptions without requiring one finite quotient to factor through the other.

The indicator map \(P\) kills each residual by the exact coloring rule.
The right transition \(m'=mM_t^{-1}\) gives \(m'P\theta_t=mP\) on the incidence.
The triangular action has right Følner sets by inversion of the left sets in C557.
A finite collection of paths therefore stays inside with arbitrarily high probability.
One dyadic lattice contains both sides of all the required pinches.
On the restricted source and target of C577 (8) the finite image kernels agree by the preceding identity and by \(E_t\cap bD_n=bE_t\) for the direct summands at odd modulus \(b\).
For \(x\) the automorphism is the identity.
Odd reductions detect every specified nonzero complementary coordinate, even for an unrealized pattern.
On the remaining \(j\)-line, \(mP(\lambda j)=(0,\lambda\mathbf1)\) vanishes modulo the even lattice exactly for \(\lambda\in2\mathbb Z\).
The image of the chosen lattice is finite as its denominators are bounded at each of the finitely many states.

These checks preserve required pinches and exclude new ones in the auxiliary graph with finite vertex.
Closing the finitely many paths under the vertex action gives free orbits of corresponding source and target subgroups of equal size.
Matching the unused orbits equivariantly extends each stable letter and preserves every tested path from the identity.
In the regular finite image a nonidentity path value moves every point of the starting fiber.
After completion at the boundary, the fixed table has arbitrarily small error.
Finite extension and eventual separation give the result for \(P_e\).

For products of different halting inputs the truncated left concatenations multiplied by three detect each fixed nonzero polynomial on the empty word vector eventually.
Independent blocks handle the separate alphabets, linear and free factors, repeated indices and any additional three-adic subgroup.
The ambient level-three groups are torsion-free analytic pro-three groups, so the discrete rank statement in JZ19 and marked convergence with determinant constant zero apply.
The triangular representation in C578 detects the product of the Heisenberg kernels with diagonal layers of finite image or dimension at most three, as required in C428.

For each graph replacement the other factors are sofic and can be restricted to countable groups by finite support.
The finite action kernel and the trivial amenable subgroup in C459 give the first incidence comparison.
For a dyadic summand, odd quotients of its complement fix the common subgroup and eventually preserve nonmembership.
The mixed amalgams embed in the product of that subgroup with the amalgam of finite semidirect products over their common finite action image.
Thus the pure and mixed limits in C460 have sofic approximants and the common determinant bound.
The \(x\)-edge also uses finite-index comparisons in the increasing lattices on the \(j\)-line, giving finite invariant coset tests and commensurable conjugates.
All incident groups inherit integral ranks from the current vertex product and hence have rank closed regular closures.
C417 (5) transfers integral nullities through each replacement, and C476 passes the ranks to the limit.
For the row amalgams C459 applies to the common cyclic subgroup with the remaining sofic product as coefficient group.
The same graph argument and passage through finite subamalgams give exactly the mixed assertion of C579.
These deductions use the mixed hypothesis at the preceding stage each time.

### Effective tests and the diagonal program

On any finite marking the decreasing polynomials of C466 vanish at zero and converge at positive \(t\) to \(\log t\).
The squared sum of absolute coefficients, enlarged to at least one, bounds the Gram spectrum.
The Gram logarithm is twice the omitted-zero logarithm, so monotone convergence of the differences detects every negative value including \(-\infty\) by a strict rational violation.
Under \(D(Q)\) the same tests hold with a sofic extra factor by replacing its labels by permutation matrices, dividing the trace by the model size and passing to the limit on each fixed polynomial.
The original norm bound remains valid for these substitutions.

For C575 (5) the mass of the Gram law in \((0,2^{-j}]\) is at most \(k\log M/(j\log2)\le2kM/j\).
The complementary error tends to zero as \(n\) increases at fixed \(j\).
Consequently the intervals detect failure of divisibility by the field degree.
Restriction of scalars gives the sum over embeddings, with equal summands by C469 under \(D\).
Clearing denominators, padding and C476 then give all rectangular complex ranks.
Every realizable three-adic test is enumerated by C559, since rational specializations sufficiently close to a solution's transcendence basis preserve the required divisibilities with nonzero denominators, and the valuation bound \(v(f(a))>2v(f'(a))\) gives the needed nearby root.
The finite certificates preserve both integrality and every specified inequation.
Each such factor is residually finite, so the determinant premise for these rank tests follows from \(D(Q)\).
If that premise fails for some \(Q\), the conjunction already fails.
Dovetailing over the finite products, repetitions and certificates therefore semidecides failure of (4).

Preparation uses only the code of \(e(x,i,j)\), allowing bounded simulation in a verifier.
It never waits for the computation being encoded.
The group is defined on a flag too, by the cyclic substitute.
For the other inputs the equal-label recursion of C578 splits at the first nonempty symbol, counting each pair once including the all-empty case.
The diagonal sum of squares tests exact vanishing.
A reduction has linearly many joins and pinches, linear support size and quadratic bounds on label lengths and integer bit sizes with constants computable from the finite data.
The fixed-depth loops give a common polynomial exponent.
All these statements hold before any halting hypothesis.

Thus \(\mathcal B(x)\) is a uniform semidecision on every input, and the three-argument program has an ordinary fixed code \(d\).
If \(\mathcal B(d)\) held, every machine \(e(d,i,j)\) would halt irrespective of the other simulation.
Every pruning would retain a pattern and the mixed results just checked would give (4) simultaneously for the entire list (5), contradicting both possible reasons to halt in \(\mathcal B(d)\).
This proves absence of flags and all of (4) for that list.
No product inference for separate nonsofic factors or oracle for the word problems is needed.

### The two markings and the ambient estimates

In the first construction the exponent search in a syllable of length \(N\) stops at \(|k|\le N\).
Transfer to an adjacent factor cannot increase length and reduces the number of syllables.
With \(q=\lfloor\log_2(4N)\rfloor\) for \(N\ge1\), the records completed in the first \(q\) steps are exactly those with \(P_n\le4N\).
All their unary constants and algorithm descriptions fit within that output.
The other positions remain separated under all shifts of size at most \(N\).
Their infinite cyclic coordinate forces every translate exponent sum to vanish, including after any row projection.
Once these sums vanish, only polynomially many sites, intervals and prepared syllable tests remain.
Comparing a projected row label costs polynomial time in the binary index length as well.
Beyond the largest row index in those finitely many records all visible letters project to \(z\).
The isolated tests still agree, which gives the claimed computable marked convergence to the group with cyclic base and two shifts.
That group is solvable by the bounded derived length of the bases.

A total row gives a sofic cyclic amalgam by amenable amalgamation and finite tables, hence a sofic \(L_i\).
A nontotal row has an embedded factor killing its common word in every sofic image.
Restriction gives the same obstruction in \(L\) and composition with the marked epimorphism gives it in \(L_i\).
The common word still has infinite order there by normal form and the embedded row.

For (7), the odd displacement \(2^n-1\) forces the smaller support position to be \(1\), hence the larger to be \(2^n\).
The commutator at the overlap evaluates to \(p(h_n)(k)p(h_n)(k-1)^{-1}\), equal to \(h_n\) at zero alone.
Cancelling \(V_1\) thus embeds the required pair in a single copy of \(L_i\).
Projection onto that row extends coordinatewise through both shifts, so for a total row the image in the torsion-free sofic target detects the word with infinite order.
For a nontotal row restriction to the embedded copy kills it in every sofic image.
A nowhere defined program gives nonsoficity of \(G\), excluding generation by one element.
Torsion-freeness passes through both bases and cyclic quotients.
At this second stage the support positions are ordinary powers of two.
Every visible row has index at most \(q\), and the previous uniform polynomial test applies directly to its explicit words.
The reductions may output much longer words, but they terminate for every index.

For powers of \(C\), finite supports use finite products of rows already covered by (4).
The extra cyclic factors preserve \(D\) by soficity and integral ranks with \(H\) by C509.
At each unrestricted base, finite projections separating successive word balls give marked convergence with \(H\) unchanged.
The common determinant bound on these projections permits C476 even for nonsofic rows.
Compression to boxes in the shift coordinates preserves every fixed Gram trace in the limit after division by the box size, since only a vanishing boundary fraction can lose paths.
For ranks C509 (1) gives a limit of integer rank differences for the complex sections through each cyclic extension.
This proves both properties on all powers after both shifts.
Every mixed product in the statement embeds in such a power.
Right cosets preserve the regular laws and the diagonal sum trace.
For an arbitrary extra group with the finite table property, embedding successive balls including their prefix products gives the required marked limits on each finite tuple.
Finite congruence reductions also give soficity of this extra group.
All cardinalities are therefore allowed.
Subtracting the rank from the column count gives the nullity, and adjoint transpose exchanges the right and left kernel conventions while preserving trace dimension.
The [torsion-free division criterion](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) therefore applies to each power of \(G\).

### Complexity, recognition and source scope

For a recursively presented marking the first \(n\) steps give only finitely many relators, and each occurs eventually.
The test asking for a permutation tuple at each \(n\) is \(\Pi^0_2\).
A detecting image supplies the tests by approximating the finitely many word paths.
Conversely a common convergent subsequence of moved fractions exists by countability.
The zero limits form a normal subgroup containing the relators and excluding the detected word.
For a fixed finite multiplication table in the resulting quotient, each distinct pair has difference moving a fraction bounded below eventually.
Taking a common Cartesian power reduces the fixed fractions to the required tolerance and increases each product error by at most that fixed power as a factor.
Choosing the index late enough gives the sofic approximation.
The additional tests on each \((v,k)\) force \(v^k\) in the kernel to imply \(v\) in it, precisely the required torsion restriction.
They are necessary on finite lists in a torsion-free target as well.

Relators on an ambient pair are uniformly enumerable by substitution and finite proofs.
Allowing such a triviality proof instead of a detecting tuple inside each existential test works because a nontrivial word can never supply that proof.
All words can be included in the universal quantifier.
Finitely many detecting quotients together separate all pairwise differences on a prescribed table, proving the converse for subgroup soficity.
Totality is \(\Pi^0_2\)-complete by coding witness search for each input.
Consequently (3) gives the two asserted many-one degrees with the correct polarities.
The embedding in \(V_*\) uses a recursively presented torsion-free \(G\) and only two fixed image words.
It preserves the subgroup question without requiring extension of detecting maps or a word algorithm for \(V_*\).

Nonhalting reduces to totality by testing failure to halt within the input time and to nontotality by ignoring the input.
Thus neither class is computably enumerable.
For [Rauzy, pp. 30–31](../../literature/pdf/Rau22.pdf#page=30), decoding the two words and testing their quotient gives the required output zero for equality and one otherwise.
With the usual effective program numbering the resulting program index \(m\) gives the valid two-generator name \(2^2(2m+1)\) uniformly.
The prime factor prescription on p. 30 describes positive codes.
If zero is also allowed, a fixed computable convention such as the empty word for this spare code suffices.
The argument concerns recognition on valid names, with no complexity bound on decoding.
I verified the question on [p. 108](../../literature/pdf/Rau22.pdf#page=108) and [p. 118](../../literature/pdf/Rau22.pdf#page=118).
Either proposed recognizer would recognize the corresponding index set on the supplied names.

I found no unresolved source or attribution requirement affecting these conclusions.
I accept the cited external theorems at the uses above, including the compression ingredients with the indicated qualifications.
I checked the selected passages and used the recorded source inspections and supporting reviews for the remaining inputs at their stated scopes.
I did not reprove all the literature or underlying rank theorems, implement the algorithms or assess priority.
The proof gives no finite presentation of \(G\) or the rows and no estimate on the whole of \(V_*\).
It does not settle the universal contracts of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0004](../../tasks/Yin_T_A0004_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0580_v1.md#decision-initial) | The open decision of 2026-12-14T08:25 UTC with the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0580_v1.md#statement) | All group, trace, power, extra factor, word, convergence, complexity and recognition assertions, including the two restrictions on targets and ambient groups. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0580_v1.md#argument) | Whole proof of (1)–(7), the simultaneous semidecision, both sparse constructions, the two upper and lower bounds and the coding of valid names. |
| [Finding](#finding) | [C576](../../claims/Yin_C_A0576_v1.md#statement) | Uniform preparation, both flag cases, torsion-free kernel and obstruction for arbitrary sofic solutions as in [R521](Yin_R_A0521_v1.md#finding). |
| [Finding](#finding) | [C577](../../claims/Yin_C_A0577_v1.md#statement) | Exact coloring, translated loops, full graph approximation and kernel limits as in [R522](Yin_R_A0522_v1.md#finding). |
| [Finding](#finding) | [C578](../../claims/Yin_C_A0578_v1.md#statement) | Power length, effective polynomial constants, normal core and the halting mixed products with repetitions as in [R523](Yin_R_A0523_v1.md#finding). |
| [Finding](#finding) | [C579](../../claims/Yin_C_A0579_v1.md#statement) | Uniform syllable tests, both shifts, row projections, soficity and mixed ranks as in [R524](Yin_R_A0524_v1.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#argument) | Effective tests for all three-adic factors, arbitrary sofic factors, local table limits and shifts with only the determinant bound as in [R503](Yin_R_A0503_v1.md#finding). |
| [Finding](#finding) | [C575](../../claims/Yin_C_A0575_v1.md#effective-tests-and-the-universal-marked-quotient) | Rank intervals (5) with their determinant premise as in [R520](Yin_R_A0520_v1.md#finding). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational majorants, Gram normalization and the zero endpoint as in [R410](Yin_R_A0410_v1.md#finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Shift convention, soficity and finite extensions as in [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [C555 on powers](../../claims/Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree) | Finite projections and the box trace argument as in [R498](Yin_R_A0498_v1.md#finding). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Formula (1) for successive complex section ranks through each shift as in [R452](Yin_R_A0452_v1.md#finding). |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Algebraic rank limits and convergence on fixed finite markings with constant zero as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | The embedding of recursively presented torsion-free groups into the fixed finitely presented group as in [R506](Yin_R_A0506_v1.md#finding). |
| [Finding](#finding) | [C495 on nonhalting](../../claims/Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | The diagonal nonenumerability argument for empty input. |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 v3, Theorem 2.3(3), with complex coefficients and torsion-free powers. |
| [Finding](#finding) | [Rau22](../../literature/pdf/Rau22.pdf#page=108) | Problem 5.4.25 and its repetition as Problem 6.4.7 on p. 118, with the numbering on pp. 30–31. |
| [Finding](#finding) | [C495 on games](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Perfect signed strategy and recovery on the antisymmetric space, including the source limits in [R440](Yin_R_A0440_v1.md#finding). |
| [Finding](#finding) | [BCV24](../literature/BCV24/Yin_U001.md#bcv24-u001) | Effective verifier, perfect completeness, weak threshold and corrected compression estimates. |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#argument) | Uniform row estimates and passage to ordinary actions as in [R435](Yin_R_A0435_v1.md#finding). |
| [Finding](#finding) | [C494](../../claims/Yin_C_A0494_v1.md#argument) | Matrix words and the binary function table of [R436](Yin_R_A0436_v1.md#finding), with the seven blocks of C558. |
| [Finding](#finding) | [C553](../../claims/Yin_C_A0553_v1.md#odd-roots-for-two-approximate-actions) | Odd cyclic comparison and the even mass argument (12) as in [R496](Yin_R_A0496_v1.md#finding). |
| [Finding](#finding) | [C556](../../claims/Yin_C_A0556_v1.md#argument) | Inclusion, conjugation, finite images and varying orders on the same models as in [R500](Yin_R_A0500_v1.md#finding). |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#argument) | Property (T) on the integral coordinates, central comparisons, triangular action and incidence arguments as in [R501](Yin_R_A0501_v1.md#finding). |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#argument) | Explicit cover, diagonal image, finite relations and congruence factors as in [R502](Yin_R_A0502_v1.md#finding). |
| [Finding](#finding) | [EJZ10](../literature/EJZ10/Yin_U001.md#ejz10-u001) | Size-seven bound and reordering for the integer case. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#statement) | Equal ranks under conjugate embeddings as in [R411](Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Graph formula, finite-index comparisons and coset action as in [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Filtration on the triangular representations as in [R370](Yin_R_A0370_v1.md#unipotent-extensions). |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Amenable subgroup in the sofic factor of (2) as in [R401](Yin_R_A0401_v1.md#coefficient-descent). |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Second transfer with separate and mixed odd reductions as in [R402](Yin_R_A0402_v1.md#filtration-limits). |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Original determinant bound for sofic groups with zero omitted and the matrix trace summed. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Discrete complex rank on the ambient congruence groups and their subgroups. |

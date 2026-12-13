---
author: Yin
---

# Independent review of local coloring rules and detection in sofic quotients

## Finding

At 2026-12-13T20:49 UTC I found all four conclusions of [C492 v1](../../claims/Yin_C_A0492_v1.md#statement) proved at their stated scopes.
I reviewed the whole file at its [initial decision](../../claims/Yin_C_A0492_v1.md#decision-initial) of 2026-12-13T20:45 UTC, with unfiltered Git blob hash `fe639d566a2ff168faeb015064238675074b7129`.
I was a separate Codex reviewer for Yin and had no part in developing the argument.
I received the fixed candidate, hash and review assignment without the development discussion, an author defense or a proposed verdict.
I formed my findings from the candidate, [A0007](../../tasks/Yin_T_A0007_v1.md#contract), the selected mathematics and the sources before consulting earlier reviews.
I then compared the relevant scopes of [R410](Yin_R_A0410_v1.md#finding) and [R408](Yin_R_A0408_v1.md#finding) and consulted R405 for format.
No earlier review supplies a verdict on this construction.

The two implications in (2) leave room for systems admitting arbitrarily accurate finite models without any exact one.
Conclusion 2 assumes the universal implication in A0007.
Conclusion 4 supplies a conditional obstruction and leaves the required displacement bound open.
There is no decision here on A0007.

### The presentation and finite images

For an empty pattern list the chosen trivial presentation kills \(j\), and no exact model exists on a nonempty set.
Otherwise the scalar and middle generators with the unit of (3) separate the two diagonal parameters.
Right multiplication of each basis column by a middle block gives every \(U\), left multiplication gives every \(V\), and \(UV\) gives every \(Z\).
The outer scalar acts identically at the two ends of \(Z\), so this block is central even over a noncommutative middle algebra.
Theorem 6.9 of EJZ10 applies to this finitely generated associative unital algebra over \(\mathbb Z\) with \(n=7\), \(x_0=1\) and sole structure constant \(1\).
Relations (E1)–(E6) give the required finitely presented Kazhdan cover.
The three-index commutator lifts products in the correct order.
For opposite indices the reverse block product vanishes, hence so do both alternating triple products, leaving \(Z(u)E_{ii}\) as the sole term beyond the identity.
Multiplying over the diagonal gives the requested scalar word.

Centrality is separately imposed on the lifted words.
The two directions of conjugation on the finite generating set give both inclusions for the image of the cover.
This needs no assertion that the substitutions on the free ring are automorphisms.
In a finite image of the cover the equality of the orders of \(a_\alpha\) and \(2a_\alpha\) forces each order to be odd.
The commuting sum \(a\) and its conjugate \(a+j\) then have odd order, so their difference has odd order and \(2j=0\) forces \(j=0\).
Thus detection implies an infinite finitely generated Kazhdan image of the cover.

### A detecting quotient from a finite model

The cycle and one coordinate projection give all matrix units, including for a one-point model.
The resulting ring surjection induces a surjection on elementary groups by lifting individual entries.
The first coordinates of the projected pattern columns sum to \(I_m\), and \(I_m/2\) in the second coordinate has exact order two modulo integral matrices.
The triangular matrices in (6) multiply with lower left entry \(f t^{\pi h}+\pi e\) after transporting the second factor.
Their action preserves the product in (3) because the left multiplier commutes with the outer scalar and sends \(uv\) to the product of the transformed \(u\) with \(v\).
The shear adds a multiple of the vanishing first evaluation on \(J\), and permutations preserve integral entries.
The inverse transformations preserve \(J\) as well.
The specialized substitutions therefore give the required automorphisms on the quotient.
On the disjoint projections the dilation acts by \(t\) only on its own summand, hence by \(2\) after evaluation.
The shear adds \(j\) to their sum.
Transport by \(\sigma(s)\) sends the set with color \(i\) at \(ws\) to the set with color \(i\) at \(w\).
This checks (4), while the exact model gives \(R(g_s)\).

In the finite reduction \(d>2N\) prevents exponent collisions even at the endpoints.
A single large \(M_0\) preserves the finitely many failed block equalities and exceeds all absolute first evaluations under test.
For \(-N\le i\le N\), the number \(2^NM_0 2^i\) belongs to \(M_0\mathbb Z\) and to \(\mathbb Z\).
The additive test on reduced entries is consequently well defined, with precisely the intended kernel on the tested central elements.
The image of its kernel under \(z\) is central, so taking the group quotient requires no multiplicative evaluation on the cyclic ring.
Testing differences and product discrepancies now gives the finite table embedding, as in the scalar construction of C467.

For a fixed left multiplier of \(M\), the exponent vector loses only a bounded boundary width in each of the fixed \(m\) coordinates.
Conditional on that vector, the added polynomial has bounded support size and bounded coefficients, with its exponents inside \([-2n,2n]\) for large \(n\).
Thus the loss among coefficient choices is \(O(1/n)\) even though the number of available coefficients grows.
In (7) the second translation of the composite uses the identity
\[
 ((gg'u)^{-1}\cdot h)((g'u)^{-1}\cdot h')
   =(gg'u)^{-1}\cdot\bigl(h(g\cdot h')\bigr).
\]
All these products may be included in one finite table for each \(n\).
The partial bijections have complements of equal size, and for each fixed product the excluded starting points lie in a vanishing union of translated boundaries.
On the interior, \(g\ne1\) changes the first coordinate, while \(g=1\) and \(h\ne1\) give a nonidentity regular translation by injectivity of the table.
This verifies the sofic approximation and its restriction to the detecting image without requiring an action of \(M\) on a common finite quotient of the kernel.

### Recovering the colors

The restriction to \(\Gamma\) is a sofic approximation, with left actions obtained by inversion from the right-action convention of JZ19.
The labeled edits of AT26 change a fixed word on a vanishing fraction of vertices.
For each fixed normalizer the conjugation tests therefore bound the crossing edges of the component coloring by \(o(|V_n|)\).
All classes other than a largest class have at most half the component size.
Expansion bounds their combined mass by the stated crossing estimate.
Applying the same argument to the inverse gives mutual choices on vertex mass \(1-o(1)\), with the sum of both overlap losses \(o(|V_n|)\).
Markov's inequality for vertex weights localizes these losses and all finitely many word tests before the repair scale is chosen.

In BJ26 Lemma 2.1 the scale can dominate this common local error for any fixed repair factor.
The agreement dichotomy follows from the boundary of the agreement set, bounded by the sum of the two defects.
For a map within one component the missing domain and range fractions coincide and are bounded by the equivariance defect.
The scale choice in KT26 Lemma 4.2 and AT26 Proposition 3.3 and Lemma 3.4 thus applies with the same component as source and target.
One can take the factor larger than all the fixed word-length sums and the constants for composition and inversion.
No expansion of the ambient detecting quotient is required.
Two repaired representatives of the same prescribed product agree up to vanishing error, sufficient for the four-fifths criterion.
The movement and square tests give \(j\) order exactly two in the resulting groups.

For \(\tau\) representing \(h\), a pullback through the overlap has source \(C\).
The word tests on \(C'\) cost at most the sum of the selected word lengths times \(\varepsilon_n |C'|\), with an additional \(O(\delta_n |C|)\) for conjugation and omitted vertices by injectivity.
Here \(|C'|/|C|\) tends uniformly to one on the retained pairs and \(\delta_n=o(\varepsilon_n)\).
Restriction and repair preserve the agreement dichotomy, and the missing intermediate points in a composition have vanishing relative mass.
This gives the injective homomorphism \(H_{C'}\to H_C\) of BJ26 Lemma 2.2 simultaneously for the required finite list, taking \((h\cdot x)_{C'}\) to \(x_C\).
Injectivity suffices for equality of orders in (8).

Write \(p_\alpha=k_C(a_\alpha)\) for the exponent of two in the order of the class of \(a_\alpha\).
Use \(h=d_\alpha^{-1}\) and \(x=2a_\alpha\) in (8).
At the transported vertex only \(p_\alpha\) drops to \(\max(p_\alpha-1,0)\), away from a set of vanishing mass.
For \(m=1\) and for \(m=\max(p_\beta,1)\) with \(\beta\ne\alpha\), strict inequality with \(m\) after transport is equivalent to weak inequality before it.
Uniformity of the transported vertex gives \(\Pr(p_\alpha=m)=o(1)\) in both cases.
Finitely many such comparisons exclude a positive tie and a maximum of one, including the single-pattern case where only the first test is needed.
At a unique positive maximum \(p\), multiplication by the product of the odd parts followed by \(2^{p-1}\) kills all other terms and leaves a nonzero top term.
Consequently \(k_C(a)=1\) has vanishing probability.
When all \(p_\alpha\) are zero, \(k_C(a+j)=1\), and (8) with \(h=b_0^{-1}\) and \(x=a+j\) would give the same value for \(a\) at the transported vertex.
Uniformity excludes that event as well.

Hence (9) holds simultaneously for all the finitely many subsets.
For any generator \(s\) one may sum (4) over the colors at \(w=1\) since \(l\ge1\).
The resulting invariance of \(a\) lets (8) compare the subset sums to the same maximum, giving exactly (10).
Changing the vertex and interchanging \(w,ws\) gives the inverse step.
For a reduced word \(ws\), the color at \(\sigma_n(ws)v\) is read by applying the prefix \(w\) at \(\sigma_n(s)v\), in the order required by (10).
Only finitely many translated exceptions occur, and adding the relator errors proves the second implication of (2).

### The separator and the displacement hypothesis

The presentation has finite rank with at least one generator even in the trivial case.
The selected part of C466 uses rational polynomial majorants decreasing to the logarithm with value zero at zero.
On the Gram matrix the limiting trace doubles the logarithmic integral in A0007, with the matrix trace unnormalized.
The normality constraints, relator bits, determinant tests in every size and negative bit for \(j\) therefore express exactly a detecting \(D\)-quotient.
Compactness makes inconsistency equivalent to finite inconsistency, uniformly enumerable by exact finite Boolean tests.
ES05 Theorem 5 precludes a rejection in an exact case by (2).
Under A0007, absence of rejection implies the existence of models at every positive tolerance by the other implication in (2).
Running the searches in parallel until either succeeds therefore gives a total algorithm.
Either outcome is permitted in the intermediate cases, and only the enumeration of a model gives a yes.
Strict rational comparison is effective, and the reported size with default one on no gives the bound depending on the instance and tolerance.

For conclusion 4 the bound \(k\) must be computable from the test and gap on the separator's input domain.
The extra structure is required of just one witness in each perfect case.
Trying all subsets \(E\) of the finite ball needs no bound on \(|D|\).
In a perfect witness a tested loop gives identity displacement by hypothesis, and identity displacement fixes a point because the steps come from the same action.
Reversed edges can be labeled by formal inverses even with repeated group elements in the list.
Each tested permutation contributes at most one incoming and one outgoing neighbor, so the proposed marks distinguish every nonloop from its root.

Conversely the correct reverse label at the endpoint of a good forward step gives a left inverse on the good roots.
The permutation extension of this injection agrees there, and its inverse agrees on their image, of the same size.
Each signed step thus changes on fewer than \(\epsilon|X|\) vertices.
Taking preimages under prefixes of the corrected permutation paths bounds the total exceptional fraction strictly below
\(\epsilon(1+\sum_{w\in U}|w|)=\delta\), including the bad roots.
At each remaining root, the relator test closes every path with \(u_w\in E\) and the mark test separates the other endpoints.
This also covers the empty word, whose mark cannot differ from itself.
Accepting if some instance yields a model distinguishes the two promised cases under conclusion 2.
For finitely many weighted challenges the simultaneous test has rejection at least the mean rejection and preserves perfection on the positive support.
The alternating six-cycle illustrates the need for the action, since every orbit of an involution has size at most two.
With a bound on \(|D|\) itself, any orbit restricts all signed steps and preserves the perfect tests.

### Invariant laws and their limitation

The rooted coloring at a uniformly permuted vertex gives right invariance already on the free group.
For each fixed equality in the quotient, a finite product of conjugates bounds the failure probability by a finite sum of relator errors.
Countability permits imposing all such equalities and all translated pattern constraints almost surely in the limit.
For a free group the root and adjacent pair probabilities satisfy a rational affine system on their support.
Rational approximation there preserves positivity on the finitely many positive coordinates.
The coincident marginals after clearing denominators allow independent bijective matchings for each generator.
Equation (10) holds everywhere, with no relators left to impose.

For (11) both rings over the finite dual numbers are finitely generated unital associative rings, so EJZ10 Theorem 1.1 applies with \(n=3\).
It also applies to the integral elementary group, which is the indicated special linear group by integer row reduction.
Normality of \(K\) makes the projection onto its fixed vectors commute with \(G\).
Property (T) for \(K\) makes the projection of almost invariant unit vectors asymptotically full in norm, so property (T) for the quotient yields a nonzero invariant vector.
Positive elementary transvections compress \(K_+\) and generate the second factor as a group.
Each nonzero exponent is a positive multiple of a primitive integral vector, which can be completed to an oriented basis.
Transport and addition of monomials therefore generate \(K\) by conjugates of \(K_+\).
Reduction modulo \(m\) of both exponents and acting matrices is equivariant, and distinct exponents on any given finite support remain distinct for large \(m\), even over the ring with nilpotents.
This proves residual finiteness.

The elementary diagonal identity gives the scalar \(z_*\) since \(u^3=1\).
Both nontrivial powers have a nonzero negative monomial, so the scalar subgroup intersects \(K_+\) trivially and centralizes it.
The coset rule is well defined, and right translations permute the independent uniform choices with deterministic additive offsets.
The additional regular quotient actions preserve all color errors and force asymptotic freeness on every nonidentity word.
Thus the limiting representation is sofic and both generator graphs admit the decompositions in KT26 Proposition 3.1 by AT26 Theorem 2.5.
The compression condition checked above makes the proposition applicable.
Since the fixed diagonal algebra is normalized by \(G\), conjugating a fixed element first by \(g^{-1}\) shows that each \(gK_+g^{-1}\) fixes it pointwise.
Hence \(z_*\in K\) fixes all three color projections.
Yet (11) cycles them, and a permutation cycling the colors up to vanishing error forces their limiting masses to be \(1/3\).
The orthogonal projections are therefore distinct, a contradiction.
Taking increasingly long finite relator prefixes with errors below \(1/n\) would give precisely this forbidden sequence.
For the obstructed prefix the quotient onto \(G\) still pulls the invariant law back to an allowed one.
The conclusion requires existence of a finite prefix and a positive gap, with no effective extraction claimed.

### Sources and limits

I checked the cited statements and their parameters in the editions identified below and accept the external inputs at these scopes.
For the component arguments I checked the scale selection and agreement estimates in AT26 and KT26, the matching and pullback proof in BJ26 and the normalization proof in KT26.
For the determinant theorem I compared the ES05 inspection with Proposition 6.1 and Theorem 5.
I did not reprove the full external theorems or independently audit every cited foundation.
I found no missing substantive source input.
C467 and the extension observation in ES05 supply antecedents of locally verified steps.
Theorem E of KT26 treats fields and inspires the separate dual-number argument.
BCLV24 supplies the comparison with point-stabilizer tests only.
I found no use of its game reduction as a proof of the additional displacement condition.
This review makes no novelty claim and does not assess the completeness of the exploratory search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0492_v1.md#statement) | All four conclusions, including the two separate implications, finite images, strict tolerances and both conditional assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0492_v1.md#argument) | Whole argument from the presentation through the finite witness, component orders, separator, invariant-law example and displacement reduction. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0492_v1.md#decision-initial) | Open candidate and its declared dependencies and supporting inputs. |
| [Finding](#finding) | [A0007](../../tasks/Yin_T_A0007_v1.md#contract) | Original determinant convention and the scope of the conditional reductions. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Simultaneous word tests and inversion to left actions. |
| [Finding](#finding) | [EJZ10 cover](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | ArXiv v2, Theorem 6.9, pp. 39–40, integer coefficients and matrix size seven. |
| [Finding](#finding) | [EJZ10 elementary groups](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | ArXiv v2, Theorem 1.1, the three elementary groups of matrix size three. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=4) | ArXiv v1, Theorem 2.5 for all three decompositions, with the scale and groupoid construction on pp. 7–12 checked for the use in BJ26. |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=4) | ArXiv v1, Lemmas 2.1 and 2.2, pp. 4–6, finite groups, overlap, order transport and applicability to a fixed finite list. |
| [Finding](#finding) | [KT26](../../literature/pdf/KT26--arxiv-v3.pdf#page=5) | ArXiv v3, Proposition 3.1, pp. 5–7, diagonal algebra normalization, and Lemmas 4.2–4.3, pp. 8–11, for the component estimates. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Uniform enumeration of the determinant radical by finite inconsistency for the constructed presentation and word. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | ArXiv v2, Theorem 5, p. 18, the integral bound omitting zero singular values for sofic quotients. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#finite-local-models-of-the-kernel) | Antecedent of the Laurent reduction on finite tables, with the new block test checked here. |
| [Finding](#finding) | [ES05 closure](../../literature/pdf/ES05.pdf#page=3) | ArXiv v2, p. 3, amenable quotient closure for comparison with the direct construction. |
| [Finding](#finding) | [KT26 example](../../literature/pdf/KT26--arxiv-v3.pdf#page=15) | ArXiv v3, Theorem E and §5.2, pp. 3 and 15, source of the Laurent polynomial example. |
| [Finding](#finding) | [BCLV24](../../literature/pdf/BCLV24.pdf#page=38) | ArXiv v1, Definition 7.1 and Theorems 7.3–7.4, pp. 38–39, comparison with subgroup tests only. |

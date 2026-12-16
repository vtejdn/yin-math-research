---
author: Yin
---

# Independent review of small positive nullities in C780 v1

## Finding

At 2026-12-16T12:56 UTC I independently reviewed for Yin the [entire initial proposal](../../claims/Yin_C_A0780_v1.md#decision-initial) at Git blob `1bb985e84a1b1b39211dd49ecfcc75811cb650bf`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I formed my initial findings from the fixed proposal, the [A0005 contract](../../tasks/Yin_T_A0005_v1.md#contract), applicable rules and necessary mathematical inputs before consulting earlier proof reviews of those inputs.
I received no proposer dialogue, defenses or earlier verdict on the proposal.

The argument proves all three statements at their indicated scopes.
In (1) the word matrix stays fixed as the groups and their torsion bounds vary.
In (4) one group suffices after the construction, which may enlarge the original group.
The results give equivalent tests and consequences of a hypothetical failure.
They leave the universal rank assertion and the occurrence of a discrete nonintegral lattice for the torsion-free determinant-level quotient unresolved.

### Comparison and the common coordinate

The cocycle identity makes the right translations \(\delta_x\mapsto\omega(x,y)\delta_{xy}\) commute with the left action.
They are unitary and their translates of \(\delta_1\) give the basis, so the vector trace is faithful and its value on a kernel projection is unchanged under subgroup inclusion.
Traciality follows from \(\omega(g,g^{-1})=\omega(g^{-1},g)\).
The retraction used for the free product makes each new letter act without phases.

In (6) the two summands of \(U_w\) separate inputs according to whether multiplying by \(w\) cancels the initial letter.
On words beginning in a free letter, any nonidentity coefficient label in \(Q\) changes the initial syllable to one in \(Q\).
Thus in \(X^*PX\) each surviving pair uses the very same free letter and the scalar \(\tau(P_{ii})\).
For fixed \(k\) the deleted projections are mutually orthogonal with coefficients at most one, giving loss at most one from \(Np\).
Applying the calculation to inverse letters gives \(Y^*EY\le NeI\).
The triangle inequality on \(\operatorname{im}E\) gives the stated lower bound, strictly positive since \(N(p-e)>1\).
The adjoint of the restricted map is therefore onto \(\operatorname{im}E\).
Its restriction to \(\ker A\) removes trace exactly \(e\) by polar decomposition, proving (7).
For output projection \(1\) and domain projection of trace below one this also gives the required injective row.

In (8) amplification preserves the zero kernel of the restricted row, as seen by expanding in an orthonormal basis of the other factors.
The common value determines all input columns, and the commuting output projections on separate tensor factors have a product of trace \(a^m\).
Every tensor of actual row outputs lifts by taking a preimage in one factor at a time.
Their linear span is dense in the tensor product of the closed output spaces.
Polar decomposition thus gives \(a^m\) even for a nonclosed row image.
Repeating a shared coordinate and projecting back give bounded inverse identifications on the solution spaces, preserving the dimension.

### Fixed word matrix

The finitely many prime powers in the least common multiple can be witnessed by finitely many subgroups.
At \(\ell=1\) the two \(C_2\) blocks have equal trace weight, with kernel equal to the original kernel on the positive character and zero on the other.
After this adjustment the \(r\) averaging projections have summed trace \(r/l\), even when \(r\) exceeds the number of input columns.
Clearing their denominators by \(l\) preserves (7) and gives integral new rows.
The case \(r=0\) needs no subtraction.
Both choices of free letters can be made before selecting \(m\).
The tree action puts finite subgroups of the free products into conjugates of factors, and the included \(C_l\) realizes order \(l\).
For a finite subgroup of \(J_m\), the base intersection embeds in the product of its finite coordinate images and its cyclic image has order dividing \(m\).
The indicated wreath subgroup realizes \(ml^m\).

In the coordinates \(\delta_g\mapsto\delta_{t^{-i}g}\) for base labels \(g\), a site-zero label acts by its conjugate by \(t^i\), and the shift takes \(i\) to \(i-1\).
Hence (9) requires equality of the outputs in (8), also for \(m=1\) when the last equation vanishes.
The \(m\) diagonal tests at \(\delta_{t^{-i}}\) give identical trace values by right translation.
Dividing the base dimension \((\beta/l)^m\) by \(m\) gives precisely (2).

I checked the [two lists of C561](../../claims/Yin_C_A0561_v1.md#the-two-lists) against [R506](Yin_R_A0506_v1.md#finding).
The residue pairs keep the edge maps injective even for repeated or trivial markings.
The recovery words use only the positions and the fixed marking length.
The centralizers of the conjugate matrices representing \(j,j^2\) are nested and have equal dimension in every characteristic, killing both commutators and then both generators by rows three and four.
Vertex injection and the tree action preserve the exact least common multiple.
Finite presentations pass through each finite product, cyclic action and finite list of amalgamation relations.
Word substitution preserves integral coefficients, and passing to the Gram matrix preserves the kernel.
The ratio to the proposed bound in (1) is \(m^\varepsilon(\beta l^\varepsilon)^m\), tending to zero for \(0<\varepsilon<-\log\beta/\log l\).
The lattice assertion immediately supplies the reverse direction.

### Substitutions and the example

For the countable mixed identity free group, a finite disjunction of word equalities that fails in the free product must fail under some simultaneous substitution.
Taking the inverse free letters as variables gives \(N\) translates with coefficient \(+1\) per new entry before collecting equal labels.
The adjoints are legitimate since \(R\) contains the phases and is closed under conjugation.
An identity word reduces through original multiplications and inverse cancellations whose scalar factors survive substitution.
All other tested words retain trace zero.
Thus the Gram moments agree through each prescribed degree with a common norm bound.
Continuous majorants decreasing to the indicator of zero give a limit superior at most \(a-j\), and the rank bound for \(j\) new rows gives the matching lower bound.
Discreteness forces eventual equality.

Choosing \(j\) equal to the integer part for a nonintegral nullity above one puts its fractional part in the closure.
A nullity below one is its own fractional part, and the identity realizes zero.
Recurrence of positive multiples at zero gives inverses in the closed residue semigroup.
If it is infinite, arbitrarily small positive representatives and their multiples give density, which lifts by addition of integers.
If it has order \(q\), the residues already exhaust that finite group and discreteness forces attainment of all fractional representatives.
Direct sums then give exactly the asserted lattice.

In the example, moving the finite letters to the right gives the four conjugates of \(t\), whose reduced products are nontrivial by free product normal form.
Vertex stabilizers on their Cayley tree have order four, so bounded displacement has a uniform counting bound.
The rank-four free subgroup excludes virtual cyclicity.
A finite normal subgroup commutes with this free kernel by trivial intersection, and its projection to \(K\) acts trivially on the abelianization, forcing triviality by the regular permutation action.
The anticommutation sign on \(K\) survives rephasing while the first generator is a trace-zero involution, giving the half-dimensional kernel.
On \(kL\), multiplication by \(g\) changes coset to \(k'L\) and acts by the ordinary translation \(k'^{-1}gk\) with a constant sign.
Summing the four diagonal tests therefore gives four times the twisted nullity.
The bouquet of four loops has one trivial vertex with rank group \(\mathbb Z\) and identity inclusions at every incidence.
This meets the graph hypotheses of C399 v4, whose [cut argument](../../claims/Yin_C_A0399_v4.md#cutting-a-graph) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) give integrality over \(L\).
The resulting quarter lattice bound suffices without determining the exact step size.

### Characters, minors and products

The torsion-free quotient puts every finite subgroup inside \(C\).
The central projections sum to one, have trace \(1/l\) each and satisfy \(ce_\chi=\chi(c)e_\chi\).
The normalized basis in the proposal thus gives exactly the displayed multiplier.
Summing the normalized character nullities gives \(l\nu_H\), and isolating a lifted Gram matrix on one summand with identity elsewhere tests that character alone.
This works also for \(l=1\) and nonfaithful characters.

For a largest injective square \(D\) of size \(k\), the rank of the original matrix is nonintegral and at least \(k\), so there are extra rows and columns.
If bordering one fixed extra column by any extra row preserved rank \(k\), the new kernel on those \(k+1\) columns would equal the old one by inclusion and faithfulness.
Intersecting these equal kernels over all rows would put that column's range inside the closed range of the first \(k\) columns.
This cannot hold for every extra column.
Some border therefore has rank strictly between \(k\) and \(k+1\) by maximality, including when \(k=0\).
Vanishing of its first input on the kernel forces all remaining inputs to vanish by injectivity of \(D\).

The multiplication map \(C^m\to C\) identifies the central kernel of the product over \(Q^m\).
The defining relations intersect a single site trivially.
The product section multiplies the phases, so the normalized character trace is a tensor product.
Identifying the first inputs now gives \(1+mk\) variables, \(m(k+1)\) equations and full nullity \(b^m/l\) after isolation.
For each row the sum of absolute coefficients of its Gram contribution is at most the square of its own coefficient sum.
The projection has coefficient sum one and the added diagonal term costs at most two per input.
This verifies the linear estimates even with a shared first coordinate.
At any finite set of integer sites the central relations restrict to the very same product condition.
After adjoining the shift the quotient by \(C\) remains torsion-free by first projecting to \(\mathbb Z\) and then testing each site.
Restriction to the finite input labels together with \(C\) preserves the character computation by coset decomposition.

At the level selected by \(n_h\ge32m_h\) in C765, I checked the two cited arguments and the matching independent coverage in [R717](Yin_R_A0717_v1.md#finding).
The nonempty marked set gives the indicated property \((T)\) quotient, and the central generator before quotienting has infinite order.
The independent classes come from \(F_h\) and remain independent in the rational abelianization of \(F\).
Thus \(F_h\), and hence \(Q_h\), cannot be virtually cyclic.
The locally finite Cayley graph of the torsion-free hyperbolic \(Q_h\) gives the required acylindrical action with unbounded orbits and trivial finite radical.
For finite products the commuting fixed-space projections have product equal to the simultaneous fixed-space projection.
The sum of the displacement bounds divided by the respective Kazhdan constants can be made smaller than the norm of a unit vector, giving a nonzero fixed vector.
Finite presentations pass to the product and the quotient by the finite central subgroup.
In a finite image the kernel of \(1-\zeta\) on each length-\(j\) cycle consists of constant vectors even in characteristic dividing \(j\).
Thus \(n_h(1-1/j)\le m_h\) forces \(j=1\).
The group with the shift still surjects onto \(\mathbb Z\).

### The pencil

For an affiliated matrix \(Z=U|Z|\), let \(R\) invert \(|Z|\) on its support and vanish on its kernel.
Then \(RU^*\) is a partial inverse whose products with \(Z\) are the two support projections.
It identifies the algebraic kernel on columns with the module of the Hilbert kernel projection.
An isomorphism between two such modules is represented by a matrix between the projections with an inverse there, forcing the two polar supports to be the full projections.
This proves trace invariance in the Schur elimination, with products taken in the affiliated algebra throughout.
Consequently \(S\) has nullity \(b\), and functional calculus by \(s\mapsto s/(1+s)\) on \(S^*S\) gives a bounded positive contraction with the same kernel.

After adjoining \(x\), alternating centered monomials from successively distinct conjugates have a nontrivial reduced word in \(Q*\langle x\rangle\).
Their trace vanishes despite central phases.
Separate weak continuity extends this to the bounded von Neumann algebras.
Successive free intersections of the kernel projections have trace \(\max(1-i\alpha,0)\) after \(i\) terms, remaining zero once trivial.
Since \(1/2\le h\alpha<1\), each sum has rank \(h\alpha\) and the column is injective, including equality at \(1/2\).
Its range projection has trace one.
The first coordinate on this closed range has rank \(h\alpha\) and its Gram operator on the output is \(w\), giving the zero atom.
The kernel of the second coordinate has trace \(1-h\alpha\) and identifies isometrically with the one eigenspace of \(w\), since
\[
   \|(1-P)(\xi,0)\|^2=\langle(1-w)\xi,\xi\rangle .
\]

The site operators commute with the other sites and have product joint law in the chosen summand.
Only terms of shift exponent zero contribute to each moment of \(T\), with one weight per traversed edge.
These are exactly the expected closed-walk moments at zero, determining the law on \([-2,2]\).
A path of \(d-1\) vertices requires two zero edges and \(d-2\) unit edges, of probability \(\delta^d\).
Overlapping distinct paths of that length would require one edge to have both weights.
For the frequency \(a\), the squared coordinates \((2/d)\sin^2(\pi aj/d)\) sum to one over \(1\le j<d\).
The expected diagonal contribution over positions is thus \(\delta^d\), also for \(d=2\).
The resulting lower bounds apply individually even when different fractions give the same cosine.
Distinct atoms have total mass at most one.

The block constructions of C129 work in the chosen corner since each actual scalar inverse has an invertible Schur pivot and entries of \(D^{-1}\) use the original matrix pivot.
Adjoints reverse the product order and preserve invertibility.
For the Hermitian realization the complementary inverse has off-diagonal blocks \((A^*)^{-1},A^{-1}\) in that order.
Its correction to the first entry is \((UA^{-1}V+(UA^{-1}V)^*)/2\), leaving \(T-\xi\).
Lifting on \(e_\chi\) preserves adjoints since the twisted finite sums identify with that group-ring summand.
On all other characters the infinite order of \(x\) modulo \(C\) makes every nonconstant Fourier moment zero, so \(x+x^{-1}\) has no atoms.
The complement stays injective and both bounds in (5) acquire exactly the factor \(1/l\).

### Presentations and the two tests

Commuting the generators at zero with those at every nonzero offset imposes all cross-site commutations by shifting.
Commutation of the shift with \(C\) identifies its copies and gives the quotient by the finite lists of central elements with product one.
These relations can be enumerated from the recursive site presentation and chosen words for \(C\).
I checked the auxiliary construction (6) of C746 with [R697](Yin_R_A0697_v1.md#finding).
The diagonal and the finite relator pairs generate the fiber subgroup by conjugation and multiplication.
The centralizing HNN extension \(D_2\) is thus finitely presented and torsion-free by its vertex group and tree action.
The fiber subgroup intersects the first \(F\) in \(B_0\), so reduced alternations of the two copies have no pinch and the two prescriptions for \(\theta\) agree on their intersection.

For the new edge the first coordinate recovers \(a\), then the second recovers \(c\), and centrality ensures multiplicativity.
The stable letter fixes \(C\) pointwise.
Killing \(C\) preserves injectivity of both edge maps on \(A_0\) and leaves a torsion-free vertex group, hence a torsion-free quotient.
For every \(v\in B_0\), the two finite conjugacy lists imply both \(s_0^{-1}vs_0=v\bar v\) and \(s_0^{-1}vs_0=v\) by the two representatives in \(D_2\).
Thus all omitted relators follow, and the finite presentation embeds the original group with the same central subgroup.
The pencil and the products survive this inclusion by the subgroup trace calculation.

Any rank failure in the class therefore gives infinitely many distinct singular parameters in one group of the required class.
Their nonzero nullities tend to zero along distinct cosines by summability.
Squaring preserves these kernels within a fixed size and finite support.
Conversely the rank lattice gives the lower bound \(1/l\), and the Schur complement of any pencil in the test is an affiliated selfadjoint scalar minus \(\xi\).
Its distinct eigenprojections have summed trace at most one, giving at most \(l\) singular parameters.
The same argument covers a \(1\times1\) pencil with empty complementary block.

### Source verification and limits

I found adequate source support for the substantive uses.
I checked the following original passages and accept the cited statements at the scopes above.
I did not re-audit the full source proofs or the entire chains behind previously reviewed project inputs.

* [Luc22, arXiv v2, Definitions 14.1, 14.5 and 14.7, pp. 21–22](../../literature/pdf/Luc22.pdf#page=21) give the trace and dimension conventions.
  Inversion of basis labels converts right multiplication by \(g^{-1}\) into left multiplication by \(g\) and fixes the identity vector.
  The calculation uses support traces, avoiding the repeated summand in the printed Lemma 14.8.
  [MSY23, published §5.1, pp. 28–29](../../literature/pdf/MSY23.pdf#page=28) gives affiliated polar decomposition, support traces, square amplification and the unnormalized rank convention.
* [DW13, arXiv v3, pp. 22–27](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) gives the normal form, vertex embeddings and tree action without inversions for the injective edge maps here.
  [Chi14, arXiv v4, Theorem 2.2, p. 3](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) supplies the explicit embedding of a recursively presented group needed for the auxiliary construction in C746.
* [HO16, arXiv v1, p. 3](../../literature/pdf/HO16--arxiv-v1.pdf#page=3), [Proposition 5.3, pp. 26–27](../../literature/pdf/HO16--arxiv-v1.pdf#page=26) and [Corollary 5.10, p. 30](../../literature/pdf/HO16--arxiv-v1.pdf#page=30) match the two actions and the simultaneous substitution above.
  Both groups in the action argument are countable.
* [CK14, arXiv v3, (1.5)–(1.7), pp. 3–4](../../literature/pdf/CK14--arxiv-v3.pdf#page=3) gives the mass of the product law at one.
  Freeness fixes the moments of the positive compression from the two projection traces alone, so this formula applies to the faithful normalized corner trace without a factor assumption.
  The one eigenspace of the compression is precisely the intersection.
* For attribution I checked the [BHV08 draft of 23 February 2007, Theorem 1.3.4, p. 43](../../literature/pdf/BHV08--draft-2007.pdf#page=49) and [Proposition 1.7.8, p. 69](../../literature/pdf/BHV08--draft-2007.pdf#page=75) on quotients and direct products for property \((T)\).
  [JZLA20, arXiv v4, Corollary 6.2, p. 31](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=31) also gives complex integrality for free groups, since subgroups acting freely on their Cayley tree are free by [DW13, Theorem 3.19, p. 30](../../literature/pdf/DW13--arxiv-v3.pdf#page=30) and a nontrivial free group maps onto \(\mathbb Z\).
  These comparisons supply no additional premise.

I compared the one-sided estimate in C773, the atoms and [isolated paths of C246](../../claims/Yin_C_A0246_v1.md#isolated-intervals-in-the-regular-wreath-product) and the inverse expressions of C129 with their adaptations here.
The checks concern exact operator identities, traces and finite counts.
No numerical approximation or formal verification enters the conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A0780_v1.md#decision-initial) | Entire fixed candidate, its exact assumptions, arguments, selected inputs and limits. |
| [Finding](#finding) | [Statements](../../claims/Yin_C_A0780_v1.md#statements) | All three statements with the left convolution and summed matrix trace conventions. |
| [Finding](#finding) | [Fixed matrix](../../claims/Yin_C_A0780_v1.md#one-fixed-matrix-on-two-generators) | (1)–(2), quantifiers, marking, presentations and integral witnesses. |
| [Finding](#finding) | [Twisted algebra](../../claims/Yin_C_A0780_v1.md#on-one-twisted-group-algebra) | (3), coefficient ring, approximation, entry count, attainment and example. |
| [Finding](#finding) | [Central subgroup](../../claims/Yin_C_A0780_v1.md#a-prescribed-finite-central-subgroup) | Both constructions, (4)–(5), the two classes of groups and the determinant level. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) | Twisted compression, strict bound and dimension subtraction in (6)–(7). |
| [Finding](#finding) | [Common coordinate](../../claims/Yin_C_A0780_v1.md#identification-of-a-single-input) | (8), tensor kernels, output closures and dimension after identification. |
| [Finding](#finding) | [Cyclic action](../../claims/Yin_C_A0780_v1.md#cyclic-permutation-of-finitely-many-copies) | Both starting torsion cases, (9), exact trace, group embeddings and exponent comparison. |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_A0780_v1.md#what-substitutions-can-do-in-a-single-group) | Phase matching, moments, semicontinuity, rank bound and residue alternatives. |
| [Finding](#finding) | [Example](../../claims/Yin_C_A0780_v1.md#a-genuinely-twisted-discrete-example) | Free subgroup, action, radical, signs, half nullity and quarter lattice inclusion. |
| [Finding](#finding) | [Character](../../claims/Yin_C_A0780_v1.md#passing-to-a-finite-central-character) | Fourier projections, normalized trace, lifts and both implications. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_A0780_v1.md#a-square-submatrix) | Border argument, (10) and coordinate injectivity including the empty pivot. |
| [Finding](#finding) | [Products](../../claims/Yin_C_A0780_v1.md#products-retaining-the-same-finite-subgroup) | Product multiplier, dimensions, coefficient estimates, common group and torsion. |
| [Finding](#finding) | [Level](../../claims/Yin_C_A0780_v1.md#the-determinant-level) | Mixed identities, finite presentations, property (T) and finite images in all characteristics. |
| [Finding](#finding) | [Atoms](../../claims/Yin_C_A0780_v1.md#two-atoms-in-the-chosen-summand) | Affiliated elimination, positive transform, free intersections and both endpoint masses. |
| [Finding](#finding) | [Path and pencil](../../claims/Yin_C_A0780_v1.md#the-path-spectrum-and-the-other-summands) | Joint law, isolated paths, singular parameters, Hermitian realization and other characters. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_A0780_v1.md#retaining-the-central-subgroup-in-a-finite-presentation) | Recursive relations, enlarged edge, preserved central subgroup, quotient and finite presentation. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_A0780_v1.md#consequences-for-the-two-tests) | Both equivalences for the general and finitely presented classes, with the parameter bound. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0780_v1.md#inputs-and-limits) | Roles of the earlier constructions and unresolved universal questions. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#statement) | Uniform words, embedding, finite subgroups, trivial linear images and finite presentation. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) | Graph rank group for the four-loop bouquet with trivial groups. |
| [Finding](#finding) | [C765 level](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) | Selected level, central order, quotient geometry, property (T) and compression width. |
| [Finding](#finding) | [C765 classes](../../claims/Yin_C_A0765_v1.md#independence-in-the-free-kernel) | Independent classes from the subgroup of the selected level. |
| [Finding](#finding) | [C746](../../claims/Yin_C_A0746_v1.md#reaching-finite-generation-and-finite-presentation) | Auxiliary presentation, fiber subgroup, two embedded copies and quotient map. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Injective edge maps, normal form, vertex embeddings and tree action on pp. 22–27. |
| [Finding](#finding) | [HO16](../literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) | Countable simultaneous substitution and trivial finite radical in the two actions. |
| [Finding](#finding) | [CK14](../literature/CK14/Yin_U001.md#ck14-u001) | Free projection intersection with the normalized corner trace. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) | Affiliated algebra, closed operations, polar supports and matrix amplification. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-von-neumann-dimension) | Trace of kernel projections, matrix sums and left regular convention. |
| [Finding](#finding) | [HO16 definition](../../literature/pdf/HO16--arxiv-v1.pdf#page=3) | Acylindrical actions with unbounded orbits and the virtual cyclicity exclusion. |
| [Finding](#finding) | [C773](../../claims/Yin_C_A0773_v1.md#a-lower-norm-estimate-using-free-letters) | Initial-letter projections and their two-sided adaptation. |
| [Finding](#finding) | [C246](../../claims/Yin_C_A0246_v1.md#constructing-two-endpoint-atoms-in-one-inverse-layer) | Endpoint, path and pencil construction compared with the selected summand. |
| [Finding](#finding) | [C129](../../claims/Yin_C_A0129_v1.md#a-positive-matrix-over-the-original-group-ring) | Block realization of actual finite inverse expressions over the twisted algebra. |

---
author: Yin
---
# Independent review of finite replacement on the normal subgroup of tests and relators

## Finding

At 2026-12-21T13:09 UTC I found that the [argument of C1088 v1](../../claims/Yin_C_A1088_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1088_v1.md#statement) at Git blob `982cec160b236652e6b1f31cdda9a0c26ab23662`.
I reviewed for Yin in a separate agent context with no role in developing or repairing the proof.
I received the fixed input and the scope of review without proposer dialogue, author defenses or prior verdicts.
I formed my initial findings from the mathematics and necessary inputs before consulting assessment tables and earlier reviews.
For C1085, C658, C645, C760 and C1074, restoring the initial selector and omitting the later decision in memory reproduced the candidate hashes in the respective findings cited below.
I used those findings for the unchanged inputs at the stated interfaces.
This review makes no Task completion judgment.

### Exact tests and permutations

The [exact tests in C1085](../../claims/Yin_C_A1085_v1.md#what-the-exact-solutions-force) apply to the two connected incidence examples and to all three triangle choices before tree normalization.
I checked the applicability of the line presentations, the strict deficits with the respective weights, the sofic determinant bound and the matching and grid restrictions against [R1042](Yin_R_A1042_v1.md#exact-solutions-and-the-projective-distance).
The single-point comparison allows a nonempty subset of the translation matching.
The two grids use transitivity in characteristic two and restriction to the base field in degree four.
No cubic-field restriction is needed here.
A nontrivial test value in the finite-dimensional linear image would survive in a finite quotient by residual finiteness.
In particular the corrected orthogonal action kills \(K\), and for incidence this forces \(y_s=1\).

For (2b) a fixed test with moved fraction \(p>0\) can be selected on a subsequence by finiteness.
Taking the Cartesian power \(\lceil1/p\rceil\le 2/p\) leaves moved fraction at least \(1-\exp(-1)\) while relator fractions \(o(p)\) tend to zero in that power.
The [permutation argument of C645](Yin_R_A0596_v1.md#the-two-counts) applies since on each finite word test a further fixed power amplifies all positive limiting fractions before a coordinate is selected.
This gives a forbidden sofic image.
Repeating labels by dimension is legitimate because every permutation used preserves dimensions.

### The pair bound in arbitrary rank

The connected inner automorphism group \(Q\) has simple Lie algebra and trivial center.
For \(h\ne1\) the translates of \(\operatorname{im}(I-\operatorname{Ad}_h)\) therefore span that Lie algebra.
After division by the logarithm radius the limiting derivatives instead use \([z,v]\), also with nonzero image for every unit \(v\).
The smooth extension follows from vanishing at radius zero before division.
Restricting the derivative to an invertible subspace and retaining the parameters gives a common image ball locally by the inverse function theorem.
Finite covers yield uniform radii and lengths for each fixed type.
Off a fixed identity neighborhood the allowed \(D\) is bounded below, so subdivision there and in the logarithm chart costs at most \(C(1+D/\|h-I\|_{\mathrm{op}})\) pairs.
Equation (3) bounds the ratio by \(\alpha^{-1/2}\).

For type \(A\) removing the scalar line removes one zero term from the adjoint list.
Thus the observation for the full matrix algebra is at least \((1-n^{-2})\alpha\).
Translation by an inverse eigenvalue and subtraction of the mean give zero angle sum and absolute angles at most \(\pi D\).
These are the inputs for the [matching and partial sums in C1085](Yin_R_A1042_v1.md#the-simultaneous-corrections).
The construction uses a conjugate of the same element with each sign in the prescribed order.

In the other classical types the roots listed in C1088 and the \(r\) Cartan entries account for \(2r^2-r\) entries in even orthogonal type and \(2r^2+r\) otherwise.
In even orthogonal and symplectic types, the two signs at \(i,j\) give a target chord at \(2\phi_i\) of at most \(2D\).
The nearer sign at coordinate one is therefore within \(\sqrt2 D\), and every other coordinate is within \(D\) of the first.
After removal of this common central sign the angle bound follows from \(\pi(1+\sqrt2)/2<4\).
In odd orthogonal type the single roots give the direct chord bound without any sign change.

Integrating the truncated squared ratios gives a level with \(tf(t)\ge\alpha/2\).
When pairs account for at least half the counted entries, maximality covers them by at most \(8r\) entries per matched edge.
This gives \(m\ge rf(t)/16\) even after truncation since \(\lfloor(r-1)/2\rfloor\ge r/16\) for \(r\ge3\).
The real plane orientations and symplectic eigenvector choices convert either root sign to an eigenvalue difference.
The spare coordinate permits a determinant correction in the real case, and exchanging symplectic partners reverses the chosen angle in the other case.
The commutator on disjoint pairs consequently realizes both sign choices needed to cancel each helper.
Two such operations per step suffice since dividing a target angle by \(2\lceil2/t\rceil\) bounds its absolute value by \(tD\).
If single roots dominate then \(f(t)\le4/r\).
The symplectic two-dimensional rotation or the odd orthogonal three-dimensional rotation suffices, the latter by continuity and the endpoint trace \(2c+c^2\le1+2c\).
Both counts are \(O(1/(tf(t)))\), as required in (5).

### Simultaneous corrections and finite images

Conjugation by \(N\) maps onto the whole product \(G\) by exponentiation of inner derivations on independent ideals.
Each tested relator acts componentwise there.
One common list indexed by the finitely many allowed \(v,r\) implements all the corrections, with equal conjugators on unused pairs.
The lifted pair lies in \(N\) because its two factors cancel modulo \(N\).
Its distance from the identity is at most \(2e(X)\), independently of \(v\).
This gives (6) with no factor for the number of ideals, and trivial conjugation on the Lie algebra gives centralization of \(N\) by generation by exponentials.
The empty product permits identity corrections.

On an irreducible summand the isotypic labels form one orbit.
The central torus acts by scalars on each irreducible type, so the first factor stays irreducible on \(N\).
Schur's lemma on the matrix entries of a stabilizer gives the tensor decomposition and uniqueness up to opposite phases.
The projective action on the multiplicity space factors through a finite component group.
Changes of basis on the first factors alone align equivalent \(N\)-types while preserving this common finite projective image.

For \(u\in K\) the first product intertwines the two \(N\)-actions even when the path changes label.
It is therefore scalar in the aligned bases, and has determinant one after the indicated phase choices.
All these scalars belong to a finite subgroup of a single finitely generated linear group.
One product of finite quotients separates that subgroup.
The [central character formula of C658](../../claims/Yin_C_A0658_v1.md#both-metrics-on-a-single-monomial-representation) uses cancellation of coset representatives and works on this quotient with its specified central character.
It preserves the scalars simultaneously.
Repeating the representation to a multiple of \(d_0\) permits the same identification at every label.
The second factors have finite determinant-one lifts and only finitely many phases to round, so all rounded factors generate a finite group.
Along each path their operator norm error is at most \(|u|\eta\), also for reversed edges.
A common multiple across summands gives (7) in fixed coordinates.
At zero error exact tests permit the trivial tuple on all generators.

For \(z\in R\cup T\), conjugating \(z(Y)\) by \(v(X)\) or \(v(Y)\) agrees since their quotient belongs to \(N\).
For the comparison with \(F\) on a label fixed by \(v z v^{-1}\), the phase changes cancel on the two outer segments since each change is scalar and the paths reverse.
The other labels have total weight \(O(e(Y)^2)\) by (2b), since every moved column contributes squared error two.
The norm cost there is \(O(e(Y))\).
Taking \(\eta=e(X)>0\) thus gives the \(j(u)\) estimate for the very same tuple as the ordinary word bound.

The [uniform comparison in C658 (12)](Yin_R_A0609_v1.md#ordinary-lifts-and-the-two-distances) applies to the whole finite group generated by \(F\), in both directions with phase one.
It transfers detection, and the converse takes the generated finite group as \(H\).
In the monomial representation each conjugate differs from a diagonal unitary only on moved lines of weight \(O(e(M)^2)\).
The two diagonal approximants commute, so the commutator costs at most twice the sum of the two approximation errors.
Comparing back to \(F\) and then to \(X\) yields (2a), with \(e(F)\le C_L e(X)/\alpha\).
Each fixed \(j(u)\) is finite, giving the abelian image in the stated limit.
For incidence the common fixed lines meet the degree-one hypothesis of C1085, so its permuted block estimate transfers (1).

### Bounded Lie ideals and multiplicities

For an orbit sum the two basis sums in (9) commute with \(H\) on the irreducible summand.
For one active ideal on an isotypic space they act identically on all copies and commute with \(H^\circ\).
Their normalized traces are \(m_0\), giving the asserted scalar in both cases.
The two commutator terms thus cost at most \(4m_0\|U-I\|_2^2\) in the sum.
Distinct commuting perfect ideals are trace-orthogonal, so a change of ideal gives mean squared distance two.
For incidence sufficiently small relator error therefore gives exact relator permutations on the ideals, forcing every generator permutation to be trivial there.
For either system the largest chord on each relevant invariant sum is at most \(2\sqrt B\,e(X)\) by its dimension and (9).

In (10) the inverse edge contributes \(-\operatorname{Ad}(z_r)b_\rho=-b_\rho\).
The three adjoint actions obey the unmarked relations exactly.
The matching condition prevents repeated row or column edges.
On either grid the direction fixes a marked point's first coordinate and thereby its position on a given line, so a middle edge also occurs in at most one mark.
The [gap in C760](Yin_R_A0712_v1.md#the-two-tuples-and-the-gap) is positive for every allowed field.
Complexification and taking real parts give the vertex derivatives as the full real kernel.
Vertex changes in \(J^\circ\) preserve components and targets.
Nearest-point orthogonality survives passage to the limit, contradicting a unit vector in that kernel.
Compactness also excludes arbitrarily small errors for an empty solution set.

Only finitely many compact semisimple Lie algebra types of dimension at most \(B\) arise.
For incidence C1085 applies directly to the complexified orthogonal matrices in that bounded degree.
For triangles the preceding distance estimate keeps the components fixed.
Hence (11) gives inner corrections in either case.
A shortest path of length at most \(B\) transports a maximizing chord to any chosen ideal in the generator orbit.
One such chord contributes at least \(1/(B(1+C_B^2))\) in (3).
Zero error on the orbit needs no correction.
In the incidence decomposition the discarded weight is \(O(e(X)^2)\) by (2b) and the union bound over the generators.
The stabilizer image on each fixed space has identity component the compact connected image of \(H^\circ\) by finite index.
On both decompositions the sum over relators bounds the local squared maximum, so weighting by dimension recovers the global bounds.
Large local errors permit the trivial estimate two, and the empty word always agrees.

Under part 3 the cost of a relator moving a label is at least \(2/B\) in squared norm.
In transported bases the first matrices normalize \(J_0\) and preserve each surviving orbit sum.
Every inner action on these sums lifts simultaneously to \(J_0\), leaving only a scalar by irreducibility.
Hence the kernel of the component map is \(J_0\mathbb T\).
There are at most \(|S|B\) generators in the image and only finitely many marked coordinate groups of the bounded orders, so intersecting their kernels gives bounded index.
The finite central kernel of the compact cover makes every lift of a central element central by connectedness.
A common exponent \(l_B\) thus suffices independently of the number of factors, including the trivial semisimple group.
The character on \(J_0\mathbb T\) is well defined, and reindexing the coset product gives scalar power \(l_B[D:D_0]\).
Phase adjustment then bounds the orders of the scalar first products on closed relator paths.
The second factors have the same normalized error against the inverse scalar targets, which centralize the identity component.
Only finitely many sizes, components and targets remain.
The distance estimate from (10) therefore gives an exact tuple after changing only the second matrices by \(O_B(e(X))\).
Exact tests and telescoping give (1).
Finally the component representatives bound the orbit size and the number of translates spanning each irreducible summand, hence also the type count and multiplicities.

### Observations and sources

In (3) the single entry \(Z=(h-I)/D\) uses the normalized trace on the endomorphism algebra of the complexified ideal.
The adjoint action is unitary, so [C1074 (2)](Yin_R_A1031_v1.md#measurements-and-the-bounded-trace) counts all eigenvalue chords with that normalization.
For fixed group-ring matrices the finite coefficient sums bound operator norms uniformly.
Wordwise convergence in a common amplification extends to products by telescoping and to the inverses of \(I+Z^*Z\) by the resolvent identity with inverse norms at most one.
Cauchy–Schwarz then gives convergence of the observations, also with a fixed background of rows and summed outer matrix trace.
The monomial comparison transfers distances to the identity and does not enter this trace argument.

I checked Etingof v7, pp. 25, 42, 45, 50–51, 61, 88–89, 103–104, 125, 208 and 218–220 against the linked source unit.
I accept the compact Lie group structure, Schur's lemma over \(\mathbb C\), inner derivations, classification, roots and compact covers at their stated scopes.
I checked Malcev's theorem and the congruence argument in Nica v1, pp. 1 and 7, accepting the finite residue field input.
I did not re-audit the full external proofs.

[Stolz and Thom v3, Theorem 4.6](../../literature/pdf/ST14--arxiv-v3.pdf#page=20) gives a rank-dependent count and [Lemma 4.10](../../literature/pdf/ST14--arxiv-v3.pdf#page=24) concerns normal closures in bounded-rank ultraproducts.
[Dowerk and Thom v2, Section 5](../../literature/pdf/DT19--arxiv-v2.pdf#page=17) discusses simultaneous generation and a limitation of spectral comparisons.
In the rendered [Remark 5.3, p. 23](../../literature/pdf/DT19--arxiv-v2.pdf#page=23) the displayed first entries have exponent \(-n-1\), so the determinants are \(\lambda^{-2}\) and \(\mu^{-2}\), generally different from one.
The attribution of the discussion is accurate and (5) uses none of that example.
I found no unresolved source premise for C1088.
Permuting \(j\) copies of \(\mathfrak{su}(2)\) gives orbit dimension \(3j\), while the reflection example has \(2(n-1)\) nonzero chords out of \(n^2-1\) at displacement two.
Neither example establishes detection, and the approximation of \(K\) alone leaves unrestricted unitary detection open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1088_v1.md#statement) | All incidence and triangle choices, (1)–(4), both lengths, (2a), detection, the multiplicity hypotheses and the comparison of observations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1088_v1.md#argument) | Whole argument including (2b), all simple types in (5), (6)–(11), amplification, phase choices, uniform constants and limits. |
| [Finding](#finding) | [C1085](../../claims/Yin_C_A1085_v1.md#decision-reviewed-bounded-degrees) | Exact word tests, bounded-degree incidence estimate, permuted lines, Cartesian powers, rotations and partial sums. |
| [Finding](#finding) | [C658](../../claims/Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) | Central character representation and simultaneous two-sided Hilbert–Schmidt comparison for the finite image. |
| [Finding](#finding) | [C645](../../claims/Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Soficity of the image in the permutation ultraproduct for (2b). |
| [Finding](#finding) | [C760](../../claims/Yin_C_A0760_v1.md#the-exact-kernel-and-the-additive-test) | Exact kernel (15) for complexified orthogonal actions with real vertex derivatives and prescribed targets in (10). |
| [Finding](#finding) | [Eti22](../literature/Eti22/Yin_U001.md#eti22-u001) | Closed subgroups, exponential coordinates, Schur's lemma, compact structure, simple ideals, automorphisms, classical roots and center exponents. |
| [Finding](#finding) | [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) | Residual finiteness of the finitely generated linear group of first factors in (8). |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#representation-and-topology) | Form coordinate in (3) and fixed matrix observations before passage to monomial tuples. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_A1088_v1.md#comparison-and-limits) | Two literature comparisons, scope of the source caveat, orbit and reflection examples and limits on detection. |

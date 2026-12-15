---
author: Yin
---

# Independent review of finite unitary models and permutation distances

## Finding

At 2026-12-15T17:09 UTC I found all three parts of the [statement of C658 v1](../../claims/Yin_C_A0658_v1.md#statement) established by its [argument](../../claims/Yin_C_A0658_v1.md#argument) at Git blob `6e7c4a438f6fbafe465ae9e88662903e73aac937`.
I reviewed for Yin in a separate isolated agent context with no role in development or repair.
I received the fixed candidate and the scope of review against [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract), without development dialogue, author defenses or a proposed conclusion.
I formed and reported my initial findings from the mathematics and sources before consulting earlier independent findings on the upstream inputs.
This review covers the whole claim, including the two simultaneous comparisons, their projective versions and the approximation consequences.
It gives no decision on Task completion.

### The alternating estimate

In (2) conjugation has normalized trace equal to the squared modulus of the normalized trace on \(V\).
Thus \(\sqrt{L_V}\) on \(PU(V)\) is a constant multiple of a bi-invariant distance from the identity, and a commutator costs at most twice the distance of its first argument.
In (4), normalized rank gives the linear upper bound because each involution contributes exactly twice its normalized rank to \(d\).
Pairing an even number of at most \(m\) transpositions requires at most \(m\) double transpositions, including when a pair gives a three-cycle.
Averaging over the group then gives \(nt\ge1\).

For \(m\ge12\) the nonconsecutive choices in the cycles yield at least \(m/3\ge4b\) available letters.
The commutator uses \(4b\) disjoint transpositions since the two supports are disjoint.
Padding the two halves of an involution of \(2a\le4b\) transpositions uses \(4a+2(4b-a)\le12b\) letters in total.
An odd element of the centralizer of the padded involution corrects the parity of the conjugator.
The two reflection factors of an even permutation have the same parity.
Removing one transposition from each odd factor leaves two even involutions and a middle pair costing at most two more even involutions.
The resulting bound is eight conjugates of the commutator, hence sixteen conjugates of \(s^{\pm1}\).
For \(0<m<12\), two fixed letters exist even at \(n=13\), and the commutator with the specified three-cycle is \((a\,s(a)\,b')\).
The product \((132)(134)\) gives \((12)(34)\) with composition from right to left.

The largest odd \(k\le b\) is at least \(b/2\ge m/48\), and the small support case allows \(k=1\).
The product of \(k\) independent class elements has support at most \(4k\) and mean matrix \((1-t)^k I\).
The squared norm estimate therefore controls \(1-(1-t)^k\) by \(256d(s)\).
Oddness handles \(t>1\), while for \(t\le1\) the exponential bound gives a constant times \(\min(1,mt)\).
This proves (4), including the zero case separately, and the same exponential bound with \(nt\le\lceil nt\rceil\le2nt\) proves (5).

### Simple normal subgroups and tensor factors

In (6) the trivial space has dimension one by irreducibility, so the nontrivial weight is at least \(3/4\).
The character bound below gives a uniform gap outside alternating type.
For the finitely many smaller alternating groups each nontrivial constituent is faithful and no nonidentity element acts by scalars.
A lift centralizing a perfect subgroup projectively defines a scalar character by commutation, and this character must be trivial.
Irreducibility then makes the lift scalar, extending the gap by the commutator bound.

For large alternating groups the point stabilizer is self-normalizing because it fixes exactly one letter.
Each orbit parameter in (7) gives the same comparison with \(L_V(s)\) by conjugacy in \(H\).
Monotonicity puts the value at their average between the extreme values, and integer repetitions realize the rational proportions of points.
If \(gx\ne x\), the two stabilizers in \(S\) are distinct and have equal orders.
Conditioning on \(sx\) leaves a uniform coset of the first stabilizer, whose orbit of \(gx\) has at least two elements.
This gives the lower bound for the mean moved fraction, and the pointwise upper bound \(2q(g)\) allows the concavity estimate in (8), including the zero case by the upper bound.

In (9) the projection average has ordinary trace one since each conjugate of the lift has normalized Hilbert–Schmidt norm one.
The line of scalars has eigenvalue \(b\), and its orthogonal complement has no one-dimensional subrepresentation by perfectness and the invariant multiplicity.
Thus each eigenvalue there is at most \((1-b)/2\).
Cyclicity identifies the inner product in the squared modulus with the trace of the inverse commutator.
The difference between \(1-(1-b)/2\) and \(b^2+(1-b)^2/2\) is \(3b(1-b)/2\ge0\).
The two mean estimates transfer both inequalities from \(S\) to \(H\).

In (10) the second derivative of \(1-\prod_j(1-zL_j)\) is a sum of nonpositive terms on \([0,1]\).
Applying concavity in each direction preserves the constants even for arbitrarily many factors.
An invariant subspace or permuted orthogonal decomposition in a tensor factor would give one on the whole space.
After splitting off all fixed tensor factors, the finite determinant-one preimage of a minimal normal subgroup acts isotypically by primitivity.
Its irreducible part has dimension greater than one because the projective action is nontrivial.
All the blocks of each normalizing unitary intertwine the same irreducible representations, so a nonzero block is proportional to a unitary and spans the intertwiner space.
The multiplicity space must therefore have dimension one.
If a nonidentity element centralizes \(N\), some element of the preimage of \(N\) conjugates its lift to a different scalar multiple by irreducibility, forcing trace zero.
For abelian \(N\) this covers \(N\setminus\{1\}\) itself, so for any remaining element a nonidentity commutator in \(N\) gives \(L_V(g)\ge1/4\).

For nonabelian \(N\), minimality forces transitivity on its simple factors.
The commutator of lifts of two distinct factors gives a character of a perfect factor, so the multiplication map from their external product is a homomorphism onto the full preimage.
Successive isotypic decompositions and the scalar commutant give the claimed irreducible tensor factors.
Uniqueness of the intertwiner up to phase makes the factor maps compose projectively, and irreducibility for the preimage of \(N\) identifies the resulting tensor operator with the given lift up to phase.
Transport through the first stabilizer puts all factor maps in one finite projective image containing the irreducible simple subgroup.
If at least one factor moves, each cycle contributes at most one free point and one ordinary trace bounded by the common factor dimension.
Both the dimension and the size of the model set are at least two, giving the stated \(3/4\) and \(1/2\) gaps.
Dimension one has the trivial projective action.

### Blocks, the kernel and the presentations

A finer decomposition for a stabilizer transports consistently over its orbit, proving irreducibility and primitivity on each maximal block.
The transporters cancel and a common multiple of the fibre sizes gives exactly the dimension weights.
Each moved block contributes twice its weight in (11).
For a fixed block the cost \(2(1-|\operatorname{tr}u|)\) lies between \(L\) and \(2L\).
The action kills global scalars and descends through the determinant-one cover.
The upper estimate thus respects both metric equivalence relations in (1).
For two kernel representatives \(g,h\) and their nearest block scalars \(a,b\), the commutator distance is bounded by \(2\|g-a\|_2+2\|h-b\|_2\) since \(ab=ba\).
This tends to zero along the ultrafilter also for unitary lifts of projective representatives.

In a finitely generated subgroup of the target the finitely many positive limiting moved fractions in any test admit a common positive lower bound when the list is nonempty.
Choose a Cartesian power before choosing a coordinate, using that a fixed fraction \(p\) becomes \(p^k\).
This handles arbitrary index sets and principal ultrafilters too.
Consequently composition kills the intersection of kernels in the statement, and restriction to any subgroup gives the asserted normal subgroup and quotient.

I rechecked the [sofic determinant step of C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) against [R393](Yin_R_A0393_v1.md#determinants-and-center).
The positive eigenvalues of each integral Gram matrix have product a positive integer, and the upper semicontinuous truncated logarithm with value zero at zero gives the required direction under weak convergence.
Normalization divides by the permutation set size, retaining the sum over the matrix diagonal.
For [C647](../../claims/Yin_C_A0647_v1.md#a-computable-list-of-presentations) I recovered the candidate hash in [R598](Yin_R_A0598_v1.md#finding) by omitting the later decision and restoring the initial selection in memory.
Killing any designated nonidentity word kills its two factors of coprime orders, all tables through their common involution and then all generators.
Every nontrivial image therefore preserves the finite negative upper bound from [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation), where every polynomial vanishes at zero.
This excludes all sofic images except the trivial one.
The presentation is generated by perfect groups, so an abelian image is trivial.
In the exact tests the common involution has squared distance two, contradicting triviality in (1) if errors tend to zero.
The same subsequence argument works for any generator staying separated even without exact tables.
The lower bound is per presentation and requires joint finiteness of the generated group.

### Ordinary lifts and the two distances

The trivial centralizer and Wilson's theorem identify the remaining almost simple group with \(A_n\) or \(\mathfrak S_n\).
The commutator constructions for (13) work for either parity of \(s\), and two conjugates of the commutator suffice for \(u\).
If \(L_V(u)<1/100\), each adjacent-generator pair has \(L_V<4/100\).
Distinct eigenvalues of these lifts have squared distance at least three, giving a unique eigenvalue of weight greater than \(9/10\).
Normalizing this eigenvalue to one gives the unique indicated lift.
The monoid of words modulo insertions and deletions of the Coxeter relators is already a group because every generator squares to one.
These moves therefore suffice, and their even lengths preserve the pairing outside the affected substring.
Inside a pair at most five old and new lifts in total must agree on a common fixed vector, which exists by summing their relative codimensions.
The two local products agree projectively and hence exactly on account of this vector.
This gives the homomorphism on even words without assuming a splitting of a central extension.
A lift of a transposition can be scaled to square to the identity.
Perfectness kills the scalar discrepancy in the conjugation relation, and either sign of the lift gives the extension.

The three conjugate involutions in the indicated Klein group have common normalized trace at least \(-1/3\) by positivity of the average.
For \(m\ge12\) the commutator moves \(8\lfloor m/12\rfloor\ge m/3\) letters, so (4) and (2) give (14).
For smaller positive \(m\) the same comparison on \(u\) and (13) suffice.
In the symmetric case the probability of intersection for two independent transpositions is \((2n-3)/\binom n2\le4/n\).
The class average is scalar by irreducibility on \(A_n\), and the chosen sign gives \(0\le\alpha\le1\).
The mean trace of the product is therefore \(\alpha^2\), with trace \(1-t\) on the disjoint pairs.
Thus \(1-\alpha\le1-\alpha^2\le t+8/n\le9t\), bounding the rank of each transposition.
Subadditivity and the trivial rank bound one give the stated uniform estimate on \(P\).
Tensoring preserves it by (10) on the tensor product of fixed spaces.
A scalar tensor has only scalar factors, and using identical subgroups in transported coordinates preserves normalization under permutations.
The factor gaps exclude every moving permutation at sufficiently small \(L\), so a single threshold works throughout.

For \(J=PG\), trivial scalar intersection identifies \(Z\) with the actual scalars in \(J\).
The induced character action is multiplicative by cancellation, has zero trace off \(Z\), and acts by the given phase on \(Z\).
It has finite root phases, and adding fixed points to the other action keeps \(q\asymp L\) while ensuring \(q\le1/2\).
Outside \(\mathbb T P\), (15) and the uniform gap bound both rank and squared distance from below for every phase on both spaces.
Inside \(\mathbb T P\), the two triangle inequalities compare the squared distance with \(L+|\beta-1|^2\) because \(\|a-I\|_2^2\le4CL\).
For \(\beta=1\) each nontrivial permutation cycle of length \(l\) contributes rank \(l-1\).
Otherwise fixed letters give rank fraction at least \(1/2\), and \(r_V(\beta a)\ge1/(1+4C)\) follows from \(r_V(a^{-1})=r_V(a)\le4Cr_V(\beta a)\).
On a moved block cycle at most one block coordinate is free in the fixed space for any phase.
The common block multiplicities therefore give (12) simultaneously in both metrics for one representation.

### Approximation and source scope

Testing scalar elements at the inverse phase makes the projective map well defined, and taking infima preserves both uniform comparisons.
The phase action moves a whole fibre exactly when its original basis vector changes.
The cycle estimate thus places its moved fraction between rank and twice rank.
The fixed space of conjugation has relative dimension \(\sum_i p_i^2\), between \((\max_i p_i)^2\) and \(\max_i p_i\).
This gives the projective rank estimate, and averaging an inner product after a finite determinant-one lift preserves all relevant ranks.
Both rank ultraproducts embed in permutation ultraproducts.
The two-sided Hilbert–Schmidt estimates give the ordinary and projective monomial embeddings, with the reverse implications by inclusion.

For each finite word test, a positive lower bound for nonkernel distances makes \(|(1+b)/2|\) uniformly less than one there.
Adding the identity and then taking a fixed tensor power preserves finite monomial image and convergence on kernel words.
Choosing a coordinate after the power and exhausting the finite-rank free group gives pointwise convergence, without assuming that any coordinate factors through the quotient.
Conversely the limiting squared distances zero and two give precisely the kernel and injectivity required.
For (16) the discarded factors in the squared norm product cost at most \(4^{[K_j:\mathbb Q]-|E_j|}\).
Taking the \(|E_j|\)-th root and using \(2(1-\Re \xi)=|1-\xi|^2\) gives the displayed constants even for subsets not closed under conjugation.
The criterion uses one subset for all words at each index.
The final observation needs the lower estimate only on each kernel word separately if separation elsewhere is already given, since squared distance is at most four times rank.
It supplies no uniform lower estimate on words tested with vanishing relative density.
Permutation traces give the converse and include the trivial marking.

The mathematical body of [C467](../../claims/Yin_C_A0467_v1.md#statement) agrees with the candidate blob in [R408](Yin_R_A0408_v1.md#finding).
I checked its phase action, integral norm and selected characters and reuse that finding for nonsoficity of the example at its recorded source scope.
The limiting trace equals one on \(\iota(\mathbb Z)\) in the cover and zero elsewhere, so the quotient embeds in a source of (1).
This limits the conclusion to an abelian kernel over a sofic quotient and leaves the integral determinant question open.

I checked the original passages identified below for their exact statements and applications.
I accept Robinson's finite group and complex representation results, Wilson's two assertions for \(n\ge13\), and the finite permutation trace criterion of Balci and Skandalis at those scopes.
For the last criterion one extends a finite marking by trivial generators and then restricts the approximating permutations.
Duyan, Halasi and Podoski use ordinary complex character ratios outside the scalar subgroup, trivial here by simplicity and nontriviality of the constituent.
I accept their \(19/20\) bound at statement level, without rechecking the classification, character tables or underlying character estimates.
The finite-field support corollary itself is unnecessary.
Guralnick and Tiep give the secondary comparison and tensor trace mechanism.
The support comparison of Ellis, Hachtman, Schneider and Thomas concerns the algebraic ultraproduct, and (4) uses no covering result from it.
The comparisons with Burton, Pestov and Ozawa below concern the central character formula and the two amplification arguments, all verified directly here.
I found no unresolved source identification at these uses.
I did not undertake a priority search or a full audit of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0658_v1.md#statement) | All three parts, simultaneous constants, both projective variants, finite images and Galois subsets. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0658_v1.md#argument) | Whole proof (1)–(16), source uses, approximation interfaces and limitations. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Comparison with the group, trace and determinant conventions and the unrestricted target only. |
| [Finding](#finding) | [Duyan, Halasi and Podoski](../../literature/pdf/DHP20--arxiv-v1.pdf#page=5) | ArXiv v1, Definition 2.3 on p. 3, Theorem 3.1 and the estimate in the proof of Corollary 3.3 on p. 5. |
| [Finding](#finding) | [Robinson, second edition](../../literature/pdf/Rob96.pdf#page=104) | 3.3.15–16 on pp. 87–88 for finite minimal normal subgroups and their factors. |
| [Finding](#finding) | [Robinson, representations](../../literature/pdf/Rob96.pdf#page=233) | 8.1.2–5 on pp. 216–219 for restriction, permutation of isotypic components and scalar intertwiners. |
| [Finding](#finding) | [Robinson, alternating groups](../../literature/pdf/Rob96.pdf#page=88) | 3.2.1 on pp. 71–72 for simplicity in the degrees used. |
| [Finding](#finding) | [Wilson, automorphisms](../../literature/pdf/Wil09--chapter-2.pdf#page=8) | Theorem 2.3 on p. 18 and its identification by point stabilizers. |
| [Finding](#finding) | [Wilson, presentation](../../literature/pdf/Wil09--chapter-2.pdf#page=21) | Formula (2.16) and the presentation argument on pp. 31–32. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | Proposition 3.4 and Remark 3.6 on pp. 7–8 of v1, checked in both directions. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic implication for the omitted-zero determinant bound. |
| [Finding](#finding) | [C647, presentations](../../claims/Yin_C_A0647_v1.md#a-computable-list-of-presentations) | Persistence of the negative certificate and absence of nontrivial images satisfying the bound. |
| [Finding](#finding) | [C647, tests](../../claims/Yin_C_A0647_v1.md#a-test-with-exact-finite-group-representations) | Exact regular tables, common involution and maximum relator error. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) | Permutation fibres and the integral norm of one minus a root of unity. |
| [Finding](#finding) | [C467, example](../../claims/Yin_C_A0467_v1.md#statement) | Nonsofic quotient and existence of selected finite-image monomial models. |
| [Finding](#finding) | [C467, characters](../../claims/Yin_C_A0467_v1.md#selected-characters) | Induced central character formula and the limiting trace on the cover. |
| [Finding](#finding) | [C619](../../claims/Yin_C_A0619_v1.md#an-irreducible-action-with-a-system-of-imprimitivity) | Transport on blocks and the dimension count on cycles only. |
| [Finding](#finding) | [C645](../../claims/Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Earlier permutation and projective count argument only. |
| [Finding](#finding) | [Guralnick and Tiep](../../literature/pdf/GT12b--published.pdf#page=17) | Published Proposition 2.22, Lemmas 2.24–25 on pp. 621–623 and the comparison on p. 638. |
| [Finding](#finding) | [EHST08](../literature/EHST08/Yin_U001.md#ehst08-u001) | Author version, pp. 2–4, support ratios in Proposition 2.4 and Lemma 2.7 as comparison only. |
| [Finding](#finding) | [Burton](../../literature/pdf/Bur26.pdf#page=3) | Section 3, the same monomial coset formula for central characters in a specific finite quotient. |
| [Finding](#finding) | [Pestov](../../literature/pdf/Pes08.pdf#page=8) | Theorem 3.5, pp. 8–9, Cartesian amplification of positive permutation separation. |
| [Finding](#finding) | [Ozawa](../../literature/pdf/Oza04--arxiv-v2.pdf#page=23) | Proposition 7.1, pp. 23–24, related trace amplification with \((b+b^2)/2\) before tensor powers. |

---
author: Yin
---

# Independent review of composition factors and widths at a convex jump

## Finding

At 2026-12-14T03:01 UTC I independently reviewed for Yin the entire [C550 candidate](../../claims/Yin_C_A0550_v1.md#decision-initial) of 2026-12-14T02:53 UTC, unfiltered Git blob `c2381524d03bed1f140cfea5a3633985a14d457e`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and requested checks without the proposer's dialogue, defenses or prior review conclusions.
I formed my findings from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), the supporting mathematics and the cited passages before consulting the assessments and reviews of the supporting claims.
I used the earlier independent findings below at their unchanged scopes and checked the interfaces in this proof.

**Verdict.** The proof establishes all five assertions, including the universal additivity, surjectivity in (1), the precise zero test in part 3, the factor \(b\) in (4) and both implications in (5).
Multiplicity one holds for a direct summand, and the general assertion gives equal multiplicities within the orbit.
The direct sum in part 5 is taken modulo negligible modules.
This finding concerns finitely generated degree lattices and makes no assertion about the determinant bounds in A0006 or any later use of C550.

### Coefficients and localization

The unique maximal proper convex subgroup of \(H\) is preserved by \(N_G(H)\) in the bi-ordered group.
The ordered real embedding of C525 thus gives a well-defined dilation action, since integer comparisons of two positive elements determine their ratio.
For \(L\ne0\) apply C526 with both ambient and upper group equal to \(H_L\).
Convexity of \(N\) restricts to \(H_L\), normality holds there and the ordered quotient is precisely \(L\).
This needs no convexity of \(H_L\) in \(G\).
For \(L=0\) all nonzero elements of \(S_L=K\) are units and equal their least homogeneous terms, so the category, divisor group and weights are zero.

C517 identifies the complex division rings in ordered series and affiliated operators compatibly with subgroup inclusions, since both realizations respect rational operations.
For a primitive direction, \(S=\bigoplus_k t^k A\) and replacing \(A\) by its division ring of fractions \(D\) gives \(T_\psi\).
The kernel group need not be convex.
The directed union of free left modules \(S a^{-1}\) for nonzero \(a\in A\) gives exactness and allows a common right denominator.
For a submodule \(V\subseteq M_\psi\), multiplying any of its vectors by a suitable such denominator puts it in the image of \(M\) and keeps it in \(V\).
The denominator is a unit after localization.
This proves the asserted recovery of every submodule.

In (6) distinct original degrees within one cyclic degree remain independent over \(K\).
After shifting, both endpoint coefficients are invertible over \(D\).
Reduction at a negative exponent only introduces larger exponents at most \(w-1\), and reduction at an exponent at least \(w\) only introduces smaller nonnegative exponents.
Every nonzero multiple has width at least \(w\), proving independence of the \(w\) surviving powers, with zero quotient when \(w=0\).
A finite list of generator annihilators gives a surjection from the sum of the corresponding cyclic quotients, hence finite dimension after localization.
A rational point avoiding all their degree collisions gives, after rescaling, one primitive direction with homogeneous endpoint units already over \(A\).
The reductions then give finite generation over \(A\), inherited by all subquotients by Noetherianity.

### Detection and additivity

In (7), transporting \(a\in A\) through \(t^{-1}\) conjugates it to \(tat^{-1}\), which gives the balancing identity.
Under multiplication \(U\otimes_A At^k\simeq U\), the map is the forward shift minus the identity.
A finitely supported constant sequence vanishes and every sequence of sum zero is a difference of this form by finite partial sums.
For \(U\) finite over \(A\) with \(U_\psi=0\), the inducing generators have nonzero annihilators in \(A\).
The Ore property preserves torsion under finite sums and right multiples, so both induced terms lie in the same torsion category.
Cancelling their equal values proves vanishing for every additive function, in particular every localized dimension.
This proves detection on all the specified subquotients and, by choosing a direction separately for each negligible module, universal vanishing there.

Preimages of a composition series give a filtration because the bottom kernel vanishes after localization and each simple quotient is detected by this direction.
In any direction, recovery of submodules forces a simple representative to localize to zero or to a simple module.
A chain of the stated maps gives isomorphisms after localization.
Conversely, the preimage of the graph of an isomorphism between two surviving simples localizes to that graph.
Each projection has image with nonzero localization and kernel with zero localization in the other representative.
Simplicity upstairs forces negligible cokernel and kernel, respectively.
This proves injectivity on surviving classes.
The proper nonzero right ideal \((t-1)T_\psi\) rules out the zero ideal as a maximal right ideal.
Each simple module is a quotient by a nonzero principal maximal right ideal, whose generator can be multiplied on the right by a denominator to lie in \(S\).
Exactly one factor of the resulting cyclic quotient survives.

For any two filtrations take the direction making \(M\) finite over \(A\).
The map from \(U_i\cap V_j\) to the indicated refined factor has kernel \((U_{i-1}\cap V_j)+(U_i\cap V_{j-1})\), since after subtraction of a representative from \(U_i\cap V_{j-1}\) the remainder lies in \(V_j\) as well as \(U_{i-1}\).
Interchanging the chains gives the same quotient as a module.
Each localized simple contributes one nonzero piece, and the graph test recovers its class upstairs.
Splicing proves additivity, and exactness identifies the surviving factors with multiplicities in every direction.
An additive function is now determined by its values on the simple classes, each itself realized by a representative.
This gives the unique extension to the free abelian group.

### Principal generators and the two weights

Multiplication on the left by \(p\) identifies \(S/qS\) with \(pS/pqS\).
Common right denominators therefore give well-defined differences on fractions, and \(qs=uz\ne0\) gives \((pq^{-1})(uv^{-1})=ps(vz)^{-1}\).
The differences add and kill commutators.
For full matrices, clearing denominators of preimages gives torsion cokernels and injectivity gives the product sequence.
Under the left Ore elimination \(uc=va\), scaling the row adds \([S/uS]\) on both sides, and row additions and permutations have zero contribution.
Projection onto the last coordinate of an upper triangular presentation has the earlier block cokernel as kernel because the last diagonal entry acts injectively.
This proves the determinant formula.

In (8) independence over \(D\) makes the lifts free over \(A\).
Semilinearity carries full rank to \(Bt\), so each basis element of \(B\) has a nonzero right multiple in \(Bt\).
The resulting \(E\) remains free of full rank and \(Et^{-1}\subseteq B\).
Left freeness of \(S\) over \(A\) embeds the induced submodules into \(I(M)\).
The restricted map is injective and square, hence full by clearing right denominators, including the empty case.
A lift \(z\) of an element of \(\ker\alpha\) gives the class of \(\delta z\) in \(Q\), independent of the lift and zero only if \(z\in E\otimes_A S\) by injectivity.
The image of \(\ker\alpha\) is the kernel of \(Q\to M\) by (7).
The cokernel of \(Q\to M\) is \(I(M)/(\delta I(M)+B\otimes_A S)=\operatorname{coker}\alpha\).
Thus the correction to \([Q]\) is the target of \(\alpha\) minus its source, exactly as in (8).
Both are induced from finitely generated torsion modules over the smaller ring.
Exact induction followed by the multiset map is additive, so part 1 and induction on rank apply to these terms without assuming surjectivity at the current rank.
This proves (1).

C526 supplies a nonnegative additive weight on the torsion modules with the prescribed values, and principal generation gives uniqueness.
C513 applies to each subgroup by local indicability, giving finite ordinary logarithms on all nonzero fractions and invariance under subgroup inclusion with the regular trace.
Multiplication of least terms and the logarithmic product rule give the formula on fractions.
For widths, two expressions by principal classes agree on all positive multiples of primitive directions by (6).
Continuity and density give equality and nonnegativity in every real direction.
At the injective \(\chi\) the finitely many extreme degrees are locally constant, so the resulting width is locally evaluation on a single element of \(L\).
If it vanishes at \(\chi\), that element is zero.
The neighborhood contains a scaled primitive direction separating all required annihilator degrees, and (7) then gives negligibility.
The converse follows from the empty multiset.
Character twists are implemented on the regular basis by diagonal unitaries fixing the identity vector, and conjugation transports the basis between the subgroups.
The trace and least terms transform accordingly, while conjugation scales width by the positive dilation.
Principal generation extends both transformation laws to every module.

### Enlargements and multiplicities

The coset basis gives exact induction, preserving torsion by the same annihilator argument as for (7).
It preserves principal presentations and their two weights, hence all weights, negligible modules and the divisor map.
For zero restriction each annihilator becomes invertible.
Otherwise \(t\) has new degree \(b\) and normalizes \(D'\).
The \((k,i)\) summand in (9) maps bijectively to degree \(bk+i\), since \(t^k(t')^{-bk}\) is a unit of \(D'\).
These degrees occur exactly once.
Each \(D'(t')^i\) is free of rank one on the right over \(D'\), so each of the \(b\) summands contributes \(\dim_D M_\psi\) to the dimension in (4).

For a free generator \(u\) take the extension of \(\psi\) vanishing on its degree.
The direct sum of the copies \(M u^k\) is generated over \(A'\) by the original finite \(A\)-generators.
The new kernel group is the semidirect product of the old one by \(\langle u\rangle\), so C513 gives the formal Laurent embedding even when this cyclic degree is unrelated to the bi-order.
For \(a=t^{\pm1}\), moving \(a\) to the left of the scalar coordinates replaces \(d'\) by \(a^{-1}d'a\).
This preserves each \(u\)-degree and agrees on fractions because it respects products and inverses.
The extra coefficient \(a^{-1}u^kau^{-k}\) belongs to \(N\), giving precisely (10), also valid on \(D\) by multiplication.
No commuting lift is needed.

Shifting a nonzero vector by a power of \(u\) gives a nonzero constant coefficient with no negative terms.
By (10) the set of such constant coefficients together with zero is a \(T\)-submodule, hence all of \(X\).
The lifts of a basis are independent over \(D'\), since shifting all scalars of a relation on the right to minimum degree zero gives a nontrivial constant relation.
Thus the extended localization is simple and detection applies upstairs.
For an isomorphism of two extensions, a nonzero degree-\(k\) coefficient on the original \(X\) intertwines the action with \(a\mapsto u^kau^{-k}\).
This is transport of \(Y\) by \(\operatorname{Ad}_{u^{-k}}\) in the stated convention.
Simplicity and the graph test give conjugacy.

At finite index the rational extension of the chosen direction yields the required positive restriction multiple.
The sum over kernel cosets in \(D'\) is direct by clearing left denominators.
It is a finite-dimensional left \(D\)-space closed under products, so right multiplication by any nonzero member is bijective.
It therefore contains the fractions of \(A'\) and equals \(D'\).
The kernel representatives times \((t')^i\), \(0\le i<b\), give each coset once by reduction modulo \(b\) and then modulo the old kernel.
This proves (11), and restriction to \(T\) gives the conjugated simple summands with the stated inverse in the transport.

In (12) the twists fix \(T\), so balancing and right linearity hold.
The quotient map is nonzero on the generating copy of \(X\), hence injective there.
Summing the kernel equations against \(\lambda(c_0)\) isolates the \(c_0\)-component because characters separate the finite abelian quotient and the number of characters is invertible over \(\mathbb C\).
The induced localization thus embeds in a finite sum of simple twists.
A maximal set of coordinate summands direct with its image gives a complement, since any remaining coordinate meets their combined sum and is simple.
Projection identifies the image with the sum of the remaining coordinates.
Twisting preserves the induced module up to isomorphism, so all classes in the orbit occur with equal multiplicity.

For a detecting direction the induced module is finite over \(A'\) by the finite coset decomposition and normalization of \(A\).
Addition from the direct sum of the preimages of the localized summands localizes to an isomorphism.
Its kernel and cokernel are finite over \(A'\) and negligible by detection.
A common factor for two inductions survives for a direction chosen for both inputs.
It embeds after localization into each semisimple induction, and a simple submodule on restriction to \(T\) projects isomorphically to a conjugate of each input.
The graph test gives the necessary conjugacy upstairs.

Lifting a basis of the free part of \(L'/L\) gives a direct summand enlargement followed by finite index.
Characters of the finite quotient already act transitively, and every character trivial on \(L\) preserves the induced isomorphism class.
Equal weights on the orbit and their preserved totals give the same ratio for each factor, including zero numerator and all further enlargements.
Twists preserve survival in each fixed direction, so (4) decides simultaneous survival.
Conjugation by \(H_{L'}\) preserves every intermediate ring and commutes with induction by transport on the tensor factor.
Thus conjugate intermediate factors can be matched by transporting one original input, and composing the conjugations proves necessity in (5).
For sufficiency, \(m\mapsto mh^{-1}\) identifies the inner transport with the original module over \(S_{L'}\), giving equality with multiplicities.

### Source coverage

I found no unresolved mathematical or source input.
I checked the cited passages of Hungerford in the local Springer printing and accept Theorem II.2.1 for the cyclic decomposition of finitely generated abelian groups without a separate audit of its proof.
The group series and simple module references give attribution for the calculations made directly here.
I also checked [Theorem IX.3.6(ii)–(iii), pp. 437–438](../../literature/pdf/Hun74.pdf#page=463) for the finite complement argument following (12), using the opposite ring for right modules.
[Jaikin-Zapirain, Theorem 2.1, p. 116](../../literature/pdf/JZ99.pdf#page=3) requires simplicity of the crossed product and supplies no premise here.
C528 gives the comparison with the commutative setting.
I relied on the earlier foundational source checks at their recorded depths and did not audit the original proofs anew or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0550_v1.md#decision-initial) | Fixed open proposal of 2026-12-14T02:53 UTC and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0550_v1.md#statement) | All five parts, all finitely generated degree lattices and enlargements, the equivalence relation, (1)–(5) and the multiplicity assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0550_v1.md#argument) | Whole proof including (6)–(12), detection, filtration, principal generation, weights, induction, descent and source comparisons. |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#finitely-many-jumps) | Convex jump, real embedding and normalizer action with [R468](Yin_R_A0468_v1.md#finding). |
| [Finding](#finding) | [C526](../../claims/Yin_C_A0526_v1.md#argument) | Coefficient domains, left and right fractions, exact localization, principal right ideals, dilations and (4) there with [R469](Yin_R_A0469_v1.md#finding). |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#statement) | Ordered series and determinant signs, elementary changes and diagonal products with [R460](Yin_R_A0460_v1.md#finding). |
| [Finding](#finding) | [C517 realizations](../../claims/Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Local indicability and agreement of the complex division rings over the subgroup algebras. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#argument) | Subgroup restriction, ordinary logarithms of units, multiplication and skew cyclic fractions with [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76, on finitely generated abelian groups for lattice bases, the free part of the quotient and separation by characters. |
| [Finding](#finding) | [Hun74 on series](../../literature/pdf/Hun74.pdf#page=135) | II.8.9–11, pp. 109–111, for attribution of refinement and uniqueness. |
| [Finding](#finding) | [Hun74 on simples](../../literature/pdf/Hun74.pdf#page=445) | Lemma IX.1.10, p. 419, for attribution of the simple module isomorphism test. |
| [Finding](#finding) | [Hun74 on complements](../../literature/pdf/Hun74.pdf#page=463) | Theorem IX.3.6, pp. 437–438, attribution of the elementary finite coordinate complement argument. |
| [Finding](#finding) | [C528](../../claims/Yin_C_A0528_v1.md#factoring-over-finite-sets-of-degrees) | Abelian factor comparison only. |
| [Finding](#finding) | [JZ99](../../literature/pdf/JZ99.pdf#page=3) | Journal edition, Theorem 2.1 on p. 116, comparison only because C550 does not assume simplicity of the crossed product. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of this intermediate result relative to the lower-bound questions. |

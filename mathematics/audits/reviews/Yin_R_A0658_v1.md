---
author: Yin
---

# Independent review of the finite obstruction for the two dyadic involutions

## Finding

At 2026-12-15T23:44 UTC I found the full [statement of C707 v1](../../claims/Yin_C_A0707_v1.md#statement) proved at Git blob `8bfde9b6ffa5b96e44fd3e37e415ef33dc9d85e2`.
I reviewed for Yin in a separate isolated agent context and took no part in development or repair.
I received the fixed candidate, the scope and the [A0007 v4 contract](../../tasks/Yin_T_A0007_v4.md#contract), without development dialogue, author defenses or a proposed conclusion.
I formed and reported my initial findings from the mathematics, applicable rules and necessary sources before consulting earlier independent findings on the inputs.
This review covers both finite lists, the entire proof including the phase variant and the applicability of the cited results.
The targets listed in C707 cannot supply the detecting maps of C659, even when those targets satisfy the determinant bound.
This gives no determinant inequality or counterexample for either source.
I did not assess Task completion.

### The sources and the quantifiers

In C467 the ordered product \(X(e_2)U(1)=Z(e_2)\) is the only surviving cross term in each \(r_i\), giving the \(ii\) entry with the indicated positive sign.
The two square-zero coefficients give additive matrix families, and conjugation of the reverse matrix unit supplies each missing diagonal difference.
Both free generators act on coefficient vectors, fixing the scalar transvections and the \(U\) family.
The three vectors for \(a,b,c\) sum to \(t^{-1}e_1\), of order two after evaluation and division by \(\mathbb Z e_1\).
The first two images under \(y\) and the image of \(a^2\) under \(d\) thus give true relations (2).
The ring is finitely generated, associative and unital, so rank three suffices in [Ershov and Jaikin-Zapirain, Theorem 1.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1).
The quotient \(\Gamma\) retains property (T).

I checked the February 2007 Bekka, de la Harpe and Valette draft.
The proof of [Theorem 3.4.5, pp. 187–188](../../literature/pdf/BHV08--draft-2007.pdf#page=193) starts with the given finite free cover and uses a finite initial segment of the kernel.
Adding the other finitely many relations leaves \(D\) a quotient of that Kazhdan presentation, and conjugating in both directions makes \(D\) normal.
The additional sofic obstruction is available on this marking by C659, since the elementary generators remain nonidentity modulo the scalars.
The surjection to \(P\) preserves the nonidentity of \(j\).
For the other presentation the block sizes satisfy [de Cornulier, Definition 2.4](../../literature/pdf/Cor07--corrected-2010.pdf#page=3), with prime two and independent determinant-one middle blocks.
The quotient in [Proposition 2.7](../../literature/pdf/Cor07--corrected-2010.pdf#page=4) removes precisely the integral corner.
For finite presentability the [corrected criterion](../../literature/pdf/Cor10--author.pdf#page=1) and the [direct weight check](../literature/Cor07/Yin_U001.md#checking-the-needed-weight-directly) used by C659 avoid the faulty full boundary description.
The six weight-zero paths have a common boundary, and differences across the two middle blocks span the kernel of the boundary map on their span.
Thus no zero weight remains in second homology.

I matched both nonsoficity inputs to [Burton and Juschenko, Theorems A and B](../../literature/pdf/BJ26.pdf#page=2), including the cycle, \(dbd^{-1}=b\) and the infinite Kazhdan subgroup for \(P\).
Detection of \(j\) in a sofic group would give injectivity on the dyadic line and hence, together with the residually finite quotient, a sofic embedding.
For a map from a finite-index subgroup into a sofic group, the core of its kernel is the intersection of finitely many conjugates.
Modulo this core the subgroup core embeds in a finite product of sofic groups, so the full quotient is sofic.
The section and permutation argument of C555 uses no torsion assumption for this implication.
Applying it to \(K_{\mathrm{dy}}\) and \(\widetilde P\) proves the necessary finite-index assertion without assuming it for \(D\).

### The restriction to the star

For \(q=2^m b_0\) the three powers in (3) equal \(a^{b_0},b^{b_0},c^{b_0}\), even when \(m>0\).
Their product is \(j\) by oddness of \(b_0\), and their bases lie in \(D\).
Taking \(q\) to be the order of a finite image of \(D\) makes each power trivial there, and coset actions put \(j\) in the finite residual of every finite-index subgroup \(D'\).
The factorial \(N\) works simultaneously for every element of \(D\), including conjugates by arbitrary words \(g\) in the two free generators.
Neither \(g\) nor the individual roots of the three powers need belong to \(D'\).

In (6) subtraction of the two opposite conjugations cancels their quadratic terms, giving the adjoint operations after division by \(2N\).
The eigenvalues off the diagonal for the chosen diagonal matrix are \(\pm1,\pm4,\pm5\).
Interpolation and then a bracket with an opposite matrix unit produce a diagonal difference with three distinct entries, proving irreducibility as claimed.
The diagonal characters of the simultaneous triangular form have invariant multiplicities by equality of traces and linear independence.
The sixth power fixes each character even when entries repeat.
With \(p=6N\), differences from \(E_{kj}\) supply every \(pE_{ij}\), so the correction \(p^2E_{ik}\) in the reverse-unit test is already available.
This gives \(p\mathfrak l\) in their span and trivial diagonal on that lattice.
For commuting strictly upper triangular deviations \(B,C\), the square of \(B+C+BC\) is \(B^2+2BC+C^2\).
Thus the truncated logarithm is additive and conjugation equivariant, with image in a space of dimension at most three.
The invariant kernel in dimension eight must be the full space, and the logarithm vanishes only at the identity.

The scaling exponent vanishes by amenability of \(\mathbb Z\) and property (T).
After the linear projection vanishes on \(F(NpA)\), the two additive projections intertwine the transvections in (6) with linear transformations on three-dimensional spaces.
The same kernel argument annihilates each projection.
The resulting \(l=Np\) is independent of \(g\), so the three conjugators prescribed by (3) for \(q=l^2\) are permitted.
Each \(r_i\) commutes with its entries, and all \(r_i\) commute with each other.
This gives (7) before applying the homomorphism, with both entries of every commutator in \(D'\) and both images central.
In particular no choice of relations depends on the index.

### Targets and exact tests

In C697 an additive site with last entry \(z\) followed by a column has Heisenberg entry \(c=z+uv\).
The change preserves scaling, and projection to the star is equivariant since translations fix it.
In C696 the same projection uses the direct summand \(Rj_*\) and integral columns.
Each projection is faithful on the entire central line modulo \(2\mathbb Z\), and deleting that line gives the embedded vertex in the residually finite quotient.
At denominator \(2^m\) the rescaled product term is integral and the center has modulus \(2^{2m+1}\).
Using multiples of this modulus on the other entries respects the pairing and separates every nonidentity.
Finite tests in the increasing union and the interval argument of C555 for the scaling automorphism prove soficity of \(\mathcal B\).
Taking the two vertex maps together proves soficity without a coloring.
For \(D'\), residual finiteness forces the image of \(j\) into the central line, where (7) and injectivity settle the test.

For discrete groups I used [Theorem 1.7.1](../../literature/pdf/BHV08--draft-2007.pdf#page=71) with normalized coset counting and the fixed-point implications of [Theorem 2.12.4(i)](../../literature/pdf/BHV08--draft-2007.pdf#page=145) and [Theorem 2.3.6](../../literature/pdf/BHV08--draft-2007.pdf#page=97) of the same draft.
An invariant geometric edge has fixed endpoints in the absence of inversions.
The [Bass–Serre action in Diekert and Weiß, v3, p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) has precisely the conjugate vertex stabilizers needed here.
Subgroups of the discrete amenable targets are closed, so [Corollary G.3.4](../../literature/pdf/BHV08--draft-2007.pdf#page=463) and [Theorem 1.1.6](../../literature/pdf/BHV08--draft-2007.pdf#page=41) make each such Kazhdan image finite.
This permits restriction to the kernel in the amenable extension step.
For targets with involution-free finite residual, the image of \(j\) belongs to that residual by composition.
In C700 the residual of \(H\) is contained in the free kernel, and torsion-freeness passes from \(K(e)\) through the cyclic HNN steps, the finite product and the infinite shift extension.

In part 2 take \(L\) of finite index in \(\widetilde P\).
The intersection \(D'=L\cap D\) is normal in \(L\) and of finite index in \(D\).
If \(D'\) fixes just one vertex, all of \(L\) fixes it by normality.
Two fixed vertices instead give a fixed edge, where finiteness of the image or the stronger test on \(D'\) from part 1 applies.
For the wreath product the nonempty support of a surviving \(j\) is finite and invariant, since base conjugation preserves nonidentity at each site.
The stabilizer of any point of this support therefore has finite index in the original source, and evaluation there respects multiplication even for nonabelian lamps and an arbitrary action.
This contradicts the lamp test.
Inclusions and product projections, passage to a finite-index preimage and projection modulo an involution-free kernel give the other stated group operations.

Right multiplication on the finite right cosets suffices for the rewriting in C586 even without normality, since each relator closes at every state.
The finite table of the relators and the word for \(j\), including inverses, identity and partial products, transfers any detecting map out of that finitely presented subgroup.
Finite conjunctions of equations and distinctions lift to one late marked group or one coordinate of an algebraic ultraproduct.
Pullback through \(\widetilde P\to P\) preserves finite index.
The dyadic line lies in every such subgroup of the original sources by divisibility and the finite coset action.
After killing \(j\), the map factors through the image subgroup under doubling, still of finite index by surjectivity.
Iteration kills all kernels of the powers, whose union is precisely the indicated line.

The identity coefficient in each unitary column norm forces a single coefficient \(\pm1\), and the row condition gives a permutation.
The signed and phase groups both lie in part 2 by products and finite extensions.
For the discrete circle, finite tests lie in finitely generated abelian groups separated by finite quotients.
Thus in every positive dimension the exact solutions give normalized trace one on \(j\) instead of the regular value zero.
This does not treat approximate relators in a metric ultraproduct.

### Sources and limits

For attribution I also checked [Meckes, Theorem 2.23, p. 19](../../literature/pdf/Mec19.pdf#page=19) for commuting complex matrices and [Stacks Project, Lemma 9.13.1](../../literature/pdf/The26b/0CKL--20261215.html#0CKL) for distinct characters of \(\mathfrak l\) into \(\mathbb C^\times\).
After taking the adjoint operations the invariant subspace calculation is the simplicity of \(\mathfrak{sl}_3(\mathbb C)\), as in [Serre, Lie Algebras and Lie Groups, LNM 1500, Chapter VI, §2, p. 45, first example](https://math.mit.edu/~hrm/palestine/serre-lie-algebras.pdf#page=52) in characteristic zero.
These identifications concern steps proved directly in C707.
The subgroup presentation is the [Reidemeister–Schreier theorem in Robinson, second edition, 6.1.8(i), p. 164](../../literature/pdf/Rob96.pdf#page=181), with the finite-index consequence in [§6.1, Exercise 6](../../literature/pdf/Rob96.pdf#page=183).
For the phase argument [Robinson, 4.2.10, p. 103](../../literature/pdf/Rob96.pdf#page=120) gives a finite sum of cyclic groups, where ordinary reduction separates each nonzero infinite cyclic entry.
I found no outstanding mathematical dependency or unidentified substantive result at these uses.
I accepted the external statements within the hypotheses checked above, including the fixed-marking step of Shalom's theorem in its cited proof, without re-auditing the complete external proofs.

I checked the relationships, bindings and relevant reasoning in the independent findings linked below.
For C467 and C586 I compared the mathematical bodies with the reviewed blobs and for C555 I compared the two cited sections.
For C659, C696, C697 and C700 I recovered the reviewed hashes by restoring the initial decision selections in memory, including the four original paired dependency cells recorded in the C700 decision.
I reused only the unchanged scopes and checked the applications here separately.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0707_v1.md#decision-initial) | Initial decision of 2026-12-15T23:28 UTC and selected inputs at the inspected blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0707_v1.md#statement) | Both uniform lists, all indices with nonempty pruned list, both target classes, finite-index maps, entire dyadic lines and all positive matrix sizes. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0707_v1.md#two-finitely-presented-sources-for-the-tests) | Both finite presentations, the normal Kazhdan subgroup, sofic images and all relations (1)–(2). |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_A0707_v1.md#the-restriction-from-traceless-matrices) | All of (3)–(7), both additive families, finite residual, uniform exponents and the commutator recovery. |
| [Finding](#finding) | [Targets](../../claims/Yin_C_A0707_v1.md#the-target-groups) | Both vertex arguments, every closure in parts 1 and 2, arbitrary actions, finite tables, pullback and doubling on image subgroups. |
| [Finding](#finding) | [Matrices](../../claims/Yin_C_A0707_v1.md#exact-matrix-tests) | Signed entries, phases and the exact trace obstruction. |
| [Finding](#finding) | [Source scope](../../claims/Yin_C_A0707_v1.md#source-and-scope) | Editions, additional attributions, applicability and limits. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#the-group) | Marking, algebra, property (T), central words and normalizers as in [R408](Yin_R_A0408_v1.md#finding). |
| [Finding](#finding) | [C659](../../claims/Yin_C_A0659_v1.md#a-finite-family-of-relations-killing-one-word) | Compactness, both dyadic examples, central quotients, doubling, corrected finite presentation and determinant criterion as in [R610](Yin_R_A0610_v1.md#finding). |
| [Finding](#finding) | [C696](../../claims/Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) | Integral-column vertex, loops and residual finiteness after deleting the line as in [R647](Yin_R_A0647_v1.md#finding). |
| [Finding](#finding) | [C697](../../claims/Yin_C_A0697_v1.md#the-vertex) | Site law, scaling, both loop families and residual finiteness modulo the star center as in [R648](Yin_R_A0648_v1.md#finding). |
| [Finding](#finding) | [C700](../../claims/Yin_C_A0700_v1.md#the-finite-residual) | Free residual and torsion-free constructions as in [R651](Yin_R_A0651_v1.md#finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Finite extension and [interval argument](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) for soficity as in [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Tree action and rewriting (7) as in [R532](Yin_R_A0532_v1.md#finding), with nonnormal cosets checked here. |
| [Finding](#finding) | [Bekka, de la Harpe and Valette](../../literature/pdf/BHV08--draft-2007.pdf#page=193) | Theorem 3.4.5 and its marking, Theorems 1.1.6, 1.7.1, 2.3.6, 2.12.4(i) and Corollary G.3.4 for discrete groups. |
| [Finding](#finding) | [de Cornulier](../../literature/pdf/Cor07--corrected-2010.pdf#page=4) | Definition 2.4 and Proposition 2.7 in the corrected manuscript at the integral corner quotient. |

---
author: Yin
---

# Independent review of the Ore localization and the quotients in C758 v1

## Finding

At 2026-12-16T06:46 UTC I independently reviewed for Yin the [complete C758 v1 proposal](../../claims/Yin_C_A0758_v1.md#decision-initial) at Git blob `f5768c7b5107aeaccbd38ac786655d7c26ac33a5`.
I worked in a separate agent context and took no part in development or repair.
I formed my initial findings from the proposal, the relevant Task contracts, rules and necessary upstream mathematics before reading the earlier independent findings on those inputs.
The proposal itself attributes the question about the fraction field to R705.
I received no development discussion, draft, author defense or prior verdict on C758.

The proof establishes all three parts for every indicated \(p,a\).
The same module works for all the coefficient rings, fields, powers and primes \(l\ne p\) in the statement.
In particular \(G\) has \(\mathrm{SF}_+^\infty(G)\) and fails \(D(G)\).
The scalar defects occur in the specified localizations and in the ordinary group algebra of \(G_l\).
They give no such defect over the ordinary group algebra of \(G\) or \(\Gamma\).

### The acting group and the common class

Over \(k[T]\) row addition and the signed interchange implement Euclidean division on the first column.
If the surviving unit is \(c\), the block \(w(c^{-1})w(-1)\) scales it to one and has determinant one, also in characteristic two.
Clearing the row leaves a smaller determinant-one block.
The commutator of \(I+rE_{ij}\) and \(I+sE_{jh}\) in that order is \(I+rsE_{ih}\) for distinct indices, so the finite parameter set generates all positions by multiplication and addition.
For projected prefixes with representatives \(r_i\) and letters \(s_i\), the factors \(r_{i-1}s_i r_i^{-1}\) lie in \(\Gamma\) and telescope for a word in the kernel.
There are finitely many possible factors.
The kernel at level \(T^h\) modulo the next level embeds additively in \(M_6(k)\) for \(h\ge1\), and the intersection of the kernels is trivial.
Each off-diagonal root subgroup with parameter in \(Tk[T]\) is infinite, so it meets any finite-index centralizer in a nonidentity element.
Cancellation in the domain forces commutation with every \(E_{ij}\) for \(i\ne j\), hence a scalar with constant unit entry, equal to one at zero.
This proves the conjugacy assertion.

The generators of \(B\) have polynomial inverses and constant term \(I_4\), so their determinants are one.
Writing \(a=p^r\) gives \(b=p^{r+3a}\), exactly the size of the additive parameter space for \(E\).
The two blocks commute and intersect trivially.
No nonidentity element at position \(15\) belongs to their product, so the indicated cosets are distinct.
The bound \(n/m\ge q/343>8\) holds throughout.

Here \(K_0\) denotes the group on the indexed letters in C754 (6).
With \(\pi\) the identity on \(k^3\), the direction and first coordinate distinguish the color and the points on each line.
The common left increment for \(L,R\) makes the \(X\)-label constant.
For an assigned \(x\)-letter at degree \(j\), any competing occurrence has leading term of degree \(j+1\) since the leading matrix acts nontrivially on \(w_u\otimes w_v\).
Among the remaining pairs a cycle would give two distinct rows each with two neighbors, forcing that leading matrix to kill all of \(k^4\).
Thus the forest order and successive finite substitutions of C754 apply to the entire list including the omissions.
In the abelianization each translated retained relation is exactly the corresponding translate of C753 (7).
The omitted words at all labels simultaneously form part of a basis, and \(B\) permutes this nonempty set.
On the summand they span, identification is the quotient by the kernel of the sum of coefficients onto \(\mathbb Z\).
This proves primitivity and invariance of \(z\) without any invariant choice of complement.
The finite list of formal edge types still generates the quotient over \(\mathbb Z B\).

In C753 (9) the weighted full line sums vanish since the degree is at most \(6(\lfloor q/6\rfloor-1)<q-1\).
At a mark both interpolation indices must equal that mark, and the column translation for each mark is bijective.
The inverse omitted word conjugated by the inverse row letter maps to \(z\).
Right multiplication of \((z-1)\xi\) by \(-\xi^{-1}\) gives \(1-z\).
Restriction of scalars multiplies both dimensions by \(a\), so the identity over the prime field has size \(an\) and width \(b=am\).
No embedding of \(k\) in the field \(F\) is needed.

### Induction, ordinary group rings and the logarithm

As a right \(\mathbb ZD\)-module, \(\mathbb Z\Gamma\) has a basis of representatives of \(\Gamma/D\) including the identity.
This gives the stated abelian direct sum and embeds the base copy with its actual \(D\)-action.
The labels and the cosets are countable, and the regular summand supplies infinitely many basis vectors.
Induction carries the finite module generating list to the translates of the base generators, and one further generator suffices for the regular summand.
Conjugating by generators of \(\Gamma\) therefore generates \(G\) with the finite module list, and projection gives the same conclusion for \(G_l\).

For each finite power \(\Gamma^j\), finite quotients distinguish all labels in the support of a proposed nonzero defect.
Regular matrices act on a finite free right \(R\)-module, so this test works over noncommutative stably finite \(R\).
For \(N^j\) each finite sum uses only finitely many Laurent variables central over \(R\).
After clearing negative powers the formal expansion at one is injective by inverse polynomial translation, and the \(h\)-th augmentation power has no terms below degree \(h\).
Conjugation preserves this ideal, so its extended powers separate by the coset decomposition.
The reverse defect of a one-sided matrix inverse is idempotent and vanishes in the quotient, hence lies in all these powers and is zero.

For \(Y=(1-z)I_{an}\) the numerator in the lower right block of C753 (10) is divisible by \(p\) coefficientwise.
Bounded lower and upper shears with entries \(-U_0/p\) and \(-V_0/p\) leave the diagonal blocks \(pI_b\) and \(-Y/p\).
On each orbit left multiplication by \(z\) acts as a bilateral shift, so \(1-z\) and its adjoint have zero kernel.
At the identity the spectral measure of \(z\) is Haar probability, and the chord logarithm is integrable with mean zero by the sine integral in C753.
This argument needs infinite order only, even though all the entries use the same \(z\) and it need not be central in \(G\).
All factors are injective with dense range.
Inversion of basis labels interchanges left and right conventions while preserving the trace vector.
The shear logarithms vanish by the triangular formula, with the two summands interchanged for the lower shear.
The summed matrix trace gives \(b\log p-an\log p=-a(n-m)\log p<0\), unchanged on passing to \(G\) by right cosets.

### The field and both Ore identities

A basis change induced by a group automorphism sends each Laurent variable to a finite monomial and has an inverse of the same kind.
The regular summand distinguishes every group element.
The blocks indexed by \(\Gamma/D\) may have infinite rank, but a given rational function uses only finitely many variables.
For two finite block sets, take the common field on their intersection.
If a quotient of polynomials in the first remaining variables equals a rational function in the second remaining variables, comparing a nonzero denominator coefficient puts the value in the common field.
Taking intersections inside one finite representing set gives a least such set, carried to the least set for each translate.
An invariant finite set in the two disjoint infinite transitive index sets must be empty.
This gives \(K^\Gamma=F\).
For a normalized minimum-support ideal element, its commutator with \(c\in K\) has no identity term and coefficients \(a_g(g(c)-c)\) at the other labels.
Minimality and faithfulness leave only the identity label.
This proves simplicity, and applying the same coefficient test to a central element leaves exactly the fixed field.

On either side multiplication by a denominator is injective coefficientwise since all its translates are nonzero in the domain.
For a coefficient \(a_g/d_g\) at label \(g\), left multiplication by \(\prod_h d_h\) clears it, and on the right \(g(\prod_h h^{-1}(d_h))\) contains the factor \(d_g\).
Invariance places both products in the original multiplicative set.
Clearing \(s^{-1}x\) on the right yields \(xt=sy\), and clearing \(xs^{-1}\) on the left yields \(ux=vs\), with \(t,u\) denominators and \(y,v\) in the original ring.
Images of inverted denominators commute with images of coefficient elements, and conjugation by group labels sends inverses to the corresponding translated inverses.
This gives the unique extension of a homomorphism inverting the set.

### The scalar pairs

In \(A\), centrality of \(1-z\) permits division in the rectangular identity.
Two disjoint blocks of \(b\) rows and matching columns exist since \(an>8b\).
Their products are exactly the four blocks of \(I_{2b}\).
The variable field on the base copy of \(\mathbb Z[E]\) centralizes \(A\) since \(B\) fixes it, and the labels of \(E\) centralize \(A\) since they fix \(M\) and commute with \(B\).

Translation permutes the rows of \(V\), so \(C=V^{\mathsf T}V\) and its inverse are invariant.
The independent \(t_g\) are distinct and the square Vandermonde matrix is invertible.
Thus \(\det C=(\det V)^2\ne0\) even though \(p\mid b\).
The sum of translates of \(w_jv_k\) is \((C^{-1}C)_{jk}\), so multiplication through \(L\) gives the matrix-unit rule.
Symmetry of \(C^{-1}\) gives
\[
  \sum_i v_i g(w_i)=(VC^{-1}V^{\mathsf T})_{1,g}=\delta_{1,g}.
\]
Consequently the map out of \(M_b(A)\) preserves the unit.
The resulting \(x_i y_j=\delta_{ij}\) give two orthogonal idempotents equivalent to one and a split surjection of a free right module of rank one onto one of rank two.
The element \(y_2\ne0\) is killed by \(y_1x_1\), excluding the reverse identity.

In the commutative coefficient ring, inverting \(s=(1-z)\det C\) makes both factors invertible.
The adjugate formula then supplies every entry of \(C^{-1}\), so no other inversions enter the pairs.
This \(s\) is nonzero already over \(\mathbb F_p\).
Conjugating its inverse supplies inverses for the whole orbit, and finite products give all remaining denominators.
The group generators and their inverses together with \(s^{-1}\) therefore give a finite algebra generating set over every allowed \(F\).

### Reduction of the normal subgroup

The abelian direct sums persist modulo \(l\), so \(z\) has order \(l\) and the two indicated semidirect factors at the base site commute and intersect trivially.
In \(F[J]\), the complementary average \(e\) is nonzero by a nonidentity coefficient and is central because \(B\) fixes \(z\).
Writing \(e=(1-z)P_0(z)\) by evaluation at one, the factors \(eP_0(z)U\) and \(eV\) after projection of (2) have product \(eI_{an}\).
This uses \(p\ne l\).
In \(F[J']\), each coordinate average and its complement are nonzero, and the tensor product defining \(P\) is nonzero.
Distinct translates have complementary factors in one coordinate.
Thus \(P[g^{-1}h]P=0\) for \(g\ne h\), giving the matrix-unit rule, and multiplying the diagonal sum by \(P\) recovers \(P\).
The image unit \(u=e\otimes f\) is nonzero by the direct product basis over \(F\).
The same two-pair calculation with unit \(u\) excludes a reverse identity in that corner.
Adding \(1-u\) to each element of the first pair preserves the reverse defect since all cross terms vanish.
The subgroup inclusion into \(G_l\) preserves the defect.

In characteristic \(l\), projection to any \(d\) coordinates of \((N/lN)^j\) sends the augmentation ideal into an ideal generated by \(d\) commuting central differences with zero \(l\)-th powers.
Its power \(d(l-1)+1\) vanishes, and finite projections separate finite sums.
These projections need no equivariance because separation is proved in the normal subgroup ring before extending the ideal by cosets.
The idempotent argument then covers all finite powers and all indicated coefficient rings.

### Prior coverage, attribution and limits

I checked the independent relationships and applicable bindings of [R705](Yin_R_A0705_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding) and [R708](Yin_R_A0708_v1.md#finding).
Restoring the initial selectors and excluding subsequent decisions in memory reproduced their proposal blobs for C753, C754 and C756 respectively.
I reuse their unchanged coverage of interpolation and labels, separated powers and the logarithm, simultaneous elimination, and the common class and complementary average.
R705 also records the earlier matrix obstruction over the fraction field.
The passage to this action, the two scalar constructions and the stated coefficient ranges were checked here.

I checked [Hungerford, V, Corollary 5.9, p. 281](../../literature/pdf/Hun74.pdf#page=307) for an irreducible of degree \(a\) over the prime field and [Lück, Theorem 14.18(1)–(2), p. 24](../../literature/pdf/Luc22.pdf#page=24) for the products and shears with the [positive spectral variable](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
I accept these inputs at statement and applicability depth without re-auditing the general proofs.
For attribution of steps proved directly, I checked [Voight, *Quaternion Algebras*, v.1.0.7u, Remark 28.3.4, p. 470](../../literature/pdf/Voi21--author.pdf#page=490) and [Exercise 28.4(a), p. 489](../../literature/pdf/Voi21--author.pdf#page=509) on elementary generation for \(n\ge2\) over a Euclidean domain.
Lemma 28.3.3 itself treats size two.
[Löh, Corollary 4.2.14, p. 94](../../literature/pdf/Loh17--author.pdf#page=106) gives finite generation of finite-index subgroups.
[Crow, arXiv v1, Corollary 2.4, p. 4](../../literature/pdf/Cro05--arxiv-v1.pdf#page=4) gives simplicity for a faithful action on a \(\Gamma\)-simple commutative domain, as here for the field \(K\).

I checked the finite-factor reduction in [Dykema and Juschenko, Theorem 2.2, pp. 46–47](../../literature/pdf/DJ15.pdf#page=3) and [Jaikin-Zapirain, Proposition 2.1, pp. 2–3](../../literature/pdf/JZ26.pdf#page=2).
[OpenAI, (4.19)–(4.25), pp. 13–14](../../literature/pdf/Ope26a.pdf#page=13) uses permuted character projections.
[C648](../../claims/Yin_C_A0648_v1.md#prime-field-scalar-factors) gives the prime-field complementary coordinate averages with a symmetric group.
Here regular translations by \(E\) suffice and the required finite factor lies inside the stated quotient.
These comparisons supply attribution only.
I checked [Virili, arXiv v2, Theorem A, p. 3](../../literature/pdf/Vir19--arxiv-v2.pdf#page=3), which assumes a left Noetherian ring and a finitely generated amenable acting group.
For the distinct withdrawn preprint I used the [recorded check of the author's v4 notice](../literature/Vir14/readme.md#unaudited-discovery-overview) and R705 concerning the proof of Theorem 4.5.
I did not independently retrieve that notice or rely on the withdrawn argument.
I found no unresolved mathematical premise or substantive attribution gap at this scope.

The finite negative logarithm leaves both [A0006 v2 lower-bound questions](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) open.
The result separates ordinary stable finiteness on all powers from the determinant bound in [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question).
It does not decide \(\mathrm{EF}^\infty(G)\), the converse from that stronger condition, direct-product permanence or the single-group implications from \(D\).
This review makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C758 v1 proposal](../../claims/Yin_C_A0758_v1.md#decision-initial) | Fixed proposal, declared inputs and full argument at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0758_v1.md#statement) | All three parts, the same module, and all prime, field, ring, power and action quantifiers. |
| [Finding](#finding) | [Acting group](../../claims/Yin_C_A0758_v1.md#the-acting-group-and-two-commuting-subgroups) | Generation, finite quotients, conjugacy, commuting blocks, size and index. |
| [Finding](#finding) | [Module and integral test](../../claims/Yin_C_A0758_v1.md#an-induced-module-and-an-integral-test) | Basis, identification, widths, induction, stable finiteness and exact logarithm. |
| [Finding](#finding) | [Field and localization](../../claims/Yin_C_A0758_v1.md#the-field-and-the-localization) | Monomial action, faithfulness, fixed field, center, simplicity, two-sided fractions and universal property. |
| [Finding](#finding) | [Scalar inverses](../../claims/Yin_C_A0758_v1.md#scalar-inverses-after-localization) | Blocks, commuting matrix units, unitality, both pairs, single orbit of denominators and finite generation. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_A0758_v1.md#reducing-the-normal-subgroup-modulo-a-different-prime) | Product subgroup, corners, scalar defect and stable finiteness in the other characteristic. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0758_v1.md#sources-and-scope) | Attribution, comparisons and actual dependence. |
| [Finding](#finding) | [C753 field](../../claims/Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Grid, all lines, interpolation and size bound. |
| [Finding](#finding) | [C753 labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Polynomial blocks, increments and congruence filtration. |
| [Finding](#finding) | [C753 module](../../claims/Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | Presentation (7) for the retained positions. |
| [Finding](#finding) | [C753 factors](../../claims/Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Boundary orientation, column permutation and right multiplier. |
| [Finding](#finding) | [C753 stability](../../claims/Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Finite images, Laurent expansion, normal kernel powers and idempotent defect. |
| [Finding](#finding) | [C753 logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Integral lift, cyclic spectrum and summed logarithm with a common element. |
| [Finding](#finding) | [C754 basis](../../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Simultaneous basis on the three-coordinate lines. |
| [Finding](#finding) | [C756 orbit](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Primitive invariant quotient of the summand of omitted words. |
| [Finding](#finding) | [C756 corner](../../claims/Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) | Complement of the cyclic average and restriction of factors. |
| [Finding](#finding) | [R705](Yin_R_A0705_v1.md#finding) | Earlier fraction-field observation and the specified C753 inputs. |
| [Finding](#finding) | [R706](Yin_R_A0706_v1.md#finding) | General elimination including all translates. |
| [Finding](#finding) | [R708](Yin_R_A0708_v1.md#finding) | Common class and averaging argument. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=307) | V.5.9 for positive degree over the prime field. |
| [Finding](#finding) | [Lück](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero convention and Theorem 14.18(1)–(2). |
| [Finding](#finding) | [Voight](../../literature/pdf/Voi21--author.pdf#page=490) | Remark 28.3.4 and Exercise 28.4(a) on elementary generation. |
| [Finding](#finding) | [Löh](../../literature/pdf/Loh17--author.pdf#page=106) | Corollary 4.2.14 for the congruence subgroup. |
| [Finding](#finding) | [Crow](../../literature/pdf/Cro05--arxiv-v1.pdf#page=4) | Corollary 2.4 for a faithful action on a field. |
| [Finding](#finding) | [C648](../../claims/Yin_C_A0648_v1.md#prime-field-scalar-factors) | Prime-field coordinate averages for comparison. |
| [Finding](#finding) | [Dykema and Juschenko](../../literature/pdf/DJ15.pdf#page=3) | Theorem 2.2 and adjoining the complementary identity. |
| [Finding](#finding) | [Jaikin-Zapirain](../../literature/pdf/JZ26.pdf#page=2) | Proposition 2.1 on direct products with finite groups. |
| [Finding](#finding) | [OpenAI](../../literature/pdf/Ope26a.pdf#page=13) | Equations (4.19)–(4.25) on permuted idempotents. |
| [Finding](#finding) | [Virili](../../literature/pdf/Vir19--arxiv-v2.pdf#page=3) | Theorem A and its amenability requirement. |
| [Finding](#finding) | [Withdrawal](../literature/Vir14/readme.md#unaudited-discovery-overview) | Scope of the recorded notice only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, powers, determinant and evaluation scope. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Finite negative value and limits of the example. |

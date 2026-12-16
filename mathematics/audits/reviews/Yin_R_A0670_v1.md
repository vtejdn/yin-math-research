---
author: Yin
---

# Independent review of the obstruction for a free extension of a Kazhdan group

## Finding

At 2026-12-16T01:10 UTC I found both parts of the [statement of C719 v1](../../claims/Yin_C_A0719_v1.md#statement) proved at Git blob `279e3b1332af8f6d311e82e5886a31bbee77ff18`, including the dyadic application and the uniform assertion for finite lists of relations.
I reviewed for Yin in a separate isolated agent context with no role in developing or repairing the argument.
I received the fixed input, scope and reference to [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) without development dialogue, drafts, an author defense or a proposed verdict.
I formed and reported my initial findings from the mathematics before consulting the earlier independent findings on the inputs.
I then compared their relationships, bindings and relevant arguments and checked the source applications below.
The exclusion concerns the specified approximations and leaves the integral determinant bound on the dyadic group undecided.
This review does not assess Task completion.

### Passing to the base group

The column distance is bi-invariant because left multiplication preserves equality of output pairs and right multiplication permutes the column tests.
Thus fixed word substitutions preserve vanishing errors, including the replacement of \(w\) by an \(S\)-word since the free quotient is residually finite by the finite path construction.
An ultraproduct detecting \(w\) permits simultaneous selection for each finite list of relations and one fixed positive lower bound at \(w\).
The converse follows along any free ultrafilter on the sequence.
If the represented element is trivial, (1) already contradicts its own relation test.

The permutation image \(D\) is sofic by taking a Cartesian power before choosing a coordinate for each finite set of tests.
After diagonal extraction, words in its kernel have ordinary moved fractions tending to zero.
The additional sofic model of \(D\) gives asymptotic separation on the other words and preserves every original differing column on its full fiber.
For the expansion step only the image of \(N\) needs to have property (T), which passes to this quotient by pulling back unitary representations.
On distinct nontrivial image letters the hypotheses of [Kun's theorem as stated by Alekseev and Thom, arXiv:2608.05362v1, Theorem 2.5, pp. 3–4](../../literature/pdf/AT26.pdf#page=4) hold with the outgoing boundary of Definition 2.2.
Copying edits to repeated letters and setting trivial letters to the identity gives the same expansion bound on every component.
For finite image the multiplication tables of representative words on good sites give regular orbits, with singletons sufficient on the exceptional sites.

For each component the minimum error for a field of vertices lies between zero and \(|S|\).
If the weighted mean exceeds \(\delta>0\), the components with minimum at least \(\delta/2\) have weight at least \(\delta/(2|S|)\).
Select a subsequence on which the weighted sum of the errors for the first \(k\) relations of \(N\) tends to zero as \(k\) increases.
Some component of that positive weight class then has sum tending to zero, contradicting [C708, (4)](../../claims/Yin_C_A0708_v1.md#a-field-of-vertices) on the selected components.
That result uses property (T) of \(N\) itself and requires no surviving word.
The one-vertex graph of groups has a single orbit of vertices, so all these choices use the same stabilizer \(A\).
Simultaneous diagonal conjugation preserves lengths on the free letters too, and only the exceptional \(S\)-labels need erasure.

For (7), the intersection fixes both endpoints \(A,r^{-1}A\), hence the first edge joining them along the geodesic.
Both orientations have incident subgroup \(B_i\) up to conjugacy in \(A\).
The cosets and the absence of inversions follow from [Diekert and Weiß, arXiv:1307.8297v3, §3.3, p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26).
Corollary 3.9 on p. 23 and Remark 3.13(ii) on p. 25 give vertex injectivity and normal form.
With \(q_t(x)=l_x r k_x\), (5) keeps \(r\) fixed across each good \(S\)-arrow and places \(k_{x'}c_s(x)k_x^{-1}\) in that intersection.
This proves (6) on \(D_t\) with the stated order \(k_x^{-1}v_r\).

Reversing good arrows loses at most the bad arrows and the boundary, with equal incoming and outgoing boundary counts.
Following a fixed number of arrows gives (6) on each fixed word.
When joining two choices, a change between them can occur only across the boundary of the preferred set.
For any competing sequence \(Z\), the diagonal maxima thus give \(\limsup |Y\cup Z|/|X_n|\le m\), whereas \(|Y|/|X_n|\to m\).
This yields \(|Z\setminus Y|=o(|X_n|)\) without a simultaneous choice over all competitors.
On \(Y\setminus D_t\), (5) for a word representing \(\alpha_t^{-1}(s)\) transports the choices by \(q_t(x)b_x\) inside \(A\).
The image of the remaining part lies in \(D_{t^{-1}}\), another competitor.
Thus \(Y\) is almost invariant under every free letter.

Completing partial permutations on each side costs at most the sum of the corresponding boundary fractions along each fixed word, measured on the entire site set.
This includes the cases of limiting mass zero or one.
On \(Y\) the two \(S\)-paths in a positive conjugation relation each have a constant type off negligible errors.
The equality \(q'b_i=b_kq\) therefore gives exactly the required equality in \(L\) by (2).
Using inverses of the assigned positive letters suffices since the actions on \(N\) are automorphisms and the quotient has no further relations.
Injectivity on each \(B_i\) preserves the contribution of the \(S\)-word \(w\) on \(Y\).
A positive upper limit of this contribution would give a surviving subsequence over sofic groups.
For each finite test one first fixes the outer permutations, then approximates all labels, inverses and partial products by permutations.
A moved outer site contributes its whole fiber, and a fixed one contributes the nonidentity indicator of its label up to arbitrarily small error.
This yields a sofic image detecting \(w\), contrary to \(w\in S(P)\).
By (8) the complementary assignment over \(A\) retains the full positive lower bound up to vanishing errors.

### Double cosets and the two module directions

For \(b_krb_i=b'_krb'_i\) the element \(b_i(b'_i)^{-1}\) conjugates by \(r\) to \(b_k^{-1}b'_k\).
This gives well-definedness in (9) independently for each ordered pair of types.
For amenable edges the finite product is amenable by product Følner sets.
Subgroups inherit the condition by splitting a Følner set into right cosets and retaining a piece with at most the size-weighted mean relative boundary for a finite test in the subgroup.
Here I use [Collins and Dykema, p. 102](../../literature/pdf/CD11.pdf#page=2) for the Følner convention.
All groups at each finite stage are countable, and normal form keeps the original factors embedded.
The line of copies in C697 uses [Elek and Szabó, arXiv:1010.3424v2, Theorem 1, p. 2](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) on every finite interval for arbitrary amenable amalgams, then the shift extension.
Increasing unions suffice for both the intervals and the countable set of new letters.
The auxiliary edges in C697 contain the central subgroup being removed and remain solvable after quotienting.
They can therefore be removed first without changing the original loops.

In (10), halving the column while doubling the row preserves their pairing, and every indicated linear transformation fixes \(2\mathbb Zj_*\) in the last slot.
With \(d=n!\) the subgroup obtained by omitting \(t\) and \(\mathrm{GL}(E;j_*)\) is exhausted by the indicated lattices because mixed products of two entries with denominator \(d\) have denominator dividing \(d^2\).
Scaling by \(d,d,d^2\) gives an integral law with the last star coordinate modulo \(2d^2\).
Reduction at multiples of \(2d^2\) respects that coordinate and separates any fixed nonzero entry elsewhere for large enough modulus.
The cyclic extension calculation applies first to \(t\).
The stabilizer of \(j_*\) on \(E\) has additive kernel and multiplicative rational quotient by the formula for the image of \(a\).
For either abelian quotient a finite test projects into a finitely generated subgroup, whose successive cyclic factors suffice on the preimages.
The finite extension argument uses the section embedding and the regular quotient coordinate.
An extension with infinite cyclic quotient splits and embeds in the unrestricted wreath product by the shift using coordinates \(\alpha^{-i}(g)\) for its action \(\alpha\).
Neither requires torsion-freeness.
The amenable quotient permanence is also recorded by Elek and Szabó on p. 1.

Replacing the Heisenberg last coordinate \(z\) by the additive coordinate \(z-uv\) gives the subtraction in (10) after a column acts.
For C697 the sum of syllables respects all graph relations and is injective on the edge clique before the common central quotient.
Every original loop acts by an invertible linear map on its rational edge span fixing \(j_*\), so extension on a complement gives (11).
No commutation of different loop letters is required.
The type \(b_{j_*}\) has precisely the two independent directions \(j_*,a\), even for a singleton pattern list.
The only kernel on its unquotiented module in \(L(E)\) is the stated subgroup in the last coordinate.

For fixed \(r\), invertibility of \(\beta_r\) and fixation of \(j_*\) exclude \(\beta_r(a)\in\mathbb Qj_*\).
If \(\beta_r(a)\notin E\) one may prescribe \(p\beta_r(a)=a\) while fixing \(E\), and otherwise every projection fixing \(E\) works.
It descends on all four coordinates since it fixes the central relation.
For \(b, rbr^{-1}\in B\) the acting part becomes \(h'=t_r h t_r^{-1}\) and projection of the module part gives
\[
             v'=t_r\gamma(v)+(1-h')p u_r .
\]
This is conjugation by the same \(l_r\) for the entire intersection in (9).
The argument requires no multiplicative choice across representatives.

After removal of \(b_{j_*}\), every remaining shear adds a vector with zero star component and the doublings leave the star unchanged.
The star projection thus extends by trivial loop images and detects the entire central kernel of the quotient onto the image in \(\bar Q(e)\).
That quotient is residually finite by the independent checks of C696 and C697 at every unflagged index.
The two maps are jointly injective, giving soficity of the remaining base.
One of the three coefficient types occurs infinitely often, so no uniform bound on the presentations is needed.

### Normalizers and the dyadic application

For a nontrivial image \(J\) of \(\Delta\), exhaustion in (12) forces the sum of lengths on a fixed generating set of \(J\) to be at least \(1-o(1)\).
One generator therefore survives on a subsequence.
Conversely a permutation length bounded away from zero for some \(w_i\) on a subsequence already gives a sofic image detecting \(J\), hence a one-site test for every generating subset.
Otherwise simultaneous fixed sites of the \(w_i\) have proportion tending to one.
The finite presentation ensures the labels there generate images of \(\Delta\) off negligible errors.
Survival of a fixed word in those generators leaves a positive lower bound on the fraction of nontrivial images.
Testing conjugates in both directions gives both inclusions in (13).

On a slow exhaustion the total relation errors, failures of (13) and outgoing color boundaries are \(o(|X_n|)\).
Dividing by the total mass of nontrivial colors gives a vanishing weighted average of the errors relative to each color.
Selecting a color by this average controls the errors even if its own fraction tends to zero.
The first exit estimate applies also to inverse steps, so after restriction the original fixed sites and labels of all \(w_i\) persist off vanishing relative errors.
Changing coordinates identifies the selected subgroups with \(J_n\) and puts the good generator entries in its normalizer.

For the prescribed outer table the forward and reverse expressions for each generating \(B\) give exactly \(J_n\) at good fixed sites.
There are only finitely many such expressions to test before choosing \(n\).
The inner table can then contain every label and pairwise product, and (12) tests every generating subset of that table.
The multiplication error and the common identity fraction are each below \(2\varepsilon/3\), allowing \(\varepsilon/3\) for the exceptional outer columns and \(\varepsilon/3\) for the inner errors.
If no such \(B\) exists the second condition is vacuous.
The same reasoning applies to exact monomial maps because each diagonal evaluation maps \(J\) onto \(J'\).

For subgroups, products and extensions with the stated kernel condition, inclusion or one projection preserves a nontrivial image.
For finite index, failure of detection by the coset action puts \(J\) inside the subgroup, and every representative in the normalizer conjugates it onto itself.
In the wreath base, finite generation gives a finite union of supports invariant under the projected normalizer.
The evaluations along any orbit there are nontrivial and conjugate by the destination labels, giving the required coordinate changes.
The alternative of nontrivial projection is immediate.
For the approximation rule, \(\langle T,J\rangle\) is finitely generated and \(J\) is normal in it.
The preceding substitution therefore verifies (12) for each required table relative to the original \(\mathcal L\).
Closure under the rules follows with no dependence on the depth of construction.
The same argument extends the closure assertion of C708 for a Kazhdan source using its initial tree class.
If \(U=1\) survival is impossible directly, and otherwise every possible surviving replacement generator belongs to \(S(P)\).

For C467 the coefficient ring of the elementary matrices is associative, unital and finitely generated, with matrix size three.
[Ershov and Jaikin-Zapirain, arXiv:0809.4095v2, Theorem 1.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) gives property (T), inherited by the quotient.
Its central subgroup \(\mathbb Z[1/2]^3/\mathbb Ze_1\) ensures infinitude.
The two free generators normalize \(\Gamma\), acting on its central elements by the cycle and dilation of [Burton and Juschenko, Theorem B, (1.1), pp. 2–3](../../literature/pdf/BJ26.pdf#page=2).
Thus the theorem gives nonsoficity of the countable extension.
Every nontrivial subgroup of the central dyadic line contains \(j\).
Preserving \(j\) in a sofic image would thus give an embedding together with the residually finite quotient by that line, contradicting nonsoficity.
This is the part of C659 needed here.

An involution in \(H\) of C700 survives in a finite image since its finite residual is free.
The groups \(K,W(K),B\) are torsion-free, and \(Q\) is already in \(\mathcal L\).
The operations include the cyclic lamps and arbitrary sofic direct factors.
In [Jaikin-Zapirain, §6.3, pp. 493–494](../../literature/pdf/JZ19.pdf#page=30) inverse right translations in coordinates \(h^{-1}r_x\) give exactly the column action, so the fixed point tests force length tending to one on \(j\).
One column suffices for local embeddings on finite tables.
Failure of a uniform finite test at some positive tolerance would give (1) on an exhaustion of the relations of the fixed marking.

### Scope of the input checks

I accept the external statements above with the hypotheses just checked, without a new audit of their full proofs.
The bindings below reuse earlier independent findings only at the indicated unchanged inputs.
I matched the candidate hashes of C708, C696, C697, C658, C659 and C700 by reconstructing the earlier decision selections in memory, including the four originally paired dependency rows of C700.
I compared the relevant passages of C467, C586 and C555 with their reviewed Git blobs and checked the cited C377 and C458 interfaces directly against the original sources.

The last dependency description in the [initial decision](../../claims/Yin_C_A0719_v1.md#decision-initial) misidentifies the use of C555 as a free group embedding.
The inputs are the [finite extension](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) and [shift](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) arguments.
C586 points to the tree action of C377 v5 and its separate subgroup presentation is unnecessary here.
These scope corrections concern the dependency descriptions only.
I found no unresolved mathematical input or further attribution issue in the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0719_v1.md#decision-initial) | Initial decision of 2026-12-16T01:03 UTC, with the input descriptions qualified above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0719_v1.md#statement) | Both classes, all quantifiers, ultraproduct equivalence, example and finite tolerance. |
| [Finding](#finding) | [HNN transfer](../../claims/Yin_C_A0719_v1.md#an-hnn-extension-as-coefficient-group) | Whole transfer through (2)–(8), simultaneous fields, maximal set, transport and both assignments. |
| [Finding](#finding) | [Double cosets](../../claims/Yin_C_A0719_v1.md#implementing-the-double-cosets) | All of (9)–(11), amenable edges, rational module, soficity and conjugation on the intersection. |
| [Finding](#finding) | [Base](../../claims/Yin_C_A0719_v1.md#the-base-after-removing-the-loops) | The two maps on the embedded base and conclusion for varying groups. |
| [Finding](#finding) | [Normalizers](../../claims/Yin_C_A0719_v1.md#normalizers-and-approximations-of-the-coefficients) | Both implications for (12), (13), restriction, substitution, all operations and change of generator. |
| [Finding](#finding) | [Dyadic group](../../claims/Yin_C_A0719_v1.md#the-prescribed-dyadic-group) | All applications and limitations, including the mixed tests and finite lists. |
| [Finding](#finding) | [C708](../../claims/Yin_C_A0708_v1.md#column-distance) | Metric, expansion, [field (4)](../../claims/Yin_C_A0708_v1.md#a-field-of-vertices), length tests and normalizer calculations as in [R659](Yin_R_A0659_v1.md#finding). |
| [Finding](#finding) | [C696](../../claims/Yin_C_A0696_v1.md#the-central-line-at-the-vertex-and-at-the-edges) | Edge modules, star quotients and [separation](../../claims/Yin_C_A0696_v1.md#two-residually-finite-groups) as in [R647](Yin_R_A0647_v1.md#finding). |
| [Finding](#finding) | [C697](../../claims/Yin_C_A0697_v1.md#statement) | Clique, scaling, both edge families, central quotient, separation and [HNN argument](../../claims/Yin_C_A0697_v1.md#restoring-the-dyadic-columns-and-the-extra-loops) as in [R648](Yin_R_A0648_v1.md#finding). |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#the-group) | Kazhdan kernel, action, nonsoficity, [two quotients](../../claims/Yin_C_A0467_v1.md#two-central-quotients) and path construction as in [R408](Yin_R_A0408_v1.md#finding). |
| [Finding](#finding) | [C659](../../claims/Yin_C_A0659_v1.md#a-concrete-starting-group) | Killing the involution as in [R610](Yin_R_A0610_v1.md#finding). |
| [Finding](#finding) | [C458](../../claims/Yin_C_A0458_v1.md#general-approximations) | Representative convention in [R400](Yin_R_A0400_v1.md#general-approximation) and [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions). |
| [Finding](#finding) | [C700](../../claims/Yin_C_A0700_v1.md#the-diagonal-choice) | Starting groups, [finite residual](../../claims/Yin_C_A0700_v1.md#the-finite-residual), torsion and mixed list as in [R651](Yin_R_A0651_v1.md#finding). |
| [Finding](#finding) | [C658](../../claims/Yin_C_A0658_v1.md#sofic-images-and-the-common-involution) | Cartesian powers in arbitrary permutation ultraproducts as in [R609](Yin_R_A0609_v1.md#finding). |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#the-subgroup-and-its-presentation) | Tree action reference only, as in [R532](Yin_R_A0532_v1.md#finding). |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form and coset action for arbitrary vertex groups as in [R304 v5](Yin_R_A0304_v5.md#general-prime-finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Shift and [finite extension](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) calculations as in [R499](Yin_R_A0499_v1.md#finding). |

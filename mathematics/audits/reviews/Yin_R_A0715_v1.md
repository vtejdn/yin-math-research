---
author: Yin
---

# Independent review of rational solutions on finitely many subgroup cosets

## Finding

At 2026-12-16T07:32 UTC I completed the independent mathematical checks for Yin on the [initial C763 v1 proposal](../../claims/Yin_C_A0763_v1.md#decision-initial), Git blob `bbcca66fabf201cbdd39758e9dd9b0eedefeb8a5`.
I worked in a separate context and took no part in development or repair.
I received the fixed input, scope and [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) without drafts, proposer discussion, defenses or prior verdicts.
I formed and reported my initial findings from the mathematics before consulting earlier project reviews of the inputs.
After that report I received suggestions for elementary verifications of two background group facts in the examples.
I checked those facts against the original sources identified below without relying on the suggestions.

**Both versions establish all three assertions and the stated examples under their respective hypotheses.**
The conclusions on the finite-rank equation concern a given witness tuple with one of two support properties.
They imply membership in the division closure of the indicated coefficient ring, which gives the requested rationality when that closure is \(D_G\).
They neither produce supported witnesses for every rational element nor settle unrestricted deletion for all finitely generated torsion-free groups.
This finding covers C763 alone.

### Rings and finite systems

The right cosets carry copies of the smaller left regular representation, preserving supports, relative inverses and the trace at the identity.
Thus the subgroup inclusions preserve the two closures in the direction required, as in [C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) and [R172 v3](Yin_R_A0172_v3.md#locally-indicable-quotients).
Adjoints preserve the generators of \(E\) and commute with inversion on units, so both \(E\) and \(\mathcal D\) are closed under adjoints.
If each \(R_{K_j}=D_{K_j}\), then \(\mathbb CG\subseteq E\subseteq D_G\), giving \(\mathcal D=D_G\).

I checked [C418](../../claims/Yin_C_A0418_v1.md#finite-columns-and-the-obstruction-for-nonamenable-groups) with [R360](Yin_R_A0360_v1.md#exact-windows).
Condition (1) gives equality of the two subgroup closures by the kernel projection and bordered matrix argument there.
For a row \([s,-a]\) with \(s\) an affiliated unit, the second coordinate of its affiliated kernel is unrestricted.
Hence the lower row \(C_0\) of a spanning matrix has full left support and \(C_0C_0^*\) gives the right Ore denominator.
Common multiples of denominators are again available among the affiliated units, and a unit fraction has unit numerator.
Conversely clearing a kernel projection on the right preserves its affiliated image and gives (1).
The [local bound](../../claims/Yin_C_A0418_v1.md#the-full-center-for-an-amenable-group) is needed only in a finitely generated subgroup containing the finitely many labels of an expression.

### Elimination and lifting

Partitioning Fourier coefficients among covering cosets acts on square-summable vectors.
Multiplication by the fixed reconstruction matrix takes every solution of the split equations back to a solution of the original equations and commutes with the left coefficients in (2).
For each output, grouping the terms by distinct right cosets separates the coordinates of \(xB\) by restriction followed by right translation.
This checks the change of side from [C134](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) and [R166](Yin_R_A0166_v1.md#coamenable-subgroups) directly.

In the terminal system a nonzero coefficient in a grouped output has to be canceled by a different group index.
Each contributing intersection containing \(u\) is \((K_j\cap K_l)u\), so finitely many finite sets suffice.
This agrees after adjoints with [C581](../../claims/Yin_C_A0581_v1.md#affiliated-sums) and [R526](Yin_R_A0526_v1.md#finding).
Since \(d_j=y_jB_j\), one has \(d_jB_j^\dagger B_j=d_j\).
The particular solutions therefore work jointly, while each padded row of \(I-B_jB_j^\dagger\) kills its summand separately.
With one group all \(d_j\) vanish, and an empty list supplies only the zero row.

At a general step multiplication by \(g^{-1}\) takes an intersection in \(Hg\) to \((H\cap L)ug^{-1}\) with \(ug^{-1}\in H\).
Thus the split variables in (5) really belong to the remaining coefficient spaces.
Condition (1) gives \(WW^\dagger=I-B^\dagger B\) in the ambient matrix ring.
Consequently \(dW=0\) implies \(d=dB^\dagger B\) for any affiliated row, and the converse follows from \(BW=0\).
For a solution of (7) over \(E\) the lifted first component therefore has product \(y_l C\) with \(B\), regardless of the support of \(y_l\).
Lifting is right matrix multiplication, so the same left coefficients recover the actual row up to \(x(I-BB^\dagger)\).
Every row of this last projection gives a solution over \(D_H\) after padding.
Zero blocks, empty intersection lists and coincident covering cosets cause no exception.

### Projection and witnesses

Applying (2) to \(vA^*=0\) gives \(AV=0\) in the affiliated ring, hence \(V=PV\) by multiplication by \(A^\dagger\).
The affiliated image of \(V\) contains every given \(v^*\) and by hypothesis equals \(PU_G^n\).
The columns of \(P\) themselves generate that module.
Thus \(VV^*\) and \(A^*A\) have complementary supports even for unbounded \(V\), and multiplying their invertible sum on the left by \(P\) gives \(VV^*\).
For any square affiliated unit over \(\mathcal D\), each initial collection of columns is injective, so each leading Gram block is invertible by positivity and finiteness.
Inverting these blocks successively gives scalar Schur pivots invertible in \(U_G\), hence inverses in \(\mathcal D\).
Multiplication of the inverse Gram matrix by the adjoint gives the original inverse, proving the ring assertion in (8) even at \(P=0,I\).
Only this algebraic part of [C132](../../claims/Yin_C_A0132_v1.md#argument) is used, as checked in [R166](Yin_R_A0166_v1.md#maximal-rank-fibers) and explicitly for general groups in [R341 v4](Yin_R_A0341_v4.md#finite-index-in-both-directions).

I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) directly and compared [R172 v2](Yin_R_A0172_v2.md#whole-finding), since [R165 v1](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
The pairing \(\tau(w\xi)\) identifies \(w\) linearly with a bounded linear functional on \(L^2\), using \(w^*\) as its representing vector.
Choosing a range basis gives exactly the tensors in (9), and independence of a first-factor basis proves injectivity of the tensor identification.
The two compositions with right multiplication contribute \(vX_j\otimes w\) and \(v\otimes X_jw\) respectively, the latter by \(\tau(w\xi X_j)=\tau(X_jw\xi)\).
This verifies the order and sign for the commutator.

Dependence of \(b,t\) gives \(b=\lambda t\) because \(t\) is a unit.
Otherwise their coefficients in a second-factor basis force both \(s\) and \(a\) to have the prescribed support.
Every basis coefficient gives an equation over \(\mathbb CG\) on the first factors, including the coefficients other than those of \(b,t\).
All of them persist for each solution over \(E\), so in the algebraic tensor product of affiliated rings one may multiply out to obtain \(s_l b=a_l t\).
Hence \(a_l=s_lu\).
For the kernel projection \(p\) of \(C=\sum_l s_l^*s_l\) in (10), the identity \(\sum_l(s_lp)^*(s_lp)=pCp=0\) forces each \(s_lp=0\).
The same left combination gives \(sp=0\), so \(p=0\) and \(C\) is an affiliated unit.
This proves (10) without requiring an individual invertible \(s_l\).
Taking adjoints reverses the commutator sign and gives \(t^*P_ea^*-b^*P_es^*\) for the inverse marking, with the two fraction expressions for \(u^*\) in the stated order.
The empty marking forces the dependent case.
The [C131 v4 criterion](../../claims/Yin_C_A0131_v4.md#statement) with [R165 v5](Yin_R_A0165_v5.md#prescribed-witness-space) specifies the local test under discussion.
The comparison with [C137](../../claims/Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector) concerns encoding linear relations only.

### Expected supports

At step \(i\), collecting each term \(ag\) in its right coset changes \(a\) only by a right subgroup translation.
These coefficients remain bounded in \(S_i\), as needed for the square-summable actual variables.
By (11) a finite further splitting puts each new coordinate in both \(J_i\) and its assigned later subgroup.
The matrix \(C\) still has entries in \(\mathbb C L_i\).
The relative inverse identities give \(yC(I-B^\dagger B)=0\) exactly when \(yq=0\).

For every subgroup projection \(r\), equality of the two compression traces in the proposal and faithfulness give \(q\le r\) exactly when \(\pi\le r\).
In particular \(q\le\pi\).
For a row over \(U_{J_i}\) its kernel projection is such an \(r\), proving the equivalence in (14).
For an arbitrary lifted row only \(y\pi=0\Rightarrow yq=0\) is used.
The first alternative places the whole new block in one later subgroup containing \(J_i\), with bounded coefficient matrix \(\pi\).
The second gives a group-ring matrix because the same \(d\) clears the whole projection on the right, and canceling \(d I_b\) remains valid in the ambient affiliated ring.
Both preserve the required form of the remaining equations, and the lift and correction use \(B^\dagger\) over \(S_i\).
At the last subgroup coset separation gives \(xB=0\) directly.
No regularity of the ring generated by several subgroups has been assumed.

### Examples and incidence conditions

I checked [C1 v2](../../claims/Yin_C_A0001_v2.md#rational-kernel-localization) with [R2 v2](Yin_R_A0002_v2.md#whole-argument-finding).
The finite matrix lies over the subgroup of its labels, and the density conclusion (3) there passes up by taking finite sums of right translates.
For a set of finite-support columns dense in the required invariant space, the ranks of finite lists lie in a bounded interval of the relevant discrete lattice.
The empty list permits rank zero.
Adjoining any column to a maximizing list leaves the trace of the range projection unchanged, so inclusion and faithfulness give equality of the projections.
This proves (1) with a denominator local to the finitely generated subgroup, in particular under the indicated strong Atiyah hypothesis.

For the incidence example [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) gives the affiliated coordinate image by a finite system over the group ring.
The bounded coordinate selector composed with its kernel projection has left support \(q\), hence its Hilbert image is dense in the range of \(q\).
Selection preserves finite support.
Restriction \(T\) then has \((Tq)(Tq)^*=TqT^*=\mathbb E_{J_i}(q)\) by the subgroup Fourier coefficients.
The resulting closed range is right \(J_i\)-invariant, so the maximizing argument now uses only the rank lattice of \(J_i\).
It puts \(\pi\) over \(R_{J_i}\), and amenability of \(J_i\) gives (1) there and thus the common denominator.

I checked [C417](../../claims/Yin_C_A0417_v1.md#conclusions) with [R359](Yin_R_A0359_v1.md#rank-filtrations).
Its (3) applies in each finite size to projections over the rank closure, which is regular by continuity of relative inversion.
A finite rank denominator gives a positive lower bound on nonzero ranks in the regular closure by C399 v4 (8), hence rank closedness.
For the first alternative one still needs the stipulated inclusion \(J_i\le L_h\) in a single later subgroup.
The rank closure of \(R_{J_i}\) then embeds in the corresponding rank closure there.
In the amenable action on \(L_i\) by left translation all point stabilizers are trivial, so C417 part 3 applies.
For [C728](../../claims/Yin_C_A0728_v1.md#statement) with [R679](Yin_R_A0679_v1.md#finding), the determinant bound concerns all square integral matrices on \(L_i\) with zero omitted.
The image of \(J_i\) in \(L_i/S(L_i)\) must be amenable and the smaller comparison is for \(J_i\cap S(L_i)\) inside \(L_i\).
Virtual abelianness of this intersection suffices under the other two hypotheses.
In an ordering with every child before its parent, all descendants occur earlier, so the path to any later vertex passes through the parent.
The path hypothesis on subgroup intersections therefore gives (11) with index one.
An automorphism fixing the endpoints fixes every vertex on their path by distance from one endpoint.
This verifies the stabilizer example without imposing the two-sided incidence hypotheses of the full graph rank theorem.

### Sources and limits

I checked the following primary passages for statements, conventions and applicability and accept them at the indicated scopes without a new full audit of their proofs.
The established tracial inputs agree with the [source checks in R350](Yin_R_A0350_v1.md#source-completeness-and-limits).

* In the Anantharaman and Popa draft, [Theorems 7.2.8 and 7.3.2, pp. 105–107](../../literature/pdf/AP18.pdf#page=111), [Lemma 7.4.3 and Remark 7.4.4, pp. 113–114](../../literature/pdf/AP18.pdf#page=119), and [Theorem 9.1.2 and Remark 9.1.3, p. 140](../../literature/pdf/AP18.pdf#page=146) justify the closed operations, \(L^2\) realization, trace pairing and faithful expectation.
  These apply to general tracial von Neumann algebras and to finite matrices after scaling the trace.
* I matched [JZ19 U001](../literature/JZ19/Yin_U001.md#regular-closure-definitions) to [journal §§3.3–3.4, pp. 477–479](../../literature/pdf/JZ19.pdf#page=14).
  The algebraic statements on regularity and relative inverses apply since positive definiteness is inherited from the ambient ring.
  A rectangular matrix can be placed in an off-diagonal block of a square matrix and its relative inverse recovered in the opposite block.
  This uses no countability assumption from the group example of §3.2.
* In the 23 February 2007 draft of Bekka, de la Harpe and Valette, [the hint to Exercise 4.4.3, p. 227](../../literature/pdf/BHV08--draft-2007.pdf#page=233) gives the finite-index generator formula.
  With a finite symmetric generating set and right coset representatives including the identity, the factors \(ts\,\tau(ts)^{-1}\) telescope along a word in the subgroup, where \(\tau\) here selects the representative.
  Only finite generation is used.
  [Theorem G.2.1, Proposition G.2.2(ii)–(iii) and Corollary G.2.3, pp. 450–452](../../literature/pdf/BHV08--draft-2007.pdf#page=456) give amenability for abelian and finite groups and preservation by extensions and directed unions.
  This covers the elementary amenable class.
  [Corollary G.3.4, p. 457](../../literature/pdf/BHV08--draft-2007.pdf#page=463) and [Theorem G.5.1, p. 466](../../literature/pdf/BHV08--draft-2007.pdf#page=472) apply since discrete groups are locally compact with closed subgroups and finite compact tests.
* [Hungerford, II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) makes the torsion subgroup of the finitely generated abelian subgroup finite.
  A finite subgroup of the ambient finitely generated group has order bounded by that torsion order times the finite index.
  The kernel of the coset action is a finite-index normal subgroup contained in the abelian subgroup, giving the elementary amenable extension.
* I checked [Lin93 U001](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) against [Linnell, Theorems 1.3 and 1.5, pp. 562–564](../../literature/pdf/Lin93.pdf#page=3).
  With trivial free kernel the torsion-free case gives the domain input to [C1 v2 (7)](../../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness).
  For the virtually abelian example apply Theorem 1.5 to each finitely generated subgroup as its own normal overgroup.
  By parts (i)–(ii) the matrix closure is semisimple Artinian and closed under adjoints.
  Thus [the matrix argument in L73](../../ledger/Yin_L_A0073_v1.md#ascent-and-descent-of-kernel-projections) puts the kernel projection of \(A^*A\) in that closure.
  Part (v) puts its unnormalized trace in the reciprocal least-common-multiple lattice, with zero and the identity already on that lattice.

I reconstructed the proposal blobs in R526 and R679 in memory by restoring the original selectors and omitting the later decisions.
For R679 I also restored the former coefficient clause, whose subfield convention the finding explicitly records.
The complex cases used here are unchanged.
The other independent findings are used at their specified mathematical interfaces only.
The source checks above supply the finite-index and amenability references implicit in the examples.
I found no remaining mathematical dependency or attribution gap in these uses and made no assessment of priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0763_v1.md#decision-initial) | Fixed proposal dated 2026-12-16T07:27 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0763_v1.md#statement) | Both lists, closures, all three assertions and the separate range hypotheses. |
| [Finding](#finding) | [Projection version](../../claims/Yin_C_A0763_v1.md#using-the-support-of-a-conditional-expectation-in-place-of-denominators) | Ordered list, finite indices, both alternatives and the common denominator quantifier. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_A0763_v1.md#examples-of-allowed-subgroups) | Local nilpotence and rank bounds, strong Atiyah, elementary amenable and virtually abelian cases. |
| [Finding](#finding) | [Incidences](../../claims/Yin_C_A0763_v1.md#amenable-subgroups-and-comparison-at-an-incidence) | All incidence examples, finite determination after restriction, filtration hypotheses and tree argument. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_A0763_v1.md#eliminating-the-coefficients-on-one-subgroup) | Full induction in (4)–(7), unrestricted lifting and correction for arbitrary coset intersections. |
| [Finding](#finding) | [Kernel projection](../../claims/Yin_C_A0763_v1.md#recovering-the-kernel-projection) | Generation of the affiliated image, complementary supports and the inverse in (8). |
| [Finding](#finding) | [Witnesses](../../claims/Yin_C_A0763_v1.md#using-just-one-side-of-the-finite-rank-witnesses) | Full coefficient equations, tensor multiplication, positivity in (10) and the inverse marking. |
| [Finding](#finding) | [Second proof](../../claims/Yin_C_A0763_v1.md#proof-of-the-second-version) | Bounded coefficients, both directions in (14) on the subgroup and the ambient implication for lifting. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0763_v1.md#scope-and-source-checks) | Limits of the two arguments and the identified comparisons. |
| [Finding](#finding) | [C1 v2](../../claims/Yin_C_A0001_v2.md#rational-kernel-localization) | Finite-support density, affiliated domains and passage beyond finite generation. |
| [Finding](#finding) | [C1 v2 columns](../../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) | Formula (7) for amenable groups with complex group algebra a domain. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | Algebraic tensor identification and commutator sign. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Gram elimination over the indicated division-closed ring. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Actual subgroup inclusion and spectral operations. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Coordinate images, support projections and the discrete rank criterion. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 1 and 3, rank closures and supports of expectations. |
| [Finding](#finding) | [C418](../../claims/Yin_C_A0418_v1.md#group-ring-columns-and-fractions) | Finite columns, Ore fractions, closure equality and the locally bounded case. |
| [Finding](#finding) | [C728](../../claims/Yin_C_A0728_v1.md#statement) | Comparison in the original group and the distinct hypotheses of the full graph theorem. |
| [Finding](#finding) | [L73](../../ledger/Yin_L_A0073_v1.md#ascent-and-descent-of-kernel-projections) | Matrix regularity and kernel projections. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 and the finite torsion subgroup. |
| [Finding](#finding) | [Lin93](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Theorems 1.3 and 1.5 with their actual group hypotheses and unnormalized trace. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Algebraic matrix regularity, supports and relative inverses. |
| [Finding](#finding) | [AP18 operations](../../literature/pdf/AP18.pdf#page=111) | Closed affiliated operations and the square-integrable realization. |
| [Finding](#finding) | [AP18 pairing](../../literature/pdf/AP18.pdf#page=119) | Trace pairing and cyclicity for integrable products. |
| [Finding](#finding) | [AP18 expectation](../../literature/pdf/AP18.pdf#page=146) | Faithful trace-preserving expectation and compression. |
| [Finding](#finding) | [BHV08 generators](../../literature/pdf/BHV08--draft-2007.pdf#page=233) | Finite-index generation in the hint to Exercise 4.4.3. |
| [Finding](#finding) | [BHV08 amenability](../../literature/pdf/BHV08--draft-2007.pdf#page=456) | Theorem G.2.1, Proposition G.2.2(ii)–(iii) and Corollary G.2.3. |
| [Finding](#finding) | [BHV08 subgroups](../../literature/pdf/BHV08--draft-2007.pdf#page=463) | Corollary G.3.4 for discrete groups. |
| [Finding](#finding) | [BHV08 Følner sets](../../literature/pdf/BHV08--draft-2007.pdf#page=472) | Theorem G.5.1 with finite tests. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) | Switching the side of the cosets. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#affiliated-sums) | Comparison at the terminal finite intersections. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#statement) | Meaning of the local test and the quantifiers for A0003. |

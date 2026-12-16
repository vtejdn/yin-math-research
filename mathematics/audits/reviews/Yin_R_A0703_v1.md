---
author: Yin
---

# Independent review of short relations in the first modular rank

## Finding

At 2026-12-16T05:45 UTC I independently reviewed for Yin the entire [C752 v1 candidate](../../claims/Yin_C_A0752_v1.md#decision-initial) at Git blob `c08afcb9013956006e7cc9f2ca512a747223d77e`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without drafts, development discussions, strategy records, prior verdicts or author defenses.
I formed and reported initial findings from the candidate, the applicable rules, the two task questions and the necessary mathematical inputs before consulting prior findings on those inputs.
I then checked the earlier coverage at the precise uses below and completed the source checks.

**The argument establishes all four parts with the stated quantifiers.**
Each restriction on a short support is necessary for rank zero.
The numerical gaps apply outside the specified exceptions, with the separate hypothesis excluding elements of order \(p\) for the conjugation test.
The conclusions for a rational evaluation use a bound valid for the restricted ranks chosen in the proof.
The free letter gives stronger restrictions under its additional hypotheses.
Neither the general single-group implications of [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) nor the unrestricted bounds of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) follow here.
I made no Task completion assessment.

### Divided lifts and odd characteristic

The height comparison in C673 uses only the rank axioms and compatibility.
It gives closure of (2) under multiplication even for unequal denominators.
A zero rank at the common height for each entry implies the same for the matrix by subadditivity.
The first \(a\) deficiencies then sum to \(a r(X)\), which after multiplication by \(\log p\) exactly offsets the scaling in (3), including for singular rectangles.
The lattice argument in C604 applies because a nonzero difference of representatives of norm less than one contradicts (3).
The integral trace of left multiplication in the lattice gives \(|F|\) times each coefficient, which proves (4) for products of different lifts as well.
The first rank descends through the ideal entrywise.
The product lower bound makes an element of rank one regular there.
For infinite order the divisibility by \(1-X^m\) after removing a monomial works with repeated factors by taking the order of the unit in the finite quotient.
The two-term norm comparison of C598 uses only (3), with equality at two forcing an involution by faithfulness of the regular trace.

For the abelian test, C680 applies to \(\mathcal O\) and the trivial torsion-free factor.
On each primary coset the \(p\)-adic integral basis has exactly \(p^{j-1}(p-1)\) entries after dropping the last member of each string.
Divisibility by \(p\) therefore makes each string constant modulo \(p\).
The collision subgroups have index at least \(p\) and share the trivial character, so even \(p\) of them cannot cover.
With \(p\) labels the separating character gives all coefficients equal, and characters of the quotient by any nonidentity label force the other labels into its cyclic subgroup.
For four labels at three the zero image pairs opposite signs.
A nonzero image has one collision of equal signs and occupies a single three-point coset.
In both cases the two products of like-signed labels agree in every cyclic image.
Thus \(u=vw\), and a character detecting both \(v^3\) and \(w\) would violate the string condition at the identity.
Interchanging the factors gives both orders, and four distinct labels force independence.

For three terms the quadratic puts the two units in a finite commutative algebra.
At two the kernel on the finitely generated subgroup is then elementary abelian of finite index, hence finite, so (4) contradicts augmentation one.
In (5) the normalized positive spectral measure has mean \(T/r(h)\) for \(h^*h\).
The logarithmic bound uses this mean, while the second moment bounds \(r(h)\) from below.
When every multiplicity is at most two, the bound \(5T^2/2\) excludes \(p>5\) and would force equality at five, incompatible with four equal integral squares summing to ten.
Three equal differences give a progression or two orbits of an involution.
The outer Laurent coefficients in the first case and the surviving spectral idempotent in the second force finite order and commutation as claimed.
At three the disjoint edges give the same sign by comparing the Gram matrices.
Reversing the product by adjunction then gives commutation.
Otherwise, apart from progressions, only reversed involution edges can repeat, and \(36\le28+2k_1\) forces at least four.
After translating a vertex with two such neighbors, the relation makes the third neighbor selfadjoint as well, and an edge between neighbors supplies a commuting pair generating a finite algebra containing the remaining image.

For projections in \(\mathcal O\), equality in the contraction bound makes the compression of one by the other a projection, hence forces commutation.
In the plane case the possible cancellations over a common line require a separate check.
For a line on neither axis the common average commutes with both projections and recovers the differences of subgroup averages.
For an axis, convolution with \(3\mathbf1_{\{0\}}-1\) subtracts the sum from three times a shifted value.
The three possible coefficient lists have means \(0,2,-1\), respectively, each absent from its own list.
Thus permutability holds in all cases and every finite product of conjugates is a finite \(3\)-group.
For a single cyclic line the products of two conjugates have order at most nine, yielding the stronger elementary abelian conclusion.

### Characteristic two

Both Gram products give the central sums in (6).
The quadratic and interchange relations reduce the algebra to four generators as a module over its central coefficient ring.
Finite orders of all three labels imply a finite algebra and hence finite \(H\) by the same finite-index argument.
In the infinite case every nonzero polynomial in \(z\) is regular by the extreme Laurent term, so this first localization is faithful.
Assuming \(zy(y+z)\) is not nilpotent, the further localization remains nonzero.
Specialization uses the actual central subring.
A proper nonzero ideal in the localized polynomial ring has an irreducible factor away from the inverted factors, and in the absence of relations \(y=1\) works because \(z\) is transcendental.
In both cases of (7) the determinant annihilator cannot kill the unit while reducing to one.
The displayed \(N\) has determinant one and trace \(y\), and \(MN+NM\) has zero diagonal and off-diagonal entries \(z\) times those of \(N\).
The spectral idempotents of \(M\) therefore separate both off-diagonal matrix units.
The four-dimensional presentation maps onto the full matrix algebra, so the nonzero specialized quotient satisfies all the required group relations.

For finite \(H\), tensoring on group elements before extending linearly gives trace \(z^3+y^3+(z+y)^3=zy(z+y)\) on the relation, impossible for a nilpotent.
For infinite \(H\), \(I+N^{-1}(I+M)\) has both off-diagonal entries nonzero and the same two distinct eigenvalues as \(M\).
The coordinate norm over \(\mathbb F_2(t)\) only needs boundedness above and below for each fixed nonzero multiplier.
Strict dominance in both changes of basis makes the two domains disjoint and the ratio after a power at most \(2^{-2n}C_0/c_0\) in the appropriate direction.
The word argument works for negative powers and for different end generators by conjugation.
The recurrence already holds in the original quotient \(R\).
It puts the four tree labels in a rank-zero sum there, whereas the regular adjacency has no kernel and nonconstant square of mean four.
Strict logarithmic concavity contradicts (3).

In finite \(H\), \(T^2=zy(z+y)\) and the intertwining identities make the ideal of \(T\) nilpotent.
Each successive group kernel has order a power of two.
Squaring permutes the odd abelian quotient basis, so (4) forces cancellation in pairs there, leaving a cyclic quotient.
In infinite \(H\), exactly one of the other two labels has finite order by regularity and algebraicity of the central sums.
With that label \(b\), regularity of \(z(z+y)\) gives nilpotence of \(y\).
The relations modulo \(y\) give \(I^2=(y)\), and a finite list in \(1+I\) lies in one plus a finite nilpotent algebra.
Lifting through the elementary abelian kernel preserves local finiteness by the finite-index argument.
The image modulo \(I\) is infinite cyclic, since no \(A^j-1\) for \(j>0\) can be nilpotent.
If \(D_0\ne0\), a Laurent relation modulo \(I^2\) would give a central regular \(q\) with \(q^j I\subset I^{j+1}\) for every \(j\), forcing \(I=0\).
The independent involutions therefore have the two shift orbits of indices \(0,-1\), and projecting further modulo \(I\) separates every nonzero shift from the base.
This gives the restricted wreath quotient with kernel in \(L\).
The proof uses normality of \(L\) only in \(H\).

### Effectivity and conjugation

The short-support proof needs only (9) in addition to the stated algebraic conditions on the ranks.
The positive part imposes two linear comparisons for every rational lower rank test, lower approximation to \(\log p\) and upper logarithm test.
The upper tests on the Gram matrix need the factor \(1/2\).
Every forbidden pairing at two has finite witnesses, and the excluded planes and lines at three use only the marked labels and their differences.
Thus a point of the closed system with all the bounds \(1/j\) would give an actual zero relation outside the exceptions.
A finite obstruction gives the lower bound \(1/j\) for the largest included \(j\), with finite bit enumeration and rational elimination deciding each finite system.
The large-prime lift gives \(r(h)/(4s)\ge1/(4s^2)\).
These are termination arguments without a numerical evaluation of the constants.

The invariance subgroup \(V\) acts by permutations with kernel central in \(V\).
Its finitely generated center has finite torsion subgroup, giving the required bound on finite subgroup orders.
For two outside labels the cyclic group of the relative label \(v\) is normalized by \(V\).
The quotient in this extension is an image of \(V\), again with finitely generated center of finite index.
Thus C683 with trivial locally finite factor applies, and C680 gives rank one on nonzero elements in the torsion-free case.
The Gram difference has rank at most \(2\rho(w)\).
Under the putative failure it vanishes, and the coefficient at \(v\) survives even for \(v=v^{-1}\), since this possibility excludes characteristic two.
This puts the outside labels in one \(gV\).
Invariance gives \(g^{-1}Vg\subseteq V\), so the increasing union used in the proof is normal and retains the finite subgroup bound.
Its cyclic quotient preserves a finite bound and elementary amenability.
This also handles one outside label.
Each conjugation difference costs at most a factor of two, proving the induction including the zero differences.
In the separate two-coset argument the noncommuting choice gives a difference of two group elements of infinite relative order times a full-rank factor.

The marked translation tree has bounded size for fixed \(s,d\), even before collecting equal labels.
Each branch is a finite word test and excluding \(p\)-torsion is closed.
For the additional rank upper tests, (9) gives nonnegative logarithm, so the positive mass below \(2^{-j}\) in the Gram measure is at most \(n\log M/(j\log 2)\le 2nM/j\).
The remaining error tends to zero for fixed \(j\) as \(l\) increases.
The upper constraints and (9) squeeze the averages \(f_a/a\) to \(r(X)\).
Convexity then gives the same limit for the increments, and telescoping gives the full one-prime sum.

### Cosets and arbitrary fields

The comparison uses a single family from C704 with kernel \(U\) in the chosen quotient.
With the identity input and \(N\) output cosets, row restriction gives the factor \(N\) in the upper comparison.
The bordered calculation in C663 then gives the analytic bound, unchanged by division to the first nonzero digit using C587.
For the alternative zero test the enlarged ring from C604 is adjoint-closed, so averaging the ranks of C680 preserves factorization.

The lift of \(I_n-YX\) uses only \(D(G)\), since the lifted product is invertible modulo \(p\) and the affiliated algebra is finite.
Since \(P\) is characteristic in the normal subgroup \(U\), it is normal in \(G\).
A nonzero idempotent must survive there by C591 v2 applied to its complement.
This argument works over every field of characteristic \(p\) because the cyclic augmentation ideal still has zero \(p\)-th power.
Both forms at three disappear in this quotient, as do the pairs at two in the stated cases.
Specialization can retain all specified inequations and linear dependencies on the finite lists.
Every scalar functional on the specialized field is obtained from multiplication matrix entries by evaluation on the unit.
At two a functional detecting a surviving projected coefficient must keep all four labels.
A distinguishing functional would then split this relation into two smaller ones both vanishing after projection, a contradiction.
For the last assertion linearity commutes with every selected difference and can only delete labels at each node.
Thus a nonzero coordinate from the selected piece would give a forbidden nonzero relation passing at its original depth.

### Free letter and determinant cost

The projections \(e,uqu^*\) are free by reduced words and separate weak continuity, with matching scalar distributions.
C691 gives the full-rank output Gram logarithm \(-E(t)\).
The initial decomposition of \(1-e+uv\) has diagonal blocks \(1-e\) and \(euv\) on their respective corners, so the latter has ordinary logarithm \(-E(t)/2\) for the inherited trace.
Its full rank and bounded multiplicativity with \(|x|\) on \(e\) give (11), including the repeated use of the same letter.
For \(t=1\) only the full corner remains.
For fixed \(m\), finite simultaneous substitutions give moment convergence with common norm bound.
Upper semicontinuity passes the sign to the free limit before \(m\) grows.
The resulting inequality \(t\log\|x\|_2^2\ge -(1-t)\log(1-t)\) has a strictly positive right side for \(0<t<1\).
At \(\|x\|_2=t=1\) equality forces unitarity.
Averaging centered lifts proves the odd threshold, and the weighted sign average at two is nonzero even for an involutive relative label.
This excludes the four-term endpoint.

For the uniform bound the last mark is required to remain freely adjoined, an intersection of finite word implications.
There are at most eleven tested labels, and the same large-prime and compactness arguments apply.
When all finitely generated subgroups admit substitutions, each integral free-product matrix involves only one such subgroup, giving \(D(G*\mathbb Z)\) by the same upper semicontinuity.
For (12) the two orientations in each dilation need at most \(4(m-1)\) shared columns per copy.
The cost per column on the stack is \((\log 2)/2\), and the shears cost a bounded amount at fixed \(m,h\) since the shifted nullity is constant.
Division by \(2n\) gives the asserted loss, larger than the entropy loss per occurrence in (11).
Scaling the product by \(p^{-m}\) subtracts \(mt\log p\) because its rank stays \(t\).
This bound cannot supply the sign used in the substitution argument.
The zero lift satisfies (12) directly, and for \(m=1\) the integral assertion is the original determinant sign.

### Reuse and attribution

I checked the relationships and bindings of the earlier independent findings and used them only for the unchanged inputs indicated in the table.
In particular the C591 input is v2, and the Sylvester axioms are read directly from C662, independently of its augmentation remark.
For the rank and ring arguments I used C663 in [R614](Yin_R_A0614_v1.md#finding), C673 in [R624](Yin_R_A0624_v1.md#finding), C598 in [R546](Yin_R_A0546_v1.md#finding), C604 in [R553](Yin_R_A0553_v1.md#finding) and C597 in [R545](Yin_R_A0545_v1.md#finding).
For the group and finite-test arguments I used C602 in [R551](Yin_R_A0551_v1.md#finding), C646 in [R597](Yin_R_A0597_v1.md#finding), C680 in [R631](Yin_R_A0631_v1.md#finding), C683 in [R634](Yin_R_A0634_v1.md#finding), C603 in [R552](Yin_R_A0552_v1.md#finding) and C466 in [R410](Yin_R_A0410_v1.md#finding).
For the coset and field arguments I used C587 in [R533](Yin_R_A0533_v1.md#finding), C704 in [R655](Yin_R_A0655_v1.md#finding) and C591 v2 in [R539 v2](Yin_R_A0539_v2.md#finding).
For the analytic arguments I used C691 in [R642](Yin_R_A0642_v1.md#finding), C641 in [R592](Yin_R_A0592_v1.md#finding), C731 in [R682](Yin_R_A0682_v1.md#finding), C736 in [R687](Yin_R_A0687_v1.md#finding) and C726 in [R677](Yin_R_A0677_v1.md#finding).
For those nineteen inputs, restoring the initial decision selector and omitting later decisions reproduced the candidate hashes in the respective findings without editing their mathematical text.
The qualification in [R613](Yin_R_A0613_v1.md#finding) concerns only the coefficient rings in the augmentation remark.
I used only the word argument of C377 v5 in [R304 v5](Yin_R_A0304_v5.md#general-prime-finding) and the density comparison of C56 in [R92](Yin_R_A0092_v1.md#whole-argument-finding).
I checked the specialization attribution through [the finite residue field theorem](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) selected in C587.
The scalar logarithm estimates use \(\log t\le\log b+(t-b)/b\) for \(b>0\), strict unless \(t=b\), integrated at the positive-support mean as in the [spectral comparison](../literature/Den09/Yin_U002.md#orthogonalization-and-determinant-ratios) with the appropriate normalization.

I inspected the indicated local editions of Hungerford at PDF pp. 102, 119–120 and 221–222, the Stacks Project chapter at p. 40, Morris at PDF p. 92, Paffenholz at PDF pp. 9–10, Kesten at printed pp. 347–349 and Hull and Osin at arXiv v1 pp. 26–27.
The statements and the proof steps used match the cited passages.
In particular the determinant argument uses only item 00DW, Kesten's walk uses probability \(1/4\) for each direction before scaling, and the commutator in Proposition 5.3 gives simultaneous substitution before passing to the ultrapower.
I accept those inputs at the stated scope and use the recorded compactness and bounded determinant inspections below.
I found no unresolved mathematical dependency or source attribution issue for these uses.
I did not re-audit the complete external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0752_v1.md#decision-initial) | Fixed proposal and the uses of the selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0752_v1.md#statement) | All four parts, their hypotheses, quantifiers, conclusions and exclusions. |
| [Finding](#finding) | [Rank and ring](../../claims/Yin_C_A0752_v1.md#the-ring-and-the-rank) | Rank ideal, (2)–(4), lower product comparison, Laurent argument and kernel. |
| [Finding](#finding) | [Abelian supports](../../claims/Yin_C_A0752_v1.md#a-finite-abelian-support) | Cyclic images, valuations, separation and both forms (1). |
| [Finding](#finding) | [Short relations](../../claims/Yin_C_A0752_v1.md#reduction-to-a-finite-group-in-the-short-cases) | Three labels, (5), the prime-five equality and the cases for repeated differences. |
| [Finding](#finding) | [Conjugation at three](../../claims/Yin_C_A0752_v1.md#conjugate-supports-at-three) | Projection commutation and every subgroup intersection at three. |
| [Finding](#finding) | [Characteristic two](../../claims/Yin_C_A0752_v1.md#four-terms-in-characteristic-two) | Central sums, (6), spanning and the finite-order criterion. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_A0752_v1.md#a-two-dimensional-representation) | Localizations, faithful central coefficients, residue fields and all relations of (7). |
| [Finding](#finding) | [Finite case](../../claims/Yin_C_A0752_v1.md#tensoring-a-representation-in-the-finite-case) | Frobenius twist on the group and the trace contradiction. |
| [Finding](#finding) | [Infinite case](../../claims/Yin_C_A0752_v1.md#free-powers-and-the-determinant) | Degree norm, both domains, words, recurrence and strict tree estimate. |
| [Finding](#finding) | [Finite quotient](../../claims/Yin_C_A0752_v1.md#the-finite-cyclic-quotient) | Nilpotent ideal, successive kernels and cancellation in the odd quotient. |
| [Finding](#finding) | [Infinite quotient](../../claims/Yin_C_A0752_v1.md#the-remaining-infinite-case) | Orders of the three labels, the square of the ideal and local finiteness. |
| [Finding](#finding) | [Wreath product](../../claims/Yin_C_A0752_v1.md#a-wreath-product-in-the-infinite-case) | Laurent independence, two shift orbits, image and kernel. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_A0752_v1.md#a-uniform-rank-gap-at-a-single-group) | Both prime ranges, exclusions, (8)–(9) and finite obstructions. |
| [Finding](#finding) | [Conjugation differences](../../claims/Yin_C_A0752_v1.md#conjugation-differences) | Invariance, two exceptional labels, induction and the separate two-coset bound. |
| [Finding](#finding) | [Effectivity with torsion](../../claims/Yin_C_A0752_v1.md#computing-the-bound-with-torsion-away-from-the-prime) | Translation tree, rank upper tests, increments and termination. |
| [Finding](#finding) | [Cosets and inverses](../../claims/Yin_C_A0752_v1.md#cosets-and-one-sided-inverses) | Choice of family, restriction, first digit, all field quantifiers and defect projection. |
| [Finding](#finding) | [Free variable](../../claims/Yin_C_A0752_v1.md#what-one-free-letter-gives) | Relative substitutions, (10)–(11), scalar corner and endpoints. |
| [Finding](#finding) | [Free extension](../../claims/Yin_C_A0752_v1.md#a-uniform-consequence-under-a-free-extension) | Free mark, thresholds, prime bound and transfer of the sign. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_A0752_v1.md#cost-without-the-substitutions) | Stacking cost, bounded elimination, limit and scaling in (12). |
| [Finding](#finding) | [C662](../../claims/Yin_C_A0662_v1.md#statement) | Definition for arbitrary rectangular blocks, including the triangular inequality. |
| [Finding](#finding) | [C663](../../claims/Yin_C_A0663_v1.md#statement) | Existence and the necessary single-prime inequalities, including cyclic differences. |
| [Finding](#finding) | [C663 evaluations](../../claims/Yin_C_A0663_v1.md#completed-rational-evaluations) | Elimination with the same ranks and the analytic pivot. |
| [Finding](#finding) | [C663 coefficient test](../../claims/Yin_C_A0663_v1.md#a-formulation-using-integer-group-ring-operations) | Supremum (15) and rational lower bounds for the prime logarithm. |
| [Finding](#finding) | [C663 convexity](../../claims/Yin_C_A0663_v1.md#changing-the-precision-without-a-new-choice-of-ranks) | Reversed convex sequence and increasing increments. |
| [Finding](#finding) | [C673](../../claims/Yin_C_A0673_v1.md#elementary-matrix-comparisons) | Subadditivity, product lower bound and comparison at unequal heights. |
| [Finding](#finding) | [C602](../../claims/Yin_C_A0602_v1.md#subgroups-used-in-the-proof) | Finite-index generation and finite products of normal locally finite subgroups. |
| [Finding](#finding) | [C604](../../claims/Yin_C_A0604_v1.md#finite-subgroups-and-idempotents) | Lattice index, integral trace and the exponent of (4). |
| [Finding](#finding) | [C598](../../claims/Yin_C_A0598_v1.md#bordered-matrices-and-two-term-residues) | Application of the norm and spectral test to (3). |
| [Finding](#finding) | [C680](../../claims/Yin_C_A0680_v1.md#statement) | Any one-prime family in part 1 and the trivial torsion-free factor in part 2. |
| [Finding](#finding) | [C597](../../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Integral power basis and normalization of the valuation. |
| [Finding](#finding) | [Hun74 decomposition](../../literature/pdf/Hun74.pdf#page=102) | II.2.1–2 on finitely generated abelian groups. |
| [Finding](#finding) | [Hun74 finite groups](../../literature/pdf/Hun74.pdf#page=119) | II.5.1–4 including the rotation proof and nontrivial center. |
| [Finding](#finding) | [Hun74 extension](../literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9 for extension into the divisible group of prime power roots. |
| [Finding](#finding) | [The26b](../../literature/pdf/The26b--algebra-20261002.pdf#page=40) | Chapter ed88ff78, Lemma 20.1(1), statement and determinant proof. |
| [Finding](#finding) | [Kes59](../../literature/pdf/Kes59.pdf#page=14) | Theorem 3 and the diagonal measure on p. 349 for two free generators. |
| [Finding](#finding) | [C603](../../claims/Yin_C_A0603_v1.md#large-primes) | Box count, norm and regular rank of the integral lift. |
| [Finding](#finding) | [C466 upper tests](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Formula (2) on the positive Gram spectrum including the zero convention. |
| [Finding](#finding) | [C466 compactness](../../claims/Yin_C_A0466_v1.md#effective-compactness-and-radicals) | Normal subgroup constraints on finitely many bits at a time. |
| [Finding](#finding) | [Keh25](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Proposition 1.21 and Theorem 1.22 for the bit and rank spaces. |
| [Finding](#finding) | [Paf10](../../literature/pdf/Paf10.pdf#page=9) | Theorem 1.6 and Remark 1.7 for finite rational projections. |
| [Finding](#finding) | [C683](../../claims/Yin_C_A0683_v1.md#statement) | Part 2 with trivial locally finite kernel and torsion away from the prime. |
| [Finding](#finding) | [C646](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Closure under extensions, quotients and increasing unions. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Normalization, comparison and multiplication by the prime in (6). |
| [Finding](#finding) | [C704](../../claims/Yin_C_A0704_v1.md#hypotheses-giving-the-comparisons) | Comparison (1) under hypothesis 3 for the chosen quotient. |
| [Finding](#finding) | [C704 quotient](../../claims/Yin_C_A0704_v1.md#a-sofic-quotient) | Soficity of the universal quotient. |
| [Finding](#finding) | [C604 restriction](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Formula (1) at height one on both allowed subgroups. |
| [Finding](#finding) | [C680 restriction](../../claims/Yin_C_A0680_v1.md#ranks-on-the-larger-ring) | Rank factorization for the alternative proof. |
| [Finding](#finding) | [C591 v2 lift](../../claims/Yin_C_A0591_v2.md#idempotents-and-one-sided-inverses) | The lift using the inverse of the integral product. |
| [Finding](#finding) | [C591 v2 injectivity](../../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) | Injectivity on columns and its use for the complementary idempotent. |
| [Finding](#finding) | [C587 specialization](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Finite extensions, inequations, linear relations and multiplication matrices. |
| [Finding](#finding) | [HO16](../literature/HO16/Yin_U001.md#mixed-identities-and-simultaneous-substitution) | Definition 5.2 and the finite consequence of Proposition 5.3. |
| [Finding](#finding) | [C691](../../claims/Yin_C_A0691_v1.md#projections) | Scalar specialization of (1) and (3) for two free projections. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Ordinary bounded determinant on the two initial summands. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded products in a finite tracial corner. |
| [Finding](#finding) | [C641](../../claims/Yin_C_A0641_v1.md#singular-limits) | Part (a) for singular measures with a common bounded interval. |
| [Finding](#finding) | [C731](../../claims/Yin_C_A0731_v1.md#statement) | Formula (3) with the two factors and at most the indicated shared columns. |
| [Finding](#finding) | [C736 elimination](../../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables) | The shifted selfadjoint matrix, (6), shears and their norm bounds. |
| [Finding](#finding) | [C736 cyclic factor](../../claims/Yin_C_A0736_v1.md#returning-to-the-graph) | The infinite cyclic factor satisfies the required sign. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Formula (4) with unnormalized nullity for each shear. |
| [Finding](#finding) | [Mor15](../../literature/pdf/Mor15.pdf#page=92) | Exercise 4.9#4 for the two-domain criterion. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#every-finite-rank-free-group-embeds-in-this-congruence-group) | Alternating words with unlike end generators. |
| [Finding](#finding) | [C56](../../claims/Yin_C_A0056_v1.md#the-exponent-for-positive-matrices-and-the-spatial-condition) | Normalization of adjacency on the degree-four tree. |
| [Finding](#finding) | [Source checks](../../claims/Yin_C_A0752_v1.md#source-checks-and-limits) | Identifications, mathematical applicability and recorded limits of source use. |

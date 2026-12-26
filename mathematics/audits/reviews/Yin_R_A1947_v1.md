---
author: Yin
---

# Independent review of rank residues and rational kernels in a free cyclic extension

## Finding

At 2026-12-26T17:26 UTC I found the full statement and argument of [C1980 v1, initial decision](../../claims/Yin_C_A1980_v1.md#decision-initial) correct, including (1)–(11) and the assertions on arbitrary matrix sizes.
I worked as an isolated review agent for Yin and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical passages of its direct inputs, without development discussions or earlier verdicts on C1980.
I then checked the eleven selected dependency decisions and the coverage of their adopted findings.
All eleven decisions establish the inputs used here.
The selected reviews for C131 v1 and v2 are self-reviews and the other nine are independent.
This finding covers the applications of those results and the whole new argument, without a fresh audit of every antecedent proof.

### Substitution and maximal rank

In the auxiliary free product, a reduced word in \(t\) and the copies \(y^jJy^{-j}\) with a nontrivial \(J\)-syllable retains that syllable.
Between successive such syllables the element \(t^d y^{k-j}\) can disappear only at equal indices and zero intervening exponent, when reduction would already have combined the syllables.
In the free product of the copies, the word from each new pair has powers of reduced length twice the absolute exponent, even if \(a^2=1\).
Disjoint pairs give the required free generators relative to \(G\).
On each right coset the restricted left regular action is a copy of the subgroup action, with the original trace on the identity coset.

Each product split contributes one pivot, and for \(q\) rows of \(M_1+M_2\) the stack contributes \(q\) further pivots.
Its nullity is the nullity of the sum of the two positive Grams.
The C1330 maximum for that nullity gives (9) on subtracting from the full stack width.
For each fixed scalar projection the second summand uses the generic Laurent matrix rank, since a nonzero minor has Haar null zero set.
No common conull set for uncountably many projections is required.
If two exponents in the common box have equal specialized exponent, then \(N(k-k')=j'-j\), forcing equality of both coordinates for \(N>2d\).
Thus all minor tests agree for every projection and every coefficient choice, including cancellations, before taking the minimum.
At a prescribed \(N\) the difference of \(z_1\) and its proposed image is nonzero in the original group ring and maps to zero.

The graph equations \(y=X^*w,\ X^*(Xy-v)=0\) specify exactly \(y=X^\dagger v\) on affiliated columns.
Auxiliary lifts need no uniqueness since the rank of the output is the difference of the solution dimensions with and without zero output, taking the unrestricted dimension first.
The templates have fixed labels and finite size even at vanishing coefficients.
Testing square arguments successively for full rank consequently preserves definedness as well.

For (2), a nonzero scalar input subspace has some nonzero coordinate functional.
Using this coordinate separately in each free coefficient supplies every column of \(A\) in the bottom block, independently of the constant top block.
The cost of restricting \(C\) to \(L\) is at most \(l-\dim L\), with equality of the trial bound at the whole space.
Including the zero trial gives stack rank \(\min(l,\operatorname{rk} C+\operatorname{rk} A)\).
Projection to the top block has kernel in the image equal to \(0\oplus AV\ker C\), proving the subtraction in (2).
If either input width is zero both sides of (2) vanish, and taking a common threshold for finitely many stacks keeps the same words.

### Rationality and the finite-rank witnesses

The free Haar evaluation of C977 with \(B=\mathbb CJ\) induces the group trace on \(G\).
Its individual rank formula supplies one coefficient matrix modulo integers, so the passage to \(G\) preserves the monoid even before taking differences.
Each finite rational expression uses a finitely generated subgroup, where the affiliated unit tests agree by restriction.
Eliminating the invertible block \(L\) from the border leaves \(\alpha L^{-1}\beta\) with the positive sign.
For affiliated injective columns each initial Gram has trivial kernel by the support identity, so each successive scalar Schur pivot is a unit.
This justifies division-closure inversion of the Gram matrices even for the unbounded inputs.

The kernel projection has rank congruent to \(-r\), giving necessity in (3).
In the converse the integral nullity \(c\) of \(T\) agrees with both the rank of \(V\pi_{\ker T}\) and its output width.
Faithfulness gives both full supports relative to these two modules, hence the unique subtraction in (10).
On the image of \(T\) the adjusted preimage solves the Gram equation and on the complementary kernel of \(T^*\) the right-hand input vanishes.
This also works for \(c=0\).
The resulting range projection of \(A\) gives the kernel projection of \(A^*\) by complementation.
Applying the displayed inverse formula of C1980 to \(A^*\) and taking adjoints gives \(A^\dagger\), which recovers both projections.
This verifies the cycle of implications, (4), and the finite-order argument with no uniform bound on denominators.

With \(\Theta(x\otimes y)\xi=x\tau(y\xi)\), the commutator corresponds to \(xX_j\otimes y-x\otimes X_jy\).
Outer division of the prescribed right side gives \(1\otimes u-u\otimes1\), accounting for the minus sign in the choice of tensors for (11).
The first factors can be chosen in the respective operator ranges before division.
Applying \(U_G\to U_G/E\) to the first factor leaves only \((u+E)\otimes1=0\), hence \(u\in E\).
Left division by \(s\) preserves all relations, and changes of either basis act by invertible scalar transformations preserving the distinguished column in the corresponding coordinates.
Since \(vK_0=e_1^*\), the identity \(vK_0K_0^\dagger K_0=vK_0\) makes \(w\) satisfy every relation and \(w_1=1\).
After \(f\otimes\mathrm{id}\) and multiplication the right side is zero term by term and the left side is \(f(u)-u\).
This proves sufficiency per solution.
Necessity uses existence of a full-row-rank solution from C131 v4, with both fractions for the same \(u\).

For the universal equivalence, \(J\) and \(J*\mathbb Z\) are both finitely generated and torsion-free under the additional hypotheses.
Universal deletion gives both closure equalities, hence (5) by (4) and regular descent.
Conversely (5) gives \(D_J=D_G\cap U_J=R_G\cap U_J=R_J\), and the trivial group has scalar closures.
The claim leaves the two universal requirements in (5) unresolved.

### Dimensions and projective modules

For (7), adding identity blocks raises a rank by integers and removing the rational subprojection of rank \(d\) lowers it by exactly \(d\), since the projection lies in the range.
For (6), the residue permits a nullity \(h+d\) after adding zero columns.
The \(d\) new rows remove exactly \(d\) dimensions by (2), and a second use of (2) makes \(AV\) injective on the remainder.
Since \(LF=I\), the kernel of \(I-FL\) is exactly the image of \(F\).
Testing the column \((0,y)^{\mathsf T}\) therefore realizes precisely \(AV\ker C_1\), including at \(h=0\).
At \(h=r\) equality of projections follows from inclusion and equal trace.
If the negative residue is missing, the positive multiples of the irrational residue give arbitrarily small nonzero steps on the circle.
Successive multiples of any such step form a net of mesh at most the step size, whichever direction the step takes.
Thus admissible dimensions approach \(r\) from below.

For a general regular projection of positive trace \(a_1\), the common kernel of \(T,B\) has dimension \(b_1\).
In the nonsubgroup case (7) permits a rank strictly between \(b_1\) and \(b_1+\epsilon\).
The corresponding \(XV\) kills no nonzero vector of the common kernel, while its constraint on \(\ker T\) loses at most that chosen rank.
This leaves a space of dimension greater than \(a_1-\epsilon\) on which \(B\) is injective, so the same left inverse test applies.
Trace zero is immediate and the subgroup case gives the full kernel directly.
The graph of \(Y\) has dimension its input width by the first coordinate isomorphism.
C1970 (2) now gives differences of rank at most \(\operatorname{rk} C\) tending to zero, proving the rank closure assertion without requiring attainment.

For an idempotent, the complementary image gives the opposite residue and the two absorption identities identify its rational column module with that of its range projection.
Conversely (7) and (3) realize every listed projective rank.
Mutually inverse maps on projected modules extend by the source projections to matrices, preserving the identities over affiliated columns.
For equal ranks, \(qVp\) has both prescribed supports by faithfulness, and (3) applies to it since the complementary projection supplies the negative residue.
Its rational relative inverse implements the inverse module map.
The preimage of \(\mathcal S\cap(-\mathcal S)\) is a subgroup of \(\mathbb R\) whose nonnegative cone is exactly (8).
The group of differences of that cone is the entire subgroup, with its usual order and the class of the free rank-one module as unit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1980 v1 statement](../../claims/Yin_C_A1980_v1.md#statement) | All quantifiers, (1)–(8), the finite-rank tests, rank closures and ordered group. |
| [Finding](#finding) | [C1980 v1 argument](../../claims/Yin_C_A1980_v1.md#argument) | Entire proof including the uniform minimum, affiliated identities (9)–(11), witness reconstruction, dimensions and projective modules. |
| [Finding](#finding) | [C1330 v1](../../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Two-factor linearization and the scalar projection maximum for Gram nullity on both sides of specialization. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite homogeneous graph templates, output ranks and representation of a regular projection as a projected kernel. |
| [Finding](#finding) | [C976 v1](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Left coefficient pencil formula at independent free Haar letters for the stacked matrix in (2). |
| [Finding](#finding) | [C977 v1](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Individual rank modulo integers for the group algebra coproduct with one cyclic factor. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar pencil realizations on finitely generated subgroups and successive Gram pivots. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated column images, kernels, support isomorphisms and subgroup inclusion. |
| [Finding](#finding) | [C124 v2](../../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Gram recovery on complementary modules, with the needed bijection supplied here by (2). |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor convention and unrestricted equation for regular membership in the deletion equivalence. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#decision-prescribed-space) | Distinguished column, relations of the witness space and existence of a full-row-rank solution. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Exact intersection of the regular closure with the affiliated algebra of the free factor in (5). |
| [Finding](#finding) | [C1970 v1](../../claims/Yin_C_A1970_v1.md#decision-reviewed-rectangular-loss) | Graph formula (2) converting near-full rational kernels to rank approximation of regular matrices. |

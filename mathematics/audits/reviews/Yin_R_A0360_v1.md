---
author: Yin
---

# Independent review of exact windows and center-valued ranks

## Exact windows

At 2026-12-13T01:36 UTC I completed the independent mathematical inspection for Yin of the [working-tree candidate dated 2026-12-13T01:30](../../claims/Yin_C_A0418_v1.md#decision-exact-windows).
I was assigned the fixed candidate, review scope and human research objective in a separate context outside proof development.
I received no proof-development discussion or author defense and read no drafts.
I reconstructed the [statement](../../claims/Yin_C_A0418_v1.md#statement), [whole argument](../../claims/Yin_C_A0418_v1.md#argument) and necessary mathematical inputs and reported my first findings before consulting prior project reviews.
I then compared the unchanged inputs with the independent findings cited below at their recorded scopes.

The argument proves both transfer implications, (1)–(8) and the stated local and Task consequences with their respective hypotheses.
I found no unresolved mathematical dependency.
In (3) there exists a pair \(x,F\), and every pair satisfying the inequality works.
An amenable action can have orbits that admit no such set for a given test, so the existence assertion concerns the choice of point and set together.

### A window and its central cuts

I checked [the finite systems argument](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
Inclusion repeats the smaller regular representation on right cosets, preserving supports, relative inverses and the trace at the identity.
In particular \(B_K\le B_J\).
For \(y=x^{[-1]}v\) the two finite equations require \(y\) on the initial support and \(xy\) equal to the component of \(v\) on the final support.
Composition and adjoints therefore give an exact coordinate image description for each matrix projection over the regular closure.
If \(P\) is the system kernel projection and \(L\) selects the outputs, then \(\operatorname{lp}(LP)\) projects onto this image in affiliated columns and onto the closure of the Hilbert space image.
The initial projection of \(LP\) is \(P\) minus the projection onto the kernel in the auxiliary coordinates alone, with zero subtracted if there are none.
Polar decomposition after any central cut gives the dimension difference used throughout.

I checked the compression and lifting in [C411](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) and [C412](../../claims/Yin_C_A0412_v1.md#transferring-a-comparison-to-an-amenable-extension) with [R353](Yin_R_A0353_v1.md#amenable-actions) and [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks).
The identity \(s g_c=g_{sc}(g_{sc}^{-1}s g_c)\) accounts for every output on \(SF\), including cancellations.
Extending by zero lifts the whole window kernel into \(\ker A\).
Translating the lifted columns applied to \(\delta_1\) on the right by \(K\) generates the lifted kernel after closure, and allowing \(J\) gives exactly the range projection \(q\) of \(V\).
The entries of \(p_F\) are bounded and in \(R_K\), so \(q\) is over \(R_J\).

For each projection \(e\in Z\), \(e g_c\xi=g_c e\xi\) with \(e\xi\) still in \(\ell^2(K)\).
Thus each cut acts diagonally on the coset coordinates, even without normality of \(K\).
The compressed diagonal trace of \(er\) at each representative equals the trace at the identity by right translation.
The lifted range projection of \(A_F\) is below \(\operatorname{lp}(A)\), and the lifted kernel projection is below \(q\).
Compression and the trace identity give
\[
 n|F|\tau(e)-\operatorname{tr}_K(ep_F)
 \le |SF|\big(n\tau(e)-\operatorname{tr}_J(ep)\big),
 \qquad
 \operatorname{tr}_K(ep_F)\le |F|\operatorname{tr}_J(eq).
\]
Testing every \(e\) proves (9) in the order of \(Z\), since \(F\subseteq SF\).
The difference \(p-q\) is itself a projection over \(R_J\).
The norm of its expectation is bounded by \(n|SF\setminus F|/|F|\), so a strict inequality against the norm gap forces \(p=q\).
This also covers \(A=0\) and \(p=0\).

### Recovering the original stabilizer

For the full center I checked the matrix gap in [C409](../../claims/Yin_C_A0409_v1.md#the-gap-on-a-central-cut) with [R351](Yin_R_A0351_v1.md#nilpotence-index), taking the normal subgroup equal to the whole group.
When \(B_G<\infty\) and \(J=K\times\mathbb Z\), the central algebra used in (9) is \(Z_K=Z_K^J\).
The [free quotient conclusion](../../claims/Yin_C_A0409_v1.md#free-quotients-and-amenable-kernels) applies with the same expectation on both groups and \(b_J(K)=B_J\le B_G\).
By the dimension difference every matrix projection value belongs to \(\Lambda_{Z_K}(J)=\Lambda_{Z_K}(K)\).
A nonzero projection has positive value somewhere on the character space by faithfulness, hence norm at least \(1/B_G\) by the character grids.
The boundary of an interval under the fixed finite set of shifts stays bounded as its length grows.

For \(K\le L\le J\), lift the solutions from the inner window for \(A_F\) by \(I_F\).
This map intertwines right \(L\)-translations, so the closed \(L\)-span gives the entire outer window kernel.
The closed \(J\)-span then gives the full kernel.
The original lifts lie in the stated cosets \(g_ct_dK\), proving transitivity with the required containment.
Enlarging the subgroup enlarges the permitted support, and a directed union uses only one stage for the entries of each matrix and its right coset copies for the kernel.

For \(L\) generated by finitely many full finite classes, the conjugation action on the generators has finite image.
Hence \(Z(L)\) and \(K_0=C_K(L)\) have the stated finite indices, and finite coset rewriting gives finite generation of \(Z(L)\).
Lifts of a basis of a free finite-index subgroup of \(Z(L)/(Z(L)\cap K_0)\) commute and have no nontrivial product in \(K_0\).
Thus (10) is an internal direct product.
The finite coset coverings in the proof work because \(K_0\) commutes with \(L\), and the remaining abelian quotient is finite after adjoining these lifts.
The cyclic steps and final finite-index step work also for an empty basis.
Enlargement from \(K_0\) to \(K\) and directed union give exact windows in \(K\Delta/K\) without any stabilizer assumption.

The pushforward of a Følner indicator to the set of \(\Delta\)-orbits preserves its mass and contracts each translation error.
For nonnegative integers the absolute difference is the sum of the differences of level indicators in absolute value.
Taking a nonempty level and then an orbit component with at most the initial ratio gives (3), since the stabilizer of \(\Delta x\) is \(K\Delta\).
A square-summable class function vanishes on infinite classes, so \(Z_G\subseteq M_\Delta\).
The full-center estimate thus applies to every admissible outer window, and the preceding transitivity retains its support.

With only the local bound, the restricted action of \(J=\langle S\rangle\) is amenable and its actual stabilizer is \(J\cap G_x\).
Two representatives in \(J\) determine the same \(G_x\)-coset exactly when they determine the same \(J\cap G_x\)-coset.
Extending the solutions by zero and using the orthogonal sum over right \(J\)-cosets gives an exact window in \(G/G_x\).
This step needs no bound on \(B_{G_x}\) or comparison of \(\Delta(J)\) with \(\Delta(G)\).

### The two separate implications

If \(D_K=R_K\), the lifted \(V\) is over \(D_J\).
For an exact window, the ranges of the support projections of \(A^*A\) and \(VV^*\) are \((\ker A)^\perp\) and \(\ker A\).
Thus \(A^*A+VV^*\) is an affiliated unit, giving the projection formula.
Positive unit inversion uses only scalar pivots in \(D_J\), since a kernel on the first coordinate would give a kernel of the positive square root and triangular congruence leaves a positive unit in the complementary corner.
Applying this to every group-ring matrix, allowing its own stabilizer with equal closures, gives all such kernel projections over \(D_J\).
For \(x\in D_J\) the group-ring border of [C411](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) has unique auxiliary input \(-Q_0^{-1}C_0v\), leaving \(xv=0\).
Selecting the input rows of its kernel projection therefore gives left support \(\pi_{\ker x}\).
The same positive inverse argument puts this support in \(D_J\), and \((x^*x+\pi_{\ker x})^{-1}x^*\) gives the relative inverse.
This proves closure equality without a trace denominator.

For the other implication, \(g_cKt\cap H\ne\varnothing\) exactly when \(t\in Kg_c^{-1}H\).
Right \(K\)-invariance of the window space absorbs the first factor in \(kth\), and right \(H\)-translation commutes with restriction.
There are at most \(|F|\) double cosets to treat.
Translation by \(t\) converts each coefficient to its conjugate by \(t^{-1}\) and each left coset to \(g_ctK'\), where \(K'=G_{t^{-1}x}\).
Replacing a representative there by \(h_c\in H\) changes coordinates by a \(K'\)-unitary and the intersection is \(h_c(H\cap K')\).

Selecting the meeting cosets first gives the joint image projection \(r_0\) over \(R_{K'}\).
Taking closure at this point preserves the final image closure because restriction is bounded.
For extension by zero \(I\) from \(H\cap K'\) the product of \(I^*r_0\) with its adjoint is \(I^*r_0I=\mathbb E_{H\cap K'}(r_0)\).
The hypothesis applies to this entire matrix.
Lifting its support columns gives the right \(H\)-span after closure, with empty selections contributing zero.
The finite join belongs to the matrix ring over \(R_H\) and equals \(s(\mathbb E_H(p))\) by density of the translates and the same compression identity.
For the coordinate image of a general system projection \(P\), restriction commutes with selection \(L\), giving \(\operatorname{lp}(L s(\mathbb E_H(P)))\).
Thus (1) follows independently of closure equality.

In [the graph and tensor step](../../claims/Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces), (1) fixes the graph projection of an element \(x\in R_J\cap U_H\) over \(R_H\).
Its first column is \((a,xa)^{\mathsf T}\), where \(a=(1+x^*x)^{-1}\) is an affiliated unit, giving \(x\) by right division.
For a row over \(R_J\) killing a column \(y\) over \(U_H\), its kernel contains \(\operatorname{lp}(y)\) by relative inversion.
A subgroup projection lies below this kernel exactly when compression of the complementary projection by it vanishes, equivalently when the corresponding compression of the expectation vanishes by faithfulness.
Thus the indicated largest projection \(r\) lies over \(R_H\) and fixes \(y\).
Balancing its entries across the tensor product gives zero because the row kills \(r\), proving (2).

### Fractions and nonamenability

For amenable \(G\) with \(B_G<\infty\) the regular action has trivial stabilizers, so the exact columns are over \(\mathbb CG\).
Conversely (4) for all group-ring matrices gives the same Gram and border argument for arbitrary \(G\).
In [the row calculation](../../claims/Yin_C_A0161_v1.md#a-row-with-one-invertible-entry), the affiliated kernel of \([s,-a]\) consists of \((s^{-1}av,v)^{\mathsf T}\) for all \(v\in U_G\).
By (4) this is the affiliated image of \(W\), so its last row \(C\) has full support and \(CC^*\) is an affiliated unit.
The equation \(aCC^*=sBC^*\) gives right Ore.
When \(a\) also belongs to \(S_0\), both multipliers are units in \(U_G\).
Iteration gives common right multiples for finite lists.
The resulting right fractions are closed under sums, products and inversion of affiliated units since \(s^{-1}a=bc^{-1}\) and a unit fraction has unit numerator.
They therefore give \(D_G=R_G\), and adjoints give left fractions.

A scalar outside \(S_0\) has nonzero kernel by finiteness, so (4) produces a nonzero right annihilator.
The elements in \(S_0\) are regular on both sides by their ambient inverses.
Conversely a common right denominator for the entries of the kernel projection of any matrix over \(R_G\) gives the square \(W\) in (4), since right multiplication of the projection matrix by \(cI_n\) preserves the affiliated image.
This proves the equivalence with the denominator condition, including the zero kernel, without asserting generation over the group ring.

I checked the [Bar19 Section 2 reconstruction](../literature/Bar19/Yin_U001.md#nonamenable-linear-injection) for arXiv:1605.09133v2, pp. 3–5, including the [convolution correction](../literature/Bar19/Yin_U001.md#ore-definition-and-printed-slips).
Failure of the finite-set criterion gives a uniform expansion factor greater than one after including the identity, since each symmetric difference is twice the outgoing part.
Taking powers makes expansion larger than \(1+\log m\) for the resulting set of size \(m\).
In a uniform permutation the induced permutation on a subset \(T\) obtained by deleting the other letters is uniform by successive insertion.
A cycle through \(s\in T\) misses the other letters of \(T\) precisely when \(s\) is fixed in that induced permutation.
Thus the exclusive count is \(m!/|T|\), and summing the cycle counts by length gives \(m!\sum_{j=1}^m1/j\).
The strict harmonic bound for \(m\ge2\) allows enough copies for the extra unused row.

Each required stack of restricted maps has distinct row variables, so the finite determinant conditions can hold simultaneously over \(\mathbb C\).
For a nonzero finitely supported input, summing reciprocal multiplicities over \(s,f\) counts \(|SF|\), giving a point \(f\) with enough exclusive rows.
At \(sf\) the convention \(s^{-1}g\) isolates the value at \(f\) in those rows.
Deleting the zero row thus leaves an injection on group-ring columns from size \(n\) to \(n-1\).
Its Hilbert kernel has dimension at least one, contradicting (4).
This uses neither a domain assumption nor the localization argument of Appendix A.
For the free group of rank two the trivial normal subgroup has \(b=1\) and equal closures, so C409 gives \(B_G=1\) and equal closures.
The forest on \(F\) has at most \(|F|-1\) internal edges, giving at least \(2|F|\) outgoing edges and excluding Følner sets.

### Traces on the finite conjugacy subgroup

I checked [the finite conjugacy calculation](../../claims/Yin_C_A0406_v2.md#finite-conjugacy-classes-and-the-amenable-case) with [R348 v2](Yin_R_A0348_v2.md#finite-reconstruction) and the [local determinant argument](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) with R354.
For center index \(k\) in a finitely generated subgroup of \(\Delta\), the determinant kills the derived subgroup and sends a central \(z\) to \(z^k\).
An element of the derived subgroup has central \(k\)-th power, hence trivial \(k^2\)-th power.
With torsion generators the determinant image is finite, making the finitely generated center torsion and the subgroup finite.
This gives local finiteness of \(P\) and a finite normal subgroup containing any prescribed finite part of \(P\) by including all conjugates.
For the finitely generated normal \(L\) containing the support of \(Y\), \(L\cap P\) meets \(Z(L)\) in a finite torsion subgroup.
Since the center has finite index in \(L\), this proves finiteness of \(L\cap P\).
The quotient \(L/(L\cap P)\) is finitely generated abelian and torsion-free since a power of finite order forces finite order.

For \(h\in L\setminus P\), an integral coordinate separates its image from zero.
For each fixed central projection \(e\in M_L\), both \(e\theta_z(Y)\) and \((1-e)\theta_z(Y)\) are rectangular Laurent matrices with bounded coefficients in a finite tracial algebra.
By [C12 v2](../../claims/Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices) with [R38 v2](Yin_R_A0038_v2.md#whole-proof-finding), both ranks reach their respective maxima on a common conull set for this \(e\).
Their sum is constant everywhere by the trace-preserving twist.
A drop at any parameter would force the complementary rank above its maximum.
Thus for every \(e\) the trace paired with the twisted kernel projection is constant for all \(z\), with no intersection over uncountably many cuts.
Equivariance makes \(T_L(p)\) twist invariant, and a choice with \(z^{\lambda(h)}\ne1\) kills its coefficient at \(h\).
This gives support in \(L\cap P\), also when the quotient is trivial.

For \(J=\Delta,G\), conjugation on \(L\) has finite image.
The subgroup expectation of a central test from \(M_J\) is central in \(M_L\) and invariant under this image by normality.
Pairing therefore identifies \(T_J(p)\) with the finite conjugation average of \(T_L(p)\).
The support remains in \(P\), hence in \(\Delta^+(J)\) for both choices.
Applying the coordinate dimension difference to an arbitrary projection over \(R_\Delta\) proves (11) without a nilpotence bound or amenability.

### Central supports and simple blocks

Under (1) for \(\Delta\le G\), put \(r=s(\mathbb E_\Delta(p))\).
For \(e\in Z_G\) a projection, \(ep=0\) is equivalent by faithfulness to \(e\mathbb E_\Delta(p)=0\), hence to \(er=0\).
The central supports coincide, and the support of \(T_G(r)\) lies in \(C_G\) by (11) and finite-dimensional functional calculus.
A central element of \(R_G\) commutes with the group unitaries, as does its bounded transform, which is therefore in \(Z_G\subseteq M_\Delta\).
Equation (2) puts the element in \(R_\Delta\), and the reverse inclusion for conjugation invariants follows by the same central affiliation argument.
For a central projection its central support equals itself, giving both assertions in (5).

Infinite \(P\) gives finite subgroups of unbounded order, whose averaging projections rule out a finite scalar denominator.
For finite \(P\) and \(B_G\), each nonzero projection in \(R_G\) under an atom \(e_i\) of \(C_G\) has central support \(e_i\) by (5).
The matrix gap bounds its trace below by \(\tau(e_i)/B_G\).
Thus the lengths of orthogonal splittings of \(e_i\) are bounded.
A longest splitting has simple right ideals, since a proper nonzero subideal contains a nonzero principal ideal generated by a strictly smaller projection.
This proves semisimplicity by the finite sum of simple modules, before assuming any scalar denominator.
Central idempotents equal their range projections by commuting with them, so each \(e_i\) is exactly one block identity.

Mutually inverse maps of equivalent minimal summands preserve dimensions on every central cut by polar decomposition.
Their sum in block \(i\) gives \(e_i\), hence each contributes \(e_i/n_i\).
Division-ring diagonalization and the coordinate dimension difference give precisely the additive group generated by \(\tau(e_i)/n_i\).
It contains \(1\), so the least common multiple of the reduced denominators is \(d(G)\).
The regular representation of \(P\) gives integral \(|P|\tau(e_i)\), and its averaging projection supplies the opposite divisibility.
Strict image drops and a single shift give the maximal nilpotence index on each block, including size one.
Now the [block criterion](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) applies with finite \(d(G)\) and \(e_i\in\mathbb CG\subseteq D_G\), proving (6) without circularity.

### Approximation, arithmetic and local bounds

For amenable \(G\), (9) on \(G/\Delta\) bounds the positive error in the normalized window trace by \(n|SF\setminus F|/|F|\) in operator norm.
The approximants belong to \(C_G\) by (11), and differences give the norm assertion for every projection over \(R_G\).
Finite support in \(P\) implies finite spectrum.
Conversely a selfadjoint approximant closer than half the least separation of a finite spectrum rounds uniquely to the desired value at every character.
Interpolation on its own finite spectrum keeps the result in \(C_G\).
A singleton spectrum gives a scalar directly.
This proves (7) and recovers central projections without a bound.

For finite \(B_G\), the bounded interval of possible dimensions intersects only finitely many rationals with denominators at most \(B_G\).
The spectral projections lie in \(C_G\), hence have rational scalar traces from a finite regular representation.
Two distinct allowed rational values differ by at least \(B_G^{-2}\) by cross multiplication.
The one-sided error is strictly smaller, so the upward rounding is correct even at exact equality with the approximant.
For (8), multiplication by a projection in \(C_G\) preserves the rank group by cutting matrix projections over \(R_G\).
The difference \(f_\chi-f\) has finite spectrum, so its spectral projection at zero belongs to \(C_G\) and takes value one at \(\chi\), including for nonnormal characters.
Compactness gives a finite clopen cover.
Successively removing earlier pieces gives disjoint projections summing to the identity, and summing the corresponding cut \(f_\chi\) realizes \(f\).

For amenable \(G\) with only local bounds, finitely many expressions descend to a finitely generated \(J\), amenable by restricting a Følner test to a right coset component.
Units, relative inverses and scalar ranks are preserved, so fractions, (4) and equality of closures pass to \(G\).
On \(M_J\), subgroup expectation onto \(M_H\) keeps precisely the coefficients in \(H\cap J\).
This gives (1) for arbitrary \(H\), then (2) and (5).
Pairing with \(e\in Z_G\) uses \(\mathbb E_J(e)\in Z_J\) by \(J\)-equivariance, giving \(T_G(p)=T_G(T_J(p))\) even for nonnormal \(J\).
Class averaging keeps only finite classes and preserves torsion, so the result lies in \(C_G\).

In the direct sum of copies of \(S_3\) the four terms defining \(x\) are distinct and the middle factor \((1+s)(1-s)\) kills \(x^2\).
Distinct copies commute and the product has nonzero coefficients by disjoint coordinates.
The \(k\)-th power of their sum is \(k!\) times the product and every higher power vanishes, although each finitely generated subgroup is finite.
For the abelian direct sum of copies of \(C_2\), the affiliated function algebra has no nonzero nilpotents, giving \(B_G=1\).
Unbounded finite subgroup orders preclude a finite scalar denominator.

### Task applications and sources

For [A0001](../../tasks/Yin_T_A0001_v1.md#contract), torsion-freeness makes \(P\) trivial.
Under the hypotheses of (6) the one block has size \(d(G)=B_G\), so integrality for every finite rectangular matrix is equivalent to \(B_G=1\).
The argument gives neither a general finite bound nor the value one for all torsion-free groups.

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) I checked [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) and its [later independent verification](Yin_R_A0172_v2.md#whole-finding) of the required equivalence.
The original decision used self-review.
[JZ19, Propositions 6.1 and 4.2](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give the tensor identity on the generated regular closure and its converse by the dominion in \(U_G\).
Balancing words telescopes into generator differences, including inverses with the minus sign.
Clearing both outer legs including the given \(u\) gives bounded factors.
The map \(v\otimes w\mapsto(\xi\mapsto v\tau(w\xi))\) converts those differences to right multiplication commutators, and negating the tuple yields \(sP_e b-aP_e t\).
Conversely finite-rank tensors in the two Hilbert space factors embed into the affiliated tensor product over \(\mathbb C\), and balancing over \(\mathbb CG\) and cancelling the outer units recovers the identity.
Thus the existential equation detects \(R_G\) at every affiliated \(u\), including unbounded inputs, on every finite generating marking.
Complete deletion for all inputs is equivalent to \(D_G=R_G\), with no division-ring hypothesis.
This is a conditional application to finitely generated torsion-free groups.

I found the source coverage adequate for these uses.
I used the retained primary-source inspections, including [JZ19 on matrix regularity and relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions), and rechecked the local uses and the Bar19 reconstruction.
I did not newly inspect the original PDFs, compare the Bar19 journal edition or reprove the general affiliated-ring, spectral calculus and trace foundations.
The [earlier torsion-free central cuts](../../claims/Yin_C_A0158_v1.md#central-cuts-in-a-torsion-free-amenable-group) supply a comparison only.
[KLS17, Definitions 1.9 and 1.2](../literature/KLS17/Yin_U001.md#finite-conjugacy-center-and-finite-normal-subgroup) supply terminology and the finite-subgroup lattice for comparison.
Local finiteness here was checked without assuming bounded finite subgroup orders.
Equation (8) describes the actual rank group and leaves its equality with that lattice open.
The review establishes no general filtration agreement or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Exact windows](#exact-windows) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Exact windows](#exact-windows) | [Statement](../../claims/Yin_C_A0418_v1.md#statement) | Both transfer implications, (1)–(8), all quantifiers, local bounds, examples, nonamenable obstruction and both Task applications. |
| [Exact windows](#exact-windows) | [Argument](../../claims/Yin_C_A0418_v1.md#argument) | Whole proof including (9)–(11), all cuts, stabilizers, restrictions, closure and fraction arguments, twists, blocks, spectral arithmetic and limitations. |
| [Exact windows](#exact-windows) | [Regular closures](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Subgroup inclusion, coordinate images, dimension differences, minimal ideals and graph and tensor consequences of expected supports. |
| [Exact windows](#exact-windows) | [Amenable actions](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | Lifting, restriction, positive inversion and the bordered kernel argument at arbitrary cardinality. |
| [Exact windows](#exact-windows) | [Nilpotence indices](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Full-center gap and grids, matrix dimensions, cyclic quotient and free group with trivial kernel. |
| [Exact windows](#exact-windows) | [Block criterion](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Central cuts, finite-index center, local determinant, central idempotents and recovery from block identities under finite scalar denominator. |
| [Exact windows](#exact-windows) | [Finite conjugacy](../../claims/Yin_C_A0406_v2.md#finite-conjugacy-classes-and-the-amenable-case) | Locally finite torsion, finite normal supports, abelian quotient and twists. |
| [Exact windows](#exact-windows) | [Generic rank](../../claims/Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices) | Bounded one-variable rectangular Laurent matrix on each fixed central cut and its complement. |
| [Exact windows](#exact-windows) | [Bar19](../literature/Bar19/Yin_U001.md#nonamenable-linear-injection) | Corrected Section 2 injection over the complex numbers, arbitrary group cardinality, without the domain hypothesis of the appendix. |
| [Exact windows](#exact-windows) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Detection of the regular closure, existential witnesses and complete deletion for every affiliated input when the closures agree. |
| [Exact windows](#exact-windows) | [Common denominators](../../claims/Yin_C_A0161_v1.md#a-row-with-one-invertible-entry) | Row graph, both Ore multipliers and clearing a projection on the right. |
| [Exact windows](#exact-windows) | [Earlier central cuts](../../claims/Yin_C_A0158_v1.md#central-cuts-in-a-torsion-free-amenable-group) | Comparison with the abelian finite conjugacy case only. |
| [Exact windows](#exact-windows) | [KLS17](../literature/KLS17/Yin_U001.md#the-permitted-trace-lattice-and-the-conjecture) | Finite conjugacy notation and comparison with the finite-subgroup lattice. |
| [Exact windows](#exact-windows) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Integrality at a torsion-free group satisfying the hypotheses of (6). |
| [Exact windows](#exact-windows) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Conditional deletion on every finite marking, including unbounded affiliated inputs. |

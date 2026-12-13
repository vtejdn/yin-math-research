---
author: Yin
---

# Independent review of descent to abelian lamps

## Finding

At 2026-12-13T22:32 UTC I independently reviewed for Yin the [C505 candidate of 2026-12-13T22:29 UTC](../../claims/Yin_C_A0505_v1.md#decision-initial), with unfiltered Git blob hash `6d8748dfbb2b76264bac0f39162475de6d340e4a`.
I worked in a separate agent context and took no part in developing either this proof or the conditional atom argument in [C504](../../claims/Yin_C_A0504_v1.md#conditional-atoms-after-fixing-finitely-many-coordinates), inspected at unfiltered Git blob hash `7dfac8c3f0fa1b117fe05e5f615631e1db422c79`.
I received the fixed inputs and review scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the statement, argument, relevant Task contracts and mathematical inputs before consulting the earlier reviews of supporting results.

The [whole argument](../../claims/Yin_C_A0505_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0505_v1.md#statement), including all subgroups of the base and both graph conclusions at their stated scopes.
I found no unresolved mathematical dependency.
My review of C504 covers its conditional atom lemma and finite-alphabet consequence only.

### Reduction and comparison under resampling

For each lamp component at a site \(j\) in the original finite matrix, its transports to \(i\) are either absent or one orbit under \(\Gamma_i\).
Thus (1) gives a finite generating set at each target and the construction is equivariant.
Intersecting the stabilizers of these generators gives a finite-index subgroup fixing the new summand pointwise, including for a trivial summand.
The reduced semidirect product intersects \(K\) in precisely the reduced base.
On right cosets the subgroup operator acts by identical copies, preserving spectral projections, relative inverses and traces as in [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
Consequently restricting Fourier coefficients for the expectation, taking support and embedding the smaller rank closure give the asserted reduction of (4).

Left multiplication sends \((g^{-1}r)b\) to \(r((r^{-1}a)+b)\) in the coordinates of (5).
The characters of the finite factors and the monomials of the torus factors span a dense subspace by finite cylinders, so this gives the full Fourier representation.
Compression to the identity of \(\Gamma\) keeps exactly the \(K\)-terms and gives the expectation by normality.
Even an isomorphism mixing the chosen free and finite coordinates preserves the full Haar law and the diagonal coupling at that site.
The joint field therefore has an invariant law and both marginal kernel projections are represented in the same finite tracial algebra.

The rank cost for a monomial is bounded by the probability of hitting its lamp support, since its shift is common.
On the range of \(p\), the kernel of \(A-A'\) has projection \(r_0\), giving the bound on \(\operatorname{tr}(p-r_0)\), and interchanging inputs gives the other bound.
For \(e:=s(D)-s(D_0)\), the compression of \(D\) to \(e\) has trace at most \(\operatorname{tr}(D-D_0)\) because \(eD_0=0\).
The spectral cut above \(\delta\) bounds its contribution to \(\operatorname{tr}e\) by this quantity divided by \(\delta\).
The remaining positive spectrum has arbitrarily small trace for small \(\delta\) by the fixed marginal law.
Subtracting the common subprojection \(s(D_0)\) on both sides bounds the rank of the difference by the sum of the two deficits.
At every disagreement the range projection of the difference has unnormalized matrix trace at least one, proving (6).

### The finite corner and exact polynomial solutions

For \(h\in H_0\), moving \(r\) to \(rh\) and replacing \(\omega\) by \(\omega\circ h\) preserves the phase and leaves the entire chosen site fixed.
Each relevant set \(ri=j\) consists of finitely many right \(H_0\)-orbits, and left shifts carry such orbits to such orbits.
The component of \(r^{-1}a\) at \(i\) is constant on each of them.
This gives a finite exponent set and bounded covariant coefficients for \(T(z)\).
The trace calculation of [C468](../../claims/Yin_C_A0468_v1.md#trace-on-the-changed-orbits) and [R409](Yin_R_A0409_v1.md#lamp-comparison) applies because the remaining law is invariant and the index action is free on each orbit.
For each pair of representatives the sum of absolute products of a row and a column is bounded by the product of the operator norms.
Translation and inversion can thus be used in that sum, proving cyclicity also on the combined rectangular corners.
Invariance propagates vanishing positive diagonal entries to every index, giving faithfulness.

For (7), the closure of the image of the full kernel under \(F\) is contained in the indicated meet.
For a vector \(v\) in the smaller meet the lift \(\Pi F(F\Pi F|_{\operatorname{Ran}M_j})^{-1}v\) has \(F\)-coordinate \(v\), which is all that the remaining rows read.
Restricting \(M-M_j\) to the large meet has kernel exactly the smaller meet there.
The trace deficit is therefore bounded by \(\operatorname{tr}(M-M_j)\), tending to zero by normality.
This proves equality even when the image before closure is not closed.

For the finite sections the range projection, extended by zero, lies below both the global range projection \(L\) and the output box projection.
It is consequently below the compression of \(L\) to that box.
The trace per lattice point is \(\bar{\mathfrak t}(L)=\mathfrak t(F)-\bar{\mathfrak t}(P)\) by translation invariance and polar decomposition.
The finite kernel projection has entries in \(N\) and each column gives an exact Laurent solution because \(V_l+D\) includes every output.
Acting on vectors at lattice index zero recovers those columns, so the join \(P_0\) contains the finite kernel.
Compressing on the input side gives
\[
  0\le \bar{\mathfrak t}(P-P_0)
     \le \left(\frac{|V_l+D|}{|V_l|}-1\right)\bar{\mathfrak t}(L).
\]
The ratio tends to one, and for \(d=0\) the constant kernel projection already supplies a solution.

Supports and countable joins pass to fibers by bounded spectral limits.
For a positive operator the kernel of a diagonal compression consists of the coordinate vectors killed by the operator itself, hence also by its support.
The coordinate image therefore has the span described in C505, with countably many columns since \(\Gamma\) is countable.
For fixed good \(\eta\) a maximal independent list has at most \(n\) columns, and a nonzero minor remains nonzero almost everywhere by the one-variable root bound and Fubini.
All further columns lie in that span almost everywhere.
The Gram inverse formula, with conjugation inverting the circle variables, gives rational entries, including the zero projection by the empty list convention.

### Rationality and conditional atoms

The zero test of a separately rational function is constant almost surely in each coordinate and hence independent of all finite cylinders by iterated averaging.
For the finite-variable induction, the measurable Gram kernel selects a nonzero relation with nonzero denominator on a positive measure set of sections of bounded degree \(a\).
Fubini permits \(2a+1\) distinct sample points common to almost all those sections and to the induction hypothesis.
Over \(\mathbb C(y)\) a nonzero solution cannot have zero denominator, since its numerator would vanish at more than \(a\) points.
After specialization outside null sets the cross product vanishes at all sample points even at common zeros, and has degree at most \(2a\).
Clearing the remaining denominators in \(y\) gives a bounded separately rational difference vanishing on a positive measure set, hence almost everywhere.

Conditionally on the mask and the two character fields, the circles have the shared and independent product law in (8).
Each side retains separate rationality on that product, so agreement has conditional probability zero or one.
In the latter case conditional independence given the shared circles forces a common point mass, excluding every resampled site from the essential set and giving equality of the two \(L^2\) classes.
The mask is independent of the original character field and almost surely hits any infinite essential set at every fixed positive replacement probability.
Thus (6) forces a finite essential set almost surely and bounds the probability of unequal \(L^2\) classes by a quantity tending to zero.
Testing against finite cylinders removes all inessential coordinates, so the finite-variable argument applies to the remaining function.

I checked C504's lemma directly.
Conditioning on the complement of a block leaves countably many atoms, each attained with conditional probability zero on only a null subset of its level set after further conditioning.
This gives the required monotonicity modulo null sets.
For disjoint blocks, fix the complement and one block \(b\).
Among the countably many atoms under variation of \(a\), each value of zero joint mass has positive probability under variation of \(b\) for only a null set of \(a\)'s.
Integrating yields C504 (8).
The starred unions are countable, so both this inclusion and invariance under finite changes hold modulo null sets.
Joint measurability and Fubini allow random color classes and all finite recolorings simultaneously for almost every sample.
Independence of finite color cylinders gives the zero-one conclusion, and symmetry gives the same answer for all colors.
When the answer is one, adjoining the finitely many classes gives the starred event for all sites.
Its probability dominates the agreement probability at \(1/n\) for every \(n\ge2\), proving C504 (7).
Finite character alphabets give only countably many restrictions to finite sets.
Coding membership in a countable basis by ternary digits \(0,2\) is measurable and injective, so the conclusion applies to the separable \(L^2\) target.

Each positive-mass class now has a fixed rational representative involving finitely many circle variables.
After finite truncation, disjoint cylinder approximations to the level sets have arbitrarily small total error.
Their indicators are finite Fourier sums and each nonzero Laurent denominator has full support, giving affiliated inverses in the division closure.
This gives exact agreement outside sets of arbitrarily small measure and hence rank convergence, also entrywise in every fixed matrix size.

### Subgroups, graphs and source coverage

The countable amalgam is the semidirect product by the countable free product, since the maps from its copies agree on \(K\) and the conjugations are exactly those imposed by the fold.
The fold carries each site stabilizer into the original stabilizer, preserving (1).
Thus (4) supplies the full amalgam test of [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations), as checked in [R359](Yin_R_A0359_v1.md#rank-filtrations).
For \(H\le K\), large boxes times the finite factor in each finitely generated test subgroup of \(H\) give Følner sets.
Reduction modulo a large integer on the free part of a finitely generated test subgroup of \(K\) preserves the prescribed products and distinct labels.
Hence [C454](../../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) with [R396](Yin_R_A0396_v1.md#sofic-descent) applies inside \(K\).
For each input over \(M_H\) the two exceptional parameter sets have null union, giving transitivity and all of (2) by C417.

For torsion-free abelian \(H\), every nonzero group-ring element has full support by restriction to a finitely generated free abelian subgroup.
The resulting fraction field is regular and rank discrete.
This verifies the rank-closed edge hypothesis at both incidences, giving (3) by C417 part 2 without a vertex denominator bound.
A finite cyclic group acting on the Bass–Serre tree fixes the center of the finite hull of a vertex orbit and thus a vertex, since there are no inversions.
I used the vertex stabilizers of [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) at the [DW13 scope in R304 v5](Yin_R_A0304_v5.md#general-prime-finding).
With torsion-free vertices and integral nullities the sum in (3) is \(\mathbb Z\).
For finite markings [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) and its [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits) identify the unrestricted witness equation with membership in \(R_J\) for each affiliated input, giving deletion when \(D_J=R_J\).

I found the sources adequate at these scopes.
I checked [Hun74, Theorem II.2.1, printed p. 76](../../literature/pdf/Hun74.pdf#page=102) directly and accept its decomposition for each reduced lamp.
I also checked the Fourier convention against [Den09, §2](../literature/Den09/Yin_U001.md#group-fourier-convention), using the left action in (5).
I did not re-audit the external proofs or the earlier project results beyond the interfaces stated above.
The conclusion transfers hypotheses on vertices and gives no general transfer of integrality from the acting group to a vertex.
This finding makes no completion assessment for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003](../../tasks/Yin_T_A0003_v3.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0505_v1.md#decision-initial) | Fixed proposal and declared inputs at the inspected revision. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0505_v1.md#statement) | All actions satisfying (1), every base subgroup, (2), (3) and their stated consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0505_v1.md#argument) | Whole proof including (4)–(8), finite corners and sections, rationality, conditional atoms, rank approximation, the amalgam test and graph implications. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Parts 1 and 2, transitivity, all matrix and tensor conclusions and the torsion-free abelian calculation. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup embeddings, traces, spectral projections and relative inverses. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 on p. 76, decomposition into a free part and a finite part. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#group-fourier-convention) | Comparison of character and trace conventions with the left action in (5). |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#trace-on-the-changed-orbits) | Fourier coordinates and the invariant trace on finitely many right orbits, with the pointwise fixer and rectangular corners. |
| [Finding](#finding) | [C504](../../claims/Yin_C_A0504_v1.md#conditional-atoms-after-fixing-finitely-many-coordinates) | Proof of (7) by (8) and coloring, and essential countability for finite alphabets. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Filtration equality for an amenable subgroup of the sofic abelian base. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Tree action without inversion and conjugate vertex stabilizers. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Closure equality and unrestricted finite-rank witnesses for the same affiliated input at finite generation. |

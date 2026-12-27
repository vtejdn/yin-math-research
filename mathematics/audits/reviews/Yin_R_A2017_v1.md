---
author: Yin
---

# Descent from a generic central character

## Finding

At 2026-12-27T08:27 UTC I independently reviewed for Yin the entire statement and argument of [C2050 v1](../../claims/Yin_C_A2050_v1.md#decision-initial), fixed at 2026-12-27T08:24 UTC.
I worked in an isolated agent context outside proof development.
I formed my mathematical assessment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the needed mathematics and sources before checking the selected decisions and review coverage of the dependencies.
I received no development discussion, author defense or prior verdict on C2050.
I find the argument correct under (1) and the respective hypotheses on (3).
The full kernel conclusion uses (3) almost everywhere.
A single generic instance supplies the stated subprojection and lower bounds.
The existence of such lifts for general matrices in A0001 remains outside this result.

### Twisted rings and projective classes

The section gives a normalized cocycle with unitary values, so the twisted translations are unitaries and left and right translations commute by associativity.
The identity vector is cyclic on the right, and the cocycle at \((q,q^{-1})\) equals that at \((q^{-1},q)\), giving the faithful regular trace.
On each \(Y_i\)-orbit, translating one basis vector by the actual lifts removes the phases.
Every nonzero denominator is therefore injective with dense range by the Laurent polynomial zero set bound on a torus, obtained by induction in the variables and Fubini.
This gives the involutive evaluation, without requiring faithfulness on the entire localization.

Over any indicated \(L\), the cosets give both module bases of \(D_i\) over \(L[Y_i]\).
Averaging a rational projection onto the span of \(Z\) in the normal abelian core enlarged by \(Z\) gives the invariant complement used in C2049.
Thus the subgroup \(Y_i\) is preserved and the orbit product is central in \(D_i\).
Changing \(g\) to \(gh\) with \(h\in H_i\) in the averaging section moves the image of \(h\) across the tensor sign and cancels it against \(h^{-1}\).
Multiplication by any lift permutes the cosets, proving linearity.
Finite freeness gives Noetherianity and exact induction, and this section transfers the finite Laurent resolution bound to \(D_i\).

For each finite stage the power torsion complexes have bounded truncations in the perfect category by these bounds.
The cone of \(p_i^s\) on a perfect module killed by that power contains the module as a summand.
The power triangles and the exact cone functor for central multiplication reduce generation to the cone of \(p_i\) on \(D_i\).
Induction preserves these cones.
At every extra double coset, the stabilizer in \(H_i/Z\) is finite by (1) and trivial by freeness of this abelian group.
On an orbit the map \(y\otimes n\mapsto yg\otimes n\) identifies \(L[Y_i]\otimes_L N\) with the orbit summand because different cosets remain independent and lifts multiply by nonzero scalars.
Thus \(p_i\) is injective throughout the extra summands.
Only the matching identity coset contributes to maps from power torsion by adjunction.
The mapping spaces between these modules are discrete since negative Ext vanishes.
This proves full faithfulness on the heart.
All shifts of the generating cones occur, so finite colimits and retracts suffice for the target.
Burklund and Levy give \(K_{-1}=0\) for this thick category.
C424 (2) applies to these scalar matrices over the ordinary twisted ring and needs no flatness of its localization.
Each idempotent and its defining equality appear at a finite stage, proving (4).
An empty inversion list simply leaves the ring unchanged.

Polar decomposition equates the two support traces, including after adjoint identification of left row modules with right column modules.
For a bounded idempotent \(E\) with range projection \(p\), the products \(pE=E\) and \(Ep=p\) give trace equality.
In size \(d\), the shift and clock monomials have zero trace except at the identity, whose trace is \(d\).
The twisted tensor basis therefore gives precisely the summed identity coefficient divided by \(d\).
Passman's rationality applies over \(\mathbb C\) to this scalar idempotent even for a cocycle of infinite image.
Transport by \(\sigma\) commutes with the map in (4) and fixes this rational trace on each class from the base ring.
Taking differences proves (5) for arbitrary localized idempotents, with no continuity or adjoint assumption on \(\sigma\).

### The linear space and the coefficient field

For a relation in (2), take adjoints after combining right cosets at each index.
The column polar factors in C581 (7) still have orthogonal translates within each family, as the phases preserve Fourier supports and norms.
Between different indices only the identity label contributes to \(\tau(P_iP_j)\), giving the product of the two traces.
For the notation of C581 and \(t>\|B\|\), (9)–(10) give \(\tau(R_i)\le12T(t)^2\).
The orthogonal splitting at \(R_i\) gives \(3\tau(P_i')/4\le m_i\tau(R_i)\).
Consequently \(T(8At)\le16dT(t)^2\) there.
For \(a=8A\), \(C=16d\) and \(0\le CT(t_0)<1\), this bounds \(CT(a^jt_0)\) by \((CT(t_0))^{2^j}\).
Summing on successive geometric intervals gives \(\int_{t_0}^\infty tT(t)\,dt<\infty\).
Thus Fourier comparison is legitimate in \(L^2\).
Intersections with other families and with the finite polynomial support leave only finitely many possible labels on each coset.
Faithfulness on the individual fields then makes each combined coefficient a Laurent polynomial.
The remaining polynomial relation is faithful already in \(T_w\).
This also settles the case with no coset terms directly.

Right multiplication by elements of \(T_w\) preserves \(V_w\), so the vanishing evaluation of \(P_w A_w^*\) gives the formal equation, and taking its adjoint gives the other one.
The two matrices \(A_w,A_w^*\) are carried to \(A_{w'},A_{w'}^*\) because \(k\) contains the conjugate coefficients and inverse coordinates go to inverse coordinates.
For the evaluated transported idempotent \(E\) and kernel projection \(p'\) these equations give \(p'E=E=Ep'\), using the affiliated inverse of \(A_{w'}^*\) between supports.
Thus its range projection is at most \(p'\).
At \(w'=w\), (5) and faithfulness force equality.
Idempotence then gives \(Ep'=p'\), so \(E=p'\).
Linear injectivity yields (6) in the formal ring.
For distinct generic characters, matching transcendence bases over the countable field \(k\) and extending to algebraic closures gives the comparison in either direction when the respective starting lift exists.

An element outside \(L\) moves under an automorphism over \(L\), by separability for algebraic elements and translation of one transcendence basis element otherwise.
For a collected fraction the difference from each conjugate is Laurent polynomial by the preceding relation argument.
Use a translation-invariant order on the exponent lattice to normalize the least term of the reduced denominator.
Adding a polynomial preserves coprimality with that denominator, so normalization fixes it over \(L\).
The numerator class modulo the denominator is then invariant.
The monomial basis chosen over \(L\) remains a basis after scalar extension, so all coordinates of this class lie in \(L\).
The polynomial remainder after these replacements has fixed coefficients by the faithful twisted basis.
This descends the entries without assuming a common support across characters.

For (7), a finite witness to an equality involves only finitely many extra scalars and inverse symbols.
Adjoining the inverse of one nonzero coefficient per extra denominator keeps each polynomial nonzero in the chosen residue field \(L'\).
The coefficient algebra is a nonzero commutative finite type \(L\)-algebra, so the residue extension is finite.
Multiplication by such a polynomial on \(L'[Y_i]\) is injective, hence has nonzero determinant over \(L[Y_i]\) after passage to its fraction field.
The adjugate supplies a commuting factor with product that determinant, which is already inverted over \(L\).
The entire witness thus specializes in \(L'\otimes_L S_{w,L}\), even if some inverse symbols become equal there.
Faithful extension of vector spaces reflects the original equality.
As \(L\) is stable under conjugation, this recovers all the formal identities including the adjoint one.

### Integral trace and the two quantifiers

Genericity identifies \(\operatorname{Frac}k[Z]\) with \(L\) and intertwines the involutions by unitarity.
Clearing a common central denominator turns a Laurent fraction over \(L\) into one over \(k[H_i]\).
The forward map to the original formal ring preserves the projection identities and annihilation by \(A\).
For a representative over \(T_{w,L}\) the summed identity coefficient is rational, so its unique preimage in the central field is the same constant \(c\).
On a central cut \(e_j\) from a clearing denominator, all nonidentity quotient labels have trace zero and the bounded idempotent has trace \(c\tau(e_j)\).
Its range projection equals the central cut of the full range projection.
Normality as \(e_j\uparrow I\) proves equality of dimensions on these representatives and hence on the descended class by (4).

The specialization in C2049 requires only the formal selfadjoint idempotent with the specified linear entries.
In the module construction, the extra orbit quotients have no uniformizer torsion and are free both after its inversion and after reduction.
This preserves the required injectivity in the union.
For a positive minimal clearing exponent \(b\), the identities for \(t^bP\) then force its reduction to have zero adjoint product.
The finite support conclusion of C581 on the reduced subgroups makes each collected coefficient polynomial modulo \(t\).
Lifting those polynomials lowers \(b\), a contradiction.
Thus C2049 (6) reduces the trace to classes over \(R\).
C2048 identifies their dimensions after specialization with augmentation ranks by vanishing of the nonidentity finite-order and infinite-order class sums.
For trivial \(Z\), C2049 (6) and ordinary torsion-free group-ring traces apply directly.
No solving row is required in either case.

The generic set is conull by countability and the polynomial zero set bound, including the singleton torus.
The comparisons at two generic points satisfying (3) give a common integer.
Integrating polynomial traces kills exactly the nontrivial central monomials in the identity quotient coefficient.
The sum of absolute coefficients bounds the operator norms uniformly, so the powers in the argument have traces between zero and \(n\) and converge to the kernel traces.
Bounded convergence gives the original nullity with no choice of measurable lifts.
Under the conull hypothesis the constructed subprojection now has the entire kernel trace and is the kernel projection by faithfulness.

### Source coverage

I found the direct sources adequate for the stated uses.
I checked the theorem statements and applicability against [Passman, p. 4](../../literature/pdf/Pas01--author.pdf#page=4), Burklund and Levy on pp. 2 and 8, and [the Stacks Project, Tag 00FW](../../literature/pdf/The26b/00FV--20261125.html#00FW).
I accept these external inputs at that depth without a fresh review of their proofs.
For the unchanged project inputs I checked the relevant argument passages and the coverage of [R2016](Yin_R_A2016_v1.md#finding), [R2015](Yin_R_A2015_v1.md#finding), [R366](Yin_R_A0366_v1.md#formal-vertex-localization), [R2008](Yin_R_A2008_v1.md#finding), [R526](Yin_R_A0526_v1.md#finding) and [R2014](Yin_R_A2014_v1.md#finding) at the uses below.
The adaptations to twisted fibers and the subsequent descent were checked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2050_v1.md#statement) | All assumptions, (1)–(3), both quantifiers, projection form, coefficient field, trace and nullity bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2050_v1.md#argument) | Whole proof including (4)–(7), formal identities, integral comparison and averaging. |
| [Finding](#finding) | [C2049](../../claims/Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Normal lattices, induction, projective descent and specialization of the linear formal projection for both central cases. |
| [Finding](#finding) | [C2048](../../claims/Yin_C_A2048_v1.md#decision-reviewed-central-specialization) | Valuation, pole removal identities and integral trace on the classes before primitive inversions as used by C2049. |
| [Finding](#finding) | [C424](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Cokernel injection (2) for the finite stages of (4). |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Additivity of the support trace and passage between left row and right column modules. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Phase-compatible estimates (7)–(11) and finite support after reduction. |
| [Finding](#finding) | [C2047](../../claims/Yin_C_A2047_v1.md#decision-reviewed-central-field) | Central cuts of unbounded idempotents and equality of support dimensions. |
| [Finding](#finding) | [Pas01 U001](../literature/Pas01/Yin_U001.md#pas01-u001) | Theorem 5(i) in characteristic zero and the summed matrix trace by the twisted tensor basis. |
| [Finding](#finding) | [BL23 Theorem 1.3](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative group for the induced target with the verified source and heart hypotheses. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the coefficient algebra in (7). |
| [Finding](#finding) | [BL23 p. 8](../../literature/pdf/BL23--arxiv-v1.pdf#page=8) | Definition 3.4 and Remark 3.7 support the generation convention by finite colimits and retracts. |

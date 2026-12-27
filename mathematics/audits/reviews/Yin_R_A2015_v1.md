---
author: Yin
---

# Integral trace after specialization at the trivial central character

## Finding

At 2026-12-27T07:36 UTC I independently reviewed for Yin the entire [C2048 v1 submission of 07:31 UTC](../../claims/Yin_C_A2048_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the argument.
I formed my judgment from the fixed statement and proof, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs, without drafts, development discussions, author defenses or prior findings on C2048.
I then checked the selected decisions and their coverage in [R2014](Yin_R_A2014_v1.md#finding), [R526](Yin_R_A0526_v1.md#finding), [R2008](Yin_R_A2008_v1.md#finding), [R366](Yin_R_A0366_v1.md#formal-vertex-localization) and [R2012](Yin_R_A2012_v1.md#finding).

**The argument proves the statement.**
The specialization applies to the selfadjoint formal idempotent with the specified linear entries.
It gives no general regularity of the solving row at the trivial character and leaves the existence of such rows for unrestricted A0001 matrices open.

### The two localizations

For trivial \(Z\), (1) implies the intersection condition of C2047 and its exceptional polynomial is a nonzero constant.
The trivial representation has dimension one, so C2047 (2)–(3) give integrality on all evaluated projective classes.

For positive central rank, the frequencies of any finite set of distinct lattice points are distinct by rational independence.
Derivatives of orders zero through one less than the cardinality detect all coefficients by the Vandermonde determinant.
The resulting injection into the Laurent series field respects the involution since conjugation interchanges opposite frequencies.
The order of \(t\) is one, and dividing by the indicated power of \(t\) leaves an element whose inverse also has order zero.
This proves the valuation ring assertion, including surjectivity of the residue map by the constants and stability of the maximal ideal under adjoints.

A section of \(G/Z\) supplies a basis over \(O\), with central monomial multiplication factors reducing to one.
The free quotient \(H_i/Z\) admits a group section because lifts of its basis commute.
Thus in \(R_i\) the minimum order among Laurent coefficients detects the power of \(t\) to remove, and reduction of \(B_i\) inverts precisely all nonzero residue polynomials.
Inverting \(t\) afterwards inverts every nonzero polynomial over \(K\) in these variables.
Conversely such a polynomial is a group polynomial divided by a nonzero central group polynomial, so its inverse already exists in \(S\).
This gives (3) by the two universal properties.
All designated nonzero subgroup polynomials are affiliated units by the right coset decomposition and the Haar-null zero sets of nonzero Laurent polynomials, including on the free abelian residue subgroups.

### Injectivity before specialization

For the starting module \(R\), the coset bases work over each \(R_i\) and after reduction over \(\mathbb C[H_i/Z]\).
At any stage, localization of \(M\) and of \(M/tM\) gives the two injections used in the proof.
In particular \(M\cap tV_i=tM\), so \(t\) acts injectively on \(W_i\) since it does on \(V_i\).
In (4) the map from the sum of the induced copies of \(M\) to the sum of the induced \(V_i\) is injective by right freeness.
The graph of the relations therefore meets the first \(M\) trivially, and quotienting out that \(M\) gives exactly the induced sum on the \(W_i\).
Centrality of \(t\) makes its action coordinatewise on this sum.

On restriction to \(R_j\), the map \(V_j\to M^+\) extends the embedded \(M\) and induces the inclusion of the identity copy of \(W_j\) modulo \(M\).
Each remaining double coset has stabilizer \(Z\) in \(H_j\).
For \(h\) ranging through representatives of \(H_j/Z\), the labels \(hgH_i\) are distinct and exhaust the orbit.
The associated copies of \(W_i\) give exactly (5) since \(g\) commutes with \(O\).
In particular no flatness of \(W_i\) is needed here.
Each such summand injects into its localization at \(t\) by the coordinate description.
There it is free over \(R_j[1/t]\), giving torsion-freeness over \(R_j\).
Reduction gives a free module over \(R_j/tR_j\) by a complex basis of \(W_i/tW_i\).
Injectivity of \(t\) on the quotient by \(V_j\) preserves the submodule injection after reduction.
Testing torsion first in this quotient and then in \(V_j\) now proves the induction in both rings.

Each inverted element acts bijectively on the union since every stage embeds and the next contains its divisions.
In any \(S^\circ\)-module the \(R_i\)-action extends to \(B_i\).
A map from \(M\) thus extends uniquely by localization and induction on each summand of (4), with agreement precisely on the defining relations.
An \(R\)-linear map between modules on which the divisors act bijectively intertwines their inverses.
Evaluation at the original unit consequently identifies maps from the union to any \(S^\circ\)-module with all elements of that module.
Taking the maps in both directions preserving that unit proves the rank-one identification, so \(S^\circ\to S\) is injective.

### Divisibility in the linear space

Every entry uses finitely many fractions, so a common least nonnegative exponent exists.
Injectivity puts (6) in \(S^\circ\), even though the linear space need not contain products.
For \(a>0\), the residue image \(D\) in the affiliated matrix algebra of \(Q\) satisfies \(D^2=0\) and \(D^*=(-1)^a D\).
Thus \(D^*D=0\), forcing \(D=0\) by polar decomposition.

For an entry, \(B_i R_i=B_i\) allows collection by right cosets, and the quotient map induces a bijection on their labels for each \(i\).
The adjoints give distinct left cosets within each index.
The subgroups in \(Q\) have pairwise trivial intersection since all contain the central kernel upstairs and (1) holds at \(g=e\) for distinct indices.
The sum equals a finite polynomial after reduction, so C581 (1)–(2) applies without initial integrability of its summands.
In particular its spectral tail estimate first gives square integrability, after which only finitely many overlapping Fourier labels are possible.
The residue fields embed in the affiliated algebra, so each resulting polynomial equality holds in the individual field.
Lifting those polynomials leaves multiples of \(t\) in each \(B_i\) and a polynomial part in \(tR\) by faithfulness on \(\mathbb CQ\).
This gives \(Y\in tM_n(\mathcal L^\circ)\) for a projection of size \(n\), contradicting minimality by cancellation in \(S\).
For an empty family only the polynomial part is needed, and an index with \(H_i=Z\) contributes only residue scalars.

### Descent on projective classes

I checked the polynomial basis theorem used here in [Eisenbud, Theorem 1.2 and Corollary 1.3, printed pp. 27–28](../../literature/pdf/Eis95.pdf#page=37).
The ring \(O\) is Noetherian since its ideals are principal, and each \(R_i\) is a finitely generated commutative \(O\)-algebra including the inverse variables.
For global dimension, the successive last-coordinate ideals in a free \(O\)-module yield a basis of any submodule by the indicated lifts, since every vector has finite support.
In the Laurent sequence the top power detects injectivity and the cokernel relation moves negative powers too, by applying it to \(x^{-1}v\).
Extension of scalars preserves the resolutions by freeness, and the mapping cone increases the length bound by at most one.
The bound is therefore \(1+\operatorname{rank}(H_i/Z)\).
Noetherianity allows finite free terms up to the final projective syzygy.

At a finite stage the commuting factors of each \(p_i\) commute with the inverse of their product, so product inversion suffices.
Their reductions have nonzero product.
The finite resolution bound keeps the truncations perfect, and extension adds torsion exponents.
As in C2041, the triangles for powers generate the corresponding cones, and tensoring with a perfect module killed by the power gives a cone containing that module as a summand.
Truncation gives the entire source subcategory.
Induction is exact and preserves perfect objects, sending the generating cones to those over \(R\).

For heart modules, adjunction and (1) leave the matching identity coset and extra terms \(R_i\otimes_O W\).
The latter can have central torsion.
Order the lattice lexicographically and take a nonzero Laurent sum \(v\) of smallest support killed by \(p_i\), if one exists.
Its top coefficient is killed by the top coefficient of \(p_i\).
Multiplying \(v\) by that scalar gives a shorter sum still killed by the original \(p_i\), hence zero.
Removing the term of \(p_i\) and repeating kills \(v\) by every coefficient, impossible since one is a unit.
I checked the attribution to the module case of Nasehpour, Theorem 1.1, with the free abelian lattice as cancellative torsion-free commutative monoid.
This argument excludes every map from a power-torsion source to the extra terms by projection to individual summands.
The matching summand gives exactly the original maps, and negative Ext vanishes between modules.

I checked and accept Burklund and Levy, arXiv v1, Theorem 1.3, with Definition 3.4 and Remark 3.7, without re-auditing its proof.
The finite sum has a bounded structure, the categories are essentially small, stable and idempotent complete, and full faithfulness on the heart follows from the discrete mapping spaces just computed.
All shifts of the generating cones occur in the image, so finite colimits and retracts suffice.
The target therefore has vanishing \(K_{-1}\).
C424 (2) applies to the ordinary ring \(R\) and the one-by-one matrices, without stable flatness, by its splitting through the completed quotient.
If no inversion is needed the map is the identity.
An idempotent and all its finitely many equations occur together at some stage of the filtered colimit, proving (7) even without injective transition maps.

### Trace, kernel and scope of the sources

For an idempotent over \(R\) the embedding into \(T\) permits C2047 (6) before any specialization.
Its central cutoff identifies the constant identity coefficient \(c\) with evaluated dimension even for a nonselfadjoint idempotent.
Indeed on a cut where the common denominator is bounded away from zero the bounded idempotent has the trace of its range projection.
Centrality cuts that projection by the same amount, and normality gives the dimension in the limit.
The two support traces agree by polar decomposition, so the left projective convention gives the same number.

The finite-order class sums in C2047 have weights \(u_qv_q^{-1}\in Z\) from conjugate lifts.
All coefficients lie in \(O\) and each weight reduces to one, so reduction preserves \(c\) and kills every other finite-order sum.
I checked the trace convention and Theorem 1.1 in the [24 September 2026 preprint, pp. 2–3](../../literature/pdf/Ope26g.pdf#page=2) against U001.
I rely on R308 for the proof at that edition.
The theorem applies to the ordinary matrix idempotent over \(\mathbb CQ\) even with torsion in \(Q\), killing precisely the remaining infinite-order contributions needed here.
Summing the finite support gives the trace of the augmented idempotent, equal to its numerical rank.
Additivity and (7) transfer integrality to all evaluated classes over \(S^\circ\), in particular the projection already shown to lie there.

For the row equation in (2), condition (1) implies the weaker intersection hypothesis of C2047.
The linear relation lifts there using only fields of actual subgroup intersections, whose inverses agree in \(S\).
Right multiplication by \(A\) preserves the indicated linear space.
For \(P=I-CA\), the identity \(PA^*=0\) gives \(PP^*=P\), hence \(P=P^*=P^2\).
After evaluation \(AP=0\) and \(Pp_A=p_A\) by \(Ap_A=0\), so \(P=p_A\).
The complementary rank is \(k-(\operatorname{Tr}_k\otimes\tau_G)(p_A)\).
In C2045 take \(L=AA^*\), \(B=A^*\), dimensions \((l,l,k)\), label bound \(s^2+s\) for at most \(s\) labels of \(A\), and the actual number of right cosets in the radius.
Its reconstruction stays in those cosets and supplies the required affiliated row.
This checks the claimed sufficient test, including repeated use of a subgroup.
I found no unresolved source issue for these applications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2048 v1](../../claims/Yin_C_A2048_v1.md#decision-initial) | Fixed proposal of 2026-12-27T07:31 UTC and the selected inputs below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2048_v1.md#statement) | All hypotheses, integral trace for the specified selfadjoint idempotents, rank implication (2) and the finite ball application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2048_v1.md#argument) | Whole proof including (3)–(7), the module union, linear divisibility, descent, specialization, trace and row lift. |
| [Finding](#finding) | [C2047](../../claims/Yin_C_A2047_v1.md#decision-reviewed-central-field) | Trivial center case, descent construction, finite-order class formula (6), central cutoff and formal row lift. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Affiliated sums (1)–(2) on the quotient after collecting right cosets and taking adjoints. |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Generation by power cones and truncations, minimal support argument and intersection transfers used by C2047. |
| [Finding](#finding) | [C424](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Cokernel injection (2) at each finite localization of the ordinary ring \(R\). |
| [Finding](#finding) | [BL23 Theorem 1.3](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Vanishing of the first negative group for the target of induction under the verified conditions. |
| [Finding](#finding) | [Ope26g U001](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Theorem 1.1 on infinite-order classes of the discrete quotient for the reduced matrix idempotent. |
| [Finding](#finding) | [R308](Yin_R_A0308_v1.md#support-theorem) | Independent coverage of the support theorem proof in the 24 September 2026 edition. |
| [Finding](#finding) | [C2045](../../claims/Yin_C_A2045_v1.md#decision-reviewed-local-fractions) | Local test (4) and reconstruction of the affiliated solution on the prescribed cosets. |
| [Finding](#finding) | [BL23 p. 8](../../literature/pdf/BL23--arxiv-v1.pdf#page=8) | Definition 3.4 and Remark 3.7 specify generation by finite colimits and retracts. |
| [Finding](#finding) | [Nas21 Theorem 1.1](../../literature/pdf/Nas21--arxiv-v2.pdf#page=4) | Attribution for the module form of McCoy's theorem proved directly in the argument. |
| [Finding](#finding) | [Eis95 Theorem 1.2](../../literature/pdf/Eis95.pdf#page=37) | The polynomial basis theorem over a Noetherian ring, with Corollary 1.3 on the following page for the Laurent algebras. |

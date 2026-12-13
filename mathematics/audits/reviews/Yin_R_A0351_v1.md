---
author: Yin
---

# Independent review of nilpotence indices and kernel dimensions

## Nilpotence index

At 2026-12-13T00:09 UTC I completed the mathematical inspection for Yin of the [working-tree candidate dated 2026-12-13T00:04](../../claims/Yin_C_A0409_v1.md#decision-nilpotence-index).
I was a separate reviewer outside development and received the fixed candidate, review scope and human research objective without drafts, development discussion or defenses.
I reconstructed the [statement](../../claims/Yin_C_A0409_v1.md#statement), [argument](../../claims/Yin_C_A0409_v1.md#argument) and necessary mathematical inputs and reported first findings before consulting prior project reviews.
I then checked the unchanged inputs against the earlier findings cited below at their actual scopes.

The argument proves (1)–(6) and the stated consequences under their respective hypotheses.
I found no unresolved mathematical dependency.
When finite, \(b\) is the largest of the character denominators.
Their least common multiple is the optimal uniform spectral denominator.
The proof of the scalar denominator equality in (6) uses the additional argument with amenability and primeness.

### Central supports and the gap

The [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) uses identical copies on the right cosets, preserving supports, relative inverses and the trace at the identity.
This part of [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) needs no division-ring hypothesis.
Thus \(R_H\subseteq R_G\), and normality makes \(R_H\) invariant under all the group conjugations.
This gives the finite-sum description of \(S\).

Conjugating the subgroup expectation by any \(g\in G\) gives the same expectation by uniqueness of the trace-preserving expectation.
It therefore sends each \(c\in Z(M_G)\) into \(Z\).
Pairing with \(c\) gives the claimed equality of \(T\) on \(M_H\) with the full center-valued trace of \(M_G\).
For a matrix projection \(P\) over \(M_H\) and a central projection \(e\) of \(M_G\), faithfulness gives
\[
 eP=0\quad\Longleftrightarrow\quad \operatorname{tr}(eT(P))=0
       \quad\Longleftrightarrow\quad e\,s(T(P))=0 .
\]
Thus overlap tested in \(Z\) really gives overlap of full central supports.

The closed span of \(M_G y\ell^2(G)\) reduces both \(M_G\) and its commutant.
Its projection is the central support \(z(y)\) of the range of \(y\), since it is central and lies under every central projection containing that range.
If \(exgy=0\) for all \(g\), weak density therefore gives \(exz(y)=0\), impossible on a nonzero common cut.
For matrices the finite joins of the central supports of their entries give the matrix central supports.
Choosing two entries that overlap on the cut and connecting their column and row by one \(g\) prevents cancellation in the selected entry of \(P B Q\).
Both products with its adjoint have entries in \(R_H\) by normality, so the two support projections lie over \(R_H\) even if the cut does not.

I checked [C399 v4, (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) with [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
The relative inverse equations impose the initial support condition and prescribe the image on the final support, so the finite system realizes the exact coordinate image on affiliated columns.
With \(J\) the coordinate map and \(K=\pi_{\ker A}\), the left support of \(JK\) is \(P\).
Its right support is \(K-(0\oplus\pi_{\ker A'})\), with zero subtracted for an empty auxiliary block.
Polar decomposition after each central cut proves (7) for both groups.
Block sums of kernel projections realize the positive and negative sums separately, so differences of projection dimensions cover the entire additive group.

For \(b<\infty\), on the disputed cut for \(p\) the complement of the first \(j\) projections has dimension at least \(1-jT(p)\), of full support even for \(j=b\).
The uncut left support of \(agp\) is below that complement, and its initial support is below \(p\).
Testing nonvanishing on the successive cuts would give \(b+1\) orthogonal projections whose central supports overlap, contradicting the definition of \(b\).
A scalar coordinate row of a matrix projection has right support below the projection, and these rows together detect every nonzero central part.
This proves the matrix lower bound as well.

Suppose a difference has spectrum meeting \((0,1/b)\).
The corresponding open spectral cut is nonzero.
A nonzero subcut killing \(Q\) would violate the matrix bound for \(P\).
Otherwise both projections have full central support on this cut.
Subtracting the two supports of \(P B Q\) leaves the difference unchanged by polar decomposition and lowers \(T(Q)\) by at least \(1/b\) on a smaller nonzero cut.
After \(k\) steps on the surviving cut the residual dimension is at most \(r-k/b\), where \(r\) is the original size of \(Q\).
At \(k=rb\) it must vanish, already excluded.
This finite argument requires no positive lower bound on the scalar traces of the successive cuts.

Each character image contains \(1\), and the gap for differences separates distinct elements by at least \(1/b\).
Its positive elements in \((0,1]\) form a nonempty finite set.
Division with remainder by the least one gives the cyclic group in (2).
Conversely bounded integral denominators give a common grid by taking their least common multiple, and any grid for the generators contains every character image.
It must therefore have denominator divisible by every \(m_\chi\).
On a common grid all projection dimensions have finite spectrum by (7) and the matrix size bound.
Take a character with value one on the nonzero joint support, which exists since the spectrum of that projection contains one.
For each \(T(p_i)\), interpolation on its finite spectrum together with zero expresses \(z(p_i)\) as a polynomial in \(T(p_i)\) with zero constant term.
Thus \(\chi(z(p_i))=1\) forces \(\chi(T(p_i))>0\), even for a nonnormal character.
Hence \(n/m_\chi\le1\) for each family with that character.
This proves the converse and attains \(m_\chi=b\) when \(b\) is finite, since a finite supremum of possible lengths is attained.

### Nilpotent elements and the free quotient

Write \(I_j=X^j U_G=P_jU_G\).
The map \(v+I_{j+1}\mapsto Xv+I_{j+2}\) from \(I_j/I_{j+1}\) onto \(I_{j+1}/I_{j+2}\) is well defined since \(X I_{j+1}=I_{j+2}\).
Identifying the quotients with the orthogonal differences gives the compressed operator of (8).
Its range support fills the target and its initial support lies in the source.
The resulting decreasing dimensions sum to \(1\), proving (8) on all central cuts without a boundedness hypothesis on \(X\).

For prescribed \(p_i\), at each multiplication retain the part of the original common cut supporting the new product.
It is nonzero by the overlap argument.
Orthogonality forces every nonzero product of terms \(p_{i+1}g_i p_i\) to follow consecutive indices.
The unique nonzero product of length \(n-1\) is \(C\), and all products of length \(n\) vanish.
Writing \(C=ag\) with \(a\in R_H\) and \(g\in G\) gives \(\operatorname{lp}(C)=\operatorname{lp}(a)\in R_H\) by unitarity.
Equation (8) bounds its \(T\)-norm by \(1/n\).
Together with the scalar gap this proves the infimum in (1), including zero infimum for unbounded lengths.
For length one the zero element and the unit projection suffice.
These are scalar ring elements throughout.

Lifts of the free generators split the quotient, and \(Z\) is fixed pointwise.
For finite \(b\), \(\operatorname{lcm}(1,\ldots,b)\) provides the required spectral grid for every finite matrix over \(\mathbb CH\).
I checked the [free quotient theorem](../../claims/Yin_C_A0408_v1.md#a-free-quotient) and its proof of the central rank and support assertions with [R350](Yin_R_A0350_v1.md#simultaneous-ranks).
No discreteness of the scalar trace is needed.
Each matrix uses only finitely many letters, and the empty alphabet gives the subgroup itself.
The expected support condition holds over \(R_H\) for every matrix projection over \(R_G\).
Applying it to graph projections and to kernels of rows gives the intersection and tensor injection, respectively.
For the one-vertex graph with a loop for each free generator, the same condition gives the [graph conclusions 1–3](../../claims/Yin_C_A0398_v1.md#conclusions) reviewed in [R340](Yin_R_A0340_v1.md#whole-finding).
The division closure of the graph image equals \(R_G\), so \(D_H=R_H\) implies \(D_G=R_G\).
The central dimension group equality gives the scalar equality by applying the trace.

For \(X\in R_G\) of exact index \(n\), \(P_{n-1}\) is nonzero and belongs to \(R_G\).
By (7) and (4), \(T(P_{n-1})\in\Lambda_Z(H)\).
At some character its value is positive, hence at least \(1/b\).
Equation (8) gives \(n\le b\), using the character bound itself.
For \(b=\infty\), (1) alone gives (3).
Taking \(G=H\) gives the full center for an arbitrary discrete group.

### Amenability and the scalar denominator

I checked [C1 v2, (3)](../../claims/Yin_C_A0001_v2.md#rational-kernel-localization) with [R2 v2](Yin_R_A0002_v2.md#whole-argument-finding) for the bounded matrix \(A\) in (7).
Its support generates a finitely generated amenable subgroup.
Finite sums of finitely supported solutions in its right cosets are dense in the direct sum of the kernels, for any cardinality.
I also checked the alternative [coset estimate](../../claims/Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) directly.
For the left action on \(H\), the stabilizer is trivial and the trace deficit of the closed span of finite solutions is bounded by the row count times the Følner boundary ratio for the fixed finite support set.
Arbitrarily small ratios suffice, so no countable graph assumption from [R170](Yin_R_A0170_v1.md#graphs-of-groups) enters.

The bounded coordinate map takes the dense set into finite vectors with closure exactly \(p\ell^2(H)\), by the left support of \(JK\).
Separation by \(\delta_1\) gives \(pw=w\).
Thus the restricted infimum agrees with the original by projection monotonicity.
A retained central cut lies in \(M_H\), and its nonzero action on \(p_i\ell^2(H)\) is detected by some such finite vector.
This preserves a common nonzero cut through the finitely many choices.
The \(a_i=w_iw_i^*\) have orthogonal supports, and \(a_i^2\) has the same support as \(a_i\).
Using the overlap argument on those factors, the same word calculation gives exactly one factor at each endpoint and a square at each interior position, including no interior factor when \(n=2\).
It yields \(b\le\iota(\mathbb CG)\) for any quotient, and (3) gives (5) for a free quotient.

I inspected Connell's [group ring convention, p. 650](../../literature/pdf/Con63.pdf#page=1) and [Theorem 8 and the definition of a prime group, p. 675](../../literature/pdf/Con63.pdf#page=26) in the 1963 journal edition.
The field \(\mathbb C\) is prime and the group hypothesis is precisely absence of a nontrivial finite normal subgroup.
I accept this theorem at statement and applicability depth, without a new audit of its proof.
For nonzero \(x,y\in\mathbb CH\), primeness and linearity give \(xgy\ne0\) for some \(g\in H\).
Hence the product for any orthogonal family can be made nonzero inside \(\mathbb CH\).
Each central support of the original projections fixes the product, both in \(M_H\) and in \(M_G\).
Thus \(l=b_H(H)=b_G(H)\), and applying (5) twice gives all four nilpotence equalities.
If \(l=\infty\), arbitrarily small positive projection traces in \(\Lambda(H)\subseteq\Lambda(G)\) exclude every finite scalar denominator.

For finite \(l\) a maximal family of length \(l\) sums to the identity, since its complement could otherwise be added.
Any proper nonzero subideal of a summand contains a principal one generated by a proper nonzero subprojection, again contradicting maximal length.
Every corner between two summands contains a nonzero product \(a_i g a_j\) by primeness.
Left multiplication gives an isomorphism between the corresponding simple right modules.
Their endomorphism rings are division rings, and left multiplication on the regular module identifies \(R_H\) with one matrix ring of size \(l\).
If mutually inverse maps between the summands are given by corner elements \(x\in p_iR_Hp_j\) and \(y\in p_jR_Hp_i\), then \(xy=p_i\) and \(yx=p_j\).
Hence the range and initial supports of \(x\) are exactly \(p_i\) and \(p_j\).
Polar decomposition therefore equates their traces even for unbounded multipliers.
Each trace is \(1/l\).
Over the division ring each matrix projection is similar to a diagonal idempotent with elementary pivots of this weight.
Invertible row and column changes preserve affiliated rank, so (7) gives exactly \(\Lambda(H)=l^{-1}\mathbb Z\).

For \(x\in D_H\), density gives the join of the indicated supports equal to \(p=\pi_{\ker x}\).
Finite joins belong to \(R_H\) by the left support of a row.
If no finite join sufficed, strict increases would give more than \(l\) nonzero mutually orthogonal differences.
Thus a finite sum \(Y\) has support \(p\), with the empty sum allowed at \(p=0\).
The positive summands \(x^*x\) and \(Y\) have complementary supports, so their sum is an affiliated unit.
Adjoint stability and division closure give \(p=Y(x^*x+Y)^{-1}\in D_H\) and then the stated relative inverse.
This proves \(D_H=R_H\) using only the comparison mechanism of [L77](../../ledger/Yin_L_A0077_v1.md#an-orthogonality-criterion-for-semisimplicity).
Equation (4) now transfers both the denominator and the closure equality.

### Source coverage and limits

I found adequate source evidence for these uses.
I reused the [source checks of R350](Yin_R_A0350_v1.md#source-completeness-and-limits) for the general tracial affiliated algebra and expectations in AP18, character spectra in Bla06, the [matrix trace convention](../literature/KLS17/Yin_U001.md#center-valued-trace-and-dimension) and the [support and closure identities](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The proofs of these foundational results were outside this inspection.

For torsion-free \(H\) with free quotient, \(G\) is torsion-free by projection to the quotient.
I checked the [square-zero argument](../../claims/Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain) with [R131](Yin_R_A0131_v1.md#whole-finding).
In either group, nonzero \(\alpha,\beta\) with \(\alpha\beta=0\) give a nonzero square-zero \(\beta g\alpha\) by primeness.
Thus with \(H\) also amenable the four individual Atiyah and domain assertions are equivalent to the common value in (6) being one.

The original [C131 review](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
I checked the [criterion](../../claims/Yin_C_A0131_v1.md#statement) with the [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
[Regular dominion and epicity](../literature/JZ19/Yin_U001.md#epic-rank-linearization) identify the tensor equalizer with \(R_G\).
Balancing telescopes along words, including inverse letters, and simultaneous outer denominators clear both finite lists with \(u\) included.
Negating the finite-rank tuple gives the required sign \(sP_e b-aP_e t\).
Conversely finite-rank tensors in two \(L^2\) legs give the equalizer relation after canceling the outer units.
Hence for finite generation and finite common value, \(D_G=R_G\) gives both directions for every affiliated \(u\), with existential witnesses for that same \(u\).

The argument leaves finiteness and equality to one open under torsion-freeness.
It supplies neither universal integrality nor universal absence of zero divisors, and it does not decide complete deletion under torsion-freeness alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Nilpotence index](#nilpotence-index) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Nilpotence index](#nilpotence-index) | [Statement](../../claims/Yin_C_A0409_v1.md#statement) | All hypotheses and conclusions (1)–(6), spectral grid, infinite indices and Task consequences. |
| [Nilpotence index](#nilpotence-index) | [Argument](../../claims/Yin_C_A0409_v1.md#argument) | Whole proof including (7), (8), the gap, exact products, density, prime case and recovery of the closures. |
| [Nilpotence index](#nilpotence-index) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right cosets, supports and actual affiliated inverses. |
| [Nilpotence index](#nilpotence-index) | [Dimension differences](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Finite systems, coordinate images and (8) after central cuts. |
| [Nilpotence index](#nilpotence-index) | [Free quotient](../../claims/Yin_C_A0408_v1.md#decision-reviewed-simultaneous-ranks) | Fixed central algebra, uniform spectral denominator, all free quotient conclusions and arbitrary free rank. |
| [Nilpotence index](#nilpotence-index) | [Amenable localization](../../claims/Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Finite-vector density for a matrix over a finitely generated amenable subgroup. |
| [Nilpotence index](#nilpotence-index) | [Coset estimate](../../claims/Yin_C_A0145_v1.md#restrictions-of-a-group-ring-kernel-to-an-edge) | Trivial stabilizer estimate for any cardinality. |
| [Nilpotence index](#nilpotence-index) | [Primeness](../../literature/pdf/Con63.pdf#page=26) | Theorem 8 and the group condition on p. 675 with the convention on p. 650. |
| [Nilpotence index](#nilpotence-index) | [Square-zero test](../../claims/Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain) | Domain equivalence inside each torsion-free group. |
| [Nilpotence index](#nilpotence-index) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Detection of the regular closure for every affiliated input and the effect of equality with the division closure. |
| [Nilpotence index](#nilpotence-index) | [Orthogonality criterion](../../ledger/Yin_L_A0077_v1.md#an-orthogonality-criterion-for-semisimplicity) | Comparison only, with the finite join and inverse step checked in C409. |
| [Nilpotence index](#nilpotence-index) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Individual integrality at the two specified groups. |
| [Nilpotence index](#nilpotence-index) | [A0002](../../tasks/Yin_T_A0002_v1.md#contract) | Domain property at those groups. |
| [Nilpotence index](#nilpotence-index) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Complete deletion under the stated additional assumptions on a finitely generated group. |

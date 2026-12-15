---
author: Yin
---

# Independent review of regular elements and locally finite normal subgroups at a prime

## Finding

At 2026-12-15T20:39 UTC I independently reviewed for Yin the entire [C683 v1 candidate](../../claims/Yin_C_A0683_v1.md#decision-initial) at Git blob `7c96db1a42d85055d40cb5c142dbca00ae517db3`.
I worked in a separate agent context and took no part in development.
I formed my initial findings from the fixed text, the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract) for scope, applicable rules, mathematical inputs and original sources before consulting earlier independent findings and completing the attribution checks below.
No development dialogue, drafts, strategy discussions or author defenses entered the review.

**All three assertions hold.**
Parts 1 and 2 work for every family at the specified prime satisfying C663 (1) and the single-prime version of (2).
Part 3 uses the existence of a suitable family on \(S\).
The proof requires no uniform bound across the covering subgroups and establishes neither faithfulness on all nonzero elements nor injectivity of rational evaluation in general.
This is a sufficient condition for the single-group stable finiteness implication in A0008 v2.
I made no Task completion assessment.

### Fractions and simple components

The field \(k\) is its own Artinian ring of fractions.
The finite subgroup order bound passes to subgroups and to the quotient by any finite normal subgroup by taking preimages there.
Kropholler, Linnell and Moody therefore give the indicated right Artinian right fractions for each elementary amenable group used at this step.
Inversion on group elements reverses multiplication and preserves regularity in the ordinary group algebra over \(k\), giving the left Ore condition too.
For a two-sided ideal \(I\) the descending chain \(s^j I D_Q\) stabilizes for each regular \(s\).
Multiplication by \(s^{-j}\) then gives \(s I D_Q=I D_Q\), so \(D_Q I\subseteq I D_Q\) and \((I D_Q)^a\subseteq I^a D_Q\).

In \(V=kT\) the radical kills each composition factor and hence is nilpotent.
The finite embedding into simple modules gives semisimplicity of the regular module of \(V/\mathfrak n\), and the opposite of its endomorphism ring has the asserted matrix factors.
When \(p\nmid |T|\) averaging splits every submodule already over \(V\).
Conjugation invariance gives \((\mathfrak n B)^j=\mathfrak n^j B\).
To check (2), a functional vanishing on \(\mathfrak n\) and nonzero on \(v\) has the form \(x\mapsto (bx)_1\) since the group basis is dual to its inverses.
For \(y\in\mathfrak n\) and any \(t\in T\), \((byt^{-1})_1=0\) forces the coefficient of \(t\) in \(by\) to vanish.
This gives \(bI_0=0\) while the chosen coset has nonzero coefficient in \(bx\).
Thus the quotient embeds in \(\bar D\), and all original regular denominators remain regular in \(\bar B\).

The stabilizer \(H_0\) has finite index in \(Q/T\), whose only finite normal subgroup is trivial.
Consequently \(T(H_0)=1\) and its finite-conjugacy subgroup \(\Delta\) is torsion-free abelian.
The forbidden solutions to each conjugacy equation lie in a coset of an infinite-index centralizer.
The right-coset count in C646 applies also to left cosets by inversion.
After this avoidance, a collision cannot mix two distinct pairs of \(\Delta\)-cosets.
Within one pair, the two ordered lists \(u\) and \(hvh^{-1}\) in a finitely generated free abelian subgroup have a unique pair of maxima, giving a degree attained only once.
In its coefficient the variable middle factor ranges over the whole simple algebra by the automorphism and unit multiplications in the crossed product.
Thus the coefficient can be made nonzero.
Transporting nonzero matrix pieces by homogeneous units to the chosen corner and absorbing the two inner units into the middle factor proves primeness of the orbit block.

A nonzero ideal in \(e\bar D\) meets \(e\bar B\) nontrivially by multiplying a nonzero fraction by its right denominator.
This transfers primeness.
For a minimal nonzero right ideal \(N\) in that prime ring, \(Na=0\) implies \(x(e\bar D)a=0\) for any nonzero \(x\in N\), forcing \(a=0\).
The descending chain condition reduces the intersection of the evaluation kernels to a finite one.
Thus the right regular module is a finite direct sum of copies of \(N\), so its endomorphism ring is a single matrix ring over a division ring.
In particular \(I_0D_Q\) is the Jacobson radical of \(D_Q\), since it is nilpotent and the quotient is semisimple.

By (2) an ideal outside \(I_0\) has nonzero image after extension and passage to \(\bar D\).
That image contains the identity of some simple block.
For \(F(z)=3z^2-2z^3\) one has
\[
 F(z)-z=-(2z-1)(z^2-z),\qquad
 F(z)^2-F(z)=(4z^2-4z-3)(z^2-z)^2 .
\]
These identities hold in arbitrary characteristic and require only polynomials in one element.
They give the idempotent lift in \(V\), which is zero modulo \(I D_Q\) because its image there is both nilpotent and idempotent.
A common right denominator now gives (3) in the order \(e_0s\).
If \(T=P\times B_0\) is central, the kernel of \(kT\to kB_0\) is nilpotent by C660 and the quotient is semisimple, giving precisely \(\mathfrak n\).
Every regular element of \(k[Q/P]\) acts injectively on \(\bar D\) by right denominator clearing and hence bijectively by the descending chain condition.
This identifies \(\bar D\) with \(D_{Q/P}\), with one block per field factor since the coefficient algebra is central.

### The rank on the quotient

Rank subadditivity follows by factoring a sum through a block direct sum, and together with the product bound gives the ideal property of \(J\).
For (4), \(C_m\) presents all columns over the ideal since its generators are central.
A change of lift is a column shear, and \(r(C_m)=m r(C_1)\) by permutation.
Separating the columns belonging to the respective row blocks therefore proves additivity and the rectangular triangular inequality after subtraction.
Column combination gives the first product inequality.
For the other one, subtracting \(X\) times the lower block row gives diagonal ranks \(r(C_m)\) and \(r([C_n\ Y])\).
Alternatively, clearing only \(XC_n\) by \(C_m\) and ordering the lower rows and middle columns first gives diagonal blocks \(C_n,[C_m\ XY]\) and a zero lower left block.
Comparison gives \(g(\bar X\bar Y)\le g(\bar Y)\).

In (5) equality on the quotient means \(r([X\ C_m])=m\).
The block diagonal right multiplier there has rank equal to its row count.
The product lower bound preserves full row rank, and each block \(c_iX\) can be removed by column operations because \(c_iX=X(c_i I_m)\).
Iterating raises the degree of every remaining product of generators until all vanish.
The converse is by restriction, and \(X=0\) in size one rules out \(g(1)=0\).
This also works for the zero ideal with a zero generator.
This tests fullness for square matrices without requiring equality of the two rank functions on arbitrary matrices.

### Small multiples and extensions

For the class two calculation, right multiplication by \(\bar b^m\) is injective by regularity, even if the input has several labels in the same \(T\)-coset.
In the notation of C678 following (7), the independent translates give a unit minor modulo \(p^m\), hence index at most \(p^{m\eta b}\) where \(b\) there is the ball size.
There are at least \(b/|T|\) available representatives.
The strict count on those representatives gives a nonzero difference of norm at most \(b p^{m\eta |T|}=\exp(o(m))\), since \(T\) is fixed and the ball growth is polynomial.
Its single label per occupied coset ensures injectivity on complex polynomials by the two-sided order.
For its range projection \(q\), compression to \((\operatorname{supp}c_m)E\) gives \(\tau(q)\ge |E|/|(\operatorname{supp}c_m)E|\).
Suitable balls for each fixed \(m\) make this tend to one along a subsequence, and right cosets preserve the trace in \(U\).
Thus the loss at the given prime is at most \(\log\|c_m\|/\log p=o(m)\).
For \(m\ge2\) C673 applied successively at heights \(m-1,1\) and smaller gives \(f_m(c_m)\le f_m(b^m)\le m\rho(v)\), now with \(b\) denoting the original lift.
This proves fullness without assuming a domain in characteristic \(p\).

For central \(T\), each field component modulo \(P\) has nonzero products by the unique maximal degree and invertible twisting coefficients.
Centrality of \(P\) identifies each augmentation layer on both sides with copies of the quotient algebra, since changing a coset representative by \(u\in P\) changes that layer by a multiple of \(u-1\) in the next layer.
The finite filtration therefore lifts regularity on all components.

Left and right cosets respectively test right and left multiplication by a subgroup polynomial.
This gives regularity in either ambient ring, the embedding of fractions and the finite support reduction at directed unions.
For \(K\triangleleft L\), moving the coefficients to the appropriate side of each representative permits common denominator clearing in the indicated crossed product.
A common regular left multiple of two denominators has regular cofactors by the embedding in \(D_K\).
They preserve rank by the induction hypothesis and the product lower bound.
This proves independence of the denominator and permits simultaneous clearing for the block axioms.
For a product, clear \(Y\) by \(s\) and \(Xs^{-1}\) by \(t\), both on the left.
Then \(tXY=(tXs^{-1})(sY)\), and multiplying the first cleared factor on the right by \(s\) preserves its rank.
This verifies the extension on every matrix and also the final extension to \(D_Q\).
For a finite quotient the right module over \(D_K\) is Artinian, so injective left multiplication is onto, and a right inverse is two-sided by injectivity.
The hierarchy in C646 allows finite or abelian quotients at successor steps.
Finitely many generators in an abelian quotient suffice for each test, and intersections with the successive kernels give the same induction for all subgroups.

### The cyclic quotient

All torsion lies in \(K\), so finite normality of \(T(K)\) in \(L\) gives \(T(K)=T(L)\).
The normal finite-index centralizer has finite-conjugacy torsion subgroup \(Z(T)\), still maps onto an infinite cyclic group and has kernel covered by the subgroup induction.
The finite extension step restores \(L\).
After this replacement the central \(P\) gives the kernel of \(B\to\bar B\) coefficientwise by the fraction calculation.
The generators \(u-1\) remain central even with the Laurent generator.
Regularity of the image of \(s\) in \(k[L/P]\) gives invertibility in \(D_{L/P}\) and hence regularity in \(\bar B\).

The central idempotents of \(kB_0\) split the rank by mutual factorization with the direct sum.
A zero-weight component contributes zero on every matrix by the product bound.
In a positive-weight block, if \(E'_{ij}\) are the transformed matrix units, the vectors \(E'_{i1}v\) for \(0\ne v\in E'_{11}D^\ell\) give a right basis on which those units are standard.
Multiplying the generator by the inverse basis matrix thus leaves an entrywise automorphism of \(D\), giving exactly \(M_\ell(S)\).

For a nonzero central \(z_0\) in this block, its scalar diagonal entry is regular over the skew Laurent domain.
A common left denominator followed by projection to \(e\) gives \(a=bz_0\), with \(b\) a unit in the coefficient block of fractions.
Translation ensures \(b|_C\ne0\), and restriction preserves the \(e\)-component since \(B_0\subseteq C\).
The auxiliary polynomial for C646 (5) can be lifted on \(B_0\), so the same isolation on both inputs gives \(ew\ne0\) and (6).
Enlarging \(K_0\) by the central \(B_0\) preserves commutation and gives \(T(K_0)=B_0\) by finite index and the finite preimage argument.

Write \(d=a|_C-(b|_C)z_0\).
Every \(x(ew)y\) with \(x,y\in e kK_0\) annihilates \(d\) since \(y\) commutes with it.
The generated ideal extends to the whole simple block \(eD_{K_0}\).
Clearing a common right denominator in an expression for \(e\) gives an annihilator \(es\) with \(s\) regular in \(kK_0\).
Its inverse in the block is \(es^{-1}\), which also acts in \(eD_{\widetilde K}\).
Thus \(d=0\), and regularity of \(z_0\) on this block proves (7).
No cancellation of \(w\) as a regular element is needed.

Finite fibers lift finite conjugacy orbits, so \(C'=C_L^{\rm f}(K)\) and \(C'/T\) has the class two and torsion properties required by C678.
Adding \(1-e\) to each restriction in (7) fills precisely the other field factors.
Both lifts are regular by the filtration and full by the small multiple argument.
By (5) both images are full for the normalized quotient rank, hence full on every positive-weight component.
The product bound in (7) gives fullness of \(z_0\) on the chosen one.

The diagonal matrix units have equal rank by mutual factorization and sum to rank one by orthogonality.
Multiplying by the first row and column of matrix units expands each block into the first corner and reconstructs it, verifying the factor \(1/\ell\) for the expanded rank \(h\).
Full rank on nonzero central scalars then gives ordinary fraction field rank on all central matrices by denominator clearing and elimination.
Over \(D\) the common right multiple equations are right linear in right coefficients, with more unknowns than equations for \(n>b\), and the mirrored left calculation uses left coefficients.
A nonzero solution for two nonzero polynomials gives a nonzero multiple since leading terms multiply without cancellation.
Shifting powers on the corresponding side handles Laurent polynomials.
The Ore division ring rank and \(h\) now agree by the two cases of the classification below.
A nonzero kernel column over that division ring would clear to a nonzero column over \(S\) and thus a nonzero right annihilator matrix by adjoining zero columns.
Regularity excludes this, proving fullness on each contributing block and then on \(B\) by (5).

### The split extension and the fixed column

If (1) fails, the quotient image is a two-sided ideal by surjectivity, so (3) supplies the indicated \(e_0s\).
The finitely many first coordinates and their \(T(Q)\)-orbits generate a finite invariant \(F\) by local finiteness.
In (8), \(Xf=X\) removes those coordinates on the left and conjugation invariance gives \(EX=XE\).
The polynomial iteration converges in the finite free complete module \(\mathbb Z_p T(Q)\) by the two error identities above.
Thus \(EX(1-E)=0\), \(EXM=EXc\) and \(M\bmod p=e_0s+(1-e_0)s=s\).
Neither \(Q\)-invariance of \(F\) nor centrality of \(E\) in the group algebra is assumed.

An integral lift to the largest height under consideration realizes all lower reductions.
Increasing increments and the size bound propagate \(f_1(M)=1\) to \(f_n(M)=n\), so multiplication by \(M\) preserves ranks there.
The first rank of \(EXc\) is zero, and the two-height bound with \(n,1\) gives \(f_{n+1}(EX)\le f_n(EX)\).
The products \(tf\) for \(t\in T(Q), f\in F\) are distinct by the split coordinates.
Hence some coefficient of \(EX\) is a unit modulo \(p\) on a fixed set of size \(s_0=|T(Q)||F|\), contradicting C680 (4) at any \(n>s_0\log_p s_0\).

For locally finite \(p\)-groups every nontrivial finitely generated subgroup is a finite \(p\)-group and maps onto \(C_p\) by successive central quotients.
The projected matrix \(\pi(Y)\) is nilpotent with exponent bounded by that of the ideal, hence \(I-\pi(Y)\) is invertible.
The finite column argument of C591 v2 applies to the normal subgroup \(R\) and gives injectivity of \(I-Y\).
Projection alone cannot transfer injectivity for arbitrary finite kernels.
For example, in the algebra of a nontrivial finite group of order prime to \(p\), its averaging idempotent has augmentation one but annihilates its nonzero complement.
For any finite group, regular elements in its algebra are units by finite dimension, and (1) with \(R=1\) places the rank kernel in the radical.

Under \(D(G)\), C604 gives the required logarithmic bound on \(\mathcal A_S\), which is adjoint closed since taking adjoints preserves admissible pivots and commutes with restriction.
The choice from C680 puts every class with a divided lift there in \(J\).
For integral lifts \(X,Y\) of the one-sided inverse, \(Y(XY)^{-1}\) is also a left inverse of \(X\) in the finite affiliated matrix algebra.
The completed defect therefore has entries in the evaluation kernel.
Multiplication by either group label preserves that kernel, so C604 (1) at height one gives the required membership for every right-module coefficient \((u^{-1}zv)|_S\).
Restricting to the occupied positions of a nonzero fixed column preserves its equation.
The union of all entry and vector supports in these coordinates is finite, hence lies in one admissible \(L\le S\), contradicting part 2.
C587 passes to all fields of the given characteristic by preserving one nonzero defect coefficient in a finite residue field and representing that field by multiplication matrices.
Taking \(R=1\) at each prime proves the last assertion without any uniform order bound.

### Reuse and attribution

Restoring the original selectors and excluding the later decisions in memory reproduced the candidate blobs of the following independent reviews.
I reused [R614](Yin_R_A0614_v1.md#finding) for C663 (1)–(2), [R624](Yin_R_A0624_v1.md#finding) for the product comparisons, [R631](Yin_R_A0631_v1.md#finding) for ranks over the intermediate ring, finite support and denominator arguments, and [R611](Yin_R_A0611_v1.md#finding) for augmentation nilpotence.
I used [R597](Yin_R_A0597_v1.md#finding) for isolation and the hierarchy, [R629](Yin_R_A0629_v1.md#finding) for finite conjugacy, order and the lattice count, [R538 v2](Yin_R_A0538_v2.md#finding) and [R539 v2](Yin_R_A0539_v2.md#finding) for column descent, [R553](Yin_R_A0553_v1.md#finding) for the ring on \(S\), divided lifts and the defect, and [R533](Yin_R_A0533_v1.md#finding) for evaluation and field specialization.
The [C587 adoption](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) supplies the weak Nullstellensatz attribution.
For C662 I checked only the rectangular axioms at blob `d6a71c39967dcb94ee49734d4353b2dffcb4d3a6` directly against [Jaikin-Zapirain and López-Álvarez, arXiv v1, p. 3](../../literature/pdf/JL20--arxiv-v1.pdf#page=3).

I checked and accept [Kropholler, Linnell and Moody, Theorem 1.2, p. 676](../../literature/pdf/KLM88.pdf#page=2) for the group algebras and [Corollary 5.2, p. 20](../../literature/pdf/JL20--arxiv-v1.pdf#page=20) and [Theorem 5.8, pp. 24–25](../../literature/pdf/JL20--arxiv-v1.pdf#page=24) of Jaikin-Zapirain and López-Álvarez for the skew Laurent rings over division rings.
For infinite inner order there is a unique rank.
For finite inner order restriction to the center is injective on the entire space of Sylvester matrix ranks.
These checks concern the statements and their applicability, without a new audit of the papers' proofs.

For the locally proved orbit decomposition compare [Kropholler, Linnell and Moody, Lemma 4.1(i), p. 679](../../literature/pdf/KLM88.pdf#page=5) with both groups equal to the stabilizer and [§5, p. 683](../../literature/pdf/KLM88.pdf#page=9) with group \(Q/T\) and semisimple Artinian coefficient algebra \(V/\mathfrak n\).
Here \(Q/T\) has no nontrivial finite normal subgroup and its finite subgroups have bounded orders.
The characteristic zero condition in the next application on that page does not enter this decomposition.
For localization, the matrix normalization and finite product weights compare [Jaikin-Zapirain and López-Álvarez, (1) and Proposition 1.4, pp. 6–7](../../literature/pdf/JL20--arxiv-v1.pdf#page=6) and [Proposition 1.6, p. 8](../../literature/pdf/JL20--arxiv-v1.pdf#page=8).
The localization uses full regular denominators and the product formula iterates over finitely many factors.

I checked the following attributions for the algebra proved locally against Webb's author text of 23 February 2016.
For \(V\) and its semisimple quotient see [Theorem 1.2.1, p. 6](../../literature/pdf/Web16--author.pdf#page=13), [Lemma 1.2.3 through Corollary 1.2.5, pp. 8–9](../../literature/pdf/Web16--author.pdf#page=15), [Theorems 2.1.1 and 2.1.3, pp. 14–16](../../literature/pdf/Web16--author.pdf#page=21) and [Propositions 6.3.2–3, pp. 91–92](../../literature/pdf/Web16--author.pdf#page=98).
Maschke's theorem requires the order invertible, whereas the radical calculation applies in every characteristic.
For (2) the [symmetric form on p. 133](../../literature/pdf/Web16--author.pdf#page=140) uses the identity coefficient of a product.
[Theorem 7.3.5, p. 113](../../literature/pdf/Web16--author.pdf#page=120) gives the same polynomial lift through nilpotent ideals, and [Proposition 9.4.3, pp. 149–150](../../literature/pdf/Web16--author.pdf#page=156) applies over the complete discrete valuation ring \(\mathbb Z_p\) to \(e_0,1-e_0\).
For a prime right Artinian ring of possibly infinite dimension over \(k\), apply [Hungerford, IX §4, p. 446](../../literature/pdf/Hun74.pdf#page=472) and [IX, Theorem 3.3, p. 435](../../literature/pdf/Hun74.pdf#page=461) to the opposite ring, which is prime and left Artinian.
The resulting product has a single factor by primeness.
I found no unresolved mathematical dependency or source identification issue at the uses checked here and made no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C683 v1 statement](../../claims/Yin_C_A0683_v1.md#statement) | All three parts, ranks, primes, group and field quantifiers, actions, covering condition, examples and limitations. |
| [Finding](#finding) | [C683 v1 argument](../../claims/Yin_C_A0683_v1.md#argument) | Whole proof including (1)–(8), fractions, orbit blocks, central nilpotents, small multiples, induction, cancellation, the finite norm, fixed column and specialization. |
| [Finding](#finding) | [C662 v1](../../claims/Yin_C_A0662_v1.md#statement) | Rectangular Sylvester rank axioms only. |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#statement) | Compatibility and the single-prime increments and deficit bound in (1)–(2). |
| [Finding](#finding) | [C673 v1](../../claims/Yin_C_A0673_v1.md#statement) | Product bound (1) with arbitrary positive heights. |
| [Finding](#finding) | [C678 v1](../../claims/Yin_C_A0678_v1.md#group-facts) | Finite conjugacy, passage to finite index and the relative centralizer in (4). |
| [Finding](#finding) | [C678 v1 multiplier](../../claims/Yin_C_A0678_v1.md#removing-a-multiplier-over-a-group-of-class-at-most-two-modulo-finite-torsion) | Order, compression and representative count after (7) for regular input. |
| [Finding](#finding) | [C680 v1](../../claims/Yin_C_A0680_v1.md#ranks-on-the-larger-ring) | Existence on the overring, (3) and finite support (4). |
| [Finding](#finding) | [C680 v1 comparison](../../claims/Yin_C_A0680_v1.md#the-first-rank-in-nilpotency-class-at-most-two) | Comparison of powers at two heights with a small integral multiple. |
| [Finding](#finding) | [C680 v1 extension](../../claims/Yin_C_A0680_v1.md#extension-to-a-cyclic-quotient) | Denominator argument as adapted to regular elements. |
| [Finding](#finding) | [Kropholler, Linnell and Moody](../../literature/pdf/KLM88.pdf#page=2) | Theorem 1.2 for ordinary group algebras, with Lemma 4.1(i) and §5 as attribution for the simple blocks. |
| [Finding](#finding) | [Linnell](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) | Ore conditions, sidedness, common denominators and inversion for ordinary group algebras. |
| [Finding](#finding) | [C646 v1](../../claims/Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) | Finite coset avoidance and simultaneous (5) with nonvanishing after multiplication by the lifted idempotent. |
| [Finding](#finding) | [C646 v1 hierarchy](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Amenability and induction through directed unions and finite or abelian quotients. |
| [Finding](#finding) | [C660 v1](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence for the augmentation ideal of a finite p-group. |
| [Finding](#finding) | [Jaikin-Zapirain and López-Álvarez](../../literature/pdf/JL20--arxiv-v1.pdf#page=20) | Corollary 5.2 and Theorem 5.8, with rank conventions, (1), Propositions 1.4 and 1.6 as comparisons. |
| [Finding](#finding) | [C591 v2](../../claims/Yin_C_A0591_v2.md#injectivity-over-a-locally-p-indicable-subgroup) | Finite column descent through a locally p-indicable normal subgroup. |
| [Finding](#finding) | [C604 v1](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Adjoint-closed overring, logarithmic bound and divided lifts at height one. |
| [Finding](#finding) | [C604 v1 idempotents](../../claims/Yin_C_A0604_v1.md#finite-subgroups-and-idempotents) | Pivot defect and finite coset coordinates, before the use of local finiteness. |
| [Finding](#finding) | [C587 v1](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Passage from the prime field to all fields of that characteristic. |
| [Finding](#finding) | [Webb](../../literature/pdf/Web16--author.pdf#page=98) | Attribution for the finite algebra, pairing and idempotent lifts at the passages identified above. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=461) | General Artinian structure by the opposite ring, IX §§3–4. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace, logarithm and the single-group stable finiteness implication only. |

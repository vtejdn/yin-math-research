---
author: Yin
---

# Finite-dimensional weights, maximal ideals and the exceptional circle points

## Finding

At 2026-12-16T14:08 UTC I independently reviewed the [initial proposal of C790](../../claims/Yin_C_A0790_v1.md#decision-initial) for Yin, Git blob 8792e9138cc8d653da22a49fe34f25d3ada73cac.
I worked in a separate agent context and took no part in the proof's development.
I received the fixed proposal and review scope without development discussions, defenses or prior findings.
I checked the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract), the whole argument, the example and the necessary mathematical inputs before consulting the assessments and reviews of those inputs.

**The proof establishes parts 1–4 under their respective hypotheses and the comparison example.**
In particular, finite \(N\) gives full measure and equality of the rank closures.
The tests using an isolated point and arc endpoints give equality of the actual rings at their stated scopes.
The example explains why full measure alone cannot settle closedness by the given support argument.
It supplies no counterexample for a canonical group trace, and the general deletion question stays open.

### The common subgroup and the quotient

If a point has \(B+1\) distinct translates, intersecting the pullbacks of disjoint clopens around them gives a nonzero projection \(p\).
Orthogonality of its translates gives \(pg_i^{-1}g_jp=0\) for \(i\ne j\).
The superdiagonal sum therefore has nonzero \(B\)-th power \(g_1pg_{B+1}^{-1}\), contradicting the scalar bound.
The Boolean points distinguish projections, and the orbit actions have only finitely many possible kernels since \(G\) has a finite generating set.
Their intersection \(H\) is normal and contains \(\Delta\) by commutativity.
Conjugation permutes the generating Fourier supports, so \(A\) is normal.

For a finite-index subgroup \(J\) with \(\Delta\le J\le H\), the finite conjugacy subgroup is exactly \(\Delta\), since each \(G\)-orbit is a finite union of translates of a \(J\)-orbit.
Square summability forces central projections of \(R_J\) into \(M_\Delta\).
Conversely [C399 v4 with R341](Yin_R_A0341_v4.md#finite-index-in-both-directions) gives \(R_G\cap U_J=R_J\) without a rank denominator assumption.
Thus the projections in \(\mathscr B\) belong to \(R_J\), where they are central by construction.
Coset rewriting gives finite generation, and inclusion gives \(\iota(R_J)\le B\), as required by [C420 with R362](Yin_R_A0362_v1.md#central-rank-tests) and [C788 with R740](Yin_R_A0740_v1.md#finding).

For normal \(J\) in this range, an invariant clopen separating two finite orbits is obtained by saturating a clopen containing the first orbit and missing the second.
Compactness gives surjectivity of restriction and the common trace gives its measure formula.
In the direct coset expansion of \(b\) an invariant projection kills \(b\) exactly when it kills all its coefficients.
C420 puts the two sides of (6) in the invariant Boolean algebra, so this annihilator test proves equality there.
Conjugating the coefficients shows that ideal inclusion descends.
If no point over \(x\) is below a specified \(v\) over \(y\), the finite intersection of the separating supports contains \(v\) and misses the fiber over \(x\).
C788 realizes it by one element of \(D_J\), which by (6) contradicts \(P^G_x\subseteq P^G_y\).
An inclusion within a finite orbit cannot be strict, since conjugation preserves it through the return to the starting point.
The lifting, uniqueness over a maximal ideal and extension of every proper ideal to a maximal one give both directions of (2).
The radical test of C788 now applies coefficient by coefficient, giving (7), and its full measure criterion transfers \(L=E\) in both directions.

### Weights and open supports

The [amplification in C412 with R354](Yin_R_A0354_v1.md#fourier-coefficients-and-the-finite-index-conclusion) works for every finite-dimensional unitary representation by diagonal conjugation.
Here \(A\) itself is abelian, so diagonalization on \(A\) needs no restriction on the torsion action.
Both signs of a weight occur by complex conjugation and sums occur by tensor products.
Consequently diagonal entries of the twist preserve \(\mathscr B\) in both directions.
Invariance under \(H\) before and after translation forces the phases at \(a\) and \(hah^{-1}\) to agree on each generating support.
It follows that \(H\) preserves each weight space and centralizes \(A\) when \(N=1\).

For a square matrix over \(D_H\) invertible over \(U_H\), each initial set of columns has invertible Gram matrix over \(U_H\).
Properness identifies the kernels and finite trace turns injectivity into invertibility.
The scalar Schur pivots of [C132 with R166](Yin_R_A0166_v1.md#maximal-rank-fibers) thus put the inverse over the actual division closure.
Twisting on a weight space therefore maps \(D_H\) into matrices over \(D_H\).
For \(b\in D_H\) with both supports \(e\), the initial projection of the twist is \((\theta_\chi e)I_l\).
Let \(w\) be the first column of the twisted matrix.
Restricting the matrix kernel to the first coordinate gives the kernel projection \(1-\theta_\chi e\) of \(w\), hence also of \(w^*w\).
This proves invariance of \(\mathscr S_H\), hence of the inclusion relation and maximality.

Any nonzero \(\ell(a)\) for a homomorphism \(\ell:H\to\mathbb Z\) and a generating frequency \(a\) would yield uncountably many coefficients in a countable family of projections by twisting by \(s\ell\).
The free coordinates of \(H_{\mathrm{ab}}\) therefore vanish on \(A\).
The torsion subgroup of \(H_{\mathrm{ab}}\) has finite exponent \(c\), so taking the determinant on the weight space of dimension \(l\) gives \(cl\chi=0\) on all of \(A\).

The [pencil recursion in C131 v2](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) preserves actual invertibility at every inverse gate.
Eliminating \(Q\) in the border gives \(0-\alpha Q^{-1}(-\beta)=b\).
This yields \(j+r(b)\) by rank additivity on every central cut, and the strict threshold at \(j\) detects \(z_H(b)\).
The spectral partition in C420 puts the resulting central rank in \(M_A\).
The two expectations in the proof first average the Fourier coefficients over each finite conjugacy class, killing infinite classes, then retain those indexed by \(A\).
They send the increasing positive polynomials to continuous functions increasing everywhere by full Haar support.
Normality gives the asserted supremum almost everywhere, even when \(M_A\) is noncentral.
Its strict superlevel is open.
Every open representative lies in the complement of the support of \((1-e)m\), where the complementary measure vanishes by second countability.
This proves maximality of \(U_e\), including the empty and full cases.

### Maximality almost everywhere

Finite intersections of projections selected by a point have positive trace, giving compatible coordinates by compactness.
Selection of \(1-e\) forces every such coordinate into \(Z_e\).
The countable Boolean algebra permits simultaneous removal of all null exceptions in (10).
For a fixed maximal point and one compatible coordinate \(s\), all translates of every radical support are absent there.
Since \(U_{\theta_\chi e}=U_e-\chi\) as actual open sets, \(s+\overline W\) misses all these open representatives.

For finite \(N\), each nonempty restriction coset has a finite character sum as indicator in \(\mathbb CN\), central in \(M_H\) by \(\mathscr P_H=\mathscr B\).
Both complementary supports occur, forcing comparable points to select the same coset.
A countable \(W_0\) suffices because \(A\) is countable.
Fourier coefficients of an invariant indicator on a coset, extended by zero, vanish off \(N\), proving ergodicity there.
Every relatively open neighborhood meeting \(C\cap Z_e\) meets it in positive measure by the support definition and openness of \(C\).
Saturating these intersections for a countable base gives (11) for all supports at once.

For \(x_t\preceq y\) and compatible \(s\) for \(y\), absence of a translated support passes from \(x_t\) to \(y\).
Thus \(s-t\) sends the dense set in (11) into \(C\cap Z_e\).
The image of that whole closed set lies in it by continuity and equals it by compactness, equal measure and full support of the restricted measure.
Taking complements in \(C\) gives the reverse implication for all support values, hence equality of ideals.
Extension to a maximal ideal proves maximality of \(x_t\).
C788 and (2) give (3), and clopen covers of the countably many closed exceptional sets with total measure below \(\varepsilon\) leave a compact set for single-element matching.
Closedness is then equivalent to \(D_G=R_G\).

Either failure in part 2 forces \(N\) infinite.
For \(1\ne a\in N\), intersecting \(H\) with the core of \(C_G(a)\) preserves \(\Delta\) and finite index and makes \(a\) central.
The transfer above preserves the failure, and the identity coset in the induced representation of C412 proves invisibility in this subgroup as well.
Torsion-freeness gives infinite order.

### Recovering the frequencies and the exact index

When \(N=1\), the finite cyclic averages retain the chosen Fourier coefficient and eventually remove every other one.
Square summability gives convergence, and the uniform bounds after division by each fixed nonzero coefficient allow finite products by telescoping.
Complex conjugation gives the inverse frequencies, proving density in \(L^2(K,m)\).
On disagreement with the threshold projection the error is at least \(1/2\), so the rank error is at most four times the squared \(L^2\) error.
This puts every projection of \(M_A\) in \(E_H=L_H\).

On the fixed point set of \(g\notin H\) pulled back by (10), restriction of the difference between a function and its conjugate by \(g\) vanishes on this dense span.
The difference is continuous in \(L^2\), so the same holds for a character with frequency moved by \(g\).
For torsion-free \(G\) the ratio character has infinite-order frequency and Haar circle law, proving nullity of this fixed point set.
The finite quotient therefore acts freely almost everywhere.

Write \(k=[G:H]\), \(b=\iota(R_H)\).
For a nilpotent \(w\) of index \(b\) the clopen of \(z_H(w^{b-1})\) contains a point with free orbit.
A nonzero central subprojection \(p\) there with disjoint translates has \(pw^{b-1}\ne0\).
Compression by \(pg_i^{-1}\) and \(g_jp\) reads back the entries of the indicated matrix embedding.
The shift has \(k\)-th power \((pw)I_k\) and a surviving entry \(pw^{b-1}\) at power \(kb-1\).
This includes \(k=1\) and \(b=1\), using the corner identity at power zero.
Conversely, for a nilpotent of index \(r\) in \(M_k(R_H)\), choose a point detecting its \((r-1)\)-st power.
Equality of consecutive images there would persist to the zero image, so each decrease is strict.
Each drop is itself the point rank of a projection over \(R_H\), by nesting of the range projections.
C420 bounds it below by \(1/b\), giving \(r\le kb\) from initial rank \(k\).
The coset embedding proves (4a), and \(A\le Z(H)\) gives the divisibility and hence the singleton conclusion under the stated class size exclusion.

Finite ideal generators impose finitely many clopen vanishing conditions, isolating the unique maximal point over their ideal.
An isolated point of \(X_G\) lifts to a finite open orbit whose points are isolated.
Equal positive masses make the \(W_0\)-orbit of a lift finite.
Its clopen union has full measure by ergodicity and equals \(X_H\) by full support.
Thus \(n=\#X_H\) equally weighted atoms give \(n\operatorname{lcm}(1,\ldots,B)\) as a denominator over \(H\), and multiplying by \(k\) suffices over \(G\).
Full measure on the finite quotient implies \(Y_G=X_G\).
Since \(n!\chi\) fixes all the projections, each generating \(a\) satisfies \(a^{n!}\in N=1\), forcing \(A=1\) in the torsion-free case.

### The endpoint test

The coordinate of the infinite-order generator has Haar circle law.
After merging adjacent arcs the open representative is the interior of its closure, and a period would annihilate its generating Fourier support.
For \(w\ne v\) this excludes \(U+(w-v)\subseteq\overline U\), since openness would give containment in \(U\) and equal measure would give a period.
Density of \(W_h\) now permits a translate containing \(v\) with \(w\) outside its closure.
Compactness gives (12).
Coefficient conjugation reflects a real projection symbol, and all finite unions and intersections used here remain supports in the same circle algebra.

At an endpoint \(v\), choose \(\gamma\in W_h\) close to \(2v\) so that \(v'=\gamma-v\) is close to \(v\) on the occupied side.
The neighborhood \(V\) contains the short segment and lies inside the region with just one change of side.
Reflection about the midpoint therefore cuts out exactly the intervening open arc.
Its length is \(\pm(v'-v)\) modulo one, so (5) gives \(2v=\gamma-(v'-v)\in W_h\).
The resulting reflected supports cover the exterior near each endpoint, and (12) covers the remaining compact part with finitely many supports disjoint from \(U\).
Only finitely many endpoints can be missed.
Positive representatives of the complementary supports are units on their respective central cuts, so \(b(b+c)^{-1}=e\).
Finite Fourier support already suffices, and when all supports are recovered their complements exclude any strict inclusion of point ideals.
This proves the stated ring equality without assuming finite \(N\).
C399 (8) expresses the trace of a projection as a difference of group-ring nullities, so rational matrix ranks suffice for (5) when \(W_h\) contains the indicated torsion subgroup.

### The comparison algebra

The exponent on the circle is \(-1/(4\sin^2(\pi(t-q)))\), so the prescribed functions are bounded and real there.
Translation shifts their centers and reflection changes the center's sign and exchanges the two arcs.
Off the finitely many poles of the exponents, the cleared polynomial relation has convergent local power series.
A first nonzero Taylor term isolates a zero, so a relation on a positive-measure subset of an arc vanishes on a disk and then on the connected punctured plane by overlapping disks.
In the polynomial in the last exponential \(h_q\), the leading coefficient is analytic at \(\zeta_q\) and has finite vanishing order there by induction.
Along \(z=r\zeta_q\) the terms of smaller degree, after division by the highest power, decay faster than every positive power of \(r-1\).
This contradicts that finite order and proves independence.

On each interval after partitioning, surviving monomials remain distinct since at most one sign for each center can occur.
The supports are therefore precisely the finite unions of finite intersections of the generating arcs, realized by sums of squared products.
Inverting full-support denominators preserves the support description since invertibility of a fraction is tested on its numerator.
Minors thus give rational integrated ranks, while dyadics approaching \(1/3\) from below give arbitrarily small positive overlap.
On Boolean pieces the same numerator test allows piecewise relative inversion and forces every projection to be Boolean.
The generator supports supply the reverse inclusion in \(R'\).

For distinct compatible coordinates, separation with the second coordinate outside the closure works in either order.
At a coordinate off the endpoints every Boolean piece is locally constant.
The finite cover by ideal supports would make a sum of squared moduli a unit, proving extension to a point ideal and hence maximality off the endpoints.
The closed inclusion relation gives a countable union of compact sets for nonmaximality.
Full trace support gives density of the conull maximal set, so every nonzero member survives in a maximal quotient and the radical vanishes.
At \(1/3\) only \(I\) changes, from present to absent.
Thus right membership implies left membership for all division-closure supports.
The left point ideal lies strictly inside the right one, as witnessed by \(f_{0,+}\).
This excludes closedness and rules out \(1_I\) in \(D'\).
The length \(1/3\) lies outside the dyadic group.

For rank approximation the auxiliary positive function covers the complement of the open support \(V\) and vanishes on the chosen compact \(F\subseteq V\).
The corrected denominator is therefore invertible almost everywhere, and any disagreement with the scalar relative inverse is confined modulo null sets to \(V\setminus F\).
Scalar relative inversion preserves agreement on any measurable subset.
The rank closure is consequently closed under relative inversion and contains \(R'\), proving equality of the two rank closures.

### Sources and limits

I found the source evidence adequate for the uses above.
I checked and accepted the following statements at their indicated scopes without reauditing the original proofs.

* [Hungerford, Algebra, II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) in the retained Springer printing gives the decomposition of the finitely generated abelian group \(H_{\mathrm{ab}}\) into finite and infinite cyclic summands.
* [Deninger, arXiv v1, pp. 4–5](../../literature/pdf/Den09.pdf#page=4) applies to any discrete abelian group, including \(A\) with torsion.
  I checked [the convention used by C455](Yin_R_A0397_v1.md#source-completeness-and-limits) against the symbol of the image of the identity vector.
  For left translation this gives \(u_a\), whereas the source's right translation by \(a^{-1}\) gives its conjugate.
* [Anantharaman and Popa, author draft, pp. 139–140](../../literature/pdf/AP18.pdf#page=145), Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3 give normal trace-preserving expectation as orthogonal projection in the trace Hilbert space for both unital inclusions into \(M_H\).

I used the [JZ19 regularity conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for affiliated columns, matrix projections and relative inverses.
The [MSY23 sign correction](../literature/MSY23/Yin_U003.md#complete-division-closure-and-proposition-411) agrees with the negative lower left block here.
The original findings on [C131 v1](Yin_R_A0165_v1.md#group-algebra-criterion) and [v2](Yin_R_A0165_v2.md#division-closure-criterion) are self-reviews.
I checked the pencil recursion directly and compared the unrestricted equation with [R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits) and [JZ19, Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
Balancing generator differences and clearing both outer factors gives the sign \(sP_e b-aP_e t\) after negating the finite-rank tuple.
Conversely the two \(L^2\) legs of each finite-rank operator lie in the affiliated algebra, so cancellation of the given outer units gives the tensor equality for that same \(u\).
Thus deletion for every affiliated input is equivalent to \(D_G=R_G\) with precisely the Task's existential witnesses.
The [finite-conjugacy calculation of C399 with R341](Yin_R_A0341_v4.md#the-single-block-and-the-applications) uses the determinant over the center of each finitely generated subgroup of \(\Delta\).
For center index \(k\) it gives \(g^{k^2}=1\) on the derived subgroup, so torsion-freeness alone gives the required abelianness.
The [finite-level comparison in C718 with R669](Yin_R_A0669_v1.md#finding) concerns equation (2) there for commuting projections under the determinant assumption and supplies no premise here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0790_v1.md#statement) | All four parts, the distinct hypotheses on \(N\), torsion and traces, the comparison example and the conditional application to A0003. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0790_v1.md#argument) | Whole proof through (12), transfer to the normal core, recovery of projections, both index bounds, the endpoint criterion and every assertion about the circle algebra. |
| [Finding](#finding) | [Maximal ideals](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Boolean countability, simple fibers, realizable supports, maximality, uniqueness, radical, compact matching and the rank and actual closure criteria. |
| [Finding](#finding) | [Central ranks](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Boolean separation, central supports, spectral projections and pointwise rank gaps in all matrix sizes. |
| [Finding](#finding) | [Coset matrices](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Actual coset decompositions, intersections with subgroup affiliates and the index factor in the trace. |
| [Finding](#finding) | [Projection traces](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Formula (8) at the identity projection without any common denominator. |
| [Finding](#finding) | [Finite conjugacy subgroup](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Determinant on the central coset representation gives commutativity under torsion-freeness. |
| [Finding](#finding) | [Unitary twists](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Coset rewriting, diagonal conjugation and induction of representations at finite index. |
| [Finding](#finding) | [Gram elimination](../../claims/Yin_C_A0132_v1.md#argument) | Inversion in matrices over \(D_H\) of affiliated units. |
| [Finding](#finding) | [Pencils](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Scalar inverse gates and the signed Schur border. |
| [Finding](#finding) | [Fourier representation](../../claims/Yin_C_A0455_v1.md#projections-on-direct-powers) | Characters, trace and Haar law in the countable abelian setting. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the abelianization of the finite-index subgroup. |
| [Finding](#finding) | [Den09](../../literature/pdf/Den09.pdf#page=4) | Section 2, pp. 4–5, for the Fourier isomorphism and Haar trace with either translation convention. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=145) | Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3 for both expectations. |
| [Finding](#finding) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Detection of the regular closure with the same affiliated input and fraction witnesses. |
| [Finding](#finding) | [Finite levels](../../claims/Yin_C_A0718_v1.md#statement-at-one-level) | Equation (2) under the determinant and commutation hypotheses for comparison only. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_A0003_v3.md#contract) | Scope of the deletion criterion for every affiliated element of a finitely generated torsion-free group. |

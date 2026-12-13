---
author: Yin
---

# Independent review of finite Hankel reconstruction over a free quotient

## Finite reconstruction

At 2026-12-13T01:07 UTC I completed the mathematical review for Yin of the [working-tree candidate dated 2026-12-13T01:03](../../claims/Yin_C_A0406_v2.md#decision-finite-reconstruction).
I was a separate reviewing agent with no role in the development or repair of the proof.
I received the fixed candidate, review assignment and human objective without drafts, development discussion or author defenses.
I reconstructed the argument and reported my first findings before consulting prior review conclusions.
I then compared the unchanged inputs with the independent findings cited below at the scopes used here.

The [whole argument](../../claims/Yin_C_A0406_v2.md#argument) proves all four parts of the [statement](../../claims/Yin_C_A0406_v2.md#statement) with their respective hypotheses.
I found no unresolved mathematical dependency.
The uniform determining length, descent for an individual operator and the test after enlargement have distinct quantifiers.

### The two bounds on word length

In the right coordinates, deleting \(w\) from \(gw\) applies \(\alpha_w\) to the retained coordinate.
This changes \(\alpha_{(gw)^{-1}}(c_{gw})\) to \(\alpha_{g^{-1}}(c_{gw})\).
An incomplete cancellation against \(w^{-1}\) leaves the terminal letter rejected by \(H_s(T)\), where \(s\) begins \(w\).
Successive deletions give (5), including zero on a cancellation.
I checked the [earlier construction](../../claims/Yin_C_A0406_v1.md#deletion-of-a-terminal-word) with [R348 v1](Yin_R_A0348_v1.md#hankel-crossings).

For the finite block bounds, first increase the rows at fixed columns and compare initial projections, then increase the columns and compare final projections.
Polar decomposition and normality apply after every right central cut in \(Z\), giving the bound \(h\) per crossing.
The addition map from the direct sum therefore gives \(d_Z(\mathcal K)\le |S|h\).
This use of the earlier argument requires no comparison theorem giving an embedding from restricted central cuts.

For a matrix projection \(P\) over \(E\), each coordinate row has right support below \(P\) and its scalar range projection lies in \(E\).
A cut annihilating all these ranges annihilates \(P\).
This gives the same gap \(\delta\) in all matrix sizes, with the unnormalized diagonal sum.
For fixed \(j,r\), the two final projections \(Q_{j-1,r}\le Q_{j,r}\) lie over \(E\), so their difference is a projection there.
For each fixed column list the dimensions converge increasingly as the rows grow, by the intersection of the kernels.
The differences \(x_r\) of the two dimensions are uniformly bounded and converge strongly to \(a_j\).
Hence \(x_r^2\ge\delta x_r\) passes to the limit even though the differences need not increase.
Functional calculus gives (6).

On a cut killing \(a_j\), faithfulness identifies the two nested spaces.
Pointwise invariance of \(Z\) lets deletion preserve that cut, so (5) propagates the equality at every later step.
A nonzero \(s(a_{J+1})\) would then cost at least \((J+1)\delta>|S|h\) there.
Thus the columns through length \(J\) generate \(\mathcal K\) after closure.

For the row exhaustion of \(Y\), the initial projections are nested over \(E\) in the same finite domain.
Their dimension increments equal the decreases of the dimensions of \(\mathcal K\cap\ker D_{\le r}\), by polar decomposition on \(\mathcal K\).
Equality on a cut at step \(r\) makes the preceding kernel on that cut invariant under deletion, since deleting one letter sends the new kernel into the preceding one.
Every vector in the common kernel has zero identity coordinate, and successive deletions recover every word coordinate up to automorphisms.
Thus this kernel vanishes, also for the first step \(r=0\).
The same gap count starts at zero and ends at \(J-1\).
In particular \(L\) and \(Y\) have exactly the same kernel.
The unit in (1) gives \(\delta\le1\), so the nonempty basis and \(h\ge1\) guarantee \(J\ge1\).

### The actual inverse and the group test

The polar partial isometry \(W^*\) of \(Y\) now provides an embedding of \(\mathcal K\) by \(W\) into a sum with \(k\) copies of \(L^2(M)\) per nonempty word through length \(J\).
This establishes the full center rank hypothesis of the [bounded realization](../../claims/Yin_C_A0406_v1.md#the-inverse-and-convergence-in-the-actual-algebra).
Its pencil has an affiliated inverse by the \(L^2\) bound on powers of disjoint lengths and the resulting vanishing of the kernel projection.
The summability argument for the input column uses finite rank and boundedness of the crossings.

Write \(p=WW^*\) and \(R=D_{\le J-1}\).
In finite matrices \(L=(RW^*)D\), so
\[
 L D^{-1}W V_w=R V_w,\qquad
 L^{[-1]}L=p,\qquad pD^{-1}W V_w=D^{-1}W V_w.
\]
Thus the [change of coordinates](../../claims/Yin_C_A0406_v1.md#descent-by-a-finite-rectangular-block) needs no scalar trace gap once these two finite lists are known.
The bounded transition is conjugated with \(D^{-1}\) on the left and \(\alpha_s(D)\) on the right, since \(u_sD=\alpha_s(D)u_s\).
Its new blocks are \(D^{-1}WV_{sw}\) or zero by (5), exactly (7).
This proves (8) by induction and \(Cb_w=J_1^*V_w\).
The longest possible input has length \((J-1)+(J+1)=2J\).
If \(Y=0\), (7) gives zero transitions and inputs and the identity pencil.
In general conjugation preserves the actual inverse, and the affiliated Gram elimination checked in R348 v1 places its entries in the indicated division closure.
No series estimate is needed after conjugation.
The finite formulas presume all the coefficient and crossing hypotheses.

I checked the [nilpotence theorem](../../claims/Yin_C_A0409_v1.md#statement) with [R351](Yin_R_A0351_v1.md#nilpotence-index) both for \(H\lhd G\) and for \(H\) itself.
The free quotient gives \(b=\iota(R_G)\), and \(B=b_H(H)\le b\) by subgroup inclusion.
For finite \(b\) the gap is \(1/b\) on the invariant center.
The spectral grid with denominator \(\operatorname{lcm}(1,\ldots,b)\) permits the [free quotient implication](../../claims/Yin_C_A0408_v1.md#a-free-quotient) checked in [R350](Yin_R_A0350_v1.md#simultaneous-ranks) when \(D_H=R_H\).
The right coset copies in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) preserve supports and relative inverses without a division-ring hypothesis, so \(R_H\subseteq R_G\).
Conversely \(R_G\) lies in the regular closure starting with \(M_H\) and the letters, giving the full center test and hence its restriction.
For affiliated \(T\) the coefficient hypothesis concerns \(Q_T\).
Regularity gives \(Q_T\) over \(R_G\) from membership, and \(T=(Q_T)_{21}(Q_T)_{11}^{-1}\) recovers membership since the first block is an affiliated unit.

### Central subprojections, monomials and the countable converse

For (9), a maximum length exists since the singleton \(p\) qualifies and \(B\) bounds all lengths.
The overlap construction of R351 uses elements of \(H\) here and preserves a nonzero part of the common central support at each step.
Since \(x_l\) factors through \(x_i\), the initial support \(q\) of \(x_l\) lies under that of \(x_i\).
Thus the final projections \(q_i\) of \(x_iq\) have common central support \(z_0(q)\), with \(q_1=q\le p\).
If \(e=\sum_i q_i<z_0(q)\), then \(1-e\) extends this family with the same first-projection constraint.
Consequently \(e=z_0(q)\) belongs to \(R_H\), and \(T_Z(e)=lT_Z(q)\le B T_Z(p)\).
This also works for \(l=1\).

For (10), orthogonality of final spaces gives the squared norm of a tail as the sum of the masses of the initial projections.
Their orthogonality gives strong convergence and initial projection equal to their sum.
For each proper prefix the remaining suffix indexes exactly one crossing column, with entry dimension the inverse-prefix translate of \(T_0(p_i)\).
The dimension of the closed sum of the coordinate ranges is at most their sum of dimensions, proving (11).
The full prefix supplies the initial projection and need not be counted in (11).

If \(B=\infty\), the meet at step \(i\) lies over \(R_H\) by regularity and has full central support since \(1-2\sum_{j<i}4^{-j}>1/3\).
A projection with arbitrarily small positive full center norm therefore has a nonzero product through some group element into that meet.
The final support lies in the meet and has dimension bounded by the chosen small projection, so both inequalities in (12) can be enforced.
The bound in (11) is at most \(\sum_{i\ge1}i4^{-i}=4/9\).
If (4) holds, all the indexed levels are disjoint, giving the bound one, and summability of the starting traces suffices to extract strict trace decay.
Only the trace inequality of (12) is needed in this case.

In either construction the trace after any index sums to at most one third of the trace at that index.
Hence the subsets give distinct initial traces.
For countable \(H\), the fixed group \(G\) is countable.
The [fixed-group argument](../../claims/Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) checked in [R201 v2](Yin_R_A0201_v2.md#all-real-nullities) covers complex coefficients even with torsion.
Closed rank sublevels and Noetherianity exclude strictly decreasing rank sequences at each fixed support and size, leaving a countable set of real ranks.
Formula (7) of C409 expresses each projection trace over \(R_G\) as a difference of such nullities.
Thus all but countably many subsets violate membership, proving \(2\Rightarrow3\).
For \(G=H\times\mathbb Z\), all the translates in one path coincide, \(b=B\), and the power construction uses only positive powers.

For uniform determination the full center bound implies the invariant center bound by restriction, so the first part applies when \(b<\infty\).
When \(B<\infty\) and \(b=\infty\), (9) transfers the zero infimum of invariant center norms to nonzero central projections of \(R_H\).
Equality \(f_n=f_{n-1}\) would imply invariance under every letter and its inverse, contradicting the chosen norm bound after expectation.
Write \(w=v_j t\).
A part of \(\alpha_{v_j^{-1}}(p)\) in \(f_{j-1}\) would translate by \(\alpha_{t^{-1}}\) into \(q f_{n-1}=0\), since \(|t|+j-1=n-1\).
The levels thus lie in disjoint successive differences, giving (11) at most one.
These monomials, or single terms of (12) if \(B=\infty\), agree with zero through any prescribed shorter length.

### Descent without a uniform bound

With \(B<\infty\), (6) on \(Z_0\) gives the multiplicity bound in (13).
Off \(\bigvee_s\alpha_s(d_j)\) each deletion uses only the cut where \(K_j\) already equals \(K_{j-1}\), proving the second part of (13).
If \(ed_j\ne0\) for a central projection \(e\in R_H\), the dimension limit detects a nonzero difference of finite row projections on \(e\).
That difference vanishes off \(d_j\) by equality of the restricted spaces there.
A nonzero coordinate range and (9) therefore yield a nonzero central subprojection in \(R_H\) under \(ed_j\).
This does not require \(d_j\in R_H\).

Failure to stabilize forces every \(d_j\ne0\).
Working backwards on disjoint intervals gives the paths in the proof, with inverse-prefix order because each new step acts on the left by the inverse of its letter.
Each level uses its own index in (13).
Any finite set of levels containing one ultrafilter has nonzero intersection, so at most \(L_0\) such levels can occur.
This uses only finite meets.
The bounded degree then forces unbounded distances across the paths.
Erasing loops up to a farthest vertex preserves the endpoints and leaves distinct vertices, hence reduced words of unbounded lengths.
Each surviving vertex retains a separate old level.
Finite Boolean separation and intersection of the inverse images at the start keep all new levels within those old levels, preserving the total multiplicity bound.

For a selected path of length \(n\), any subfamily of the remaining levels pulled back along its prefixes with nonzero common intersection has size at most \((n+1)L_0\), counting indices.
There is therefore a subfamily of maximum size whose intersection meets the starting projection, allowing the empty subfamily.
Its intersection there misses every unselected pullback.
Discarding the finitely many represented paths leaves unbounded lengths and makes the chosen levels disjoint from all later ones.
Iteration gives (4), including both endpoints.

Under condition 3, stabilization now holds for \(T\) and for \(T^*\) by the full center commutator test and invariance of \(R_H\) under the twists and adjoints.
The finitely many input cones give a bounded concatenation \(\mathcal V(T)\).
For nonempty indices \(\mathcal V(T)^*\) and \(\mathcal V(T^*)\) agree upon inversion of both indices since
\(\alpha_w\alpha_{w^{-1}g^{-1}}=\alpha_{g^{-1}}\), with the same concatenation condition.
Deleting the identity row preserves dense generation by the images of the finite column list for \(T^*\).
Restoring the identity column of \(\mathcal V(T)^*\) adds one block.
Orthogonal complements therefore identify the full kernel of \(\mathcal V(T)\) with that of a finite row restriction, also on the domain of \(Y\).
This is exactly what (7) requires.
Thus \(3\Rightarrow1\Rightarrow2\) holds without countability.

### Finite conjugacy classes and amenability

I checked [the determinant argument](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) with [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks).
For a finitely generated subgroup of \(\Delta\) with center of index \(k\), its commutators have \(k\)-th powers in the center and hence trivial \(k^2\)-th powers by the determinant.
Torsion generators give finite determinant image and a finitely generated torsion center, so the subgroup is finite.
This part uses no bound on finite subgroup orders.
Including all conjugates of finitely many elements of \(P\) thus gives a finite normal subgroup.

If the points in \(r_K\) had bounded orbit sizes, the intersection of the kernels of their orbit actions would have finite index, since only finitely many labeled actions of bounded size occur on a finite generating set.
This subgroup fixes all points there and hence every Boolean projection below \(r_K\).
Finite normal supports allow spectral decomposition inside \(r_K(Z_0\cap\mathbb CP)\), so the entire corner is fixed.
The coefficient of \(\alpha_g(t)\) in \(r_K C_{\alpha_g(t)}\) is positive.
Equality with \(r_K C_t\) therefore places \(\alpha_g(t)\) in the class of some \(kt\) by normality of \(K\).
The full orbit of each class would have size bounded by \(|K|\) times the subgroup index, forcing finite permutation image by the same finite generation argument.

For infinite image, \(K'\) contains the translates of \(K\) needed to put every inverse-prefix point of the chosen segment in \(r_K\).
The chosen starting point has orbit size greater than \(|U_{n-1}|\), ensuring distance at least \(n\) to some vertex, and the fixed trivial point lies outside this orbit.
Finite separation gives disjoint levels missing that point.
An averaging projection for a larger finite normal subgroup containing their supports multiplies them by their trivial character values, all zero.
This yields (4) by iteration.

For amenable \(H\), the finite-vector density checked in R351 gives \(0\ne w\in\mathbb CH\) with \(ew=w\).
Class averaging is the orthogonal projection onto conjugation-invariant vectors, so \(a=T_0(ww^*)\) has finite support in \(\Delta\), positive trace and \(ea=a\).
The quotient \(L/(L\cap P)\) is abelian by the commutator calculation and torsion-free since any element with a power of finite order has finite order.
The separating homomorphism exists also by embedding this finitely generated quotient in its rational vector space, choosing a rational linear functional avoiding the finitely many difference hyperplanes and clearing denominators on generators.
The zero quotient allows \(\lambda=0\).

The twists preserve the trace and the center of \(M_L\).
The constant Laurent coefficient retains exactly the support in \(P\), hence is positive by subgroup expectation, conjugation invariant in \(H\) and supported on a finite normal subgroup.
Its support projection \(q\) belongs to \(Z_0\cap\mathbb CP\) by finite-dimensional functional calculus.
The only contribution to the trace paired with \(1-q\) is constant, since \(q\) is supported on \(P\).
Positivity thus gives \(s(a(z))\le q\).
The deficits commute in \(Z(M_L)\) and have equal trace.
A common subprojection of \(d+1\) deficits kills the polynomial at those distinct parameters, hence kills every coefficient by interpolation after shifting the powers.
It lies under \(q\) and kills \(a_0\), forcing zero.
For any \(r\) distinct parameters the sum of the corresponding deficits is bounded by \(d\), so their common trace is at most \(d/r\), also covering \(d=0\).
Thus \(q=s(a)\le e\).

When \(B<\infty\) and \(b=\infty\), these \(q\) can have arbitrarily small invariant center norm by (9).
A permutation image of size \(l\) gives at most \(l\) translates since the coefficients are constant on classes.
Their nonzero invariant join would have norm at most \(l\|T_Z(q)\|\), a contradiction.
Together with the countable converse and the finite \(b\) test this proves the stated equivalence for countable amenable kernels at each fixed action.

### The fixed auxiliary group

Each finite subgroup \(A_0\le A\) has its character projections in \(\mathbb CA_0\).
Splitting into these summands identifies the regular closure with a finite product of copies of \(R_L\), since relative inverses are coordinatewise and the diagonal copy and character projections generate the product.
The directed union contains the group ring and is closed under relative inverses, so the scalar index is unchanged for \(L\times A\).
With \(L=G\), C409 therefore gives the same \(b\) for the enlarged pair and proves sufficiency.

In the infinite case the factors \(r_i\) are disjoint nonzero projections fixed by the letters.
They separate the initial and final families and multiply the individual bounds (11) by \(r_i\), giving the bound one for the entire sum.
The Fourier coefficient at \((1,a_i)\) in the \(w_i\)-block is \(-2^{-i}\tau(p_i)\ne0\).
No finite subgroup of \(A\) contains all these generators.
An affiliated element coming from a single finite subgroup and bounded in the larger algebra is already bounded on the subgroup copy by restriction, so it cannot have this Fourier support.
This excludes membership without any trace countability argument.

### Source coverage and limits

I found adequate evidence for the stated source uses.
I checked the [JZ19 journal inspection, Sections 3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for supports and relative inverses.
Positive definiteness is inherited from the tracial affiliated algebra, so matrix regularity applies to \(E\), with rectangles handled by adjoining zero blocks.
I relied on [R350's primary-source checks](Yin_R_A0350_v1.md#source-completeness-and-limits) for general tracial affiliated operations, expectations, diagonal normalization and extension of filters.
The Boolean argument here needs only unions of chains of proper filters and maximality, which forces a choice of one projection from every complementary pair.
The [BR10 inspection](../literature/BR10/Yin_U001.md#exact-input) concerns scalar formal series on a finite alphabet and supplies motivation only.
I used these recorded inspections without a new audit of the original external proofs.

No conclusion here supplies a uniform tail test without the all-word hypotheses, deduces (4) from \(B<\infty,\ b=\infty\) for general nonamenable kernels or proves the converse on every uncountable original group.
The result leaves [universal integrality](../../tasks/Yin_T_A0001_v1.md#contract) and [complete deletion under torsion-freeness alone](../../tasks/Yin_T_A0003_v3.md#contract) unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finite reconstruction](#finite-reconstruction) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finite reconstruction](#finite-reconstruction) | [Statement](../../claims/Yin_C_A0406_v2.md#statement) | All four assertions, including the two centers, coefficient and graph restrictions, each action and cardinality, and the enlarged group. |
| [Finite reconstruction](#finite-reconstruction) | [Argument](../../claims/Yin_C_A0406_v2.md#argument) | Whole proof (1)–(13), reconstruction and inverse, monomials, countable obstruction, disjoint paths, adjoint, finite conjugacy, amenability and auxiliary factor. |
| [Finite reconstruction](#finite-reconstruction) | [Crossing criterion](../../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Polar dimensions, module columns, adjoints, bounded realization, change of coordinates, Gram elimination and graph recovery. |
| [Finite reconstruction](#finite-reconstruction) | [Relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, matrices, support projections and closure by relative inverses. |
| [Finite reconstruction](#finite-reconstruction) | [Free quotient](../../claims/Yin_C_A0408_v1.md#decision-reviewed-simultaneous-ranks) | Trace pairings and transfer of equality of closures under the invariant grid. |
| [Finite reconstruction](#finite-reconstruction) | [Nilpotence indices](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Gaps and infima on both centers, overlap and chains, dimension differences, free quotient equality and amenable finite vectors. |
| [Finite reconstruction](#finite-reconstruction) | [Countability](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Fixed countable group and all finite complex group-ring matrices. |
| [Finite reconstruction](#finite-reconstruction) | [Finite conjugacy](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Local determinant and center argument independent of a common denominator. |
| [Finite reconstruction](#finite-reconstruction) | [Subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Coset copies, boundedness, supports and actual inverses. |
| [Finite reconstruction](#finite-reconstruction) | [Formal residuals](../literature/BR10/Yin_U001.md#exact-input) | Scalar finite-alphabet motivation only. |

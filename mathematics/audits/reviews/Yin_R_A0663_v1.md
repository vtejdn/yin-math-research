---
author: Yin
---

# Independent review of height approximation and measurable lines

## Finding

At 2026-12-16T00:25 UTC I completed my review of the [initial C712 v1](../../claims/Yin_C_A0712_v1.md#decision-initial) for Yin at Git blob `8d952faa213ab02eeb19ee8271363c24e8c7fc6a`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input, scope and instructions without drafts, development dialogue, defenses or prior verdicts on C712.
I formed my initial findings from the Claim, the three relevant contracts, the necessary mathematical arguments and primary passages before consulting the earlier independent findings on those inputs.

**The argument proves parts 1–3 and (2).**
It also proves the higher rank conclusion under (11).
It uses the integral determinant bound on the original discrete group with zero omitted and the sum trace on matrices.
The torsion-free abelian subgroup may have any cardinality, the ambient group may have torsion and the conjugation-stable coefficient field may have infinite algebraic degree over \(\mathbb Q\).
The graph assertion includes unbounded affiliated functions.
The proof gives no unconditional higher rank statement or extension to arbitrary complex coefficients.
It does not settle direct products, the modular or converse questions, hyperlinearity implying the determinant bound, or deletion of local commutation in the complex division closure criterion.
I made no Task completion assessment.

### Invariant approximation

The kernel of the difference of two projections splits into their common kernel and common range by taking the common projected vector and its residual.
This gives the stated rank distance by the dimension formula.
The rank estimates for products, relative inverses and supports in [C417 as checked in R359](Yin_R_A0359_v1.md#rank-limits-and-extrema) use the inherited involution and apply unchanged over the conjugation-stable subfields here.
In particular left supports of matrix approximants approximate projections.
For a fixed finite tuple, every monotone net of projections converges in the sum of rank distances to its componentwise limit by normality.
Thus finite lattice stability of the closure suffices for arbitrary joins and meets.

By [C516 as checked in R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons), projecting a finite graph system onto the output coordinates realizes the affiliated image.
These images are the full modules of their supports by relative inversion.
Consequently equating or summing the selected variables gives the meet or join even for nonclosed Hilbert space images.
The finite coefficients of any such system over \(kG\) fit in one number field containing \(i\).
The evaluation matrix on a power basis identifies the rationalized image with all the embedded images together.
The missing members of conjugate pairs are recovered by conjugation in the group basis.
This proves presentation independence and preservation of both lattice operations without transporting adjoints through arbitrary embeddings.

The height in [C676, part 2, checked in R627](Yin_R_A0627_v1.md#finding) therefore gives a finite nonnegative submodular function on the initial tuples, invariant under the simultaneous group translations.
The neighborhood infima give a lower semicontinuous function since nearby centers have sufficiently small balls inside any specified ball.
For finite values, two sequences approaching their respective infima have converging joins and meets.
Lower semicontinuity and the inequality for the original sequences give submodularity, which holds trivially when the right side is infinite.
The argument needs no equality of the relaxed height with the original height on finite systems.

In (3), restriction of scalars as in [C710, checked in R661](Yin_R_A0661_v1.md#the-restricted-determinant) makes the test matrix integral.
The \(d\) copies cost at most \(dH_L(Z)\) before evaluation.
If the evaluation and inverse norms are bounded by \(M\ge1\), the two changes of metric cost at most \(4sld\log M\) in total by singular value comparison on the restricted domain and target.
Pairing the conjugates halves this loss and the height cost, independently of both the presenting equations and the test coefficients.
For the limit at fixed \(T,d\), bounded norm and vanishing rank of the differences give vanishing trace \(2\)-norm.
Thus the squared absolute values have converging polynomial traces and hence converging continuous spectral integrals on a common compact interval.
For a cutoff \(b>0\) the trace of \(\log\max(|T^\sigma P|,e^{-b})\) plus \(b\) times the kernel dimension converges since rank also converges.
These bounds decrease to the omitted-zero logarithm as \(b\) increases.
The resulting upper semicontinuity preserves the lower bound in (3), including when a restriction has kernel.

The dimension of the intersection with \(W\) is supermodular because joining two such intersections gives a subspace of the intersection with the join.
Thus (5) is submodular as well as lower semicontinuous and has finite infimum.
After subtracting this infimum, nonnegativity bounds the loss of each finite join by the sum of losses.
The tail joins for losses below \(2^{-j}\) have losses at most \(2^{1-j}\), so their decreasing limit minimizes (5).
Joining all minimizers gives the largest one.
The simultaneous translations by \(J\) preserve (5) in both directions and hence fix this tuple.
Comparison with the chosen finite system proves (4) for large \(M\) with finite relaxed height.

### The three polynomial tests

For (7), the normalized evaluation of each listed monomial is bounded by one, so the operator norm is at most \(\sqrt N\).
The power basis yields a full lattice in real dimension \(2sN\) by [C352 and R242](Yin_R_A0242_v1.md#regular-ranks-across-number-field-embeddings).
The unitary change at the given embedding preserves volume.
Since the factor \(e^{-\lambda at}\) occurs only at this embedding, the logarithmic gain over covolume is at least
\[
  2N(\eta-\lambda)at-O(sN\log(2N))-N\log c,
\]
which is eventually positive for each fixed field, also for \(s=1\).
In a lattice difference the enlarged directions contribute at most \(e^{-\lambda at}/(4\sqrt N)\) to the weighted norm and the remaining directions at most \(e^{-\lambda at}/4\).
The coefficient sums are at most \(e^{(1-\lambda)at}/4\) and \(1/4\) at the distinguished and other embeddings respectively.
The nonzero lattice vector gives a nonzero polynomial by distinctness.
Applying \(\log x\le x-1\) after dividing the weighted squared modulus by its mean on \(\nu|_S/m\) gives (8), with a zero mean giving minus infinity directly.
Removing the weight costs \(3at\,\nu(E)\le3at\,\mu(E)\).

I checked the compact localization in C710 against [R661](Yin_R_A0661_v1.md#volume-and-localization) and the Fourier reduction in C552 against [R495](Yin_R_A0495_v1.md#reduction-and-prescribed-characters).
Countably many frequencies suffice for the bounded graph entries and indicators, and the graph entries recover \(f\) almost everywhere.
On finite tori successive one-variable root bounds give full support of each nonzero Laurent polynomial.
The fixed filters and multipliers cost only a linear margin in a box of radius \(t^2\), including the singleton box in rank zero.
The concentration form on \(n\) monomials is a contraction of trace \(b_j n\), giving at least \(b_jn/2\) directions with eigenvalue at least \(b_j/2\).
The filter on these directions gives the ratio \(3^{-p}\) outside the neighborhood.

For test 1 this yields the fraction \(b/4\) and exponent \(-3\log 3\) per unit \(t\) off the exceptional set up to \(o(1)\).
For test 2 a simple root contour gives the local geometric expansion on a neighborhood after removing the leading coefficient and discriminant zeros.
One measurable agreement of positive measure suffices, including for a constant equation, with no restriction on the other fibers.
The coefficient of \(Y\) in \((Y-B_t)w_0\) equals \(w_0\), so the coefficient norm is at least \(\|w_0\|_2\) and the dimension fraction \(b/8\) is available.
The exterior exponent is at most \(C-(C+5)\log 3+o(1)\) after normalization.
The local approximation and the exceptional weight both give exponent at most \(-3+o(1)\).

In test 3 the reversed inverse has coefficient sum at most \(M_0^t\binom{t}{l_0}\), also when \(c_j=0\).
The normalized monomials of degree at most \(t-l_0\) still have modulus at most one with that degree bound in the denominator.
Thus the exterior exponent for both evaluations is at most
\[
  -10a\log3+\tfrac12\log(1+M_0)+2\log2+\log M_0+o(1).
\]
On \(K_j\) it is at most \(-10a+2\log2+\log M_0+o(1)\).
Both are below \(-3a\) eventually with the stated choice of \(a\).
For \(h_0\) sets, the restrictions to the disjoint neighborhoods times the auxiliary circle are orthogonal, and the sum of discarded norms is at most \(\sqrt{h_0} e^{-3at}\) times the square root of the sum of squared norms.
The list is fixed before \(t\) grows, so the sum map is injective and its dimension lower bound divided by \(N\) tends to \(3/16\).
Thus \(1/16\) works independently of \(a\), and the exceptional weight absorbs \(\sqrt N\) in every test.

### Faithfulness, lines and coefficient descent

If (2) fails, the complement \(S\) of the missed set has intermediate measure since \(\nu_p\le\mu\) and \(\tau(p)>0\).
The trace norm of the projection difference is at most its rank, giving the two mass estimates for \(u\).
Commutation lets one integrate against \(\nu_u\), and full support of the nonzero scalar polynomial removes any kernel within \(u\).
The coefficient of \(t\) in the upper bound is at most \(-\lambda\alpha+(1+\lambda)\epsilon+3\mu(E)<0\).
The test matrices at the other embeddings are contractions, contradicting (3) with one copy as \(t\to\infty\).

For a line the projection onto the largest admissible subspace commutes with diagonal \(A\) by invariance of the family in both directions.
Compressing by a measurable spanning column gives a scalar projection since \(P_W\le V\).
Each entry of \(P_W\) commutes with the column entries in \(M_A\), giving \(P_W=pV\) and recovering \(p\) by the diagonal sum.
Applying (2) to \(p\) and then to the nonzero support of the selected diagonal entry gives rank one almost everywhere and a denominator nonzero almost everywhere.
Relative inversion gives \(pf\) for each ratio.
For any such \(p,f\) the column with entries \(p,pf\) has support \(pP_f\), also for unbounded \(f\).
The support of \(pP(f)\) for \(P\in kA[Y]\) is \(p1_{\{P(f)\ne0\}}\).
Applying (2) to \(p\) or this support proves the zero dichotomy.
After clearing denominators the evaluation ring is a domain, so a minimal relation is irreducible and separable in characteristic zero.
Outside \(F_k\) the test polynomial therefore has full support at \(f\), by the degree bound one in the algebraic case and transcendence otherwise.

The eight support ranks total at most \(8\epsilon\).
The dimension formula gives (9) without assuming \(p\) commutes with \(e\).
Killing the difference on both sides by \(q\) yields a common reducing summand \(qP_f\) before taking copies.
The test matrix respects this decomposition since its entries lie in \(M_A\).
Pointwise elimination before column normalization gives pivots \(-1\) and final coefficient \(P(f)\), including the empty elimination for \(d=1\).
Restoring the \(d\) column factors gives determinant \(\pm\Phi_d(P)\) on the bounded normalized columns.
The sum trace on the compression integrates the fiber logarithm against \(\nu_q\) by truncation, with no separate integrability assumption on \(\log(1+|f|^2)\).
On the remainder, the last row has image dimension at most \(\tau(r)\).
The spectral space above \(2\) is disjoint from its kernel because the other rows together have norm at most \(\sqrt2\).
This gives (10) with a single loss \(\tau(r)at\) in addition to the rank bound times \(\log 2\).
At the other embeddings the test matrices have norm at most two.
The coefficient multiplying \(-at\) satisfies
\[
 m\lambda-3\mu(E)-16\epsilon
 \ge \lambda\alpha-3\mu(E)-(8\lambda+16)\epsilon
 >\lambda\alpha/2 .
\]
For \(d=1\) this suffices directly.
For \(d=t\) one can fix \(\epsilon,Y,L\) first, then choose \(a\) to dominate \(C_Y+2s\log2\) after multiplication by \(\lambda\alpha/2\).
Only then are the sets and frequencies fixed and the limit taken.

For descent the rank of the row on each approximating column image equals the decrease in kernel dimension on appending that row to the output variables of its finite system.
Each comparison involves only finitely many algebraic coefficients, so C352 applies with the system over \(KG\) fixed.
Passing to the limit preserves the rank equality for each automorphism separately.
Full support of the transformed denominator and (2) give equality of the quotients.
On one fixed finite basis, clearing negative exponents and reducing with monic denominator forces all coefficients to be fixed, including for the pair \(0,1\).
The embedding extension argument works for infinite algebraic \(K\) as well.
The spanning column gives its projection over \(F_K\) by conjugation stability.
Taking \(p=1\) and using full support of every nonzero denominator in \(KA\) gives both inclusions in (1).

### Expected supports in every size

A projection over \(M_A\) contains \(W\) precisely when compression of \(\mathbb E_A P_W\) by its complement vanishes, by positivity and trace faithfulness.
Thus the expected support is minimal, proving part 3 including \(W=0\).
Under (11) the largest admissible subspace below \(V_0\) is fixed by the centralizer.
Its Fourier coefficients vanish on infinite conjugacy orbits by square summability, so the subgroup expectation onto \(M_B\) fixes each entry.
Part 2 applies with subgroup \(B\) in the same \(G\).
Also \(A_0\subseteq B\) since the centralizer fixes \(A_0\) pointwise.
Clearing a common denominator preserves the closure of the image by dense range.
After applying the complementary subgroup projection, distinct right cosets have disjoint Fourier supports.
Hence the coefficient columns have exactly the same containing subgroup projections as \(Z\), and \(W\le Z\le V_0\) identifies their least one with \(V_0\).
Independent columns over the fraction field remain independent almost everywhere by the minor test, and the Gram inverse gives the asserted rational projection.

In (12), \(J/\sqrt m\) is an isometry.
The expectation onto \(A_0\) factors through \(A\) and the latter expectation is bimodular over \(M_A\).
Character averaging retains precisely the frequencies in \(A_0\).
The inner products of the twisted columns are the character sums over the quotient times the identity, so the ranges are orthogonal for distinct characters.
The support of the average is therefore the sum of their support projections.
Compression by \(J\) leaves only the trivial character and gives \(m^2s(D)/m\), including \(m=1\).
This yields the projection over \(F_K\).

### Source coverage

I found no unresolved substantive input or outstanding identification of a known result.
For C516, C552 and C676 I recovered the candidate hashes in R459, R495 and R627 by restoring the initial selector and omitting the later decision with LF endings.
For C352 and C417 I checked the actual arguments against their version and section bindings.
For C710 I verified the used passages directly against R661, including the clarified coefficient order and [the actual root calculation in C698](../../claims/Yin_C_A0698_v1.md#functions-permitting-the-approximation).
I used earlier findings only for the unchanged inputs described above.
I relied on [the JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for matrix regularity, [R495](Yin_R_A0495_v1.md#source-coverage) for Fourier duality and [R649](Yin_R_A0649_v1.md#source-coverage) for the Fejér kernels and the counting and weighted contour formulas.
The local estimates use only unit mass and concentration of the kernels and circles enclosing one simple root without boundary zeros.

I checked the following primary statements and accept them at the indicated scope without a full review of the external proofs.

* [Vaughan, The Geometry of Numbers, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) gives the nonzero lattice difference for the measurable product of disks of volume strictly exceeding the covolume.
* [Hungerford, Algebra, III.6.14, p. 164](../../literature/pdf/Hun74.pdf#page=190) gives unique factorization over \(k\) in finitely many variables.
  [Theorem V.3.8, p. 260](../../literature/pdf/Hun74.pdf#page=286) extends the isomorphism taking a coefficient to a conjugate over \(K\) by taking splitting fields of all positive-degree polynomials over the corresponding simple extensions.
* [Anantharaman and Popa, author draft, Theorem 7.2.8 and Example 7.2.9, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) cover the affiliated operations and measurable model.
  [Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3, pp. 139–140](../../literature/pdf/AP18.pdf#page=145) give the faithful tracial expectation as the restriction of orthogonal projection in \(L^2\).
  The tower identity follows by nesting these projections, and normalizing each finite matrix trace by its size leaves the expectation unchanged.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0712_v1.md#decision-initial) | Fixed proposal and inputs at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0712_v1.md#statement) | All quantifiers, parts 1–3, (1)–(2) and conditional higher rank scope. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_A0712_v1.md#approximating-invariant-subspaces) | Entire argument for (3)–(5), tuple closure, semicontinuity and exact invariance. |
| [Finding](#finding) | [Polynomials](../../claims/Yin_C_A0712_v1.md#polynomials-with-controlled-coefficients) | Equations (6)–(8), all tests, uniformity and normalized evaluation. |
| [Finding](#finding) | [Faithfulness](../../claims/Yin_C_A0712_v1.md#faithfulness-on-a-commuting-projection) | Proof of (2) for commuting projections in the rank closure. |
| [Finding](#finding) | [Lines](../../claims/Yin_C_A0712_v1.md#a-measurable-line) | Whole argument including (9)–(10), polynomial zeros, field descent and expected supports. |
| [Finding](#finding) | [Higher rank](../../claims/Yin_C_A0712_v1.md#an-additional-condition-for-arbitrary-size) | Equations (11)–(12), orbit supports and the finite-index normalization. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Part 2, submodularity and group translations. |
| [Finding](#finding) | [C710](../../claims/Yin_C_A0710_v1.md#statement) | The single-group setting and precise coefficient restrictions. |
| [Finding](#finding) | [C710 lower bound](../../claims/Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) | Restriction of scalars, metric costs and graph elimination. |
| [Finding](#finding) | [C710 localization](../../claims/Yin_C_A0710_v1.md#the-volume-estimate) | Disk differences, compact filters, concentration and margins. |
| [Finding](#finding) | [C710 tests](../../claims/Yin_C_A0710_v1.md#exclusion-of-projections-and-nonrational-functions) | Scalar, rectangle and local algebraic estimates only. |
| [Finding](#finding) | [C710 fields](../../claims/Yin_C_A0710_v1.md#changing-the-coefficient-field) | Normalized reduced quotients and extension of embeddings. |
| [Finding](#finding) | [C710 scope](../../claims/Yin_C_A0710_v1.md#scope) | Lattice, filter and contour attribution. |
| [Finding](#finding) | [C417 operations](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, support approximation and arbitrary joins. |
| [Finding](#finding) | [C417 extrema](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Supermodularity of intersection dimension and tail joins. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite presentations and affiliated images. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Torsion-free abelian Fourier model, countable reduction and full support. |
| [Finding](#finding) | [C352](../../claims/Yin_C_A0352_v1.md#statement) | Rank invariance at embeddings of algebraic coefficients. |
| [Finding](#finding) | [C352 lattice](../../claims/Yin_C_A0352_v1.md#varying-the-archimedean-sizes) | Power basis and conjugate pairs. |
| [Finding](#finding) | [Vaughan](../../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for (7). |
| [Finding](#finding) | [Hungerford on factorization](../../literature/pdf/Hun74.pdf#page=190) | Theorem III.6.14 for the normalized quotient. |
| [Finding](#finding) | [Hungerford on fields](../../literature/pdf/Hun74.pdf#page=286) | Theorem V.3.8 for extension of embeddings. |
| [Finding](#finding) | [Affiliated operations](../../literature/pdf/AP18.pdf#page=111) | Theorem 7.2.8 and Example 7.2.9. |
| [Finding](#finding) | [Expectations](../../literature/pdf/AP18.pdf#page=145) | Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3. |
| [Finding](#finding) | [Expectations in the tracial case](../../literature/pdf/AP18.pdf#page=146) | Orthogonal projection, faithfulness and the tower identity for (12). |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Single-group determinant convention and limits of the application. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Comparison with the hyperlinear question only. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Comparison with the complex division closure criterion only. |

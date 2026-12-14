---
author: Yin
---

# Independent review of integral detection and cyclic projections in the rational rank closure

## Finding

At 2026-12-14T02:37 UTC I independently reviewed the [C546 v1 candidate](../../claims/Yin_C_A0546_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in the proof development or repairs.
I received the locator, hash, scope and instructions without proposer dialogue, defenses or prior verdicts.
I formed my first findings from the candidate, the two Task contracts, the mathematical inputs and their source evidence before consulting earlier project reviews.
The following unfiltered Git blob hashes identify the open inputs as inspected.

| Candidate | Unfiltered Git blob |
| --- | --- |
| [C546](../../claims/Yin_C_A0546_v1.md#decision-initial) | `b5506da56c7f24fdbdfcf3c18bc203a3a1bf9cc7` |
| [C545](../../claims/Yin_C_A0545_v1.md#decision-initial) | `e7db77868a296658cf8497f30da2d02e1adade8d` |
| [C543](../../claims/Yin_C_A0543_v1.md#decision-initial) | `527782443f134c42ef8bb89c8191cd8a8740b962` |
| [C542](../../claims/Yin_C_A0542_v1.md#decision-initial) | `da99a241cbe24e18d94a40a01e5afb92ae2acb9a` |

**Mathematical finding.**
The whole argument establishes the equivalence of (1)–(3) separately for both classes and all the conditional conclusions about the two matrices and the regular approximants.
I checked the necessary parts of C545, C543 and C542 directly below.
The argument supplies no witness to (1), no decision on deletion in [A0003](../../tasks/Yin_T_A0003_v3.md#contract) and no integral counterexample or complexity bound in [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### The central coefficient and the five tests

In C545, removing the right support of the coordinate row leaves exactly the previous subspace with that coordinate zero.
The final remainder is zero.
The polar isometry of each row intertwines the two actions of \(h\) since the row does, so the support pairings telescope to (4) there.
All projections used in this reduction stay in the original closure, including over \(\mathbb Q\).

For the two scalar projections commuting with the abelian edge, apply [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) to the rows \(1-ep,1-eq\) for each edge projection \(e\).
On any trial edge projection \(v\) the restricted rows are projections since \(v\) commutes with both rows.
The quantity to maximize is the integral against \(v\) of \(e(\mathbb E_B(p)+\mathbb E_B(q))-1\).
Its maximum is the integral of the positive part, giving the conditional meet formula after testing all \(e\).
By normal form, an alternating product of vertex elements each outside the edge subgroup cannot belong to it, so its edge expectation vanishes.
The two embeddings of the edge are injective by infinite order, and their shared generator \(z\) commutes with both vertices.
The conditional expectations are \(f_i(w)\) and \(f_i(w\lambda)\) because \(h_2=bz\).
At frequency \(j\ne0\) the product of the two translated level indicators contributes \(\lvert\widehat d_{i,t}(j)\rvert^2\) by the change of variable \(w\lambda\).
The complement in the second vertex supplies the minus sign.
Cauchy–Schwarz in the level parameter and then in the \(n\) coordinates gives C545 (1) with denominator \(n\), without torsion assumptions.

For torsion-free groups this transfer proves that scalar center-valued traces imply vanishing on commuting projections.
Conversely a finite class gives one diagonal block per left coset of the centralizer, hence the class sum equals the centralizer pairing and includes the class size factor when expressed via central expectation.
The coset representation scales ranks by the index and preserves relative inverses, and infinite classes have zero central coefficients by square summability.
Under vanishing, the largest optimizer in C417 for the abelian cut is fixed by conjugation by the subgroup.
Thus the meet is the product, and the sum of the diagonal subgroup expectations is constant by vanishing of every nonidentity Fourier coefficient, giving objective zero.
The endpoints are immediate.
Testing the resulting inequality on a projection in the intersection forces trace zero or one, giving the field by relative inversion.
The integer support test also excludes such nontrivial projections.
Conversely the join of all copies of a matrix projection is invariant under permutations of the copies.
Every reduced word off the edge has infinite orbit, so this join belongs to the edge algebra and is the support of the expectation by faithfulness.
Over the asserted commutative field its matrix trace is an integer by diagonalization of the idempotent.

For the converse from the cyclic field test, disjoint copies realize doubling clipped at one by joins and doubling minus one clipped at zero by meets.
This yields all the dyadic cuts in C545 (7) by repeated joins, since the expectations increase to the desired indicator.
A projection with projection-valued expectation equals that expectation by equality of the squared \(L^2\) norms.
The joins converge in rank by normality, and thresholds decreasing to \(t\) give the strict cut at \(t\), with the empty event at one.
Each operation works over \(\mathbb Q\) too.
A nonzero commuting coefficient gives a nonconstant scalar expectation and hence a nontrivial cyclic cut.
This completes the five equivalences used here.

### Returning to integral coefficients

After the central transfer, taking left supports of matrix approximants is legitimate by C417 (8).
Replacing \(P\) by \(P'\) changes the pairing by at most \(\operatorname{rk}(P-P')\), since a projection difference has norm at most one and the multiplier is unitary.
The labels in one finite expression and the central element generate the required finitely generated support group.
Convolution on right cosets preserves traces, relative inverses and spectral measures at every inclusion.

For (5), let \(D\) select the input coordinates and \(P_C:=\pi_{\ker C}\).
The right support of \(DP_C\) is \(P_C-\pi_{\ker C_0}\).
Its left support is \(\pi_{\ker B}\), since the affiliated image is the entire kernel module by the graph equations of C502.
The equation \(y=A^*z\) puts \(y\) on the initial support and \(A^*(Ay-x)=0\) prescribes its image there, even when \(z\) is nonunique.
The polar isometry therefore equates the two supported traces with the central multiplier.
This uses no closed Hilbert space image assumption.
Applying (5) to the complementary projection retains a nonzero term.

On each of the two central cuts, the evaluation maps at \(m\) and \(m-d\) points compare the same multiplication map with the sum of the evaluated ranks and with \((m-d)(r-\epsilon)\), respectively.
The open set of near-maximizers supplies distinct points by lower semicontinuity.
Thus every finite sum of deficits is at most \(dr\), also for a list of length at most \(d\) by the trivial bound.
This includes constant matrices and zero cuts.
The two suprema occur together outside a countable set, so a maximizer of the total rank realizes both.
Haar integration in the new cyclic factor gives equality of the cut kernel traces, one fixed cut at a time.
Uniform simple approximation then gives (6) since all projection traces are bounded by the input size.

In the other case the strict positive deficit makes the sublevel finite.
I checked the field assertion of C502 against the free rows, tensor difference and alternating tensor in C497.
Polynomial linearization preserves rank deficits, and a rational strict threshold separates the finite exceptional list from all lower nullities.
The free rows and columns cut out that list using only fixed free cyclic factors.
The two tensor kernel projections are available by matrix regularity.
C497 (6) recovers the polynomial of distinct eigenvalues, and a nonzero alternating tensor entry recovers its scalar ratios after summing sufficiently many free conjugates of the squared modulus.
The inverse rational substitution after removing any zero root thus gives precisely the simple roots required here.
No centrality is needed in these auxiliary groups.

The two kernels in (7) constrain separate tensor factors.
Their meet has the product projection, and the two traces paired with \(u^{-1}\) and \(u\) are conjugates.
The coefficient realization occurs on a separate direct factor, leaving \((u,u^{-1})\) central of infinite order.
The companion matrix has simple spectrum, and the invertible change on inputs maps the kernel onto the direct sum of the specialized kernels.
Its polar isometry on that subspace preserves the central pairing, so (8) contains the strictly positive term at \(x_0\).
The auxiliary factor contributes trace one.
Applying (5) again leaves at least one nonzero pairing.

The fields obtained by retaining the other real parameters and \(\mathrm i\) are conjugation-stable.
Rational functions of the removed parameter admit representatives with denominators nonzero at the actual value, including in algebraic extensions.
The last step uses linear representatives over \(\mathbb Q\) at \(\mathrm i\).
Clearing denominators preserves kernels, and extra zero columns have zero pairing since the central unitary is a nonidentity group element.
All finite products and free cyclic extensions preserve finite generation and preserve torsion-freeness when required.

### The shear and the measurable indicators

For (2) to (3), the scalar decomposition works on the rational kernel projection, and integration of the strict cuts of \(f\) supplies one with nonzero first coefficient.
The countable amalgam in C545 (7) embeds in its shift extension, generated by one vertex and the shift.
A finite-order element projects trivially to the acting infinite cyclic group and thus lies in a finite subamalgam.
Cyclic reduction there puts torsion in a conjugate of a vertex, since powers of a cyclically reduced alternating word of length at least two stay reduced.
The same reasoning applies to the shear amalgam.
The map \(u\mapsto uz,\ z\mapsto z\) is an automorphism of the free abelian edge of rank two.
It preserves the central generator \(z\), and both finitely generated vertices embed.

For the generated sigma algebra, finite Boolean operations on commuting indicators and rank convergence of increasing unions give every indicator modulo null sets.
For (9) the shear averages of a monomial of nonzero \(w\)-degree have squared \(L^2\) norm \(1/N\) by orthogonality.
The contractions thus converge on all of \(L^2\) to integration in \(w\).
This gives measurability of each \(H^{(1)}_k\), with no rank convergence of these averages required.
The summability of \(a_j\) justifies all subsequent geometric averages by domination.
For \(\lambda\) of infinite order only equal indices survive in the recurrence, giving the powers \(a_j^r\) simultaneously for countably many \(k,r\).

The interpolating factor of \(q_r\) is fixed and bounded on \([0,b]\), and \((x/b)^r\le x/b\) there.
Every coefficient \(a_j>b\) is annihilated, so dominated convergence isolates the finite set of indices at level \(b\) after subtracting the possible constant.
Symmetry and \(a_1>0\) ensure that \(S\) contains \(\pm1\) and \(\pm M\).
In the last average \(Mi=j\) therefore leaves exactly the two terms \(\lambda,\lambda^{-1}\), also when \(M=1\).
An invariant Borel representative descends through the real part via the upper semicircle.
All real or complex coefficients in this measurability proof occur before taking indicators and need no realization in the rational ring.

Group-basis conjugation preserves the relative inverse equations and the rank metric.
It sends a character polynomial \(F(\lambda)\) to \(\overline{F(\overline\lambda)}\), hence acts that way on bounded measurable functions by the \(L^2\) isometry.
Thus (3) has its full converse.
The arcs of half-angle \(\pi r\) about one give every trace \(r\in[0,1]\), and the half-circle at \(r=1/2\) has coefficient \(1/\pi\).
The inclusion into the complex rank closure gives (1).

### The two logarithms

The acting group of C543 is finitely generated and torsion-free by its successive extensions.
Transitivity generates the restricted direct sum from the distinguished site, giving the same required group properties for \(W\) in the appropriate class.
The two cyclic coordinates at each site embed as an actual subgroup.
In the regular representation, output row \(s\) reads site \(s^{-1}x\) and the input row for shift \(g\) is \(g^{-1}s\).
The identity vector gives the expected root diagonal summed over the six registers.
The first acting factor fixes \(x_*\), and the other two indicated orbits are disjoint by the permutation exponent with respective quotients \(\mathbb Z\) and \(B\) of C543.
Folding each independent circle coordinate by (10) gives independent uniform labels, with the two arrays independent of \(z\).
The scale and the ordered polynomial tests are invariant under conjugation of \(z\).
Consequently every selection function uses only events obtained from (3) by countable Boolean operations.
The two explicit monomials themselves are group elements.
This proves membership in \(E_{\mathbb Q}(W)\) for both matrices.

For each transcendental \(z\) the \(2^{k^2}\) distinct values exceed the number of boxes in C543.
The box diameter has logarithm at most \(-(\log 2)k^2/3+O(k+\log k)\) uniformly on the circle.
The signed digit array is fixed after selection, so the seven-product recursion needs at most \(k\) in absolute value at each integer leaf and \(O(\log k)\) gates there.
Including the powers on the inputs, the bound is \(O(k^{\log_2 7}\log k)\).
Separate copies per use give at most three terms per row and column, acyclic auxiliary equations and five matchings, including parallel edges.
On the input graph of the resulting block the norm of the outputs is at most \(\exp(-\gamma k^2)\) times the norm of the original \(k\) inputs.
This gives \(k\) small singular values, and elimination gives invertibility whenever the selected polynomial is nonzero at the explicit coordinate.

The bit layers of each permutation act on disjoint intervals with the same bit order.
Conjugating a unit horizontal translation by \(t^j\) gives the displacement \(2^j\).
The translated row tests in C543 implement the conjugated permutation on the entire horizontal space, so intermediate steps may leave their interval.
The layer cost \(2j+1\) gives \(T=O((1+\log N)^2)\).
The shift \(c\) commutes with \(a,t\) and reads the preceding time, while \(c^{-1}\) reads the following time.
The six equations thus require only the seven stated shifts.
At zero output they eliminate down to the selected block on each horizontal interval and the identity elsewhere.
Both fields are almost surely transcendental on every one of the countably many row cosets, giving injectivity for either monomial.

At fixed scale the start probabilities are \(1/(2N-1)\) and \(1/(2T-1)\), since ties have probability zero.
At a time start the sum over horizontal offsets is the ordinary trace of the small spectral block, at least \(k\).
The graph lift keeps the initial input, is bounded for that fixed scale and preserves dimension by its polar isometry.
Its range has zero intersection with the spectral space strictly above \(\exp(-\gamma k^2)\).
Including the scale probability therefore gives exactly the stated lower bound, with no division by six and no kernel mass.
Multiplying by \(\gamma k^2\) gives a lower bound proportional to \(2^{-l}k_l^{3-\log_2 7}/(\log k_l)^3\).
It tends to infinity for \(k_l=2^{l^2+l_0}\) since \(3-\log_2 7>0\), without adding contributions from overlapping spectral intervals.
The positive logarithmic part is finite by the common norm bound.

For the independent monomial the finite quotients preserve the fixed word and site tests because large odd primes detect each nonzero dyadic displacement and growing cyclic orders detect the finitely many nonzero exponents.
After a fixed scale truncation the Gram paths use only finitely many such tests, including adjoint paths.
The exact equalities of Haar laws thus give eventual equality of each fixed moment.
Removing the truncation costs at most a fixed path bound times the probability of reading a discarded scale, tending to zero.
In each finite action freeze the first field.
The remaining finite matrix has integer Laurent entries in independent variables.
For positive generic rank, a nonzero maximal minor bounds the product of positive singular values from below almost everywhere.
Successive circle integrations retain its leading coefficients down to a nonzero integer, giving a nonnegative mean logarithm.
Rank zero gives zero.
Averaging and dividing by the acting group order gives the finite root trace by invariance.
This checks the required part of C542 directly, without a stabilizer bound uniform in the finite models.
The decreasing majorants in C466 vanish at zero and converge to the logarithm elsewhere on the common Gram interval.
Each has nonnegative limiting trace, so decreasing convergence and division by two give \(\mathcal P_W(Y')\ge0\).

### The regular approximations

The finitely many signed functions are differences of two indicators each.
Approximating those indicators by projections keeps a common norm bound even without preserving commutation among approximants.
The rank of \(Y_j-Y\) dominates the trace of \(p_j\), since \(Y\) is injective on the kernel of \(Y_j\).
Adding \(p_j\) to the Gram matrix fills just that kernel.
The resulting positive injective \(B_j\) lie over \(R_{\mathbb Q}(W)\), and their rank errors relative to \(Y^*Y\) are at most three times the original errors.
The common norm bound and telescoping give convergence of all fixed moments.
For fixed \(\delta>0\), continuous approximation gives convergence of the traces of \(\log(B_j+\delta I)\), which dominate the omitted-zero logarithms by injectivity.
Decreasing \(\delta\) in the limit gives \(2\mathcal P_W(Y)=-\infty\), since \(Y\) is injective too.
For any single divergent \(B_j\), the output-coordinate comparison in C516 gives an integral matrix with divergent negative part on the same group.
Its graph equations can grow with \(j\), and the limit leaves open whether every individual logarithm is finite.

### Source coverage and limits

I found no missing substantive source input for C546.
I checked the following primary passages and accept the indicated results at their stated hypotheses.

* [DW13, arXiv v3, pp. 23–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), Proposition 3.7, Corollary 3.9, Example 3.11 and Remark 3.13(ii), give vertex injections and preservation of reduced edge sequences for the amalgams.
* [JZ19, journal pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), §§3.2–3.4 and Propositions 3.2 and 3.4, give the relative inverses and finite iteration.
  Positive definiteness passes to the subrings, so the matrix involution is proper.
  The arbitrary-group union on p. 479 agrees with finite expressions by the coset inclusions.
  I used the [AP18 affiliated algebra input](../literature/Miy26/Yin_U004.md#miy26-u004) and [R395](Yin_R_A0395_v1.md#affiliated-matrices-and-central-weights) for the general finite tracial operations.
* [BBL21, arXiv v2, pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6), Theorems 3.2 and 3.5(vii), apply in C7 at zero with the normalized trace, using the [recorded corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
  For full support alone C7 first enlarges both projections by the cut of the expected meet on \([0,t)\), giving a lower bound \(t/2\) and a trace error tending to zero.
  The shifted kernels contain the meet, so bimodularity and bounded invertibility force both shifts to vanish.
* [Luc22, arXiv v2, (1.2), p. 3](../../literature/pdf/Luc22.pdf#page=3) supplies the circle formula for nonzero Laurent polynomials.
  I used [Definitions 14.11 and 14.14, pp. 22–23](../../literature/pdf/Luc22.pdf#page=22) on nonnegative thresholds with the [kernel omitted](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
  Inversion in the group basis transports left translation to right translation by the inverse, preserving the root trace.

I compared the unchanged inputs with [R20 v13](Yin_R_A0020_v13.md#whole-finding), [R275](Yin_R_A0275_v1.md#actual-containment-and-noncommutative-induced-embeddings), [R304 v4](Yin_R_A0304_v4.md#every-finite-reduced-based-loop-survives-on-a-tail), [R359](Yin_R_A0359_v1.md#rank-limits-and-extrema) and [R393](Yin_R_A0393_v1.md#the-class-average-and-the-rank-closure) for the two-row, subgroup, normal form, rank and finite-index arguments.
For the scalar recovery I used [R445](Yin_R_A0445_v1.md#the-finite-rank-sublevels), [R439](Yin_R_A0439_v1.md#source-coverage-and-limits), [R395](Yin_R_A0395_v1.md#a-factor-without-eigenvalues) and the [CK14 free intersection formula](../literature/CK14/Yin_U001.md#ck14-u001) at their recorded scopes.
The direct power transfer in [C453](../../claims/Yin_C_A0453_v1.md#passing-from-integral-to-complex-center-valued-ranks) is a related route independent of the finite sublevel construction.
I checked the Fourier and logarithm inputs with [R409](Yin_R_A0409_v1.md#fourier-coordinates-trace-and-differentiation), [R410](Yin_R_A0410_v1.md#the-determinant-condition) and [R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons).
The local circuit and routing arguments have the attributions to Str69 §2 and Lei03 Lecture 17 §3, Theorem 4, checked in [R430](Yin_R_A0430_v1.md#source-coverage) and [R424](Yin_R_A0424_v1.md#source-coverage).
I did not re-audit the underlying external proofs.
This finding covers C545, C543 and C542 only as used here and makes no separate adoption or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0546_v1.md#decision-initial) | The dated open candidate and its declared support and dependencies at the hashes above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0546_v1.md#statement) | All three equivalent existence assertions in each class, the torsion-free characterization, every trace, both logarithms and the regular approximants. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0546_v1.md#argument) | Whole proof including (5)–(10), group enlargement, both coefficient cases, indicators, circuit adaptation, spectral bounds, finite models and limits. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#statement) | The central transfer for infinite order and equivalence of the five universal conditions in the torsion-free class. |
| [Finding](#finding) | [C545 scalar reduction](../../claims/Yin_C_A0545_v1.md#scalar-projections-with-the-same-summed-fourier-coefficients) | Support decomposition and telescoping of pairings, including over the rationals. |
| [Finding](#finding) | [C545 cyclic events](../../claims/Yin_C_A0545_v1.md#spectral-projections-from-disjoint-copies) | Clipping, disjoint joins, strict thresholds and rational rank limits. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | The two bounded rows with an arbitrary common expected support and maximization over the edge. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Finite conjugacy classes and the diagonal coset trace identity only. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Matrix supports, projection approximation, arbitrary joins and rational operations. |
| [Finding](#finding) | [C417 extremum](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Largest maximizing projection for the abelian cut. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Actual subgroup inclusion, trace, affiliated operations and spectral measures. |
| [Finding](#finding) | [C502 graphs](../../claims/Yin_C_A0502_v1.md#graphs-over-the-coefficient-field) | Graphs on affiliated columns, auxiliary kernel and simultaneous realization of scalars. |
| [Finding](#finding) | [C502 finite sets](../../claims/Yin_C_A0502_v1.md#finite-exceptional-sets-do-not-require-new-word-problems) | The simple-root polynomial of the sublevel in the field of the allowed finite constructions. |
| [Finding](#finding) | [C502 generic parameter](../../claims/Yin_C_A0502_v1.md#removing-one-scalar-at-a-time) | Fourier integration over a new cyclic factor, here after any one fixed central cut. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#detecting-distinct-eigenvalues-in-a-tensor-difference) | Distinct eigenvalues in (6) and use of their polynomial through C502. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | DW13 v3 normal form for the cyclic and rank-two edge embeddings. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site) | Independent Haar fields, shift orientation and regular sum trace. |
| [Finding](#finding) | [C543](../../claims/Yin_C_A0543_v1.md#statement) | Acting group, site and shift choices, alphabet and independent monomial. |
| [Finding](#finding) | [C543 construction](../../claims/Yin_C_A0543_v1.md#argument) | Selection, circuit, intervals, routing, register equations, injectivity, spectral trace and finite comparison with (10). |
| [Finding](#finding) | [C542 finite choice](../../claims/Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | Integer Laurent matrices with independent monomials in finite actions only. |
| [Finding](#finding) | [C488 interpolation](../../claims/Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Total rank loss, extended directly to both cuts in arbitrary degree. |
| [Finding](#finding) | [C488 circuit](../../claims/Yin_C_A0488_v1.md#computing-many-copies-of-one-integer-linear-form) | Seven products for a fixed signed digit matrix on the array of powers. |
| [Finding](#finding) | [C482 copies](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Acyclic elimination, size and five weighted permutations. |
| [Finding](#finding) | [C482 routing](../../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Binary routing and shared bit order. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing majorants on the fixed bounded Gram interval with value zero at zero. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | The negative tail comparison for a single matrix over the rational regular closure. |
| [Finding](#finding) | [Normal form](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | DW13 v3, pp. 23–25, vertex embedding and Britton reduction for two vertices. |
| [Finding](#finding) | [Regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal pp. 476–479, positive definiteness, matrix regularity, relative inversion and the finite construction. |
| [Finding](#finding) | [Free projections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) | BBL21 v2, pp. 6–8, meet and trace formulas under the bounded inverse hypothesis used in C7. |
| [Finding](#finding) | [Logarithm](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Luc22 v2, p. 3 and pp. 22–23, circle formula and omission of zero with sum trace. |

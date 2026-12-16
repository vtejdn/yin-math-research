---
author: Yin
---

# Independent review of rectangular monomials on rotations of a measurable graph

## Finding

At 2026-12-15T23:36 UTC I completed the mathematical check for Yin of the [initial C706 v1](../../claims/Yin_C_A0706_v1.md#decision-initial) dated 2026-12-15T23:19 UTC, Git blob `1df9d18c5219bfb780dcbe0651c51f59b2e32ac8`.
I worked as a separate reviewing agent with no role in developing or repairing the argument.
I received the fixed input and scope in isolation from development dialogue, drafts, proposer defenses and earlier review conclusions.
I formed and reported my first findings from the candidate, the two contracts, the necessary mathematical arguments and Hungerford's text before consulting independent findings on the inputs.
I then compared the earlier bindings and checked the sources identified below.

**Both assertions about (2) hold on one infinite subsequence under the field and transcendence hypotheses.**
The deductions (8), (9) and equality of the complex rank-closure filtrations hold under the additional interval hypothesis (6)–(7) and individual determinant class throughout all discrete groups.
The proof leaves the interval hypothesis open and uses torsion in the cost argument.
It gives no answer to individual finiteness or the general lower bounds in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), or to deletion of the local test for the division closure in [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).
I assessed neither Task for completion.

### Rotations and irreducible relations

Condition (1) gives \(n_i,d_i<q_i\) eventually, \(d_i\to\infty\), \(q_i/d_i>n_{i+1}\to\infty\) and \(\log(n_i d_i)=o(d_i)\).
In the example \(n_i d_i=q_i/8\) and \(d_{i+1}/d_i\) is one or two, giving the cross sum \(3q_i/8\) in both cases.
Thus \(c=1/8\) works.

I checked the extraction in [R491](Yin_R_A0491_v1.md#finding) and the matrix and subgroup operations of [R359](Yin_R_A0359_v1.md#rank-filtrations).
Finite joins of copies of the right support increase in rank to the permutation-invariant join.
Every reduced word off the edge has infinitely many translates by permutations, so square summability puts that join over the edge.
Faithfulness of the expectation identifies it with the support of the expected projection by testing domination by edge projections.
On the \(q\) roots the first \(q\) columns are invertible, so the common kernel is a line and the last diagonal entry of its projection is positive almost everywhere.
Dividing the last column by that entry gives a vector over the edge whose first \(q\) entries are the coefficients of \(-f\) and whose last entry is one.
The resulting rotations lie over the same \(H\) inside the final amalgam.
No displacement hypothesis from C548 is used.
The sufficient condition C694 (8) in [R645](Yin_R_A0645_v1.md#finding) kills the Fourier coefficients of each projection at all nonzero powers by applying the trace test to each such power.
This leaves only scalar projections and gives full support and an inverse for every nonzero member of the intersection.
Reduced powers of cyclically reduced words of length at least two stay reduced, so finite and countable amalgams preserve torsion-freeness when that class is used.

Rotations in the union permute the generators up to the scalar change of \(h\) and act on measurable functions modulo null sets.
The finite Fourier formula recovers each coefficient and proves independence of the \(q_i\) powers over \(F_i\).
A nonzero minor over this fixed field has an inverse as a measurable function and so is nonzero almost everywhere in the quotient coordinate.
The evaluation matrix of the powers with the normalization of (2) is unitary.
A common conull set suffices for countably many periods.

If dependence persists on a tail, an irreducible factor vanishing in \(F\) exists since \(F\) is a field.
Its \(Y\)-degree is positive by independence of the powers of \(h\).
It is therefore primitive over \(F_i[X]\) and irreducible over \(F_i(X)\) in \(Y\).
Divisibility over \(F_i(X)\) would imply divisibility over \(F_i[X]\) by clearing the denominator, since the irreducible factor is prime in \(F_i[X,Y]\) and cannot divide a nonzero polynomial in \(X\) alone.
In the coprime case \(B P_i=-C P_{i+1}\) forces \(P_i\) to divide \(C\), so both coefficients vanish under the stated degree bounds.
The determinant is then nonzero and has \(X\)-degree at most
\[
  \deg_Y(P_{i+1})\deg_X(P_i)+\deg_Y(P_i)\deg_X(P_{i+1})<q_i.
\]
At \(X=h\) the image is killed by evaluation at \(f\), a nonzero functional on the target because it takes one to one.
This contradicts independence over \(F_i\), even if leading coefficients disappear on evaluation.

The inclusions \(F_{i+1}\subseteq F_i\) carry the resulting divisibilities to \(F_j[X,Y]\) for fixed \(j\le i\).
The rotations commute, so each acts on \(F_j\).
The normalized translates of \(P_j\) on coefficients alone are irreducible, and distinct ones are nonassociate divisors of \(P_i\).
Their number is at most \(\deg_Y P_i<d_i\).
The stabilizer thus has order at least \(q_i/d_i\), forcing the bounded transform \(v/(1+|v|)\) of each coefficient \(v\) to have only frequency zero in \(h\).
This gives constant coefficients in the cyclic case and coefficients in \(U_N\) with the extra torus.
In the cyclic case transcendence rules out dependence on a tail.
The infinite set of independent indices is chosen before fixing any rate \(A\).

### Concentration and normalization

The disjoint compact sets can be taken from a finite partition into arcs of diameter below \(e^{-B}\), omitting preimages of measure zero.
Convolution on intermediate neighborhoods gives the required separation since the nonnegative kernel has mass one and the geometric sum gives \(O(1/N)\) away from one.
The number of sets and the degree \(D\) may depend on \(A\), and remain fixed along the subsequence for that rate.

In dimension \(L(d-r)\) the spectral part below \(b_j/2\) contributes at most half the trace \(b_j L(d-r)\) of the restricted form.
The complementary spectral space therefore has dimension at least \(b_jL(d-r)/2\) because the form is contractive.
The \(X\)-degrees after localization range from at least \(L-pD\) to at most \(2L-1+pD<n\), and the \(Y\)-degrees end at \(d-1\).
The bound on \(K_j\) gives the first inequality of (3).
Since \(|c_j|=1\), the absolute coefficients of the truncated inverse in \(Y\) sum to \(\binom{r+d-1}{d-1}\) for \(r\ge1\).
Truncation after each monomial shift is contractive and the product recovers \(w_j\) exactly below degree \(d\).

Off \(O_j\), combining \((1/4)^p\) with the inverse bound \((4/3)^p\) gives \(3^{-p}\).
The factor \(2^r\) and the inverse in (3) cost at most \(2^{3d}\).
This proves (4), which beats \(e^{-2Ad}\) eventually since \(p/d\to\infty\).
On \(K_j\) the factor in (5) has logarithm at most \((-B/2+2\log 2)d+o(d)\), strictly below \(-2Ad\) eventually.
For the fixed finite family the off-neighborhood errors sum to \(o(1)\) times the direct sum norm, by Cauchy–Schwarz.
The restricted summands are orthogonal, so the stated lower bound for \(\|u\|_2\) follows.
Each multiplication is injective on its own polynomial space.
The image thus has dimension at least \((3/4)(n/5)(d/2)/2=3nd/80\).

Averaging the root probability measure over \(\lambda\) gives Haar probability, so the exceptional fraction exceeds \(c/100\) on a set of measure at most \(1/10\).
On a good fiber the vanishing conditions leave at least \((3/80-1/100)cq>cq/50\) dimensions.
Every other evaluation of each summand obeys (4) or (5).
The factor \(q^{-1/2}\) in (2) cancels the square root of the number of roots in the pointwise bound, and the fixed summation cost is absorbed by \(e^{Ad}\).
Full column rank excludes zero from the singular count, including when \(nd=q\).
The subspace bound gives the count through the closed upper endpoint by finite-dimensional spectral comparison.
Only the counts need be measurable.
Using half the fibers gives \(cq/100\), so the normalized negative logarithmic integral is eventually at least \(Ac/100\) for each fixed \(A>0\).

### The interval cost

Individual finiteness throughout all groups gives C694 (8) because \(\int_{2^{-j}}^{2^{-j/2}} b_B(u)\,du/u\) tends to zero and dominates \(j(\log 2)b_B(2^{-j})/2\).
I checked the field and three-copy conclusions with [R650](Yin_R_A0650_v1.md#finding).
For a torsion-free abelian subgroup the field has integer matrix projection traces and the gap is one.
In particular C699 (3) provides an exact expression over \(k\) in the enlarged group.
The Cayley transform of a finite almost everywhere real function misses one almost everywhere, so its inverse transform recovers that function by actual division.
Rationality of both transforms would imply rationality of the original element.
The first conclusion of C698, checked in [R649](Yin_R_A0649_v1.md#finding), therefore gives transcendence for a nonrational transform on the cyclic subgroup.

The sum of the \(q\) translates reduces \(h\), and words on this corner reduce to sums of \(P_j h^l\).
By (6) their conditional traces are zero for \(l\ne0\) and \(1/q\) for \(l=0\).
These are the matrix traces with Haar wrap, including all nonzero multiples of \(q\).
The trace representation thus identifies the generated von Neumann algebra on this corner with the shift model and preserves the functional calculus.
On the \(d\) interval inputs the row is (2) after the change to normalized evaluation, and it vanishes on the complementary inputs.
The trace weight is \(q\operatorname{tr}P_0\ge\alpha\).
Replacing \(Q\) costs at most \(d\operatorname{rk}(Q'-Q)\) in row rank by subadditivity.
Intersecting the low singular space with the difference kernel and subtracting the changed zero atom costs at most twice this amount for positive counts.
Thus the remaining mass is at least \(\alpha c/100-2\alpha c/400=\alpha c/200\).

For all late indices \(d\ge2\) and the least power \(m\) of two above or equal to \(d\) satisfies \(d\le m<2d\).
The first coordinate in [R547](Yin_R_A0547_v1.md#finding) has \(m\) equal pieces of trace \(1/(2m)\) because the selected powers of the primitive root are distinct.
The backward shift sends \(E_j\) to \(E_{j-1}\) cyclically and kills the step landing at \(E_{d-1}\).
In the inverse on \(e\), a path ending at \(E_0\) of length \(0\le b<m\) starts at \(E_b\) and survives exactly for \(b<d\), also when \(d=m\).
No length \(m\) path survives.
All data operators commute with the auxiliary factor.
Consequently the surviving terms have the order \(f^b Q'\) and the unequal indices vanish in the product with the adjoint.
Polar decomposition and the independent trace give the multiplier \(1/(2m)\) on positive counts without requiring \(Q'\) to commute with \(f\).
The negative integral is at least \(Ad\,\alpha c/(400m)\ge A\alpha c/800\).

The selected group powers each give one label, and the finite systems for relative inverse gates in C698 (13) use only the fixed algebraic coefficients and a fixed number of variables.
The multiplication matrices over a common number field, the similarity to the conjugate systems and the common denominator give a fixed threshold dilation \(C_1\ge1\).
Integrating the comparison up to \(1/C_1\) loses at most the fixed input size times \(\log C_1\).
As checked in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding), bounded size and coefficient sum give a bounded number of circuit gates, so C482 (3) bounds the integral uniformly under the stated all-group hypothesis.
Taking \(A\) arbitrarily large contradicts this bound.

### Extra torus and common degree

I checked [R656](Yin_R_A0656_v1.md#finding) for both reductions in C705.
A failure over the complex rank closure would restrict to a finitely generated free abelian subgroup by (4), then give a failure over the actual regular closure over \(k\) by (1), with only finitely many extra circle variables.
Thus the proposed finite-rank test suffices for the first equality of (9), and C705 (2) then gives the second including its field of coefficients.
The trivial subgroup gives scalars in the intermediate test.

Fix one primitive direction of a positive finite rank subgroup.
In the preceding extraction the extra variable \(\theta\) is held fixed and the field is available on \(A\) in every enlarged group by C699.
The powers of \(h\) remain independent over functions of \(\theta,h^q\), and \(h\) is transcendental over \(F\cap U_N\) by the one-variable root bound at almost every \(\theta\).
The same determinant argument therefore gives either full rank along a common subsequence or a positive \(Y\)-degree relation over \(F\cap U_N\).

In the first case countably many periods allow the same conull set of \(\theta\) for the full-rank assertion.
For each fixed rate, the normalized conditional counts have lower limit at least \(c/100\) there.
Fatou gives a lower limit of at least \(c/100\) for the averages, hence the strictly smaller bound \(3c/400\) eventually.
The subgroup \(A\) embeds in \(J_i\times N\) by the chosen splitting.
The shift and the extra Haar coordinate are independent in that direct product, and the amalgam preserves their joint trace.
The exact expression for \(f\) stays fixed.
After (7) the count is at least \((3-2)\alpha c/400\), still sufficient for the preceding contradiction.

In the second case the minimal polynomial is separable in characteristic zero.
After denominators are cleared a nonzero coefficient of each of the leading coefficient and discriminant survives almost everywhere in \(\theta\) by full support in the field.
Only finitely many \(h\)-points on each such slice are excluded.
The measurable choice of local branches therefore admits the compact approximation in C698 with \(b\ge1/2\), including for a linear equation.
The estimates can depend on the slice.

I checked the rational equations and degree comparison with [R495](Yin_R_A0495_v1.md#finding).
The denominator evaluated at \(h\) is a unit, and a polynomial Bézout identity and full support of the leading coefficients keep the same reduced degree \(d_Q\le Q/2\) on almost every fiber.
For \(Q=2^{2^j}-1\) the next period is \(Q(Q+2)\).
If the adjacent sums of degrees are eventually below the smaller period, the cross product vanishes coefficientwise by independence of the powers over functions of \(\theta,h^Q\).
Uniqueness after monic normalization on a common conull set gives the same pair on a tail.
The bounded transforms of its coefficients have only frequency zero in \(h\), so the resulting bound on the slice degrees is uniform in \(\theta\) off a null set.

Otherwise \(l=d_Q\ge\sqrt Q/4\) infinitely often, since two consecutive smaller bounds would give a sum below \(Q\) for large \(Q\).
Taking the first \(l\) positions in each of \(\lfloor Q/(2l)\rfloor\) blocks gives proportion at least \(1/4\).
The two multiplied polynomials in a block have degree at most \(2l-1\) relative to its start.
Coprimality forces the input and output to be the reduced denominator and numerator times the same polynomial, which must be zero since one degree is \(l\).
This establishes the required injectivity without assuming irreducibility on the slices.

For each fixed \(M>0\), C698 (5) gives eventual normalized mass at least \((1/2)(1/4)/40=1/320\) up to \(Q^{-M}\) on almost every slice.
Fatou again gives the eventual averaged bound \(1/640\).
The orbit group times \(N\) adds the independent coordinate before amalgamation, preserving the selected positions and the fixed formulas in C698 (9)–(10).
The full orbit has weight at least \(1/2\), and the auxiliary corner has trace \(1/(2\log_2(Q+1))\).
With the exact expression for \(f\), the lower bound after (13) is therefore at least
\[
             \frac{M\log Q-\log C_1}{2560\log_2(Q+1)}
\]
for all sufficiently late selected periods.
Its limit for fixed \(M\) grows linearly in \(M\), contradicting the same uniform integral bound.
No choice of compact sets or analytic rates uniform over \(\theta\) is required.

The coordinate directions now suffice for [C419's second scalar fact](../../claims/Yin_C_A0419_v1.md#random-rows-and-rational-functions), checked with [R361](Yin_R_A0361_v1.md#divided-differences).
For degree bound \(m\), interpolation at \(2m+1\) common sample points forces the cross product of degree at most \(2m\) to vanish, and the polynomial zero-set bound extends agreement in the other variables.
This gives joint rationality.
For arbitrary torsion-free abelian \(A\), nonzero group-ring elements have full support by the same zero-set argument on their finitely generated support subgroup.
The fraction field of \(\mathbb C A\) inside \(U_A\) is rank closed since distinct elements have distance one.
Applying (9) also to the countable amalgam over \(A\) therefore supplies exactly C417 (2), giving equality of filtrations by its converse.

### Source coverage

I found no unresolved substantive source input.
For C482, C548, C552, C599, C694, C698, C699, C703 and C705 I reproduced the candidate hashes in the cited independent findings by restoring the initial decision selector, omitting the later assessment and using LF endings.
For C417 and C419 I compared the actual arguments with their version and section bindings.
I used these findings only on the unchanged inputs described above.
For normal forms, affiliated operations, the variational comparison and the branch integrals I used the [source checks of R649](Yin_R_A0649_v1.md#source-coverage) and [R650](Yin_R_A0650_v1.md#source-coverage-and-comparisons) at their recorded scopes.
I checked the following primary passages for statements, attribution and applicability without undertaking full audits of their proofs.

* In the retained Springer printing of [Hungerford, Algebra, III.6, pp. 161–164](../../literature/pdf/Hun74.pdf#page=187), Theorem 6.10(iii) applies to the positive-degree minimal polynomial with nonzero derivative.
  Lemmas 6.11–6.13 and Theorem 6.14 apply to \(F_i[X]\), its fraction field and the additional variable \(Y\).
  [C703](../../claims/Yin_C_A0703_v1.md#a-finitely-generated-subgroup-for-testing-factorization) and [R654](Yin_R_A0654_v1.md#finding) identify this reference for the analogous primitive polynomial calculation.
* For attribution, [Coste, October 2002, §1.4.3, pp. 21–22](../../literature/pdf/Cos00--october-2002.pdf#page=22), Proposition 1.19 at \(\ell=0\), gives the Sylvester determinant test for a common factor.
  Transposition and permutations of the monomial bases preserve its vanishing.
  C706 proves the needed comparison directly over \(F_i(X)\) and bounds the degree before specialization.
* [Tao, Notes 2, Exercise 26](../../literature/pdf/Tao09/fourier-transform-20090406.html) gives the Fejér kernel in sine form on the probability circle.
  The geometric sum yields exactly this formula and supplies the estimate on indicators away from their boundaries.
* In [Tao, An Introduction to Measure Theory, author's preliminary version, p. 39](../../literature/pdf/Tao11--author-preliminary.pdf#page=55), Exercise 1.2.15 gives inner regularity in a real coordinate on the circle.
  [Theorem 1.7.15 and Corollary 1.7.17, pp. 200–202](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) apply to nonnegative counts and null sets on products of finite Haar spaces using Borel representatives.
  [Corollary 1.4.47, p. 110](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) applies to both sequences of nonnegative measurable conditional averages.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0706_v1.md#decision-initial) | Fixed input at the stated blob and all selected mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0706_v1.md#statement) | All field and period hypotheses, the common subsequence, both assertions, the logarithmic limit and conditional deductions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0706_v1.md#argument) | Whole proof including the rotations, divisibility, constants, subspaces and positive counts in (1)–(5). |
| [Finding](#finding) | [Cost](../../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection) | Equations (6)–(8), rank perturbation, auxiliary factor, power row, uniform cost and torsion boundary. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_A0706_v1.md#conditional-descent-for-torsion-free-abelian-subgroups) | Equation (9), both alternatives, slice averages, degree uniformity, coefficients and complex filtrations. |
| [Finding](#finding) | [C548](../../claims/Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Extraction by the last column of the complementary projection with the supplied field hypothesis. |
| [Finding](#finding) | [C694](../../claims/Yin_C_A0694_v1.md#statement) | Fourier vanishing under (8) in both classes. |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#statement) | Fields, trace gap and the first inclusion in (3). |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14 for unique factorization, primitive polynomials and passage to the fraction field. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#statement) | Part 1 for the cyclic unitary, unrestricted intervals, approximation, count and fixed-cost arguments through (13). |
| [Finding](#finding) | [C599](../../claims/Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | First coordinate, primitive roots, trace and nilpotent shift of (5). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#statement) | Equation (3) at bounded circuit size over all groups. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#directional-rationality) | Rational equations over the period subgroup, normalized comparison, coordinate directions and interpolation. |
| [Finding](#finding) | [C552 on the intrinsic field](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Equality of the subgroup rank closure with its fraction field. |
| [Finding](#finding) | [C705](../../claims/Yin_C_A0705_v1.md#statement) | Equivalence (2) and passage to actual regular expressions over algebraic coefficients. |
| [Finding](#finding) | [C705 on support](../../claims/Yin_C_A0705_v1.md#a-uniform-support-bound) | Finite generation in (4) and the final reduction. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Part 1, the converse from the intersection in the countable amalgam. |
| [Finding](#finding) | [C419](../../claims/Yin_C_A0419_v1.md#random-rows-and-rational-functions) | Second scalar fact on separate rationality. |
| [Finding](#finding) | [C703](../../claims/Yin_C_A0703_v1.md#a-finitely-generated-subgroup-for-testing-factorization) | Factorization reference only. |
| [Finding](#finding) | [R649](Yin_R_A0649_v1.md#source-coverage) | Kernel attribution and previously inspected source interfaces. |
| [Finding](#finding) | [Coste](../../literature/pdf/Cos00--october-2002.pdf#page=22) | Attribution for the resultant determinant test. |
| [Finding](#finding) | [Tao on Fourier series](../../literature/pdf/Tao09/fourier-transform-20090406.html) | Exercise 26 for kernel normalization. |
| [Finding](#finding) | [Tao on integration](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) | Fatou's lemma for both lower limits. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Individual omitted-zero premise and comparison of scope only. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Comparison with the division closure criterion only. |

---
author: Yin
---

# Independent review of algebraic matrix tests with one extra group coefficient

## Finding

At 2026-12-14T11:02 UTC I independently reviewed for Yin the entire [C596 v1 candidate](../../claims/Yin_C_A0596_v1.md#decision-initial) of 2026-12-14T10:55 UTC at unfiltered Git blob `2f474e6fa694f0f12d0597ee7a700e2af6ddfec1`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the locator, hash and scope without the proposer's dialogue, defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and source evidence before consulting the supporting project reviews and R508 as a format example.

The proof establishes (1)–(6) at the stated scopes, including the quantifier over all algebraic matrix tests, the two distinct regular closures and the distinction between the two kinds of complex parameters.
The group trace is canonical throughout this construction.
The divergent pencil still uses the additional infinitely supported coefficient, so this finding leaves the integral group-ring questions of A0006 open.

### Earlier shifts and the sufficient condition

For (6) I used the divergent choice of increments and widths in C593 v1 at unfiltered Git blob `c79ea5b608291248611ceeac1f7c3c86f554e7e1`.
At zero perturbation the odd path has one free coordinate vector in dimension \(M\), by alternation along the path.
For \(h\ge2\) each arm has even length, so the end equations propagated at even distances force both neighbors of the center to vanish.
This also kills the extra coupling between these neighbors in the remaining equations.
The center must then lie in the kernel of \(S+S^*\), which is zero for the path on an even number \(M\) of vertices.
The equations at odd distances force all remaining coordinates to vanish.
The change of the central two-by-two block has norm at most \(2\eta\) by separating its diagonal from its off-diagonal part.
Adding the adjoint doubles this bound.
Restriction to the old kernel gives at least \(M\) singular values at most \(4\eta\), all positive on the unpadded space.
After scaling and weighting, their cost is at least \(w_h-\theta_h M_h\log 4\).
The trace sum of the supporting corners bounds \(\sum_h\theta_h M_h\), whereas the dyadic increment sum in C593 diverges even after deleting the first index.

For a split after \(i\) steps, project the image of \(U^i\) onto \(P=R_i-(R_i\wedge K_j)\).
The resulting map has kernel \(K_{i+j}\) and dense image in \(P\).
The middle map \(I-K_j\) on \(P\) has exactly the positive singular law of \((I-K_j)R_i\), and its range support lies in the initial support of \(U^j\).
On these supports the three contractions are injective with dense images, so bounded multiplicativity after polar identification adds their costs with the inherited traces.
The two outside costs are bounded by those of \(U^i,U^j\) by restriction on the output and input, respectively.
Indeed a restricted low singular subspace inside an initial support meets the original strictly higher spectral subspace trivially, and passage to the adjoint handles outputs.
The zero corner contributes zero.
At depth \(l<d=\lceil\log_2N\rceil\) of balanced splitting there are at most \(2^l\) splits of size at most \(2^{d-l}\).
Division by \(N\) thus gives the sufficient bound \(L(U)+2\sum_{h=1}^d 2^{-h}F(2^h)\), valid also under the additional base tests.

### Simultaneous rational tests

The triangular auxiliary equations for words have identity pivots, so their elimination adds a fixed rank per variable at each size.
In C511 the equations for adapted invertible bases and their inverses have a complex point and hence a proper ideal over \(\overline{\mathbb Q}\).
The finite residue extension is trivial over this field, and orthonormalization preserves algebraicity.
Maximal deficiency forces the chosen output space to be the sum of the images.
A shrunk subspace for \(Z_i\) could be added to the maximizing input space with a smaller increase in its output dimension.
For \(Y_i^*\), removing the span of the adjoint images of a shrunk subspace would lose fewer input dimensions than output dimensions.
Both contradict maximality.
The independent new columns in the completion send any vector using them to a spanning family of outputs under the coefficient matrices.
Thus the square homogeneous theorem applies, and the old columns are independent at the resulting substitution.
An invertible homogenizing matrix can be imposed by openness of a full minor and density of invertibles.
Right multiplication by its inverse restores the constant term, and taking adjoints supplies the row witnesses, with empty ranks vacuous.

At a common multiple of the witness sizes the product of the selected minors is a nonzero polynomial.
The paired substitution by \(A+\mathrm iB,A^{\mathsf T}-\mathrm iB^{\mathsf T}\) has a complex linear inverse.
The additional sign reversal of \(B\) therefore still gives a nonzero product, which survives at some rational grid point.
Realification and its transpose split unitarily into the two conjugate matrix tuples and their respective adjoints, with the scalar coefficients unchanged.
At the doubled size and every multiple, the witnessing real-variable minors can consequently be combined with the nonzero cyclicity and invertibility polynomials.
Simultaneous rational scaling avoids finitely many bad values while making the changed matrices arbitrarily small.

Each changed letter or transpose costs at most \(s_l\) in rank for test \(l\).
The two kernel bases therefore use at most \(8s_l^2\) coordinate columns in total, before expanding in a rational basis of the fixed conjugation-stable number field.
This proves (7) independently of the substitution size.
In (8) both the perturbation and its transpose kill all these columns on every copy.
The old kernels persist, and surviving minors prevent enlargement near zero.
Projection to the bottom output gives rank \(\operatorname{rank}Z\), leaving the top image \(\operatorname{ran}Y+X\ker Z\).
Its dimension stays fixed since \(\ker Y^*,\ker Z\) and \(X|_{\ker Z}\) stay fixed.
The original tests thus have constant rank and a uniform lower bound on their positive singular values in a sufficiently small closed neighborhood for each fixed block.

### Powers and the pencil

Setting the last column to zero in the cyclic basis leaves one nilpotent chain.
Each of the two flags intersected with \(E^\perp\) misses at most \(e\) unit jumps, so there is a common index \(r\).
The functional \(w^{\mathsf T}\) is nonzero on the one-dimensional quotient \(D_r/D_{r-1}\), which gives the normalization on \(v\).
The map \(vw^{\mathsf T}\) acts as the identity on that quotient and \(A^{n-r}\) maps onto \(D_r\), proving (9).
A positive power of \(A\) between two perturbations kills the term, and adjacent perturbations use \((vw^{\mathsf T})^2=vw^{\mathsf T}\).
The surviving end powers satisfy \(k\le r-1,\ l\le n-r\), leaving \(m-k-l\) shift factors in (10), including the unperturbed term at \(m=a\).
The limiting outside factors have full column and row rank by (9), giving uniformly bounded one-sided inverses.
The middle factor gives exactly the rank and singular scale of (11) up to these bounded multipliers, including extinction at \(a+M\).

For \(1\le m<a\) the flag gives diagonal entries zero except for \(t\) at level \(r\).
A nonzero minor of size \(n-1\) at zero persists, so at small nonzero \(t\) there is one Jordan block of size \(n-1\) at zero and a simple nonzero eigenvalue.
The rank of \(C(t)^m\) is \(n-m\), also at zero.
All larger minors vanish as polynomials, and a pivot minor of this size is a unit modulo \(t^M\).
Each entry of the complementary Schur block is a bordering minor divided by the pivot determinant and hence zero.
Evaluation at \(\eta S\) therefore gives rank \(M(n-m)\).
Only finitely many powers precede extinction, allowing a common \(K\) by continuity and (10).

At the split the outside maps or their adjoints restrict to subspaces of the relevant initial supports of dimension \(d_{i+j}\).
Both singular bounds survive restriction there.
Subtracting the outside logarithms in finite dimension costs at most \(3nM\log K\) in total error, including the error for the full power.
The remaining exponent is
\(\min(i,a)+\min(j,a)-\min(i+j,a)\), zero through \(i+j=a\) and at most \(a\) thereafter, when \(d_{i+j}\le M\).
This gives (12).

For the second construction the cyclic basis gives rank changes at most one for each of the two matrices.
In the reduced pencil the shift entries give triangular minors of sizes \(r-1\) and \(n-r\) with unit diagonal for every \(z\).
The missing diagonal entry splits the recurrences into the indicated left and right null lines.
Their polynomial coefficients span dimensions \(r\) and \(n-r+1\), both larger than the codimension of \(E^\perp\).
Thus the rational choices of \(v,w\) give two nonzero polynomials that can be simultaneously nonzero at some \(z\).
At that point any perturbed kernel vector would be killed by \(w^{\mathsf T}\) and belong to the initial right null line, forcing zero.
Multilinearity and the common column direction of the update give (13).
The sign decomposition of (14) squares the determinant modulus and preserves all listed ranks because both signs were included.

### Weights, the trace and the regular closure

Assume first \(F(2)>0\).
The weighted increment identity for \(C_*(2^d)\) follows by shifting the second sum by one index and using \(F(1)=0\).
Its divergence permits every required finite width.
Each fixed initial list requires one divisibility condition and one lower bound on \(n_h\), eventually possible throughout the sequence of dyadic intervals in (15).
An empty initial list permits the small sizes, and the zero padding contributes only fixed tests at zero.
Thus the sizes can be fixed before the norm bounds, then the rank neighborhoods and \(C_\beta\) before the trace weights.
Increasing \(b_\beta\) meets (16) and places the open interval of parameters in (17) below \(\bar\eta_\beta\), with a rational point.
For (18) the polynomial is bounded on each specified disk, so the positive rational parameter can be decreased after fixing the weight.

On each \(D_8\) site conjugation by \(X\) exchanges the two diagonal units, each of trace \(1/4\).
The four matrix units span the entire central corner by its dimension, and tensoring gives the rational four-dimensional representation on the two reserved sites.
A diagonal unit on the reserved and block sites together has trace \(1/(16D_\beta^2)\).
The independent signs at the selector sites give the additional multiplier \(2^{-b_\beta}\).
Distinct selectors are orthogonal, so the rank of a tail is bounded by the trace sum of its supporting corners.
Each summand in (19) vanishes after finitely many powers on its corner, giving exhaustion by the increasing kernels.
Each matrix used on its own block sites has trace zero, so its group expansion there has no identity coefficient.
Consequently the distinct blocks have disjoint group labels, giving rational coefficients in the limit.
The matrix units and selectors have coefficient norm at most one, so the three possible terms at each index cost at most \(3\cdot2^{-h-3}\) in total.

Each pencil row has square zero in the reserved matrix positions, hence zero angle costs.
Its rectangular test controls \(L(U)\) there and (12) controls \(L(U)\) on power blocks, for a combined bound \(2\sum_h\delta_h\le1\).
At \(N\ge2\) the angle errors sum to at most \(F(2)/16\).
Since \(a_h<2^{h+1}\), each \(a_hc_h\) is at most half the corresponding increment of \(F\), giving the bound in (2).
Among \(2^h\le N/4\), the last lost index \(l\) with \(M_l<2N\) costs at most \(C_*(2^l)\le C_*(N/4)/2\) including all previous losses.
On each retained block \(N-a_h\ge N/2\) and \(M_h\ge2N\), so the main contribution to the normalized loss is at least \(c_h/8\).
This gives \(C_*(N/4)/16-1\) even for empty sums and hence (3) with \(1/128\).

For every fixed algebraic matrix test, its finitely many group letters outside the reserved sites eventually avoid all block matrix sites.
The left regular matrices of their finite group \(K\) and the reserved four-by-four matrices therefore give one fixed polynomial test per block type.
The selectors need not avoid \(K\).
On its algebra the functional \(\varphi_\beta\) is a tracial state by centrality.
For a positive coefficient it is bounded by the norm and hence by the unnormalized trace in the faithful finite regular representation.
Taking the nonnegative function \(\log^-\) with value zero at zero commutes with the represented finite-dimensional summands, including omission of some of them.
Applying the bound to the diagonal gives cost at most \(\theta_\beta C_\beta\) eventually, with no division by a possibly small selector trace left over.
The finite exceptions and the reducing complement at \(U=0\) have finite singular spectra.
This proves finiteness for every fixed base matrix, including rectangles by padding.

The C516 graph construction works over the unital bounded star algebra \(\mathscr A\).
On affiliated columns the equations for a relative inverse impose \(y\) on the initial support and \(ay\) equal to the range projection applied to the input.
Their recursive use gives the full graph with auxiliary variables.
The image of the kernel projection under the coordinate selection has the same left support as the graph isometry with entries \((I+X^*X)^{-1/2}\) and \(X(I+X^*X)^{-1/2}\).
Consequently its two Gram compressions are bounded by the corresponding graph compressions with equal supports.
The output and input comparisons give thresholds \(t/\sqrt{1+t^2}\) and \(1/\sqrt{1+t^2}\), respectively.
Stacking the selected rows beneath the equations retains the entire stacked kernel on restriction to the equation kernel, permitting subtraction of the zero masses.
Substituting \(t=e^{-u}\) and \(t=e^u\) gives thresholds at most \(e^{-u}\) for \(u>0\).
Integration bounds both logarithmic parts by the negative parts for two bounded base matrices.

### The central extension and the initial zero interval

The products with \(E_{11},E_{21},E_{31}\) isolate exactly the two pencil entries, and \(256=16^2\) clears both denominators.
On the unpadded corners the determinant has modulus \(256^{2n}|\eta_\beta p_\beta(z)|^2\).
A transcendental parameter avoids every root, so the common kernel vanishes there.
The sum of these corners is consequently \(Q\), with positive trace and both coefficients supported on it on both sides.
Relative inversion of the positive Gram sum supplies \(Q\) in \(\mathscr R\).
Each invertible unpadded block with \(h\ge |z|\) costs at least one after weighting by (18).
At an algebraic parameter finiteness of the base test forces all but finitely many such blocks to be singular, giving a strictly positive loss of rank.
At a transcendental parameter the full rank on \(Q\) coexists with infinite negative integral.

The circle has countably many algebraic points and these have Haar measure zero.
The ordered finite singular values are continuous in the parameter and the omitted-zero integrand is nonnegative Borel.
Tonelli applies with the countable weighted singular-value indices, giving infinite loss in the cyclic extension.
The kernel projection is \(I-Q\) because the pencil is injective on \(Q\) in almost every circle fiber and zero on the complement.
Adding \(I-Q\) contributes only unit singular values on this complementary reducing space.
The resulting bounded injective operator has determinant zero.

When \(F(2)=0\), divergence ensures the existence of the stated power of two \(d\).
The function \(F'\) is nondecreasing with \(F'(2)>0\) and dominates \(F\) at the dyadic arguments.
The \(d\) paths are permuted at every length and their passage counts sum to \(N\), each differing from \(N/d\) by less than one.
The trace weight is \(d^{-2}\) per path.
The shift and return coefficients have combined coefficient norm at most \((d-1+1)/d\), and replacing the return coefficient multiplies the rank error by \(d^{-2}\).
The \(d\)-th power gives the scaled diagonal copy, proving kernel exhaustion.
The first loss is bounded by \(d^{-2}+d^{-1}\log d\le1\).
The lower bound for the normalized loss is \(d^{-2}\) times a weighted average of the preceding normalized losses for all sufficiently large \(N\), and the smallest passage count tends to infinity.
At a cut a zero count on either side makes the projection product a projection of cost zero.
Otherwise the two counts sum to at most \(m=\lceil N/d\rceil\).
The angle bound is zero for \(m=1\) and at most \(d^{-1}F'(m)=F((m-1)d+1)\le F(N)\) for \(m\ge2\).

The fresh matrix corner represents every base test by a finite matrix over the preceding algebra, and its complement sees only finitely supported coefficients.
The identity \(dF_{11}UF_{d1}=F_{11}U'\) gives the advertised pencil after clearing denominators.
A fixed nonzero scale changes either logarithmic part by at most the input trace times the absolute logarithm of its modulus.
Thus the positive trace factor \(d^{-2}\) preserves the rank dichotomy on \(F_{11}Q'\), divergence and injectivity after adding the complementary identity.

Every finite set of group labels lies in one finite subgroup of \(H\).
Polynomial interpolation on the algebraic spectrum of the Gram matrix keeps relative inverses in its algebraic group ring.
The regular matrices on all right cosets give this same operation on \(H\).
The stabilized range of a finite matrix carries an invertible restriction, so each additional power multiplies the lower bound on the positive singular values by at least the least singular value of that restriction.
A zero stabilized range contributes zero directly.
This gives at most linear losses and excludes \(U\) from that regular closure.
Likewise two finitely supported pencil coefficients would lie in one finite subgroup and have finite loss at every complex parameter.

### Source coverage

I checked [GGOW20, Theorem 1.4, items 3 and 5, p. 227](../../literature/pdf/GGOW20.pdf#page=5) for complex square homogeneous pencils, with tensor factors interchanged by a permutation.
I checked the [Stacks Project, Theorem 10.34.1(1), tag 00FW](../../literature/pdf/The26b/00FV--20261125.html#00FW) over the algebraically closed coefficient field and [Tao11, Theorem 1.7.15, pp. 200–201](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) for Haar probability and the countable weighted set of indices.
I accept these statements at the indicated scopes without auditing their original proofs.
The approximation formula proved directly in (11) also follows from [Fack and Kosaki, Propositions 2.2 and 2.4, pp. 274–275](../../literature/pdf/FK86.pdf#page=7).
I checked these passages and their proofs with the ordinary matrix trace and \(t=l-1/2\), for which the admissible ranks are precisely those below \(l\).
Zero padding preserves the positive singular values and compression of an approximant cannot increase its rank or the error.
I used the recorded source inspections for the determinant convention, bounded multiplicativity and relative inverses.
I compared the directly checked interfaces with the findings below.
C565 supplies the comparison with two coupled nilpotent blocks at a block-dependent exponent under a different trace.
I found no remaining mathematical gap or unresolved external input at the stated scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate decision](../../claims/Yin_C_A0596_v1.md#decision-initial) | The open decision of 2026-12-14T10:55 UTC with its exact inputs and scopes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0596_v1.md#statement) | All of (1)–(6), the extra coefficient, both closures and the comparison with the earlier construction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0596_v1.md#argument) | Whole proof including (7)–(19), the simultaneous tests, traces, two logarithmic tails and cyclic enlargement. |
| [Finding](#finding) | [C593, power costs](../../claims/Yin_C_A0593_v1.md#the-cost-at-a-single-split) | Support factorization and balanced splitting as in [R541](Yin_R_A0541_v1.md#finding). |
| [Finding](#finding) | [C593, shift](../../claims/Yin_C_A0593_v1.md#a-finite-shift-with-a-prescribed-delay) | Signs, adjacent entries, parity and dimensions of the unpadded shift in (6). |
| [Finding](#finding) | [C593, group coordinates](../../claims/Yin_C_A0593_v1.md#putting-all-the-shifts-in-one-group-algebra-with-summable-coefficients) | Rational matrix units, selector traces, Fourier supports and earlier weights. |
| [Finding](#finding) | [C593, widths](../../claims/Yin_C_A0593_v1.md#choosing-the-delays-and-widths) | Divergence of the earlier weight sum for the old selfadjoint test. |
| [Finding](#finding) | [C511, finite tests](../../claims/Yin_C_A0511_v1.md#preserving-a-finite-list-of-base-ranks) | Algebraic bases and rectangular full-rank substitutions as in [R454](Yin_R_A0454_v1.md#finding). |
| [Finding](#finding) | [C511, perturbation](../../claims/Yin_C_A0511_v1.md#a-singular-pencil-with-large-spans-of-null-vectors) | Coordinate spans and the triangular rank calculation, here with rational perturbations. |
| [Finding](#finding) | [GGOW20](../literature/GGOW20/Yin_U001.md#ggow20-u001) | Theorem 1.4 for the completed homogeneous pencils. |
| [Finding](#finding) | [Weak Nullstellensatz](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the polynomial equations defining the coefficient subspaces. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Both spectral comparisons as in [R459](Yin_R_A0459_v1.md#finding), with a bounded unital star algebra as base. |
| [Finding](#finding) | [C511, integration](../../claims/Yin_C_A0511_v1.md#the-faithful-representation-and-the-logarithmic-sums) | Nonnegative measurable costs over the circle and weighted indices. |
| [Finding](#finding) | [C565](../../claims/Yin_C_A0565_v1.md#two-nilpotent-blocks-with-one-longer-chain) | Comparison with the noncanonical example in [R510](Yin_R_A0510_v1.md#finding) only. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) | One-bit units and trace factors used through C593. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations on affiliated columns. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite systems over any unital star subring. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Corrected spectral convention and omission of zero in Definition 14.14. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity with inherited traces on identified support corners. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses, supports and actual finite expressions. |
| [Finding](#finding) | [FK86](../../literature/pdf/FK86.pdf#page=7) | Propositions 2.2 and 2.4 for attribution of the finite-dimensional singular-value formula in (11). |
| [Finding](#finding) | [Tao11](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15 for the product of Haar probability with the weighted singular-value indices. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Canonical trace normalization and distinction from the integral group-ring question. |

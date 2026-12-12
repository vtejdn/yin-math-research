---
author: Yin
---
# Relations-compatible analytic and algebraic ranks

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Prove that the actual affiliated rational closure of a complex group ring is a division ring via inductive inverse-layer atomlessness, bounded diffuse-unitary layer linearization, and size-two traceless pencil exclusion. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare layerwise Brown-measure atom exclusion and bounded diffuse-unitary affine linearizations with rational kernel-projection recovery under parent strategy S_A0013. |

## Route

| Field | Value |
| --- | --- |
| parent | [Finite-rank commutators, kernel projections, and division-closure regularity](Yin_S_A0013.md#route) |
| disposition | paused |
| priority | Defer size-two finite scalar row-elimination searches after L81 v2; reopen for a non-free or single-row rank-one diffuse-unitary atom-exclusion bound on the bounded linearized layer pencil of L94, or for a new finite-coefficient mechanism outside the excluded row module. |

## Current allocation

The main researcher retains the complete pair of affine pencils, their common biorthogonal system, and all three identities for the two off-diagonal outputs and the diagonal difference.
The [size-two reduction](../claims/Yin_C_A0250_v1.md#statement) reaches this system even from an irrational initial rank obstruction.
The [common-window inequalities](../claims/Yin_C_A0369_v1.md#several-open-coefficients-against-the-same-negative-sum) then give necessary finite tests, but do not establish a strict contradiction for every system.
That missing structural implication is the first unsupported step of this proof direction.

The [finite heat and Gram result](../claims/Yin_C_A0369_v2.md#statement) shows that the final finite heat inequality is automatically strict, with an exponentially small lower bound on its slack.
Exact finite equality is therefore not the next group-theoretic test.
The same result identifies maximal angle with a common low singular vector and gives a quantitative angle bound from the joint Gram on centralizer coordinates.
Its actual cyclic-group example proves that the right rank increment alone gives no uniform spectral gap.

The [three-identity certificate](../claims/Yin_C_A0369_v3.md#statement) now keeps the full two-by-two heat block and the off-diagonal term supplied by the diagonal identity.
Its optimal finite coefficient constant is the observable inverse Gram, and a complete system forces at least linear growth for a fixed nonzero open coefficient.
The retained actual projection example satisfies all three limiting equations and both analytic ranks but has no required finite group-ring realization.
These results identify a sharper finite test and the information that the projection limit loses; they do not prove a sublinear bound or exclude a new group configuration.

The mechanism comparison found no supported route to a universal sublinear inverse-Gram bound.
The short finite-realization test selected afterward has now returned a decisive [row-elimination obstruction](../ledger/Yin_L_A0081_v2.md#scope-and-conclusion), independently checked in [R_A0258](../audits/reviews/Yin_R_A0258_v1.md#no-finite-scalar-row-elimination-at-the-surviving-core).
At every surviving four-cycle core under the retained scalar-injectivity hypothesis, the necessary free column faces force both relevant principal-left-ideal intersections to be zero.
Thus finite row combinations cannot clear the first mixed inverse or isolate a residual scalar variable, even with arbitrary ambient mixed relations or an additional cyclic-intersection hypothesis.
Stop that search: its missing multiplier is proved not to exist at this scope.
This changes the allocation because the proposed denominator relation, rather than its elementary cyclic-coset consequence, was the intended new input.

Defer further work on this route while retaining the complete original pencils, all three identities and their coordinate maps.
Reopen for a specified new mechanism using the second full pencil or actual finite coefficients outside that row module, or for an actual torsion-free candidate realizing the whole obstruction.
A new scalar gap assumption, another fixed heat inequality or an untracked transfer of the original anchor to a Schur kernel does not meet that condition.
The [free-group descent](../claims/Yin_C_A0169_v1.md#statement), [character-detected abelian descent](../claims/Yin_C_A0190_v1.md#statement) and [existing no-clearing example](../claims/Yin_C_A0353_v1.md#statement) retain their separate scopes.
The failure of this mechanism neither refutes the all-group Task nor removes the unresolved scalar-injectivity cases.

Active intrinsic commutator and division-closure work is coordinated in the parent strategy [Yin_S_A0013](Yin_S_A0013.md#route), while amalgamated corner twisting ([Yin_S_A0012](Yin_S_A0012.md#route)) and amalgamated subordination ([Yin_S_A0005](Yin_S_A0005.md#route)) are now organized under [Yin_S_A0002](Yin_S_A0002.md#route), and characteristic-two lifting ([Yin_S_A0008](Yin_S_A0008.md#route)) together with direct-power tests ([Yin_S_A0011](Yin_S_A0011.md#route)) are organized under [Yin_S_A0009](Yin_S_A0009.md#route).
For the [Brown time-chain theorem](../claims/Yin_C_A0347_v7.md#statement), [L94](../ledger/Yin_L_A0094_v1.md#bounded-additive-linearization-of-the-inverse-layer) now supplies a complete bounded diffuse-unitary additive matrix linearization: under the layer-\(j\) division hypothesis \((I_j)\), every scalar \(Y\in D_{j+1}\) has \(\dim_{\mathcal N(G)}\ker_{\ell^2}Y=\dim_{\mathcal N(G)}\ker_{\ell^2}\widetilde M_Y=\tfrac{1}{2}\dim_{\mathcal N(G)}\ker_{\ell^2}\widetilde H_Y\) for a bounded affine pencil \(\widetilde M_Y=A_0+\sum_{r=1}^m C_r\otimes U_r\in M_{N+1}(\mathcal N(G))\) built from constant rank-one algebraic matrices \(C_r\) and marginally atomless Cayley unitaries \(U_r=(x_r-\mathrm i)(x_r+\mathrm i)^{-1}\) (contrast Anderson's polynomial linearization in [BMS17-U001](../audits/literature/BMS17/Yin_U001.md#definition-anderson-linearization), which requires algebraic matrix invertibility).
Reopening the layer-induction branch therefore requires an operator-valued or non-free atom-exclusion mechanism at zero for \(\widetilde H_Y\) that overcomes single-row summand rank deficiency and ambient group relations among \(U_1,\ldots,U_m\).
The noncyclic order-twenty second pivot remains a residual input rather than a separate campaign, and the complete-pencil obstruction remains available to a future refutation attempt if a torsion-free realization of its required regular ranks is found.

## Rank-one commutator sums in the regular representation

The [rank-one exclusion criterion](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) applies at all matrix sizes.
For a group satisfying the integral determinant bound, the [intrinsic time-chain theorem](../claims/Yin_C_A0347_v7.md#statement) gives the Brown criterion on each actual scalar inverse layer over the algebraic numbers.
Every nonzero scalar in a fixed layer is injective precisely when every nonconstant scalar of that layer has atomless Brown measure.
For an unbounded rational matrix as well, the [mass of each Brown atom](../claims/Yin_C_A0347_v6.md#statement) is the limit of the normalized kernel dimensions of powers of the corresponding shift.
For a nonzero nonunit \(s\), the bounded positive contraction \((1+s^*s)^{-1}\) puts its original kernel mass at one using a single additional inverse.
The remaining induction problem is to exclude that mass for a sum or product involving different preceding-layer inverses.
At fixed depth, scalar injectivity already [passes from algebraic coefficients to one transcendental rational variable](../claims/Yin_C_A0351_v1.md#keeping-all-gates-defined-in-an-algebraic-specialization).
When matrix integrality is known over the algebraic numbers, this also covers matrices over finite algebraic extensions of the one-variable field.
The same integral determinant hypothesis makes [regular ranks and algebraic Brown masses invariant under number-field embeddings](../claims/Yin_C_A0352_v1.md#statement).
It now suffices, across torsion-free groups, to exclude one [complete traceless system of size two](../claims/Yin_C_A0250_v1.md#statement).
A hypothetical failure of any rank, including an irrational rank, supplies all such systems in one finitely generated torsion-free extension by dividing projection traces on finite marked intervals.
On the same marking the three simultaneous outputs must be \(E_{12},E_{21},E_{11}-E_{22}\) for a single family of bounded biorthogonal vectors with the paired left-translation spans in the [matrix-unit characterization](../claims/Yin_C_A0243_v2.md#statement).
On a proposed finite local model, test whether both off-diagonal anchor matrices and the diagonal difference are [constant combinations of its two affine relation pencils](../claims/Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors), then test the two original regular rank increments.
The diagonal difference forces [a common group label on paths joining the two anchors](../claims/Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths).
An abelian intersection of the two closed-path groups at the first anchor forces a Klein bottle subgroup.
For a marked cover satisfying complex Atiyah integrality, compute the [finite mixed return after removing all coincidences already present in the cover](../claims/Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover).
The diagonal equation supplies the cutoff using finite moments on that cover and a lower bound from the proposed witness.
On at least one side the [matrix sum of the additional returns](../claims/Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound) has a positive lower bound on both anchor directions at one order.
For fixed first-pencil coefficients there is also a uniform finite ball distinguishing all half-increment groups from locally indicable markings.
After imposing the maximal root of one known relation, fold the reference coefficients by their original endpoint and output row.
The [two-row determinant bound and finite least-squares test](../claims/Yin_C_A0364_v1.md#the-signed-endpoint-calculation) detect a deficit on a linear combination of the two directions.
For nonabelian loop groups first intersect all four anchor loop groups and test [malnormality or odd-dimensional abelian fibers](../claims/Yin_C_A0362_v1.md#the-intersection-at-both-anchors).
A [free-by-cyclic example](../claims/Yin_C_A0363_v1.md#a-common-order-in-the-two-marked-groups) passes both positive matrix tests at the same order and realizes the diagonal commutator.
For a common open label with nonzero mixed coefficient, the complete system also forces [negative real products of the two diagonal coefficients outside its centralizer](../claims/Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer).
Use the [finite projection-column error bound](../claims/Yin_C_A0365_v1.md#a-finite-exclusion-from-bounds-on-the-two-projection-columns) to test an individual candidate.
When both positive tests pass and the separate negative contribution is large enough, [subtract the two off-diagonal products at the same original endpoints](../claims/Yin_C_A0368_v1.md#compressing-both-equations-on-the-same-set).
The norm of the difference from a multiple of the two diagonal entries' difference controls the negative total, with the same equal-lift correction on both sides of the comparison.
This rules out a nonabelian example at heat order \(102464\), where the required mass is \(1/16\) and the [actual mass exceeds \(1/10\)](../claims/Yin_C_A0368_v1.md#a-finite-cutoff-on-the-two-noncommuting-endpoints).
For other pencils use the [two small singular subspaces on a common endpoint window](../claims/Yin_C_A0369_v1.md#a-finite-upper-bound-from-the-two-opposing-rows) or test several open coefficients against one centralizer.
The two sides' mixed negative sums also obey a [joint lower bound](../claims/Yin_C_A0366_v1.md#the-four-signed-totals), and equality in a single nonzero open-coefficient bound forces an inversion subgroup.
A [finite family with arbitrarily small tracial errors](../claims/Yin_C_A0367_v1.md#finite-matrices-with-strict-surplus-and-arbitrarily-small-errors) retains both positive tests and strictly more negative mass than every nonzero limiting open coefficient requires.
In the remaining cases use the exact affine identities to bound the error in replacing the difference of the two off-diagonal products by a multiple of the diagonal difference, or to bound the overlap of the two small singular subspaces.
In the witness group, adjoining a single constant row must increase the center-valued rank of one polynomial matrix by \((1/2)1\).
For a given polynomial kernel measure the dimension \(h\) of its joint image in two selected input coordinates and the dimension \(b\) of the sum of their separate images.
The [two bounded polynomial tests](../claims/Yin_C_A0255_v1.md#statement) recover both numbers, and \(b>h\) produces a nonzero two-square corner in the original scalar regular closure.
In an ICC group a failure supplies [an original test at \(b=2h\ge2/3\)](../claims/Yin_C_A0259_v1.md#detecting-a-failure-with-two-coordinates).
One [translated copy of a selected coordinate](../claims/Yin_C_A0264_v1.md#statement) detects any noncentral coordinate image with a suitable original group element.
For the \(1/3\) threshold it suffices to add one row \(y=vx_i\), where [\(v\) has at most three monomials with integer coefficients](../claims/Yin_C_A0271_v1.md#statement).
With the indicated free pair all three words may have length exactly ten; the [radius-five alternative](../claims/Yin_C_A0270_v1.md#statement) instead bounds a denser fixed shear.
Under scalar injectivity, each distinguished local-relation component needs at least four independent cycles; at four the [remaining minor is \(K_{3,3}\)](../claims/Yin_C_A0266_v3.md#statement).
In the resulting four-binomial matrix, a [half-dimensional kernel requires the closed products to generate a subgroup with abelianization of order at most 93](../claims/Yin_C_A0273_v1.md#statement).
Scalar injectivity also forces each of its six two-row or two-column faces to generate a free group of rank two.
For coefficients scalable to unit modulus, compare the actual [alternating products of the two row subgroups](../claims/Yin_C_A0277_v1.md#statement) and the [signed counts of short cycles](../claims/Yin_C_A0279_v1.md#statement).
A candidate of girth at least sixteen needs 56 distinct deck orbits of sixteen-cycles.
At arbitrary moduli the [finite moment test](../claims/Yin_C_A0276_v1.md#detecting-closed-walks-at-one-finite-moment) still gives a coefficient-independent bound on the length of a required relation.
After a unit-modulus normalization the two free row subgroups with trivial intersection have nullity at most [253/512](../claims/Yin_C_A0277_v2.md#statement).
Even one balanced row gives a [strict uniform gap](../claims/Yin_C_A0277_v3.md#statement) for arbitrary moduli of the third row.
When all four normalized moduli differ from one by at most \(2^{-16}\), search each pair of faces for a [common nonidentity label of length at most ten on both sides](../claims/Yin_C_A0281_v1.md#statement).
For arbitrary nonzero coefficients a half-kernel still [requires a nontrivial common word](../claims/Yin_C_A0277_v4.md#statement).
On each compact range of moduli there is a [terminating search for a uniform radius and gap](../claims/Yin_C_A0277_v5.md#statement); an explicit numerical radius on a general range remains to be computed.
When the face intersection is cyclic with generator of combined tree distance at least fourteen, the [trace on the common powers](../claims/Yin_C_A0277_v6.md#statement) bounds nullity by \(1/2-1/5120\) at unit moduli.
If one face is balanced and the [weighted sum over its nonidentity intersection words](../claims/Yin_C_A0277_v7.md#statement) is at most \(1/(3\cdot2^{19})\), the gap is at least \(2^{-28}\), even for some noncyclic intersections and arbitrary nonzero moduli in the other face.
For arbitrary moduli the [finite strip and finite-action tests](../claims/Yin_C_A0285_v1.md#statement) use the support alone; a marked action of degree \(N\) on the specified alternating quotient gives nullity at most \(4/N\).
The remaining cases require mixed relations and return contributions consistent with these tests.
The same threshold holds under [virtual character detection of finite conjugacy classes](../claims/Yin_C_A0260_v1.md#statement) and in torsion-free amenable groups.
For the actual two-column Schur input, [polynomial column shears](../claims/Yin_C_A0257_v1.md#kernel-images-and-the-positive-polynomial-test) measure \(b-h\) by a positive three-square matrix even when the pivot has nonclosed range.
Test whether the relations on the two sides admit the [triangular or finite-relator exclusion](../claims/Yin_C_A0254_v2.md#statement) before introducing a free extension.
If these tests leave a witness, seek a bound on \(b-h\) for its actual coefficient supports; the factor threshold concerns the supremum across all inputs.
A different test of the full conjecture is whether [one fixed-support Hermitian pencil](../claims/Yin_C_A0246_v1.md#linearization-with-one-varying-diagonal-entry) with affiliated-unit complementary block can have infinitely many singular real parameters.
After a hypothetical failure the resulting pencil is generically injective and has strictly positive nullities tending to zero on the explicit cosine parameters.
For a particular group-ring matrix \(M=\sum_g M_g g\) of size two and an affiliated-unit pivot, a Schur scalar of rank \(\delta\in(0,1)\) yields a [pencil with a constant column of exact rank increment \(\delta\)](../claims/Yin_C_A0167_v2.md#a-pencil-for-the-particular-schur-scalar).
Each nonidentity \(g\) costs at most the ordinary rank of its complex coefficient matrix \(M_g\).
This formulation uses the original coefficients and retains the dimension of the proposed counterexample.

Under regular injectivity for every nonzero group-ring scalar, [total input rank at most two](../claims/Yin_C_A0166_v2.md#statement) and every two-label distribution \((r,1)\) are excluded.
At total rank three, each of the three distinct active labels must generate a free group of rank two with either of the other labels.
The remaining obstruction on a three-dimensional endpoint space involves a sum or product of two fractional linear functions of these free generators compared with a third such function.
When the short list has integer pencil ranks, [a character of order at least three on the isolated label](../claims/Yin_C_A0167_v2.md#an-isolated-label-of-finite-character-order) excludes half rank even if the subgroup has finite abelianization.
For example the two remaining rank-one inputs always have integral pencil ranks under the scalar hypothesis by the small-witness theorem and the prescribed-list equivalence.
Test the residual triples with pairwise free subgroups, a genuine relation involving all three labels, and no character giving the needed separation.
The canonical four-term Schur construction [identifies exactly when its uncompressed one-sided local map clears a denominator](../ledger/Yin_L_A0081_v1.md#the-four-terms-before-word-expansion).
For \(K=P(t)-sQ(t)\), test [strict block Toeplitz feasibility](../claims/Yin_C_A0353_v1.md#the-finite-dimensional-alternative) on its actual coefficients.
A [four-site pencil](../claims/Yin_C_A0353_v1.md#a-mixed-pencil-with-no-two-sided-group-ring-denominator) fails this feasibility test and has an injective Schur scalar even though no two nonzero group-ring multipliers clear it on the free marking.
The [scattering theorem](../claims/Yin_C_A0343_v1.md#statement) excludes half nullity for every normalized order-twenty prototype with three independent numerator coefficients.
The [joint Gram matrix on the two cosets](../claims/Yin_C_A0355_v1.md#a-positive-contraction-in-the-original-input-coordinates) admits half-trace data at every order, even with complement positivity and the scalar Fourier energy bound on all visible group elements.
The [four-occurrence word test](../claims/Yin_C_A0355_v1.md#a-uniform-cutoff-with-four-occurrences-of-the-other-generator) gives an explicit cutoff of length one hundred throughout the definite interval.
For a remaining order-twenty half-kernel candidate use the [visible character and the second Schur pivot](../claims/Yin_C_A0350_v1.md#statement) on the common sign subgroup.
When two rows instead come from separate factors of a central cyclic amalgam, [central character fibers](../claims/Yin_C_A0354_v1.md#the-largest-point-kernels-in-the-two-fibers) exclude a proper kernel for conjugated rational functions of roots of the common central generator, including unbounded pivot inverses.

For half rank there is a stronger [test without a separating character](../claims/Yin_C_A0168_v2.md#projection-comparison-for-the-extra-label).
If an extra label lies outside the subgroup \(K\) of an integral short list, the graph projection of that translation has off-diagonal Fourier support outside \(K\).
Equality at one half forces an index-two norm equation over \(D(K)\cap U(J)\) for \(J=K\cap g^{-1}Kg\).
For free \(K\), [free-group subgroup descent](../claims/Yin_C_A0169_v1.md#bounded-fourier-coefficients-and-a-finite-subgraph) puts the coefficient in \(D(J)\), and a torsion-free free-by-finite subgroup excludes the norm equation.
Consequently [every first Schur input of nonidentity coefficient rank sum at most three](../claims/Yin_C_A0168_v2.md#free-shortened-subgroup-and-three-labels) avoids half rank under the scalar hypothesis.
One may first translate the entire matrix on the left by \(h^{-1}\) for any one support element \(h\). Its Schur complement is then \(h^{-1}S\), of the same rank, and the coefficient at \(h\) becomes the uncounted constant coefficient.
The [constant pivot test on three group elements](../ledger/Yin_L_A0081_v1.md#a-certificate-using-both-sides) also excludes all fractional ranks for any two-by-two input supported on at most three sites, independent of its coefficient ranks.
For a general proper fractional rank the three-label commutator obstruction remains. For half rank the next coefficient rank sum after a common translation is four.

### Two labels of multiplicity two

Under scalar group-ring injectivity the [four-column reduction](../claims/Yin_C_A0184_v1.md#statement) identifies a half increment with regular rank \(3/2\) for a two-by-two matrix on \(1,s,t,st\).
Every noninteger rank in that pencil family requires two full four-dimensional coefficient spans and invertible cyclic blocks, leaving a transfer \(sI_2-M(t)\).
If \(1,s,s^2,s^3\) represent four distinct right cosets of \(\langle t,sts^{-1},s^2ts^{-2}\rangle\), the [quartic transfer theorem](../claims/Yin_C_A0325_v1.md#statement) gives a strictly positive gap below \(1/2\) for every noninteger rectangle nullity and for the smaller support trace of every permitted rank-one commutator output.
The gap is uniform in all four coefficient matrices on a finite neighborhood of each such marking.
For a putative half witness, three consecutive \(s\)-conjugates of \(t\) generate its normal closure, and the [three-phase estimate](../claims/Yin_C_A0327_v1.md#actual-phases-and-the-normal-closure-of-a-mark) reduces the index of this subgroup to at most two.
If a sign character fixes \(t\) and negates \(s\), two consecutive conjugates already generate its index-two kernel.
Both tests apply with the marks exchanged.
For three distinct window cosets the [cubic classification](../claims/Yin_C_A0326_v1.md#statement) gives a strict local gap below \(2/3\).
An actual order-three character fixing \(t\) and separating \(s\) improves the upper bound to \(1/3\); a marking with three distinct cosets alone may lack this character.
Under the same three-coset condition the [actual action on the cosets of \(\langle t,sts^{-1}\rangle\)](../claims/Yin_C_A0334_v1.md#statement) gives the bound \(1/3\) at index three and \(3/8\) at index four or at index five when the shift acts as a three-cycle.
More generally, if \(U=s^{-1}P(t)Q(t)^{-1}\) has a fractional eigenspace, the [rank of each nonzero polynomial in \(U\) of degree at most three](../claims/Yin_C_A0329_v1.md#statement) is at least one.
Hence two distinct eigenvalues whose kernel dimensions sum to one exhaust the allowable point spectrum.

For such a pair the [two actual Schur kernels](../claims/Yin_C_A0330_v1.md#statement) are given by complementary scalar idempotents after adjoining one specified group-ring inverse; the direct sum has inner rank exactly three there.
Their [orthogonal projections and the two rank-one outputs](../claims/Yin_C_A0295_v2.md#statement) admit bounded commutator witnesses over the original group with one further inverse.
In the sign case test the explicit scalar norm \(V\,{\rm Ad}_{s^{-1}}(V)=s^2\) on the index-two kernel: no nonzero group-ring multipliers can clear \(V\) from both sides.
An integer-valued homomorphism on \(K_0(D_1(H))\) invariant under the sign and odd on the unit would also exclude the half kernel.
When both signs are available simultaneously, an [eight-site group-ring matrix on their common index-four subgroup](../claims/Yin_C_A0331_v1.md#statement) must have rank two and no polynomial row or column syzygy.
Its [explicit second-layer kernel basis](../claims/Yin_C_A0331_v2.md#statement) realizes both norm equations with the actual commutator compatibility on the same two coordinates.
For a general pair of signs, test whether the rank-two matrix has a higher-rank evaluation and whether its two norm equations can hold in that subgroup.

For every fractional rectangle there is a constant input direction with [positive invertible scalar Gram entry](../claims/Yin_C_A0323_v1.md#statement).
The resulting single positive Schur scalar has exactly the original nullity.
Test its kernel projection in the reduced group algebra, including at nonclosed range, using the [two-coordinate graph and weighted Fourier criteria](../claims/Yin_C_A0323_v2.md#statement).
Under rapid decay, test the [positive spectral mass in an annulus around each small spectral point](../claims/Yin_C_A0323_v3.md#statement) using finite original-group Gram moments.
A finite negative moment at the critical exponent would imply closed range; the estimates alone do not give the trace of the zero projection.
The [free-pair column estimate](../claims/Yin_C_A0323_v4.md#statement) also supplies a bounded positive pivot for suitable Laurent-vector columns on two translates, allowing the other column to have arbitrary finite support.
The [endpoint geometry and coefficient determinant](../claims/Yin_C_A0182_v2.md#a-coefficient-determinant-for-constant-directions) test whether a proposed ordinary rank-one witness can have those endpoint directions.
If the subgroup generated by the labels maps onto the integers, the [character deformation and opposite pivot](../claims/Yin_C_A0179_v1.md#off-diagonal-pivot-and-the-coefficients-of-the-remaining-scalar) exclude **every** fractional rank in the four-column family under the scalar hypothesis.
For the normalized transfer, an integer character with reduced denominator at least three for the ratio of the two nonzero label weights even gives full rank by torsion-freeness alone.
For a finite cyclic quotient of order \(m\), choose a simultaneous pair of small integer representatives for a multiple of the two marked weights.
The [finite-phase rank estimate](../claims/Yin_C_A0180_v1.md#an-integer-rank-for-a-formal-circle-parameter) compares all \(m\) samples with an integral generic rank after adjoining an independent central circle parameter.
A [lattice count](../claims/Yin_C_A0180_v1.md#a-short-pair-of-exponents) excludes a half increment for every cyclic quotient of order at least 33.
At the critical marking of order 32, [comparison of two augmented characteristic polynomials](../claims/Yin_C_A0196_v1.md#the-two-primitive-directions) forbids their common saturation.
More generally equality gives an [actual finite-support kernel column](../claims/Yin_C_A0197_v1.md#the-companion-and-a-column-over-the-original-group-ring), whose generated module would have dimension one inside a smaller kernel.
Using the [full character group of a finite abelian quotient](../claims/Yin_C_A0198_v1.md#the-lattice-of-all-finite-characters) now excludes half rank for quotient **order** 23 or at least 27 by the [combined order test](../claims/Yin_C_A0201_v1.md#consequence-for-finite-abelian-quotient-orders).
The [short characters on all cyclic divisors](../claims/Yin_C_A0311_v1.md#statement) give nullity at most \(9/19,3/7,5/11\) for a noninteger input at orders 19, 21 and 22 respectively.
Combining the order bounds, individual mark indices and all short-character costs leaves [35 marked abelianizations](../claims/Yin_C_A0332_v1.md#statement) up to quotient isomorphism, inversions and exchange.
These comprise the trivial group, thirty nontrivial cyclic markings and one marking on each of \(C_2^2,C_4\times C_2,C_6\times C_2,C_{10}\times C_2\).
At cyclic order 16 only \((1,6)\) survives these comparisons.
A [uniform bound of \(99/200\)](../claims/Yin_C_A0328_v5.md#statement) holds for noninteger nullity on this marking whenever \(H\) has a nonabelian solvable image.
Thus a half kernel forces \(H'\) perfect.
The [small permutation tests](../claims/Yin_C_A0341_v1.md#statement) make every image on at most six points cyclic in this case.
A quotient with a normal \(A_5\) or [normal \(A_6\)](../claims/Yin_C_A0341_v3.md#statement) gives the bound \(19/40\), and a [normal copy of \({\rm GL}_3(\mathbb F_2)\)](../claims/Yin_C_A0341_v2.md#statement) gives \(15/32\).
Test the sign-kernel scalar norm in the remaining groups, including groups with no such permutation image.
A [cyclic quotient of order 20](../claims/Yin_C_A0314_v1.md#statement) excludes a half increment for every marking.
At the only candidate degrees the [five evaluations of a bounded transfer](../claims/Yin_C_A0312_v1.md#statement) first force zero trace and then contradict the original-group coefficient supports.
With simple poles, the number of group labels having the same coefficient modulus grows along each geometric sequence; the two sequences cannot have the required marked degrees.
The cyclic order-16 marking where \(s\) has odd degree and \(t\) degree four is [excluded by the determinant character](../claims/Yin_C_A0320_v1.md#statement) as well as by the general four-coset theorem.

The only order-20 abelianization left is \(C_5\times C_2^2\) with marks \((1,e_1),(2,e_2)\).
If there is a nonabelian solvable image, the [uniform bound \(19/40\)](../claims/Yin_C_A0321_v1.md#statement) excludes the half increment.
In particular \(H'\) must be perfect at equality.
The proof uses the [sixteen-point affine test](../claims/Yin_C_A0317_v1.md#statement) on the two-primary component and [ten coupled channels](../claims/Yin_C_A0319_v1.md#statement) on the nontrivial signs.
On this perfect subgroup, test the two degree-three deformations of the same rectangle arising from weights \((1,2),(2,-1)\); their six-dimensional companions each have a rank-one remainder at the ten actual phases.
On one index-two sign subgroup a [true scalar character detects a strict inner rank drop from two to one](../claims/Yin_C_A0333_v1.md#statement) when a single group-ring scalar inverse is taken in the regular affiliated algebra.
The same norm solution has [all formal character values with one fixed denominator](../claims/Yin_C_A0335_v1.md#statement), so use an independent reason for an evaluation to extend across the actual inverse.
On the common index-four subgroup five characters always detect a strict drop by the second layer at a half kernel.
The [Clifford pencil](../claims/Yin_C_A0342_v1.md#statement) forces the parameter of an exceptional half kernel to be real, and [unitary scattering on its two graph spaces](../claims/Yin_C_A0343_v1.md#statement) excludes all twenty determinant lines.
If all five character ranks are at most two, there is an [absolute gap below half](../claims/Yin_C_A0343_v3.md#statement), uniform over the groups and all coefficient matrices.
In the remaining rank-three or rank-four evaluations, choose the [nested three-square, two-square and scalar minors](../claims/Yin_C_A0344_v1.md#statement).
In fact [one pair of actual unit pivots](../claims/Yin_C_A0344_v2.md#statement) works for all detecting characters after constant coordinate changes.
The resulting two-square Schur remainder is zero in the actual ring and has formal rank \(r_\psi-2\) at every detecting character.
Among [at most fourteen integer coordinate choices](../claims/Yin_C_A0350_v1.md#selecting-and-approximating-one-actual-scalar-inverse) the inverse of the second scalar pivot has divergent convolution norms along the specified finite-support regularization.
The [finite residual at a common time](../claims/Yin_C_A0356_v1.md#bounded-residuals-built-from-the-same-time-inverse) combines this inverse regularization with the exact kernel projection of the two-row block \(B=[D\ E]\).
For the original eight labels, compare the [five character constraints with the first two return moments of \(BB^*\)](../claims/Yin_C_A0356_v1.md#a-degree-one-test-on-the-eight-group-labels), using actual endpoint counts whenever the group relations shorten a fiber.
The full lift of the \((2,3,11)\) triangle group has the same abelianization and perfect derived group, satisfies complex Atiyah integrality and exhibits [exact cancellation in all five classes](../claims/Yin_C_A0357_v1.md#collecting-the-regularizing-products-by-their-actual-endpoint).
Its rank-four character example even has nonsummable inverses on every repeated constant-fiber compression.
To seek a strict violation of the moment test, use the two original marked involutions and their four signed intersection dimensions to bound the return moments or reduce the allowable endpoint mass.
Two [bounded-length relators with independent exponent sums](../claims/Yin_C_A0348_v1.md#statement) must already occur in the original marking.
Every action on at most seven points must factor through the abelianization by the [seven-site certificates](../claims/Yin_C_A0346_v2.md#statement).
A quotient containing a [normal \(A_6\)](../claims/Yin_C_A0346_v3.md#statement) gives the bound \(7/15\) even with the full outer action on the ten Sylow subgroups.
In groups with the stated idempotent trace comparison, [a positive regular singular gap](../claims/Yin_C_A0349_v1.md#the-size-of-a-positive-regular-gap) for the eight-label matrix cannot exceed three quarters of its norm.
The [finite-power test for the product of the two involutions](../claims/Yin_C_A0345_v2.md#statement) applies at any independently signed marking.
For a sofic group and fixed algebraic assembly, a half kernel forces an [exponential growth rate strictly above one](../claims/Yin_C_A0347_v2.md#a-quantitative-lower-bound-for-the-spectral-radius).

For a cyclic quotient of order 26 the remaining marking is \((1,10)\); at order 25 it is \((1,7)\), in both cases with four invertible coefficient matrices.
The [six- and seven-point permutation tests](../claims/Yin_C_A0306_v1.md#statement) show that every action on at most seven points has cyclic image under the half-rank hypothesis.
The [short triangle relations](../claims/Yin_C_A0309_v1.md#statement) give further exact quotients for involutory second marks at order 25 and order-three second marks at order 26.
At order 26 adjacent conjugates generate the [index-two subgroup, and killing \(t^2\) leaves exactly \(C_2\)](../claims/Yin_C_A0296_v1.md#statement).
At order 25 [three consecutive conjugates generate the whole group](../claims/Yin_C_A0298_v1.md#statement) for either choice of second mark.
Along the tested short directions the [additional nullity bound](../claims/Yin_C_A0201_v1.md#counting-zero-and-additional-parameters) is zero at order 26 and at most \(1/50\) at any additional nonzero parameter at order 25.
At order 26 test the [rank-one remainder over the actual kernel subgroup](../claims/Yin_C_A0199_v1.md#syzygies-and-the-single-denominator): one finite right relation among its row entries would rule it out, and all its spectral idempotents use one scalar denominator.
The [odd-dimensional norm](../claims/Yin_C_A0199_v1.md#subgroup-coordinates-and-the-odd-dimensional-norm) offers another test over the first inverse layer of the kernel of the same quotient.
At order 26, [nonzero first homology of the commutator subgroup with coefficients in the field of thirteen elements](../claims/Yin_C_A0203_v1.md#from-homology-to-an-actual-rotation-and-reflection) yields a genuine dihedral quotient.
Combining its two-dimensional representations with the original cyclic character gives nullity at most four thirteenths on the required normalized matrix.
For the remaining zero-homology branch, testing the bare norm after abelianization loses the obstruction: the [metabelian quotient already has a scalar solution](../ledger/Yin_L_A0083_v1.md#why-a-global-invariant-degree-does-not-detect-the-norm).
Instead use the actual coefficient supports of the proposed remainder.
Every two-by-two corner must pass the [Newton polytope equality on its own support subgroup](../claims/Yin_C_A0207_v1.md#a-necessary-support-identity-for-a-fractional-rank-witness), where a character need not extend to the ambient group.
Write \(M=H'/H''\).
The [uniform order-26 bound](../claims/Yin_C_A0237_v1.md#statement) gives nullity at most \(217/442\) whenever \(M\ne0\) for the normalized invertible corners and assembly.
The [thirteen-coordinate test](../claims/Yin_C_A0230_v1.md#statement) treats the first cyclotomic component.
On the primitive twenty-sixth component, a [short lift with half-orbit sum one](../claims/Yin_C_A0233_v1.md#a-short-lift-on-the-selected-line) excludes the additional nonperiodic ties from the initial graph.
The [finite interval](../claims/Yin_C_A0235_v1.md#statement) and the [twenty split norm divisors](../claims/Yin_C_A0234_v1.md#statement) cover the remaining simple markings.
An abelian quotient of order 24 now excludes the half increment altogether.
The [order-24 normalization](../claims/Yin_C_A0241_v1.md#all-abelian-quotients-of-order-24) reduces every candidate to cyclic degrees \(3,4\).
The [double-pole exclusion](../claims/Yin_C_A0300_v1.md#statement) and the [singular-value tail of the middle product](../claims/Yin_C_A0302_v1.md#statement) leave one simple square-zero residue on each side of the transfer.
The [compression of the residues](../claims/Yin_C_A0301_v1.md#statement) places them on the same line.
One entry then has absolutely summable coefficients, so the [six character evaluations and the support identity](../claims/Yin_C_A0303_v1.md#statement) can be applied to that same entry in the original group.
They first force the transfer to have zero trace and then exclude it.
For a fixed group with these normalized character degrees the [strict gap](../claims/Yin_C_A0307_v1.md#statement) is uniform in all four complex coefficient matrices and persists on a finite marked neighborhood.
Its numerical size remains undetermined.
The [exact attainable support traces](../claims/Yin_C_A0308_v1.md#statement) of every two-label rank-one commutator sum with both input ranks at most two give the same gap for the smaller trace.

The general four-coset obstruction uses [common Fourier coefficient level sets](../claims/Yin_C_A0318_v1.md#statement): their boundary estimates under the two adjacent translations contradict nonamenability whenever a full two-dimensional geometric tail survives.
The [residue and support reduction](../claims/Yin_C_A0322_v1.md#statement) leaves at most four group labels.
The [finite matching](../claims/Yin_C_A0325_v1.md#matching-the-two-actual-supports) then yields either a positive relation of length four on two generators or one of three explicit pairings, including the [square reversal](../claims/Yin_C_A0324_v1.md#statement).
The [perfect two-generator examples](../claims/Yin_C_A0315_v1.md#statement) have arbitrarily long windows and give arbitrarily small bounds in neighborhoods of markings with no nontrivial scalar characters.
For larger matrices, under the stated group and pencil hypotheses, test the [sum of the leading residue ranks](../claims/Yin_C_A0304_v1.md#statement) or the [cofinite support of a bounded scalar compression](../claims/Yin_C_A0305_v1.md#statement) against equality at one quarter of the matrix size.

At orders 25 and 26 a half increment still requires \(H'\) to be perfect.
At order 26 test whether a row of the original companion remainder admits a nonzero polynomial syzygy over this perfect subgroup.
Over the original commutator subgroup, [elimination in the thirteen-dimensional norm](../claims/Yin_C_A0213_v2.md#removing-a-cyclic-pair-of-coordinates) produces a nonzero scalar of fractional rank by inverse layer six or a scalar norm by layer seven.
In the scalar norm branch with solution \(b\), any nonzero two-sided group-ring clearing of \(b\) would give a nonzero scalar with half-dimensional kernel on the index-thirteen subgroup.
Test the denominators of the actual norm solution against this [clearing obstruction](../claims/Yin_C_A0213_v2.md#two-sided-denominators-in-the-scalar-branch).
At order 25, the [five-sheeted subgroup](../claims/Yin_C_A0206_v1.md#the-two-cyclic-covers) must have zero first homology over the field of two elements.
Otherwise its signed five-coordinate representation gives the [strict bound of 108 over 250](../claims/Yin_C_A0204_v1.md#five-signed-permutation-coordinates).
The remaining twenty-dimensional constituent supplies two actual sign evaluations on twenty-five coordinates.
A [triangular minor and rank comparison](../claims/Yin_C_A0208_v1.md#the-linear-coefficient-and-the-constant-submatrix) give nullity at most two fifths under invertibility of the single corner \(A\).
Thus the commutator subgroup itself must have zero binary homology at a half-rank input.
Nonzero [ternary homology](../claims/Yin_C_A0209_v1.md#statement) gives the sharper bound \(8/25\) with the same single invertible corner.
Write \(S\) for conjugation by \(s\) on \(M\).
At half nullity the [fifth cyclotomic quotient](../claims/Yin_C_A0215_v1.md#statement) vanishes, so \(\Phi_5(S)\) is onto and \(\Phi_{25}(S)M=0\).
In fact the [uniform gap at order 25](../claims/Yin_C_A0229_v1.md#statement) excludes every nonzero \(M\).
The quartic characters are covered by the [Euclidean lattice threshold](../claims/Yin_C_A0218_v1.md#numerical-consequence-for-the-twenty-fifth-component) and [Gaussian periods](../claims/Yin_C_A0220_v1.md#the-five-periods-of-the-trace).
For the remaining characters the [circulation norms](../claims/Yin_C_A0225_v1.md#the-norm-calculation-and-the-cycles-descending-modulo-five) detect possible ties of minimum matchings.
After reversing a minimum flow, each recurrent component for a character avoiding the exceptional ties is a [single cycle carrying an infinite-order group element](../claims/Yin_C_A0226_v1.md#why-each-recurrent-component-has-a-single-cycle).
The [split divisor certificates](../claims/Yin_C_A0227_v1.md#the-finite-endpoint-certificates) and [finite quadratic interval](../claims/Yin_C_A0228_v1.md#extension-of-the-quadratic-certificate) cover the other markings.
Thus any half witness must have a perfect commutator subgroup \(N=H'\), and all solvable quotients factor through \(C_{25}\).

On this perfect subgroup the [fourteen-dimensional companion remainder](../claims/Yin_C_A0222_v1.md#the-companion-over-the-actual-commutator-subgroup) has rank \(3/2\).
Eliminating any of its entries as a pivot gives an actual two-by-two group-ring submatrix on \(N\) with Schur rank in \((0,1/2]\).
Test whether the [two-sided nonvanishing](../claims/Yin_C_A0222_v1.md#polynomial-rows-and-columns-at-rank-below-two) of the remainder is compatible with the supports in these submatrices.
For positive two-column Gram compressions, the [center-valued supremum](../claims/Yin_C_A0232_v1.md#adding-one-monomial-in-the-original-group) describes precisely when their Schur ranks approach one half.
If the support subgroup admits finite simultaneous avoidance of mixed word relations, [two three-by-three matrices in a common group element](../claims/Yin_C_A0236_v1.md#matching-a-finite-trace-moment-in-the-original-group) have total nullity tending to zero along suitable substitutions.
Test for a uniform gap in the positive values of this total, which would return both companion projections to the second scalar inverse layer of the original subgroup.
In the nonsolvable quotient direction, a [marked icosahedral quotient](../claims/Yin_C_A0223_v1.md#statement) already excludes half nullity in the normalized problem.
The [perfect-commutator examples](../claims/Yin_C_A0224_v1.md#the-numerical-bounds) have the same critical marking and arbitrarily small upper bounds from their marked triangle quotients.
Test perfect subgroups which admit neither this marked representation nor a known two-by-two integrality theorem.

For small or trivial abelianization, test [two-dimensional unitary representations with fixed spectra on the marked generators](../claims/Yin_C_A0194_v1.md#normal-form-for-a-pair-of-unitary-matrices).
Two reflections generating a dihedral quotient with rotation order at least three already [exclude half rank](../claims/Yin_C_A0200_v1.md#the-action-of-the-block-swap-on-the-remaining-image) under scalar injectivity.
For other finite presentations evaluate the [full relator matrices in one phase parameter](../claims/Yin_C_A0195_v1.md#finite-relators-and-the-exact-count).
On marked groups mapping onto the [perfect triangle examples](../claims/Yin_C_A0194_v1.md#an-explicit-perfect-marking), the resulting bounds at every coefficient size require no scalar hypothesis for the normalized rectangles.
The examples themselves have [known all-matrix integrality](../ledger/Yin_L_A0082_v1.md#the-surface-subgroup-and-its-central-extension); the unitary estimate also applies to their marked preimages.
For longer words the [column estimate](../claims/Yin_C_A0202_v2.md#column-widths-and-interpolation) permits repeated group endpoints in the chosen finite expression.
In particular the [mixed Schur family](../claims/Yin_C_A0202_v2.md#a-long-mixed-schur-family-on-the-perfect-marking) allows perturbations with arbitrarily many support elements.

For \(K=\langle t\rangle\) compare the powers of \(s\) modulo consecutive conjugates of \(K\).
The [scalar window](../claims/Yin_C_A0181_v1.md#the-equations-on-the-window) controls a singly occurring label, and the [matrix window](../claims/Yin_C_A0183_v1.md#transfer-matrices-and-equality) controls the rank-two transfer even with unbounded entries.
Five distinct cosets exclude half nullity.
At four, half nullity forces the ordered norm \(M(t_3)M(t_2)M(t_1)M(t_0)=s^4 I_2\), where \(t_i=s^it s^{-i}\).
The [outer cut](../claims/Yin_C_A0186_v1.md#a-constant-point-correspondence-in-a-two-dimensional-transfer) forces the normal closure of \(t\) to have index exactly four and each ordered subgroup product to contain \(s^4\).
The [middle cut](../claims/Yin_C_A0188_v1.md#regular-fourier-support-of-the-cut) forces a nontrivial square in the intersection of the subgroups generated by the first and last two conjugates.
When that intersection is nonabelian or its conjugation action is nontrivial, test the relative matrix norm there and the [winding equation on characters of the normal subgroup](../claims/Yin_C_A0187_v1.md#differentiating-inside-the-regular-trace), including characters which do not extend to the original group.
For windows with at most three distinct cosets, equality at four supplies no constraint.
Test the [Gram matrix of alternating words](../claims/Yin_C_A0185_v1.md#testing-the-common-fixed-vectors) by combining the actual coefficients at each group endpoint; even an absence of short collisions gives a strict half bound for unitary coefficient changes of basis.

For mixed inputs in the congruence double, the [two-sided cycle theorem](../claims/Yin_C_A0165_v1.md#statement) proves full rank for both the two-state and three-state tests and for cycles of arbitrary length with the given nonidentity closing words.
For identity closing words, [changing the finite quotient](../claims/Yin_C_A0170_v1.md#two-triangular-vertex-corners) proves full rank with one nonedge correction in each vertex, allowing edge Laurent additions. The [remaining corner tests](Yin_S_A0012.md#route) involve sums of distinct nonedge translations.
The half-kernel parity and fixed-support gap tests below remain applicable to individual inputs. The growth of support in a wreath product limits use of a uniform gap.

## Current structural investigation

On 12 November 2026, Yin directed the work toward the full problem or its amenable case through essential algebraic and analytic structure, without exploratory tests of concrete examples.
This supersedes the earlier immediate priority on particular trinomials, cycle classes and trial pencils; their proved mathematics remains retained below.
The [structural reassessment](../ledger/Yin_L_A0030_v1.md) starts from the known amenable Atiyah/domain equivalence and distinguishes the completed analytic localization from the unresolved scalar algebra.
Its [two-term index calculation](../ledger/Yin_L_A0030_v1.md#why-the-existing-finite-free-complex-has-no-usable-index) shows why the free complex defined by a scalar multiplier only cancels equal unknown kernel and cokernel masses.
The [projective-trace comparison](../ledger/Yin_L_A0030_v1.md#what-the-known-trace-theorem-sees) locates the missing input in the principal annihilator, since the integer trace of finitely generated projectives is already established for this group class.
The [finite projective resolution interface](../claims/Yin_C_A0001_v2.md#the-finite-projective-resolution-interface) gives an exact sufficient homological certificate, but its existence is not derived from the two group hypotheses.
The [rank comparison and representation-uniqueness checks](../ledger/Yin_L_A0030_v1.md#why-the-available-rank-comparison-does-not-close-the-problem) rule out using the selected sources to supply that missing premise without additional work.

The next useful step must establish a group-specific implication toward such a certificate or a direct exclusion of finite multiplicative cancellation.
The [bounded homological test](../ledger/Yin_L_A0030_v1.md#finite-cohomological-dimension-does-not-supply-finite-generation) separates a finite bound \(d=\operatorname{cd}_{\mathbb C}G\) from the \(FP_{d-2}\) property of the particular annihilator when \(d\ge2\).
The [syzygy tail recurrence](../ledger/Yin_L_A0030_v1.md#an-infinite-coherent-resolution-can-preserve-the-fractional-tail) shows that an infinite resolution by finite projectives can keep the same fractional mass indefinitely; one needs termination, vanishing tail dimensions, or another independent certificate.
The [projective-part test](../ledger/Yin_L_A0030_v1.md#a-nonzero-projective-part-would-already-suffice) offers the alternative of constructing a single nonzero finite projective submodule, whose existence remains unproved.
Another formulation of the same zero-divisor condition, normalized finite-rank convergence alone, or an arbitrary kernel encoding does not count as that step.
No general amenable solution or new group class is claimed.

The [analytic alternative](../claims/Yin_C_A0014_v2.md#bounded-coefficient-mass-suffices-without-norm-convergence) asks for a bounded coefficient-mass subsequence of explicit approximants instead of a finite algebraic resolution.
Its Fatou argument reaches an \(\ell^1(G)\) idempotent without assuming a spectral gap.
The [bounded rational output calculation](../ledger/Yin_L_A0031_v1.md#bounded-rational-output-versus-bounded-inverse-gates) shows why a finite kernel generator alone still leaves an unbounded inverse gate and does not supply this certificate.
The [global-filter obstruction](../claims/Yin_C_A0014_v3.md#global-filter-boundedness-on-invertible-inputs) now proves that the prescribed heat/Euler family cannot supply a universal amenable certificate.
The [principal Banach annihilator calculation](../ledger/Yin_L_A0031_v2.md#principal-annihilators-and-local-projection-constants) shows that a hypothetical nonzero kernel forces an uncomplemented principal annihilator and divergent local projection constants.
This is a necessary geometric pathology, not a proof that complementability follows from the group hypotheses.

The [complete KLS17 audit](../audits/literature/KLS17/Yin_U001.md#exact-torsion-free-use-and-remaining-research-obligations) distinguishes the existing group-ring projective trace theorem from generation of K_0 of the actual affiliated division closure.
Its projective criterion requires both semisimple Artinian structure and surjectivity from finite-subgroup projectives; torsion-freeness specializes the latter source to the coefficient field but establishes neither missing property.
The [amenable induction argument](../claims/Yin_C_A0015_v1.md#scope-for-the-torsion-free-problem) reduces a single nonzero scalar pivot to establishing \([D/aD]\in\mathbb Z[D]\) independently.
Finite generation of an annihilator alone supplies no such relation, and the [general source implication](../audits/literature/KLS17/Yin_U001.md#why-condition-3-has-not-been-cleared) remains unresolved.
The structural priority remains to produce a finite projective part or resolution for the individual kernel, or another independent certificate of its dimension, rather than restating the equivalent whole-closure criterion.
Adjoining arbitrary relative inverses or kernel projections to a larger regular ring does not prove the required generation or identify that ring with the actual division closure.

For the universal task, [exact powers in a torsion-free wreath product](../claims/Yin_C_A0017_v2.md#exact-scalar-powers) give a way to use the regular trace without first obtaining cyclic generation of \(G_0(D)\).
A singular actual pivot of nullity \(0<\alpha<1\) would give positive finite group-ring matrices of nullity exactly \(\alpha^n\) in one finitely generated torsion-free ICC group.
Consequently even a group-dependent lower bound for positive nullities on this test family would suffice, provided it is uniform over the inputs in each group.
In the amenable scalar group-ring case, [minimum annihilator support](../claims/Yin_C_A0017_v2.md#minimum-support-of-an-annihilator) grows as \(s^n\) along the same construction, so the finite-support existence theorem alone gives no subexponential support bound.
An independent structural estimate on these explicit kernels or a finite projective extraction for the original principal annihilator remains the missing input.

The [three-point comparison](../claims/Yin_C_A0018_v1.md#statement) tests the original group using finite Hermitian matrices with one varying diagonal entry.
For a column increment \(d\), its [explicit witness](../claims/Yin_C_A0018_v1.md#a-witness-over-the-original-group-ring) has excess nullities \(d,1-d,0\) at \(0,1,2\).
Orthogonality bounds their sum by one, allowing both to be positive. The positive normalized test isolates scalar injectivity.
The [wreath-product path and fixed pencil](../ledger/Yin_L_A0033_v1.md) describe the stronger pattern of a dense set of exceptional parameters after a hypothetical failure is transported to a different group.

The [cyclic-coset estimate](../claims/Yin_C_A0019_v1.md#statement) excludes a zero product when each factor occupies at most two cosets of an infinite cyclic subgroup, even with arbitrarily many terms.
It also excludes covers of sizes two and three when both set stabilizers are trivial: the respective lower rank bounds \((\sqrt5-1)/2\) and \(\sqrt2-1\) sum to more than one.
Schweitzer's [small-support results](https://doi.org/10.1515/jgt-2013-0017) constrain support cardinalities over the rationals. The coset calculation uses the arrangement of the supports over the complex numbers.
For larger covers, the [joint Fourier estimate](../ledger/Yin_L_A0036_v1.md#the-overlap-inequality) uses the orthogonality of the ranges of \(a^*\) and \(b\) to exclude simultaneous near-minimal ranks when the two stabilizers intersect trivially.
At four cosets per factor those two leakage estimates allow both ranks to equal one half.
The [coefficient-localization theorem](../claims/Yin_C_A0024_v1.md#statement) extracts the smallest subgroup carrying the complementary projections from zero-sum partitions of the actual product fibers.
This finitely generated subgroup must have finite abelianization, for either choice of coset orientation on each support, even with up to five cosets on each side.
A character of the group generated by the shared differences must therefore preserve cancellation separately at each row height within an occupied coset.
For the right-cover/left-cover pair, removing exterior Laurent gcds gives [support-minimal annihilators](../claims/Yin_C_A0020_v1.md#statement) whose collision subgroup is generated by the differences on either side.
The [four-column relation and strict dimension estimate](../claims/Yin_C_A0021_v1.md#statement) determine the finite Laurent kernel on each of the two windows.
In that same orientation, the [double-coset coefficient equations](../ledger/Yin_L_A0037_v1.md) require a cell in a row and a column of maximal widths whose mixed double coset contains at least three cells. If widths are constant on each side, a mixed double coset must contain at least five cells.
The [exposed-coefficient bounds](../claims/Yin_C_A0022_v1.md#statement) also test weights that need only respect the finite multiplication table. For entirely paired fibers one can test consistency by the parity of integral relations and, if a half-rank solution exists, choose one with all coefficient moduli one.
Independently of the second factor, the [fourth-moment rank bound](../claims/Yin_C_A0023_v1.md#statement) gives rank at least \(4/7\) when the twelve ordered off-diagonal double cosets of one factor are distinct and the four conjugate cyclic subgroups have a common pairwise intersection. The [full moment calculation](../ledger/Yin_L_A0038_v1.md) also applies to overlapping classes with their actual coefficient phases.
For actual fibers with three terms, the [cubic coefficient obstruction](../claims/Yin_C_A0025_v1.md#statement) tests whether the two-term cancellations already force their three moduli to agree. If they do, the three phase ratios must have order three, giving an integer-lattice test on the same finite table.
In a three-term equation whose first ratio \(\zeta\) is fixed, the remaining ratio is \(-(1+\zeta)\) even when its exponent difference is outside the binomial saturation.
The [unit and prime-norm test](../claims/Yin_C_A0026_v1.md#coefficient-table-and-statement) compares this forced value with units propagated from other multiterm equations, and gives an exact polynomial test with one residual direction.
In the [Nielsen–Soelberg table](../claims/Yin_C_A0031_v1.md#statement), three actual double fibers force a pair in an actual triple to cancel already. Both exterior covers have four occupied cosets, their difference double cosets repeat, and the common difference group has finite abelianization.

The [higher moments and coefficient concentration bound](../claims/Yin_C_A0027_v1.md#statement) test either factor without assuming independent group coefficients.
The [Promislow calculation](../ledger/Yin_L_A0039_v1.md) gives a four-coset example where the fourth moment alone misses the strict rank bound.
The [analytic-family and phase test](../claims/Yin_C_A0028_v1.md#statement) applies when a nonhomogeneous triple or several coefficient polynomials preserve a common curve. The average over its boundary phases uses actual cancelling specializations.
For a fixed table, [componentwise sampling](../claims/Yin_C_A0030_v1.md#statement) detects a half pair almost surely on its smooth component if one exists there. The projective [dimension test](../ledger/Yin_L_A0040_v1.md) excludes components whose boundary would force a factor onto too few support points.
For amenable groups one can also [test the same group and supports in growing residue characteristics](../claims/Yin_C_A0029_v1.md#statement) through uniform finite-window comparisons.
On the [twelve-by-twelve extension](../claims/Yin_C_A0035_v1.md#an-identity-using-five-double-fibers), five doubles and a Laurent linear combination of two triples and one quintuple leave a single nonzero term.
All 37 binary equations allow a six-parameter family in which the ratios inside each of those larger fibers vary.
The original supports remain subsets of the enlarged supports, so the two shared differences generating \(G_3\) still occur and its finite abelianization still excludes a nonzero integer character.
On the [eight-by-twelve table](../ledger/Yin_L_A0044_v1.md#solving-the-triples-with-variable-ratios), six variable-ratio triples and all the binary equations admit full-support solutions, but a further coefficient stays nonzero.
These groups have a [known domain result](../audits/literature/NS24/readme.md#the-subsequent-domain-result).
For another table, [elimination of one factor](../claims/Yin_C_A0032_v1.md#full-support-and-rank-strata) gives exact minor tests, including a two-direction test that handles curves and isolated solutions.
The [boundary-support calculation](../claims/Yin_C_A0033_v1.md#cutting-a-component-by-product-coordinates) bounds component dimension by combined support minus sixteen and checks individual Newton edges on two-parameter curves.
For a component satisfying every equation, [window ranks and finite moments](../claims/Yin_C_A0034_v1.md#statement) can exclude two half ranks.
On fixed amenable supports every negative instance has a finite window certificate, with no uniform size bound supplied by the argument.
Finding an exclusion that works over all remaining torsion-free four-coset tables is open.
Finite abelianization of the difference group still permits a character on an index-two subgroup, reversed by the other coset.
The [two-by-two restriction and Schur coefficient test](../claims/Yin_C_A0037_v1.md#statement) converts such a character into a half-rank criterion when a leading group term is a unit as specified there.
In the [twelve-row calculation](../claims/Yin_C_A0037_v1.md#the-second-coefficient-on-the-actual-twelve-row-support), the first two coefficients vanish identically on the binary family, but the next one certifies full rank on an open subset.
The next structural test is an intrinsic difference group admitting this index-two character beyond the known-domain example, or a characterization of which support arrangements supply the required leading pivot.
The separately selectable [lifting investigation](Yin_S_A0008.md#which-equations-can-discriminate) seeks a scalar counterexample directly from a finite-characteristic input.
The [exact projection norms on product windows](../ledger/Yin_L_A0035_v1.md) show that a subexponential estimate would already require additional structure on the finite annihilator in a single factor.
On the counterexample side, the [common-label rank calculation](../ledger/Yin_L_A0034_v1.md) excludes a rank-one complex weighting on the full prescribed type array in Ope26f.
For the original and balanced cyclic matching laws, the [actual group-product equations](../claims/Yin_C_A0050_v1.md#statement) also exclude a complex zero product on the same two collected supports with probability tending to one.
The [exceptional matching question](Yin_S_A0008.md#when-can-a-whole-color-disappear) asks whether collisions of vertex labels can realize the sparse cyclic obstruction.
On the pattern-free four-line groups, [hyperbolicity and reduced assembly](../ledger/Yin_L_A0054_v1.md#from-hyperbolicity-to-integral-traces) give exact integrality for closed-range complex matrices.
The ranks of each fixed word matrix also converge to the integer free-group rank as the graph sizes increase.
For nonclosed-range matrices, investigate the [spatial decay of the actual kernel projection](../ledger/Yin_L_A0055_v1.md#proof-and-the-obstruction-at-a-fractional-trace): a finite weighted square sum with exponent \(3+\delta\), \(\delta>0\), suffices on each such group and requires no uniform spectral gap.
The [endpoint-weighted paired-word sums](../claims/Yin_C_A0057_v1.md#argument) test this condition by taking the moment limit at each fixed spatial scale first.
Uniformly bounding the weighted mass of the unmodified powers would already force closed range, and [ordinary return moments near the spectral edge](../claims/Yin_C_A0056_v1.md#a-common-spectral-interval-for-a-fixed-word-matrix) supply a separate gap test.
For a fixed word matrix on a sequence of good groups the [free projection comparison](../ledger/Yin_L_A0057_v1.md) controls its weighted mass on growing finite windows.
For all word degrees at once, the [restricted-turn estimate](../claims/Yin_C_A0059_v1.md#bounded-path-systems-with-some-comparisons-replaced-by-an-alphabet-restriction) gives actual embedded free subgroups on any 62 marked inverse pairs, or 64 when at most two mixed pairs occur, with probability tending to one.
All rectangular matrices over one such subgroup have an integer kernel dimension and an [exponentially weighted square-summable kernel projection](../claims/Yin_C_A0058_v1.md#argument), even at nonclosed range.
The same holds after multiplying the rows and columns by arbitrary group elements: the kernel projection is then a diagonal unitary conjugate, which shifts its finitely many entries on the left and right by bounded word distances.
On one fixed group, the [endpoint moments with squared return increments](../claims/Yin_C_A0062_v1.md#argument) bound the whole weighted tail beyond each radius by the remaining terms of one series.
A schedule making this series finite exists exactly when the projection has the required spatial moment.
Two whole-group constructions verify the estimate at nonclosed range with explicit spectral exponents.
There are also [whole-group examples with no nonzero finitely supported null vector](../claims/Yin_C_A0064_v1.md#statement).
For these a gapped row operator with the same kernel gives a geometric bound on all later endpoint moments from a single finite return moment.
For an individual group the [coefficient test on a finite power](../claims/Yin_C_A0069_v1.md#statement) gives both bounds directly from the original matrix when the matrix of absolute sums over endpoint fibers has spectral radius at most one in suitable constant coordinates.
The finite components reconstruct the kernel projection and infinite components give a squared time-error bound of order \(k^{-1/2}\).
The [polarized first-return formula](../claims/Yin_C_A0067_v1.md#argument) handles arbitrary complex coefficients and compares the weighted exterior norm to signed time sums at each individual endpoint.
On the four-line group itself, [integer rows with a massive walk Green kernel](../claims/Yin_C_A0074_v1.md#taking-the-signed-time-sum-at-its-endpoint) have nonzero signed means at every nonidentity endpoint and an exponentially decreasing weighted tail despite failing every finite-power test.
Already in their first real diagonal coordinate, the [smaller of the positive and negative temporal contributions](../claims/Yin_C_A0074_v1.md#cancellation-in-the-single-coordinate-with-nonzero-residual-at-every-endpoint) has infinite weighted square sum outside every ball for exponents above three.
The coisometric two-channel example in the [finite-time first-return calculation](../claims/Yin_C_A0073_v1.md#a-nonzero-signed-endpoint-and-the-rate-of-its-raw-first-mean) explicitly cancels the leading time bias at a nonzero coefficient.
For arbitrary inputs the cumulative signed return differences satisfy a [joint square bound across time and endpoints](../claims/Yin_C_A0076_v1.md#the-joint-square-bound-across-time-and-endpoints).
If scalar dyadic return differences decay as time to power \(-\alpha\), \(0<\alpha<2\), a shell of radius \(R\) needs time only through \(O(R^\kappa\log R)\) for the stated truncation estimate whenever \(\kappa\alpha>\beta\).
When the collected row product \(AA^*\) is supported on a verified free subgroup, the [exact power identity on cosets](../claims/Yin_C_A0082_v1.md#collecting-equal-endpoints-before-applying-a-subgroup-estimate) proves a summable exterior bound for the signed arrays of the original probes, even for matrices and projections requiring the entire group.
If the matrix instead has a [full-row-rank cyclic Laurent minor](../claims/Yin_C_A0081_v1.md#statement), collecting coefficient columns by cyclic coset determines the gapless factors and gives the shell estimate even in examples with row products generating the whole group.
Outside these classes the [widened-shell conjugation estimate](../claims/Yin_C_A0080_v1.md#signed-estimates-on-widened-shells) reduces the required sum to differences of original finite products at conjugate endpoints.
For matrices with finite column combinations giving full Laurent blocks along pairwise nonconjugate maximal cyclic subgroups, [separation of the small spectral intervals](../claims/Yin_C_A0087_v1.md#angular-separation-and-the-gram-lower-bound) constructs a surjective row factor.
It gives a summable signed exterior even in a nonclosed example for which no group-ring right column combinations produce a common full-rank cyclic block.
One can also [insert four perturbed translation commutators into the original finite products](../claims/Yin_C_A0089_v1.md#finite-products-and-contraction-off-the-identity).
If these translations reduce the kernel and their total perturbation norm is below the conjugation contraction margin, the projection has exponential spatial decay.
With a dyadic return rate this bounds the original conjugate-endpoint differences and the finite first-return sums.
More generally the same estimate only needs the weighted square sum of the perturbed differences on widened shells.
The [example with positive spectral exponent \(1/4\)](../claims/Yin_C_A0089_v1.md#a-nonclosed-example-with-a-whole-group-row-gram-and-projection) has a row Gram and a projection that each require the whole group.
The [finite kernel and cokernel bounds](../claims/Yin_C_A0084_v1.md#statement) can certify sufficient temporal precision without a known return exponent when finite null vectors generate either Hilbert kernel.
Controlling the retained signed contributions over all distant shells for an arbitrary matrix still needs a spatial estimate.
On a different group \(H\times\mathbb Z^4\), with \(H\) any fixed four-line group, [the lattice calculation](../claims/Yin_C_A0068_v1.md#grouped-endpoints-and-adjacent-times) gives polynomial tails for a projection that has no closed-range representative.
The dimension-three comparison there gives identical row products and scalar return moments with opposite answers for every spatial exponent above three.

## Mechanism and obstruction

The [F0001 strategy comparison](../ledger/Yin_L_A0069_v1.md#what-transfers-from-the-f-tasks) selects a direct use of the normal-generator rationality criterion on a cyclic edge and a complementary [unitary deformation of the original regular operator](Yin_S_A0012.md#route) for overlapping coefficient groups.
For the first Schur step, that deformation preserves the desired trace on an infinite set of phases while yielding full corner pivots at a specialization.
It works for [repeated denominators with compatible upper entries and lower border](../claims/Yin_C_A0123_v1.md#the-finite-inverse-layer).
For all matrix sizes, the [cyclic-edge transfer](Yin_S_A0005.md#cyclic-edge-support-through-a-regular-group-action) instead uses relative Følner sets to prove rationality of the expected graph support.

For [Yin's inverse layers](../audits/literature/Yin20/Yin_U002.md#61-definition-iv55-and-all-parts-of-remark-iv56), write \(P_j(G)\) for scalar injectivity on all nonzero members of layer \(D_j(G)\).
Under \(P_0(G)\), invertibility of a nonzero \(d-ca^{-1}b\) is the rank-two question.
When the support group has an infinite cyclic quotient with kernel \(K\), [faithful height expansion](../claims/Yin_C_A0205_v1.md#realizing-the-height-expansion-faithfully) gives \(P_j(G)\iff P_j(K)\) at each fixed depth.
Assuming \(P_{j-1}(K)\), a failure at depth \(j\) yields a nonzero coefficient in \(D_j(K)\) whose rank is at most the rank of the offending scalar.
At depth one the leading pivot coefficient may be supported on a coset of an amenable subgroup commensurable with a subgroup of \(K\) commensurated by \(G\).
Under \(P_0(K)\), [clearing the right denominators](../claims/Yin_C_A0211_v1.md#right-fractions-for-commensurable-amenable-subgroups) gives the zero-or-unit alternative for the Schur scalar for arbitrary off-diagonal inputs.
The same conclusion applies when the [algebra generated by the actual conjugate pivots](../claims/Yin_C_A0211_v1.md#fractions-of-the-actual-conjugates) is a right Ore domain, including some pivots whose support differences generate a nonabelian free group.
For other pivots, examine the denominators of successive exposed coefficients in the kernel group.
If the Schur scalar has rational rank \(p/q\) strictly between zero and one, [free cyclic extension](../claims/Yin_C_A0124_v1.md#the-kernel-projection-and-its-approximants) puts its exact kernel projection in \(D_{1+p}(G*\mathbb Z)\).
A direct sum with nullity at least one [loses a coordinate](../claims/Yin_C_A0124_v1.md#removing-a-coordinate-from-the-direct-sum) at the next layer, including at equality.
For a rectangular \(X\) in layer \(j\) of rank \(p/q\) in lowest terms, [\(q\) copies attain inner rank \(p\)](../claims/Yin_C_A0239_v1.md#inner-rank-and-the-unit-class) already in layer \(j+p\) of the free cyclic extension.
The [original polynomial Gram test](../claims/Yin_C_A0239_v1.md#the-exact-original-infimum) has zero nullity infimum precisely when the center-valued rank of \(X\) is constant.
For an original first Schur input its size is \(p+q\), and a positive gap on the strictly positive test nullities gives the same factorization and divisibility in the original group.
For each fixed divisor \(d>1\), excluding all rational ranks with reduced denominator divisible by \(d\) across torsion-free groups is [equivalent to excluding unital \(M_d(\mathbb C)\) in finite scalar inverse layers](../claims/Yin_C_A0242_v1.md#statement).
The same equivalence identifies the obstruction with divisibility of the unit by \(d\) in algebraic \(K_0\) of the actual division closure.
One noninteger rational rank would propagate to [every rational nullity in a single group](../claims/Yin_C_A0248_v1.md#statement), so universal exclusion of unit divisibility by two alone rules out all rational counterexamples.
For an irrational input the interval construction alone gives equal projective summands in the star-regular closure.
The [full range theorem](../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities), independently reviewed in [R201 v2](../audits/reviews/Yin_R_A0201_v2.md#all-real-nullities), now gives every matrix size in the actual rational-coefficient division closure of a single finitely generated torsion-free group.
Its two successive wreath products and solvable length comparison allow the group to change.
Universal exclusion of the half-dimensional rank or of the two-by-two matrix units is therefore sufficient for the entire conjecture.
The forward construction can use \(G*\mathbb Z\), and the reverse construction from divisibility gives a group-ring matrix of rank \(a+1/d\) in the very group where the divisibility occurs.
For a first Schur scalar of rank \(1/q\), test for algebraic matrix units of size \(q\) already in \(D_2(G*\mathbb Z)\).
In the original group, [locality of the division closure](../claims/Yin_C_A0268_v1.md#statement) is exactly exclusion of a positive rational contraction with both endpoint atoms.
A nontrivial Schur kernel of scalar center-valued rank forces an equal-atom witness in the next layer or strictly positive nullities tending to zero in one fixed polynomial matrix size.
When either the first row or the first column has closed range, [its bounded Gram scalar](../claims/Yin_C_A0269_v1.md#the-row-and-column-gram-scalars) has the exact Schur rank in the first layer.
If it generates the full reduced group algebra as a closed ideal, a pair of equal atoms already occurs in the original second layer.
In the particular free cyclic extension the earlier argument at irrational rank still gives positive contractions fixing the kernel with arbitrarily small error in the rank metric.
The next group-specific issue is whether the original kernel projection, now known to be a bounded rational element upstairs in the rational case, can be obtained or excluded in the original group.
The [amplified comparison](../ledger/Yin_L_A0070_v1.md#a-finite-tracial-comparison-inside-one-factor) gives full inner rank at every multiplicity and inverse depth for a scalar-injective polynomial tuple and exhibits a separate failure of descent for an atomic scalar law.
At nullity one half, an [original-group test](../claims/Yin_C_A0125_v2.md#group-ring-witnesses-and-the-exact-projection) uses a positive three-by-three group-ring matrix for each finite sum of translations.
Under center-valued trace \(\tfrac12 1\), either one test is injective or the same family has arbitrarily small strictly positive nullities.
When nonidentity words in the free cyclic extension of the support subgroup can be kept nonidentity under one substitution, [individual group translations](../claims/Yin_C_A0238_v1.md#transferring-the-moment-by-finitely-many-word-tests) suffice for this alternative.
The free half-projection moment gives a finite list of word tests for each prescribed error.
One injective test puts the projection and [algebraic matrix units](../claims/Yin_C_A0125_v2.md#algebraic-matrix-units-from-a-single-inverse) in the second inverse layer using a single additional Gram inverse.
In the free cyclic extension that conclusion holds for every original half-dimensional Schur kernel, making indivisibility of the unit class by two in the second layer a sufficient exclusion criterion.
In the original group, [finite-index or finite-coset conditions](../ledger/Yin_L_A0071_v1.md#central-fourier-coefficients-and-finite-index) give discrete test nullities or exclude a subgroup-supported kernel.
The [faithful nonregular representation of a free group ring](../claims/Yin_C_A0126_v1.md#why-the-kernel-projection-fails-to-descend) shows that torsion-freeness, scalar injectivity and the Schur form still admit a half-dimensional kernel missing from every original layer when the trace changes.
For a fixed support of the variable group-ring coefficient, [algebraic rank strata](../claims/Yin_C_A0128_v1.md#exact-and-positive-defects-on-a-fixed-support) give a constructibility criterion for a positive gap.
Across all supports, a hypothetical half kernel supplies [explicit shift polynomials](../claims/Yin_C_A0127_v1.md#the-fixed-schur-matrix) with strictly positive nullities tending to zero for the same matrix in the regular wreath product.
The [wreath-product scalar test](../ledger/Yin_L_A0072_v1.md#the-scalar-hypothesis-under-wreath-extension) locates the additional hypothesis precisely at the finite direct powers of the original group.
For parity, [odd stabilization](../claims/Yin_C_A0129_v1.md#odd-stabilization) reduces divisibility to anticommuting involutions in an odd matrix size over the second inverse layer.
The [comparison using a different trace](../claims/Yin_C_A0130_v1.md#the-two-behaviors-of-the-fixed-schur-kernel) simultaneously realizes strictly positive small defects, an exact exchange, and an even unit in a faithful scalar-injective representation.
When all the entries lie in a two-dimensional complex space, the [field generated by one coefficient ratio](../claims/Yin_C_A0116_v1.md#rational-functions-and-schur-complements) gives exact ranks in every size.
All Schur complements and their nonzero pivot inverses in this calculation stay within one additional inverse layer.
Every two-by-two input [reduces by polynomial diagonal operations](../claims/Yin_C_A0116_v1.md#reducing-every-two-by-two-input-to-three-coefficients) to three coefficients in its original layer.
The remaining scalar is \(1+(a^{-1}c)(a^{-1}b)\) with \(a,b,c\) linearly independent.
The finite tracial comparison gives rank one half already in this exact form, leaving the additional structure of the group trace as a necessary input for this approach.
For rows supported on freely placed factors, a [commutator with a projection on reduced words](../claims/Yin_C_A0111_v1.md#argument) extracts a scalar from a single original row whenever the predicted rank fails.
For arbitrary supports, a nonzero polynomial row and column with \(uAv=0\) [force the Schur complement to have integer rank](../claims/Yin_C_A0113_v1.md#argument).
An obstruction would consequently give two freely generating algebra elements in every nonzero group-ring row combination of \(A\).
Both integer ranks can occur when this method finds no such relation.

At any fixed inverse depth the [two-graph formula for affiliated ratios](../claims/Yin_C_A0115_v1.md#two-bounded-graph-rows) gives the first Schur step on freely placed row subgroups from the scalar hypothesis at that depth.
With one independent input having no eigenvalues, [successive fractional linear substitutions](../claims/Yin_C_A0115_v1.md#reusing-one-coefficient-algebra-through-arbitrary-inverse-depths) may reuse the same coefficient subalgebra through arbitrarily many inverse gates.
An independent torsion-free abelian direct factor [preserves each individual \(P_j\)](../claims/Yin_C_A0114_v1.md#the-rank-at-a-generic-phase-for-a-finite-inverse-expression).
If two free vertex groups share an additional central cyclic direct factor, the only nontrivial singular case for their two rows has [one common central rational coefficient ratio](../claims/Yin_C_A0114_v1.md#two-rows-sharing-the-central-cyclic-subgroup).
For unrestricted coefficients, the [two scalar nullities in a wreath product](../claims/Yin_C_A0112_v1.md#the-scalar-pencil-and-its-exact-nullities) detect partial kernels without raising the inverse depth.
The dyadic construction there reduces the general induction step to an independent lower bound on the positive nullities in the specified finite spans.
Moreover [one repeated scalar denominator](../claims/Yin_C_A0117_v1.md#rewriting-the-actual-inverses) suffices throughout any finite expression at the next layer.
The corresponding polynomial matrices have a single border around disjoint upper triangular chains with that scalar on the diagonal.
One occurrence gives exactly the two-by-two test; arbitrarily long chains already occur in the depth-one construction.
No such estimate follows here from \(P_j(G)\) alone.

Use [MSY23, Theorem 5.25](../audits/literature/MSY23/Yin_U005.md#theorem-525-the-complete-equivalence): integer analytic rank for all polynomial matrices in a bounded tuple is equivalent to its actual rational closure, or equivalently its division closure, in the affiliated algebra being a division ring.
The [survey's analytic probe](../ledger/Yin_L_A0001_v1.md#relation-sensitive-analytic-probe) specifies the trace convention and the direct specialization to a tuple of regular group generators and their inverses.
This criterion already supplies the analytic-algebraic bridge; no free-field realization or algebraic freeness is required.
The remaining problem is to prove that every nonzero element of the actual rational closure is invertible, using an analytic argument that respects the group's relations.
An abstract division-ring embedding alone still does not identify this actual closure.

## Current findings

The [actual coefficient-kernel construction](../claims/Yin_C_A0006_v1.md#statement) puts every selfadjoint matrix \(a\in M_m(\mathbb CH)\), for arbitrary torsion-free \(H\), into an inverse-difference array over \(H\times\Gamma\), with \(\Gamma\) the Klein bottle group.
All initial cross and row differences are independently invertible, and every row parameter is an actual rational Haar unitary.
Nevertheless, its next separation is an independently invertible left factor times \(a\) times an independently invertible right factor, and the [explicit finite realization](../claims/Yin_C_A0006_v1.md#an-explicit-finite-group-ring-matrix-with-the-same-rank) has precisely \(\dim_H\ker a\) as its nullity.
Integer rank for this entire block class is equivalent to the all-size Task; its scalar restriction retains only the scalar analytic zero-divisor problem.
The [mixed word](../claims/Yin_C_A0006_v1.md#joint-words-still-contain-the-unknown-input) has nonzero trace although its individual factors are Haar, so canonical ambient trace and individual laws do not replace the regular group's joint-word constraints.
The selected [independent review](../audits/reviews/Yin_R_A0019_v1.md#whole-claim-finding) covers both rank proofs, all inverse certificates and these scope distinctions.
This construction leaves the original four-actual-group-label single-denominator family unclassified.
The [power-column screen with original labels](../ledger/Yin_L_A0020_v1.md#the-chosen-power-column-family) nevertheless settles its exact reduction for \(g=h^3\), \(k=f^2\), \(f,h\ne e\): the scalar Schur value is \((1+h+h^2)^{-1}(h+h^2-f)(1-f)\), with both outside factors independently certified units.
The substitution \(h=u,f=uv\) [preserves precisely the kernel of \(1+u-v\)](../ledger/Yin_L_A0020_v1.md#exact-inclusion-of-an-equal-modulus-trinomial-problem), with the excluded degenerate cases separately resolved.
Its [indicable and Promislow tests](../ledger/Yin_L_A0020_v1.md#existing-sufficient-conditions-already-cover-the-basic-positive-cases) already have graded or finite-index certificates.
This scalar subfamily supplies no new joint-word invariant and no all-matrix equivalence; it gives a concrete residual that an additional relation or trace constraint must actually address.
The [independent whole-artifact finding](../audits/reviews/Yin_R_A0022_v1.md#whole-artifact-finding) checks its complete ordered reductions, scalar-family converse, excluded degeneracies and actual Promislow character comparison.

The [noncyclic path investigation](../ledger/Yin_L_A0011_v1.md#a-pair-of-conditions-preserved-by-scalar-elimination) gives a closed sufficient class preserving a semidefinite real part and a positive injective imaginary compression on its explicitly specified zero coordinates.
Its [concrete next pivot](../ledger/Yin_L_A0011_v1.md#a-noncyclic-positive-rational-sum-produced-by-the-first-pivot) is independently certified by the classical positive parallel-sum identity, although its two path coefficients do not commute.
The Promislow calibration [excludes every original constant positive weight and phase with an injective positive real part](../ledger/Yin_L_A0011_v1.md#a-screen-excluding-every-direct-full-rank-constant-weight-real-part), so this extends the previous original-pencil sufficient condition while retaining known energy and group-class coverage.
An [inverse-difference Schur identity](../ledger/Yin_L_A0011_v1.md#one-inverse-difference-schur-step) separately factors a two-path sum into six already controlled differences, with no commutation assumption.
For central column parameters, the [preserved shape](../ledger/Yin_L_A0011_v1.md#a-shape-invariant-with-central-column-parameters) leaves the exact three-square defect in one difference of two rationally conjugated row parameters; original pairwise binomial invertibility does not certify that new difference.
When the row parameters lie in one component over an independently known division coefficient ring normalized by a known unit, the [complete conditional induction](../ledger/Yin_L_A0011_v1.md#a-complete-conditional-invariant-in-one-normalized-coefficient-component) preserves zero-or-unit separation, permits exact row mergers and computes integer rank for rectangular arrays.
Its coefficient division, normalizing structure, central column parameters and initial difference-unit certificates are additional hypotheses, not consequences of torsion-freeness alone.
The [Klein bottle collision](../ledger/Yin_L_A0011_v1.md#an-actual-torsion-free-collision-after-one-step) has rank two and shows why an induction must allow exact mergers, while the [relative-path trace comparison](../ledger/Yin_L_A0011_v1.md#individual-diffuse-path-laws-do-not-suffice) excludes individual Haar laws and abstract torsion-freeness as substitutes for joint regular-trace control.
The [independent whole-artifact review](../audits/reviews/Yin_R_A0013_v1.md#whole-artifact-finding) covers both preserved classes, all explicit pivots, rank identities, collisions and exclusions at their stated foundational and source scope.

The [three-term investigation](../ledger/Yin_L_A0010_v1.md#group-and-selected-pencil) selects a Promislow pencil whose identity-pivot reduction leaves \(1+a+b\), outside the specified direct cyclic, constant-weight energy and supporting-subgroup integer-grading tests.
Its [actual four-coset model](../ledger/Yin_L_A0010_v1.md#actual-finite-index-matrix-model) has a complete independently certified scalar pivot chain in the translation subgroup's rational function field, so it supplies an explicit calibration within known virtually abelian coverage.
A different three-term pencil has a [preserved cyclic coefficient field between group-monomial row and column factors](../ledger/Yin_L_A0010_v1.md#an-explicitly-preserved-coefficient-class), giving strict dimension descent and an original-border zero/unit conclusion without requiring its original coefficients to commute or admit a character.
The first pencil [cannot be brought into a cyclic Laurent group ring by those diagonal monomial factors](../ledger/Yin_L_A0010_v1.md#a-concrete-limit-of-the-cyclic-gauge-condition), so the two certificates have genuinely different stated scopes.
Neither supplies a new rank constraint outside the known cyclic or finite-index mechanisms.
The [identity-pivot row splitting](../ledger/Yin_L_A0010_v1.md#an-elementary-row-splitting-step) converts every group-ring matrix to whole rows of at most three monomials with unchanged kernel dimension; an unrestricted three-term integrality theorem is therefore equivalent to the full Task.
The [independent whole-artifact review](../audits/reviews/Yin_R_A0012_v1.md#whole-artifact-finding) covers both examples, all exclusions, the preserved class, original-border application and row-splitting equivalence at their stated source and foundational scope.

The [scalar dimension-induction investigation](../ledger/Yin_L_A0009_v1.md#the-exact-size-reducing-step) identifies sufficient conditions that certify each pivot before its inverse is used and preserve the closed kernel dimension at every decrease in matrix size.
For [rows with at most two group monomial terms](../ledger/Yin_L_A0009_v1.md#a-concrete-sufficient-condition-closed-under-elimination), tree elimination preserves that row condition and leaves one scalar transport variable per component.
Torsion-freeness makes each nonzero residual binomial an actual unit, giving rank equal to the number of columns minus the number of unpinned components with identity loop transports, without a character assumption.
For an original border whose complementary block has this structure, the [direct application](../ledger/Yin_L_A0009_v1.md#application-to-the-original-rational-border) gives \(\operatorname{rk}_G Q=N+1-f\); denominator admissibility forces \(f\in\{0,1\}\), resolving the scalar rational value as respectively a unit or zero without a matching-energy assumption.
The [constant-proportionality condition](../ledger/Yin_L_A0009_v1.md#a-sufficient-condition-that-preserves-affineness) instead preserves the original affine tuple; its dense cyclic-pivot example works even when the specified pencil has no constant weighted positive-real-part certificate.
The [positive-real-part class](../ledger/Yin_L_A0009_v1.md#another-closed-class-injective-positive-real-part) is preserved by affiliated Schur complements and permits rational intermediate entries, with every scalar pivot independently justified.
These give explicit elimination interfaces for the retained cyclic, transport and energy mechanisms, not a new Atiyah group class or a reduction of all affine pencils to controlled scalar cases.
The [independent main and supplemental findings](../audits/reviews/Yin_R_A0011_v1.md#combined-outcome) together cover the complete dimension-induction investigation and its original-border application.

The [degree-reduction investigation](../ledger/Yin_L_A0008_v1.md#a-single-exact-lowering-step) gives an explicit terminating induction to affine matrices using only independently invertible triangular factors, with the exact rank shift and unchanged closed kernel dimension.
This is the classical [Coh06 Higman construction](../audits/literature/Coh06/Yin_U002.md#coh06-u002), specialized to the actual evaluation and rank interface.
Its [ordered one-variable form](../ledger/Yin_L_A0008_v1.md#an-efficient-ordered-one-variable-version) preserves the invertibility question for each extreme coefficient, while increasing matrix size.
An [explicit unit completion](../ledger/Yin_L_A0008_v1.md#a-unit-completion-instead-of-assuming-an-invertible-extreme-coefficient) proves that the polynomial rank is at least the rank of either extreme coefficient in an actual cyclic direction, but does not force the remaining defect to be integral.
The exact example \(A(1+t)\) in [the coefficient obstruction](../ledger/Yin_L_A0008_v1.md#degree-one-still-contains-fractional-coefficient-defects) shows that arbitrary degree-one cyclic matrices already retain the coefficient group's Atiyah problem.
The [earlier concrete families](../ledger/Yin_L_A0008_v1.md#a-singleton-extreme-support-term-and-the-earlier-examples) now require only that \(\langle g,h\rangle\) be indicable, rather than that both selected elements have degree one.
The complete complex-parameter and ordered-product cases follow from independently invertible singleton or cyclic extreme coefficients and remain covered by known cyclic-extension theory.
The [independent whole-artifact review](../audits/reviews/Yin_R_A0010_v1.md#whole-artifact-finding) supports this complete degree-reduction investigation, including its coefficient and inverse-domain limits.

The [completed complementary-block screen](../ledger/Yin_L_A0007_v1.md#actual-setting-and-the-first-complementary-block) identifies the complex-phase numerator and removes the resolvent commutator by constant pivots followed by the existing cyclic test.
For the free-group complex-phase and anticommutator numerators, explicit finite-support vectors exclude every scalar-phase positive-real-part certificate; the stated original matrix realizations also fail their specified constant-weight tests.
An [independent character-orbit certificate](../ledger/Yin_L_A0007_v1.md#the-character-orbit-certificate) combines the already audited MSY23 Lemma 5.19 dimension sum with a trace-preserving phase orbit to exclude nonzero eigenvalues of a homogeneous affiliated matrix.
The [companion reduction](../ledger/Yin_L_A0007_v1.md#a-companion-reduction-for-one-sided-graded-polynomials) extends this to one-sided graded polynomials with an independently invertible extreme coefficient.
Under a common grading assigning degree one to the two selected elements, these certificates supply the missing actual-unit multipliers, resolve the full complex reciprocal-ratio parameter family and the anticommutator, and preserve the exact affiliated kernel dimensions.
Their positive conclusions already belong to the [known cyclic-extension rank mechanism](../ledger/Yin_L_A0007_v1.md#scope-and-continuation), and the free-group examples have complete Lin93 coverage.
The extra grading is not implied by torsion-freeness, and a noninvertible or unproved extreme coefficient cannot be discarded by companion notation.
The [independent complete review](../audits/reviews/Yin_R_A0009_v1.md#whole-artifact-finding) supports the whole screening and character-companion investigation, with all degenerate cases and its source-foundation limits explicit.

The [kernel-preserving normalization tests](../ledger/Yin_L_A0006_v1.md#coupled-pencil-normalization) give an explicit unmatched off-diagonal inverse entry that becomes a matched diagonal compression after right multiplication by a unit independently certified through a cyclic factorization.
In the selected free-group example, a character orbit excludes every exact-value positive matched realization, while the same-denominator transfer preserves the scalar and bordered kernel dimensions through affiliated rank invariance.
The original border nevertheless already has a direct cyclic complementary-block proof, so this successful transfer supplies no additional independent rank constraint.
The [reciprocal-ratio calibration](../ledger/Yin_L_A0006_v1.md#secondary-calibration-a-reciprocal-ratio-schur-complement) gives a second ordered transfer and a positive-real parameter family whose multipliers are independently certified by the existing cyclic or energy tests.
Its endpoint is the previously established positive resolvent sum; the later character certificate above resolves its complex-parameter branch under a common grading, while the unrestricted torsion-free branch remains unresolved.
The original coupled-pencil and positive-real reciprocal-ratio conclusions hold in every torsion-free group under their stated hypotheses, while the later complex-parameter extension retains its additional grading assumption.
The [independent whole-artifact review](../audits/reviews/Yin_R_A0008_v1.md#whole-artifact-finding) checks both calibrations, all parameter cases, closed affiliated kernel dimensions and the exact limits of these conclusions.

The [energy and regular-transport result](../claims/Yin_C_A0003_v1.md#statement) excludes the forbidden interval for matched constant borders when a positive real part has no kernel left invisible to the border.
Its cyclic certificate reduces that condition to a finite complex-matrix rank test using the absence of eigenvectors for infinite-order regular group unitaries.
Its finite labeled-graph certificate computes the kernel dimension as the number of components with identity transport around every closed walk.
An injective positive real part also proves denominator admissibility without a spectral gap, independently of the general Atiyah property.
The [companion investigation](../ledger/Yin_L_A0005_v1.md) fixes the exact scalar reduction, domain interface and limits of finite-support and compression approaches.
Even uniformly accretive denominators with polynomial bounded inverses encode every scalar group-ring injectivity problem when the two borders are unmatched.
An actual bounded-denominator border over a free group has a one-dimensional analytic kernel with no nonzero finite-support vector; its allowed endpoint rank does not refute an extraction principle restricted to the forbidden interval.
The [independent Claim review](../audits/reviews/Yin_R_A0007_v1.md#claim-finding) and [complete exploration review](../audits/reviews/Yin_R_A0007_v1.md#exploration-finding) support these exact scopes and retain the unresolved arbitrary-border problem.

The [linear-pencil investigation](../ledger/Yin_L_A0004_v1.md#setting-and-exact-criteria) specializes MSY23 Theorem 5.25 and proves the equivalent linear-only integer-rank, division-closure-fullness and restricted bordered criteria.
The rational-closure-fullness equivalence is already in MSY23; the additional formulations are direct consequences of its linearization mechanism.
Fullness over the actual rational or division closure cannot simply be replaced by fullness over the group ring.
The [Laurent counterexample](../ledger/Yin_L_A0004_v1.md#a-group-ring-full-linear-pencil-that-is-analytically-singular) is a three-by-three affine pencil over \(\mathbb C[\mathbb Z^3]\) with group-ring inner rank three and analytic rank two, although this group satisfies the complete complex Atiyah property.
The direct augmentation-ideal proof verifies the Laurent adaptation of Cohn's classical polynomial example.
The [independent whole-argument review](../audits/reviews/Yin_R_A0006_v1.md#whole-argument-finding) supports the complete investigation at its stated source and affiliated-foundation scope, without claiming a new positive group class.

The [first mechanism tests](../ledger/Yin_L_A0002_v1.md) establish cyclic rational invertibility, mixed resolvent sums with nonzero scalar real part, and a noncommutative Klein bottle calibration.
They also exhibit a general finite-tracial obstruction to deriving rational invertibility from scalar polynomial injectivity alone.
The actual proofs, coefficient and domain limits, Ore obstruction and source qualifications remain in that fixed record.
These tests provide no new group-class coverage.

The [Ele03 matrix deduction](../claims/Yin_C_A0001_v1.md#statement), with its [independent whole-argument review](../audits/reviews/Yin_R_A0002_v1.md#whole-argument-finding), settles the proposed scalar-kernel extraction for finitely generated amenable groups and the stated scalar-denominator Schur complements.
The boundary estimate has error equal to the number of input components times the Følner boundary fraction.
If a nonzero Schur complement has a kernel, the polynomial block matrix yields a nonzero group-ring element with an analytic kernel.
This reduces that amenable case to scalar analytic injectivity; it neither derives amenability nor scalar injectivity from torsion-freeness.

The [index-two investigation](../ledger/Yin_L_A0003_v1.md#results-and-source-scope) now completes the faithful actual crossed product, matrix-level inverse closure and full rational norm criterion.
For \(G=\langle x,y,z\mid x^2y^2z^2=1\rangle\) with its parity kernel, a leading-coefficient reduction excludes all rational norm solutions.
The parity character has no integer lift, so this improves on that particular elementary test, but the group is already free-by-cyclic and covered by Lin93.
The residue argument uses an independent cyclic quotient and known free-group division closures; it does not derive the required structure from torsion-freeness alone.
The complete worked investigation has the [independent review](../audits/reviews/Yin_R_A0005_v1.md#whole-argument-finding), with its accepted foundations and unresolved general scope explicit.

## Strategic reassessment

The [current allocation](#current-allocation) concentrates the main effort on compatibility of the complete traceless system and gives the cyclic graph-support route a separate secondary investigation.
The exact group specialization of the MSY23 characterization and its coefficient-ring limits remain established inputs.
The finite-extension investigation is a completed calibration and a reserve for a new covered scope or a new norm invariant.
The amenable extraction and the [completed JZ19 tensor argument](../claims/Yin_C_A0002_v1.md#statement) close two specific interfaces; neither provides the missing implication from torsion-freeness to rational invertibility.
The tensor argument works for arbitrary affiliated operators, so its conclusion alone does not distinguish the group-ring setting.
For a scalar rational element \(r\), its centralizer lower bound gives
\[
\dim_{G\times G}C_{HS}(r)\geq\bigl(\dim_G\ker r\bigr)^2.
\]
This is compatible with a proper nonzero kernel unless an independent upper bound or discreteness statement is established.
The [JZ19 upper-bound mechanism](../audits/literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism) excludes eigenvalues outside the coefficient field through sofic product-group approximation and strict eigenvalue finiteness; it does not exclude zero, which already belongs to that field.
Its [strong Atiyah assembly](../audits/literature/JZ19/Yin_U001.md#base-change-proof) obtains the needed integer-rank input from the additional algebraic-coefficient Atiyah premise.
Consequently, further general cutoff or tensor refinements are support work when a specific application requires them, rather than the default candidate for the missing group-specific mechanism.

The retained [finite-tracial obstruction](../ledger/Yin_L_A0002_v1.md#why-infinite-orbits-and-scalar-injectivity-do-not-finish-the-argument) rules out an argument based only on finite trace and scalar polynomial injectivity, without refuting the canonical group-ring conjecture.
A useful continuation must exploit additional information about actual rational expressions, the group's relations or its canonical trace.
The [JZLA20 reduction](../audits/literature/JZLA20/Yin_U001.md#general-torsion-free-boundary) illustrates the distinction: the cyclic quotient of the finite source subgroup and its compatible rank extension make rational-complexity induction work.
Torsion-freeness alone does not supply that reduction, and relabeling the expression complexity does not replace it.

## Retained earlier mechanism tests

The following tests record the earlier mechanism choices and their mathematical limitations.
The current structural investigation above governs immediate work; these retained tests do not authorize a return to example probing under the present instruction.

Seek an independent constraint excluding
\[
N<\operatorname{rk}_G\begin{pmatrix}0&u\\v&L(X)\end{pmatrix}<N+1,
\qquad L(X)\in GL_N\bigl(\mathcal U(\mathcal N(G))\bigr),
\]
for every affine linear pencil in group generators and their inverses, with scalar row \(u\) and column \(v\).
The [bordered equivalence](../ledger/Yin_L_A0004_v1.md#proof-of-the-linear-and-bordered-equivalences) identifies this exact forbidden interval with a proper nonzero analytic rank of the scalar rational Schur complement.
The equivalence itself gives no torsion-free mechanism, bounded inverse or uniform bound on pencil size.
This formulation avoids first classifying fullness over an unknown closure, but the admissibility of \(L\) remains an actual affiliated-invertibility condition.
Do not replace it by formal free fullness or group-ring inner-rank equality, both of which fail the retained tests.

The present positive mechanism can be tested on specific rational realizations through a positive energy certificate or a justified kernel-preserving transformation using independently known invertible factors.
Preserve the exact border matching and real-part hypotheses of [the proved argument](../claims/Yin_C_A0003_v1.md#argument), including the extra admissibility premise when the positive part has a kernel.
Do not seek a universal exact-value-preserving conversion into that class: its scalar values lie in a rotated accretive half-plane, while a nonidentity regular group unitary does not, as shown in the [realization obstruction](../ledger/Yin_L_A0005_v1.md#a-positive-realization-restricts-the-scalar-value).
Replacing \(L\) by \(L^*L\) changes the border and does not provide that conversion.
The [complementary-block reduction](../ledger/Yin_L_A0005_v1.md#complementary-block-reduction-and-the-scalar-obstruction) shows that already a two-state denominator retains a scalar analytic zero-divisor problem.
Apply that reduction before investing in another normalization, and select a complementary block whose rank is not already supplied by the cyclic, coefficient-dominance or positive-energy certificates.
Then test for the [graded extreme-coefficient reduction](../ledger/Yin_L_A0007_v1.md#a-companion-reduction-for-one-sided-graded-polynomials), including its known natural-extension coverage.
Use the [stable degree-reduction induction](../ledger/Yin_L_A0008_v1.md#terminating-induction-for-word-polynomials) to reach a specified matrix base class, keeping its size increase and exact kernel dimension explicit.
An independently invertible extreme coefficient is already covered; the two-resolvent and ordered-product families are now covered for every indicable supporting subgroup.
Do not substitute scalar entry tests or a fixed-size assertion for the required all-size affine matrix statement.
For size reduction, first test the [closed scalar-induction classes](../ledger/Yin_L_A0009_v1.md#consequence-for-the-general-induction-attempt): two monomial terms in each entire row, constant proportionality with a certified pivot, or an independently injective positive real part.
Then test the [explicit cyclic row and column factors](../ledger/Yin_L_A0010_v1.md#an-explicitly-preserved-coefficient-class) and any already justified finite-index coefficient-field realization before treating a three-term example as unresolved.
For a semidefinite real part with explicit zero coordinates, test the [preserved imaginary-compression condition](../ledger/Yin_L_A0011_v1.md#a-pair-of-conditions-preserved-by-scalar-elimination) before treating a noncyclic next pivot as unresolved.
The energy branch still needs a separate certificate when that compression has uncontrolled kernel or loses the specified positivity.
For inverse-difference arrays with central column parameters, target the exact [transformed row separation](../ledger/Yin_L_A0011_v1.md#a-shape-invariant-with-central-column-parameters), distinguishing a certified merger from a nonzero separation whose actual rank remains unknown.
First test the [known normalized coefficient component](../ledger/Yin_L_A0011_v1.md#a-complete-conditional-invariant-in-one-normalized-coefficient-component), whose preserved coefficient formula closes the induction with mergers; outside it, seek an independent zero-or-unit certificate rather than assuming the unknown full rational closure is a division ring.
Any relative-path spectral alternative must certify the relative operator's joint trace information, not merely individual diffuseness or an abstract torsion-free presentation.
The [coefficient-kernel obstruction](../claims/Yin_C_A0006_v1.md#exact-scope-of-the-obstruction) now rules out treating the unrestricted rational-Haar block extension as an easier intermediate problem.
For a positive next test, retain actual group labels or specify an additional joint-word identity that excludes its Cayley coefficient insertion before performing the next elimination.
The power relations in L_A0020 alone are insufficient for that purpose: they leave the equal-modulus trinomial kernel intact, so further use of that subfamily must supply an independent constraint on the trinomial itself.
Compare the proposed identity with the [exact central-winding trace mechanism](../ledger/Yin_L_A0019_v1.md#a-full-joint-trace-identity-not-just-a-scalar-moment-fit), without importing its scalar or central assumptions into a general rational pivot.
The [three-term equivalence](../ledger/Yin_L_A0010_v1.md#an-elementary-row-splitting-step) rules out treating row sparsity alone as a weaker intermediate conjecture; it does not rule out a successful structural induction.
Keep matrix size, word length, additive term count and rational inverse domain distinct; a decrease in one does not establish a decrease or a certificate for the others.
Select a specific remaining expression with no usable character reduction, or with an extreme coefficient whose actual invertibility requires a separate argument.
Check characters on the subgroup carrying the expression's coefficients; failure of a character to extend to the whole ambient group is not an obstruction to the subgroup calculation.
For each proposed multiplier, identify its independent actual-invertibility proof before using its inverse; a formal expression or an application of the whole group's known Atiyah theorem does not supply the requested new constraint.
The [indicable-support comparison](../ledger/Yin_L_A0008_v1.md#a-singleton-extreme-support-term-and-the-earlier-examples) separates the enlarged completed scope from the remaining general torsion-free multiplier problem, without asserting a new open problem or excluding other methods.
Further finite-propagation work needs a mechanism sensitive to actual rationality and to the strict fractional interval, beyond bounded graph cutoffs or unrestricted finite-support extraction.

The [index-two finite-extension probe](Yin_S_A0001.md#first-discriminating-step) retains its completed actual-closure and norm interfaces as a structured comparison.
Its first calibration is finished; further investment needs a concrete extension beyond known finite-extension coverage or an invariant that works when the demonstrated cyclic reduction is unavailable.
The retained Promislow example has no nonzero ambient homomorphism to \(\mathbb Z\), providing a distinct possible mechanism test whose positive Atiyah result is already known.
A merely conditional restatement of the absence of rational norm solutions still supplies no new constraint.
An actual norm solution would now have the [explicit finite-matrix obstruction](../ledger/Yin_L_A0003_v1.md#complete-norm-criterion-and-the-half-rank-witness), once its rational representation and group hypotheses were verified.
No such solution or new positive group class has been obtained.

Retain the earlier depth-one family as a comparison problem:
\[
r=(1-f)-(1-h)(1-g)^{-1}(1-k),
\qquad g\ne e,
\]
whose cyclic denominator is justified directly by torsion-freeness.
Return to this family when explicit relations suggest a group-ring elimination or canonical-trace argument that forces \(r=0\) or \(\ker r=0\).
The [continuation analysis](../ledger/Yin_L_A0002_v1.md#precise-continuation-point) states the corresponding block matrix and the original scalar kernel-extraction question.
The amenable scope is now covered above; the arbitrary torsion-free scope remains unresolved.
Assuming integer rank of that block matrix would be circular; generic expression induction and arbitrary finite-support kernel extraction have already failed the recorded tests.
Keep the complex-phase two-resolvent numerator only in cases not already settled by the graded or other retained reductions, without claiming an established open or novel status.
Any successful restricted test must subsequently be extended to arbitrary rational presentations before it can resolve the selected group's full Task.

## The surviving trinomial after quotient and normality screens

The [ordered-quotient certificate](../ledger/Yin_L_A0021_v1.md#a-nontrivial-right-orderable-quotient-suffices) proves actual injectivity of \(1+u-v\) whenever its supporting subgroup has any nontrivial right-orderable quotient.
Every quotient coefficient fiber has at most two original labels, so its actual binomial inverse is independently certified before the primary-checked Lin92 theorem is used.
This extends the explicit integer-character screen but is a source application at scalar scope, not a new whole-group Atiyah result.
The [two exact normality classifications](../ledger/Yin_L_A0021_v1.md#normality-of-the-relative-operator-is-exactly-a-cyclic-normalizer-relation) return the relative operator or trinomial to commuting or cyclic-normalizer relations; a one-sided self-commutator sign cannot escape this collapse in a finite algebra.
The [independent finding](../audits/reviews/Yin_R_A0025_v1.md#whole-artifact-finding) covers the complete source application, kernel arguments and original Schur transfer.
Continue only with a constraint that does not assume such a quotient or rename these normality cases.

## Quantitative cyclic inertia and the missing joint constraint

The [cyclic spectral inertia bound](../claims/Yin_C_A0009_v2.md#statement) gives \(\dim_G\ker(\alpha_0g_0+\alpha_1g_1+\alpha_2g_2)\le\min_i\theta_i/\pi\), where the \(\theta_i\) are the coefficient triangle's angles and all relative group elements have infinite order.
Its complete [independent review](../audits/reviews/Yin_R_A0028_v1.md#whole-artifact-finding) includes coefficient degeneracies, trace normalization and the exact Schur transfers.
The equal-modulus correction is at most \(1/3\), while the earlier complex-phase numerator has correction at most \(1/4\); neither bound forces zero.
The [pairwise-Haar model](../ledger/Yin_L_A0025_v1.md) has all three relative laws Haar but kernel trace \(1/10\), with an explicit joint word of trace \(-1/40\).
Its [independent review](../audits/reviews/Yin_R_A0032_v1.md#whole-artifact-finding) verifies the simultaneous laws and excludes interpreting these generators as actual regular group elements.
Consequently a marginal-only sharpening cannot finish the scalar test.
The diagonal investigation uses actual group embeddings and tensor kernel constraints, retaining their real trace inequalities rather than inferring vanishing from a merely smaller interval.

The [diagonal tensor test](../ledger/Yin_L_A0027_v1.md) uses the actual group coproduct, retains the full trinomial kernel equation, and proves disjointness of the diagonal kernel from every product kernel.
Its even-power compressions give exact positive-real-part and overlap estimates, with their [whole-artifact review](../audits/reviews/Yin_R_A0034_v1.md#whole-artifact-finding).
The normalized overlap limit returns only the original trace--norm bound, and the dimension inequalities are weaker than the cyclic angle bound.
Thus this valid use of the joint group law has not yet supplied a shrinking defect.
Translated kernel subspaces and their complete mixed equations require an independently controlled overlap or direct-sum dimension beyond those tensor estimates.

## Decision conditions and contribution

The [finite joint-word certificate](../claims/Yin_C_A0009_v3.md#statement) now improves the trinomial bound to \(\dim\ker(1+u-v)<1/4\) when the first four positive moments are \((3,15,87,543)\).
Absence of nontrivial reduced relations of length at most eight in the given labels suffices.
At depth \(d\), matching through the \(2d\)-th moment gives \(2/(3d+2)\), with a complete tree recurrence and optimality only within the specified polynomial certificate class.
The exact signed correction \(\Gamma=113(m_2-15)-18(m_3-87)+(m_4-543)\) gives the unconditional formula \(\delta<1/4+\Gamma/256\).
An unconditional ceiling \(\Gamma\le21\) is false even in an actual cyclic group, where the later short-cycle calculation gives \(\Gamma=44\) with zero kernel.
The [independent whole-artifact finding](../audits/reviews/Yin_R_A0028_v2.md#whole-artifact-finding) checks every constant, the actual augmentation strictness argument and the finite-label hypotheses.
The simultaneous translate calculation has \(K,uK,vK\) pairwise transverse but closed total dimension only \(2\delta\); the explicit synthesis kernel prevents treating these as three independent copies.
Thus the continuation must bound actual relation contributions or a genuinely larger synthesis map for the original pair, without replacing its labels or importing known free-group coverage.

The [short signed-cycle argument](../claims/Yin_C_A0009_v4.md#statement) now supplies such an actual relation constraint under the hypothesis of a nonzero kernel.
Every four- or six-cycle forces an actual cyclic, common-square or cyclic-normalizer quotient that independently makes the trinomial injective, so the first three moments must be \((3,15,87)\).
The complete eight-cycle classification then gives \(\Gamma=8(r-n_-)\le8\), with at most one of \((vu^j)^2=u^3\), \(j=0,1,2\), contributing positively.
Its optimized quadratic certificate proves the unconditional strict scalar bound \(\dim_G\ker(1+u-v)<8/29\).
The [independent whole-artifact review](../audits/reviews/Yin_R_A0028_v3.md#whole-artifact-finding) reproduces every finite table and verifies the actual-group exclusions, constants, source interfaces and strictness.
A hypothetical kernel of trace at least \(1/4\) must have exactly one of those common-power relations, no negative eight-cycle class and moments \((3,15,87,551)\).
This is a necessary configuration, not an existence result or scalar injectivity theorem, and no unknown quotient is assumed to inherit known Atiyah coverage.
The [central three-translate argument](../claims/Yin_C_A0009_v5.md#statement) further bounds the kernel by \(1/6\) under either \(v^2=u^3\) or \((vu^2)^2=u^3\).
It pins the compression to a central rational function, proves that the kernel is supported on a half-circle of the actual Haar central element, and obtains a factor-three dimension inequality from a positive three-column Gram on bounded spectral cuts.
The [independent whole-artifact finding](../audits/reviews/Yin_R_A0028_v4.md#whole-artifact-finding) checks every spectral sign, domain, trace normalization and the exact adjoint transfer.
Those central estimates leave only the middle relation \((vu)^2=u^3\) under the quarter-threshold hypothesis.
The [common-power factorization](../claims/Yin_C_A0009_v6.md#argument) resolves it: for \(a^m=b^n=z\ne e\) and \(a\ne b\), the difference of the two geometric sums is \((z-1)(a-1)^{-1}(b-a)(b-1)^{-1}\), and every factor has an independent cyclic inverse certificate in the actual affiliated algebra.
With \(a=u,b=vu,m=3,n=2\), this difference is \((1+u-v)u\), proving injectivity in the actual group even with additional relations.
Combining it with the accepted restrictions gives the unconditional strict bound \(\dim_G\ker(1+u-v)<1/4\).
The same [fixed argument](../claims/Yin_C_A0009_v6.md#a-sharper-necessary-girth-condition-above-four-nineteenths) proves that a hypothetical kernel of trace at least \(4/19\) requires girth at least ten and moments \((3,15,87,543)\).
The [independent whole-artifact finding](../audits/reviews/Yin_R_A0028_v5.md#whole-artifact-finding) checks the ordered inverse, all degenerate cases, the two threshold deductions and the precise accepted dependency scopes.
The prior normality observation and failed scalar-pinning identity remain accurate, but the middle relation itself is no longer an unresolved target.
Centrality alone still supplies no finite Laurent tensor-product realization for C_A0012.
The next useful test must extend this certified common-denominator mechanism to a genuinely new actual path sum or constrain the remaining longer-cycle configurations without replacing the original labels.
Neither the strict quarter bound nor the necessary girth condition gives an induction to zero, and no arbitrary-matrix reduction to the resolved common-power family is established.

The [weighted fifth-moment certificate](../claims/Yin_C_A0009_v7.md#statement) gives the strict bound \(\delta<2/9-C_{10}/1296\) when the actual signed graph has girth at least ten, where \(C_{10}\) is its signed marked ten-cycle count.
Consequently a hypothetical kernel of trace at least 2/9 forces a negative simple ten-cycle; trace at least 4/19 forces \(C_{10}\le15\).
The [independent whole-artifact review](../audits/reviews/Yin_R_A0028_v6.md#whole-artifact-finding) checks the exact fifth moment, weighted polynomial, strictness and ancillary finite enumeration.
There is no unconditional 2/9 bound: the missing input is an actual-group restriction on those negative cycles or their signed aggregate.

The [negative ten-cycle classification](../claims/Yin_C_A0009_v8.md#statement) now divides all fifty negative classes into eighteen kernel-preserving symmetry orbits and excludes ten orbits at the 2/9 threshold.
Its actual central-power compression gives bounds 1/6 and 1/10, while the other exclusions use cyclic or cyclic-normalizer certificates in the actual group.
Exactly twenty-eight free classes in eight orbits remain as necessary possibilities, including the common-power commutator \(1+rs^{-1}-s^{-1}r\), \(r^2=s^3\), which the existing scalar pinning does not cover.
The [independent whole-artifact finding](../audits/reviews/Yin_R_A0028_v7.md#whole-artifact-finding) reproduces the enumeration, every orbit and certificate, all central cuts and trace normalizations, and the bounded search's actual limits.
It also verifies \(C_{10}\in10\mathbb Z\), sharpening the conditional ceiling at 4/19 from fifteen to ten.
No coexistence of the remaining relations or positive kernel is asserted, and even their complete exclusion would only improve the scalar bound to 2/9 through this certificate.
The finite continuation should test a remaining actual relation or its compatible combination, without converting a failed bounded search into a group-theoretic impossibility.

The [common-power reciprocal arrays](../ledger/Yin_L_A0011_v2.md#the-first-two-certified-pivots-and-the-exact-third-residual) give two independently certified pivots and the exact third obstruction \(1-\Omega\), with every factor of \(\Omega\) already a unit.
For central columns the same obstruction is a separation of rationally conjugated rows; their preserved common powers do not make those rows original group elements.
The [independent whole-artifact finding](../audits/reviews/Yin_R_A0013_v2.md#whole-artifact-finding) verifies a common-degree rank cap, an actual order-three example with a certified third pivot, and an actual common-square merger of exact rank two.
Both examples lie in known virtually abelian classes, and the merger rules out persistence of nonzero pivots rather than integer-rank induction allowing mergers.
The arbitrary-coefficient encoding from C_A0006 does not satisfy the required common-power constraints in general; conversely the swap construction permits common-square roots over an arbitrary torsion-free coefficient group without yet encoding its arbitrary matrices.
Continuation must exploit that precise separation rather than infer either general invertibility or a full-Task equivalence from the first two pivots.

The [equal-power continuation](../ledger/Yin_L_A0011_v3.md#an-exact-power-matrix-interface-beyond-the-rank-cap) strengthens the degree cap to an exact rectangular equivalence with a power matrix, using only original binomial units and an explicit central interpolation inverse.
Fourth powers now give independently certified three-row and four-row cases organized by their actual square classes, including noncommuting distinct squares.
An actual cyclic-permutation extension over an arbitrary torsion-free coefficient group reduces the three-row cubic case to the scalar residual \(T=(k_2-k_0)-(k_1-k_0)(h_1-h_0)^{-1}(h_2-h_0)\) in the three tensor factors.
A bounded-denominator trace slice proves \(T\ne0\), excluding an exact row merger in this family, while its possible proper nonzero kernel remains unresolved.
The [independent whole-artifact finding](../audits/reviews/Yin_R_A0013_v3.md#whole-artifact-finding) checks every inverse, rectangular nullity term, actual group label and the nonvanishing argument.
The existing tensor-chain theorem supplies no injectivity result for this sum with nonscalar coefficients, and the repeated group-label rows still do not encode arbitrary complex group-ring entries.
This residual is the next concrete test for a new kernel constraint; nonvanishing alone cannot supply the induction step.

Continue if the construction supplies an independent invertibility or kernel-vanishing argument applicable to the actual rational closure beyond an already known class, or removes a specific obstruction in the infinite-edge route.
Pause if it merely restates the known closure equivalence, assumes the desired matrix integrality, or imposes free-field realization incompatible with the group's relations.
The exact equivalence is established source input; a new mechanism proving its division-ring side and a new positive case remain unresolved.

## Source-audit findings

Yin's requested audits of Ele03, JZ19, JZLA20 and Lin93 have now read their complete selected editions.
Lin06 has the requested localization, Proposition 2.2 and Theorem 2.6 inspection, and Bar19 has the full Kielak appendix with its necessary preceding construction.
The actual source proofs, corrections, accepted foundations and unverified steps remain in their responsible units.

| Source | Consequence for this route |
| --- | --- |
| [Ele03](../audits/literature/Ele03/Yin_U001.md#boundary-proof) | Finite propagation makes the finite restriction possible; the Følner limit turns positive kernel dimension into a finite-support witness. Rational inverses need block linearization and cannot inherit finite propagation directly. |
| [JZLA20](../audits/literature/JZLA20/Yin_U001.md#general-torsion-free-boundary) | Rational tree complexity is usable only with its lower-complexity invertibility hypotheses and a suitable regular ambient comparison. Local indicability supplies the cyclic quotient of the expression's finite source subgroup; Hughes freeness identifies the actual analytic envelope. |
| [Lin93](../audits/literature/Lin93/Yin_U001.md#transfer-boundaries) | The free-tree finite-rank defect and the elementary amenable extension machinery supply the missing rank information for their stated classes, without scalar Ore localization. |
| [Lin06](../audits/literature/Lin06/Yin_U001.md#scope-for-schur-complements) and [Kielak's appendix](../audits/literature/Bar19/Yin_U001.md#affiliated-applicability-boundary) | Classical scalar fractions require the explicit Ore/domain hypotheses. For a field group algebra known to be a domain, nonamenability excludes Ore localization but does not exclude an actual rational division closure. |
| [JZ19](../audits/literature/JZ19/Yin_U001.md#affiliated-and-schur-applicability) | Coefficient change and canonical ranked envelopes transfer established matrix-rank information. The strong Atiyah deduction retains soficity and the algebraic-coefficient Atiyah premise. |

The [JZ19 cutoff tensor step](../claims/Yin_C_A0002_v1.md#statement) now has a complete domain-sensitive proof and the independent review selected there.
Its [source supplement](../audits/literature/JZ19/Yin_U001.md#lemma-910-2-completion) makes spectral distinctness explicit and replaces the unsupported cutoff-space codomain by the full Hilbert tensor product.
This resolves the selected analytic checking gap and proves the centralizer lower bound for arbitrary affiliated operators; it does not supply the separate upper bounds or integer ranks needed by the Atiyah argument.
The later coefficient-change assembly and its other external inputs are not independently re-reviewed by this local completion.
The source units also retain local statement/formula repairs without treating them as refutations of the main theorems.

Reuse the existing MSY23 and Lin00 proof inspections at their documented scopes.
Beyond the amenable test, a useful continuation must supply a replacement for the vanishing-boundary argument or the local-indicability reduction, rather than assuming the desired block-matrix integrality.

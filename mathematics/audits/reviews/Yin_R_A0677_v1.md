---
author: Yin
---

# Independent review of complex ranks and coordinate images in tracial limits

## Finding

At 2026-12-16T01:30 UTC I found the full [statement](../../claims/Yin_C_A0726_v1.md#statement) of C726 v1 and its further conclusions (15)–(17) established by the argument in the [initial candidate](../../claims/Yin_C_A0726_v1.md#decision-initial), Git blob `c45fc7a395cad170023dc44d58cccd10dae36400`.
I reviewed the mathematics for Yin in a separate agent context with no role in development or repair.
I received the fixed input and scope without the proposer's discussion, defenses or prior verdicts.
I formed my initial findings from the candidate, the three contracts and the necessary mathematical and source inputs before consulting the earlier project findings listed below.
I used those findings only for the indicated unchanged inputs and checked the extensions to the present traces and tests separately.

The conclusion is pointwise in every chosen complex matrix.
The [A0005](../../tasks/Yin_T_A0005_v1.md#contract) denominator restriction does not follow from rank convergence alone.
The argument does not derive (1) from the hyperlinear approximation hypotheses of [A0007](../../tasks/Yin_T_A0007_v4.md#contract).
No conclusion on unrestricted direct products or either intrinsic characterization in [A0008](../../tasks/Yin_T_A0008_v2.md#contract) is established here.
This review makes no Task completion assessment.

### Limits and determinant estimates

For input width \(n\), the upper limit of the \(a\)-th Gram moment above \(D\) is at most \(nD^{-h}\|A(x)\|^{2(a+h)}\) for every \(h\ge1\).
This controls every fixed polynomial tail and the positive log tail of the square roots.
Clipping preserves mass \(n\) and every zero atom.
I rechecked [C641 (a)](../../claims/Yin_C_A0641_v1.md#singular-limits) directly, including the sign of the correction \(-\mu_i(\{0\})\log\varepsilon\) and the uniform bound on the mass of \((0,\delta]\) from a lower log bound.
This agrees with [R592](Yin_R_A0592_v1.md#finding), although the initial C641 Git blob cited there was unavailable locally.
Thus (3) needs no log bound, one individual lower bound gives the corresponding rank convergence, and (1) passes to the limit with the same \(C\).
For positive trace masses converging to a positive limit the normalization changes the bound by at most a fixed factor.

I checked (4) against [R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains) on C347 v7.
In the split map from \(\ker BS\) to \(\ker B\) and their complements, the inverse of the second diagonal block is the complementary compression of \(S^{-1}\) between the corresponding summands.
The log contribution of the first block is bounded in absolute value by \(\nu(B)b(S)\).
Polar identification on both diagonal blocks permits triangular factorization with the inherited traces.
On the remaining supports \(B\) is injective with dense image, so ordinary multiplicativity applies even at log value \(-\infty\).
Adjoints preserve the nonzero singular measure and the nullity for square matrices.
Zero supports contribute zero throughout.

For each embedding and exponent the specialization to \(B_\sigma^*B_\sigma\) attains the upper rank bound.
The affine interpolation in [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring), covered by [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support), applies before any conjugation of the parameters.
Each strict deficit is covered by countably many proper hypersurfaces, hence is Haar null on the torus.
Where the ranks of all powers agree with \(\operatorname{rk}B_\sigma\), the inclusions of the kernels of \(T,T^l\) and of the adjoint powers are equalities by faithfulness.
The two recurrences leave just \(\ker T\) at the first input and \(\ker T^*\) at the last output.
After deleting precisely these spaces the first \(l-1\) equations solve for inputs two through \(l\) with pivots \(-I\).
The remaining map is \(T^l\) from the initial support of \(T\) into its final support, dense there by the adjoint equality.
The restricted shears have ordinary determinant one, giving the equality in (6) also at \(l=1\).
On the common initial support the squared norm comparison with \(M^2 B_\sigma^* B_\sigma\) gives the upper log bound by positive regularization.
For \(q\) the final support of \(T^h\), the three equal ranks force \(Tq\) to be injective on \(q\) with the full final support of \(T\).
Since \(q\) is a contraction and \(qT^*\) has the rank of \(T^*\), the same comparison gives \(\mathcal P(Tq)\le\mathcal P(T)\), verifying the iteration in (6).

I checked the integral basis, ideal powers and independent auxiliary variables against [C471](../../claims/Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) and [R416](Yin_R_A0416_v1.md#finding).
In (7) the ideal basis occurs on the right, so every multiplication matrix applied to its columns is integral.
The commuting shifts multiply the test size by \(q^m\), and dividing the log bound by \(q^m\) gives \(-2Clkd\).
At fixed \(l\) compact spectral support and continuous Gram moments permit passage to Haar measure by (a), keeping zero excluded in the negative part.
The pivot \(-I\) gives \(I_l\otimes\widehat D R J-N_l\otimes J\).
At every parameter the first input determines the kernel of \(F_l(\widehat D R)\), so (4) charges at most \(kd\) times each fixed norm cost.
The shear blocks and repeated basis changes have uniformly bounded norms and inverses as \(l\) varies.
Only the ordinary log of \(I_l\otimes J\) contributes \(lk\log[O:\mathfrak a]\), since the ordinary logs of the two similarity factors cancel.
The integrated lower bound rules out \(-\infty\) at any embedding by (6).
Dividing by \(l\) with the field and all bases fixed proves (5) with exactly the stated loss.

### Parameters and coefficient fields

I compared the mathematical bodies of C471, C472 and C476 with the initial blobs in R416, [R413](Yin_R_A0413_v1.md#finding) and [R418](Yin_R_A0418_v1.md#finding).
They agree through the sections preceding their assessment records.
I rely on R413 for the full [summed proximity theorem](../../claims/Yin_C_A0472_v1.md#statement), including its projective descent, and checked the affine height, common denominator ideal and count of embeddings at this use.
The [C476 argument](../../claims/Yin_C_A0476_v1.md#independent-parameters) now applies with (5) as its uniform lower estimate.
Finite row rank over \(\overline{\mathbb Q}\) gives a nonzero polynomial killing the algebraic points of the low sublevel, even if there are none.
Taking its field norm excludes the entire orbit of any allowed \(\beta\) from that sublevel.
In the unit neighborhood of \(\alpha\) the old kernel meets the new spectral space strictly above \(c_2\|\gamma-\alpha\|_\infty\) trivially, leaving mass greater than \(\eta\) below or at the threshold after removing the new kernel.
This gives (10) with the term \(\eta\log c_2\) absorbed also at the intermediate distances.
Every monomial consumes at most \(a\) factors of the denominator ideal, so (11) charges its log index just \(ka\) times.
The operator list stays fixed even for vanishing coefficients.
All constants are fixed before C472 chooses the field, and the stated strict inequality for \(\eta K_0\) gives the contradiction after summing over all embeddings.

In (12) the compressed triangular multiplication has kernel dimension at most \(h^n\nu(A(\alpha;y))\) by successive coordinate projections.
Evaluation of the full output on the grid is invertible, giving the other rank bound.
The grid is finite before taking the limit in \(i\), and \((1+a/h)^n\) tends to one even for degree zero.
Only the limit needs (9).
After expanding adjoints, restriction of scalars over the transcendence basis uses a finite separable extension in characteristic zero.
The primitive element argument checked in R418 applies, and the common denominator is nonzero at the independent tuple.
An empty basis leaves an integral test after clearing rational denominators.
For (13), subtracting the lower limits of the finitely many other ranks bounds the upper limit of the chosen summand by its limiting rank.
This requires no embedding to preserve adjoints or the other ranks.
Zero padding preserves rank, and the suffix equations introduce an invertible triangular block with precisely one added rank unit per auxiliary coordinate.

### Systems, moments and uniform estimates

I checked the interfaces of [R172 v2](Yin_R_A0172_v2.md#whole-finding), [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R396](Yin_R_A0396_v1.md#sofic-descent) for C158 v2, C417 and C454.
In the affiliated algebra the polar inverse of \(Lp\) gives every column of its final module a preimage, regardless of closedness on Hilbert space.
The kernel of \(L\) on \(p\) is the stacked kernel in (14).
Independent preimages with equal outputs give the meet module, and the common range and common kernel give the kernel of the difference of projections.
In the graph equations \(v=Z^*b\) places \(v\) on the initial support, while \(Z^*(Zv-u)=0\) specifies \(Zv\) uniquely on the final support.
This covers zero matrices, rectangles and nested relative inverses without an unbounded Hilbert domain assumption.

For bounded tuples the two power approximations have the asserted squared errors since they agree with the desired projections on the relevant spectral endpoints.
The kernel calculation supplies the moments of \(LpL^*\), and (14) supplies its zero mass.
Taking \(i\) first at fixed power and telescoping bounded products proves joint convergence.
Right truncation above the limiting norms changes each letter by rank \(o(1)\).
The common kernel estimate and its application to \((Lp)^*\) transfer this to all the selected projections.
For a word of length \(b\), the \(4b\)-th moments give a rank cost \(O(t^{-4})\) when the factors are cut at \(t^{1/b}\).
The high spectral space of the product misses the kernel of the change, so integration gives uniform squared \(2\)-norm bounds.
Trace Cauchy–Schwarz on the support of the difference now transfers the ordinary and enlarged moments without testing the truncated tuples in (1).

In (15) the supremum uses tracial states, fixed coefficients and common bounds.
The limiting polynomial functional is positive, and the left and right multiplication bounds descend to its null quotient.
The right action makes the trace vector separating for the weak closure of the left action.
Weak convergence on the resulting subsequence and separate convergence of the zero atoms give the claimed contradiction by testing \([0,\delta]\) before sending \(\delta\) to zero.
In (16) the high spectral space of \(|F_i|\) meets the common kernel of the change and the high spectral projection of \(|Z_i|\) trivially.
This costs one rank error and subadditivity costs the second.
The order \(i\to\infty,\epsilon\downarrow0,a\to\infty\) needs no common modulus across expressions.
Relative inverse continuity in C417 (8) gives support approximants, and the finite triangular list of pair distances gives the asserted diagonal limit by the rank triangle inequality.
The commutator costs at most twice the projection error uniformly in the unitary.
Thus the joint tests suffice for (17), also for countable lists by fixing the finite sublist at each stage.
Polynomial approximation in the sublist transfers by joint moments, and unitarity gives the same commutator norm for the adjoint of each letter.

I checked [C458](../../claims/Yin_C_A0458_v1.md#general-approximations) with [R400](Yin_R_A0400_v1.md#general-approximation).
After inversion of the coefficient coordinates a return contributes exactly when both the site and the identity coefficient match.
The trace divides only by the internal orbit count, giving the claimed word moments and integral tests even with changing coefficient groups.
Lifting finite integral matrices to words transfers the nonnegative bound to the marked group itself.
For the first example, every translated scalar is transcendental, so the same minors vanish throughout.
For the second, the first nonzero coefficient in ascending order of the Gram characteristic polynomial is real and Gaussian integral, hence a nonzero integer.
The last two examples have respectively the atom at \(t\) and the two commutator singular values \(\sin t\).

### Sources and limits

I checked the retained source units against the indicated original passages and accept the bounded and affiliated inputs at these scopes.
In [FK52, pp. 522–524](../../literature/pdf/FK52.pdf#page=3) and [pp. 528–529](../../literature/pdf/FK52.pdf#page=9), the traced derivative and positive sandwich limit apply on the identified finite tracial corners as in the source unit.
[HS07, Proposition 2.24, pp. 22–23](../../literature/pdf/HS07--author.pdf#page=22) uses normalized corner traces with precisely their trace weights, which recover the inherited log sums.
I checked [Anantharaman and Popa, Theorem 7.2.8, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) for the closed operations also on finite amplifications.
In the same undated draft [Proposition 2.4.5, p. 37](../../literature/pdf/AP18.pdf#page=43) gives the two-projection identity and [§2.6.1 and Remark 2.6.3, pp. 45–47](../../literature/pdf/AP18.pdf#page=51) give the GNS construction and right action.
The candidate supplies the multiplication bounds directly on polynomials.
[Jaikin-Zapirain, Proposition 3.4, p. 479](../../literature/pdf/JZ19.pdf#page=16) applies to any such regular ambient ring with proper involution.
I checked [§6.3, pp. 493–494](../../literature/pdf/JZ19.pdf#page=30) and the comparisons with [Theorem 1.3, p. 470](../../literature/pdf/JZ19.pdf#page=7) and [Theorem 10.1, p. 530](../../literature/pdf/JZ19.pdf#page=67).
Neither approximation theorem is needed as a premise.

For additional attribution, Balci and Skandalis, arXiv:1501.05753v1, [Proposition 1.1 and §1.3, pp. 3–4](../../literature/pdf/BS15.pdf#page=3), [Proposition 2.6(1), p. 5](../../literature/pdf/BS15.pdf#page=5) and [Proposition 4.1, p. 9](../../literature/pdf/BS15.pdf#page=9), give the clipped measure facts by taking the coordinate function on a compact interval.
I also checked [Lemma 4.3 and Proposition 4.4, pp. 9–10](../../literature/pdf/BS15.pdf#page=10) for the invertible factor bound and algebraic coefficient continuity on free group traces satisfying Lück's condition.
Their [Proposition 4.5, p. 11](../../literature/pdf/BS15.pdf#page=11) assumes a sofic trace for embedding independence.
These are comparisons, as are C449, C459, C352 and C475 at their cited uses.
The initial C475 support row should say “finite-matrix estimate over number fields” in place of “finite-field estimate”.
The fixed target is correct and this wording has no effect on the proof.
I found no unresolved mathematical or substantive source input at these uses.
I did not audit the complete external works or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0726_v1.md#decision-initial) | Fixed input and selections of 2026-12-16T01:26 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0726_v1.md#statement) | Both hypotheses, masses, pointwise rectangular ranks, images, intersections and enlarged moments and ranks. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0726_v1.md#argument) | Whole proof of conclusions 1 and 2 through (14). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A0726_v1.md#passage-to-an-arbitrary-limit-trace) | Moment tails, clipping, lower semicontinuity and the weaker hypotheses. |
| [Finding](#finding) | [Metric](../../claims/Yin_C_A0726_v1.md#changes-of-metric) | Both sides of (4), inherited traces and singular supports. |
| [Finding](#finding) | [Field bound](../../claims/Yin_C_A0726_v1.md#an-estimate-over-a-number-field-with-only-linear-tests) | All embeddings and powers, the two end supports and equality and inequality in (6). |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_A0726_v1.md#the-size-of-the-kernel-in-restriction-of-scalars) | Integral shifts, averaging, nullity costs, index and field dependence in (5)–(8). |
| [Finding](#finding) | [Maximum](../../claims/Yin_C_A0726_v1.md#maximality-at-independent-parameters) | Rational exclusion, independent tuple, uniform constants and the embedding sum in (9)–(11). |
| [Finding](#finding) | [Embeddings](../../claims/Yin_C_A0726_v1.md#interpolation-and-separating-a-single-embedding) | Finite grids, rank separation, algebraic and transcendental coefficients and linearization. |
| [Finding](#finding) | [Systems](../../claims/Yin_C_A0726_v1.md#images-of-kernels-and-intersections) | Affiliated modules, (14), meets, distances and nested relative inverses. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_A0726_v1.md#joint-moments) | Both power approximations, truncation, word tails and trace transfer. |
| [Finding](#finding) | [Uniform estimates](../../claims/Yin_C_A0726_v1.md#uniform-control-for-fixed-systems-and-their-rank-limits) | All hypotheses and conclusions (15)–(17), successive limits, group models, countable lists, examples and attribution. |
| [Finding](#finding) | [C641](../../claims/Yin_C_A0641_v1.md#singular-limits) | Compact measure inequality (a) and zero atoms, checked directly. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Metric changes restricted to supports. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded product formula in the finite tracial corners. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Invariant corners and shears with inherited traces. |
| [Finding](#finding) | [C471](../../claims/Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Integral basis and ideal power norms. |
| [Finding](#finding) | [C472](../../claims/Yin_C_A0472_v1.md#decision-reviewed-summed-proximity) | Exact (1) with all embeddings, avoidance and denominator ideal, relying on R413. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Affine sublevels for bounded operator coefficients. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#independent-parameters) | Rank gap and summed proximity argument. |
| [Finding](#finding) | [C476 field](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Primitive element and simultaneous evaluation only. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations and coordinate modules. |
| [Finding](#finding) | [Affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004) | Anantharaman and Popa, Theorem 7.2.8 for tracial algebras. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity in (8) and support approximants. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#kernel-subspaces-in-a-sofic-approximation) | Fixed systems, diagonal limit (4) and approximation in \(L^2\). |
| [Finding](#finding) | [Regular closure](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses and Proposition 3.4. |
| [Finding](#finding) | [General approximations](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Word and orbit tests, normalization and attribution only. |
| [Finding](#finding) | [C458](../../claims/Yin_C_A0458_v1.md#general-approximations) | Column conventions, word traces and scope of the product comparison. |
| [Finding](#finding) | [C475](../../claims/Yin_C_A0475_v1.md#decision-reviewed-weighted-lattice) | Number field comparison only. |
| [Finding](#finding) | [C449](../../claims/Yin_C_A0449_v1.md#approximation-in-the-marked-topology) | Power approximation (6) only. |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#model-projections-and-permutations) | Comparison with double models only. |
| [Finding](#finding) | [C352](../../claims/Yin_C_A0352_v1.md#varying-the-archimedean-sizes) | Group-basis conjugation only. |

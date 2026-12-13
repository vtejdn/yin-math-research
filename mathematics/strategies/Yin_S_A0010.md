---
author: Yin
---
# Scalar zero-divisor normality and the amenable C*-assembly spectral pinch

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Resolve complex strong Atiyah on torsion-free amenable groups through its equivalence with scalar zero-divisor absence and the C*-assembly versus Mahler-determinant spectral pinch. |
| [Yin_T_A0002_v1](../tasks/Yin_T_A0002_v1.md#contract) | Test the fixed-group complex domain assertion by triple-commutator normality, square-zero support structure, and the amenable C*-assembly quasi-idempotent barrier. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Discharge amenable Ore and rational-kernel-exhaustion criteria by excluding algebraic zero divisors and bounding bounded-closure approximations to nontrivial kernel projections. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test whether the rank inequalities on actual rectangles exclude a signed selfadjoint product with nullity one half, or give a compatible infinite family of support identities. |

## Current allocation

This main strategy governs scalar group-ring zero-divisor and square-zero analysis via triple-commutator normality (\(\operatorname{ad}_D^3(D^*)=0\Rightarrow[D,D^*]=0\), [C095](../claims/Yin_C_A0095_v1.md#statement)) together with the torsion-free amenable equivalence `A0001` \(\iff\) `A0002` (\(\Rightarrow\) `A0003`), keeping a clear boundary from Bass--Serre subgroup extensions ([Yin_S_A0002](Yin_S_A0002.md#route)) and non-amenable affiliated finite-rank commutator descent ([Yin_S_A0013](Yin_S_A0013.md#route)).

The [ordered products](../claims/Yin_C_A0416_v1.md#decision-reviewed-ordered-products) and [R358](../audits/reviews/Yin_R_A0358_v1.md#ordered-products) realize an arbitrary scalar as the negative Schur complement of a two-by-two matrix with ordered entries.
The labels giving the diagonal commutators obey only the indicated one-sided commutations across different indices.
The finite-support test and the analytic test have the same transformation, but they ask different questions.
The finite pattern argument of [C413](../claims/Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) uses only finitely many equalities and inequalities for a scalar zero product, so the finitely presented universal group suffices for that question.
For the respective reviews see [R355](../audits/reviews/Yin_R_A0355_v1.md#conjugacy-orbit) and [R356](../audits/reviews/Yin_R_A0356_v1.md#fixed-word-problem) on [the alternative using one low degree](../claims/Yin_C_A0414_v1.md#two-choices-of-word-problem).

The [nilpotence theorem](../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index), independently checked in [R351](../audits/reviews/Yin_R_A0351_v1.md#nilpotence-index), gives the exact scalar rank denominator for an extension of a torsion-free amenable group by a free group.
It is the supremum of the nilpotence indices in either complex group ring, with infinity allowed.
The [graph and extension reduction](../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) and [R353](../audits/reviews/Yin_R_A0353_v1.md#amenable-actions) transfer a failure in the class of (7) to a failure on an amenable subgroup.
In seeking a contradiction, separate an unbounded sequence of nilpotence indices on one fixed group from the amplification obtained by changing the group.
None of these results forbids a single nonzero nilpotent in a torsion-free amenable group.

The [exact window theorem](../claims/Yin_C_A0418_v1.md#decision-reviewed-exact-windows), independently checked in [R360](../audits/reviews/Yin_R_A0360_v1.md#exact-windows), gives finite group-ring columns with closed image the entire Hilbert kernel for amenable groups with locally bounded index of nilpotence.
This means a finite bound on the regular closure of each finitely generated subgroup separately.
In this regime one has common denominators and equality of closures.
For an amenable group with one bound \(B\), the full center-valued nullity is recovered by rounding one coset calculation with relative boundary less than \(1/(nB^2)\).
Even without the index bound, the center-valued dimensions from the regular closure are in the norm closure of the finite central sums on the torsion subgroup of the finite conjugacy subgroup.
The next issue is whether the exact finite columns at a proposed finite index above one force a smaller index, or a zero product with additional detectable structure.

The [central scalar test](../claims/Yin_C_A0403_v1.md#decision-reviewed-cyclic-tests), independently reviewed in [R345](../audits/reviews/Yin_R_A0345_v1.md#cyclic-tests), uses an actual group-ring input and an absolutely summable resolvent for any finite zero product.
In (3) the limiting crossing rank per height equals twice the smaller support trace of the two positive inputs.
It is enough to prevent this strictly positive growth for the indicated orthogonal pair over a wreath product with one central variable.
The necessity of a uniform bound under the stated closure condition does not give that condition.
This calculation preserves amenability and the fixed input group, except when changing the coefficient test to signed inputs by passage to direct powers.

The [two-variable calculation](../claims/Yin_C_A0401_v1.md#decision-reviewed-laurent-ideals), independently inspected in [R343](../audits/reviews/Yin_R_A0343_v1.md#whole-finding), turns any nonzero square-zero scalar in a fixed group algebra into two nonflat principal ideals over the product with \(\mathbb Z^2\).
A tensor killed by multiplication has central annihilator exactly \((z-1,w-1)\) in the three-position instance.
The signed version can require a change of group and uses free products.
At finite index the [two-coset calculation](../claims/Yin_C_A0036_v4.md#decision-reviewed-two-coset-tensors), checked in [R67 v4](../audits/reviews/Yin_R_A0067_v4.md#two-coset-tensors), already gives a nonzero tensor on the subgroup itself when the subgroup algebra embeds in a division ring and the index is two.
For a locally indicable kernel a minimum-width annihilator can lose all finite kernel vectors upon truncation and free enlargement.
Any further truncation test must address the choice of annihilator within the original subgroup or use a quantity that excludes the extra right factor.

The [three-term theorem](../claims/Yin_C_A0110_v9.md#decision-reviewed-tensor-triples), independently reviewed in [R335](../audits/reviews/Yin_R_A0335_v1.md#whole-finding), excludes every finite left or right annihilator of a nonzero scalar on at most three elements of Gardam's group in characteristics zero and two.
The opposite support is unrestricted.
For complex triples distinguished by either \(d\) or \(\psi\), the actual regular rank is one.
When both characters are constant the tensor and dual norm equations exclude finite annihilators, with no full-rank conclusion in general.
For arbitrary complex nilpotents the [class sums](../claims/Yin_C_A0383_v1.md#statement) already force vanishing on every joint character fiber.
The two cyclic rank bounds then supply no positive lower bound.
The [tensor test theorem](../claims/Yin_C_A0110_v10.md#decision-reviewed-tensor-detection), independently checked in [R335 v2](../audits/reviews/Yin_R_A0335_v2.md#whole-finding), proves two distinct limitations.
No fixed representation dimension suffices for the stated repeated-product and class-balance tests.
Even in all tensor degrees, looking only at the first nonzero homogeneous degree can give square zero while the actual group-ring square is nonzero.
For fixed sets \(S,T\) in characteristic two the full product is detected through \(\lfloor\log_2 |ST|\rfloor\) tensor factors with per-variable degree at most eight times the signed word bound.
Further tensor work needs an obstruction to the full equations, for example by using the extra requirement of a characteristic-zero lift.
Neither another fixed dimension nor separation of the group labels alone would suffice.

Across torsion-free amenable groups, any failure of `A0001` or of finite group-ring rational-kernel exhaustion in `A0003` ([C001 v2](../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), [C161](../claims/Yin_C_A0161_v1.md#statement), [C164](../claims/Yin_C_A0164_v1.md#statement)) produces a nonzero algebraic square-zero element \(D\in\mathcal O_K[G]\) (\(D^2=0\)).
The [kernel-dimension dichotomy](../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities), independently reviewed in [R201 v2](../audits/reviews/Yin_R_A0201_v2.md#all-real-nullities), gives a sharper consequence inside this class.
Under even one amenable failure, every prescribed countable set of nonnegative real numbers occurs as nullities of positive integral matrices in a single finitely generated torsion-free amenable group.
The proof of this assertion ends before any free product is taken.
The [one-wreath construction](../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel), independently checked in [R201 v4](../audits/reviews/Yin_R_A0201_v4.md#fixed-nilpotent-kernel), preserves amenability for an amenable starting group and uses one fixed nilpotent group under different cyclic actions.
Its projection and countability criteria apply to every finite direct power of the chosen group.
The zero-offset division-closure version uses a new choice of lamp group in the unrestricted class.
This allows the search for an obstruction to just one specified noninteger value, while the initial group and the group realizing that value can differ.

The [scalar dichotomy](../claims/Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy), independently reviewed in [R201 v3](../audits/reviews/Yin_R_A0201_v3.md#scalar-dichotomy), reduces the full zero-divisor assertion to excluding nullity \(1/2\) for a signed selfadjoint scalar with zero identity coefficient, augmentation zero and a nonzero signed finite annihilator.
The group can be required to have two generators and the kernel projection to use one inverse of an integral scalar.
In the amenable class the positive sums of hermitian squares with a signed finite annihilator give the separate test at the same nullity.
The free extensions in the signed selfadjoint and inverse assertions do not preserve amenability.

The [column rank inequalities](../claims/Yin_C_A0396_v1.md#decision-reviewed-column-ranks), independently reviewed in [R338](../audits/reviews/Yin_R_A0338_v1.md#whole-finding), apply to every finite rectangle of group elements and include a coefficient-independent lower bound from each support pattern.
They keep every common column of that rectangle.
The examples with large girth in the same result preclude inferring distinct group labels from the two occurrence graphs and cancellation alone.
For the half-dimensional test, try rectangles made of several translates of the signed supports, tracking how the columns used by two translates intersect.
A proof must still allow the support sizes and the group to vary.

On torsion-free amenable groups, [L94](../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness) and [L95](../ledger/Yin_L_A0095_v1.md#f0003-f0004-amenable-boundaries-and-quasi-idempotent-barrier) establish that \(\mathcal D_{\mathrm{bdd}}(G)=\operatorname{Div}_{C^*_r(G)}(\mathbb CG)\subseteq C^*_r(G)\) contains no nontrivial idempotents, \(\operatorname{dist}_{\|\cdot\|}(p,C^*_r(G))=\tfrac{1}{2}\) for every nontrivial projection \(p\in\mathcal N(G)\), and \(\sigma(D^*D)=[0,\|D\|^2]\) (with \(\operatorname{cap}(\sigma(D^*D))>2\) for \(0\ne D\in\mathbb Z[G]\), while universal `F0003` bounded-closure equality and `F0004` \(L^2\)-boundedness fail whenever \(\mathbb Z^2\) or \(\mathbb Z^5\le G\)).
Moreover, for any hypothetical algebraic zero divisor \(0\ne a\in\overline{\mathbb Q}G\) on a torsion-free amenable group, [L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-exploration) Proposition 3(2) constructs an operator-convergent recognizable series curve \(y_r=\pi(T_r)=\varepsilon_r(\varepsilon_r+a^*a)^{-1}\in\mathcal D_{\mathrm{bdd}}(G)_+\) locked between the \(C^*\)-assembly barrier \(\|y_r-y_r^2\|_{C^*_r(G)}\equiv\tfrac{1}{4}\) near \(r=1\) and the Mahler determinant trace decay \(\tau(y_r-y_r^2)=O(1/|\log(1-r)|)\to 0\) of [C347 v7](../claims/Yin_C_A0347_v7.md#statement), while Proposition 4(1) excludes recognizable geodesic formal series for nontrivial projections on all torsion-free groups of subexponential growth.
Positive-characteristic product-table lifting and direct-power support filters remain separately organized in the paused reserve [Yin_S_A0009](Yin_S_A0009.md#route), and general Følner window-cut and Cauchy-residue bounds remain deferred within [Yin_S_A0006](Yin_S_A0006.md#route).

The [nilpotent class-trace and matching theorem](../claims/Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching), independently checked in [R317](../audits/reviews/Yin_R_A0317_v1.md#whole-finding), supplies an actual group-basis constraint without an NK1 or Farrell--Jones premise.
Bass's linear-group mechanism makes every conjugacy-class coefficient sum of a complex nilpotent vanish.
The actual skew model separately proves the Gardam group torsion-free and makes all integer powers of each nontrivial element pairwise nonconjugate.
Consequently, for any fixed finite transverse set \(W\), a nilpotent \(P(g)+\sum_{w\in W}b_w w\) has cyclic coefficients determined exactly by conjugacy matches with \(W\), with zero constant term and at most \(|W|\) occupied cyclic exponents.
The new necessary condition allows arbitrary axes and transverse words, but does not replace the completed cubic-normality theorem below or eliminate class-balanced nilpotents.
The next concrete step is to use the computable exponent bound below and form the remaining coefficient equations together with the original square-zero identity, rather than first solving every possible conjugacy question.
No term may be deleted merely because its class sum vanishes, and no such equation is imposed on the nonnilpotent left factor from the characteristic-transfer route.
Further investigation of NK1 vanishing solely to recover this trace constraint is deferred: the classical linear-group argument already gives it.

The [height theorem](../claims/Yin_C_A0386_v1.md#decision-reviewed-height-bounds), independently checked in [R321](../audits/reviews/Yin_R_A0321_v1.md#whole-height-finding), makes the exponent restriction computable from actual finite words.
The projective characteristic-polynomial height over \(\mathbb F_q(s)\) satisfies \(h(A^n)=|n|h(A)\), and height zero is equivalent to finite order.
For the faithful Gardam adjoint representation, nontrivial words therefore have positive integer height; a word \(w\) conjugate to \(g^n\) must satisfy \(|n|=H(w)/H(g)\).
For every fixed finite transverse set this gives an explicit finite superset of the possible cyclic exponents and an absolute Laurent degree bound for any nilpotent in the family.
The full adjoint characteristic polynomial cannot distinguish the two signs, and the exact \(bca\) versus \(c^3\) example shows that even equal spectra and equal height do not imply conjugacy; a mod-two character excludes both signs there.
The next coefficient test must allow zero coordinates and impose the same factor on both sides of the square-zero equation, rather than reuse an independent-left/right-factor criterion unchanged.
The general height law supplies no bound on an unspecified nilpotence index and no termination argument for all finite transverse sets.
The [fixed-family decision theorem](../claims/Yin_C_A0387_v1.md#decision-reviewed-fixed-family-decision), independently checked in [R323](../audits/reviews/Yin_R_A0323_v1.md#whole-square-zero-finding), now turns that exponent bound into an exact finite decision for each supplied axis and transverse set.
Actual word equality normalizes the input and collects the ordered product fibers; the square-zero equations use the same coefficient variables twice and retain their characteristic-zero multiplicities.
A finite union of nonzero-coordinate charts gives both number-field positive witnesses and rational unit-ideal negative certificates, with a terminating certificate enumeration.
The procedure covers arbitrary Laurent degree and every separately prescribed nilpotence index, but no solver has been run here and no arbitrary-support negative stopping rule follows.
Further work should select an actual unresolved support family whose decision changes the remaining route, rather than repeat a solved Laurent degree range or confuse a theorem of decidability with a completed search.
The [class-balanced support comparison](../ledger/Yin_L_A0092_v1.md#allocation-conclusion-and-remaining-gap) supplies no worthwhile new fixed solver instance.
Its isospectral four-word family passes the class equations but has sixteen distinct ordered products, so diagonal coefficients already exclude a nonzero square-zero solution.
The complete finite table and reproduction command are retained there, together with the development calculation that higher-current class traces are automatic commutator identities.
These new comparisons are not independently reviewed Claim inputs.
The [new construction](../claims/Yin_C_A0390_v2.md#statement) tests the proposed conjugate-mate and repeated-square screen on an actual support.
The torsion-free Klein-bottle control shows that such a surviving configuration need not be a zero divisor, so this proposed screen is not identified with the original domain question.
The [centralizer and unique-root theorem](../claims/Yin_C_A0390_v1.md#decision-reviewed-roots-and-collisions), independently checked in [R330](../audits/reviews/Yin_R_A0330_v1.md#whole-finding), now supplies an actual-group constraint beyond that control.
Every nontrivial group centralizer is abelian: the degree-three reduced norm eliminates the possible projective commutation scalar, and the ordinary centralizer is a cubic field.
Together with the established torsion-freeness this makes every nonzero power map injective.
The exact three-label orientation argument then excludes every diagonal-collision certificate of size at most three, without using the conjugate-mate condition.
The older C19 theorem already excluded square-zero coefficients on that support size; the new progress is the group structure and coefficient-free configuration exclusion, not another small coefficient result.
The [four-label theorem](../claims/Yin_C_A0390_v2.md#decision-reviewed-square-supports), independently checked in [R330 v2](../audits/reviews/Yin_R_A0330_v2.md#whole-finding), proves that every nonempty support of at most four elements contains a square with just one ordered factorization.
In the same group there is a support of \(476\) elements on which every product repeats and every label has a distinct conjugate in the support.
Each proper nonempty subset has a singleton product.
The original \(17\)-by-\(28\) rectangle still forbids a nonzero square-zero coefficient vector on the full support over every field.
Retire deletion based solely on these two tests and retain the coefficient equations on the full set of ordered product fibers.

The [complete Laurent theorem](../claims/Yin_C_A0095_v10.md#decision-reviewed-full-laurent-family), independently checked in [R298](../audits/reviews/Yin_R_A0298_v1.md#whole-finding), proves
\(\operatorname{ad}_{P(c)+W}^3((P(c)+W)^*)=0\Rightarrow[P(c)+W,(P(c)+W)^*]=0\)
for every finite complex Laurent polynomial \(P\) and every complex combination \(W\) of the twelve transverse letters.
All zero coefficients are allowed.
For cyclic degree at least two and nonzero \(W\), it also forces a common adjoint scalar of modulus one and a constant difference \(\eta P-P^\#\).
The low-degree case supplies normality only.

The proof chooses, in each of the six free components, the coordinate absent from its transverse coefficient.
The [complete three-transverse return classification](../claims/Yin_C_A0374_v3.md#decision-reviewed-complete-three-transverse-returns) retains every finite target and infinite family.
The exact four-transverse projection then bounds the selected coordinate in \([-3,3]\); the full equation gives two strict degree comparisons without discarding a transverse-count summand.
The [native reproduction](../computations/programs/Yin_J_A0005/readme.md#exact-projected-degree-bounds) retains the exhaustive target universe and complete coefficient array.
The earlier degree-nine theorem and full-generator theorem remain the exact inputs used in the fixed proof.

This completes the selected arbitrary-Laurent family: no cyclic-degree band remains.
It does not settle supports containing unrestricted transverse products or arbitrary finite annihilators, and it does not decide the all-group domain conjecture.
The [independent-second-vector result](../claims/Yin_C_A0095_v5.md#statement) remains a separate stronger implication on its own two-square support family; its distinct hypotheses and scope are not merged into the new genuine-adjoint theorem.

The current investigation follows square-zero witnesses in their actual scalar support subgroups, as permitted by the same-group C95 reduction, and asks for a real support decrease or another contradiction.
It must check the actual equation and nonnormality after each proposed operation.
Arbitrary left or right multiplication, nonunitary similarity, and subtraction of an arbitrary cyclic polynomial are not assumed to preserve those properties.
Increasing the already solved Laurent degree or an unexplained word-ball search would not advance this missing step.
The [transformation theorem](../claims/Yin_C_A0378_v1.md#decision-reviewed-transformations), independently checked in [R302](../audits/reviews/Yin_R_A0302_v1.md#whole-finding), excludes genuine affine mixing with the adjoint while preserving the cubic equation and nonnormality.
Its exact polynomial-current transformations preserve the equation, and nonnormality of \(F=p(T_D)D\) is equivalent to \([D^*,F]\ne0\).
Every finite iteration is already one polynomial transformation of the original witness, so iteration alone supplies no larger class of operations.
The necessary classical current interface was separately checked in [R300](../audits/reviews/Yin_R_A0300_v1.md#whole-finding); R302 covers the complete extracted proof and all new applications.

For a fixed degree \(N\) and desired support \(R\), the theorem gives the exact finite test
\(\operatorname{rank}\binom{B_{N,R}}{C_N}>\operatorname{rank}B_{N,R}\), with actual collected group coefficients.
The [support and orbit comparison](../ledger/Yin_L_A0086_v1.md), independently checked in [R305](../audits/reviews/Yin_R_A0305_v1.md#whole-finding), proves that universal success of such proper-support descent already equals the original fixed-group domain question.
It is not a smaller universal lemma that has been separated from that difficulty.
When the support labels have distinct images in the support subgroup's abelianization, every current remaining in their span is only a scalar multiple of the original element.
The square-zero search already has zero abelianized image and lies outside that separated-support case.
Its occupied abelianized fibers have zero coefficient sums.

For square-zero witnesses, extracting an extreme nonconstant real-character layer is a legal strict support reduction outside the polynomial-current family.
Minimum square-zero support therefore makes every real character constant on its support, giving free abelian rank at most one for that support subgroup.
This is distinct from C103's stronger normalization of a geometrically minimal pair; its independently translated factors need not remain equal or square-zero.
The [same comparison](../ledger/Yin_L_A0086_v1.md#minimality-comparison) retains these different minimalities and the absence of a termination argument for repeated kernel passage.
The first missing polynomial-current step remains simultaneous cancellation of every exterior coefficient while retaining a nonzero output.
Neither spectral positivity nor increasing the transformation degree supplies that dependence.
The finite-matrix control shows that an argument using only the general tracial identities cannot establish the required decrease.
The free-group translation control starts from a normal cubic solution and excludes unrestricted preservation on all solutions; it is not evidence about the effect on a particular hypothetical nonnormal solution.

The [infinite-orbit theorem](../claims/Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits), independently checked in [R302 v2](../audits/reviews/Yin_R_A0302_v2.md#whole-finding), now excludes finite current orbits for any nonzero square-zero scalar in a torsion-free group algebra.
The new source input is Ope26g, Theorem 1.1, in its fixed 24 September 2026 edition, whose complete necessary proof has the separate [independent source finding](../audits/reviews/Yin_R_A0308_v1.md#support-theorem).
A finite orbit would give an explicit finite-support projection with augmentation zero and positive trace, contradicting the source's direct scalar trace consequence.
This adoption is new and does not retrospectively enlarge the conditional L86 comparison or its review.

The remaining square-zero witnesses therefore have linearly independent \(T^nD\), infinite positive spectrum of \(D^*D\), and \(\operatorname{rank}C_N=N+1\) for every \(N\).
The precise missing support condition is now \(\operatorname{rank}B_{N,R}<N+1\); no such rank drop follows from the full commutator-column rank.
Concentrate on this actual exterior dependence in the zero-abelianized-image class, or on another argument excluding that class.
The [prime augmented controls](../ledger/Yin_L_A0087_v1.md#route-consequence), independently checked in [R310](../audits/reviews/Yin_R_A0310_v1.md#whole-finding), now show why several additional general-algebra hypotheses still do not close this gap.
There is a prime star algebra with a faithful finite trace, an augmentation character and the integer augmentation-rank trace formula for every matrix idempotent, yet with a nonzero square-zero element and infinite current orbit.
A larger such algebra is generated by an actual finitely generated torsion-free unitary group.
Its represented group algebra nevertheless has an explicit nonzero linear kernel, its trace is not the canonical group trace, and the natural lift of the square-zero element has a nonzero square coefficient.
Thus these combined abstract hypotheses cannot force the missing exterior dependence.
The next investigation must retain the original collected group coefficients or another additional property of the actual scalar group algebra; replacing that algebra by a faithful representation of its group elements loses decisive information.
The same control creates a trace-one-half projection only after an affiliated inversion at which its augmentation cannot extend, so an algebraic idempotent trace formula cannot silently be reused there.
The [actual-group calibration](../ledger/Yin_L_A0087_v2.md#regular-ranks), independently checked in [R310 v2](../audits/reviews/Yin_R_A0310_v2.md#whole-finding), further proves complex strong Atiyah and the domain property for that same generating group.
One fixed transcendental 5-adic evaluation embeds its entire Laurent matrix group in a torsion-free analytic pro-5 congruence group; the complex group-algebra coefficients remain unchanged when the published group-class theorem is applied.
Thus this represented quotient cannot supply a counterexample for its actual generating group, even through a different proposed lift.
The new [MD26b Proposition B.1 mechanism](../audits/literature/MD26b/Yin_U001.md#shear-rank) uses an actual infinite-order translation and shear conjugacies to force full canonical regular rank.
Its complete local proof was inspected, while the paper's main geometric constructions and accompanying Lean development remain outside that inspection.
The [positive-characteristic obstruction](../ledger/Yin_L_A0089_v1.md), independently checked in [R314](../audits/reviews/Yin_R_A0314_v1.md#whole-finding), proves that its required infinite-order central commutator cannot occur in the actual Gardam group.
The entire group has a faithful nine-dimensional representation in characteristic two, where the shear equations force the central matrix to have finite order.
Thus a shear-word search inside that group is excluded before any support enumeration.
Any use of this source for characteristic transfer requires a different verified actual tuple, a narrow factorization and its post-amplification collected-support bounds; no such extraction from an arbitrary square-zero witness is known here.
The [scaling HNN comparison](../ledger/Yin_L_A0088_v2.md#abstract-division), independently checked in [R313 v2](../audits/reviews/Yin_R_A0313_v2.md#positive-comparison-finding), also excludes that newly tested group from zero-divisor searching: FSP26 already embeds its entire complex group algebra in an abstract division ring.
The [scaling theorem](../claims/Yin_C_A0377_v7.md#decision-reviewed-auxiliary-quotient) now also proves integrality of all its canonical complex matrix ranks, even though its finite quotients miss a nontrivial word.
The possible finite-orbit extension to general cubic solutions still needs its own representation-to-projection proof and is not required for the current square-zero reduction.
No new trace assertion about inverse-closure projective classes is available from the source theorem.
The [characteristic-transfer route](Yin_S_A0009.md#current-allocation) remains deferred until a new actual-image input or verified collected source tuple is available.

For the usual adjoint and \(\partial_D X=[D,X]\), [C_A0095](../claims/Yin_C_A0095_v1.md#statement) proves that the fixed torsion-free group ring is a domain exactly when every \(D\) with \(\partial_D^3(D^*)=0\) is normal.
The factorial commutator estimate becomes exact nilpotence after restriction of scalars and passage to an integral matrix group ring.
Conversely a square-zero element automatically satisfies the cubic relation and violates normality.
The known prime-ring criterion keeps this reduction in the same group.

The power three is consequential.
If \(H=[D,D^*]\) and \([D,H]=0\), then traciality gives \(\tau(H^2)=\tau(D^*(HD-DH))=0\).
Since \(H=H^*\), faithfulness gives normality for every bounded operator in a finite tracial von Neumann algebra under this shorter relation.
The triple relation permits nonnormal square-zero operators in a matrix algebra, so a proof for scalar torsion-free group rings must use their additional structure.

One can compute both group-ring expressions for a specified actual support using its products and inverse labels.
The [extreme-layer argument](../claims/Yin_C_A0095_v1.md#testing-the-extreme-layers-of-one-element) excludes a minimal nonnormal witness on two character layers when the highest layer consists of one element.
For additional layers test whether successive extremal coefficients force commutation or produce a strictly smaller nonnormal witness.
A character defined on the subgroup of the support suffices.
The case where there is no nonconstant real grading on the support needs a separate mechanism.
The [layer and coefficient tests](../claims/Yin_C_A0095_v2.md#statement) now exclude a singleton extreme above a sufficiently large character gap and a three-layer support with reciprocal singleton extremes at minimum support.
For an ungraded support the same result gives a finite rational linear test on the collected word coefficients.
The [affine Serre calculation](../ledger/Yin_L_A0063_v1.md) further places the spectral measure of the self-commutator derivation at \(D\) in nonnegative frequencies and gives the exact trace transported across each spectral cut.
Test whether scalar group support can force that transport to vanish when the rational linear test is inconclusive.

The [single-prime route](Yin_S_A0009.md) supplies a second source of candidate pairs \(D,F\) via the integral defects of a modular one-sided inverse.
A noncommuting finite-dimensional adjoint orbit in the actual group algebra already implies a nonzero nilpotent.
For groups on which a finite complex nilpotent has yet to be found, neither the source equations modulo \(p\) nor formal word collisions establish that orbit condition.

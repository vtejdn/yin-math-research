---
author: Yin
---
# Integer-rank approximation by covered quotient groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer integer kernel dimensions along specified marked-group approximations, separating existing convergence theorems from genuinely missing inputs. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Test rational kernel-projection membership via finite-model rank convergence in sofic and amenable marked limits (C144 and C156). |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Compare single-group conjugacy-orbit rank tests on the universal finitely presented torsion-free group $U$ with marked-limit rank continuity and the separate computability criterion $\mathsf C$. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Link marked-space nullity jumps and tracial-tuple rank convergence to injective positive integral Gram determinants and template-uniform lower bounds. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Separate a failure forced by finite word tests from one appearing only in marked limits, and test linear integral determinant bounds for tracial-tuple rank continuity against injective determinant-zero witnesses. |

## Current allocation

This main strategy governs external marked-group and tracial-tuple rank approximation $G_i\rightarrow G$, including the two-rank finite-model criteria for A0003 ([C144](../claims/Yin_C_A0144_v1.md#statement) and [C156](../claims/Yin_C_A0156_v1.md#statement)) and the relation between marked continuity and pointwise computability $\mathsf C$ in $\mathsf A\iff\mathsf A_{\mathrm{fp}}\wedge\mathsf C$.

On coefficient reduction along approximations, [C449](../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) ([R391](../audits/reviews/Yin_R_A0391_v1.md#products-with-the-limit)) and [C458](../claims/Yin_C_A0458_v1.md#decision-reviewed-general-approximation) ([R400](../audits/reviews/Yin_R_A0400_v1.md#general-approximation)) prove that complex-matrix rank convergence along marked or moment-convergent tracial approximants reduces to integral-matrix rank convergence on finite tensor products of models.
Removing all product-group determinant hypotheses, the [bidiagonal tracial-limit theorem](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) ([R677](../audits/reviews/Yin_R_A0677_v1.md#finding)) proves pointwise rank, kernel-image projection, intersection, and joint-moment convergence for arbitrary complex $*$-polynomial systems whenever linear integral pencils satisfy $\mathcal P\ge -Ck$ at the limit together with individual integral-linear rank convergence along the sequence.
Its [common-supremum optimization](../claims/Yin_C_A0727_v1.md#decision-reviewed-common-supremum) ([R678](../audits/reviews/Yin_R_A0678_v1.md#finding)) yields subgroup filtration equality across tracial limits modeled over $\mathbb ZB$ under single-group $D(B)$ alone, feeding [Yin_S_A0002](Yin_S_A0002.md#current-allocation) without requiring $D(B\times B')$ or amalgam-wide permutation separation.
Changing generator counts or scalar fields therefore simplifies unconditionally to linear integral tests, whereas the core difficulty of establishing integral rank continuity or $\mathcal P\ge -Ck$ on nonsofic limits survives intact.

The [rank-jump dichotomy](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) ([R389](../audits/reviews/Yin_R_A0389_v1.md#rank-jumps)) gives $\mathsf A\iff(\mathsf A_{\mathrm{fp}}\wedge\mathsf C)\iff(\mathsf A_{\mathrm{fp}}\wedge\mathsf R)$.
Here $\mathsf C$ means that the nullity of each integral Gram matrix is computable relative to the group's word problem, with an algorithm allowed to depend on the group and matrix.
Under $\neg\mathsf A$, C447 deduces marked continuity for rational matrices from $\mathsf C$ and for complex matrices from complete deletion $\mathsf R$.
With $\mathsf A_{\mathrm{fp}}$, marked continuity for integral matrices would suffice by density of recursively presentable realizations of finite word tests.
The implication from $\mathsf A$ to that continuity is not supplied by C447.
See the [corrected premises of A0004](../tasks/Yin_T_A0004_v2.md#computability-and-the-separate-continuity-condition).
If failure is confined to marked limits, the [injective Gram construction](../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) ([R390](../audits/reviews/Yin_R_A0390_v1.md#injective-determinants)) converts a word-problem-degree-$0'$ jump into a single injective positive integral matrix of determinant zero, while [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) ([R403](../audits/reviews/Yin_R_A0403_v1.md#uniform-nullities)) proves unconditionally that universal determinant-class finiteness reduces to injective positive integral Gram matrices and that any marked jump under $\neg\mathsf A$ produces a determinant-zero injective matrix.
On single-group universal representatives, [C413](../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) ([R355](../audits/reviews/Yin_R_A0355_v1.md#conjugacy-orbit)) and [C415](../claims/Yin_C_A0415_v1.md#decision-reviewed-one-dimensional-edge) ([R357](../audits/reviews/Yin_R_A0357_v1.md#one-dimensional-edge)) compress failure under $\mathsf A_{\mathrm{fp}}$ to one bounded-$\ell^1$-norm conjugacy-orbit pencil over Chiodo's universal finitely presented torsion-free group $U$ whose injective samples send $\mathcal P_U$ to $-\infty$ (whereas varying-triple rational determinants already attain every positive rational on $U$ at size two under the prime-field premise in [C434](../claims/Yin_C_A0434_v1.md#decision-reviewed-rational-determinants), [R376](../audits/reviews/Yin_R_A0376_v1.md#rational-determinants)), and [C414](../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) ([R356](../audits/reviews/Yin_R_A0356_v1.md#fixed-word-problem)) supplies an exact single-group test at word-problem degree $0'$.

On concrete covered-quotient families, rational affine Taylor-rank truncations are handled by [C427](../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) ([R369](../audits/reviews/Yin_R_A0369_v1.md#taylor-ranks)) with [Yin_S_A0015](Yin_S_A0015.md#current-allocation).
The $p$-adic analytic pro-$p$ coset and finite-permutation approximation chain—from free-word separation diagnostic [C376](../claims/Yin_C_A0376_v1.md#decision-reviewed-free-word-separation) ([R299](../audits/reviews/Yin_R_A0299_v1.md#whole-free-word-separation-and-sharp-degree-witness); compare [D34](../drafts/Yin_D_A0034.md#a-combined-twist-detects-a-mixed-commutator)) and analytic-double approximation [C377 v1](../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) through sofic permutation products [C393](../claims/Yin_C_A0393_v1.md#decision-reviewed-permutation-products) ([R334](../audits/reviews/Yin_R_A0334_v1.md#finding)), separable sofic doubles [C377 v8](../claims/Yin_C_A0377_v8.md#decision-reviewed-sofic-ambient) ([R304 v8](../audits/reviews/Yin_R_A0304_v8.md#whole-finding)), and rationally conjugate scaling/transvection graphs [C377 v12](../claims/Yin_C_A0377_v12.md#decision-reviewed-rationally-conjugate-edges) ([R304 v12](../audits/reviews/Yin_R_A0304_v12.md#finding))—is now complete and integrated into [Yin_S_A0002](Yin_S_A0002.md#current-allocation).
In particular, finite-interval auxiliary-kernel covers and [C382 v9](../claims/Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel) paired with [C454](../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) fully settle canonical complex matrix-rank integrality and semifir rank equality on $G_{\mathrm{sc}}$ despite the whole-group residual-finiteness obstruction of [L88 v1](../ledger/Yin_L_A0088_v1.md#every-finite-image-kills-the-same-word) ([R313](../audits/reviews/Yin_R_A0313_v1.md#separation-obstruction-finding); compare [L88 v2](../ledger/Yin_L_A0088_v2.md#abstract-division) and [CD11](../audits/literature/CD11/Yin_U001.md#hnn-soficity)).

## Mechanism and known inputs

For a marked-group or tracial-tuple approximation $G_i\rightarrow G$, transporting a fixed word matrix $A$ to $A_i$ passes rank integrality to $G$ whenever the approximants have integer ranks and $\operatorname{rk}_{G_i}(A_i)\rightarrow\operatorname{rk}_G(A)$ ([L1](../ledger/Yin_L_A0001_v1.md#approximation-probe)).
`JZ19` (with its centralizer tensor lower bound verified in [C2](../claims/Yin_C_A0002_v1.md#statement)) and [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) supply rank convergence whenever the approximants are sofic or satisfy uniform linear integral determinant bounds $\mathcal P\ge -Ck$, while `JZLA20` covers virtually locally indicable targets and the [KLS17 descending-chain theorem](../audits/literature/KLS17/Yin_U001.md#precise-coefficient-approximation-and-finite-subgroup-lifting) requires torsion-free quotients with determinant bounds and algebraic coefficients.
Without a determinant bound or soficity on the approximants, weak spectral convergence alone cannot prevent near-zero singular-value mass from collapsing into the limiting kernel.

## One power for integral coefficients

For a torsion-free group \(G\), [C779](../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) and [R731](../audits/reviews/Yin_R_A0731_v1.md#finding) replace successive eliminations by solving against an entire invertible submatrix.
For a nonzero \(m\)-by-\(n\) matrix with complex coefficients spanning dimension \(s+1\) over \(\mathbb Q\), integral matrix ranks on \(G^N\) suffice, where
\[
                        N=\binom{s\min(m,n)+1}{s}.
\]
Finite presentations are preserved in this reduction.
The distinction between the full and finitely presented cases still matters, since the word problem of any finitely marked subgroup of a finitely presented group is computably enumerable by substitution of its generators.
The [closed class in C414](../claims/Yin_C_A0414_v1.md#two-choices-of-word-problem) has no such member.

For [C781](../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) and [R732](../audits/reviews/Yin_R_A0732_v1.md#finding), the sparse matrices \(A+xP+yQ\) have a signed monomial determinant when the letters commute.
There are at most three terms in each row and column.
On the fixed torsion-free \(J_1\), a failure of A0001 forces their nullities to be dense in the nonnegative reals.
For A0004 the same test uses the union over odd positive distances of the pairs \(b,s^{-l}bs^l\) in \(U\).
The groups and pairs are specified before asking whether the rank assertions hold.

## A single symmetric probability measure

The [measure of C784](../claims/Yin_C_A0784_v1.md#statement), checked in [R736](../audits/reviews/Yin_R_A0736_v1.md#finding), is fixed before either rank question.
Take \(W=H^s\rtimes F\) where \(F\) is finite and permutes the factors, and test all pairs of elements in \(W\).
For A0001 use finitely generated torsion-free \(H\), and for A0004 use finitely presented torsion-free \(H\).
In either case a polynomial lower bound in \(1/|F|\) for the positive kernel dimensions of this measure suffices.
A failure would give exponentially small positive kernel dimensions along a sequence with a single \(H\) and polynomially growing \(|F|\).
The first step up to \(H\) in this test depends on the input class.

## A periodic sequence with linear index

By [C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic) and [R748](../audits/reviews/Yin_R_A0748_v1.md#finding), a different fixed measure uses just one rotation of odd order \(m\) on every layer together.
All entries of the pair are prescribed by fixed lists at fixed positions, with positions read modulo the cycle length.
The finite group in the extension has order \(c m\) with \(c\) independent of \(m\).
Under a positive answer every positive kernel dimension is at least \(1/(cm)\).
A negative answer gives \(c'\beta^m/m\) for every odd \(m\ge3\), with \(0<\beta<1\).
It therefore suffices to preclude a strictly positive lower exponential rate along one such family.
In a marked limit the kernel dimension can tend to zero in either case.
A transfer proof must detect the rate or separately exclude those small kernels.

## A relation whose rank changes in the limit

Suppose complex strong Atiyah holds for finitely presented torsion-free groups and fails for some torsion-free group.
By [C772](../claims/Yin_C_A0772_v1.md#decision-reviewed-dyadic-classes) and [R724](../audits/reviews/Yin_R_A0724_v1.md#single-relation), on one finitely generated torsion-free wreath product the formal localization \(B\) at the matrices invertible in the affiliated algebra has a selfadjoint element \(a\) evaluating to a projection of trace \(1/2\).
Put \(I=B(a^2-a)B\).
For every positive \(l\) the cokernel of \(K_0(B)\to K_0(B/I^l)\) contains a copy of \(\mathbb Z[1/2]/\mathbb Z\).
One integral matrix encoding the defect loses one unit of rank along a marked limit.
A faithful group representation whose trace agrees with the regular trace on an arbitrarily large prescribed ball can exhibit the same projective obstruction.
Any exclusion by lifting classes must use more of the regular representation than such a finite trace comparison.
The half projection already lies in the actual division closure, so it does not witness a failure of A0003.

[C805](../claims/Yin_C_A0805_v1.md#decision-reviewed-distant-cosets) gives another possible source of a jump.
A fixed rational regular expression at rank distance at most \(\delta/16\) from a coset coefficient of rank \(\delta\) would suffice, if \(\delta\) stayed bounded below and the shortest words reaching the cosets grew without bound.
The two additional letters used in the proof belong to a free abelian normal subgroup.
The [determinant estimate](Yin_S_A0049.md#which-distances-can-grow) works also for a shrinking \(\delta\).

## Locality and continuity at a marking

Take the formal localization at a given group \(G\), and evaluate it on all nearby tuples of Chiodo's universal group modulo families with rank tending to zero.
In [C810](../claims/Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit) and [R762](../audits/reviews/Yin_R_A0762_v1.md#finding) the image \(A\) maps onto the actual division closure at \(G\).
The kernel lies in the Jacobson radical of \(A\).
Locality of all such \(A\) is equivalent to A0001, even over the rationals.
Regularity of one \(A\) is equivalent to equality of the actual closures and rank continuity there over the chosen field.
Under A0004 regularity at one marking is equivalent to continuity there, since then continuity already gives integral ranks.
A matrix with an inner inverse over the actual division closure gives one matrix over the kernel of formal evaluation whose upper limiting rank bounds the jump from above.
For a division ring at the limit an invertible minor gives exact equality.

In particular a positive jump from [C809](../claims/Yin_C_A0809_v1.md#decision-reviewed-original-letters) at a torsion-free limit with equal closures would give a nonnilpotent selfadjoint element in that kernel.
The jump occurs already for a fixed matrix on the initial letters.
The [finite-distance loss](Yin_S_A0049.md#which-distances-can-grow) also needs only the initial letters.

## Approximation from presentations

Suppose the limit group acts amenably on a nonempty set.
In [C811](../claims/Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) and [R763](../audits/reviews/Yin_R_A0763_v1.md#finding), a positive jump transfers to a finitely generated subgroup of one point stabilizer with arbitrarily small additive loss.
The loss can be zero at discrete rank group.
This works even for tracial unitary approximants with convergent moments and vanishing ranks of the true relator defects.
For passage from A0004 to A0001 it suffices instead to approximate by marked torsion-free groups mapping onto the limit and satisfying an increasing directed family of computably enumerable sets of true relators.
This last property passes from the stabilizers too and starts with every group whose finitely generated subgroups are recursively presentable.
If A0004 holds, look for a failure of A0001 outside the closure of this class under the operations in C811.
A putative failure must keep an upper rank discrepancy when arbitrary computably enumerable subsets of the true relators are imposed.

## Subgroups with finite abelianization

In [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) and [R767](../audits/reviews/Yin_R_A0767_v1.md#finding) the lower rank extends naturally along a cyclic quotient of each finitely generated subgroup with infinite abelianization.
If it is integral and agrees with a larger Sylvester rank on all finitely generated subgroups with finite abelianization, the two ranks are equal and integral.
For locally indicable groups this gives maximality among all Sylvester ranks for every Hughes-free rank.
It leaves incomparable ranks open.

Apply this to the actual regular rank and use [C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples) and [R768](../audits/reviews/Yin_R_A0768_v1.md#finding).
Under A0004 the class for approximation from presentations over \(\mathbb C\) is closed also under passing to a torsion-free group whenever all its finitely generated subgroups with finite abelianization already belong to the class.
A failure of A0001 under A0004 would therefore occur on such a subgroup outside this larger class.
For marked or tracial convergence with the relator condition of C811, the corresponding transfer assumes integrality on those subgroups, with no condition on ranks of approximants.
For a locally indicable limit even the tracial conclusion follows.

In a marked sequence with integral ranks in the approximating groups, any positive jump gives a fixed word tuple and an injective square matrix on the tuple with logarithms tending to minus infinity along a subsequence.
The chosen subgroup has finite abelianization both before and at the limit, and the matrix acquires a kernel there.
Here one need not assume integrality at the limit.
Thus for [the cosets in C809](../claims/Yin_C_A0809_v1.md#statement), on such a family test for this loss on the original letters even if the ranks of the coefficients tend to zero.

[C821 v2](../claims/Yin_C_A0821_v2.md#decision-reviewed-common-denominator) and [R775](../audits/reviews/Yin_R_A0775_v1.md#finding) give the same detection of marked and tracial jumps on subgroups with finite abelianization for complex ranks with a common denominator there.
The denominator hypothesis concerns the limit, with no bound at the approximants.
When the approximants have complex ranks in \(L^{-1}\mathbb Z\), [C823](../claims/Yin_C_A0823_v1.md#decision-reviewed-bounded-row) and [R777](../audits/reviews/Yin_R_A0777_v1.md#finding) instead detect a jump by one injective square matrix in a subgroup with finite abelianization after adjoining a fixed free factor.
There is no rank assumption on the limit in this direction.
The row in C823 (1) suffices on the original groups if it is already available.
For a rational jump the matrix can be integral.

## First discriminating step

Because finite-interval and rational-conjugacy graph approximations are settled by [C377 v12](../claims/Yin_C_A0377_v12.md#decision-reviewed-rationally-conjugate-edges), active work targets the marked-continuity and computability questions separated by [C447](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps), [C448](../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants), [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits), and [C727](../claims/Yin_C_A0727_v1.md#decision-reviewed-common-supremum).
Test whether individual integral-linear rank continuity on marked torsion-free sequences can fail without producing a finite-word witness on $U$ ([C413](../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit)), or whether an explicit marked sequence exhibits omitted-zero determinant collapse on an injective positive integral Gram matrix ([C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero)).

## Decision conditions and contribution

Continue when an investigation either supplies tracial/marked models satisfying the linear integral lower bound (1) of [C726](../claims/Yin_C_A0726_v1.md#statement) outside the sofic and rational-conjugacy graph classes, or tests the marked-jump-to-zero-determinant equivalence ([C448](../claims/Yin_C_A0448_v1.md#statement) and [C461](../claims/Yin_C_A0461_v1.md#statement)) on a concrete non-residually-finite family.
Finite quotients with growing denominators or weak moment convergence without singular-tail control do not advance this route.

---
author: Yin
---
# Direct-power determinant permanence, p-adic completed rational evaluations, and same-group modular stable finiteness

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Settle mixed direct-product permanence and its implication $D(G)\Longrightarrow D^\infty(G)$ alongside single-group modular stable finiteness and $p$-adic rational evaluation faithfulness (Branch 1 of the intrinsic characterization contract). |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Determine how single-group $p$-adic compatible-rank deficits and direct-power determinant permanence constrain individual determinant class and separate exact rational-evaluation kernels from growing-complexity approximations (C663, C673, and C762). |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Test whether integral rank and determinant bounds on a torsion-free group persist on finite direct powers and force positive-characteristic matrix stable finiteness on $G$ itself. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Decide direct-power determinant and rank stability on finitely presented torsion-free groups where positive-characteristic one-sided inverse lifts would obstruct direct-power closure. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary active root for A0008 v2 Branch 1 (with Stage-2 mod-$p^k$ bordered-idempotent reductions on $G=\mathbb Z$ curtailed in [Yin_S_A0113](Yin_S_A0113.md#route) after [L168](../ledger/Yin_L_A0168_v1.md#bordered-pencil-falsification) established `C587` Archimedean-vs-$p$-adic trace sign reversal and mod-$p^2$ square-zero lifts of rank-$1$ projections over $\mathbb Q[\mathbb Z]$): combine all-prime finite-integer-Gram frame bounds ([C1203 (7)](../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes)), L167 Proposition 2 on finitely supported zero-ideal exclusions, prime-power $p^a$ translations of C1248 interval-width symmetry for single-copy compatible ranks (C663), and quotienting by the largest locally finite normal $p$-subgroup $O_p^{\mathrm{lf}}(G)$ (C1160, C752, and D110) toward $D(G)\Longrightarrow\mathrm{EF}_p(G), \mathrm{SF}_+(G)$, alongside split-word direct-product permanence $D(Q_1)\wedge D(Q_2)\stackrel{?}{\Longrightarrow}D(Q_1\times Q_2)$ with Yin_S_A0048. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0017](Yin_S_A0017.md#route) | Absorbs same-group modular direct-finiteness Schur elimination (C464, C469, C473, and C474) and rational determinant-majorant separation (C466). |
| predecessor | [Yin_S_A0025](Yin_S_A0025.md#route) | Carries the $p$-adic completed rational evaluation homomorphism, modular inverse error powers, and radical character bounds separated from multi-prime circuit compression. |
| predecessor | [Yin_S_A0032](Yin_S_A0032.md#route) | Carries the unfinished direct-power and mixed-product determinant and rank permanence questions after completion of the finitely presented nonsofic separation in C590. |

<a id="direct-powers-before-the-finite-attachments"></a>
<a id="compatible-ranks-from-one-determinant-bound"></a>
## Breakthrough Target and Mechanism

This main strategy governs Branch 1 of [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract): whether single-copy $D(G)$ implies all-power $D^\infty(G)$, positive-characteristic matrix stable finiteness $\mathrm{SF}_+(G)$, and injectivity ($\mathrm{EF}_p(G)$) of the $p$-adic completed rational evaluation homomorphism $\mathrm{ev}_p:\mathcal E_p(G)\rightarrow U_G$ ([C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations)).
Under all-power $D^\infty(G)$, both $\mathrm{SF}_+(G^b)$ ([C473](../claims/Yin_C_A0473_v1.md#decision-reviewed-coset-coefficients), [C591 v2](../claims/Yin_C_A0591_v2.md#statement)) and $\mathrm{EF}_p(G)$ at every prime $p$ across arbitrary torsion ([C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations)) hold unconditionally.
From single-copy $D(G)$ alone, [C663](../claims/Yin_C_A0663_v1.md#decision-reviewed-compatible-ranks), [C673](../claims/Yin_C_A0673_v1.md#decision-reviewed-prime-contributions), and [C738](../claims/Yin_C_A0738_v1.md#decision-reviewed-modular-inverses) construct compatible Sylvester matrix ranks across all $(\mathbb Z/p^a\mathbb Z)G$ whose cumulative prime-weighted deficit is bounded by $\mathcal P_G$ and whose common zero set on $\mathcal E_p(G)$ equals $\ker\mathrm{ev}_p$.
Using conjugation isolation, Følner multipliers, Vandermonde coset bounds, and nilpotent ideal intersections ([C638](../claims/Yin_C_A0638_v1.md#decision-reviewed-centralizer-restriction), [C646](../claims/Yin_C_A0646_v1.md#decision-reviewed-multipliers), [C678](../claims/Yin_C_A0678_v1.md#decision-reviewed-bounded-torsion)–[C690](../claims/Yin_C_A0690_v1.md#decision-reviewed-nilpotent-ideal-intersection), [C704](../claims/Yin_C_A0704_v1.md#decision-reviewed-coset-comparisons), [C739](../claims/Yin_C_A0739_v1.md#decision-reviewed-lamp-comparisons)), single-copy $D(G)$ already proves $\mathrm{EF}_p(G)$ when the sofic radical $S(G)$ is torsion-free elementary amenable (or bounded-torsion elementary amenable / locally finite abelian-by-torsion-free elementary amenable), proves $\mathrm{SF}_+(G)$ when $S(G)$ is virtually solvable or hyperabelian, and excludes all nonzero zero-ideal elements of support size at most four when $G$ has no $p$-torsion ([C752](../claims/Yin_C_A0752_v1.md#decision-reviewed-short-supports)).

[C1125](../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests) constructs uniform finite group evaluations for free letters commuting with any ranked coefficient ring.
[C1128](../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) identifies this greatest extension with the tracial tensor product, including for varying unbounded coefficients.
[C1129](../claims/Yin_C_A1129_v1.md#decision-reviewed-triangular-tests) shows that the modular inverse assertion alone passes to every HNN extension centralizing a subgroup.
The two implications between rational evaluations each pass from one copy to its product with a free group, and also to free products with a free group under the stated conjugacy or finite separation conditions.
On all powers they pass to graph products with no separation hypothesis when the required mixed products have the property.
The common test in (4) uses only products of rational values from successive copies.
An arbitrary pivot coupling those copies is outside this calculation.

For free variables, [C1132](../claims/Yin_C_A1132_v1.md#decision-reviewed-subgroup-counts) computes the greatest rank over a finite module by counting solutions on random covers.
[C1134](../claims/Yin_C_A1134_v1.md#decision-reviewed-field-uniformity) allows the field and the coefficients to be chosen after the permutations.
Its large characteristic comparison with sofic group ranks does not give a rank on each fixed small prime field for an arbitrary group.
[C1136](../claims/Yin_C_A1136_v1.md#decision-reviewed-valuation-product) controls the scalar extension to a truncated valuation ring even when the regular coefficient ring has nondiscrete rank.
[C1137](../claims/Yin_C_A1137_v1.md#decision-reviewed-large-moduli) compares image lengths on arbitrary sofic models for every sufficiently large modulus, with all matrix coefficients chosen after the models.
For a fixed prime this controls growing precision and the proportion of large finite orders.
Under \(D(G)\) alone, [C1141](../claims/Yin_C_A1141_v1.md#decision-reviewed-chain-rings) gives comparison and moving coefficient limits without a sofic model, for arbitrary finite commutative chain rings of increasing characteristic.
At each precision choose any rank satisfying the one-modulus inequalities (1) there.
For a characteristic zero limit the tests on abelian and finite cyclic subgroups of [C1140](../claims/Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) replace the comparison with permutation models.
In particular, at fixed support and size all rank choices over finite fields of increasing prime characteristic test the complex rank lattice.
A failure of faithfulness at the first digit can still disappear on normalizing by precision.
[C1144](../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders) computes the limiting ranks for every pattern of scalar orders, including intermediate orders.
[C1146](../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) recovers them by averaging the quadratic observations on a logarithmic scale.
[C1148](../claims/Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) realizes every such simultaneous limit with a bounded extension degree at each prescribed accuracy, uniformly over marked groups satisfying the determinant bound.
The orders before truncation matter, and at a fixed prime one may have to clear a common denominator.

[C1154](../claims/Yin_C_A1154_v1.md#decision-reviewed-greatest-valued-extensions) identifies the comparison rank at a given precision as the greatest extension of the constant rank.
[C1151](../claims/Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) determines the extension by one scalar multiplier on all residue coefficient matrices.
[C1152](../claims/Yin_C_A1152_v1.md#decision-reviewed-moving-exact-points) specifies when changes of the constant rank allow uniform control over varying parameters.
For marked groups with the determinant bound and one common rank lattice, [C1153](../claims/Yin_C_A1153_v1.md#decision-reviewed-finite-parameters) reduces the whole distribution for each fixed word matrix to a finite list of integer polynomial orders and word relations.
This controls the limit at increasing primes and leaves the small fixed primes open.
[C1155](../claims/Yin_C_A1155_v1.md#decision-reviewed-ordered-groups) and [C1157](../claims/Yin_C_A1157_v1.md#decision-reviewed-all-scales) give finite tables to any specified accuracy without the common rank lattice, also at successive scales.
At fixed precision on a free group, [C1156 (1)](../claims/Yin_C_A1156_v1.md#decision-reviewed-first-kernel) realizes the greatest rank of a pencil by generic matrices of size bounded by the largest rank of a nonconstant coefficient.

At characteristic zero the candidate limit must give the same rank to matrices with the same column Gram matrix and likewise for row Gram matrices, by [C1212](../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison).
This still allows every rank pulled back from a truncated augmentation algebra of a free group by [C1213](../claims/Yin_C_A1213_v1.md#decision-reviewed-free-group-jets).
Even all the iterated product inequalities there leave a [finite obstruction in dimension five](../claims/Yin_C_A1217_v1.md#decision-reviewed-fifteen-tests).
Thus a transfer from an abstract rank on the coefficient algebra to a logarithmic limit needs extra restrictions.
For a commutative parameter algebra over a fixed finite factor one can test the family at all scales on ideal rows on a smooth curve by [C1214](../claims/Yin_C_A1214_v1.md#decision-reviewed-real-curve-scales).
For arbitrary affine parameters with involution, [C1218](../claims/Yin_C_A1218_v1.md#decision-reviewed-scalar-kernels) describes all simultaneous limits in this factor setting by a single scalar kernel.
Here the scales come from ordinary real logarithms.
Passage to a fixed small prime remains a separate problem.
[C1219](../claims/Yin_C_A1219_v1.md#decision-reviewed-central-tests) now handles an arbitrary fixed finite tracial coefficient algebra with its prescribed trace.
Putting the center inside the scalar polynomials suffices.
With diffuse center one can realize all limits without adjoining any copies.
For noncommuting parameters, [C1221](../claims/Yin_C_A1221_v1.md#decision-reviewed-three-layers) gives a complete test for modules of dimension at most five killed by the third power of the augmentation ideal.
Two generators already give a five-dimensional failure of realization despite every weighted product test there.
[C1225](../claims/Yin_C_A1225_v1.md#decision-reviewed-sharp-weights) computes the largest coefficient of this example in any realizable rank.
It is \(5/6\), attained by adjoining a trivial summand.
Six matrix ranks bound the coefficient even if the remaining rank is arbitrary.
The same argument for longer chains estimates the dimensions of images after taking a quotient by a solution space.
[C1244](../claims/Yin_C_A1244_v1.md#decision-reviewed-positive-layer) uses a scalar that varies with the observation scale to identify the powers of the augmentation ideal at either extremal dimension.
It tests realizability by a shift and positivity on one layer when the endomorphism algebra acts completely reducibly there.
[C1245](../claims/Yin_C_A1245_v1.md#decision-reviewed-doubled-order) allows a second subdivision when that action has a nilpotent ideal.
For an indecomposable module with a two-dimensional top at order \(q\), [C1246](../claims/Yin_C_A1246_v1.md#decision-reviewed-top-two) leaves only dimensions \(2q\) and \(2q-1\).
In the latter case one scalar arc must work.
[C1247](../claims/Yin_C_A1247_v1.md#decision-reviewed-cyclic-summands) completes the test for all modules at the trivial character with top dimension at most two.
For any sum of cyclic modules the first layer that branches violates one of the Gram rank symmetries.
Distinct dimensions then force separate scalar arcs.
[C1248](../claims/Yin_C_A1248_v1.md#decision-reviewed-chain-classification) treats arbitrary multiplicities.
Within each length the modules obtained by removing the first and last layers must have the same multiplicities.
Odd lengths require selfduality on each chain and even lengths require it after removing the last layer.
Together with uniseriality and conjugate duality of the full list this suffices.
The proof compares equal widths at the ends of spectral intervals even after splitting off one summand of a system of equations.
Test whether a version with powers of a prime in place of the real scalars gives extra inequalities for the compatible ranks of C663.

[C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames) tests the desired bound by comparing the integer energies of two finite lists of columns over the product with the constraint \(VV^*=cI\).
[C1204](../claims/Yin_C_A1204_v1.md#decision-reviewed-integral-substitutions) rules out a general transfer by replacing each label in a test by the same integral matrix wherever it occurs, even if the substitution can be chosen anew for each test.
Keeping the first finitely generated group fixed in these substitutions forces the second group to be sofic.
Without this restriction a test realizing the infimum on a positive matrix with just two spectral values still gives an obstruction on powers of C696, where all determinant bounds hold.
Seek a comparison using only negative tests or changing the family of columns as a whole.

## Central Obstruction and Key Open Points

Three concrete gaps separate single-copy $D(G)$ from universal $D^\infty(G)$, $\mathrm{EF}_p(G)$, and $\mathrm{SF}_+(G)$:
1. **Locally finite normal $p$-subgroups and support size $\ge 5$:** When $S(G)$ contains locally finite normal $p$-subgroups lacking global ascending abelian series (as on the two-sided wreath product of [C688](../claims/Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start) and the solvable double-obstruction group of [D110](../drafts/Yin_D_A0110.md#combining-the-two-obstructions-in-one-finitely-generated-group), or local difference-group quotients at support size $\ge 5$ in `C752`), characteristic-$p$ permutation traces lose $p$-power normalization ([D90](../drafts/Yin_D_A0090.md#the-remaining-central-obstruction)).
2. **Diagonal direct-product Rank disagreement:** For a single common central element as in [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center), `C752`'s two-term bound already kills the element in every $D$-positive quotient, so testing $D(G_1)\wedge D(G_2)\stackrel{?}{\Longrightarrow}D(G_1\times G_2)$ requires splitting omitted-word supports across $G_1$ and $G_2$ prior to central identification, where two $D$-positive factors need not induce compatible modular ranks on shared relations.
3. **Converse separation:** [C753](../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample)–[C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) refute $\mathrm{SF}_+^\infty(G)\Longrightarrow D(G)$, while trivial-character central-difference vanishing vs. $\mathrm{EF}_p$ on central extensions ([C766](../claims/Yin_C_A0766_v1.md#decision-reviewed-central-coefficients)) remains open with [Yin_S_A0048](Yin_S_A0048.md#route).

<a id="next-step-and-decision-conditions"></a>
## Next Discriminating Step and Decision Conditions

Test whether the successive copies in [C1129 (4)](../claims/Yin_C_A1129_v1.md#linearization-at-the-identity) can separate an analytic zero with a nonzero leading digit on one group.
Conjugation separates positions with infinite orbits, but does not give the commuting copies in the interpolation of [C591 v2](../claims/Yin_C_A0591_v2.md#interpolation-on-the-support).
A test for arbitrary pivots over two commuting factors would address the mixed product problem.

[C1156](../claims/Yin_C_A1156_v1.md#decision-reviewed-first-kernel) gives a first kernel on a free group compatible with the sharp comparisons on every prescribed coefficient rank bound, all cyclic matrices and prescribed short supports.
The unrestricted inequalities exclude that family by Vandermonde matrices.
Even the unrestricted inequalities and invariance under all group endomorphisms permit failure of the repeated-label test by [C1160](../claims/Yin_C_A1160_v1.md#decision-reviewed-repeated-labels).
The examples are supported in finite normal \(2\)-subgroups.
Test whether on the quotient by the largest locally finite normal \(p\)-subgroup any such failure forces a quantitative violation of the unrestricted comparison.

1. **Extend compatible-rank zero-ideal recursion beyond four terms, audit local $p$-series, and exploit group-basis $\mathbb F_p[G]$ square-zero geometry ([C752](../claims/Yin_C_A0752_v1.md#decision-reviewed-short-supports), [D110](../drafts/Yin_D_A0110.md#a-three-term-obstruction-to-lifting-the-ideal-argument-and-a-rank-test-by-powers), [L167](../ledger/Yin_L_A0167_v1.md#cross-disciplinary-survey-and-evaluation-of-1d-to-higher-d-localization-and-amplification-mechanisms)).**
   Test translated-conjugate subtraction on minimal zero-ideal supports of size $\ge 5$ (including supports generating subgroups with no abelian normal subgroup) and audit the $O_p(\log^2(2+s))$ character selector on the solvable double-obstruction group of `D110`.
   For Stage 2 of `L167` Amplification Architecture III (paired with [Yin_S_A0113](Yin_S_A0113.md#route), [Yin_S_A0013](Yin_S_A0013.md#route), and [Yin_S_A0099](Yin_S_A0099.md#route)), run the one-round `D` boundary-falsification probe of `Yin_S_A0113` on bordered integer pencils over $G=\mathbb Z$ and [C1697](../claims/Yin_C_A1697_v1.md#statement) first: if bordered matrix inversion already absorbs Proposition 2's mod-$p^k$ nilpotent-lift constraint on $G=\mathbb Z$, immediately pause the mod-$p^k$ bordered-idempotent sub-branch for `A0001`/`A0004` and channel arithmetic coupling into [C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames) multi-prime integral frames while continuing `A0008 v2` zero-ideal recursion here.
2. **Test split-word direct-product permanence ([C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center), [Yin_S_A0048](Yin_S_A0048.md#route)).**
   Construct quotient pairs $(Q_1,Q_2)$ killing complementary subsets of omitted triangle words so each projection loses the deficit individually, and test whether $D(Q_1)\wedge D(Q_2)$ can coexist with $\neg D(Q_1\times Q_2)$.

## Evidence Pointers

- All-power $D^\infty\Rightarrow\mathrm{SF}_+,\mathrm{EF}_p$ and single-copy compatible prime-power Sylvester ranks: [C473](../claims/Yin_C_A0473_v1.md#decision-reviewed-coset-coefficients), [C474](../claims/Yin_C_A0474_v1.md#decision-reviewed-schur-realization), [C581](../claims/Yin_C_A0581_v1.md#reduction-modulo-an-integer), [C583](../claims/Yin_C_A0583_v1.md#decision-reviewed-coset-equations), [C584](../claims/Yin_C_A0584_v1.md#one-sided-inverses-at-increasing-precision), [C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations), [C591 v2](../claims/Yin_C_A0591_v2.md#statement), [C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts), [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations), [C603](../claims/Yin_C_A0603_v1.md#decision-reviewed-computable-rank-gap), [C606](../claims/Yin_C_A0606_v1.md#decision-reviewed-sharp-completed-tests), [C663](../claims/Yin_C_A0663_v1.md#decision-reviewed-compatible-ranks) ([R614](../audits/reviews/Yin_R_A0614_v1.md#finding)), [C673](../claims/Yin_C_A0673_v1.md#decision-reviewed-prime-contributions) ([R624](../audits/reviews/Yin_R_A0624_v1.md#finding)), [C738](../claims/Yin_C_A0738_v1.md#decision-reviewed-modular-inverses) ([R689](../audits/reviews/Yin_R_A0689_v1.md#finding)), and [C739](../claims/Yin_C_A0739_v1.md#decision-reviewed-lamp-comparisons).
- Single-copy sofic-radical subgroup classes, four-term exclusion, and central-character evaluations: [C592](../claims/Yin_C_A0592_v1.md#decision-reviewed-finite-orbits), [C594](../claims/Yin_C_A0594_v1.md#decision-reviewed-arbitrary-action), [C600](../claims/Yin_C_A0600_v1.md#decision-reviewed-diagonal-products), [C604](../claims/Yin_C_A0604_v1.md#decision-reviewed-higher-precision), [C612](../claims/Yin_C_A0612_v1.md#decision-reviewed-one-copy-lattices), [C618](../claims/Yin_C_A0618_v1.md#decision-reviewed-finitary-traces), [C638](../claims/Yin_C_A0638_v1.md#decision-reviewed-centralizer-restriction), [C646](../claims/Yin_C_A0646_v1.md#decision-reviewed-multipliers), [C678](../claims/Yin_C_A0678_v1.md#decision-reviewed-bounded-torsion)–[C690](../claims/Yin_C_A0690_v1.md#decision-reviewed-nilpotent-ideal-intersection), [C704](../claims/Yin_C_A0704_v1.md#decision-reviewed-coset-comparisons), [C752](../claims/Yin_C_A0752_v1.md#decision-reviewed-short-supports) ([R703](../audits/reviews/Yin_R_A0703_v1.md#finding)), [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center), [C762](../claims/Yin_C_A0762_v1.md#simultaneous-limits), [C766](../claims/Yin_C_A0766_v1.md#decision-reviewed-central-coefficients) ([R718](../audits/reviews/Yin_R_A0718_v1.md#finding)), [D90](../drafts/Yin_D_A0090.md#the-remaining-central-obstruction), and [D110](../drafts/Yin_D_A0110.md#a-three-term-obstruction-to-lifting-the-ideal-argument-and-a-rank-test-by-powers).
- Chain-ring precision limits, locally finite normal $p$-subgroup repeated-label countermodels, integral frames, trivial-character cyclic-module chain classification, and Euler–Gauss–Witt matrix trace congruences: [C1125](../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests), [C1128](../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity)–[C1129](../claims/Yin_C_A1129_v1.md#decision-reviewed-triangular-tests), [C1132](../claims/Yin_C_A1132_v1.md#decision-reviewed-subgroup-counts), [C1134](../claims/Yin_C_A1134_v1.md#decision-reviewed-field-uniformity), [C1136](../claims/Yin_C_A1136_v1.md#decision-reviewed-valuation-product)–[C1137](../claims/Yin_C_A1137_v1.md#decision-reviewed-large-moduli), [C1140](../claims/Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests)–[C1141](../claims/Yin_C_A1141_v1.md#decision-reviewed-chain-rings), [C1144](../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders), [C1146](../claims/Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders), [C1148](../claims/Yin_C_A1148_v1.md#decision-reviewed-scalar-realization), [C1151](../claims/Yin_C_A1151_v1.md#decision-reviewed-abstract-orders)–[C1157](../claims/Yin_C_A1157_v1.md#decision-reviewed-all-scales), [C1160](../claims/Yin_C_A1160_v1.md#decision-reviewed-repeated-labels), [C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames)–[C1204](../claims/Yin_C_A1204_v1.md#decision-reviewed-integral-substitutions), [C1212](../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison)–[C1214](../claims/Yin_C_A1214_v1.md#decision-reviewed-real-curve-scales), [C1217](../claims/Yin_C_A1217_v1.md#decision-reviewed-fifteen-tests)–[C1219](../claims/Yin_C_A1219_v1.md#decision-reviewed-central-tests), [C1221](../claims/Yin_C_A1221_v1.md#decision-reviewed-three-layers), [C1225](../claims/Yin_C_A1225_v1.md#decision-reviewed-sharp-weights), [C1244](../claims/Yin_C_A1244_v1.md#decision-reviewed-positive-layer)–[C1248](../claims/Yin_C_A1248_v1.md#decision-reviewed-chain-classification), and [L167](../ledger/Yin_L_A0167_v1.md#cross-disciplinary-survey-and-evaluation-of-1d-to-higher-d-localization-and-amplification-mechanisms).

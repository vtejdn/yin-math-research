---
author: Yin
---
# Finite-rank commutators, kernel projections, and division-closure regularity

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Prove triviality of scalar rational kernel projections and exclude rank-one right-commutator sums on a fixed finite marking, establishing that the affiliated division closure is a division ring. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Decide how far the local commutation condition can be removed for finitely generated torsion-free groups via rational kernel-projection membership, rank-closure versus exact equality, and rank-one commutator range separation. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test division-closure regularity, recursive word-problem trace constraints, and conjugacy-orbit rank stability on finitely presented torsion-free groups and the single universal group $U$. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Detect a single integral matrix with divergent negative logarithmic integral from failure of abelian-subgroup descent or nonconstant cyclic projection traces (C694). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary active root for A0003 ($D_G=R_G$) and Stage 1 of L167 Amplification Architecture III (with children Yin_S_A0004, Yin_S_A0044, and Yin_S_A0102 paused): pair C1195 lexicographic bilateral first-variation separation on finitely supported vectors near $\delta_e$ directly with the C131 v4 local relation-matrix kernel test $\ker(KK^*)=0$ to bridge rank-closure equality $\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}$ (C830) to exact $D_G=R_G$ ($Y=X$ in C788) inside $\mathcal S_{\mathrm{fa}}(G)$ without assuming bounded scalar nilpotence ($\iota(R_G)<\infty$), alongside C763 subtree finite-coset range elimination. |

<a id="current-allocation"></a>
<a id="rational-coefficients-and-subgroup-cosets"></a>
<a id="testing-the-smaller-division-closure"></a>
## Breakthrough Target and Mechanism

This main strategy governs intrinsic affiliated-operator, rational kernel-projection, and finite-rank right-commutator analysis inside $U_G=L^0(\mathcal N(G))$ on a fixed finitely generated torsion-free group $G$ (which may be restricted to $\mathcal S_{\mathrm{fa}}(G)$, i.e. $G^{\mathrm{ab}}$ finite, by [C513](../claims/Yin_C_A0513_v1.md#statement) for `A0001` and by [C822](../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent) under $\iota(R_G)<\infty$ for `A0003`), coordinating paused children [Yin_S_A0004](Yin_S_A0004.md#route), [Yin_S_A0044](Yin_S_A0044.md#route), and [Yin_S_A0102](Yin_S_A0102.md#route).
On any finite marking $S$ of $G$, `A0001` ($D_G$ a division ring) is equivalent to excluding rank-one right-commutator outputs $\partial_S T=\sum_{g\in S}[\rho_g,T_g]\in\mathcal R_1(\ell^2(G))$ ($T_g\in\mathcal F(\ell^2(G))$), whereas `A0003` ($D_G=R_G$, equivalently $\operatorname{Jac}(D_G)=0$ at finite denominator in [C775](../claims/Yin_C_A0775_v1.md#decision-reviewed-radical)) is equivalent to separating the ranges of every rank-one $\partial_S T$ and its adjoint by a projection in $D_G$ ([C131 v4](../claims/Yin_C_A0131_v4.md#statement), [C157 v1](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one), [L96](../ledger/Yin_L_A0096_v1.md#standing-setup-and-output-rank-spectrum)).
Four structural advances isolate the remaining core:
- **Single-group determinant sign and coset elimination:** Single-group $D(G)$ with $d(G)<\infty$ forces $D_{\mathbb Q}(G)=R_{\mathbb Q}(G)$ and $D_G=R_G=E_G$ with no soficity or direct-power assumption ([C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope)), while without any determinant hypothesis [C763](../claims/Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) deletes the local commutation test whenever all $T_j$ ranges (or adjoint ranges) have Fourier supports in finitely many right cosets of virtually abelian subgroups.
- **Universal ICC overgroup embedding:** Every countable (or recursively presented) torsion-free group $G$ with $d(G)<\infty$ embeds into a finitely generated (or finitely presented) ICC torsion-free overgroup $P$ satisfying $D_P=R_P$ and $D_P\cap U_G=R_G$, reducing `A0003` on $G$ to descending $P$-rational expressions in $U_G$ to $D_G$ ([C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding)).
- **Maximal-ideal Boolean trichotomy and ordered/elementary-amenable rank closure:** Under $\iota(R_G)<\infty$, evaluating central projections of $R_G$ on $(X,\mu)$ equates $D_G/J$ regular with $Y$ closed, $\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}$ with $\mu(Y)=1$, and $D_G=R_G$ with $Y=X$ ([C788](../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals)), where scalar center-valued dimensions for integral kernels on direct powers force $D_G=R_G$ ([C789](../claims/Yin_C_A0789_v1.md#decision-reviewed-integral-detection), [C799](../claims/Yin_C_A0799_v1.md#decision-reviewed-resonance)).
  Unconditionally without $\iota(R_G)<\infty$, rank-closure equality $\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}$ passes across ordered amenable and elementary amenable extensions, finite-index extensions, and directed unions ([C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation)).

<a id="divergence-from-a-nonconstant-cyclic-trace"></a>
### Testing membership by graph laws

For a selfadjoint function over a countable torsion-free abelian group, [C1117](../claims/Yin_C_A1117_v1.md#decision-reviewed-commutative-graphs) detects algebraicity over the group fraction field from finiteness in every graph law extending the given law of the field.
Even uniqueness of the real root can occur outside that field.
For the [contraction in C1119](../claims/Yin_C_A1119_v1.md#decision-reviewed-free-boundary), one ordinary law is forced over the free group trace, but a second graph law sends the contraction to infinity.
[C1121](../claims/Yin_C_A1121_v1.md#decision-reviewed-places) recovers a place whenever every scalar vertical dimension is an integer.
On the whole division ring generated by the contraction and the free group, [C1122](../claims/Yin_C_A1122_v1.md#decision-reviewed-two-graphs) detects membership in the original group division ring by comparing just the group Fourier coefficients of the two graph projections.
The two graphs have zero intersection at every element outside that ring.
For the general deletion question the outstanding test is separation within the regular closure under the canonical group law, as in [C1115](../claims/Yin_C_A1115_v1.md#decision-reviewed-vertical-excess).

### Testing by marked states and their first variations

For a group with an infinite-order element the full complex division and regular closures have no algebraic states, by [C1194](../claims/Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part).
The bounded parts do admit states.
[C1195](../claims/Yin_C_A1195_v1.md#decision-reviewed-first-variations) detects exact membership by four readings of a graph projection.
For any finite list of old readings, a separating variation is realized by a pair of finite support vectors as close as desired to the identity vector.
[C1196](../claims/Yin_C_A1196_v1.md#decision-reviewed-cofinality) shows that the quantifier over lists cannot be replaced by a sequence with eventual exact agreement on each old reading.
A single analytic ray realizes every regular graph as a strong limit and forces this agreement to propagate.
If the closures differ, exact separation by nets of normal states has least cofinality the continuum.

[C1197](../claims/Yin_C_A1197_v1.md#decision-reviewed-gapped-extension) tests ordinary states on the binary lamplighter.
All the interior rational atoms of the cell contraction are kernels of gapped elements of the bounded division closure, and adjoining the corresponding relative inverses leaves the full space of marked states unchanged.
Each atom still attains only the half-probability threshold.
[C1230](../claims/Yin_C_A1230_v1.md#decision-reviewed-cell-states) gives the same failure for algebraic states of a single finitely generated algebra inside the division closure.
One unbounded operator, sending a start to the constant column on its cell, controls the error in all finite truncations.
Adjoining an interior atom induces an affine homeomorphism on the spaces of algebraic states and also on the spaces of bounded quadratic bilateral valuations.
The argument for algebraic states includes unbounded actions.
It does not classify the valuations over an unbounded action.
The example uses torsion.
On the commutative spectral corner, [C1198](../claims/Yin_C_A1198_v1.md#decision-reviewed-scattered-weights) and [C1199](../claims/Yin_C_A1199_v1.md#decision-reviewed-observations-at-atoms) distinguish the restrictions coming from exact ranks, affiliated laws, logarithmic potentials and marked states.
In particular the first variations retain algebraic information which continuity of a state in the operator norm can lose.

For a countable group the complex star algebra generated by the group and the relative inverses of all integral group-ring matrices always has faithful states by [C1200](../claims/Yin_C_A1200_v1.md#decision-reviewed-common-domains).
The same construction works for any prescribed countable list of complex matrices over the group algebra.
By [C1202, (5)](../claims/Yin_C_A1202_v1.md#reading-a-graph), almost minimizers for the measured cost on the original group algebra recover the graph observations of the full regular closure without a determinant-class assumption.
This recovery uses a limit.
For detecting actual algebra membership, the finite determination in C1195 is still needed.

## Central Obstruction and Key Open Points

Three coupled barriers separate the proved reductions from unconditional `A0001` and `A0003`:
1. **Rank-closure approximation versus exact membership ($\mu(Y)=1$ vs. $Y=X$):** [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) yields rational agreement on projections of arbitrarily small trace deficit ($1-\varepsilon$) without bounding realization size ([C831](../claims/Yin_C_A0831_v1.md#decision-partial-review)), leaving an exceptional null set of nonmaximal ideals in [C788](../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) unless finite-dimensional unitary representations separate FC projection supports and one maximal ideal is finitely generated ([C790](../claims/Yin_C_A0790_v1.md#decision-reviewed-detection)).
2. **Where a bound on nilpotence is still needed.**
   The Boolean maximal-ideal trichotomy of C788–C790 and the central descent of C822 use bounded scalar nilpotence.
   [C1150](../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders) characterizes this bound using finite supports for the orders of \(a-z\) on the rank closure, or finiteness of the first moment for every full scalar affine pencil in two parameters there.
   The converse needs access to infinite sums on orthogonal projections.
   The finite lists of individual scalar tests in [C1153](../claims/Yin_C_A1153_v1.md#decision-reviewed-finite-parameters) on that closure would give the stronger conclusion of semisimplicity with finitely many simple factors.
   For scalar extension, [S66](Yin_S_A0066.md#route) removes that assumption on the larger ring through [C900](../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension).
   [S90](Yin_S_A0090.md#route) and [S92](Yin_S_A0092.md#route) remove denominator hypotheses from [identification of the rank field](../ledger/Yin_L_A0155_v1.md) and give [one fixed enlargement for integral recovery](../ledger/Yin_L_A0156_v1.md#recovering-the-actual-numbers).
   [C901](../claims/Yin_C_A0901_v1.md#decision-reviewed-local-deletion) gives complete deletion for ICC groups with a finite integral rank denominator and for countable torsion-free groups under the integral growth test on powers.
   For all other inputs it remains important to test the short-interval accumulation in [C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) and the missing boundedness step.
3. **Canonical-basis specificity and external rank $\ge 4$:** Noncanonical tracial representations matching the group trace on arbitrary balls ([C140](../claims/Yin_C_A0140_v1.md#statement), [C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control)) and Property-(T) asymptotic rank commutation tests ([C797](../claims/Yin_C_A0797_v1.md#decision-reviewed-rank-gap)) still admit nonrational half-circle or Schur projections, while the cross-corner rank-one witness $\partial_S K=c(1-p)P_e pc$ ([C157 v2](../claims/Yin_C_A0157_v2.md#statement)) has external rank at least $4$ and loses finite coset support when clearing $c$ with $0\in\sigma(c)$.

## Next Discriminating Step and Decision Conditions

[C1368](../claims/Yin_C_A1368_v1.md#statement) gives equality of the closures on all torsion-free subgroups of the specified graphs with virtually cyclic edges.
[C1369](../claims/Yin_C_A1369_v1.md#graphs-with-abelian-directions) adds torsion-free abelian vertices and simultaneous dependent directions.
[C1385](../claims/Yin_C_A1385_v1.md#graphs) also handles elementary amenable vertices with the prescribed intersections, and [the comparison of projections](../claims/Yin_C_A1385_v1.md#two-transfer-statements) uses only amenability of the quotient.
For further finite extensions, the remaining issue for this proof by integrality is the possible growth of the rank denominator over the enlarged coefficient field.

For the abelian intersection test, [C1374](../claims/Yin_C_A1374_v1.md#statement) rules out any nonrational algebraic element if relative property (T) fails on each nontrivial cyclic direction.
The same hypothesis excludes [one-sided holonomic ratios](../claims/Yin_C_A1373_v1.md#statement) on the circle unless they are rational.
[C1387](../claims/Yin_C_A1387_v1.md#paths-when-the-relative-property-fails) identifies failure of relative property (T) on a countable list of subgroups by a common path of regular representations.
This gives the descent of C1374 from moving atoms, but the path can exist even if no atom moves.
[C1390](../claims/Yin_C_A1390_v1.md#statement) excludes the [cyclic Gaussian coefficients](../claims/Yin_C_A1388_v1.md#implications-for-group-rings) and all nonrational meromorphic solutions of linear \(q\)-difference equations for \(|q|\ne1\) and \(q\ne0\) under the cyclic hypothesis.
Test the rank transport on other meromorphic functions whose dilates have no fixed recurrence, or on graphs for which relative property (T) holds.

[C1384](../claims/Yin_C_A1384_v1.md#restriction-and-cyclic-intervals) forces excess of a graph law to persist on every coamenable subgroup, with linear growth along cyclic intervals for some twist exactly when the limiting excess per height is positive.
The [scalar height construction in C1402](../claims/Yin_C_A1402_v1.md#the-analytic-question) under a scalar defect gives strict loss from every finite interval even for a projection expressible by two scalar inversions.
Persistence of this interval loss alone cannot distinguish the regular closure from the division closure.
[Compression to almost invariant projections](../claims/Yin_C_A1384_v1.md#laws-from-compression) detects an obstruction to deletion if normalized ranks jump while moments stay canonical.
A conjugation gap reduces this test to central changes of density.
Test groups without that gap, avoiding the [wreath shifts](../claims/Yin_C_A1384_v1.md#application-to-wreath-products) where the finite powers already exclude the needed law.

1. **Test `Y=X` inside $\mathcal S_{\mathrm{fa}}(G)$ and direct-power integral central detection ([C788](../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals), [C789](../claims/Yin_C_A0789_v1.md#decision-reviewed-integral-detection), [C822](../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent), [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation)).**
   Determine whether the regular trace excludes nonmaximal points of measure zero when the two rank closures agree.
   Under failure of deletion, test the necessary lower bound of one for the lower quadratic coefficient of \(\log_2 d_{\mathbb Q}(G^j)\) from C901.
   [S67](Yin_S_A0067.md#route) compares the exponential growth rates over different coefficient fields and leaves the actual bound open.
2. **Remove bounded scalar nilpotence and test subtree coset elimination ([C763](../claims/Yin_C_A0763_v1.md#decision-reviewed-coset-elimination), [C131 v4](../claims/Yin_C_A0131_v4.md#statement)).**
   Test whether kernel-projection rows on tree or complex actions admit exact finite-subtree coset generating families satisfying `C763` without $D(G)$ or $\iota(R_G)<\infty$, and test central-character fiber-trace variation on the Property-(T) infinite-cyclic central extensions of [Yin_S_A0048](Yin_S_A0048.md#route) against [C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence).
3. **Decision gates.**
   Continue on steps that either eliminate $\iota(R_G)<\infty$, upgrade `C830` rank-closure equality to exact $D_G=R_G$, or couple $\partial_S K=c(1-p)P_e pc$ with canonical comultiplication $\Delta_G(\lambda_g)=\lambda_g\otimes\lambda_g$ ([L97](../ledger/Yin_L_A0097_v1.md#dual-coaction-module-lift-and-commutator-fibers), [Yin_S_A0035](Yin_S_A0035.md#route)); curtail finite-moment or asymptotic-commutation tests already passed by half-circle projections in `C389` and `C797`.
   [L131](../ledger/Yin_L_A0131_v1.md) couples the diagonal action to the same finite tuple for the rank-one problem.
   [L133](../ledger/Yin_L_A0133_v1.md) shows that the added free generators alone cannot decide it.
   The remaining coefficient question concerns the actual finite tensors on the original subgroup.
   [S84](Yin_S_A0084.md#route) gives the [atomless alternative](../ledger/Yin_L_A0147_v1.md#from-a-single-positive-component-to-the-atomless-alternative) and [S85](Yin_S_A0085.md#route) the [two fixed tests](../claims/Yin_C_A1001_v1.md#the-diagonal-of-a-group-power) for each central Fourier coefficient.
   By [C1057](../claims/Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation) ([L162](../ledger/Yin_L_A0162_v1.md)), any rank-one boundary $\sum_{s\in S}[\rho_s,T_s]=F$ approximates in trace norm inside the bounded $*$-regular closure of $\overline{F(G)}G$ while preserving the exact equation, every ordinary integer rank, and zero product of the rank-one output factors (Touchstone `T4` in [L163](../ledger/Yin_L_A0163_v1.md#refined-axioms-milestones-and-touchstones), coordinated with [Yin_S_A0099](Yin_S_A0099.md#route)).
   The vanishing still needs a proof, and a projection in a rank closure does not automatically lie in the actual regular ring.
4. **Separate an actual kernel projection on finite lists (Stage 1 of [L167](../ledger/Yin_L_A0167_v1.md#cross-disciplinary-survey-and-evaluation-of-1d-to-higher-d-localization-and-amplification-mechanisms) Amplification Architecture III).**
   Pair the lexicographic bilateral first-variation separation criterion of [C1195](../claims/Yin_C_A1195_v1.md#decision-reviewed-first-variations) (realized on pairs of finitely supported vectors arbitrarily close to $\delta_e$ for each finite list of old graph readings) directly with the local relation-matrix injectivity condition $\ker(KK^*)=0$ of [C131 v4](../claims/Yin_C_A0131_v4.md#statement): seek either a finite determining list for each regular graph projection proving $D_G=R_G$ without $\iota(R_G)<\infty$ or a separating finite-support vector pair within a torsion-free candidate.
   Curtail tests requiring one sequence of normal states with exact eventual agreement on all the old observations, in view of [C1196](../claims/Yin_C_A1196_v1.md#decision-reviewed-cofinality).

## Evidence Pointers

- Rank-one commutator equivalences and canonical-basis boundaries: [C124 v2](../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product), [C131 v4](../claims/Yin_C_A0131_v4.md#statement), [C140](../claims/Yin_C_A0140_v1.md#statement), [C157 v1](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one), [C157 v2](../claims/Yin_C_A0157_v2.md#statement) ([R278](../audits/reviews/Yin_R_A0278_v1.md#direct-construction-and-exact-constructed-rank-bounds)), [C373 v3](../claims/Yin_C_A0373_v3.md#statement), [C381 v3](../claims/Yin_C_A0381_v3.md#decision-reviewed-free-factor-descent), [C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control), [C412](../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks), [C446](../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces), [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), [L73](../ledger/Yin_L_A0073_v1.md), [L96](../ledger/Yin_L_A0096_v1.md), and [L97](../ledger/Yin_L_A0097_v1.md).
- Single-group $D(G)$ closure equality, coset elimination, and ICC overgroup embedding: [C581](../claims/Yin_C_A0581_v1.md#affiliated-sums), [C582](../claims/Yin_C_A0582_v1.md#finite-support-in-a-rank-closure), [C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) ([R645](../audits/reviews/Yin_R_A0645_v1.md#finding)), [C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope), [C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent), [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent), [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding) ([R697](../audits/reviews/Yin_R_A0697_v1.md#finding)), [C763](../claims/Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) ([R715](../audits/reviews/Yin_R_A0715_v1.md#finding)), [C775](../claims/Yin_C_A0775_v1.md#decision-reviewed-radical), and [C778](../claims/Yin_C_A0778_v1.md#decision-reviewed-central-comparison).
- Boolean maximal ideals, direct-power integral detection, $\mathcal S_{\mathrm{fa}}(G)$ central descent, ordered/elementary-amenable rank-closure equality, and lexicographic bilateral first-variation separation: [C783](../claims/Yin_C_A0783_v1.md#decision-reviewed-scalar-extension), [C788](../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) ([R740](../audits/reviews/Yin_R_A0740_v1.md#finding)), [C789](../claims/Yin_C_A0789_v1.md#decision-reviewed-integral-detection) ([R741](../audits/reviews/Yin_R_A0741_v1.md#finding)), [C790](../claims/Yin_C_A0790_v1.md#decision-reviewed-detection), [C797](../claims/Yin_C_A0797_v1.md#decision-reviewed-rank-gap), [C799](../claims/Yin_C_A0799_v1.md#decision-reviewed-resonance), [C807](../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc), [C808](../claims/Yin_C_A0808_v1.md#statement), [C810](../claims/Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit), [C822](../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent) ([R776](../audits/reviews/Yin_R_A0776_v1.md#finding)), [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) ([R784](../audits/reviews/Yin_R_A0784_v1.md#finding)), [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review) ([R785](../audits/reviews/Yin_R_A0785_v1.md#finding)), [C1195](../claims/Yin_C_A1195_v1.md#decision-reviewed-first-variations)–[C1202](../claims/Yin_C_A1202_v1.md#reading-a-graph), and [L167](../ledger/Yin_L_A0167_v1.md#cross-disciplinary-survey-and-evaluation-of-1d-to-higher-d-localization-and-amplification-mechanisms).

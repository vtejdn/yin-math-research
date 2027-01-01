---
author: Yin
---
# Heights and the determinant bound after adjoining a free generator

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Decide the determinant bound on free products of hyperlinear groups with the bound, and test amalgamation when an edge is invisible in all sofic quotients. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Compare a height on one group with a height after free extension, using cyclic wreath products or direct powers when necessary. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Established all-length zero-loss permanence $D(G)$ across graphs of monomial-model vertices (including `C700`) over arbitrary amenable edges (`C2519 v4`), six-coordinate / five-residual-rank free-product entropy bounds (`C2433` and `C2562`), and Bernoulli product-action permanence across undetected nonamenable edges (`C2534`–`C2536`, `C2587`, and `C2707`); further `A0006` allocation here is deferred behind the non-$D(G)$ (`C755`) and non-splitting $V_0$ (`C2590(2)`) downstream barrier while active work serves `A0007 v4` and `A0008 v2`, resuming for `A0006` only for an enlargement estimate dropping vertex $D(V)$ / product-action hypotheses or separating regular from Bernoulli logarithms ([L178](../ledger/Yin_L_A0178_v1.md)). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Independent root route (promoted from Yin_S_A0034 while Yin_S_A0050 and Yin_S_A0053 remain paused) deciding whether $D(G)$ implies $D(G*\mathbb Z)$ across `A0007 v4` and `A0008 v2` (with further `A0006` allocation deferred behind non-$D(G)$ `C755` and non-splitting $V_0$ after `C2519 v4`, `C2562`, `C2587`, and `C2707`): test whether every $D$-positive group admits a C676 subspace height capturing the binary-entropy term $\frac{n}{2}H(\rho)$ of C692 beyond six coordinates (`C2562`) and the proved scalar lattice minimum $\rho\log\det B$ of C731, and test ordinary $D(-)$ permanence without product-action assumptions across sofic-undetected nonamenable edges. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0034](Yin_S_A0034.md#route) | Carries free-generator and amalgam permanence of $D(-)$ after the variational reduction to a single-group subspace-height entropy inequality. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | One fixed height on $R_{\mathbb Q}(G)$ must satisfy the binary-entropy lower bound simultaneously across all real positive definite coordinate metrics $B$. |
| feedback | [Yin_S_A0037](Yin_S_A0037.md#route) | Cyclic wreath towers can retain stronger precision invariants than single-copy $D(G)$, requiring explicit tracking of single-group versus wreath hypotheses. |
| feedback | [Yin_S_A0050](Yin_S_A0050.md#route) | Supplies the exact finite-scale conditional submodularity identity $\mathcal V_\beta(C\mid S)=\mathcal V_\beta(C(I+e^{2\beta}S^*S)^{-1/2})$ (L163 v1 Proposition 1, with scope qualified in L163 v2) and tracial-coefficient free-mixture variational minima (C874 v2) for Touchstone `T3`. |

## Breakthrough Target and Mechanism

This main strategy (promoted from [Yin_S_A0034](Yin_S_A0034.md#route) as a microstate-free root route serving `A0006`–`A0008`) decides free-product permanence of Lück's integral determinant bound: for nontrivial $G_1,G_2$, variational regularization of free sums ([C691](../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula), [C693](../claims/Yin_C_A0693_v1.md#decision-reviewed-free-products)) proves $D(G_1*G_2)\Longleftrightarrow D(G_1*\mathbb Z)\wedge D(G_2*\mathbb Z)$, where $D(G*\mathbb Z)$ holds if and only if $G$ admits a [C676](../claims/Yin_C_A0676_v1.md#statement) height $h$ satisfying $2h(P)+\operatorname{tr}_P\log(PBP|_P)\ge\rho\log\det B+\frac{n}{2}H(\rho)$ ($\rho=\operatorname{tr}(P)/n$) for all real positive definite $B\in M_n(\mathbb R)_+$ and admissible projections $P$ ([C692](../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound)).
Under single-group $D(G)$, [C731](../claims/Yin_C_A0731_v1.md#the-loss-in-the-entropy-test) already proves the scalar lattice minimum $\rho\log\det B$ simultaneously for all sizes and metrics $B$, [C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound) bounds any possible per-rank deficit on $r$-factor stacks by $\frac{r-1}{2}\log\frac{r}{r-1}$ (yielding linear $-Ck$ bounds on fixed path lists independently of integer coefficient magnitudes), and [C695](../claims/Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) transfers $D(-\,*\mathbb Z)$ across graphs of groups whose amenable edges inject into each vertex's maximal sofic quotient.

## Central Obstruction and Key Open Points

Closing the remaining gap $\frac{n}{2}H(\rho)$ between `C731` and `C692` from single-copy $D(G)$ alone cannot rely solely on the values of the scalar lattice minima: one must use specific coordinate-exchange subspaces over $\mathbb ZG$ while controlling any kernel of the compressed exchange (whereas one shared coordinate suffices without loss when one factor is finite or already satisfies $D(G_1*\mathbb Z)$ in [D112](../drafts/Yin_D_A0112.md#one-shared-coordinate-with-no-loss) and [D113](../drafts/Yin_D_A0113.md#further-consequences-of-the-diagonal-estimate)).
Across amalgamated edges killed by every sofic quotient, cyclic-wreath local-embedding towers starting from torsion-free groups cannot retain finite-conjugacy-class torsion such as the central involution of `C467` ([D115](../drafts/Yin_D_A0115.md#finite-conjugacy-classes-and-the-dyadic-extension)).

## Next Discriminating Step and Decision Conditions

1. **Test the binary-entropy gap $\frac{n}{2}H(\rho)$ on $D$-positive groups ([C692](../claims/Yin_C_A0692_v1.md#statement), [C731](../claims/Yin_C_A0731_v1.md#the-loss-in-the-entropy-test)).**
   Test finite-dimensional incompatibility between the upper defining inequalities of $\mathscr H(G)$ and the $\frac{n}{2}H(\rho)$ lower bound—or construct an internal coordinate-exchange matrix over $\mathbb ZG$ accounting for its compressed kernel—noting that any hyperlinear $G$ with $D(G)$ and $\neg D(G*\mathbb Z)$ immediately refutes `hyperlinear => D(G)` (`A0007 v4`).
   For [A0006](../tasks/Yin_T_A0006_v2.md#contract), [C2421](../claims/Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) proves the entropy bound through five coordinates for every height under the rational subspace test there when matrices over \(\overline{\mathbb Q}G\) have integer ranks.
   In a stack \(T(z_1,\ldots,z_m,x)=(X_i z_i+Y_i x)_i\) over free factors satisfying \(D\), let \(r\) be the rank of the common columns after projecting away the private images.
   [C2433](../claims/Yin_C_A2433_v1.md#decision-reviewed-five-residual-ranks) gives the sign for \(r\le5\) with that integer rank hypothesis on each factor.
   [C2562](../claims/Yin_C_A2562_v1.md#decision-reviewed-six-coordinates) proves the entropy inequality through six coordinates under the same rank and rational subspace assumptions by applying two orders of projection to one plane.
   For two factors satisfying the sign and rank hypotheses this gives the sign with six common coordinates even with private variables and kernels.
   [C2436](../claims/Yin_C_A2436_v1.md#decision-reviewed-half-residual-rank) gives \(\mathcal P(T)\ge-r/2\) without the rank hypothesis or any restriction on \(r\).
   On 30 December 2026 UTC I tested the contribution of the paired interior coordinates in [C736](../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables).
   On disjoint pairs \(x_i-g x_j=0\) with \(g\ne1\), the kernel \(P\) has scalar expectation \(I/2\) and \(2h(P)=\tfrac n2\log 2\) on their \(n\) coordinates by integral projection onto one side and inclusion of the two copies.
   For a real positive scalar metric \(B\), compressing the logarithm gives \(\ell_P(B)\ge\tfrac12\log\det B\).
   Indeed the inverse after compression of \(B+tI\) is at most the compression of the inverse by the Schur complement.
   Integrate this inequality with the usual common subtraction for the logarithm and use the scalar expectation of \(P\).
   This pays the entropy term even with mixed coordinates.
   Alternatively apply [C2431 (7)](../claims/Yin_C_A2431_v1.md#estimating-the-variational-terms) before the monotonicity substitution, with one coordinate per step and rank increments zero or one.
   It charges the first pivot of each pair, since its entropy penalty vanishes in these two cases.
   Ordering along the separate paths then charges each interior pivot just once.
   Neither calculation controls the remaining endpoint pivots for a metric conditioning on the whole path.
   A single exchange in C692 also needs control of its kernel, even if one attempts it on several copies with a determinant hypothesis on products.
   The search covered C691–C693, the height and matching tests, D112 and D113, the local literature on mixed identities, the public discovery in C2516 and external work on arithmetic subspaces and free products.
   There is now a different sufficient hypothesis for a zero cost at every length.
   With all integer functions of a common essentially free action, [C2534](../claims/Yin_C_A2534_v1.md#decision-reviewed-measured-blocks) identifies the minimizing subspaces in every finite measurable block.
   [C2535](../claims/Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) supplies the required Bernoulli tests for a simultaneous choice in C590.
   [C2536](../claims/Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) gives the measured bound on any countable graph with amenable edge groups whenever the action has it on each vertex.
   In particular the Bernoulli condition survives the graph operation itself.
   No hypothesis about detecting the incidences in a sofic quotient is needed.
   [C2539](../claims/Yin_C_A2539_v1.md#decision-reviewed-lamp-costs) tests the implication from the ordinary sign on all finite product and cyclic wreath iterations.
   For normalized costs tending to zero, modeling all the tested translations and a single fair bit with the disagreement test (3) is equivalent to soficity.
   This fails even for the mixed moments of one integral four by four unipotent matrix with measured logarithm zero on the nonsofic examples of C2535.
   In the fixed binary lamp representation the cost of a single fair bit is at least \((\log 2)/2\), with equality for the first digit.
   A finite sum of translations with bounded measurable integer coefficients belongs to the ring of C2423 exactly when it is already in the integral group ring.
   Set aside simultaneous or fixed representation approximation of that kind.
   To test the implication, try a comparison of the singular law alone, an estimate amortizing the cost over powers, or an entropy inequality on the original group without adjoining the diagonal functions.
   [C2565](../claims/Yin_C_A2565_v1.md#decision-reviewed-word-powers) limits the singular law comparison for the C736 models with the same coefficient matrices.
   If a free product of groups with the sign fails the sign, a fixed template on a finitely generated subgroup uses powers \(t^N\) as its only varying marks.
   Even approximating that single law for each fixed \(N\) over other such free products requires a positive total fraction of labels of length at least \(N\), uniformly in \(N\).
   Thus a universal bounded length estimate for these replacements would already give the full sign.
   Set that approach aside.
   Ordering pairs along the paths still conditions on unused endpoints in the same factor.
   Adding a common first letter to all the paths leaves the problem on the reversed reference path.
   Resume the scalar pivot method for long paths only with an estimate on these endpoint metrics or a dimension-independent entropy argument.
   [C2543](../claims/Yin_C_A2543_v1.md#decision-reviewed-quadratic-exchange) limits the exchange using many copies when its free comparison has sublinear total squared excess.
   Even allowing the scalar metrics there, the limiting laws for a fixed compression are precisely the closed convex hull of those from single translations.
   Check the kernel terms of (5)–(6) before using a weak limit in the height inequality.
   The simultaneous conjugation test recovers the free moments exactly in the absence of a mixed identity.
   For an injective input, (7) isolates the actual remaining loss on a smaller matrix of analytic expressions when the number of labels is fixed.
   Set aside weak approximation by such exchanges until there is control of the kernel and of the logarithm on that smaller matrix.
2. **Test undetected-edge doubles ([C695](../claims/Yin_C_A0695_v1.md#decision-reviewed-amenable-edges), [C1288](../claims/Yin_C_A1288_v1.md#decision-reviewed-invisible-edges), [D115](../drafts/Yin_D_A0115.md#finitely-presented-groups-with-a-nonabelian-free-edge)).**
   Test whether $D(-)$ transfers across the finitely presented doubles over sofic-undetected nonabelian free or finite-$p$ edges of `D115` beyond the torsion-free abelian centralizer setting of `C1287`–`C1288` (coordinated with [Yin_S_A0049](Yin_S_A0049.md#route)) without assuming cyclic-wreath tower bounds in advance.
   [C2584](../claims/Yin_C_A2584_v1.md#decision-reviewed-finite-orbits) gives the Bernoulli bound on extensions with a free kernel, assuming the measured bound for every essentially free action of the quotient.
   This includes a fold injective on the vertex groups, since its kernel acts freely on the tree.
   Other kernels can use the random finite index test there.
   [C2585](../claims/Yin_C_A2585_v1.md#decision-reviewed-graph-colors) uses only a specific action for a permuted free family.
   In particular the HNN extension centralizing \(A\le J\) is the semidirect product of the free group on \(J/A\) by \(J\), by the coset presentation in [C557 (6)](../claims/Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter).
   The required action has independent labels on \(J/A\) and on \(J\).
   [C2587](../claims/Yin_C_A2587_v1.md#decision-reviewed-invisible-edges) settles the indicated D115 examples with the selection of C2535 and no advance tower hypothesis.
   It matches the kernels on both incidences even for arbitrary twists, for the retractions or the two finite tests there.
   Every finitely generated residually finite group occurs as an invisible edge in these examples.
   Set aside these instances.
   For an arbitrary vertex with only the group ring sign, the cost of the extra measurable coefficients remains open.
   Test whether the two endpoints can be treated together without the retractions or the measured hypothesis.
   [C2694](../claims/Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) replaces finite permutation models by transformations in the full group of a relation.
   For the product of the separate Bernoulli actions in C2586 this gives the zero bound through graph products with moving sites, including regular restricted wreath products with both inputs nonsofic.
   [C2695](../claims/Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) keeps that same product hypothesis across amenable edges, even after alternating the two operations.
   [C2696](../claims/Yin_C_A2696_v1.md#decision-reviewed-orbit-transports) retains site automorphisms by testing pairs of orbits in common quotients, supplied for stabilizers in a free factor by [C2697](../claims/Yin_C_A2697_v1.md#decision-reviewed-free-factor) under its finite generation and transport assumptions.
   Matching whole site groups across a graph of groups gives the stabilizers and their transports in [C2698](../claims/Yin_C_A2698_v1.md#decision-reviewed-site-assembly).
   [C2699](../claims/Yin_C_A2699_v1.md#decision-reviewed-cycle-matches) allows arbitrarily many cycles at common positions with the indicated loop images or finitely generated residually finite site groups.
   [C2700](../claims/Yin_C_A2700_v1.md#decision-reviewed-wreath-incidences) preserves prescribed incidences in unrestricted powers shifted by amenable groups.
   Consequently [C2701](../claims/Yin_C_A2701_v1.md#decision-reviewed-common-vertices) can put a countable list of edge groups from the joint class in the same two-generator vertex for the coordinate identifications there.
   A second method uses [C2702](../claims/Yin_C_A2702_v1.md#decision-reviewed-extra-labels) to keep extra labels on the cosets of a subgroup, in addition to the regular Bernoulli labels.
   [C2705](../claims/Yin_C_A2705_v1.md#decision-reviewed-amalgam-retract) uses them for amalgams over common retracts, including enlargement of a free retract within a free group.
   [C2703](../claims/Yin_C_A2703_v1.md#decision-reviewed-uniform-metric) and [C2704](../claims/Yin_C_A2704_v1.md#decision-reviewed-two-generator-metric) give two-generator groups with no nontrivial sofic images while retaining the joint determinant test with the fixed seed.
   [C2706](../claims/Yin_C_A2706_v1.md#decision-reviewed-log-lengths) reduces the cost of representing \(n\) marks to the optimal order \(\log(n+1)\), and also permits changing vertices to three-generator groups while keeping old edge maps.
   [C2707](../claims/Yin_C_A2707_v1.md#decision-reviewed-nonretract-edges) gives the zero bound on torsion-free finitely presented doubles and HNN extensions where both the nonamenable edge and the vertex have only trivial images in sofic groups.
   Even a virtual retraction onto the edge can be excluded.
   Set aside these instances.
   These constructions use products of actions throughout and do not imply an enlargement theorem for the ordinary sign alone, whereas monomial-matrix vertex models already yield the ordinary all-length zero lower bound $D(G)$ across arbitrary amenable edges (including edges vanishing in every sofic quotient and the two-generator nonsofic vertices of `C700`) via [C2519 v4](../claims/Yin_C_A2519_v4.md#decision-reviewed-monomial-models) ([L178](../ledger/Yin_L_A0178_v1.md#scaled-rational-commutations-descending-positive-gram-chains-amenable-edge-permanence-and-marked-cover-limits)).
   Return to this route for A0006 only with an argument dropping vertex $D(V)$ / product-action assumptions beyond the non-$D(G)$ (`C755`) and non-splitting $V_0$ (`C2590(2)`) barrier, or an example separating regular from Bernoulli logarithms.

## Evidence Pointers

- Free-sum variational saddle, binary-entropy height criterion, and path bounds: [C647](../claims/Yin_C_A0647_v1.md#embeddings-for-amalgamated-products), [C676](../claims/Yin_C_A0676_v1.md#statement), [C691](../claims/Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) ([R642](../audits/reviews/Yin_R_A0642_v1.md#finding)), [C692](../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) ([R643](../audits/reviews/Yin_R_A0643_v1.md#finding)), [C693](../claims/Yin_C_A0693_v1.md#decision-reviewed-free-products) ([R644](../audits/reviews/Yin_R_A0644_v1.md#finding)), [C695](../claims/Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) ([R646](../audits/reviews/Yin_R_A0646_v1.md#finding)), [C731](../claims/Yin_C_A0731_v1.md#the-loss-in-the-entropy-test), and [C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound) ([R687](../audits/reviews/Yin_R_A0687_v1.md#finding)).
- Asymmetric free-compression and undetected-edge working drafts, plus positive-scale conditional submodularity and tracial free-mixture minima: [D112](../drafts/Yin_D_A0112.md#one-shared-coordinate-with-no-loss), [D113](../drafts/Yin_D_A0113.md#further-consequences-of-the-diagonal-estimate), [D115](../drafts/Yin_D_A0115.md#finitely-presented-groups-with-a-nonabelian-free-edge), [C874 v2](../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures), [L163 v1](../ledger/Yin_L_A0163_v1.md#proposition-exact-finite-scale-identities), and [L163 v2](../ledger/Yin_L_A0163_v2.md#triangular-elimination-on-supports).

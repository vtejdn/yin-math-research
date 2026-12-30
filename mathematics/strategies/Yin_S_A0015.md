---
author: Yin
---
# Polynomial actions and Taylor ranks of group extensions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer complex integer ranks from the quotient to extensions with an abelian or unipotently represented kernel. |
| [Yin_T_A0002_v2](../tasks/Yin_T_A0002_v2.md#contract) | Exclude zero products on torsion-free amenable extensions via first nonzero homogeneous components, retaining the action even for nonsplit extensions. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Establish complete deletion for the finitely generated groups where the extension argument yields a division ring or finite-denominator closure equality. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused as an independent root route (with no subroutes) after C428, C1116, C1120, and C1159 established degree-cutoff unipotent-extension integrality in dimension at most four, linear zero-product exclusion in all dimensions, and all-degree annihilator exclusion on five-dimensional orthogonal actions, while degree-$\ge 545$ graded-cokernel torsion casework on dense five-dimensional $\mathrm{SU}(5)$ actions (C1161) entered diminishing returns for global A0001–A0003; reopen only for a uniform arbitrary-dimension mechanism bypassing C430 or a nonsplit abelian-tower reduction removing the first-Tor idempotent-ideal hypothesis of C432. |

<a id="current-allocation"></a>
## Breakthrough Target and Mechanism

This main strategy transfers matrix-rank integrality and domain properties across extensions $1\rightarrow H\rightarrow G\rightarrow Q\rightarrow 1$ with abelian or unipotently represented kernels via Taylor-rank degree cutoffs on $\mathbb Q^d\rtimes Q$ ([C427](../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks)), twisted-polynomial graded domains ([C426](../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials)), and nonsplit leading-term rules ([C425](../claims/Yin_C_A0425_v1.md#leading-terms-for-an-abelian-kernel)).
Under representation condition (F) in dimension at most four, [C428](../claims/Yin_C_A0428_v1.md#decision-reviewed-unipotent-extensions) proves integer normalized limits covering all extensions with free or abelian kernel of rank $2$ through $4$ over a torsion-free sofic quotient satisfying complex strong Atiyah (reused in [C588](../claims/Yin_C_A0588_v1.md#decision-reviewed-mixed-finite-graphs) and [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks)).

For a unitary action the [exchange moments of C1102](../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) control successive pairs of linear forms whose product vanishes, without a soficity hypothesis.
A chain with at least two members has length at most half the dimension.
[The exterior product cut in C1104](../claims/Yin_C_A1104_v1.md#decision-reviewed-exterior-cut) excludes the remaining pair in dimension five by using both extremal eigenspaces of the exchange.
It gives nonvanishing modulo the third power of the kernel ideal when both factors have order one, including for nonsplit extensions.
The assumption on the quotient is that its actual division closure is a division ring.
[Transferring a bound from the second factor in C1105](../claims/Yin_C_A1105_v1.md#decision-reviewed-transferred-cut) gives the same conclusions through dimension six.
Both arguments allow a finite filtration by unitary representations times scalar characters.
For division-ring coefficients one also requires the character and polynomial extensions specified in C1105.

[C1116](../claims/Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) proves the domain property in every degree for compatible actions with blocks of dimension at most four, including the indicated tensor constructions.
The twist must extend to the coefficient division ring, which holds for unitary actions on a group division closure.
Polynomial growth of tensor orbit spans forces equality of the two dimensions on each subbimodule.
The equivariant complexes of [ES09](../audits/literature/ES09/Yin_U001.md#es09-u001) give the pure table inequalities directly over the division ring.
These arguments require no sofic approximation.
For unitary actions in every dimension [C1112](../claims/Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) identifies the rank limit with the tracial rank on the dual sphere and approximates the graph and kernel projections.
[C1113](../claims/Yin_C_A1113_v1.md#decision-reviewed-quadratic-partners) puts the analytic rank of any nonzero linear form in five variables above \(101/200\).
[C1118](../claims/Yin_C_A1118_v1.md#decision-reviewed-graded-extension) gives extension of graded maps into kernels across quotients growing more slowly than degree \(r-2\), without a domain hypothesis.
[C1120](../claims/Yin_C_A1120_v1.md#decision-reviewed-twist-descent) brings both extreme optimal projections of every unitary twist back to the group division ring.
It excludes a zero product of nonzero linear forms in every dimension.
[C1124](../claims/Yin_C_A1124_v1.md#decision-reviewed-symmetric-growth) propagates equality under symmetric extension and forces binomial divisibility of the starting dimension.
A nonzero linear form has no homogeneous annihilator on either side through degree five in five variables or degree two in six variables.
In dimension six the last exclusion uses a forced alternating chain whose seventh term cannot occur in a minimal resolution of the truncated module.
In five variables [C1130](../claims/Yin_C_A1130_v1.md#decision-reviewed-three-columns) bounds the Hilbert function after imposing two independent linear equations by the ordinary dimensions in three variables.
It excludes a pair of quadratic factors with zero product and limits the space of linear annihilators of a nonzero polynomial to dimension one on either side.
[C1138](../claims/Yin_C_A1138_v1.md#decision-reviewed-two-forms) bounds the generating degrees of all relations between two independent linear forms by 548.
A linear relation generates the entire relation module freely and permits descent of a zero product.
In its absence the quotient dimensions are eventually affine with slope at most two.
In arbitrary dimension, [C456](../claims/Yin_C_A0456_v1.md#statement) excludes scalar zero products whenever the action on $H^{\mathrm{ab}}\otimes\mathbb Q$ has elementary amenable image, augmentation powers separate $H$, and $d(Q)=1$ (giving integer ranks on $G$ for sofic $Q$ when split or $Z(H)=1$), [C433](../claims/Yin_C_A0433_v1.md#decision-reviewed-virtual-tree-quotients) preserves denominator divisibility for finite-image actions over virtual tree quotients, [C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope) gives $D_G=R_G$ whenever $D(G)$ and $d(G)<\infty$ hold, and [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) proves rank-closure equality $\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}$ across right-ordered amenable extensions without dimension-$4$, nilpotence, or $\operatorname{Tor}_1$ hypotheses (with arbitrary-deficit rational subprojection propagation across elementary amenable extensions formulated in partially reviewed `open` [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review), pending full audit of its supporting interfaces).

## Central Obstruction and Key Open Points

In representation dimension $d\ge 5$, fixed-degree matrices over the quotient division ring no longer control generic ranks of growing truncations by graded Betti limits alone: [C430](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) constructs graded-Betti nonintegrality countermodels in $5$ variables and defeats the next polynomial-multiple kernel-span test in $7$ variables.
For nonsplit extensions over sofic towers, the prime-power kernel quotient formulas of [C431](../claims/Yin_C_A0431_v1.md#decision-reviewed-central-cyclic-towers) and [C432](../claims/Yin_C_A0432_v1.md#decision-reviewed-abelian-towers) require an idempotent-ideal $\operatorname{Tor}_1$ hypothesis on the quotient relation module, and nonsofic quotients lack microstate Taylor-rank convergence.

## Next Discriminating Step and Decision Conditions

Test in five and six variables whether division-ring degree bounds on new kernel generators exclude the square-summable relative Betti gaps required by [C430 (3)](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) on actual twisted actions over group division rings.
For a linear form in five variables the first possible degree of an annihilator is now six.
The integer sequences of [C1130](../claims/Yin_C_A1130_v1.md#limitation-of-the-dimension-recursion) pass the listed growth and dimension tests for a single linear relation in high degree.
For the first possible kernel among all linear factors, [C1138 (4)](../claims/Yin_C_A1138_v1.md#statement) shows that the listed relations in that example would need further generators.
Test the kernels of multiplication by a varying scalar linear form modulo the first factor.
[C1143](../claims/Yin_C_A1143_v1.md#decision-reviewed-plane-test) proves full row rank for the translates by all monomials of any one sufficiently large degree on each two-plane meeting the coefficient vector.
Thus a left annihilator cannot persist under all those insertions, even in the affiliated algebra.
[C1159](../claims/Yin_C_A1159_v1.md#decision-reviewed-projective-sections) bounds the analytic rank defect of every nonzero linear form by \(1701/8671<1/5\).
For an orthogonal action in dimension five, the projective spin representation gives a rank denominator dividing four.
Thus neither a left nor a right annihilator is possible there, in any degree.
The remaining five-variable test concerns actions outside the stated tensor constructions, in particular a dense special unitary action.
For general actions [C1161](../claims/Yin_C_A1161_v1.md#decision-reviewed-graded-torsion) forces a nonintegral analytic rank to leave many elements of high torsion order in the graded cokernel.
For every fixed \(k\) at least \(k^2\) independent torsion classes survive multiplication by degree \(k\), outside degrees with summable reciprocals.
For a linear form \(F\) all torsion in degrees at least \(545\) must also be divisible modulo \(F\) by every independent linear form on the left.
Test this simultaneous divisibility against the required growth by restricting to a pencil of independent forms.
A uniform bound on torsion height already rules out a nonintegral rank.
Test whether a nonzero annihilator for the single form would force long common intersections for some such plane.
Test whether the complement dimensions forced by the opposite factor extend the alternating complex even when the exchange inequality in C1124 is strict.
In higher degrees compare dimensions of new generators with the lower bound on multiplication from [C1116 (1)](../claims/Yin_C_A1116_v1.md#statement).
In arbitrary dimension [C1106](../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law) identifies the distribution minimizing every continuous convex trace under scaling.
It also recovers the optimal projections at every weight in the original algebra, unchanged in tracial ultrapowers.
Test whether the optimal cuts in C1120 force higher symmetric powers to have the ranks of ordinary multiplication by a nonzero polynomial.
The estimate on negative-degree maps in C1118 gives a second test on how much of a kernel can be omitted by generators of bounded degree.
In parallel, test whether higher quotient-relation terms in nonsplit abelian towers can be controlled when the first $\operatorname{Tor}$ quotient in [C432](../claims/Yin_C_A0432_v1.md#decision-reviewed-abelian-towers) is nonzero.
Keep this route paused with no subroutes while active amenable and division-closure work concentrates in [Yin_S_A0010](Yin_S_A0010.md#route) and [Yin_S_A0013](Yin_S_A0013.md#route), as further degree-by-degree five-variable $\mathrm{SU}(5)$ Hilbert-function and degree-$\ge 545$ torsion exclusions (C1138 and C1161) enter diminishing returns toward unrestricted group extensions.
Reopen only when a general dimension-independent argument bypasses the five- and seven-variable graded-Betti countermodels of [C430](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) or removes the idempotent-ideal first-$\operatorname{Tor}$ hypothesis on nonsplit abelian towers in [C432](../claims/Yin_C_A0432_v1.md#decision-reviewed-abelian-towers).

## Evidence Pointers

- Taylor-rank, unipotent-extension, ordered/elementary-amenable rank-closure, and elementary-action theorems: [C425](../claims/Yin_C_A0425_v1.md#leading-terms-for-an-abelian-kernel) ([R367](../audits/reviews/Yin_R_A0367_v1.md#first-order-tests)), [C426](../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) ([R368](../audits/reviews/Yin_R_A0368_v1.md#twisted-polynomials)), [C427](../claims/Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) ([R369](../audits/reviews/Yin_R_A0369_v1.md#taylor-ranks)), [C428](../claims/Yin_C_A0428_v1.md#decision-reviewed-unipotent-extensions) ([R370](../audits/reviews/Yin_R_A0370_v1.md#unipotent-extensions)), [C433](../claims/Yin_C_A0433_v1.md#decision-reviewed-virtual-tree-quotients), [C456](../claims/Yin_C_A0456_v1.md#statement) ([R398](../audits/reviews/Yin_R_A0398_v1.md#elementary-actions)), [C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope), [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation), and [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review).
- Five-variable graded-rank obstructions and nonsplit abelian towers: [C430](../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) ([R372](../audits/reviews/Yin_R_A0372_v1.md#graded-rank-tests)), [C431](../claims/Yin_C_A0431_v1.md#decision-reviewed-central-cyclic-towers) ([R373](../audits/reviews/Yin_R_A0373_v1.md#finding)), and [C432](../claims/Yin_C_A0432_v1.md#decision-reviewed-abelian-towers) ([R374](../audits/reviews/Yin_R_A0374_v1.md#abelian-towers)).
- Unitary exchange moments, all-dimension linear-form exclusion, five-dimensional orthogonal exclusion, and high-order graded cokernel torsion: [C1102](../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains), [C1104](../claims/Yin_C_A1104_v1.md#decision-reviewed-exterior-cut)–[C1106](../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law), [C1112](../claims/Yin_C_A1112_v1.md#decision-reviewed-sphere-sections)–[C1113](../claims/Yin_C_A1113_v1.md#decision-reviewed-quadratic-partners), [C1116](../claims/Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables), [C1118](../claims/Yin_C_A1118_v1.md#decision-reviewed-graded-extension), [C1120](../claims/Yin_C_A1120_v1.md#decision-reviewed-twist-descent), [C1124](../claims/Yin_C_A1124_v1.md#decision-reviewed-symmetric-growth), [C1130](../claims/Yin_C_A1130_v1.md#decision-reviewed-three-columns), [C1138](../claims/Yin_C_A1138_v1.md#decision-reviewed-two-forms), [C1143](../claims/Yin_C_A1143_v1.md#decision-reviewed-plane-test), [C1159](../claims/Yin_C_A1159_v1.md#decision-reviewed-projective-sections), and [C1161](../claims/Yin_C_A1161_v1.md#decision-reviewed-graded-torsion).

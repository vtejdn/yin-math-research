---
author: Yin
---

# Signed logarithmic-potential entropy, Gaussian-covariance duality, and amortized linear-pencil bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide individual determinant-class finiteness $\mathcal P_G(B)>-\infty$, fixed-size complexity bounds, and the generator linear-pencil specific potential-entropy rate $h_{\mathrm{pot}}(G;S)>-\infty$ across discrete and torsion-free groups via Gaussian-covariance duality, planar and torus subharmonic Riesz bounds, and amortized submodular heights. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Supply or refute microstate-free and sign-free $-C_{G,S} k$ linear-pencil logarithmic lower bounds and graph-of-groups permanence feeding complex rank continuity (C726) and algebraic-to-complex coefficient transfer (S24) on torsion-free groups. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test $h_{\mathrm{pot}}(G;S)>-\infty$ and local subharmonic Riesz-mass bounds on the universal finitely presented torsion-free group $U$ and on the representation-trivial torsion-free group $V_*$ (C561). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Use C787 to distinguish the failed rate with free integer operations from the linear bound in the sum of absolute coefficients. Determine whether a different Schur complement can bypass C791 and seek a single integral Gram matrix with divergent logarithmic integral. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#route) | Supplies the target linear-pencil bound $\mathcal P_G\ge -Ck$ needed by C726 for tracial-limit complex rank convergence and $\mathrm{DC}_{\overline{\mathbb Q}}(G)$ without requiring $D(G)$. |
| feedback | [Yin_S_A0035](Yin_S_A0035.md#route) | Complements positive-time free-Itô liberation smoothing on $[t_0,\infty)$ with static variational, subharmonic, and arithmetic bounds at $t=0$ where Fack--Kosaki singular-number perturbation blocks pure norm continuity. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | Generalizes the C676 nonnegative submodular height characterization of $D(G)$ to amortized heights carrying a per-coordinate deficit rate on groups where $D(G)$ fails or is unknown. |
| feedback | [Yin_S_A0042](Yin_S_A0042.md#route) | Tests whether one can extend the C691 free-sum variational saddle point and C736 scalar-coefficient-independent graph-of-groups bound beyond $D$-positive vertex groups. |

## Current question and mechanism

For a finite symmetric generating set \(S\) consider the least \(\kappa\in[0,\infty]\) such that
\[
  \mathcal P_G\left(A_0+\sum_{g\in S}A_g g\right)\ge-\kappa k
            \qquad(A_0,A_g\in M_k(\mathbb Z),\ k\ge1).
\]
Here \(\mathcal P\) integrates the logarithm over the positive singular values with the summed trace.
The specific rate \(h_{\mathrm{pot}}(G;S)\) is \(-\kappa\).
The value zero is the determinant sign condition.
Finiteness of \(\kappa\) implies individual determinant class and supplies the fixed-tuple bound used for complex rank convergence in [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits).
The complexity bounds in [A0006](../tasks/Yin_T_A0006_v2.md#contract) allow dependence on the coefficient norm and need not give this estimate.

### Counting the translations used in a computation

In [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height) and [R721](../audits/reviews/Yin_R_A0721_v1.md#finding), \(c_S(T)\) counts the least total width of square pencils applied in a linear computation of \(T\).
Integral scalar operations and copying are free.
The same \(\kappa\) works in \(\mathcal P_G(T)\ge-\kappa c_S(T)\) for all rectangular integral group matrices.
There is an equivalent submodular height inequality on subspaces defined over the actual rational-coefficient regular closure.
It charges the computation on the full space, even if its input is restricted to a small subspace.
The proof repeats the computation on a chain to control the endpoint subspaces.
An arbitrary shear need not preserve the omitted-zero logarithm of a singular matrix.

### Passing to bounded inverses

By [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) and [R725](../audits/reviews/Yin_R_A0725_v1.md#finding), a bound on boundedly invertible pencils after adjoining two free generators gives the same bound on all original pencils.
The construction detects a small spectral subspace by free rows at one end of the chain.
There is no common bound on the inverse norms.
For all groups and separately for torsion-free groups, a uniform bound \(-C\|T\|_{\ell^1}\) is equivalent up to constants to a bound \(-C'k\) on boundedly invertible matrices with absolute coefficient sum at most three in each row and column.

### A pair of elements in a fixed group

By [C774](../claims/Yin_C_A0774_v1.md#decision-reviewed-uniform-tests) and [R726](../audits/reviews/Yin_R_A0726_v1.md#finding), finiteness of the rate for each marking in the class is equivalent to a uniform linear lower bound on the tests
\[
   A+xP+yQ,\qquad \det(A+XP+YQ)=\pm X^iY^j .
\]
Here \(A\) is integral scalar, \(P,Q\) are disjoint diagonal projections, \(X,Y\) commute and the group matrix has a bounded inverse.
The pair \(x,y\) ranges over one fixed finitely presented group of [C561](../claims/Yin_C_A0561_v1.md#the-two-universal-groups) for the chosen class.
In the torsion-free case one may instead take \(x=b,\ y=s^{-l}bs^l\) in [C413](../claims/Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances), with a common constant for all positive odd \(l\).
A bound using the lengths of the two elements in the ambient generators may still grow with \(l\).
For a disproof it suffices to make the negative logarithm grow faster than the number of translations weighted by the logarithms of their inverse frequencies, as in C774 (2).
The separate linear coefficient bound needs only three-term rows and columns over the fixed group with unimodular augmentation, allowing arbitrary labels.

### The cost of individual translations

In the fixed finitely presented torsion-free group of [C782](../claims/Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss), reviewed in [R734](../audits/reviews/Yin_R_A0734_v1.md#finding), boundedly invertible integral matrices of size \(k\) have \(-\mathcal P\asymp k\log k\) and a computation with \(O(k)\) translations.
The largest frequency of any one translated label is \(O(k^{1/3})\).
Every weight \(o(\log t)\) on the inverse frequency ratio \(t\) fails in C774 (2).
The logarithmic cost is optimal up to constants for this example if all translations are applied directly to integral scalar combinations of the original inputs.
A computation composing translations could cost less.
Neither coefficient norm nor matrix size is fixed in this example.

### A fixed pair with no finite rate

The logarithmic weighting itself fails by [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) and [R739](../audits/reviews/Yin_R_A0739_v1.md#finding).
The [signed recovery in C785](../claims/Yin_C_A0785_v1.md#decision-reviewed-signed-recovery), checked in [R737](../audits/reviews/Yin_R_A0737_v1.md#finding), gives joint storage of the vectors while preserving the link girths.
The [prime grids in C786](../claims/Yin_C_A0786_v1.md#decision-reviewed-many-primes), checked in [R738](../audits/reviews/Yin_R_A0738_v1.md#finding), give integral corrections from a common set of vectors.
Each set of translated inputs can now serve many primes.
The central extension realizes the additional relations and the logarithm charges the product of the primes.
After changing to fixed generators there are boundedly invertible pencils of the form C774 (1) with
\[
                   \mathcal P(M)\le -K^{1+10^{-11}}
\]
for unbounded sizes \(K\).
This holds even at one fixed odd distance in the group \(U\), so the rate is infinite on every finite generating set of \(U\).
The other pair generates a finitely presented torsion-free group with no nontrivial finite-dimensional linear representations.
The construction allows arbitrary integer linear combinations of the stored vectors.

### Cost of the integer coefficients

The original matrix before linearization has no computation with \(o(n'\log Q)\) bounded additions, even with all individual signed translations available for free.
By [C791](../claims/Yin_C_A0791_v1.md#decision-reviewed-cost) and [R743](../audits/reviews/Yin_R_A0743_v1.md#finding), the block \(T_aL\) alone requires that cost for every choice of integer representatives at the grid points.
Two primes give disjoint permutation supports on the same grid.
Comparing the squares of the input and output coordinates on a space of short lattice vectors forces a large graph volume.
Each bounded addition can only increase its logarithm by a bounded amount.
The determinant estimate for C787 uses its particular representatives and the other blocks too.
A change of variables before forming the final matrix need not contain the expensive block as an input-output map.

For a single prime one can also change the two lifts without prescribing the individual coefficients.
By [C792](../claims/Yin_C_A0792_v1.md#decision-reviewed-label-cost) and [R744](../audits/reviews/Yin_R_A0744_v1.md#finding), the two blocks in C782 together still cost order at least \(k\log p\) with the given bounds on labels.
More generally, consider \(UV=D+QZ\) with integral entries and an injective target \(D\) of nonnegative logarithm.
If the scalar pencil of \(D\) is uniformly bounded on the torus and each column of \(U\) and each row of \(V\) uses boundedly many labels, the loss of the Schur matrix is at most linear in its size and the cost of computing the two factors.
The argument compares a nonzero scalar minor of \(Z\) with the two heights after separating the labels.

### Keeping the coefficient norm fixed

For every finite list of integral word matrices, [C781](../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) and [R732](../audits/reviews/Yin_R_A0732_v1.md#finding) preserve the closure of the simultaneous nullity and logarithm values on one fixed two-generator group \(J_0\) for all groups and \(J_1\) for torsion-free groups.
Here the word variables range over all tuples in the fixed group.
One can require any finite pattern of distinct labels, so the infima for fixed size and coefficient norm are unchanged.
This preserves the complexity question including a possible infimum of \(-\infty\).
It gives no individual matrix attaining such an infimum.

## Inputs and obstructions

[C462](../claims/Yin_C_A0462_v1.md#statement) gives arbitrarily negative logarithms at fixed size while the coefficients or group support change.
On the universal finitely presented torsion-free group \(U\), [C480](../claims/Yin_C_A0480_v1.md#statement) gives \(\mathcal P_U(A_N)\le-k_NN/4\) with \(N^2<k_N\le N^{1242}\) and \(\|A_N\|_{\ell^1}\le N^{10000}\).
A computation of cost \(o(k_N N)\) on fixed generators would force \(\kappa=\infty\).
A larger cost for one implementation gives no lower bound on the least cost.
The free product estimate in [C736](../claims/Yin_C_A0736_v1.md#statement) uses the sign hypothesis on the vertex groups.
The height above does not supply invariance under arbitrary translations when \(\kappa>0\).

## Testing a coset of a stabilizer

The comparison of two fields in [Li, Li and Liu, §§3.2 and 4.2](../literature/pdf/LLL26--arxiv-v4.pdf#page=8) suggests the following test with complex operators and binary matrix distances.
In [C798](../claims/Yin_C_A0798_v1.md#decision-reviewed-binary-coset) and [R750](../audits/reviews/Yin_R_A0750_v1.md#finding) the inputs to a fixed rational regular expression move zero by bounded binary rank.
An output within relative rank error \(2^{-30}\) of a coefficient of rank \(\delta\) on a coset at binary distance \(k\) gives logarithmic loss at least \(2^{-20}\delta\sqrt k-O(1)\) for a fixed integral matrix in an overgroup.
The coefficient need not be specified by the expression.
A free cyclic average removes it, keeping at least half its trace.
Unbounded values of \(\delta\sqrt k\) would decide the individual question on general groups.
The finite groups in this construction do not give the torsion-free conclusion.

The orbit balls have to grow by a factor \(1+c_P\delta\) per bounded step up to half the target distance.
In the conjugation action, permutation matrices with a bounded block of additional operations and sparse diagonal translations force \(\delta=O(1/k)\) for the identity target.
Lists from a single elementary group with property (T) avoid that argument by [C797](../claims/Yin_C_A0797_v1.md#decision-reviewed-rank-gap).
They pass the complex commutator estimate in the finite image even for unrestricted intertwiners.
A construction must still find an infinite group over that image, and the sign on its free product with an infinite cyclic group would already exclude success.
Central powers in these compression groups are ruled out by the following bound.
A calculation only in the finite image cannot yield them with unbounded \(\delta\sqrt k\).

## Which distances can grow

For a finitely generated group with central element \(z\), [C803](../claims/Yin_C_A0803_v1.md#decision-reviewed-central-ranks) and [R755](../audits/reviews/Yin_R_A0755_v1.md#finding) give a complete test for bounded displacement of all powers by cocycles
\[
                     c(gh)=c(g)+B_g c(h)A_g^{-1}.
\]
A rank bound on the fixed generators gives a common rank bound on all the \(c(z^j)\), over every field and in arbitrary dimensions, exactly when \(z\) has finite order in the abelianization.
Finite-dimensional binary tests suffice.
A rectangular compression of \(1-z\) as in [C765](../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) gives a separate linear estimate.
Word distance can still grow in this situation.

In [C805](../claims/Yin_C_A0805_v1.md#decision-reviewed-distant-cosets) and [R757](../audits/reviews/Yin_R_A0757_v1.md#finding), suppose a fixed rational regular expression \(P(s)\) differs in rank by at most \(\delta/16\) from \(wD\), where \(D\) is affiliated to a subgroup \(H\) and has rank \(\delta>0\).
The least word length \(L\) from the marked letters to \(wH\) is finite.
Adding two letters gives a pair of markings agreeing below length \(L\) with a nullity gap at least \(3\delta/4\) for a fixed integral matrix.
This preserves torsion-freeness and forces logarithmic loss at least \((\delta/2)\log(1+L)-C_P\).
Unbounded \(\delta\log(1+L)\) yields one divergent injective integral Gram matrix on a finitely generated group.
On torsion-free inputs the fixed-template loss stays in that class and the individual conclusion there uses failure of A0001.
The search needs varying inputs, since for fixed \(s\) the argument bounds \(L\) even with varying \(w,H,D\).
The [marked rank question](Yin_S_A0003.md#a-relation-whose-rank-changes-in-the-limit) is relevant when \(\delta\) stays positive uniformly.

The enlargement is unnecessary for detecting a loss on the given groups.
In [C809](../claims/Yin_C_A0809_v1.md#decision-reviewed-original-letters) and [R761](../audits/reviews/Yin_R_A0761_v1.md#finding) the two graph matrices on just the original labels with input zero and output zero give a fixed integral template with logarithmic loss at least \((\delta/6)\log(1+L)-C\).
If \(L_i\to\infty\) and \(\delta_i\to\delta>0\), a convergent sequence of original markings must have a nullity jump at least \(13\delta/16\) for the sum of the two matrices.
By [C811](../claims/Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) it suffices to check rank continuity on finitely generated subgroups of all stabilizers of any one amenable action of the limit to rule this out.
Without a discreteness hypothesis the case \(\delta_i\to0\) still requires a rate or another obstruction.

## Injective tests on subgroups with finite abelianization

Suppose the original marked groups have integral rational ranks.
In this case even \(L_i\to\infty\) with \(\delta_i\to0\) forces a jump by [C809 (3)](../claims/Yin_C_A0809_v1.md#statement).
By [C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples) and [R768](../audits/reviews/Yin_R_A0768_v1.md#finding) one fixed tuple of words gives subgroups with finite abelianization both before and at the limit.
After passage to a subsequence a fixed integral square matrix on the tuple is injective at each stage and has a kernel at the limit.
The corresponding logarithms tend to minus infinity.

For a common denominator \(L\) on complex ranks, [C823](../claims/Yin_C_A0823_v1.md#decision-reviewed-bounded-row) and [R777](../audits/reviews/Yin_R_A0777_v1.md#finding) give the same consequence for the jump of C809 after adjoining three cyclic free factors of order \(L\).
The subgroup before the limit has least common multiple of finite subgroup orders exactly \(L\).
The estimate on the small positive spectrum uses a bounded row with entries in the rational group ring and one fixed choice of pivot rows and columns on a subsequence.

Even without a jump, [C816](../claims/Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests) and [R769](../audits/reviews/Yin_R_A0769_v1.md#finding) transfer unbounded loss to a fixed word tuple and a fixed injective matrix along a subsequence.
The subgroups before the limit have finite abelianization.
In this case there is no conclusion about finite abelianization at the limit.
Given any proposed bounds on the injective tests, a finite list of them suffices for each output template.
The list and output bound are computable relative to those proposed bounds.
The algorithm gives no estimate for the growth rate.

Thus for the fixed-template question on groups with integral ranks, test injective matrices on finitely generated groups with finite abelianization.
In seeking a sequence with loss and no jump, allow the shortest witnesses to finite abelianization to grow.
A finite lower bound in terms of size and coefficient sum on the injective tests passes from a normal subgroup with integral ranks to a group with locally indicable quotient, and through extensions of bounded finite index by the last part of C816.

## A prescribed denominator

For fixed \(L\), consider all groups whose complex ranks lie in \(L^{-1}\mathbb Z\).
By [C825](../claims/Yin_C_A0825_v1.md#decision-reviewed-prescribed-denominator) and [R779](../audits/reviews/Yin_R_A0779_v1.md#finding), both individual finiteness and a uniform lower bound in terms of size and coefficient sum reduce on this class to injective integral matrices on finitely generated groups with finite abelianization.
For \(L>1\) the testing groups may be required to contain the free product of three cyclic groups of order \(L\).
Their least common multiple of finite subgroup orders is exactly \(L\).
The bound is computable from any proposed integer loss on those tests, with no estimate for the growth rate.

The proof also works with rational rank bounds once the row in C823 is already present.
By [C824](../claims/Yin_C_A0824_v1.md#decision-reviewed-graded-logarithm) and [R778](../audits/reviews/Yin_R_A0778_v1.md#finding), a homogeneous generator in a division corner need not be unitary.
Keeping the whole lowest term includes its logarithmic cost, and the bounds do not require a uniform length for a word of degree one.
In attempting to remove the common denominator, the current proof needs it to recover the ranks from injective minors and to give division corners for the cyclic argument.

## Next step and decision conditions

1. Test a different factorization of the congruences in [C787 (6)](../claims/Yin_C_A0787_v1.md#the-loss-before-linearization).
   With the same target bounds, a superlinear loss requires unboundedly many labels per column of the first factor or per row of the second, or an implementation that avoids forming the factors themselves.
   Track the operator constants in C792 (3) as well as the cost of the pivot.
   Any construction retaining the original grid block still pays the cost in C791.
2. In the [free sum argument](../claims/Yin_C_A0691_v1.md#statement), bound the cost of intermediate subspaces without charging again for every refinement.
   Test whether the estimate can depend on the dimension on which a translation acts.
3. For an individual injective integral Gram matrix \(A\) as in [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), test bounded positive invertible covariances \(C\) with \(\operatorname{Tr}_G(AC)=k\).
   Trace concavity gives \(\mathcal P_G(A)\le-\operatorname{Tr}_G\log C\), with equality in the infimum by normalizing \((A+\varepsilon I)^{-1}\) and letting \(\varepsilon\downarrow0\).
   A sequence with unbounded log volume for this same \(A\) proves individual divergence.
   Disk averages of the planar logarithmic potential alone do not bound a value at an arithmetic point, and a sequence of finite losses per coordinate tending to infinity need not give a single divergent integral.
   For the [central torus test](Yin_S_A0036.md#a-derivative-detecting-the-finite-characters), distinguish the value at zero from the slope there.

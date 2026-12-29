---
author: Yin
---

# The determinant sign with five common inputs on any number of free factors

I obtained this result on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The two-factor estimate [C2421](Yin_C_A2421_v1.md#statement) does not by itself allow induction on the number of groups.
One would need the hypotheses on intermediate products or a replacement for them.
Here only the original factors have to pass the tests.
The key is to retain the separate metric estimates for some summands while splitting the others along a common flag.

## Statement

Let \(J_1,\ldots,J_m\) be discrete groups with nonnegative omitted-zero logarithmic determinant \(\mathcal P\) on integral square group matrices and integer ranks on matrices over \(\overline{\mathbb Q}J_i\), separately for each \(i\).
Use \(G=*_{i=1}^m J_i\), left convolution and regular traces summed on matrix diagonals.
Use any [heights of C676](Yin_C_A0676_v1.md#statement) on the respective actual star-regular closures of \(\mathbb QJ_i\).

Let \(P_i\) be subspaces over these closures in \(n\le5\) coordinates with ranks \(r_i=d(P_i)\) summing to \(n\).
Suppose the addition map \(S\) from \(\bigoplus_i P_i\) to \(\ell^2(G)^n\) is injective.
Then
\[
             \boxed{\quad \Theta=\mathcal P_G(S)+\sum_i h_i(P_i)\ge0.\quad}    \tag{1}
\]

Consequently take integral group matrices \(X_i,Y_i\) over \(J_i\) with the same output for each \(i\), private inputs for \(X_i\) and a common input for all \(Y_i\).
Use closed images, and set
\[
    T(z_1,\ldots,z_m,x)=(X_i z_i+Y_i x)_i,\qquad
    R_i=\operatorname{im} X_i,\qquad Zx=((I-\pi_{R_i})Y_i x)_i .
\]
If \(\operatorname{rk} Z\le5\), in particular for at most five common inputs, then
\[
           \mathcal P_G(T)\ \ge\
                 \sum_i(\mathcal P_{J_i}(X_i)-h_i(R_i))\ \ge\ 0 .      \tag{2}
\]
There are no restrictions on the numbers of equations or private inputs.
No sign or rank hypothesis on the free product is required.

## Argument

### Induction and the first estimates

Equation (2) follows from (1) by [C2427 (5) with its restricted tests](Yin_C_A2427_v1.md#reduction-to-addition-of-subspaces), also when there are more than five common coordinates.
With none, use just the private matrices.
All relevant dimensions over each factor are integers by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).

Use induction in (1) on \(n\), the zero case being immediate.
Discard zero spaces, and note that a single remaining space is full, with equality in (1).
Write \(N_i=P_i^\perp,\ a_i(V)=\dim V-d(N_i\cap V)\) as in [C2431](Yin_C_A2431_v1.md#statement), for rational scalar spaces.
The first reduction there and integrality allow us to assume
\[
             \sum_i a_i(V)\ge k+1\qquad (0<k=\dim V<n).                \tag{3}
\]
Let \(K_i\) be the largest rational scalar subspace contained in \(N_i\), and \(d_i=n-\dim K_i\).
This is the minimum rational dimension supporting \(P_i\).
Then \(d_i\ge r_i+1\), since equality \(d_i=r_i<n\) would give \(a_i(K_i)=0\) while the other ranks sum to \(\dim K_i\).
If there are three spaces, any two \(K_i\) meet trivially, by testing a rational line in (3).
By the second reduction of C2431 we may also assume
\[
                           \sum_i d_i\ge2n.                             \tag{4}
\]
Indeed otherwise the new problem has fewer coordinates.

For two spaces apply the real free sum formula [C691 (4), (5)](Yin_C_A0691_v1.md#positive-summands) to \(P_1,P_2\), free over the matrix base with real data by the reduced word rule and coefficient conjugation.
Its left side is \(2\mathcal P(S)\), since \(S\) has dense image by equality of dimensions and \(SS^*=P_1+P_2\).
At any real scalar metric \(B\), pivoting on \(N_i\) gives
\[
  \ell(P_i+B^{1/2} H B^{1/2})\ge\ell_{N_i}(B^{1/2} H B^{1/2})
\]
for the positive definite inner trial \(H\).
Here \(\ell\) traces the logarithm and the subscript restricts to the indicated compression.
The remaining Schur complement dominates the identity.
Thus \(\Psi_{P_i}(B)+2h_i(P_i)\ge F_{N_i}(B)\) in the notation of [C692](Yin_C_A0692_v1.md#statement), by complement symmetry and the definition of its transformed projection.
The flag inequality C692 (6) applies through size five by [C2421](Yin_C_A2421_v1.md#the-stack-with-private-variables).
It bounds \(F_{N_i}(B)\) below by the sum of the increasing metric slopes times the increments of \(d(N_i\cap V)\) on that metric flag.
The sum over the two rows is at least \(\log\det B\).
Indeed the combined intersection dimensions on each prefix are at most the prefix dimension by (3), with equality of the totals, so summation by parts gives this comparison.
Taking the infimum proves (1).

### Bounds for each space

Now \(m\ge3\), so every \(r_i\) is at most three.
At each real metric use [C2431 (2)](Yin_C_A2431_v1.md#scalar-metric-test).
We need choices with \(\sum_i g_i\ge0\) and \(\sum_i w_i(V)\ge k\) for each proper nonzero metric prefix \(V\) of dimension \(k\).
By (3) it suffices to lose at most one in total in passing from the actual ranks \(a_i(V)\) to the weights \(w_i(V)\).

For both choices take the minimizing rank ratios giving C2431 (3), choosing a largest dimensional minimizer in a tie.
Ratios then strictly increase within the region being subdivided, by the preimage argument there.
Use the constants of [C2421 (2), (3)](Yin_C_A2421_v1.md#statement) with the ordinary entropy bound for rank two in four coordinates.
For one block of dimension \(l\) with rank increment \(u\), the contribution to \(g_i\) is at least the following number divided by \(1000\), with zero for \(u=0,l\).
\[
 \begin{array}{c|rrrr}
    &l=2&3&4&5\\ \hline
   u=1&0&172&292&381\\
   u=2& &-116&0&156\\
   u=3& & &-232&-144
 \end{array}                                                         \tag{5}
\]
Indeed add \((l-u)\log(1-u/l)\) to the lower bound of C2421 for the complementary dimension \(l-u\).
All roundings down follow for example from the log series and error bound in [C2421](Yin_C_A2421_v1.md#the-constants).
Below we express bounds for \(g_i\) in these thousandths.

Call the second choice in C2431 the refinement of the metric flag.
It retains \(w_i(V)=a_i(V)\) and gives \(g_i\ge0,-116,-232\) for ranks one, two, three respectively.
Indeed the increments add to \(r_i\) and (5) applies to each of them.
For rank two, a negative contribution is possible only when the full rank is spent on a single block of size three.
In particular the bound is nonnegative if a metric prefix has rank one, or rank two in dimension two.

For the first choice use the whole input at the start of the construction and call this the individual flag.
The first piece of zero rank, if present, is \(K_i\).
There is no final piece of full rank increment equal to its size.
Otherwise the preceding space \(F\) has \(r_i-a_i(F)=n-\dim F\), contradicting (3) since the other ranks sum to \(n-r_i\).
All positive ratios in the remaining \(d_i\) places are thus strictly below one.
Each ratio occurs with multiplicity the block size.
Write
\[
 b_i(V)=k-\dim(V\cap K_i)\ \ge\ \max\{a_i(V), k+d_i-n\}.
\]
The individual weight is bounded below by the sum of the \(b_i(V)\) smallest positive ratios.
Indeed the intersections with the flag allocate exactly \(b_i(V)\) places among these blocks.

The following list gives all the needed possibilities.

* At rank one the only ratio after removing \(K_i\) is \(1/d_i\), and (5) gives the bound for \(g_i\).
  The loss \(a_i(V)-w_i(V)\) is at most \(1-1/d_i\).
* At rank two with \(d_i=3,4\) the only ratio is \(2/d_i\).
  When \(d_i=4\), \(g_i\ge0\) and the loss is at most one.
  For \(d_i=5\) we have either \(2/5\) throughout or \(1/3\) three times and \(1/2\) twice.
  Thus \(g_i\ge156\), the loss is at most \(4/3\), and the weight is at least \(k/3\), improving to \(3/2\) for \(k=4\).
* At rank three we will need the individual estimate only when \(d_i=5\).
  The ratios are either \(3/5\) throughout or \(1/2\) twice and \(2/3\) three times.
  Thus \(g_i\ge-144\), and the weights for \(k=1,2,3,4\) are at least \(1/2,1,5/3,7/3\), respectively.

For completeness, each positive block has size strictly larger than its integer rank.
Two blocks of total rank two and size at most five must have ranks one and one and sizes two and two or three and two up to order.
For total rank three only sizes two and three with ranks one and two can split within size five.
This gives the list, counting equal ratios together.

Unless indicated otherwise, refine the metric flag.
A fraction \(t\) of an individual flag means taking that choice with weight \(t\) and the refinement with weight \(1-t\).
The completely rank-one case follows immediately by refinement on every summand.

### One rank two and the others of rank one

If any rank-one summand has \(d_i\ge3\), take its individual flag.
The gain at least \(172\) covers the possible \(-116\), and the loss is at most one.
Otherwise all rank-one summands have \(d_i=2\), so (4) forces \(d_i\ge4\) on the rank-two summand.
Use its individual flag for \(d_i=4\), and half that flag for \(d_i=5\).
In the latter case the bound is \((156-116)/2>0\) with loss at most \(2/3\).
This covers both possible total dimensions four and five.

### Ranks three, one and one

Here \(n=5\).
If a rank-one summand has \(d_i\ge4\), take its individual flag, since \(292>232\).
If both have \(d_i=3\), use three quarters of each individual flag.
The total loss is at most \(2(3/4)(2/3)=1\) and \(2(3/4)172>232\).
Thus by (4) the only remaining dimensions supporting the rank-three and the two rank-one spaces are respectively \(5,3,2\), up to ordering of the latter two.

If some metric prefix of dimension \(k\le3\) has rank \(k\) on the rank-three summand, its refinement costs at worst \(-116\).
Indeed the prefix has only full increments, and the remaining rank is at most two.
The individual flag on the summand supported in dimension three suffices.

Otherwise take the individual flags on the summands supported in dimensions five and three.
Their combined bound is at least \(172-144>0\).
At \(k\le3\) the rank-three summand has actual rank at most \(k-1\) on the prefix, so its loss is at most \(1/3\) by the weight list.
The other loss is at most \(2/3\).
At \(k=4\) the two weights are at least \(7/3\) and \(2/3\), giving losses at most \(2/3\) and \(1/3\).
This completes this case.

### Ranks two, two and one

Again \(n=5\).
Denote the two rank-two support dimensions by \(d\le e\), the rank-one support dimension by \(f\), and the respective ranks on a metric prefix of dimension \(k\) by \(a,b,c\).
They satisfy \(a+b+c\ge k+1\).

If \(f\ge4\), its individual bound \(292\) covers \(2\cdot116\) with loss at most one.
For \(f=3,\ e=5\), use the individual flag on the rank-one summand and one quarter of that on the summand with support dimension five.
The total loss is at most \(2/3+(4/3)/4=1\) and the bound is at least
\[
                   172-2\cdot116+(156+116)/4>0.
\]
For \(f=3,\ e<5\), (4) gives \(e=4\).
If either rank-two summand has nonnegative bound by refinement, take just the rank-one individual flag in addition.
Otherwise both full ranks occur within metric blocks of size at least three, necessarily the same block.
It is the first block, since any preceding nonzero prefix would have total rank at most one, contrary to (3).
Thus all proper metric prefixes have \(k=3\) or \(4\) and \(a=b=2\).
Use the individual flags on the summands with support dimensions \(e=4\) and \(f=3\), leaving the first summand with its refinement.
Their total bound with the first included is at least \(172-116\), and the weights sum to at least
\[
                      2+(k-1)/2+(k-2)/3\ge k\qquad (k=3,4).
\]

It remains to consider \(f=2\), so \(d+e\ge8\).
When \(d=3,\ e=5\), the complementary reduction of C2431 gives a five-coordinate system of ranks one, three and one, already proved.
This use at the same dimension does not invoke the present rank case.
In the following three possibilities retain the refinement on the rank-one summand.

* For \(d=e=4\) take both individual flags.
  Each gives a nonnegative bound.
  When \(c=1\), each of the two weights is at least \((k-1)/2\).
  When \(c=0\), the prefix is contained in the rational kernel \(K_i\) of the rank-one summand, hence disjoint from each of the other two rational kernels by (3) on lines.
  Both weights equal \(k/2\).
* For \(d=e=5\) take half of each individual flag.
  Each bound is at least \((156-116)/2\).
  The weight sum for \(k\le3\) is at least
  \[
                 c+(a+b)/2+k/3\ge (k+1)/2+k/3\ge k .
  \]
  For \(k=4\) the actual ranks are \(2,2,1\), and the two individual weights before mixing are at least \(3/2\) each.
* For \(d=4,\ e=5\) use the individual flag on the first and half the individual flag on the second, again with nonnegative total bound.
  If \(c=1\), the weight sum is at least
  \[
              1+a/2+b/2+k/6\ge1+2k/3\ge k\qquad(k\le3).
  \]
  For \(k=4\) use the individual lower bounds \(3/2\) as in the preceding case.
  If \(c=0\) then \(k\le3\) and the first weight is \(k/2\) by disjointness.
  The second weight is at least \(b/2+k/6\), so \(b\ge2k/3\) suffices.
  Since \(b\ge k+1-a\) and \(a\le\min(k,2)\), the only exception is \(k=2,\ a=2,\ b=1\).
  If such a prefix occurs, use refinements for **all** summands at this metric.
  The first has full rank on this two-dimensional prefix, the second has split its rank into two increments of one, and therefore both bounds are nonnegative on the whole flag.

These are all positive rank partitions of at most five after the earlier reductions.
At every metric the indicated choices make the expression in C2431 (2) nonnegative.
This proves (1) and hence (2).

## Current assessment

[Selected decision](#decision-reviewed-five-residual-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:56 |
| status | open |
| reason | Independent verification is pending for the full sign, including the rank cases, numerical bounds and the reduction for singular inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Addition sign through five coordinates for any number of factors, and the private matrix estimate for residual rank at most five. |
| argument | [Argument](#argument) | Induction, metric choices for each rank partition, support dimensions, numerical comparisons and passage to the integral stack. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integer dimensions on closures and operations with subspaces. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence and properties of the heights. |
| dependency | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Free sum identity and the inner trials for two summands. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Scalar flag inequality (6) at the sizes supplied by C2421. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Entropy bounds and constants on blocks of size at most five and applicability of the flag bound there. |
| dependency | [C2427](Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Reduction to addition with prescribed residual ranks, including the original private differences. |
| dependency | [C2431](Yin_C_A2431_v1.md#decision-reviewed-addition-flags) | Both reductions, the two flag estimates, their mixtures and the rank-ratio construction. |

### Decision reviewed-five-residual-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:00 |
| status | proved |
| reason | I accept the addition sign up to dimension five and the resulting estimate for any number of factors at residual rank at most five. The proof uses the stated integral rank and determinant hypotheses separately on the factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Addition sign through five coordinates for any number of factors, and the private matrix estimate for residual rank at most five. |
| argument | [Argument](#argument) | Induction, metric choices for each rank partition, support dimensions, numerical comparisons and passage to the integral stack. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Integer dimensions on closures and operations with subspaces. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence and properties of the heights. |
| dependency | [C691](Yin_C_A0691_v1.md#decision-reviewed-free-sum-formula) | Free sum identity and the inner trials for two summands. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Scalar flag inequality (6) at the sizes supplied by C2421. |
| dependency | [C2421](Yin_C_A2421_v1.md#decision-reviewed-five-coordinates) | Entropy bounds and constants on blocks of size at most five and applicability of the flag bound there. |
| dependency | [C2427](Yin_C_A2427_v1.md#decision-reviewed-rational-deficiency) | Reduction to addition with prescribed residual ranks, including the original private differences. |
| dependency | [C2431](Yin_C_A2431_v1.md#decision-reviewed-addition-flags) | Both reductions, the two flag estimates, their mixtures and the rank-ratio construction. |
| review | [R2404](../audits/reviews/Yin_R_A2404_v1.md#finding) | Independent verification of the full case division, constants, singular transfer and all seven input scopes. |

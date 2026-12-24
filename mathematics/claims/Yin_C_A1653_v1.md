---
author: Yin
---
# Invariant product lower bounds from two free factors

The sum of two kernels from different free factors admits an invariant Bernoulli lower bound using only the two diagonal values and the weights.
Neither summand needs a finite logarithm or a finite propagation bound.
The proof starts with independent random sites and orders them by repeated elimination on a tree of cosets.
It gives logarithmic lower bounds on all stationary submasks at once.

I developed this argument on 24 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The question is how much information on the low spectrum survives in invariant product comparisons.

## Statement

Let \(G=H_1*H_2\) be a countable free product.
For \(i=1,2\), let \(P_i\) be a positive contraction on \(\ell^2(H_i)\) commuting with right translation and having diagonal \(p_i>0\).
Use the same notation on \(\ell^2(G)\) for its orthogonal sum on the right cosets \(H_i g\), by right translations.
Take
\[
             K=\alpha_1 P_1+\alpha_2 P_2,\qquad
             \alpha_i>0,\quad\alpha_1+\alpha_2=1 .
\]
Let \(Y\) be independent Bernoulli sites of probability \(q>0\), identified with their diagonal projection.
For \(0<c<\min_i\alpha_i p_i\) suppose
\[
                 q^2\le(p_1-c/\alpha_1)(p_2-c/\alpha_2).            \tag{1}
\]
Every random diagonal projection \(D\le Y\) jointly stationary with \(Y\) satisfies
\[
              \ell_D(K):=\mathrm t_D\log(DKD|_D)
                         \ \ge\ \mathrm t(D)\log c.                 \tag{2}
\]
Here \(\mathrm t\) is the expected root trace and we use its restriction to the corner, counting zero in this logarithm.
In particular the compression to \(Y\) is injective on its domain almost surely.

There is an invariant coupling of the determinantal process of \(K\) with an independent-site Bernoulli process of probability \(qc\) contained in it.
This lower probability can be taken to be
\[
            \frac{\min_i(\alpha_i p_i)\sqrt{p_1p_2}}4.               \tag{3}
\]
With equal weights and \(p_i=p\) this gives \(p^2/8\).
For an ordinary coupling without an invariance requirement, probability \(\min_i(\alpha_i p_i)\) always works.
All conclusions also hold for an ambient countable group containing this free product, extending the operators by right cosets.

## Argument

### One coset

For a site \(g\) on its coset \(H_i g\), write \(v_g=P_i^{1/2}\delta_g\) on this coset.
For a set \(F\) of other sites on the coset let \(\Delta_i(g,F)\) be the squared norm of the orthogonal projection of \(v_g\) onto the closed span of \(v_h\), \(h\in F\).
This loss is measurable by finite exhaustion and increasing in \(F\).
If \(F\) uses independent bits of probability \(x\) on the other sites then
\[
        \mathbb E\Delta_i(g,F)\le x,\qquad
        \mathbb P(\Delta_i(g,F)>\epsilon)\le x/\epsilon
                                     \qquad(\epsilon>0).             \tag{4}
\]
Indeed add the root with a fresh independent bit of the same probability and write \(J\) for the resulting diagonal projection.
For \(Q\) the range projection of \(P_i^{1/2}J\), the loss with the enlarged set has expectation
\[
       \mathrm t_i(P_i^{1/2}QP_i^{1/2})
          \le\mathrm t_i(Q)\le\mathrm t_i(J)=x,
\]
using the stationary trace for \(H_i\), cyclicity and polar decomposition, as in [C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
This proves (4).

### Ordering by removal times

Use first the strict case of (1) and put \(\epsilon_i=p_i-c/\alpha_i\).
View each site \(g\) as an edge between its cosets of the two kinds, treating the kinds as disjoint.
The incidence graph is a tree.
It is connected since the factors generate, and a cycle without backtracking would yield a nonempty alternating product of nonidentity elements of the factors equal to the identity.
This is excluded by the reduced word description of the free product.

Start at \(Y_0=Y\).
In forming \(Y_{n+1}\) retain precisely the sites \(g\in Y_n\) for which both losses
\[
           \Delta_i(g,(H_i g\setminus\{g\})\cap Y_n)
\]
are strictly larger than their respective \(\epsilon_i\).
To prove that every site is eventually removed, use the indicators
\[
 \begin{split}
       B^0_{g,i}&=\mathbf1_{g\in Y},\\
       B^{n+1}_{g,i}
         &=\mathbf1_{g\in Y}\ \mathbf1\!\left\{
          \Delta_i(g,\{h\in H_i g\setminus\{g\}: B^n_{h,3-i}=1\})
                                               >\epsilon_i\right\}.
 \end{split}
\]
Every site of \(Y_n\) has both indicators one at level \(n\), by induction and monotonicity.
Each indicator uses only the bit on its own edge and those in the component on the indicated side after deleting that edge.
The indicators inside the displayed set thus come from disjoint branches and are independent of one another and of the bit at \(g\).
For \(x_{n,i}=\mathbb E B^n_{g,i}\), independent of \(g\), (4) gives
\[
        x_{n+1,i}\le q x_{n,3-i}/\epsilon_i,\qquad
        x_{n+2,i}\le \frac{q^2}{\epsilon_1\epsilon_2} x_{n,i}.
\]
This tends to zero.
Countability proves the assertion simultaneously at all sites.

Order the sites of \(Y\) with later removals first, breaking ties by independent continuous labels.
Extend to all sites by putting the complement last with the same tie rule.
This is a jointly stationary total order.
The other sites of \(Y\) preceding a removed site belong to the remaining set just before its removal.
At least one coset then has loss at most \(\epsilon_i\).
In the column representation
\[
                    L=\binom{\sqrt{\alpha_1}P_1^{1/2}}
                              {\sqrt{\alpha_2}P_2^{1/2}},
                    \qquad K=L^*L,
\]
the squared distance from the earlier columns of \(Y\) is at least \(\alpha_i(p_i-\epsilon_i)=c\), by using just that coset and component.
Deleting sites of \(Y\) cannot diminish this estimate on the retained sites.

### The logarithm and the coupling

Apply the [regularized distance identity in C1630](Yin_C_A1630_v1.md#distances-without-a-propagation-bound) with this order to the positive invertible Gram operator
\[
                          DKD+(1-D)+sI,\qquad s>0.
\]
At a site of \(D\) the quadratic minimum with coordinate one and all remaining coordinates supported on the past is at least \(c\), by the distance estimate.
Off \(D\) the minimum is \(1+s\).
Taking the expected logarithm of these minima and removing the complement contribution gives
\[
                       \mathrm t_D\log(DKD|_D+sI_D)
                                        \ge\mathrm t(D)\log c.
\]
Decrease \(s\) to zero by monotone convergence after subtracting from a constant.
This proves (2), and lowering \(c\) slightly and taking a limit covers equality in (1).
A finite logarithm excludes a kernel of positive trace, hence excludes a kernel almost surely by faithfulness.

Use \(Y\) as background in [C1651, (2)](Yin_C_A1651_v1.md#couplings) with target probabilities \(c\mathbf1_Y\).
Any diagonal test having positive expected mass outside \(Y\) has left side \(-\infty\).
All remaining tests follow from (2).
Given \(Y\), the smaller process therefore has independent bits of those target probabilities and the larger has the fixed determinantal law of \(K\).
On forgetting \(Y\) the smaller process has independent bits of probability \(qc\).
Choosing \(c=\min_i\alpha_i p_i/2\) and \(q=\sqrt{p_1p_2}/2\) satisfies (1) and yields (3).

For the ordinary comparison restrict to any nonempty finite set \(F\).
Remove an edge incident to a leaf in the resulting finite forest and repeat.
In reverse order each squared distance is at least \(\min_i\alpha_i p_i\) since one coset contains no preceding site.
Multiplying gives the determinant bound on \(K[F,F]\), so [the countable criterion of C1651](Yin_C_A1651_v1.md#couplings) applies.
In a larger group the tree argument takes place on each right coset of the free product, giving a forest and the same stationary order using the ambient labels.
The trace proof of (2) and the couplings then apply directly with the ambient group.

## Current assessment

[Selected decision](#decision-reviewed-free-factor-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:31 |
| status | open |
| reason | The branch independence, elimination bound and comparison through random compressions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic lower bound on stationary submasks of independent sites, invariant Bernoulli lower probability and ordinary comparison on two free factors. |
| argument | [Argument](#argument) | Bound the expected lost squared norm on a coset, estimate repeated eliminations on a forest, reverse the removal order and test all stationary diagonal compressions. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Tracial algebra of stationary operator fields. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Regularized distance formula for an arbitrary jointly invariant order. |
| dependency | [C1651](Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Sufficient stationary logarithmic tests with zero probabilities allowed, and the finite principal determinant criterion for ordinary comparison. |

### Decision reviewed-free-factor-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:34 |
| status | proved |
| reason | I accept the proof after independent inspection of the directed survival tests, the stationary distance argument, equality at the boundary and the two product comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform logarithmic lower bound on stationary submasks of independent sites, invariant Bernoulli lower probability and ordinary comparison on two free factors. |
| argument | [Argument](#argument) | Bound the expected lost squared norm on a coset, estimate repeated eliminations on a forest, reverse the removal order and test all stationary diagonal compressions. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Tracial algebra of stationary operator fields. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Regularized distance formula for an arbitrary jointly invariant order. |
| dependency | [C1651](Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Sufficient stationary logarithmic tests with zero probabilities allowed, and the finite principal determinant criterion for ordinary comparison. |
| review | [R1613](../audits/reviews/Yin_R_A1613_v1.md#finding) | Independent check of the full statement and proof, including infinitely many neighbors, the joint submask and the ambient group. |

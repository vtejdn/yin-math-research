---
author: Yin
---

# Strict rank increases survive marked limits along algebraic spectral relations

I obtained this project deduction for Yin on 28 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It connects the repeated Gram test for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) to the finitely presented question [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The conditional laws of [C2190](Yin_C_A2190_v1.md#statement) can have unbounded numbers of points and unbounded degrees.
A small spectral interval where only one component of an algebraic relation is present gives a row constraint.
The constraint costs strictly positive rank against later constraints.
The strict increases persist under changes of marking, even when the original spectral measures acquire small amounts of new mass far from the limiting supports.

## Statement

### A consequence for Gram strings

Suppose there is an infinite string in [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) over a torsion-free group, of matrix size \(k\).
Write \(X_i=I-T_i^2\).
Suppose on a tail, at each step from \(Y=X_{i-1}\) to \(X=X_i\), the rational moment hypotheses and (2) of [C2190](Yin_C_A2190_v1.md#a-single-gram-comparison) hold for some subgroup containing the support of \(X\).
The subgroup and the finite number \(m_i\) of points may vary with the step.
Neither nesting nor a common sign on the combined supports is needed.

Then A0004 is false.
More precisely, take any such finite run with at least \(k\) steps having \(m_i>2\), counting also the intervening steps with \(m_i=2\) as part of the run but not toward this total.
Such runs necessarily exist under the tail hypothesis.
There is a list of integral matrices with \(k\) columns, made from the data in the run, such that in every sufficiently close marked group at least one matrix on the list has nonintegral rank.
In particular the same finite list works at a marking by elements of the universal finitely presented torsion-free group of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
There is no recursive presentation hypothesis on the initial group.

Consequently, under an affirmative answer to A0004, this entire finite conditional law mechanism with (2) of C2190 is excluded.
This is a conditional implication, without a decision on either Task.

### The spectral relation test

Use any finite marking of a group \(G\).
Let \(X_0,\ldots,X_n\) be selfadjoint matrices in \(M_k(\mathbb QG)\), each with zero in its regular spectrum \(S_i\).
Represent them by fixed selfadjoint word matrices, possible by symmetrizing representatives.
Write \(\tau\) for the normalized regular matrix trace, \(\dim\) for the trace of a projection with the matrix trace **summed**, and \(\nu\) for kernel dimension in this convention.
For a real polynomial \(P(x,y)=\sum p_{ab}x^a y^b\) evaluate in the order
\[
                    [P]_{X,Y}=\sum p_{ab} X^a Y^b .
\]
This need not be multiplicative.

At each step \(1\le i\le n\), with \(X=X_i,\ Y=X_{i-1}\), suppose there is a real polynomial \(P_i\) such that
\[
          [P_i]_{X,Y}=0,\qquad
          \{x\in S_i:P_i(x,0)=0\}\subset\{0\}.                       \tag{1}
\]
Distinguish some of the steps.
At each distinguished step take a real polynomial \(B_i\) with the following properties.

* In a neighborhood of \((0,0)\) in \(\mathbb R^2\), every zero of \(P_i\) is a zero of \(B_i\).
* With \(D_i=[B_i]_{X,Y}\),
  \[
               D_i\,\mathbf1_{[-t,t]}(X_i)\ne0
                                   \qquad\text{for every }t>0.       \tag{2}
  \]

Stack the \(D_i\) for the distinguished steps, starting from the **last** and proceeding toward the first.
If their number is \(l\), let \(N_s\) be the stack of the first \(s\) such blocks with \(N_0\) the empty system.
Then
\[
                        k=\nu(N_0)>\nu(N_1)>\cdots>\nu(N_l)>0 .     \tag{3}
\]
There is a common positive lower bound for all gaps in (3), including the last gap to zero, throughout a marked neighborhood of \(G\) when the same word matrices are used.
A marked neighborhood here prescribes finitely many word equalities and inequalities.
If \(l\ge k\), at every such marking some rank in the list is nonintegral, with the index allowed to depend on the marking.
For rational \(B_i\) the blocks may be made integral by clearing denominators.

## Argument

### What passes to a nearby group

Write a prime for evaluation on a sequence of marked groups tending to the given one, suppressing the sequence index.
All the equalities in (1) between finite sums hold eventually since each equality only uses the partition by equality of finitely many words.
The spectra remain in a common compact interval by the coefficient bounds.
Each fixed joint moment of the word matrices eventually agrees exactly since only finitely many identity tests are involved.
Thus all individual spectral laws converge weakly, and traces of products including continuous functions of individual matrices converge by polynomial approximation.

For a fixed step use the joint probability measure of left multiplication by \(X'\) and right multiplication by \(Y'\) on tracial \(L^2\) at the unit vector \(I\), as in [C2173](Yin_C_A2173_v1.md#passing-from-a-trace-to-a-tail).
These two operators commute.
The measure is supported on \(P_i(x,y)=0\), since the integral of the squared absolute value of \(P_i\) is \(\|[P_i]_{X',Y'}\|_2^2=0\).
For Borel sets \(A,B\), the integral of \(|P(x,y)|^2\) over \(A\times B\) is
\[
              \|\mathbf1_A(X') [P]_{X',Y'}\mathbf1_B(Y')\|_2^2 .     \tag{4}
\]
The same facts hold without primes.

Put \(Q_i(t)=\mathbf1_{[-t,t]}(X_i)\).
For every prescribed \(t_i>0\) one can choose \(t_{i-1}>0\) small enough that
\[
 \begin{split}
   \operatorname{rk}((I-Q_i'(t_i))Q_{i-1}'(t_{i-1}))&\longrightarrow0,\\
   \operatorname{rk}(D_i' Q_{i-1}'(t_{i-1}))&\longrightarrow0
                             &&\text{if the step is distinguished}.   \tag{5}
 \end{split}
\]
The unprimed products are zero.
Indeed choose a small interval around zero in the \(x\) coordinate inside \((-t_i,t_i)\), small enough also for the local zero implication at a distinguished step with \(|y|\) small.
On the rest of the compact \(S_i\) the function \(P_i(x,0)\) is bounded away from zero if this rest is nonempty.
Thus on some open neighborhood \(V_i\) of \(S_i\), for \(|y|\le t_{i-1}\) all zeros of \(P_i\) have \(|x|<t_i\) and at a distinguished step also \(B_i(x,y)=0\).
This follows by continuity and compactness after taking a smaller interval around zero for the split if necessary.

By (4) with \(P=1\) and then \(P=B_i\), the products in (5) are killed on the left by \(\mathbf1_{V_i}(X_i')\).
Their ranks are therefore bounded by \(\dim\mathbf1_{\mathbb R\setminus V_i}(X_i')\), tending to zero by weak convergence since the closed complement misses \(S_i\).
This step controls the dimension even if the approximating spectra themselves are strictly larger.

### Counting the increases

Choose all cuts successively by (5), starting with any \(t_n>0\), and suppress their arguments.
For \(r<s\), \(\operatorname{rk}((I-Q_s')Q_r')\to0\) by telescoping over the intermediate cuts.
Indeed insert \(I=Q_{s-1}'+(I-Q_{s-1}')\) and use rank subadditivity and the bound on rank by either factor.
The same insertion at \(j-1\) gives
\[
                        \operatorname{rk}(D_j' Q_r')\to0
                   \quad(r<j,\ j\text{ distinguished}).             \tag{6}
\]
All these conclusions are exact vanishings in the original group.

At a distinguished step \(i\), (2) gives
\[
                         \liminf\operatorname{rk}(D_i' Q_i')>0.       \tag{7}
\]
Indeed use a continuous function \(h\) supported inside \((-t_i,t_i)\), equal to one on the interval of half the radius.
Then \(\|D_i h(X_i)\|_2^2>0\), and the corresponding traces converge.
The norms are uniformly bounded, giving (7) by the inequality between squared trace norm in \(L^2\) and squared operator norm times the normalized rank.

Let \(N\) be the stack already formed when adding \(D_i\).
By (6) the rank of \(N' Q_i'\) tends to zero, bounded by the sum of the block ranks there.
Hence the part of \(Q_i'\) in the kernel of \(N'\) has codimension tending to zero within \(Q_i'\).
The rank of \(D_i'\) restricted to this part is at least
\[
                     \operatorname{rk}(D_i' Q_i')-
                          \operatorname{rk}(N' Q_i').
\]
This is a lower bound for the decrease in nullity on adding \(D_i'\) by rank and nullity on the old kernel.
It has positive lower limit by (7).
Finally \(\dim Q_0'\) has positive lower limit since the open interval \((-t_0,t_0)\) meets the support of the limiting law at zero.
By (6) the rank of the full stack on \(Q_0'\) tends to zero, so the final nullity is bounded below away from zero as well.

The constant sequence proves (3).
If the uniform neighborhood assertion failed, one could prescribe agreement on successively larger word balls and take one of the finitely many gaps tending to zero or already zero, contradicting the preceding estimates.
With \(l\ge k\) the \(l+1\) positive gaps total \(k\), which excludes integral nullities throughout the list.

### Conditional laws supply the relations

Restrict the Gram data of the finite run to the group generated by their finite supports.
This preserves the regular traces by right cosets and one may intersect the given subgroups with this group.
By [C2190](Yin_C_A2190_v1.md#statement), each \(X_i\) has zero in its spectrum, and the conditional moments give a monic polynomial \(P(x,y)\) whose roots at \(x\in S_i\) are the distinct conditional points.
All its coefficients are rational functions over \(\mathbb Q\) by the rational row reduction in [C2191](Yin_C_A2191_v1.md#reading-a-branch-from-finite-conditional-laws).
Take \(P_i\) by clearing with a common polynomial denominator nonzero on \(S_i\).
The adjoint of the moment identity \(\sum_j Y^j p_j(X)=0\) in [C2190](Yin_C_A2190_v1.md#the-moment-calculation) gives the order in (1).
The least root is bounded below on all of \(S_i\) by a positive constant times \(x^2\) by [the inverse comparison](Yin_C_A2190_v1.md#locating-the-least-point).
This gives the second part of (1).

Distinguish each step with \(m_i>2\).
By [C2190](Yin_C_A2190_v1.md#the-other-roots) and [C2192](Yin_C_A2192_v1.md#obtaining-the-transfer-and-taking-limits) the root near zero is \(f=a/b\) with \(a,b\in\mathbb Q[x]\) and \(b\) nonvanishing on \(S_i\).
Take
\[
                B_i(x,y)=b(x)y-a(x),\qquad D_i=b(X)Y-a(X).
\]
Since zero is a simple root at \(x=0\) and all the other roots there are positive, the rational factor accounts for all zeros of \(P_i\) in a neighborhood of \((0,0)\).
This is a polynomial factorization near zero, valid also off \(S_i\).
For (2), \(b(X)\) is invertible.
If \(D_i Q_i(t)=0\) then \((Y-f(X))Q_i(t)=0\).
Yet
\[
          E_{H_i}((Y-f(X))^2)
              =(r_2-r_1^2)(X)+(r_1(X)-f(X))^2
\]
is bounded below by a strictly positive constant by the first two by two principal minor in C2190 (2) and compactness.
Its compression to the nonzero \(Q_i(t)\) cannot vanish, a contradiction.

Finally \(m_i=1\) is impossible by C2190, and a tail of \(m_i=2\) is impossible by its [repeated test](Yin_C_A2190_v1.md#the-repeated-test), using the equal-weight obstruction of [C2181](Yin_C_A2181_v1.md#consequences-for-two-divergence-tests).
Hence one can select a finite run with \(k\) distinguished steps.
Use the finite word pattern just obtained from (3).
By the [torsion-free quotient and embedding in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), impose its equalities as relators and take the universal torsion-free quotient.
It is recursively presented and maps onto the original marked group, so all prescribed inequalities persist.
Embedding in the universal finitely presented torsion-free group preserves the computed ranks by right cosets.
This proves the claim without any general rank continuity hypothesis.

## Current assessment

[Selected decision](#decision-reviewed-local-rank-increases)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:15 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Strict rank changes on an entire marked neighborhood and their consequence for both Gram strings and finitely presented integrality. |
| argument | [Argument](#argument) | Ordered polynomial identities, support estimates in rank, stacking, rational root and embedding. |
| dependency | [C2173](Yin_C_A2173_v1.md#decision-reviewed-one-sided-tests) | Joint law for left and right multiplication. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram data and infinite strings. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Spectra accumulating at zero, polynomial relation, separation, distinct roots, variance and the two-point tail. |
| dependency | [C2191](Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Rational coefficients of the conditional moments. |
| dependency | [C2192](Yin_C_A2192_v1.md#decision-reviewed-rational-poles) | Rational coefficients of the distinguished root before specialization to polynomials. |
| dependency | [C2181](Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Exclusion of equal-weight tails via the two-point test. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive torsion-free realization of a finite word pattern and embedding in a fixed finitely presented torsion-free group. |

### Decision reviewed-local-rank-increases

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:18 |
| status | proved |
| reason | The lost dimension at each new constraint stays positive after discarding all spectral mass outside the chosen neighborhoods. The index of a nonintegral rank may depend on the nearby marking. I accept the reviewed finite-list implication. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Strict rank changes on an entire marked neighborhood and their consequence for both Gram strings and finitely presented integrality. |
| argument | [Argument](#argument) | Ordered polynomial identities, support estimates in rank, stacking, rational root and embedding. |
| dependency | [C2173](Yin_C_A2173_v1.md#decision-reviewed-one-sided-tests) | Joint law for left and right multiplication. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram data and infinite strings. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Spectra accumulating at zero, polynomial relation, separation, distinct roots, variance and the two-point tail. |
| dependency | [C2191](Yin_C_A2191_v1.md#decision-reviewed-branch-length) | Rational coefficients of the conditional moments. |
| dependency | [C2192](Yin_C_A2192_v1.md#decision-reviewed-rational-poles) | Rational coefficients of the distinguished root before specialization to polynomials. |
| dependency | [C2181](Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Exclusion of equal-weight tails via the two-point test. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive torsion-free realization of a finite word pattern and embedding in a fixed finitely presented torsion-free group. |
| review | [R2158](../audits/reviews/Yin_R_A2158_v1.md#finding) | The full relation test with uniform gaps, the conditional implication for A0004 and the seven input interfaces. |

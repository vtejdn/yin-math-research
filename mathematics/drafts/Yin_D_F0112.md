---
author: Yin
---

# Endpoints and projected scalar tests on ordered sites

<a id="scope"></a>
## Two auxiliary calculations

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [common inverse on ordered sites](../claims/Yin_C_F0729_v1.md#statement) now gives the finite systems and the recovery on their entire input spaces.
Its [Gaussian source argument](../claims/Yin_C_F0729_v1.md#source) handles arbitrary large coordinates.
The following separate calculations from the working argument remain unreviewed.
They give a lower estimate on a single lifted input and an alternative row test for a projection already fixed before sampling.
Neither is required for the common inverse.

<a id="recovery"></a>
## Output fractions for individually lifted inputs

Use the notation and hypotheses of [the numerical transfer](../claims/Yin_C_F0729_v1.md#transfer) and its [polynomial row spaces](../claims/Yin_C_F0729_v1.md#minimum).
Equation numbers here refer to that construction.

There is a uniform lower bound for the action of the noises on actual lifted inputs.
In (9) the union of intervals with injective \(Z_{(I,p)}\) has ordinary mass at least \(1-(L+1)\gamma>0\), since every \(Y_I\) is injective.
This union can be taken to have a uniform positive lower bound on the least singular values of the specified \(Z_{(I,p)}\), possibly reducing the mass by half.
Indeed a sequence violating this assertion has a subsequence with a fixed system, convergent normalized solutions and convergent masses.
The injectivity of all limiting \(Y_I\) follows using any one realization of this system, since its identities (3) are independent of endpoint locations and weights.
Apply (9) to the limiting solution with each of the masses in the sequence, and use continuity of the finitely many singular values.
The two original stacks have uniformly bounded left inverses on the compact family.
Thus (3) gives for each original column \(x\in E\) and either admissible sign, at all such ordinary output classes,
\[
               \max_j\|B^\sigma_{a,j,J}Y_J x\|\ge c\|x\| .
\]
This covers a fixed positive fraction of output sites for every input position.

For arbitrary inputs in the finite auxiliary spaces one still has joint injectivity.
The \(B^\sigma_{a,j,J}\) over all allowed output classes and signs have zero common kernel on \(V_J\) by (6).
On the observed copy one uses these maps after \(\pi_{(J,o)}\) together with \(T_{(J,o)}\).
Each allowed sign reaches positive output mass at almost every position by the splitting at support extrema.
This does not yield a uniform fraction at an endpoint.
For instance on the left of \(J\), the potentially problematic directions on \(V_J\) are the annihilator of
\[
  \sum_{I_a<J,\,j}R_a A^+_{s_a,j}+\sum_{I_a\ge J,\,j}R_a A^-_{s_a,j}
                           \ \subseteq\ N_J .
\]
If nonzero they are visible only from earlier sites inside \(J\), with output mass at most the distance to the left endpoint.
The corresponding right endpoint uses the opposite order and sign.
This calculation makes no assertion that a particular minimum has nonzero such directions.

<a id="scalar"></a>
## Independent scalar tests after projecting the old equations

Here is a separate exploratory step toward removing the bound on large coordinates.
It applies after [estimate (13) for a fixed projection](../claims/Yin_C_F0700_v1.md#old).
Work on a direct sum of at most \(n\) row spaces of dimension at most \(d\).
Fix an orthogonal projection \(P\) and matrices \(0\le\Phi_i\le C I\) in the individual rows with
\[
                        \sum_i\operatorname{Tr}(P_{ii}\Phi_i)\ge c n
\]
for fixed \(c,C>0\).
For \(K\) a set of rows let \(P_K\) project onto the subspace of \(\operatorname{ran}P\) vanishing on \(K\).
Then \(P-P_K\) is a projection of rank at most \(d|K|\).
Select rows independently with probability \(\delta\), obtaining \(J\).
Independence of membership of \(i\) from \(J\setminus\{i\}\) gives
\[
 \begin{split}
 \mathbb E\sum_{i\in J}
   \operatorname{Tr}\big((P-P_{J\setminus\{i\}})_{ii}\Phi_i\big)
 &=
 \delta\mathbb E\sum_i
   \operatorname{Tr}\big((P-P_{J\setminus\{i\}})_{ii}\Phi_i\big)\\
 &\le C\delta\mathbb E\operatorname{rank}(P-P_J)
 \le Cd\delta^2 n .
 \end{split}
\]
Choose \(0<\delta\le c/(2Cd)\).
Some \(J\) therefore has summed remaining trace at least \(c\delta n/2\).
At least \(c\delta n/(4Cd)\) of its rows satisfy
\(\operatorname{Tr}(A_i\Phi_i)\ge c\delta/4\), where \(A_i:=(P_{J\setminus\{i\}})_{ii}\).
For each such row take \(h_i:=P_{J\setminus\{i\}}e_{i,k}\) for a suitable coordinate unit vector on that row.
One has \(\|h_i\|\le1\), vanishing on every other row of \(J\), and
\[
                  h_i(i)^*\Phi_i h_i(i)\ge(c\delta/4)^2/(Cd^2).
\]
Indeed summing over \(k\) gives \(\operatorname{Tr}(A_i^2\Phi_i)\), at least \(\operatorname{Tr}(A_i\Phi_i)^2/\operatorname{Tr}\Phi_i\) by Cauchy–Schwarz.

For a fresh rectangular sum \(Z\) with independent rows conditional on the fixed data, freeze all its rows outside \(J\).
Each \(h_i^* Z\) now tests only row \(i\) plus a fixed translation.
If \(Z\) depends linearly on unknown fresh column vectors, the translation is also linear in those parameters.
This permits the [independent row argument](../claims/Yin_C_F0700_v1.md#cap) whenever its column count and parameter dimension requirements hold for these scalar tests.

There is no need to assume a norm bound on the matrix of the \(h_i\) jointly to handle a projected residual \(r=PZ\) with \(\|r\|\le\tau\sqrt n\).
At a fixed threshold \(b_0>0\), whenever \(|h_i^* r|>b_0\) subtract the orthogonal projection of the current residual onto the line of \(h_i\).
Each step decreases squared norm by more than \(b_0^2\).
Thus after at most \(\tau^2 n/b_0^2\) steps one obtains
\[
        \left|h_i^* Z-\sum_{k\in K}c_k h_i^*h_k\right|\le b_0
\]
on all the selected good rows, for some set \(K\) of at most this size.
Here \(h_i^*P=h_i^*\) and repeated subtractions along one line can be combined.
These are additional linear translation parameters once \(K\) has been chosen.
The projection and covariance data must still be fixed before the fresh rows are tested, or handled by a separate simultaneous estimate.
This argument alone does not control the choice of old subspaces for unbounded inputs.

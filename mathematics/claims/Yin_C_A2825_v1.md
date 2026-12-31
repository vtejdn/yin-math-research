---
author: Yin
---

# A lower rank bound for sums of tensors and for alternation

In the direct power test of [C96 v1](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) a nonzero alternating tensor must be a unit.
For the finite rank tests in A0006, we also need the implication with errors on the ranks.
The relevant measure of independence is the smallest rank of a scalar combination with a nonzero coefficient vector.

I obtained the estimates on 31 December 2026 UTC for Yin on S49.
The scaling formula of [C1106](Yin_C_A1106_v1.md#optimal-law-and-optimal-projections) applies at the intermediate coordinate of a sum of tensors.
The bound also gives an injection for two rank ultraproducts with both factors varying.

## Statement

Take finite von Neumann algebras \(M,N\) with faithful normal tracial states, their affiliated algebras and the spatial product with product trace.
Use \(r\) for the trace of the range projection, summing on matrix diagonals.
Use products of the coordinate inclusions for tensors of affiliated operators.
Let \(X=(x_1,\ldots,x_m)\) be a row over the first affiliated algebra and \(Y=(y_1,\ldots,y_m)^{\mathsf T}\) a column over the second, with \(m\ge1\).
Set
\[
  \delta(x)=\inf_{0\ne c\in\mathbb C^m}r\left(\sum_i c_i x_i\right),
  \qquad
  \kappa(X)=\inf_{\substack{0\ne e=e^*=e^2\\ e\in M_m(\mathbb C)}}
                    \frac{r(X e)}{\operatorname{rank}_{\mathbb C} e}.
\]
Define \(\delta(y)\) in the same way.
Then
\[
   \boxed{\quad r\left(\sum_i x_i\otimes y_i\right)
                  \ \ge\ \kappa(X) r(Y)
                  \ \ge\ \frac{\delta(x)\delta(y)}{m} .\quad}        \tag{1}
\]
Every statement uses the full affiliated product, without norm hypotheses.

On the \(m\)-fold product of \(M\), let
\[
         A(x)=\sum_{\pi\in S_m}\operatorname{sgn}(\pi)
                     x_{\pi(1)}\otimes\cdots\otimes x_{\pi(m)} .
\]
Then
\[
              \frac{\delta(x)^m}{m!}\le r(A(x))
                        \le 1-(1-\delta(x))^m .                      \tag{2}
\]
The lower bound cannot have a smaller power of \(\delta(x)\) with any positive constant depending only on \(m\).

If \(0\le\epsilon\le1\) and for every nonempty sublist \(x'\) of \(x\) we have
\(\operatorname{dist}(r(A(x')),\mathbb Z)\le\epsilon\), then for every \(c\in\mathbb C^m\),
\[
    \operatorname{dist}\left(r\left(\sum_i c_i x_i\right),\mathbb Z\right)
                           \le m^2\epsilon^{1/m}.                   \tag{3}
\]

Finally, for families \(M_i,N_i\) as above and an ultrafilter \(\omega\), write \(W(M)\) for the ring of families of affiliated operators modulo those with ranks tending to zero along \(\omega\).
Use \(W(N)\) and \(W(M\bar\otimes N)\) likewise, the latter formed from the products at the individual sites.
With \(K=\prod_\omega\mathbb C\) the field using equality on a set in the ultrafilter, the natural map
\[
                W(M)\otimes_K W(N)\longrightarrow W(M\bar\otimes N) \tag{4}
\]
is injective.
The tensor product on the left is algebraic.

## Argument

### Scaling at the intermediate coordinate

Use \(\operatorname{rp}\) and \(\operatorname{lp}\) for the initial and range projections.
For any scalar invertible \(m\)-square matrix \(a\), put
\[
       X'=X a^*,\qquad Y'=(a^*)^{-1}Y,\qquad
       P_a=\operatorname{rp}X',\qquad Q_a=\operatorname{lp}Y' .
\]
Embed these matrices into the product algebra through their respective factors.
Then \(X'Y'=\sum_i x_i\otimes y_i\) has the rank of \(P_a Q_a\).
Indeed \(X'P_a=X'\), \(Q_aY'=Y'\), and \(P_a Q_a=(X')^\dagger (X'Y')(Y')^\dagger\), using relative inverses.
The two factorizations give equality by the product rank bounds.
All these operations commute with the coordinate inclusions by the spectral calculus and polar decomposition on each factor.
In particular, for affiliated tensors the initial projection is the tensor of the initial projections, by taking the product of the coordinate polar decompositions.

Since \(P_a Q_a\) is a contraction, its rank dominates the trace of \(Q_a P_a Q_a\).
Write \(U_a\) for the matrix of the first factor traces of the entries of \(P_a\), and \(V_a\) for the analogous matrix from \(Q_a\).
The trace of \(Q_a P_a Q_a\) is the trace of \(P_a Q_a\).
By the product trace and matrix multiplication this equals
\[
              \operatorname{Tr}_{\mathbb C}(U_a V_a)
                       \ \ge\ \lambda_{\min}(U_a)\, r(Y).           \tag{5}
\]
Both scalar matrices are positive by testing scalar columns, and \(\operatorname{Tr}_{\mathbb C}V_a=r(Y')=r(Y)\).

Apply C1106 (1) with source \(M_m(\mathbb C)\) having normalized trace and target \(M_m(M)\) having sum trace, with their natural inclusion.
The trace factor is \(m\).
Start with \(P=\operatorname{rp}X\).
The range projection of \(aP\) is \(P_a\), since \(X^*\) has the same affiliated image as \(P\).
The trace adjoint sends \(P_a\) to \(m U_a\).
For a scalar projection \(e\) the quantity called \(u(e)\) there is
\(r(eP)=r(eX^*)=r(Xe)\), again by the image equality and adjoints.
Thus at \(t=m\kappa(X)\) the maximum deficit is zero, including the choice \(e=0\).
The cited formula gives
\[
               \inf_a\operatorname{Tr}_{\mathbb C}
                             ((\kappa(X) I-U_a)_+)=0 .
\]
In particular a sequence of the least eigenvalues has lower limit at least \(\kappa(X)\).
Use (5) along this sequence.
For \(e\ne0\) choose a nonzero scalar column in its image.
Applying \(X e\) to that column gives rank at least \(\delta(x)\), so \(\kappa(X)\ge\delta(x)/m\).
Likewise \(r(Y)\ge\delta(y)\) by scalar rows.
This proves (1).

### Alternation

For \(m=1\) formula (2) is equality.
For \(m>1\) expand the alternating tensor along its first factor.
The remaining column in (1) consists, up to signs, of the alternating tensors on the \(m-1\) entries left by each omission.
Its rank is at least that of any one of these entries.
Since deleting entries cannot decrease \(\delta\), induction and (1) give the lower bound in (2).

If \(p\) is the kernel projection of any combination with nonzero coefficient vector, the \(x_i p\) are linearly dependent.
Multilinearity and alternation give \(A(x)p^{\otimes m}=0\).
The trace of this tensor projection is the \(m\)-th power of the kernel trace.
Taking the infimum of the combination ranks gives the upper bound.
For the exponent in the lower bound use \(m\) disjoint indicator functions of equal measure \(h\) in an atomless probability space, with \(0<h\le1/m\).
Then \(\delta(x)=h\), and the \(m!\) summands in \(A(x)\) have disjoint supports of measure \(h^m\) each.
Let \(h\) decrease to zero.

To prove (3), take the current list of size \(j\le m\), starting with the entire list.
If its alternating tensor has rank at least \(1-\epsilon\), the kernel argument gives kernel trace at most \(\epsilon^{1/j}\) for every nontrivial combination.
A zero coefficient vector needs no estimate.
Otherwise the alternating tensor has rank at most \(\epsilon\), so the lower bound in (2) gives
\[
                            \delta\le (j!\epsilon)^{1/j}.
\]
Take a nontrivial combination with rank arbitrarily close to this bound or smaller.
Solving for an entry having nonzero coefficient expresses that entry as a combination of the others up to this rank error.
Inserting the result into the current combination costs no more rank since multiplication by a scalar cannot increase rank.
Continue with the shorter list.
Each error has upper bound \(j\epsilon^{1/m}\) up to arbitrary slack, and the empty list gives zero.
The rank difference is bounded by the rank of the difference, so summing the errors and letting the finite slack tend to zero proves (3).

### The map on ultraproducts

The sequences of vanishing rank form an ideal by the sum and product inequalities.
Coordinate inclusions preserve ranks, have commuting images and agree on the scalar field, giving (4).
For a nonzero tensor use a presentation of minimal length \(m\) as \(\sum x_j\otimes y_j\).
Both lists are linearly independent over \(K\), since a dependence would shorten it by balancing.
For any representatives, the numbers \(\delta\) of the first list at the sites have positive ultralimit.
Otherwise choose coefficient vectors of Euclidean norm one at each site attaining the infimum.
To justify attainment, first right multiply the whole list by the affiliated unit
\((1+\sum_j x_j^* x_j)^{-1/2}\) at that site, giving bounded entries without changing combination ranks.
For bounded entries the combination rank is lower semicontinuous on the unit sphere, as the supremum of the traces of \(\min(1,n|x|)\) on the combinations, \(n\ge1\).
Each trace is continuous by norm continuity of the functional calculus.
Compactness gives the minimum.
Some coordinate of the chosen unit vectors has modulus at least \(1/\sqrt m\) on a set in the ultrafilter.
Their classes give a nonzero coefficient vector over \(K\) witnessing a dependence.
The same reasoning applies to the second list.
Now (1) bounds the rank of the image away from zero on a set in the ultrafilter, proving injectivity.

## Current assessment

[Selected decision](#decision-reviewed-contraction-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:58 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank of a sum of tensors, alternating tensors and their sublists, sharp power at small rank, and injectivity (4). |
| argument | [Argument](#argument) | Scaling a pair of intermediate projections, iteration at the first tensor coordinate, eliminating a small combination and passing to rank ultraproducts. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | The trace deficit formula (1) for the inclusion of the scalar matrix algebra with its normalized trace. |
| support | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation and the kernel tensor on direct powers, extended here to arbitrary finite tracial algebras and quantitative bounds. |

### Decision reviewed-contraction-rank

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:01 |
| status | proved |
| reason | I accept the proof. The factor of the matrix size in the trace adjoint cancels the normalized trace in the deficit formula, and the second range keeps its trace under all coordinate changes. The independent small-support examples establish the power, without optimizing the numerical constant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank of a sum of tensors, alternating tensors and their sublists, sharp power at small rank, and injectivity (4). |
| argument | [Argument](#argument) | Scaling a pair of intermediate projections, iteration at the first tensor coordinate, eliminating a small combination and passing to rank ultraproducts. |
| dependency | [C1106](Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | The trace deficit formula (1) for the inclusion of the scalar matrix algebra with its normalized trace. |
| support | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation and the kernel tensor on direct powers, extended here to arbitrary finite tracial algebras and quantitative bounds. |
| review | [R2814](../audits/reviews/Yin_R_A2814_v1.md#finding) | Independent verification of all four estimates and assertions, with the scaling formula taken as given. |

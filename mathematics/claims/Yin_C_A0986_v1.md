---
author: Yin
---

# Forward and reverse convergence of conditional spectral subspaces

The conditional operations of [C984](Yin_C_A0984_v1.md#statement) can fail the tower identity.
For a fixed positive integrable element their upper spectral projections still converge along either direction of a monotone sequence of coefficient algebras.
At every level with a unique limit optimizer the entire tail of these projections agrees on a subspace of arbitrarily large dimension.

## Statement

### Two monotone limits

Use the hypotheses and notation of [C984](Yin_C_A0984_v1.md#conditional-spectral-projections) for a positive integrable affiliated matrix \(Y\) of size \(n\).
Let \(B_j\), \(j\ge1\), be a monotone sequence of the indicated rank-closed unital star-regular algebras inside \(L^0(M)\).
Set
\[
          B_\infty=\overline{\bigcup_j B_j}^{\,\rm rk}
                      \quad\text{for an increasing sequence},\qquad
          B_\infty=\bigcap_j B_j
                      \quad\text{for a decreasing sequence}.
\]
Use one rank-preserving algebra homomorphism on the largest algebra among these including the limit, and its restrictions.
Abbreviate the operators, levels and values by \(D_j,W^j_t,a_j(t)\), including \(j=\infty\).

1. At every \(t>0\) the optimal values \(a_j(t)\) converge monotonically to \(a_\infty(t)\).
   Except at the countably many possible levels of nonuniqueness in the limit,
   \[
        \bigwedge_{r\ge1}\bigvee_{j\ge r}W_t^j
           =W_t^\infty=
        \bigvee_{r\ge1}\bigwedge_{j\ge r}W_t^j.                     \tag{1}
   \]
   All joins and meets are taken in the full matrix von Neumann algebra over \(M\).
   In particular the level projections converge in rank there.
2. We have
   \[
         \int_0^\infty\operatorname{rk}(W_t^j-W_t^\infty)\,dt\to0,
         \qquad \|D_j-D_\infty\|_1\to0 .                            \tag{2}
   \]
   Also \(D_j\to D_\infty\) almost uniformly.
   Explicitly for every \(\epsilon>0\) there is one projection \(e\) over \(M\) with \({\rm t}(I-e)<\epsilon\) such that all \(D_j e,D_\infty e\) are bounded and
   \(\|(D_j-D_\infty)e\|\to0\).
3. In the scalar case for increasing or decreasing complete sigma fields and nonnegative integrable functions, this gives the ordinary upward and downward convergence theorems for conditional expectation, with the completed generated sigma field or the intersection respectively.

### A bound for the whole range of levels

Let \(B_-,B_+\) be the smallest and largest members of any chain of these algebras containing its two endpoints.
Use a common embedding on \(B_+\).
Assume \({\rm t}(D_+^2)<\infty\), put \(G={\rm t}(D_+^2)-{\rm t}(D_-^2)\), and let
\[
              J_t=\bigvee_B W_t^B,\qquad K_t=\bigwedge_B W_t^B .
\]
Then
\[
        \int_0^\infty
          \big(\dim J_t-\dim K_t\big)\,dt
                                \le 2\sqrt{nG}.                    \tag{3}
\]
Here \(\dim={\rm t}\) on projections, with the summed matrix trace.
The estimate applies also to any tail together with its limiting algebra when the upper endpoint has finite second moment.

## Argument

### Tail joins and meets

The increasing limit algebra is star-regular by rank continuity of relative inverses as in [C417](Yin_C_A0417_v1.md#operations-and-limits).
Every projection over it is approximable in rank by projections at finite stages, by taking the range projections of matrix approximants.
The intersection in the decreasing case has the same closure properties since relative inverses agree in the ambient ring.
By [C932](Yin_C_A0932_v1.md#the-image-lattice) the projection lattices are complete with the ambient joins and meets.

Fix \(t>0\) and put \(F(W)=m_Y(W)-t\dim W\).
It is supermodular and rank continuous by [C984](Yin_C_A0984_v1.md#construction-and-comparison-on-a-trial-subspace).
If \(U\) is from a smaller algebra and \(V\) maximizes in a larger one, then
\[
                    F(U\vee V)\ge F(U),\qquad F(U\wedge V)\ge F(U).
\]
In fact their sum is at least \(F(U)+F(V)\) and each is at most \(F(V)\).
Apply this in ascending order to any finite chain of maximizing projections.
Both the join and the meet have objective at least the starting value.

Write \(J^r=\bigvee_{j\ge r} W_t^j,\ K^r=\bigwedge_{j\ge r} W_t^j\).
In the increasing case \(a_j(t)\uparrow a_\infty(t)\) by the approximation of projections and continuity of \(F\).
The finite calculation on \([r,l]\), followed by \(l\to\infty\), gives
\[
                  F(J^r),F(K^r)\ge a_r(t).
\]
The two limits in (1) belong to \(B_\infty\) and therefore maximize \(F\) there by monotone continuity as \(r\to\infty\).

In the decreasing case \(a_j(t)\) decrease to some \(a\ge a_\infty(t)\).
Use the finite calculation in the order \(l,l-1,\ldots,r\), giving both bounds by \(a_l(t)\) from below.
Thus \(F(J^r),F(K^r)\ge a\) in the limit over \(l\).
Both projections are over \(B_r\), since all terms in that tail are.
Their monotone limits as \(r\to\infty\) belong to every \(B_j\) by discarding finite initial segments.
Hence \(a\le a_\infty(t)\) and both limits again maximize.
Uniqueness gives (1).
The dimension of \(J^r-K^r\) tends to zero at such a level, and the difference of any two projections between these bounds is supported on that projection.
The same is true with the limiting projection since it is also between the bounds.

### Integrated and almost uniform convergence

On bounded intervals use (1) and bounded convergence.
The integrand is measurable, since the rank difference is the sum of dimensions minus twice the meet dimension, each term decreasing.
For \(L>0\) the integral over the remaining tail is bounded above by
\[
               a_j(L)+a_\infty(L)\le 2{\rm t}((Y-LI)_+)
\]
by [C984, (2) and (4)](Yin_C_A0984_v1.md#refinement).
This proves the first assertion of (2).
For bounded truncations, approximate spectral integrals by finite step sums and use
\(\|P-Q\|_1\le\operatorname{rk}(P-Q)\) on projections.
The scalar rank integrals pass to the limit by the monotonicity of the three dimension functions.
The omitted operator tails have trace norms \(a_j(L),a_\infty(L)\), so (2) follows.

For the almost uniform assertion first include \(B_\infty\) in the chain.
The join \(J_L\) of the upper cuts at \(L\) has dimension at most \({\rm t}(Y)/L\), by the ascending finite join argument applied with \(F(U)=m_Y(U)-L\dim U\), since the starting value is nonnegative.
Choose \(L\) so large that this is less than \(\epsilon/2\), avoiding the exceptional levels of (1).
Choose countably many partitions of \([0,L]\) with mesh tending to zero, with all positive nodes outside that exceptional set.
Enumerate their positive nodes \(t_k\), \(k\ge1\).
For each \(k\) choose a starting index \(r(k)\) such that the projection \(J^{r(k)}-K^{r(k)}\) at \(t_k\) has dimension less than \(\epsilon 2^{-k-1}\).
Remove the join of all these differences and \(J_L\), taking \(e\) to be its complement.
Countable subadditivity of dimension gives \({\rm t}(I-e)<\epsilon\).

On \(e\) the bounded truncations at \(L\) agree with the full operators after multiplication on the right, since \(W_L^j e=0\) for every \(j\).
At any fixed partition all its level projections multiplied on the right by \(e\) agree with the corresponding limit projections for sufficiently large \(j\).
The right endpoint sums of these projections with interval lengths approximate the truncated operators in norm to within the mesh by the scalar functional calculus.
Thus the norm limit superior of \((D_j-D_\infty)e\) is at most twice every mesh, proving the assertion.

In the scalar setting use the algebras of all measurable functions of the individual sigma fields modulo null sets.
They are rank closed and star-regular.
At the increasing limit their rank closure contains exactly the projections of the completed generated field.
Indeed these events are approximable in probability of symmetric difference by the increasing union of the event algebras, since the class of events so approximable contains that union and is closed under complementation and countable unions by finite truncation.
Conversely rank limits of projections are measurable there, and so are limits of measurable functions in rank by convergence in measure.
For the decreasing limit, completeness with the ambient null sets gives the projections of the intersection.
Only these projections enter (1) of C984 in the scalar calculation.
Hence the limiting operator is the usual conditional expectation in both cases.
Almost uniform convergence implies almost sure convergence by taking errors tending to zero along a countable list of cuts.

### Whole-chain estimate

For the chain in (3) work on \(B_+\) and abbreviate \(V_t=W_t^{B_+}\).
For either \(Z_t=J_t\) or \(Z_t=K_t\), the same finite calculation in ascending order, starting at \(B_-\), gives
\[
              m_Y(Z_t)-t\dim Z_t\ge a_-(t).
\]
Here take the net of finite subchains including the endpoints and use rank continuity on monotone limits.
By [C984, (3)](Yin_C_A0984_v1.md#conditional-spectral-projections),
\[
  t\dim Z_t+a_-(t)\le\int_0^\infty \dim(Z_t\wedge V_s)\,ds .        \tag{4}
\]
All level families are decreasing.
For any finite rectangle the joint meet dimensions have convergent rectangular sums by the monotone bounds of [C984, (8)](Yin_C_A0984_v1.md#an-estimate-by-one-second-moment).
On larger rectangles the integrals increase, so the two integrations of these nonnegative functions may be interchanged.

Put \(H_R=\int_0^R 2t\dim Z_t\,dt\) and \(L={\rm t}(D_+^2)\).
The integral of the right side of (4) over \(0<t\le R\) is at most \(\sqrt{H_R L}\).
Indeed truncate also \(s\) at \(K\ge R\), set \(Z_t=0\) beyond \(R\) for this estimate, and use the finite grid weights in C984 up to \(K\).
The integral of the joint meet dimension is the moment of \(xy\) for these weights, bounded by the geometric mean of the second moments by Cauchy–Schwarz.
Passing first through the grids and then to infinity in \(K\) gives the bound.
Since \(H_R/2\le\sqrt{H_R L}\), \(H=\lim_R H_R\) is finite.

Integrate (4) using \(2\int_0^\infty a_-(t)\,dt={\rm t}(D_-^2)\) from the spectral formula.
Thus
\[
         H+{\rm t}(D_-^2)
              \le 2\int_0^\infty\int_0^\infty\dim(Z_t\wedge V_s)\,ds\,dt.
\]
Use C984 (8) on the two original families and pass to infinity.
The right side in its parentheses is at most \(H+L-H-{\rm t}(D_-^2)=G\).
It follows that \(\int_0^\infty\operatorname{rk}(Z_t-V_t)\,dt\le\sqrt{nG}\) for either choice.
Since \(K_t\le V_t\le J_t\), adding the two bounds gives (3).

## Current assessment

[Selected decision](#decision-reviewed-two-directions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:32 |
| status | open |
| reason | Test both directions of convergence for the spectral subspaces under refinement or restriction, and bound the whole range of their projections in rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Forward and reverse sequences, convergence of both tail envelopes and almost uniform and integrated convergence, ordinary scalar limits, and the quantitative bound on arbitrary chains with endpoints. |
| argument | [Argument](#argument) | Ascending optimal joins and meets, rank limits of the algebras and projections, large common cuts from grids, and the two-flag second moment calculation on finite rectangles. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Conditional maximization and spectral identities, supermodularity and rank continuity, the trial estimate and the two-flag inequality with grid proof. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank closure, approximation of projections and monotone limits. |
| dependency | [C932](Yin_C_A0932_v1.md#the-image-lattice) | Completeness of the source and image projection lattices with ambient joins and meets. |

### Decision reviewed-two-directions

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:38 |
| status | proved |
| reason | Ascending finite joins and meets retain the lower bound of the first optimum. Their tail limits give the two monotone convergence assertions and common large cuts. The classical comparison identified for attribution in R944 was checked in Knill, Section 3.4. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Forward and reverse sequences, convergence of both tail envelopes and almost uniform and integrated convergence, ordinary scalar limits, and the quantitative bound on arbitrary chains with endpoints. |
| argument | [Argument](#argument) | Ascending optimal joins and meets, rank limits of the algebras and projections, large common cuts from grids, and the two-flag second moment calculation on finite rectangles. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Conditional maximization and spectral identities, supermodularity and rank continuity, the trial estimate and the two-flag inequality with grid proof. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank closure, approximation of projections and monotone limits. |
| dependency | [C932](Yin_C_A0932_v1.md#the-image-lattice) | Completeness of the source and image projection lattices with ambient joins and meets. |
| support | [Kni09](../audits/literature/Kni09/readme.md#yin) | Theorems 3.4.2 and 3.4.4 on Lévy upward and downward convergence, for attribution of the scalar special cases proved directly here. |
| review | [R944](../audits/reviews/Yin_R_A0944_v1.md#finding) | Both limit algebras and tail envelopes, rank and almost uniform convergence, scalar recovery, and the range estimate over chains with endpoints. |

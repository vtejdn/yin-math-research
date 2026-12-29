---
author: Yin
---

# Flows for singular values of networks with feedback

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Each edge contributes the sum of its leading logarithms up to the amount of flow carried.
With feedback one must account for the logarithmic determinant of the internal equations.
At zero external flow this measures the possible gain from circulations.

For a finite planar precedent see [Alekseev, Podkopaeva and Szenes, (3), (6)–(8) and Proposition 2](../audits/literature/APS17/readme.md#yin), comparing logarithmic sums with disjoint paths for separated weights under large scaling.
Here the edge matrices may have continuous singular distributions, arcs may form cycles, and no separation condition is imposed.

## Statement

### Networks

Take a finite directed multigraph with source \(o\) having only outgoing edges, sink \(w\) having only incoming edges, and internal vertices \(1,\ldots,k\).
Loops are allowed at internal vertices.
Take a bounded rectangular matrix \(A_e\) over the group von Neumann algebra of a discrete group \(G\) for each edge \(e\).
Use the regular trace summed on matrix diagonals.
An edge takes its own input coordinates at its tail to its own output coordinates at its head.
Thus, ordering columns by tails and rows by heads, the full coefficient matrix
\[
             K=\begin{pmatrix}A&B\\ C&D\end{pmatrix}
\]
is the direct sum of the \(A_e\) up to row and column permutations.
Use external columns and external rows first.
At internal vertex \(i\) denote the total outgoing input width by \(m_i\), the total incoming output width by \(n_i\), and put \(M=\sum_i m_i,\ N=\sum_i n_i\).
Take all vertex widths that occur in the system positive, padding by unused zero coordinates if needed.

Use the notation of [C2468](Yin_C_A2468_v1.md#statement).
For block diagonal relays \(Y_i\) of size \(m_i\) by \(n_i\) write
\[
     P_Y=I-YD,\qquad T_Y=A+B P_Y^{-1}Y C .
\]
An admissible contraction consists of contractive relays in any finite tracial von Neumann algebra extension preserving the given faithful normal tracial state, with \(P_Y\) invertible in the affiliated algebra and \(\mathcal P(P_Y)>-\infty\).
The trace of the extension is also faithful and normal.
For an acyclic network every contraction is admissible and \(\mathcal P(P_Y)=0\).

Write \(r_e=r(A_e)\), \(f_e=\log\mu_{A_e}\) in decreasing singular order on \(0<t<r_e\).
For a matrix with finite positive logarithm write
\[
            F_s(T)=\int_0^s\log\mu_T(t)\,dt,\qquad
            \mathcal P(T)=F_{r(T)}(T),
\]
taking \(F_0=0\) and \(F_s=-\infty\) beyond positive rank.
The second quantity omits zero.

A flow \(a=(a_e)\) satisfies \(0\le a_e\le r_e\) with equal total in and out at each internal vertex.
Its value \(|a|\) is the amount leaving \(o\), equal to the amount entering \(w\).
Write
\[
   r=\max_a |a|,\qquad
   D(s)=\max_{|a|=s}\sum_e F_{a_e}(A_e)
       \qquad(s\ge0),                                                 \tag{1}
\]
using \(-\infty\) for an empty maximum.
In particular \(D(0)\ge0\), and \(D(0)=0\) for acyclic networks.

### Optimum and fixed choices

For every \(s\ge0\)
\[
 \boxed{
 D(s)\ \le\ \sup_Y\{\mathcal P(P_Y)+F_s(T_Y)\}
        \ \le\ D(s)+M\log2
 }\tag{2}
\]
over admissible contractions.
For an acyclic network the supremum equals \(D(s)\).
Whenever \(D(s)>-\infty\), a choice in a group extension preserving torsion-freeness achieves the lower bound or better.
The choice here may depend on \(s\).

Take now \(H\) and \(V\) of [C2459 v2 (2)](Yin_C_A2459_v2.md#networks-and-two-choices-of-relays) with \(d_i=\lceil\sqrt{m_i}\rceil\).
The first uses different lamp generators for all entries, divided by \(d_i\) at vertex \(i\), and the second is a contraction.
For \(Y=H,V\) simultaneously at all \(s\)
\[
 \begin{split}
   r(T_Y)&=r,\\
   \mathcal P(P_Y)+F_s(T_Y)&=D(s)+O(M+N),\\
   F_s(T_Y)&=D(s)-D(0)+O(M+N).                                      \tag{3}
 \end{split}
\]
Absolute errors in order of appearance are at most \(60(M+N)\) and \(120(M+N)\).
Bounded errors at \(-\infty\) mean simultaneous values \(-\infty\).
For \(H\) with arbitrary positive integer \(d_i\) the same formulas use the modified rewards
\[
      F_{a_e}(A_e)+a_e\log\rho_i,\qquad
      \rho_i=\sqrt{m_i}/d_i \text{ at head }i,\qquad \rho_w=1 .
\]
In particular \(d_i=1\) works with integral relays.
For integral edges the acyclic transfer is then integral, and with cycles the integral bordered matrix of C2459 v2 gives the same determinant class test.

For either fixed choice, the transfer in (3) is of determinant class exactly when **each edge saturated by every maximum flow** is of determinant class.
For edge contractions there is also a formula at every \(u\ge0\), using the unmodified choices of (3).
\[
 \int_0^r\min\{u,\log^-\mu_{T_Y}(t)\}\,dt
   =
   \min_a\left\{u(r-|a|)+
                  \sum_e\int_0^{a_e}\log^-\mu_{A_e}(t)\,dt\right\}
                         +O(M+N),                                    \tag{4}
\]
with absolute error at most \(120(M+N)\).
Use \(\log^- x=\max(0,-\log x)\).
At \(u=\infty\) require \(|a|=r\).
Thus for families of edge contractions with bounded total sizes one tests uniform finiteness by seeking a maximum flow of uniformly bounded total loss on its selected edge intervals.

### Entropy and the limiting allocations

Let \(h(z)=-z\log z-(1-z)\log(1-z)\) on \([0,1]\), with \(0\log0=0\).
Use \(B_s,B_s^+\) from C2468 with all row factors one.
Then \(B_s^+=D(s)\), while
\[
  B_s=\max_{\lambda}
       \sum_e\int_0^{r_e}\left(f_e(t)\lambda_e(t)+
                                   \tfrac12 h(\lambda_e(t))\right)\,dt,       \tag{5}
\]
where the measurable \(0\le\lambda_e\le1\) have masses \(a_e=\int\lambda_e\) forming a flow of value \(s\).
For \(B_s>-\infty\) the allocation in (5) is unique up to null sets.
For **any** sequence \(\phi\) tending to the infimum of C2468 in value, this allocation is the limit in squared integral of
\[
          \lambda_e^\phi(t)=
             \frac{\exp(2(f_e(t)+\phi_i-\phi_j))}
                  {1+\exp(2(f_e(t)+\phi_i-\phi_j))},
                    \qquad e:j\to i,                                \tag{6}
\]
even when no minimizing potential exists.

### Products and sums

For a path the value at \(s\le r\) is the sum of the \(F_s\) on the successive edges.
For parallel branches with a common identity edge of width \(b\) before the split and another of width \(a\) after the merge, take the decreasing rearrangement of the combined singular logarithms of the single edges in the branches, keeping at most \(\min(a,b)\) units.
Its leading integrals give \(D(s)\) up to the resulting rank.
The transfer is a sum of the branch matrices multiplied on both sides by the corresponding relay blocks.

For two successive edges \(A_2,A_1\) meeting in one scalar coordinate and the single origin lamp \(v\) in \(\mathbb Z\wr G\), one has the sharper inequality
\[
  F_s(A_1)+F_s(A_2)-\log2
      \ \le\ F_s(A_1 v A_2)\ \le\ F_s(A_1)+F_s(A_2).                 \tag{7}
\]
It holds also for rectangular edge matrices of the indicated compatible sizes.

## Argument

### Duality on the graph

The edge intervals are compact and \(F_a(A_e)\) is concave and upper semicontinuous in \(0\le a\le r_e\), using the one-sided integral even if the final value is \(-\infty\).
In particular the maxima in (1) exist for feasible values.
The maximum flow equals the minimum cut capacity.
Indeed for a maximum flow use forward moves on edges with unused capacity and backward moves on edges with positive flow.
A path from the source to the sink would permit a positive increase.
The reachable vertices therefore give a cut whose exiting edges are full and entering edges empty.
For our matrix the cuts of [C2468 (1)](Yin_C_A2468_v1.md#matrix-and-logarithms) are precisely these source to sink cuts in the sense that \(K_S\) consists of the edges entering \(S\cup\{w\}\) from its complement, up to permutations and zeros.
Ranks add on that direct sum.
Thus C2459 v2 gives the transfer rank \(r\) for both fixed choices and the upper bound \(r\) for any admissible system.

Write \(c(a)\) for the vector of inflows minus outflows at all vertices except \(o\), and \(\mathbf e_w\) for the sink coordinate vector.
Allow \(a\) to range over the full box of capacities.
For a sum \(J(a)=\sum_e J_e(a_e)\) of upper semicontinuous concave edge rewards, finite at zero and bounded above, we use
\[
  \max_{c(a)=s\mathbf e_w}J(a)
   =\inf_{\phi_o=0}
      \left\{\sum_{e:j\to i}
              \sup_{0\le h\le r_e}(J_e(h)+(\phi_i-\phi_j)h)
                         -s\phi_w\right\}.                            \tag{8}
\]
The right side bounds the left from above.
The set of \((c(a),t)\) with \(t\le J(a)\) is convex and closed by compactness of the box and upper semicontinuity.
For any finite height above the left value, separate the point over \(s\mathbf e_w\) strictly from this set, for instance by the normal from its nearest point.
The coefficient of height toward the point is nonnegative by downward closure and may be made strictly positive by a small increase using the common upper bound.
Normalize that coefficient to one.
The other coefficients give potentials for which the expression on the right lies below the chosen height.
This also works if the left value is \(-\infty\).

Take \(J_e=F_{\cdot}(A_e)\).
The individual supremum in (8) integrates the positive part of \(f_e+\phi_i-\phi_j\) by monotonicity in the singular parameter.
The weighted matrix of C2468 with all row factors one is the direct sum of these scaled edges, so (8) gives \(D(s)=B_s^+\).
Equations (2)–(3) of [C2468](Yin_C_A2468_v1.md#one-weight-per-vertex) prove (3), subtracting the case \(s=0\) for the transfer alone.
Multiplying the edge entering \(i\) by \(\rho_i\) gives the variant for \(H\).
For \(d_i=1\) use the integral matrix and elimination in [C2459 v2 (4)](Yin_C_A2459_v2.md#cuts-and-finiteness), or the finite path expansion in the acyclic case.

For any edge of positive rank its reward is finite strictly short of its rank.
An edge of rank zero contributes zero.
If a bad edge is forced full, \(D(r)=-\infty\).
Otherwise take a maximum flow leaving slack on each bad edge in turn and average these flows.
This leaves slack on all bad edges together, proving \(D(r)>-\infty\).
Finite row shifts do not change this criterion.

For (4), with \(u\) finite the left side is
\[
           ur+L_+(T_Y)-L_+(e^u T_Y),\qquad
           L_+(e^u T_Y)=\sup_{s\ge0}\{us+F_s(T_Y)\}.
\]
Apply the second line of (3) at both scales.
The two charges for \(P_Y\) cancel.
For edge contractions the maximum reward over all flows is zero at zero flow and each negative reward is the indicated loss.
This proves (4).
As \(u\to\infty\) the minimum tends to the one at full flow by compactness and lower semicontinuity.
Indeed along any sequence with bounded values the minimizing flows have values tending to \(r\), and a limit point has loss at most the lower limit along a subsequence realizing it.
This proves the uniform criterion too.

### Smooth rewards

For an edge of positive rank use the reward at mass \(a_e\) given by maximizing its term of (5).
For a real shift \(v\), maximizing pointwise over \(0\le z\le1\) gives
\[
     \max_z \{(f_e+v)z+\tfrac12 h(z)\}
                  =\tfrac12\log(1+e^{2(f_e+v)}).
\]
The maximizing fraction is (6) with \(v=\phi_i-\phi_j\).
Its integral is continuous strictly increasing from zero to \(r_e\).
Thus for each interior mass the corresponding shift achieves the constrained maximum of the integral after subtracting \(v a_e\).
The resulting reward is the infimum over \(v\) of the shifted integral on the right minus \(v a_e\).
This formula includes zero and full mass by sending \(v\) to \(-\infty\) and \(+\infty\), respectively.
At the latter endpoint the integrand after subtraction of \(v\) decreases to \(f_e\) from a bounded upper value, allowing \(-\infty\).
The reward is therefore concave and upper semicontinuous.
Rank zero is immediate.

Using these rewards in (8) gives (5) since \(g\) adds on direct sums.
At finite optimum strict concavity gives uniqueness of the allocation.
For the optimizer, the pointwise deficit relative to the maximizer at any \(\phi\) is at least \(|\lambda_e-\lambda_e^\phi|^2\), since \((h/2)''\le-2\) in the interior, extending the inequality by continuity.
Summing and integrating gives total deficit \(b_s(\phi)-B_s\) by flow conservation.
This proves the convergence assertion.

### An upper bound for any contraction

We prove (2) separately to avoid any dependence of its constants on the lamp estimates.
For a map between equivalent projections write \(\mathcal L\) for the full determinant logarithm, equal to \(-\infty\) in the presence of a kernel on the source.
Use additivity on compositions of maps with finite positive logarithm by polar identification and [Haagerup and Schultz, Propositions 2.5 and 2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), with the original trace restored in the corner.
For the block eliminations the shears and their inverses have finite positive logarithm by the same ring property, and determinant logarithm zero by conjugacy to their inverse.
See [C675 on subspaces](Yin_C_A0675_v1.md#maps-between-subspaces) and the [elimination in C2459 v2](Yin_C_A2459_v2.md#passing-the-logarithmic-tests-through-the-cuts).

Suppose \(F_s(T_Y)>-\infty\) for an admissible contraction.
Select leading input and output projections \(p,q\) of trace \(s\) for \(T_Y\), using its polar part and splitting a tie by an independent central circle if necessary.
Then \(\mathcal L(qT_Y p)=F_s(T_Y)\).
For the matrix between \(p\oplus I_M\) and \(q\oplus I_M\)
\[
      U=\begin{pmatrix}qAp&qB\\ -YCp&I-YD\end{pmatrix}
\]
elimination of \(P_Y\) shows
\[
                        \mathcal L(U)=\mathcal P(P_Y)+F_s(T_Y).
\]
Here \(L_+(P_Y^{-1})<\infty\) by admissibility.
The same identity with \(\mathcal L(qT_Yp)\) in place of \(F_s\) holds for any equivalent projections \(p,q\) of trace \(s\).
In general that term is at most \(F_s(T_Y)\) by contraction on either side.

Scale \(U\) by multiplying each output block by \(e^{\phi_i}\) and each input block by \(e^{-\phi_j}\), with \(\phi_o=0\).
The full logarithm increases by \(s\phi_w\).
The scaled matrix is \(Z+ij^*\) where \(i,j\) are the inclusions of the \(M\) internal coordinates into target and source and \(Z\) is the corresponding compression of \(\operatorname{diag}(I,-Y)K(\phi)\).
Here \(K(\phi)\) uses unit row factors.
Thus \(L_+(Z)\le L_+(K(\phi))\).

The product \([\,I\ \ i\,][Z\ \ j^*]^{\mathsf{col}}\), with the second factor stacking \(Z\) over \(j^*\), has positive logarithm at most \(L_+(Z)+M\log2\).
Indeed the first factor costs \(M\log2/2\), and for the second
\[
            Z^*Z+jj^*\le W+jj^*,\qquad W=\max(I,Z^*Z).
\]
The right side dominates the identity and its half trace logarithm is at most \(L_+(Z)+M\log2/2\) by factoring out \(W^{1/2}\).
The added positive contraction after this congruence has rank at most \(M\).
Use [C2452 (7)](Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) to add the two costs.
This argument uses only finite tracial operations as in C2459 v2.
Subtract \(s\phi_w\) and take the infimum, proving the upper bound in (2).

For an acyclic network, process the vertices in a topological order, with the source first and sink last.
After applying the edge maps from the source, keep the direct sum of the spaces on the edges crossing to unprocessed vertices.
Processing a vertex acts by its contraction on the incoming spaces and then by its outgoing edge matrices, leaving the other spaces unchanged.
Any padding by unused coordinates is implemented by zero insertion or restriction.
This realizes \(T_Y\).
With the scaled edge matrices the result is \(e^{\phi_w}T_Y\), since all intermediate factors cancel along every path.
Positive logarithms are subadditive under composition and additive under direct sum.
Therefore
\[
           F_s(T_Y)+s\phi_w\le L_+(e^{\phi_w}T_Y)
                                  \le L_+(K(\phi)).
\]
Taking the infimum gives the asserted sharper upper bound.

### Realizing a flow

Take a maximizing flow in (1) with finite reward.
For each edge select its initial and final leading projections of trace \(a_e\), using its polar map.
An independent central infinite cyclic factor in the base suffices to split ties.
Write \(p,q\) for the corresponding sums at the external input and output and \(P_i,Q_i\) for the sums on outgoing inputs and incoming outputs at \(i\).
Flow conservation gives \(\mathrm t P_i=\mathrm t Q_i\).
Put \(P=\bigoplus_i P_i\), \(Q=\bigoplus_i Q_i\).

We can choose a block diagonal partial isometry \(J\) from \(Q\) onto \(P\) in a further group extension preserving torsion-freeness.
Indeed, for two projections of equal trace the compression of a fresh lamp matrix between them has rank that trace by [C2459 v2 (3)](Yin_C_A2459_v2.md#cuts-and-finiteness), using a single relay with \(A=D=0\), \(B,C\) the two projections.
The two cuts have the indicated ranks.
Its polar part gives the desired equivalence.
Do this for all vertices.
Also \(p,q\) are equivalent by the same reasoning.

Use \(Y=zJ\) with an additional independent central circle \(z\).
The full logarithm of \(I-zJD\) is nonnegative by the circle mean inequality at zero in [C2459 v2](Yin_C_A2459_v2.md#logarithms-and-the-denominator), so the choice is admissible.
Form the bordered compression \(U\) above on these \(p,q\).
The complementary internal coordinates \(I-P\) have just their identity in the corresponding output rows.
In the remaining block between \(p\oplus P\) and \(q\oplus P\), multiply the internal output by \(-\bar z\).
The result is
\[
             \begin{pmatrix}qAp&qBP\\ JCp&JDP\end{pmatrix}
                           -\bar z\begin{pmatrix}0&0\\0&P\end{pmatrix}.
\]
The constant matrix is the direct sum of the selected edge maps followed by the partial isometry on internal outputs, in the chosen coordinates.
Its full logarithm equals \(D(s)\).
The circle mean of the full logarithm is at least this constant-term value.
Indeed identify the equivalent projections, use the same subharmonic comparison with a positive scalar regularizer as for the denominator, and decrease the regularizer to zero.
This version uses no invertibility bound on the constant term.
The identity block adds zero, by eliminating the off-diagonal entries using that identity.
Thus \(\mathcal L(U)\ge D(s)\), giving the lower bound in (2) by the compression comparison.

The additive term in the upper bound of (2) is sharp in general.
Take one internal vertex with an identity loop of size \(M\), no other nonzero edges and relay \(-I_M\).
At \(s=0\) the reward is zero and the denominator is \(2I_M\).

### The path and parallel formulas

Flow on a path has the prescribed value on each edge.
In the parallel case the identity edges contribute zero and require \(s\le\min(a,b)\).
The best division among branches uses the largest \(s\) units in their union, since a common threshold selects a leading segment in each, splitting ties as needed.
At the entire combined rank use all intervals.
This proves the descriptions after (6).

In (7) the acyclic upper bound applies directly.
When the right side is finite, select leading projections of trace \(s\) on both edges.
Use a central factor of the **base group** for splitting before taking the wreath product.
The original group with its lamps embeds in that larger wreath product with its trace unchanged, as in [C2452](Yin_C_A2452_v1.md#one-row).
The middle projections \(p_1,q_2\), initial for \(A_1\) and final for \(A_2\), are scalar.
By [C2449 (4)](Yin_C_A2449_v1.md#two-projections), \(p_1 v q_2\) has rank \(s\) and full logarithm at least \(-\log2\) on those spaces.
Compressing the outer ends to the two selected spaces gives the product of the selected edge maps and this middle map.
Adding their full logarithms and using the upper bound on the compressed integral by the original leading integral proves (7).

## Current assessment

[Selected decision](#decision-reviewed-singular-flows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:11 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Flow comparison, sharp feedback allowance, universal relays, losses, entropy and limits, path and parallel operations. |
| argument | [Argument](#argument) | Flow duality, partial isometries, upper and lower bounds on the compressed border, and scalar lamp reduction. |
| dependency | [C2468](Yin_C_A2468_v1.md#decision-reviewed-trace-balance) | Comparison with scalar potentials and the two objectives. |
| dependency | [C2459 v2](Yin_C_A2459_v2.md#decision-reviewed-network-cuts) | Transfer rank, positive logarithms, integral border, circle mean, elimination and realization of equal traces by a fresh relay. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Positive logarithms of products, splitting at a tie before adjoining lamps. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Working in equivalent corners and additivity on triangular maps. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 on the logarithmic ring and multiplicativity, including zero determinant. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Single lamp between two scalar projections. |
| support | [APS17](../audits/literature/APS17/readme.md#yin) | Planar precedent for comparing weights of disjoint paths and leading integrals. |

### Decision reviewed-singular-flows

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:22 |
| status | proved |
| reason | The block weights separate on the edges. Routing the leading subspaces and taking a circle mean give the lower bound even with cycles. R2441 verifies the proof. I checked the requested attribution in Ford and Fulkerson and the directed version in Gale. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Flow comparison, sharp feedback allowance, universal relays, losses, entropy and limits, path and parallel operations. |
| argument | [Argument](#argument) | Flow duality, partial isometries, upper and lower bounds on the compressed border, and scalar lamp reduction. |
| dependency | [C2468](Yin_C_A2468_v1.md#decision-reviewed-trace-balance) | Comparison with scalar potentials and the two objectives. |
| dependency | [C2459 v2](Yin_C_A2459_v2.md#decision-reviewed-network-cuts) | Transfer rank, positive logarithms, integral border, circle mean, elimination and realization of equal traces by a fresh relay. |
| dependency | [C2452](Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Positive logarithms of products, splitting at a tie before adjoining lamps. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Working in equivalent corners and additivity on triangular maps. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 on the logarithmic ring and multiplicativity, including zero determinant. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Single lamp between two scalar projections. |
| support | [APS17](../audits/literature/APS17/readme.md#yin) | Planar precedent for comparing weights of disjoint paths and leading integrals. |
| support | [Ford and Fulkerson](../audits/literature/FF56/readme.md#yin) | Theorem 1 on p. 400 for undirected chains, proved here in the directed formulation. |
| support | [Gale](../audits/literature/Gal57/readme.md#yin) | Minimum Cut Theorem on pp. 1076–1077 for separate capacities on ordered pairs, equivalent for the maximum flow value by summing parallel capacities and cancelling opposite flows. |
| review | [R2441](../audits/reviews/Yin_R_A2441_v1.md#finding) | Independent inspection of the full statement and argument at the initial decision, including use of the stated interfaces. The source attribution requested there is recorded at this decision. |

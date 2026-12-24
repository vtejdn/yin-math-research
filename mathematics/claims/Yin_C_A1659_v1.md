---
author: Yin
---
# An exact variational formula for nullity after Bernoulli compression on a free product

The nullity function of a free sum can be computed from the two individual nullity functions by convex conjugation and a maximum on the unit interval.
The maximum selects the dimension even when the branch probability equations have several solutions.
To prove the lower bound one must distinguish two ways a column can depend on the others.
The two probabilities are the two one-sided derivatives of the nullity function.

I developed this formula for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The upper bound uses the [two branch trace identity](Yin_C_A1658_v1.md#statement).
For the opposite bound I construct stationary binary variables on both ends of each edge of a tree, prescribing their probability on each side.

## Statement

For a projection \(P\) in the group von Neumann algebra of a countable group use
\[
             f_P(x)=\mathrm t(D_x\wedge(1-P)),\qquad
             f_P^*(u)=\max_{0\le x\le1}(xu-f_P(x))
\]
with independent Bernoulli sites \(D_x\) of probability \(x\) and expected trace as in [C1657](Yin_C_A1657_v1.md#statement).
Write \(h_P(x)\) for the probability that the projected root column lies in the closed span of the other selected columns.
Let \(e_P(x)\) be the probability that a square summable vector in the kernel of \(P\), supported on the root and the other selected sites, has root coordinate one.
For \(0<x<1\),
\[
                     f'_{P,-}(x)=e_P(x),\qquad
                     f'_{P,+}(x)=h_P(x).                           \tag{1}
\]
The right derivative identity also holds at zero and the left derivative identity at one.

On \(G=H_1*H_2\) take \(R_1,R_2\) to be the nonzero support projections of the two operators from the factors in [C1658](Yin_C_A1658_v1.md#statement).
Use \(R=R_1\vee R_2\) for the support of their sum on \(G\).
Put \(f_i=f_{R_i}\) on the factors, and \(f=f_R\) on the free product.
For every \(q\in[0,1]\),
\[
      \boxed{\quad f(q)=\max_{0\le v\le1}\{f_1(qv)-f_2^*(v)\}
                       =\max_{0\le u\le1}\{f_2(qu)-f_1^*(u)\}.\quad} \tag{2}
\]
In particular the whole curve is determined by the two individual curves.
At \(q=1\) this gives \(f(1)=(1-\tau_1(R_1)-\tau_2(R_2))_+\).
No approximation of the groups is required.

## Argument

### Both derivatives

The zero projection satisfies (1) directly.
For positive trace use [C1657 (1)](Yin_C_A1657_v1.md#statement), which places \(h_P(x)\) between the one-sided derivatives in the interior.
It is right continuous at every \(x<1\).
Indeed couple \(D_{x_l}\) for \(x_l\downarrow x\) using uniform marks.
The range projections of \(P D_{x_l}\) decrease to the range projection of \(P D_x\) almost surely, by the rank continuity of C1657, inclusion and faithfulness.
Condition on omission of the root at \(x_1<1\), dropping any initial parameters equal to one.
The probabilities of the closed span events now concern exactly the other sites, which remain independent.
Those events decrease to the event at \(x\) by the convergence of the projections.
This proves right continuity.
For a convex function the slopes of supporting lines at strictly larger arguments converge to the right derivative as the arguments decrease to the point, by bounding them between secant slopes.
This gives the second equality in (1), including zero.

For the other side, polar decomposition of \(P D_x\) identifies the kernel and cokernel dimensions on its indicated domain \(D_x\) and target \(P\).
Their difference gives
\[
                        f_P(x)-f_{1-P}(1-x)=x-\tau(P).
\]
Also \(e_P(x)=1-h_{1-P}(1-x)\).
Indeed the required kernel vector is a vector in \(1-P\) orthogonal to the projected coordinates of the omitted sites other than the root, with nonzero pairing against the projected root.
Such a vector exists exactly when the projected root for \(1-P\) is outside the indicated closed span, by taking a residual and rescaling.
The left derivative identity follows, including at one.

### Selecting supporting slopes

For \(0<q<1\), the kernel of the compressed sum in [C1658](Yin_C_A1658_v1.md#statement) is exactly the intersection of the selected space with \(1-R\), by positivity.
Thus its identity (2) and the supporting line in C1657 give
\[
                         f(q)\le\max_v(f_1(qv)-f_2^*(v)).
\]
Choose a maximizing \(v\), which exists by continuity.
For a convex function \(g\) on the unit interval write \(\partial g(x)\) for its supporting slopes at \(x\) restricted to \([0,1]\).
Choose any \(u\in\partial f_1(qv)\).
Maximality and the supporting inequality imply for every \(w\in[0,1]\)
\[
                 f_2^*(w)\ge f_2^*(v)+qu(w-v).
\]
Taking the supremum of \(quw-f_2^*(w)\) thus gives \(quv-f_2^*(v)=f_2(qu)\).
The last equality uses the existence of a supporting slope in \([0,1]\) at \(qu\) by C1657.
In particular
\[
           u\in\partial f_1(qv),\qquad v\in\partial f_2(qu),\qquad
           f_1(qv)-f_2^*(v)=f_1(qv)+f_2(qu)-quv.                   \tag{3}
\]

### A simultaneous choice on the coset tree

Write \(u_1=u,\ u_2=v\).
On the edge sites take independent bits \(Y_g\) of probability \(q\).
We construct a joint stationary law with two more bits \(M_{g,i}\) on the ends \(H_i g\) of each edge.
At a vertex \(C\) of type \(i\) the incoming bits on its incident edges are \(M_{b,j}\), \(b\in C,\ j=3-i\).
They must be independent of one another with parameter \(u_j\), independent also of all the \(Y_b\) on this coset.
Write \(D_i(b)=Y_b M_{b,j}\).
The outgoing bit \(M_{g,i}\) must be one whenever an exact square summable kernel vector for \(R_i\) on the coset, supported on \(g\) and on the other sites with \(D_i(b)=1\), has coordinate one at \(g\).
This event uses only inputs on the other edges.
It is measurable by the dual closed span characterization above.

Use this event as a rule at each incident edge, with output one also on a suitable independent fraction of the complement.
Specifically, under the stated input law the event has probability \(e_{R_i}(q u_j)\le u_i\) by (1) and (3), with \(e_{R_i}(0)=0\) since \(R_i\ne0\).
If this probability is \(e<1\), use a fresh independent coin of probability \((u_i-e)/(1-e)\) on the complement, otherwise always output one.
The resulting output has probability \(u_i\).
Its rule ignores its own entering bit and the bit \(Y_g\).

For completeness take any finite connected set of vertices of the coset tree.
On all incident edges take independent \(Y\) bits, and on edges from outside prescribe independent incoming bits with their stated distributions, independent of \(Y\) and the extra coins.
Take the coins independently on the inside ends.
The rules determine all outgoing bits from these vertices.
For each direction the recursion only uses the part behind that direction, and there are no cycles.
The boundary edges may be countably infinite, but only finitely many internal vertices are used.
At each vertex the incoming variables use disjoint branches, are independent with the stated distributions by induction and ignore the incident \(Y\) bits.

Deleting an outside leaf of this finite vertex set leaves exactly the same prescribed law on the smaller set.
The message from that leaf into the smaller set has the required probability and uses only discarded inputs and coins, independently of the shared edge bit and all remaining inputs.
Leaf removal gives consistency.
These laws therefore define a joint law on the countable set of bits, for example by successively sampling an enumeration using the consistent finite conditional probabilities.
It is stationary because the laws on finite connected sets are carried into one another by the right translations.
The required rules hold simultaneously almost surely, since the incident variables at a vertex have their prescribed joint law, including all countably many when its degree is infinite.
In particular \(M_{g,1},M_{g,2},Y_g\) are independent at a single edge by using its two endpoints in the construction.

### Retaining the exact kernels

Let \(S\) have indicator \(Y_g M_{g,1}M_{g,2}\).
Then \(\mathrm t(S)=quv\).
On each coset of type \(i\) every vector in \(\ker R_i\) supported on \(D_i\) is supported on \(S\).
Indeed each nonzero coordinate can be scaled to one in such a relation, forcing the corresponding outgoing bit to be one.
The reverse inclusion of these kernel spaces follows from \(S\le D_i\).
The trace of the space of vectors supported on \(S\) in \(\ker R_i\) on the whole group is therefore \(f_i(q u_j)\), by the independent marginal on that coset and the orthogonal sum over the cosets.
Intersect these two spaces inside \(S\).
The dimension is at least \(f_1(qv)+f_2(qu)-quv\) by the dimension formula for projections.
The intersection lies in the kernel of \(R\) on \(Y\), giving the desired lower bound by (3).

Interchanging factors gives both maxima.
Continuity in \(q\) follows on the right from the common Lipschitz bound in C1657 and on the left from the same result for \(R\).
This gives (2) at the endpoints.
If \(p_i=\tau_i(R_i)\) equals one for either factor the sum has full support.
Otherwise C1657 bounds \(f(1)\) above by
\[
                        \max_v\{\Phi_{p_1}(v)-\Phi_{1-p_2}(v)\}.
\]
The derivative \(1-(1-v)^{(1-p)/p}\) of \(\Phi_p\) is nonincreasing in \(p\).
Thus the difference has constant weak sign of its derivative and the maximum is \((1-p_1-p_2)_+\) by the two endpoint values.
The dimension bound on the intersection of \(1-R_i\) gives the reverse inequality.

## Current assessment

[Selected decision](#decision-reviewed-free-sum-nullity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:50 |
| status | open |
| reason | The derivative identities, the infinite branching construction and the equality in the extremum await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two one-sided derivative identities for sampled nullity and an exact variational formula for the entire curve of a free sum, including endpoint ranks. |
| argument | [Argument](#argument) | Use complementarity and continuity from above, choose supporting slopes at a maximizer, construct consistent laws on finite subtrees and intersect the kernels on their common sites. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Rank continuity, supporting lines, convex conjugates and the bound at full sampling. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Two branch trace identity giving the variational upper bound. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Traces and dimension comparisons for jointly stationary random spaces. |

### Decision reviewed-free-sum-nullity

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:53 |
| status | proved |
| reason | I accept the proof after independent inspection of both one-sided derivatives, the construction on an infinite tree, the preservation of the actual kernels and the endpoint calculation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two one-sided derivative identities for sampled nullity and an exact variational formula for the entire curve of a free sum, including endpoint ranks. |
| argument | [Argument](#argument) | Use complementarity and continuity from above, choose supporting slopes at a maximizer, construct consistent laws on finite subtrees and intersect the kernels on their common sites. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Rank continuity, supporting lines, convex conjugates and the bound at full sampling. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Two branch trace identity giving the variational upper bound. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Traces and dimension comparisons for jointly stationary random spaces. |
| review | [R1619](../audits/reviews/Yin_R_A1619_v1.md#finding) | The full proof of the variational identity including both one-sided dependencies, infinite incident sets and the boundary cases. |

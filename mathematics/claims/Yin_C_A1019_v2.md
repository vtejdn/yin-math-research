---
author: Yin
---

# Distance to ranks realized by normal operators

A normal substitution removes all chains of length greater than one.
A prescribed spectral set can also prohibit some of the roots or force several polynomials to compete for the same part of the trace.
We calculate the least possible uniform change of rank and show that it is attained.
The calculation only uses conditional probabilities and four suprema over subsets of the polynomial list.

## Statement

### Four values from the root events

Use the rings \(E,Z,S\), finite algebras \(N,\ C\subseteq D=Z(N)\), trace \(\tau\), nonempty Borel set \(B\) and normal realizations of [C1018](Yin_C_A1018_v2.md#admissible-spectral-values).
In the Laurent case \(B\subseteq\mathbb C^\times\).
Let \(\mathcal R_B\) be the ranks obtained by these realizations.
For any two rank extensions use the distance
\[
            d(\sigma,\rho)=\sup_{b',b\ge1,\ P\in M_{b',b}(S)}
                          \frac{|\sigma(P)-\rho(P)|}{\min(b',b)} .
\]
This is also the supremum of absolute differences on individual central polynomials by [C1017](Yin_C_A1017_v1.md#distances).

Take an arbitrary normalized Sylvester rank \(\sigma\) extending the fixed tracial base rank.
Use its [weights](Yin_C_A1016_v1.md#parameters-and-representation) \(w_{i,j}\) for the labels \((c_i,f_i)_{i\in I}\).
Define
\[
       W_i=\sum_{j\ge1} w_{i,j},\qquad
       U_i=\sum_{j\ge1}\frac{w_{i,j}}{j},\qquad
                    m=\tau\!\left(\sum_i W_i\right).
\]
Thus \(W_i,U_i\) are the terminal kernel density and the first kernel density for \(f_i\).
Take the root events \(a_i\) and \(a_\infty\) of C1018.
For \(H=U\) or \(W\) and \(\epsilon=0,1\), set \(h_i=H_i\) on \(I\) and \(h_\infty=\epsilon I_N\).
Put
\[
  R(H,\epsilon)=\tau\left(\sum_i h_i-
        \sup_{J\ {\rm finite}}\left[
                  \sum_{i\in J}h_i-E_C\!\left(\bigvee_{i\in J}a_i\right)
                                \right]\right).                    \tag{1}
\]
Here the sum and the finite subsets in (1) use \(I\cup\{\infty\}\), including the empty subset in the supremum.
The supremum is taken in \(C\) **before** the trace.

### Minimum distance

For a competing rank \(\rho\in\mathcal R_B\), define \(d_+(\rho)\) and \(d_-(\rho)\) by replacing the absolute difference in \(d\) respectively with \(\rho(P)-\sigma(P)\) and \(\sigma(P)-\rho(P)\).
For any \(\alpha,\beta\ge0\), there exists a **single** \(\rho\in\mathcal R_B\) with \(d_+(\rho)\le\alpha,\ d_-(\rho)\le\beta\) if and only if
\[
  \begin{split}
    \alpha&\ge m-R(W,0),\\
    \beta&\ge 1-R(U,1),\\
    \alpha+\beta&\ge m+1-R(U,0)-R(W,1).
  \end{split}                                                       \tag{T}
\]
In particular the following equality holds in both polynomial conventions.
\[
 \boxed{
 \min_{\rho\in\mathcal R_B} d(\sigma,\rho)=
  \max\left\{
       m-R(W,0),\quad 1-R(U,1),\quad
         \frac{m+1-R(U,0)-R(W,1)}{2}
       \right\}.}                                                 \tag{2}
\]
If \(B\) carries a probability without point masses, this simplifies to
\[
                    \max\{m-R(W,0),\ (m-R(U,0))/2\}.               \tag{3}
\]
For \(B=\mathbb C\), or \(\mathbb C^\times\) in the Laurent case, the answer is
\[
                            \frac12\sum_{i,j}
                                   (1-1/j)\tau(w_{i,j}).            \tag{4}
\]
For the [two-polynomial example of C1018](Yin_C_A1018_v2.md#two-polynomials-competing-on-one-event), the distance to unitary realizations is \(1/2\).

## Argument

### Allocations with upper bounds

For a finite or countable list of events \(a_i\) in \(D\) with nonnegative bounds \(h_i\in C\) of bounded sum, use the inequalities
\[
                0\le x_i\le h_i,\qquad
                \sum_{i\in J} x_i\le
                        g(J)=E_C\!\left(\bigvee_{i\in J}a_i\right)
                            \quad(J\text{ finite}).                 \tag{5}
\]
An allocation refers to variables \(x_i\) in \(C\) satisfying (5).
By [C1018, (3)](Yin_C_A1018_v2.md#allocating-the-trace), retaining the bounds \(x_i\le h_i\), this is equivalent to an allocation upstairs in \(D\) with \(0\le q_i\le a_i,\ \sum_i q_i\le I_N,\ E_C(q_i)=x_i\).
The largest possible \(\tau(\sum_i x_i)\) is the value of the expression on the right of (1) for these data.
Moreover if several sublists form a nested finite chain, one can attain all their respective maxima at once using a single allocation on the whole list.

For the finite pointwise calculation see [Bach, Proposition B.4](../audits/literature/Bac13/Yin_U001.md#coordinate-upper-bounds) and [the greedy comparison of Proposition 3.2](../audits/literature/Bac13/Yin_U001.md#bac13-u001).
We give the conditional argument including the passage to countably many labels.
For finite lists all decisions can be made by finitely many maxima and minima in the abelian algebra, so work pointwise.
The function \(g\) is nondecreasing, vanishes at the empty set and is submodular.
Indeed the intersection of two event unions contains the union indexed by the common indices.
Take expectations in the union and intersection identity to obtain
\[
                        g(J)+g(K)\ge g(J\cup K)+g(J\cap K).
\]
Start at zero, increasing each coordinate once as far as possible in an order respecting the nested sublists.
The upper increment at \(i\) is the minimum of its remaining bound and the slacks of the sets containing \(i\).
At each prefix, the inequalities on sets outside it impose no further restrictions while all the outside variables are zero.
Every coordinate in the prefix below its bound belongs to a tight subset of that prefix.
A set which blocked its increase stays tight since no variable decreases, and intersection with the prefix preserves tightness by monotonicity.
The union of two tight sets is tight by submodularity.
Thus for the union \(J\) of the tight sets in the prefix \(P\), the attained total there is
\[
                           g(J)+\sum_{i\in P\setminus J} h_i .
\]
Every such expression with \(J\subseteq P\) is an upper bound.
Taking the minimum gives exactly the pointwise expression in (1) for that prefix.
Subsequent increases do not change this total.

For countably many coordinates, exhaust the list by finite sets and use the intersections with the nested sublists in each finite argument.
Extend the resulting allocations by zero.
Each agrees with the finite constraints also on the whole list by monotonicity.
Use a weak-star cluster point in the product of the intervals.
It satisfies (5), and for each sublist the trace of the sum converges to the trace at the cluster point along the chosen subnet by the uniform tail bound \(\sum_{\rm tail}\tau(h_i)\to0\).
The finite totals tend to the indicated value since both the partial sums and the finite maxima of the deficits increase to their respective limits.
This proves the claims for countable lists.

One may split a bound into two bounds on two copies of the same event.
Their sum in any allocation satisfies the old inequalities, and any old allocation can be divided between the copies, filling the first up to its bound before using the second.
Indeed each new subset inequality follows by enlarging to all copies of the same indices.
Hence this splitting leaves the maximum unchanged.

### Two rewards for a normal realization

For any competing \(\rho\in\mathcal R_B\), let \(y_i\) be its kernel density on \(f_i\) at length one and let \(y_\infty\) be its generic weight.
The \(y_i\) may leave some other finite labels of \(\rho\) unlisted.
All powers give the same density for a normal variable by [C1018](Yin_C_A1018_v2.md#necessity).
Use the two real numbers
\[
           A=\tau\left(\sum_i\min(y_i,W_i)\right),\qquad
           H=\tau\left(y_\infty+\sum_i\min(y_i,U_i)\right),
\]
where the sums use just the finite labels in \(I\).
By [C1017, (1)](Yin_C_A1017_v1.md#distances),
\[
                         d(\sigma,\rho)=\max\{m-A,\ 1-H\}.          \tag{6}
\]
Indeed the largest positive difference between the kernel densities of \(\sigma\) and \(\rho\) at the powers of \(f_i\) is \((W_i-y_i)_+\), since the former increase to \(W_i\).
In reverse order the largest difference is \((y_i-U_i)_+\).
All the finite mass of \(\rho\) on unlisted parts contributes to this reverse difference.
Using a common list on the equality cuts as in [C1016](Yin_C_A1016_v1.md#convex-structure), the unlisted mass is \(I_N-y_\infty-\sum_i y_i\), giving (6).

The possible rewards satisfy
\[
 \begin{split}
       A &\le a:= R(W,0),\\
       H &\le b:= R(U,1),\\
       A+H &\le s:= R(U,0)+R(W,1).
 \end{split}                                                       \tag{7}
\]
For each inequality use (5) with the actual weights cut down by the displayed bounds.
The sum in the last line counts the masses capped by \(U\) once and those capped by \(W\) once, including the generic mass only in the latter.
Necessity of (5) follows from the actual disjoint kernel projections and the generic projection of \(\rho\).
For a test label split between different pieces, the same statement follows by restricting these projections to the equality cuts.
This proves the lower bound in (2) by (6) and the two terms separately and in sum.

### Simultaneous optima

Split each \(W_i\) into \(U_i\) and \(W_i-U_i\) on two copies of \(a_i\), and include one more coordinate with bound \(I_N\) on \(a_\infty\).
Call the three groups of coordinates the first parts, the remainders and the generic coordinate.
Use the nested maxima of (5) in the order
\[
                       \text{first parts},\quad
                       \text{remainders},\quad
                       \text{generic coordinate}.
\]
This means the chain of the first group, the first two groups together and the entire list.
Their optimal totals are \(R(U,0),a,R(W,1)\).

Realize the chosen allocation upstairs in \(D\) by (3) of C1018.
On each component of the two finite groups choose the indicated spectral root in \(B\), and on the generic component use [the construction of C1018](Yin_C_A1018_v2.md#normal-realization).
If the total is smaller than the identity, give all remaining mass to any one scalar in \(B\) on an additional component.
This is a normal realization, since the total of the trace densities on \(D\) is now the identity.
Each prescribed matching kernel has density at least the sum assigned to its two copies.
The actual generic weight is at least the generic allocation since that component has zero kernel on all monic tests.
Therefore the actual rewards have \(A\ge a\) and \(A+H\ge R(U,0)+R(W,1)\).
Here the first parts count toward both rewards.
The bounds (7) force the pair \((A,H)=(a,s-a)\).

Use instead the order of the first parts, then the generic coordinate, then the remainders.
The same reasoning, now with middle total \(b\), gives the pair \((s-b,b)\).
Convex combinations of the two normal realizations remain available by a product of the two algebras with the corresponding trace weights and the diagonal inclusion of \(N\).
The rewards of the resulting rank dominate the same combinations of rewards by the concavity of the minimum with a fixed bound.
The generic weight is affine on these combinations by C1016.
Since the sum cannot exceed \(s\), the entire segment between the two displayed pairs is attained.

By the two directions of (6), the requirements are \(m-A\le\alpha,\ 1-H\le\beta\).
The three inequalities in (7) force (T).
On the attained segment \(H=s-A\), these requirements reduce to choosing
\[
                 \max(s-b,m-\alpha)\le A\le\min(a,s-1+\beta).
\]
The three comparisons other than \(s-b\le a\) are exactly (T).
Thus (T) suffices as well.

For \(A\) between \(s-b\) and \(a\), expression (6) on this segment is \(\max(m-A,1-s+A)\).
Its minimum is the larger of the endpoint lower bounds \(m-a,1-b\) and the crossing value \((m+1-s)/2\).
This gives (2) with attainment, including when the segment degenerates.

If \(a_\infty=I_N\), then \(R(U,1)=R(W,1)=1\) by assigning the whole unit to that coordinate when maximizing total mass.
This gives (3).
When additionally every \(a_i=c_i\), all finite bounds \(W_i\) and hence \(U_i\) can be used fully, since they are supported on the event projections and sum to at most the identity.
This proves (4).
For the two unit-circle tests of C1018, \(m=1\) and both \(R(W,0)\) and \(R(U,0)\) equal \(1/2\) by their common event of trace \(1/2\).
Equation (3) gives \(1/2\).

## Current assessment

[Selected decision](#decision-reviewed-distance-to-normal)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:56 |
| status | open |
| reason | Test the simultaneous region for the two directed bounds and the symmetric minimum with the explicit affiliation convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous directed bounds and distance in normalized rank on all matrices, the four conditional deficits, attainment by a normal operator, simpler spectral cases and the example. |
| argument | [Argument](#argument) | Greedy allocation on nested sublists, passage to countably many labels, overlap at the first and final lengths, realization, the segment of simultaneous optima and the interval test for both directed bounds. |
| dependency | [C1018](Yin_C_A1018_v2.md#allocating-the-trace) | Admissibility for finite and generic events, conditional allocation and the realization by central spectral values. |
| dependency | [C1017](Yin_C_A1017_v1.md#distances) | Both directed suprema at unrestricted degree. |
| dependency | [C1016](Yin_C_A1016_v1.md#parameters-and-representation) | Common labels, power values, terminal masses and affinity under convex combination. |
| support | [Bac13](../audits/literature/Bac13/Yin_U001.md#bac13-u001) | Greedy comparison on a submodular base polyhedron. The bounded conditional allocations are proved here. |

### Decision reviewed-distance-to-normal

| Field | Value |
| --- | --- |
| date | 2026-12-20T20:01 |
| status | proved |
| reason | The first and limiting kernel densities control opposite directions. Splitting the bounds and using two nested orders gives an attained segment and both directed constraints simultaneously. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous directed bounds and distance in normalized rank on all matrices, the four conditional deficits, attainment by a normal operator, simpler spectral cases and the example. |
| argument | [Argument](#argument) | Greedy allocation on nested sublists, passage to countably many labels, overlap at the first and final lengths, realization, the segment of simultaneous optima and the interval test for both directed bounds. |
| dependency | [C1018](Yin_C_A1018_v2.md#allocating-the-trace) | Admissibility for finite and generic events, conditional allocation and the realization by central spectral values. |
| dependency | [C1017](Yin_C_A1017_v1.md#distances) | Both directed suprema at unrestricted degree. |
| dependency | [C1016](Yin_C_A1016_v1.md#parameters-and-representation) | Common labels, power values, terminal masses and affinity under convex combination. |
| support | [Bac13](../audits/literature/Bac13/Yin_U001.md#bac13-u001) | Greedy comparison on a submodular base polyhedron. The bounded conditional allocations are proved here. |
| support | [Bac13, Proposition B.4](../audits/literature/Bac13/Yin_U001.md#coordinate-upper-bounds) | Bounds on individual coordinates in the finite scalar problem. |
| review | [R978](../audits/reviews/Yin_R_A0978_v1.md#finding) | All parts of v2 including the directed region, its endpoints, the example and the finite cap comparison with Bach. |

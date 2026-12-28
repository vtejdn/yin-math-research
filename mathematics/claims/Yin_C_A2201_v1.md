---
author: Yin
---

# Two heights or an ineffective series from one central entry

I obtained this deduction for Yin on 28 December 2026 UTC for [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) on [S3](../strategies/Yin_S_A0003.md#route).
The interval formula of [C136](Yin_C_A0136_v1.md#statement) bounds a sum of errors for finite-height generators of the kernel.
Here one central group element occurs once in a **fixed** matrix.
The positions at which new dimensions enter can encode a complete predicate at the second level of the arithmetical hierarchy.
This uses the period projections of [C2196](Yin_C_A2196_v1.md#selecting-periods) without moving any relator.

## Statement

### A single central entry

Use regular left convolution, with the group trace summed on matrix diagonals.
For the direct product \(J\times\langle z\rangle\) with an infinite cyclic group, use exponent of \(z\) as height.
Test rectangular matrices
\[
                            L=A+E_{rs} z,\qquad A\text{ over }\mathbb ZJ .
                                                                         \tag{1}
\]
One can require this entry empty in \(A\), with at most three signed terms per row and per column in \(L\), counting multiplicity.
Let \(\nu\) be the kernel dimension and \(w_n\) the dimension of the closed span of all right group translates of kernel vectors supported on heights \(0,\ldots,n-1\).
Set
\[
        D_n=\nu-w_n,\qquad a_n=w_{n+1}-w_n,\qquad
                  E=\sum_{n\ge1}D_n=\sum_{n\ge1}n a_n .
\]
For every countable \(J\),
\[
                D_n\downarrow0,\qquad E\le1,\qquad nD_n\to0.          \tag{2}
\]
The bound one is attained already by the row \([1,z]\).

Use the two scopes of [C2174](Yin_C_A2174_v1.md#two-scopes).

| Integrality question on complex group-ring matrices | Groups \(J\) to test |
| --- | --- |
| All finitely presented torsion-free groups | The one universal finitely presented torsion-free group \(U\) there |
| All torsion-free groups | All finitely generated torsion-free groups |

In each row the following statements are equivalent.

1. The indicated integral rank assertion holds.
2. On each test \(w_2=\nu\).
3. On each test \(E\) is computable in the ordinary halting set \(0'\).
4. On each test \(n D_n\to0\) has a rate computable in \(0'\).
5. On each test the series \(\sum_{n\ge1}a_n u^n\) admits analytic continuation through some point of the unit circle.

Each computation can be chosen separately for its test.
A rate at \(k\) gives a cutoff beyond which the absolute value, including at the cutoff, is at most \(2^{-k}\).
The second row also tests complete deletion of the local hypothesis in A0003 by [C2090](Yin_C_A2090_v1.md#statement).
These equivalences give no decision on the assertions.

### Exact increases

Suppose integrality fails in a row.
Let \(D\subseteq\mathbb N_0^2\) have at most one \(j\) for each \(l\) with \((l,j)\in D\).
In the first row assume its complement computably enumerable.
With \(N_j=2^{j+2}\), one test realizes
\[
       \boxed{\quad N_j a_{N_j}=\sum_{l:(l,j)\in D}2^{-l-2},
                      \qquad a_n=0\quad(n\notin\{N_j:j\ge0\}).\quad}     \tag{3}
\]
In particular \(E\) is the binary sum on the domain of \(D\).
In the second row this gives all values in \([0,1/2]\), and \(nD_n\) can be arbitrarily slow in the sense of unbounded ratio to any prescribed positive sequence tending to zero.

Under failure in either row a **single test** has all the following properties.

* The \(a_n,D_n\) are uniformly computable in \(0'\) to arbitrary accuracy, yet \(E\) has degree \(0''\), the halting set relative to \(0'\).
  Every rate in item 4, even on the subsequence \(N_j\), together with \(0'\) computes \(0''\).
* The set of \(j\) with \(w_{N_j+1}=w_{N_j}\) is \(\Pi^0_2\)-complete for computable many-one reductions.
* The power series in 5 has the unit circle as a natural boundary.

Here the first bullet concerns the limit \(n D_n\to0\).
The unscaled errors in (2) already have the effective bound \(D_n\le1/n\).

## Argument

### The cost at the last height

In any countable base \(J\), let \(d_n\) be the \(J\)-dimension of the kernel restricted to the \(n\) input heights, with \(d_0=0\).
By [the overlap formula of C136](Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate), \(w_n=d_n-d_{n-1}\uparrow\nu\).
If \(L\) has \(k\) columns, the output on these inputs has \(J\)-dimension \(nk-d_n\), taking the closure.
Consider the subspace of this closed output space vanishing at the last height.
This subspace is contained in the closed global image and supported on the first \(n\) heights, so its projection is dominated by the compression of the global range projection to those heights, of \(J\)-trace \(n(k-\nu)\).
The last coordinate of the **restricted outputs** costs at most one by (1).
Thus \(nk-d_n\le n(k-\nu)+1\) by dimension of the kernel and closed image of this last coordinate on those outputs.
It follows that \(\sum_{i=1}^n D_i=n\nu-d_n\le1\).
The series identity follows from \(D_n=\sum_{h\ge n}a_h\) and nonnegativity.
A decreasing nonnegative summable sequence has \(nD_n\to0\), by summing from \(\lceil n/2\rceil\) through \(n\).
For \([1,z]\) one has \(d_n=n-1,\nu=1\).

Under integrality, \(J\times\langle z\rangle\) is in the corresponding scope, and every window dimension is the nullity of an integral matrix over \(J\).
So the \(D_n\) are integers.
This gives \(w_2=\nu\) by (2), and all other positive implications in the list follow since the only possible nonzero error is then the integer \(D_1\).

### From a return to a window

Here is the calculation valid with arbitrary countable \(J\).
Take a group label \(t\in J\) and a projection \(p\) in the rational-coefficient regular closure of \(J\), allowing arithmetic, adjoints and relative inverses in the affiliated ring.
Suppose
\[
                  p=\sum_{\lambda}q_\lambda
\]
is an orthogonal sum with positive integer periods \(M_\lambda\).
Assume \(t^{M_\lambda}q_\lambda t^{-M_\lambda}=q_\lambda\) and all projections
\[
              q_{\lambda,i}=t^i q_\lambda t^{-i},
                        \qquad 0\le i<M_\lambda
\]
are mutually orthogonal over both indices.
Their total need not be the identity.
Use variables \(u,r,w\) and equations
\[
                  r=p u+(1-p)t w,\qquad w=z r .                      \tag{4}
\]
At the level of Hilbert kernels each active sector \(\sum_i q_{\lambda,i}\) reduces the coefficients.
Indeed it is invariant under the cyclic permutation by \(t\), and \(p\) acts there by \(q_\lambda\).
Write \(r_h,w_h,u_h\) at height \(h\) and set coordinates outside the window to zero.
Then \(w_h=r_{h-1}\), \(q_\lambda r_h=q_\lambda u_h\), and
\[
           q_{\lambda,i}r_h=t^i q_\lambda u_{h-i}
                     \quad(1\le i<M_\lambda).
\]
The condition \(w_n=0\) forces \(r_{n-1}=0\).
It removes exactly the last \(\min(n,M_\lambda)\) coordinates of \(q_\lambda u\), with no cancellation since the \(i\) components are orthogonal.
Conversely these conditions give a solution in the window by the recursion.
On the remaining sector \(p=0\) and \(r,w\) vanish by the initial zero values.
This proves the formula for the restricted nullity before replacing \(p\),
\[
             d_n^0=n-\sum_\lambda \tau(q_\lambda)\min(n,M_\lambda).
                                                                        \tag{5}
\]
Indeed projection onto \(u\) is bijective onto the indicated space, with bounded reconstruction at each fixed \(n\).
The second coordinate \(w\) in (4) makes the last height count even for period one.

Replace the occurrences of \(p\) in the first equation by the [graph equations of C2189](Yin_C_A2189_v1.md#two-packed-equations).
All their coefficients are at height zero.
For an application \(y=T^\dagger x\) the equations \(y=T^*v,\ T^*(Ty-x)=0\) give its graph on affiliated columns, by the initial and final projections of \(T\).
The kernel on the extra witnesses over zero is fixed.
Iterate with fresh variables for each occurrence, pushing adjoints to the leaves.
At any finite window the original solutions on affiliated columns are therefore the projection of all solutions.
The fiber over zero has dimension \(n\kappa\) for a fixed \(\kappa\), since the auxiliary equations do not mix heights.
Equivalently this follows by eliminating in the affiliated ring over \(J\) on the finite height list, with the dimension of each kernel given by its Hilbert kernel projection.
The last-height equation for \(w\) needs no auxiliary variables.
Clearing rational denominators in the first part gives an integral system with just one occurrence of \(z\), with sign chosen by writing \(zr-w=0\).
Copies and partial sums as in C2189 give the sparse form while leaving this equation separate.
All copies are at the same height as their inputs, and the partial sums only involve terms of height zero.

Thus \(d_n=d_n^0+n\kappa\).
Taking increments, using their limit in C136 and \(\sum_\lambda M_\lambda\tau(q_\lambda)\le1\), gives
\[
       \nu=1+\kappa,\qquad
       D_n=\sum_{M_\lambda\ge n}\tau(q_\lambda),\qquad
       a_n=\sum_{M_\lambda=n}\tau(q_\lambda).                         \tag{6}
\]
There is no need to evaluate the graph fiber cost in order to recover the increases.

### Choosing the periods and the computations

Under failure use the [periods](Yin_C_A2196_v1.md#a-permutation-with-exactly-one-return-in-each-period) and [selection](Yin_C_A2196_v1.md#selecting-periods) in C2196.
They supply \(p,t\) with \(q_\lambda=F_l E_j\) for \(\lambda=(l,j)\in D\), of trace \(2^{-l-2}/N_j\) and period \(M_\lambda=N_j\).
For a fixed \(l\) the translates partition \(F_l\) by the bit flip at the two-adic order of each nonzero difference less than \(N_j\).
The functional condition on \(D\) and the orthogonality and \(t\)-invariance of the \(F_l\) give orthogonality across pairs.
The base is finitely generated torsion-free and in the first row embeds in \(U\) as in C2196.
Such an embedding preserves the regular operations and each window rank by right cosets.
This proves (3).
In the second row take any binary expansion to prescribe the sum, using all digits one for \(1/2\).
For a prescribed positive \(\epsilon_n\to0\) take just one pair \((l,j_l)\) at each \(l\), increasing the \(j_l\) strictly and requiring \(\epsilon_{N_{j_l}}<2^{-2l-4}\).
Since \(N_{j_l}D_{N_{j_l}}\ge2^{-l-2}\), this proves the slow convergence assertion.

For one choice in both rows use the following graph with enumerable complement.
Use a computable pairing of nonnegative integers with computable inverse and value at least either argument.

* At \(l=2h\), use the \(h\)-th oracle program with oracle \(0'\) on input \(h\).
  If it halts at step \(m\), let \(j=2\langle h,\langle m,c\rangle\rangle\) with \(c\) the canonical transcript.
  The transcript includes the first halting times justifying every positive oracle answer.
  Check the computation through its first halt and these times by finite simulation, and require every negative oracle answer to be correct.
  This last condition is the conjunction of finitely many nonhalting conditions.
  Hence invalid pairs are enumerable and exactly one pair occurs at this \(l\) in the halting case, none otherwise.
* At \(l=2\langle e,h\rangle+1\), include \(j=2e+1\) just if \(h\) never enters the ordinary computably enumerable set of index \(e\).

The domain contains \(0''\) on its even positions and is enumerable relative to \(0'\).
Thus its binary sum \(E\) has exactly degree \(0''\).
Indeed the digits recover the domain, with no ambiguity since a noncomputable digit sequence cannot represent a dyadic number.
Conversely a domain oracle suffices by the geometric tail.
The predicate \(a_{N_j}=0\) is \(\Pi^0_2\) by the graph formula.
At odd \(j=2e+1\) it says the enumerated set is all of \(\mathbb N_0\), a complete predicate as in [C2196](Yin_C_A2196_v1.md#no-effective-improvement).
The individual \(a_{N_j}\) are uniformly computable in \(0'\) by truncating in \(l\) and deciding graph membership.
The same holds for \(D_n\) by (6), since terms with \(j\ge h\) have total unweighted mass at most \(1/(2N_h)\).

On input \(h\) take accuracy \(2^{-(2h+3)}\).
A rate for \(nD_n\) gives a bound for the halting time \(m\) in the even construction since
\[
                  N_j D_{N_j}\ge2^{-2h-2},\qquad N_j\ge j\ge m
\]
whenever the program halts.
A rate in the subsequence index gives the same conclusion.
Finite simulation with \(0'\) then decides \(0''\).

Finally \(\sum n^2 a_n=\infty\), since a finite sum would give \(nD_n\le(\sum h^2a_h)/n\) and hence an ordinary computable rate by fixing any integer upper bound.
The series in item 5 converges absolutely for \(|u|\le1\).
At a root of unity \(\zeta\) of order a power of two, all sufficiently late nonzero terms have \(\zeta^n=1\).
Consequently applying \((u\,d/du)^2\) to the series and approaching \(\zeta\) radially from inside gives unbounded real part by the divergence just proved.
These roots are dense on the circle, precluding continuation through any point.
This proves all the negative implications and completes the equivalences.

## Current assessment

[Selected decision](#decision-reviewed-central-windows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:02 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single-entry bounds, both scopes, prescribed increases, arithmetic degrees and analytic continuation. |
| argument | [Argument](#argument) | Window cost, return recursion, graph fibers and the choice of pairs. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Window increments equal the generated dimensions and converge to nullity. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | The universal group and the two scopes. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Availability of the period projections and the graph selection under failure, and the complete predicate. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Regular graph equations and sparse copies. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the second scope with complete deletion. |

### Decision reviewed-central-windows

| Field | Value |
| --- | --- |
| date | 2026-12-28T14:05 |
| status | proved |
| reason | I accept the window cost and the return calculation. The witness fibers add only a term linear in the window size. The single graph gives the degree, rate obstruction, complete predicate and natural boundary together. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single-entry bounds, both scopes, prescribed increases, arithmetic degrees and analytic continuation. |
| argument | [Argument](#argument) | Window cost, return recursion, graph fibers and the choice of pairs. |
| dependency | [C136](Yin_C_A0136_v1.md#decision-interval-increments) | Window increments equal the generated dimensions and converge to nullity. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | The universal group and the two scopes. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Availability of the period projections and the graph selection under failure, and the complete predicate. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Regular graph equations and sparse copies. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the second scope with complete deletion. |
| review | [R2166](../audits/reviews/Yin_R_A2166_v1.md#finding) | Independent check of both scopes, the window calculation, arithmetic and analytic conclusions and all five dependencies at their uses. |

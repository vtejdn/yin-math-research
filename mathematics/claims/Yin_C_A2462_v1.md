---
author: Yin
---

# Determinant bounds by following the rank of the matrix across ordered cuts

I obtained this criterion on 29 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In [C2460 (7)](Yin_C_A2460_v1.md#statement) two kernel heights cancel when a time interval is shifted by one.
Here rows enter and columns leave in an arbitrary stationary order.
Only the matrix across the current cut is used to measure a rank increase.
The components can change at every step.
The comparison works also for a dense order and when there is no first row.

## Statement

### Sites and cuts

Let \(\rho:G\to Q\) be a surjection of countable discrete groups with kernel \(N\).
Fix a section \(\sigma\), taking \(1\) to \(1\).
Take a rectangular integral matrix \(A\) over \(G\), with left convolution, regular traces summed on matrix diagonals, \(\Phi_A(t)=\mathrm t\log(I+tA^*A)\), and \(\mathcal P\) the trace logarithm of positive singular values omitting the kernel.
Group the coefficients into finitely many row and column types, each of fixed positive finite width.
For each block \((i,j)\) write the terms as \(a_e\sigma(q)\) with \(e=(i,j,q)\), \(a_e\) an integral matrix over \(N\).
Use one term per displacement and omit zeros.
Give each type one site for each \(x\in Q\).
An edge from a column \(c=(j,x)\) to a row \(r=(i,y)\), \(y=qx\), has matrix
\[
            A_{rc}=\sigma(y)^{-1}a_e\sigma(q)\sigma(x)                \tag{1}
\]
over \(N\), using \(\ell^2(\sigma(x)N)=\sigma(x)\ell^2(N)\) and likewise on rows.

Use a random total order \(\prec\) of all sites on both sides, invariant in law under simultaneous right translations by \(Q\).
At a cut given by **any** initial segment, form the matrix on the rows in the segment and the columns outside it.
Use just the edges between those sites.
Assume almost surely every component of every such cut graph is finite.
For instance it suffices to have a uniform finite bound, or a random finite bound for each site over all cuts containing that site.
The condition includes cuts with no last or next site.
The full graph need not have finite components.

At a row \(r\), take its component just after the row enters.
In that finite matrix let \(K\) be the kernel on the same columns of all rows strictly before \(r\), using all the columns if there are no earlier rows in the component.
Let
\[
                  D_r=A_{r,\cdot}|_K,\qquad
                  L_r=\overline{D_r K}.
\]
Thus \(d_r=r(D_r)\) is the rank increase there, writing \(r(\cdot)\) for trace rank.
An isolated row contributes zero.
At a column \(c\), take its component just before the column leaves.
Write \(K'\) for the kernel of that finite matrix, \(P_c\) for projection to the coordinates of \(c\), and set
\[
           F_c=P_c|_{K'},\qquad H_c=\overline{F_c K'},\qquad
           d_c=\dim(c)-\dim H_c .
\]
This is the rank decrease on removing the column by rank-nullity.
An isolated column has \(H_c\) full.

Use \(\langle\cdot\rangle_R,\langle\cdot\rangle_C\) for the expected sums over the row or column types at \(1\).
Then
\[
        \gamma:=\langle d_r\rangle_R=\langle d_c\rangle_C
            \le r(A),\qquad
        \Phi_A(t)\ge\langle\Phi_{D_r}(t)\rangle_R \quad(t>0).          \tag{2}
\]

### The lower bound

Assume a height \(h\) with cost \(p\) on \(N\) as in [C2356 (1) and (4)](Yin_C_A2356_v1.md#statement).
Require invariance of \(h\) under conjugation by \(G\) and under separate left multiplications of coordinates by elements of \(N\).
For instance under the determinant sign on \(G\) its height restricts with these invariances and zero prices, by [C676](Yin_C_A0676_v1.md#statement).
Only the height over \(N\) with the stated properties is assumed.
For \(N=1\) the ordinary determinant gives zero prices by C676, since the nonzero singular values of a rectangular integer matrix have product at least one by the first nonzero coefficient at zero of the Gram characteristic polynomial.

For each type \(i\) let \(T_i\) be the single row of blocks \(a_e\) at that type, giving each displacement and input type separate coordinates.
Put \(a=\sum_i p(T_i)\).
Then
\[
 \begin{gathered}
 \langle\mathcal P(D_r)\rangle_R
   \ge -a +\langle h(L_r)\rangle_R
            +\langle h(H_c)-\mathcal P(F_c)\rangle_C,\\
 \boxed{\quad\Phi_A(t)\ \ge\ \gamma\log t-2a \quad(t>0).\quad}
 \end{gathered}                                                      \tag{3}
\]
The three expectations on the first line are finite.
If \(\gamma=r(A)\), then \(\mathcal P(A)\) is at least the entire right side of the first line.
Even a sequence of orders with \(\gamma\to r(A)\) implies \(\mathcal P(A)\ge-a\).
In particular, under zero prices for \(N=1\) one gets the determinant sign for this matrix.
A negative omitted-zero logarithm forces a strictly positive uniform gap \(r(A)-\gamma\) over all these orders in that case.

For a square matrix with one scalar coordinate at each site and \(N=1\), a row adds one precisely when it is independent of the earlier rows on the columns still present at its cut.
Thus if this independence holds almost surely at every row, the matrix is injective with nonnegative logarithm.
This condition does not ask that every finite matched minor be nonsingular.

## Argument

### Covariance of finite calculations

All finite matrices use (1).
Changing representatives acts by separate left translations in the kernel on the rows and columns.
Translating the sites on the right by \(s\) amounts, up to these translations, to applying the same conjugation by \(\sigma(s)^{-1}\) to every entry, as seen by using representatives \(\sigma(x)\sigma(s)\) for \(xs\).
This preserves all dimensions, singular distributions and the heights when assumed.
The matrices and subspaces on finite components are measurable since there are countably many possible finite configurations.
All subspaces used for the height are over the actual star-regular closure of \(\mathbb Q N\), by taking kernels, images and coordinate projections of integral systems.

The height inequality for adjoining a row on any such finite component or union of components may be used at price at most \(p(T_i)\).
Indeed conjugate (1) back by \(\sigma(y)\) to give \(a_e\) followed on its right by the kernel multiplier \(\sigma(q)\sigma(x)\sigma(y)^{-1}\).
These are separate input multiplications, since one column site contributes only once to the given row.
Transport the domain subspace by those multiplications and use height invariance.
The remaining row is \(T_i\) composed with an ordinary coordinate selection and insertion of zeros, at price at most \(p(T_i)\).
No invariance of the prices is needed.

### The logarithm along the row order

We use the proof of the [distance formula in C1630 (7)](Yin_C_A1630_v1.md#distances-without-a-propagation-bound), allowing a whole kernel block at each site.
On the row space put \(B(u)=I+uAA^*\), \(0\le u\le t\).
Let \(I_r\) include the row block \(r\) there and \(P_{<r}\) project onto all strictly earlier row blocks.
Define
\[
  W_r=I_r-(P_{<r}B(u)P_{<r})^{-1}P_{<r}B(u)I_r,\qquad
  M_r=W_r^* B(u) W_r ,
\]
where the inverse is on the past.
These operators commute with right \(N\) in the coordinates (1).
The past compression is at least one, so the operators and their derivatives have uniform bounds on this interval.
They are measurable and covariant as block maps by the formula for the inverse, also obtainable by uniform polynomial approximation on the past.
We have \(P_{<r}B(u)W_r=0\).
Thus the quadratic form of \(M_r\) at \(v\) is the minimum of the form of \(B(u)\) at \(I_r v+w\) over earlier row vectors \(w\).
In particular \(I\le M_r\le(1+t\|A\|^2)I\).

The columns of blocks
\[
                        B(u)^{1/2}W_r M_r^{-1/2}
\]
together give an isometry on the row space.
Indeed the earlier columns before multiplication by \(B(u)^{1/2}\) have support strictly before the present row, giving orthogonality.
It is a unitary in the finite stationary algebra of [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison), using the order law pulled back to \(G\).
Its trace is the expected sum of the kernel diagonal traces at the quotient root.
This follows since the kernel trace on the identity coset uses the identity vector, and the block constructions are intrinsic on cosets.

The derivative of the kernel trace of \(\log M_r\) is that of a positive logarithm under a trace, namely
\[
      \mathrm t_N\big(M_r^{-1}W_r^*AA^*W_r\big).
\]
Here \(\mathrm t_N\) sums the kernel traces, differentiation follows from the resolvent integral and cyclicity, and terms with \(W_r'\) vanish by past orthogonality.
Sum and take expectations, justified by the uniform bounds.
By the unitary above and cyclicity the sum is \(\mathrm t(B(u)^{-1}AA^*)\).
Integrating from zero gives
\[
                \Phi_A(t)=\langle \mathrm t_N\log M_r(t)\rangle_R ,   \tag{4}
\]
since \(A^*A,AA^*\) have the same positive singular data after squaring the singular values of \(A\).

The subspace \(K\) of the row test, extended by zeros on all other columns, is annihilated by every earlier row.
Indeed every incident earlier row on these columns belongs to the same component of the cut.
Projecting \(A^*(I_rv+w)\) to \(K\) therefore gives \(D_r^*v\).
The minimum above yields \(M_r(t)\ge I+t D_rD_r^*\).
Trace monotonicity of the logarithm follows by differentiating on the positive segment.
This gives the comparison of regularizations in (2), and after division by \(\log t\) and passage to infinity the rank inequality.
The fixed row dimensions and norm bound justify bounded convergence.

### Accounting for the changes at a cut

First assume a deterministic bound on every component size, including at the cuts immediately before and after each site.
On a component of a cut give it two numbers, the rank of the cut matrix there and, when heights are assumed, the height of its kernel.
Both numbers are additive on disjoint components.
Both vanish on isolated sites.
The height is bounded uniformly under the size bound.
Indeed on a finite component start with the full column space and impose rows one at a time.
The increase in kernel height on adding a row of type \(i\) is at most \(p(T_i)+\dim(i)\log^+\|A\|\), by the height inequality, nonnegativity on the image and the norm bound.
Here \(\log^+0=0\).

At the event for a site take the change in either number, summing over the affected components only.
Only finitely many components are involved by bounded degree.
The expected sum of changes at the roots of all types is zero.
To see this for possibly dense orders, consider each nontrivial component with specified vertices and edges over the cuts at which it exists.
It is created at a definite event and destroyed at a later event.
Indeed the component condition prescribes inclusion of its rows and exclusion of its columns in the initial segment.
External rows adjacent to its columns must be excluded and external columns adjacent to its rows included.
These finitely many conditions define one interval of cuts, starting just after the last required inclusion and ending just before the first required exclusion.
Both lists are nonempty.
Send its number from the creating event to the destroying event.
Stationarity equates the expected outgoing and incoming sums at the identity, by translating each ordered pair of sites and summing.
These sums are finite by the component and degree bounds.
The equality for ranks gives precisely \(\langle d_r\rangle_R=\langle d_c\rangle_C\).

Write \(\Delta_v\) for the change in kernel height.
At a row the old kernel on the affected columns is \(K\), and the new one is \(\ker D_r\).
At a column the new kernel is the old kernel \(K'\) intersected with vanishing of that coordinate, followed by removal of the zero coordinate block.
The two height inequalities give respectively
\[
 \begin{split}
       \mathcal P(D_r)&\ge \Delta_r+h(L_r)-p(T_i),\\
       \mathcal P(F_c)&\ge \Delta_c+h(H_c).
 \end{split}
\]
They also apply at isolated sites.
Since the \(F_c\) are contractions, summing gives the first line of (3).

### Removing the size bound

For each realization the initial segments form a compact subspace of the product of two-point spaces indexed by sites.
At a fixed site, absence from the cut graph or membership in a specified finite component is an open condition there, by local finiteness.
Consequently if each component at every cut is finite, then at any one site only finitely many components occur over the cuts.
In particular the maximum size at that site is finite.
For measurability, a size larger than a fixed bound is witnessed by finitely many vertices of a connected graph with all its rows preceding all its columns.
These countable tests also characterize the simultaneous finiteness hypothesis by compactness.

For an integer \(m\) delete all edges at sites with maximum size exceeding \(m\) and retain the same order.
The new cut graphs have component sizes at most \(m\) for \(m\ge1\).
Every original component at a fixed event is eventually unchanged because it is finite and each of its sites has a finite maximum.
Apply the rank accounting and the height calculation to these deletions.
The row price bound is unchanged, and the same uniform operator norm bound for the row maps holds since each single row is only restricted to fewer columns.
If a large component breaks into several pieces at the event, additivity still applies on their union.

The ranks converge by bounded convergence.
For (3) apply Fatou's lemma to the nonnegative height terms, to \(-\mathcal P(F_c)\) and to
\(\dim(i)\log^+\|A\|-\mathcal P(D_r)\) together.
The finite bound on their expected sum yields the first line including finiteness.
In particular this argument never requires integrable sizes of the original cut components.

Finally \(\Phi_{D_r}(t)\ge d_r\log t+2\mathcal P(D_r)\) for every \(t>0\).
Use (2) to obtain the second line of (3).
At equal ranks subtract \(r(A)\log t\) and pass to infinity by decreasing convergence on the positive spectrum, with a uniform upper bound for \(t\ge1\).
For a sequence of orders first pass to the limit in the second line of (3) at each fixed \(t\).
This gives the remaining assertions.

## Current assessment

[Selected decision](#decision-reviewed-ordered-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:29 |
| status | open |
| reason | Independent verification is pending for the block order, height accounting at all cuts and conclusions for the logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All cut and site hypotheses, both rank counts, regularizations, logarithms, costs and the scalar case. |
| argument | [Argument](#argument) | Kernel coordinates, block residuals, transport of component changes, compactness over all cuts and limits. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Finite stationary algebra with expected root trace. |
| dependency | [C2356](Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Conditions on prices and the inequality for heights with cost. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, restriction and coordinate invariance for ordinary heights in the examples. |
| support | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Scalar distance formula (7) for a jointly stationary order. The proof here treats blocks over the kernel. |

### Decision reviewed-ordered-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:32 |
| status | proved |
| reason | I accept the block comparison and the accounting across ordered cuts. In particular the determinant sign for zero prices uses rank attainment or approximation, including when the kernel group is trivial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All cut and site hypotheses, both rank counts, regularizations, logarithms, costs and the scalar case. |
| argument | [Argument](#argument) | Kernel coordinates, block residuals, transport of component changes, compactness over all cuts and limits. |
| dependency | [C512](Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Finite stationary algebra with expected root trace. |
| dependency | [C2356](Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Conditions on prices and the inequality for heights with cost. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, restriction and coordinate invariance for ordinary heights in the examples. |
| support | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Scalar distance formula (7) for a jointly stationary order. The proof here treats blocks over the kernel. |
| review | [R2433](../audits/reviews/Yin_R_A2433_v1.md#finding) | All site and height hypotheses, the derivative identity, both kinds of events, dense orders, truncation and the scope of the sign conclusion. |

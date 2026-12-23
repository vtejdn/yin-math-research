---
author: Yin
---

# Filtrations by logarithmic volumes modulo bounded errors

Consider positive definite metrics tending to degeneracy, with a different rate allowed in every direction.
We keep the sequence of logarithms of each compressed volume up to bounded errors.
The resulting numbers lie in a divisible ordered group in which even bounded sets need not have suprema.
Nevertheless the best subspaces at each slope exist when the available dimensions form a finite list.
A single finite flag then bounds the logarithm of every stacked measurement from below.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the [projection filtration of C399 v4](Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces) and the [change of metric of C730](Yin_C_A0730_v1.md#changing-the-inner-product).
In particular no height satisfying the determinant sign is needed.
We allow a more general error scale and moving subspaces for uniform bounds.

## Statement

### Ordered volumes

Use a nonprincipal ultrafilter \(\omega\) on the positive integers.
Write brackets for the quotient map to
\[
           \Lambda=\mathbb R^\omega / L
\]
from real sequences, first passing to their ordered ultrapower.
Here \(L\) is any convex subgroup containing the bounded elements.
Thus \(\Lambda\) is a divisible totally ordered abelian group, with rational scalar multiplication.
For example one may take just the bounded elements for \(L\).

At site \(j\) use any von Neumann algebra with a faithful normal tracial state, also using its sum \(\mathrm t_j\) on matrix diagonals.
Use sequences of subspaces in a fixed number \(n\) of inputs, given by projections over the algebras and identified by **equality** on a set in \(\omega\).
Write \(d_j(W)\) for the trace of the projection of \(W_j\).
Let \(\mathscr W\) be a lattice of such sequences containing zero and the whole space \(I\), closed under coordinatewise meets and joins.
Assume the following.

* For each \(W\in\mathscr W\), the dimension \(d_j(W)\) equals one rational \(d(W)\) on a set in \(\omega\).
  The possible \(d(W)\) form a finite set.
* For every \(W,V\in\mathscr W\), the logarithm \(\mathcal P_j\) on positive singular values of addition \(W_j\oplus V_j\to W_j\vee V_j\) is finite on a set in \(\omega\), and its class is zero.

In taking classes of values defined on a set in \(\omega\) extend them arbitrarily elsewhere.
Use \(\ell=\mathrm t_j\log\) on positive invertible operators at each site, and \(\ell_W(C)=\mathrm t_{j,W_j}\log(P_{W_j} C P_{W_j}|_{W_j})\) on the compression with the same trace.
The value on the zero space is zero.
In site formulas we may suppress \(j\).
Take scalar sequences \(0<s_j\le1\le M_j\) with \([\log M_j]=0\), and positive metrics
\[
            s_j I\le C_j\le M_j I .
\]
Put
\[
                b=[-\log s_j],\qquad v(W)=[-\ell_W(C_j)] .
\]

### A finite flag and a measurement

For every \(t\in\Lambda\) there is a largest maximizing subspace \(W_t\) for
\[
                       v(W)-t\,d(W),\qquad W\in\mathscr W.           \tag{1}
\]
These subspaces decrease in \(t\), and the maximizer is unique outside a finite set.
They are constant on the open intervals of a finite subdivision of \([0,b]\), and
\[
       v(I)=\int_0^b d(W_t)\,dt,\qquad
       v(V)\le\int_0^b d(V\wedge W_t)\,dt
                  \quad(V\in\mathscr W).                            \tag{2}
\]
Each integral is just a sum of the lengths of those intervals times rational numbers, using a common refinement if needed.
Endpoint values have no weight.

For a bounded matrix \(T_j\) at each site with \(n\) inputs, suppose \(K=(\ker T_j)\in\mathscr W\), the logarithms \(\mathcal P_j(T_j)\) are finite on a set in \(\omega\) and their class is zero.
Write \(r(TW)=d(W)-d(K\wedge W)\) for the rank of the restriction, given by that rational value on a set in \(\omega\).
Then
\[
 \boxed{\quad [\ell(T_j^* T_j+C_j)-\ell(C_j)]
                   \ \ge\ \int_0^b r(T W_t)\,dt .\quad}              \tag{3}
\]

If the metrics are direct sums, suppose the lattice is invariant under the coordinate signs of the blocks and the block diagonal trials are precisely the direct sums from the individual block lattices.
Then the largest maximizers are the sums of the individual largest maximizers.
Also any symmetry preserving the lattice, dimensions and \(v\) fixes its largest maximizers.

### Fixed subspaces over a group

For a discrete group \(J\), use its left regular representation, group trace and actual \(*\)-regular closure \(R_J\) of \(kJ\) in the affiliated algebra, for a conjugation-stable subfield \(k\subseteq\mathbb C\).
Suppose the finite matrix ranks over \(kJ\) have a common denominator and all those matrices are of determinant class, that is, their \(\mathcal P\) is finite with zeros omitted.
Then (1)–(3) apply with **all fixed** subspaces over \(R_J\), meaning their orthogonal projections have entries there.
In (3) one may take any fixed bounded matrix over \(R_J\).
No metric or inverse metric needs to have entries there.
In particular, for a projection \(p\) over the group von Neumann algebra the sequence \(C_j=I-p+e^{-j}p\) gives the ordinary intersection filtration at its leading order, as detailed below for \(L\) the bounded elements.

## Argument

### Submodularity of the compressed logarithm

The dimension is strictly increasing on proper inclusions by faithfulness, since inequality of two sequences gives inequality at sites on a set in \(\omega\).
It is modular by the two-subspace dimension formula.
Each rational multiplication in the quotient is well defined since a convex subgroup is closed under division by positive integers.
For \(W\le V\), pivoting the compression to \(V\) on \(W\) has Schur complement between \(s_j I\) and \(M_j I\) on the difference.
Indeed its inverse is the compression of the inverse on \(V\).
The trace logarithm adds on these two pivots by [the triangular calculation in C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum).
Therefore
\[
             0\le v(V)-v(W)\le b\,(d(V)-d(W)).                     \tag{4}
\]

We claim
\[
                v(W\vee V)+v(W\wedge V)\ge v(W)+v(V).              \tag{5}
\]
Use the [change of metric argument of C730](Yin_C_A0730_v1.md#changing-the-inner-product) at a site with finite logarithm for addition \(A\).
With the direct sum metric on \(W\oplus V\) and the given metric on the target, its transform \(A_C\) is addition on \(C^{1/2}W\oplus C^{1/2}V\).
We have
\[
 2\mathcal P(A_C)-2\mathcal P(A)
       =\ell_{W\vee V}(C)+\ell_{W\wedge V}(C)-\ell_W(C)-\ell_V(C).
\]
In fact the logarithm of \(C^{1/2}\) as a map on each subspace onto its transformed image is half the compressed logarithm.
The kernel of addition has the induced metric on the signed diagonal copy of \(W\wedge V\), using the isometry \(\xi\mapsto(\xi,-\xi)/\sqrt2\).
Subtract its logarithm from that for the source to get the change on the quotient.
Indeed the source transformation is block triangular for the two kernels and their orthogonal complements.
On those complements the induced map and the target change of metric have bounded inverses at this site.
The identity follows by composing on the supports, using [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [the triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), identifying corresponding spaces by polar isometries.
There is no closed range assumption on addition.
Now \(A_C\) has norm at most \(\sqrt2\), so its logarithm is bounded above by \(n\log 2\).
Pass to classes and use \([\mathcal P(A)]=0\) to obtain (5).

### Why the maximum exists without completeness

We give the order argument for \(f=v-t d\), also restricting to the lattice of trials contained in any one prescribed trial.
It uses only (5) for \(f\), strict increase of dimension with inclusion and the finite dimension list.

Induct on the number of possible dimensions.
One dimension gives just one trial since meets are available.
Call a dimension cofinal if for every trial there is a trial of that dimension with at least as large a value of \(f\).
Some dimension is cofinal, by finiteness of the list and total ordering of the values.
Indeed for each noncofinal dimension a single value strictly exceeds all values there.
Let \(d_-\le d_+\) be the smallest and largest cofinal dimensions.

Suppose there is no maximum.
Take a threshold value strictly below some trials and at least as large as the finitely many bounds just chosen for the noncofinal dimensions.
If there are no such dimensions use any attained value.
Take a trial \(V\) of dimension \(d_+\) above that threshold.
It is proper since otherwise the unique top trial would attain the maximum.
Every trial \(W\) of dimension \(d_-\) above the threshold is contained in \(V\).
If not, the meet has dimension strictly below \(d_-\) and the join has dimension strictly above \(d_+\).
Both values are at most the threshold, contradicting (5) for \(f\).
Thus the trials inside \(V\) are cofinal in value.
Their dimension list is shorter, so induction gives a maximum there and hence on the entire lattice, a contradiction.

Joins and meets of maximizers again maximize by (5).
A maximizer of largest dimension is therefore the unique largest one.
For \(u<t\), if \(V\) maximizes at \(u\) and \(W\) at \(t\), replacing the pair by \(V\vee W,V\wedge W\) increases the sum of the objectives by at least
\((t-u)(d(W)-d(V\wedge W))\).
Hence \(W\le V\).

### The finite sums in the ordered group

Write \(\phi(t)\) for the maximum in (1).
Each dimension that maximizes somewhere supplies just one affine function to this envelope, because an optimal intercept at that dimension is attained.
Thus \(\phi\) is the maximum of finitely many affine functions with distinct rational slopes.
Their crossing parameters exist within the ordered group by divisibility.
Outside these finitely many parameters the optimizer is unique, since any distinct pair at the one optimal dimension would have a join of larger dimension.
On an open interval with one winning line the trial is the same throughout.
All assertions about an empty interval are vacuous, including when \(\Lambda=\{0\}\).
By (4), \(\phi(0)=v(I)\) and \(\phi(b)=0\).
The difference between its values at the endpoints of each interval is its length times the dimension there, taken in the decreasing direction.
Summing gives the equality of (2).

On the lattice restricted to \(V\), the same argument gives the integral for \(v(V)\).
Its largest maximizer \(Q\) at \(t\) is contained in \(V\wedge W_t\).
Indeed the objective at \(Q\wedge W_t\) is at most that at \(Q\), so (5) shows that \(Q\vee W_t\) maximizes on the full lattice.
This proves the inequality of (2) by refining the two lists of breakpoints.
The symmetry assertion follows from uniqueness of the largest optimizer, also at crossings.
For direct sums each sign therefore fixes that subspace, so the projection is block diagonal.
Additivity of the objective on these trials proves the direct sum assertion.

### The measured matrix

Pivot \(T_j^* T_j+C_j\) on \(K_j\).
On its orthogonal complement the remaining Schur complement dominates the restriction of \(T_j^*T_j\) because the Schur complement of \(C_j\) is positive.
Thus
\[
        \ell(T_j^*T_j+C_j)\ge \ell_K(C_j)+2\mathcal P_j(T_j).
\]
Here one can add a positive scalar to both operators on the complement, use monotonicity of the trace logarithm and then take the decreasing limit.
It follows that the left side in (3) is at least \(v(I)-v(K)\).
Use (2) to get (3), since the rank on \(W_j\) is its dimension minus that of its intersection with \(K_j\).

For the group assertion use [C399 v4 (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) on \(kJ\).
The projections over the regular closure have dimensions with the same denominator.
Meets, joins and the kernel of \(T\) are available by matrix regularity and the actual [relative inverse calculus](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Addition has the same positive singular values in trace as the row \([P_W,P_V]\), by extending it by zero.
Its logarithm and that of \(T\) are finite by [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), so the constant values disappear in the quotient.

Finally for \(C_j=I-p+e^{-j}p\) and fixed \(W\) one has
\[
                        -j^{-1}\ell_W(C_j)\longrightarrow d(W\wedge p).
\]
In fact the integrand in the spectral law of \(P_W p P_W\) on \(W\) lies in \([0,1]\) and tends to the indicator of one, whose projection is \(W\wedge p\).
Take the bounded elements as \(L\) and \(t=[j\alpha]\) for a fixed real \(\alpha\in(0,1)\).
A strictly better value of \(d(W\wedge p)-\alpha d(W)\) would give a strictly better value in (1), by the displayed limit.
Consequently \(W_t\) is an ordinary maximizer and equals the unique ordinary maximizer whenever there is one.

## Current assessment

[Selected decision](#decision-reviewed-ordered-volumes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T01:52 |
| status | open |
| reason | The ordered maximization and logarithmic estimates await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All hypotheses and conclusions (1)–(3), symmetry, direct sums and group cases. |
| argument | [Argument](#argument) | Compressed volumes, existence without completeness, finite envelope, measurements and the rank specialization. |
| dependency | [C730](Yin_C_A0730_v1.md#changing-the-inner-product) | Kernel and quotient changes for addition adapted to arbitrary metrics. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Trace logarithm on Schur complements and monotonicity. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Composition on supports in finite algebras. |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular trace logarithm for the source transformation. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Dimension denominators on projections over a regular closure. |
| dependency | [JZ19 U1](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure and matrix relative inverses. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Logarithmic finiteness of both tails for fixed regular coefficients. |
| support | [C399 v4](Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces) | The real intersection filtration as a model for the ordered statement. |

### Decision reviewed-ordered-volumes

| Field | Value |
| --- | --- |
| date | 2026-12-23T01:57 |
| status | proved |
| reason | I accept the proof of attainment by cofinal dimensions, including when several slopes have cofinal value sets, and the volume and rank comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All hypotheses and conclusions (1)–(3), symmetry, direct sums and group cases. |
| argument | [Argument](#argument) | Compressed volumes, existence without completeness, finite envelope, measurements and the rank specialization. |
| dependency | [C730](Yin_C_A0730_v1.md#changing-the-inner-product) | Kernel and quotient changes for addition adapted to arbitrary metrics. |
| dependency | [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Trace logarithm on Schur complements and monotonicity. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Composition on supports in finite algebras. |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular trace logarithm for the source transformation. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Dimension denominators on projections over a regular closure. |
| dependency | [JZ19 U1](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular closure and matrix relative inverses. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Logarithmic finiteness of both tails for fixed regular coefficients. |
| support | [C399 v4](Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces) | The real intersection filtration as a model for the ordered statement. |
| review | [R1297](../audits/reviews/Yin_R_A1297_v1.md#finding) | Independent verification of all assertions, including the quotient order, subspace metrics, finite sums and leading rank limit. |

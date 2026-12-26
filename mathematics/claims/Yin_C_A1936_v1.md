---
author: Yin
---

# Additive decomposition on many cosets by correcting commuting differences

On 26 December 2026 UTC I investigated the common coefficient in [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the splitting of relations in [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) for [A0003](../tasks/Yin_T_A0003_v3.md#contract).
[C1934](Yin_C_A1934_v1.md#statement) treats two arbitrary directions, including finite lists of cosets of each.
Here arbitrarily many directions can occur, for instance when pairwise intersections are all the same subgroup, or all finite.
A difficulty with applying the two-direction argument repeatedly is the lack of a translation-equivariant retraction onto a sum with different directions.
I instead split individual differences and correct the incompatibilities between their splittings.
The corrections converge in measure by an estimate on the ranks of certain projections.
The adjusted differences give a cocycle bounded in measure, to which [C872](Yin_C_A0872_v1.md#center-of-a-family-of-positive-affiliated-units) applies.

## Statement

Let \(G\) be any discrete group and write \(V(gH)=gU_H\) as in [C1934](Yin_C_A1934_v1.md#two-mixed-differences), using left convolution and the affiliated algebra for the group trace.
Put \(V(\varnothing)=0\).
Consider an ordered list of left cosets \(C_i=g_iH_i\), \(1\le i\le m\).
Use the following condition, in which the right stabilizer of \(C_i\) is \(H_i\) and its left stabilizer is \(g_iH_i g_i^{-1}\).

* Begin with any nonempty initial segment having at most two commensurability classes of right stabilizers, or at most two of left stabilizers.
* For every subsequent position \(k\), require that every \(C_i\cap C_j\), \(i<j<k\), meet only finitely many left cosets of \(H_k\).
  Alternatively require this for the inverted list \(C_1^{-1},\ldots,C_k^{-1}\) at this step.
  The choice at one step does not constrain the other steps.

In the first orientation the requirement for a nonempty pair is precisely
\[
           [H_i\cap H_j:H_i\cap H_j\cap H_k]<\infty .                \tag{1}
\]
Indeed two elements of the pair intersection are in the same left coset of \(H_k\) precisely when their quotient, first inverse times second, belongs to the triple subgroup intersection.
The three cosets themselves need not meet.
For the inverted list use the left stabilizers in (1).

Let \(\delta_i=1-T_i\) be the independent involution differences of C1934 on the list.
Then
\[
            \boxed{\quad\{X\in U_G:\prod_i\delta_i X=0\}
                                  =\sum_i V(C_i).\quad}               \tag{2}
\]
In particular the sum is closed in measure.
For finitely many nonempty finite lists \(D_{aj}\), let \(F_I=\bigcap_a D_{a i_a}\) and \(F=\bigcup_I F_I\).
If \(F\) is covered by the \(C_i\) and finitely many points, write \(E=F\setminus\bigcup_i C_i\).
Then
\[
     \bigcap_a \overline{\sum_j V(D_{aj})}^{\,\mathrm{measure}}
                   \ \subseteq\ \sum_i V(C_i)+\mathbb C[E].            \tag{3}
\]
In particular one has equality with \(\sum_I V(F_I)\) when the infinite \(F_I\) can be ordered as above, including the case of no infinite intersections.
The assertions hold entrywise for matrices.
At the end we give the corresponding elimination rule for exact relations.
No moment assumption is imposed.
There is no assertion of a logarithmic bound for the components.

## Argument

### Starting the induction

For each \(C_i\) take an independent group of order-two lamps on \(G/H_i\), that is, a direct sum over that set.
Use the semidirect product of all these lamp groups by \(G\), with left translation on each coordinate set.
Write \(T_i X=u_i X v_i^*\) for the lamps \(u_i,v_i\) at \(g_iH_i,H_i\), respectively.
The maps commute and fix the group labels projecting into their own cosets.
The fixed point test on operators with no lamps from the position being tested is [C1934](Yin_C_A1934_v1.md#two-mixed-differences).
The reverse inclusion in (2) follows immediately.
All these operations are continuous in the [finite trace measure topology](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).

Here is a useful implication between such products.
If a second list covers the union of a first list, the vanishing for the first list implies vanishing for the second.
Use disjoint lamp groups for the two lists and apply the second product as well.
Remove the factors of the first list successively.
At each removal the product without the factor being removed, on \(X\), is fixed by its involution and uses no lamps of that position.
Its bounded right cutoffs have Fourier labels projecting into the corresponding coset.
They are negated by each involution of the second list by covariance of the cutoffs, since all the second differences are present.
Each label in the indicated support is fixed by at least one of the second involutions, so its coefficient is zero.
This proves the implication as in [C1934](Yin_C_A1934_v1.md#removing-the-covered-tuples).

Within either commensurability class of right stabilizers, split the cosets into finitely many left cosets of the common intersection of those stabilizers.
The implication just proved and the [kernel argument for two lists in C1934](Yin_C_A1934_v1.md#a-common-lamp-for-the-second-subgroup) yield (2) on the initial segment.
For one subgroup use the [one-direction kernel in C1931](Yin_C_A1931_v1.md#a-bound-at-a-single-scale-for-the-union-of-cosets).
Each refined space lies in its original space.
Taking adjoints gives (2) for the inverted list whenever it holds for a list.
Indeed \(xH_i\mapsto xg_i^{-1}(g_iH_i g_i^{-1})\) identifies the two coordinate sets equivariantly and exchanges the roles of the base and the specified coset.
The adjoint exchanges left and right lamps as well.
Thus the initial condition on left stabilizers suffices too.

Assume (2) has been proved through \(m-1\) for every group and list with the stated ordering up to that length.
The condition is invariant under inverting the entire list because either orientation is allowed at each step.
Take the last step in the first orientation.
Write \(K=H_m\), \(C=C_m\), and let \(\mathcal S\) consist of \(C\) and all the distinct left cosets of \(K\) meeting some \(C_i\cap C_j\) with \(i<j<m\).
This is a finite list by (1).

### Splitting individual differences

Use the additive group \(W=\bigoplus_{j\ge1}\mathbb F_2 e_j\) and put
\[
    L=\bigoplus_{G/K} W,\qquad \Gamma=L\rtimes G,\qquad p:\Gamma\to G.
\]
Write \(u_w,v_w\) for the lamps with value \(w\) at \(g_mK,K\) and put
\[
             T_w Z=u_w Z v_w^*,\qquad \Delta_w=1-T_w
                         \qquad(w\in W).
\]
Here subscripts \(w\) refer to this last lamp group.
The \(T_w\) represent \(W\) by commuting involutions.
For a coset \(D\) in \(G\) abbreviate \(V(p^{-1}D)\) to \(\widetilde V(D)\).
All these spaces are stable under the \(T_w\), since \(L\) is normal and belongs to every lifted stabilizer.

Suppose \(X\in U_G\) is killed by the original product of differences.
For \(w\ne0\) the last lamp group embeds by sending its generator at each site to \(w\) there.
The earlier differences on the lifted cosets in \(\Gamma\) use the identical coordinate sets, since \(\Gamma/p^{-1}H_i=G/H_i\) equivariantly via \(p\).
Thus the semidirect products with those earlier lamps identify with the extension using all these lamps together.
The earlier product kills \(\Delta_w X\).
All finite indices, empty intersections and both stabilizer tests for preimages of cosets are preserved by the surjection.
The induction hypothesis now gives
\[
         \Delta_w X=\sum_{i<m} A_i(w),\qquad
                  A_i(w)\in\widetilde V(C_i),\qquad T_w A_i(w)=-A_i(w).
                                                                    \tag{4}
\]
Indeed apply \(\Delta_w/2\) to each component, since it is a projection fixing the sum.
We can choose the families \(A_i(w)\) bounded in measure uniformly over \(w\).
Choose once for \(e_1\) and transport by an invertible linear transformation of \(W\) carrying \(e_1\) to \(w\), the same at every site and fixing \(G\).
This gives a group automorphism preserving the trace and each lifted coset.
Set \(A_i(0)=0\).
No compatibility between these choices is needed.

### Locating the errors and estimating the remaining ranks

Write
\[
    F_i(w,z)=\Delta_z A_i(w)-\Delta_w A_i(z),\qquad
                \mathcal B=\sum_{D\in\mathcal S}\widetilde V(D).
\]
The sum of \(F_i(w,z)\) over \(i<m\) is zero by (4).
Each term lies in its own lifted space and in the sum of the others.
The common part of these two lists is covered by \(p^{-1}D\), \(D\in\mathcal S\).
Hence [the one-subgroup cover case of C1934](Yin_C_A1934_v1.md#any-number-of-left-cosets-of-one-subgroup-and-one-further-coset) gives \(F_i(w,z)\in\mathcal B\).
If there is just one term it is zero.
Moreover both \(T_w\) and \(T_z\) negate \(F_i(w,z)\), by (4) and commutation.

In \(\mathcal B\) the different \(D\) components are unique by [C1931 (8)](Yin_C_A1931_v1.md#coefficient-recovery-on-one-finite-list-of-d-cosets).
For \(D=fK\) write \(u_{D,w}=f v_w f^{-1}\), the lamp at \(D\).
Since \(v_w\) commutes with \(p^{-1}K\), on \(\widetilde V(D)\) we have
\[
                            T_w Y=u_w u_{D,w}^*Y .
\]
In particular the \(C\) component of every \(F_i(w,z)\) vanishes.
For \(D\ne C\) the operator
\[
             P_n=\prod_{j=1}^n (1+T_{e_j})/2,\qquad P_0=1
\]
acts there by left multiplication by a projection of trace \(2^{-n}\).
In fact the \(n\) commuting order-two group elements \(u_{e_j}u_{D,e_j}^*\) are independent, so only the empty product contributes to the trace after expansion.
Consequently \(P_n Y\) has rank at most \(|\mathcal S|2^{-n}\) for every \(Y\in\mathcal B\) with zero \(C\) component.
Here rank is the trace of the left support, and rank of a sum is at most the sum of ranks by the join of the supports.

### Compatible choices

Correct the terms of (4) by
\[
            B_i(w)=A_i(w)-\frac12\sum_{j\ge1} P_{j-1} F_i(w,e_j).
                                                                    \tag{5}
\]
The tails after \(n\) have partial sums of rank at most \(2|\mathcal S|2^{-n}\), hence tend uniformly to zero in measure as \(n\) increases.
Completeness gives convergence.
Each finite partial sum is bounded in measure uniformly over \(w\), since it uses a fixed finite number of two-sided translates of the families in (4).
For this assertion one can intersect low right cuts of the summands, adding their exceptional traces and their norm bounds.
The uniform convergence in measure preserves this tightness.
The corrected families still lie in the closed spaces \(\widetilde V(C_i)\) and satisfy (4) in place of \(A_i\), since the corrections sum to zero and are negated by \(T_w\).

Commuting the differences gives
\[
         \Delta_z F_i(w,t)-\Delta_w F_i(z,t)=\Delta_t F_i(w,z).
\]
Using \(P_{j-1}\Delta_{e_j}/2=P_{j-1}-P_j\) in (5) leaves the error \(P_n F_i(w,z)\) for the first \(n\) corrections.
It tends to zero by the rank estimate.
Thus
\[
          \Delta_z B_i(w)=\Delta_w B_i(z),\qquad
                   B_i(w+z)=B_i(w)+T_w B_i(z).                       \tag{6}
\]
For the second identity apply any \(\Delta_t\) to its difference.
The first identity and \(\Delta_{w+z}=\Delta_w+T_w\Delta_z\) give zero.
But \(T_{w+z}\) negates each side.
For the right side this uses \(B_i(w)+T_w B_i(z)=B_i(z)+T_z B_i(w)\) and \(T_a B_i(a)=-B_i(a)\) at \(a=w,z\).
Taking \(t=w+z\) proves equality.

### Integrating the differences

For fixed \(i<m\), put \(b_w=g_i^{-1}B_i(w)\), \(h_w=g_i^{-1}u_wg_i\).
Over \(U_{p^{-1}H_i}\) form
\[
                  S_w=\begin{pmatrix}h_w&b_w v_w\\0&v_w\end{pmatrix}.
\]
Equation (6) gives \(S_w S_z=S_{w+z}\), including \(S_0=I\).
These matrices and their inverses are bounded in measure by (5), using normalized trace on the two-by-two algebra.
The same is true of \(S_w S_w^*\) and its inverse by singular calculus.
Take a translation-invariant mean on \(W\), for instance an ultralimit along a free ultrafilter of the uniform averages on the spans of \(e_1,\ldots,e_n\).
Each translation preserves these finite averages eventually.
By [C872 (1)](Yin_C_A0872_v1.md#center-of-a-family-of-positive-affiliated-units) the family \(S_w S_w^*\) has a unique positive affiliated unit as center \(Q\).
Covariance under congruence and translation invariance give \(Q=S_w Q S_w^*\) for every \(w\).
The positive compression \(Q_{22}\) is an affiliated unit, as its kernel would give a kernel for \(Q^{1/2}\).
The two right blocks give
\[
           Q_{22}=v_w Q_{22}v_w^*,\qquad
           Q_{12}=h_w Q_{12}v_w^*+b_w Q_{22}.
\]
Therefore \(Y_i=g_i Q_{12} Q_{22}^{-1}\in\widetilde V(C_i)\) satisfies \(\Delta_w Y_i=B_i(w)\).

Now \(Y_m=X-\sum_{i<m} Y_i\) is fixed by all \(T_w\).
In \(\Gamma\), the orbit of a label projecting to \(D=fK\ne C\) under \(T_w\) is infinite, since the increments have arbitrary opposite values at two distinct sites.
The bounded right cutoffs of a fixed element are fixed and have square-summable Fourier coefficients.
Those coefficients vanish on every infinite orbit.
The cutoffs thus belong to \(\widetilde V(C)\) by subgroup expectation, as in C1934.
Taking the limit gives \(Y_m\in\widetilde V(C)\).
We have decomposed \(X\) over the lifted cosets.

### Descent to the original group

Pass to \(\Gamma'=(L^{(1)}\oplus L^{(2)})\rtimes G\) with the swap \(\sigma\), and use \(p,\widetilde V,\mathcal B\) for the corresponding projection and spaces there.
Let \(Y_i^{(1)},Y_i^{(2)}\) be the two copies.
For each \(i<m\) the difference \(Y_i^{(1)}-Y_i^{(2)}\) lies in \(\widetilde V(C_i)\) and in the sum of all the other spaces, now including \(\widetilde V(C)\), since the two sums give \(X\).
The common part of these two lists is covered by the preimages of
\[
                 \mathcal S_i=\{D\in\mathcal S:D\cap C_i\ne\varnothing\}.
\]
Thus the same one-subgroup cover argument places this difference in \(\sum_{D\in\mathcal S_i}\widetilde V(D)\).
For the empty list it is zero by [C1928](Yin_C_A1928_v1.md#statement).

For each \(D\in\mathcal S_i\) take \(f_D\in D\cap C_i\).
Put
\[
                     R_i(Z)=g_i R'_i(g_i^{-1} Z),
\]
where \(R'_i\) is the retraction of [C1934 (8)–(9)](Yin_C_A1934_v1.md#a-retraction-onto-a-finite-sum) using the representatives \(g_i^{-1} f_D\) for the left cosets of \(p^{-1}K\), or zero for an empty list.
Then \(R_i\) is translation-equivariant on the required sum, commutes with the swap and sends the affiliated algebra of either copy \(L^{(j)}\rtimes G\) into that copy, by the [swap argument of C1934](Yin_C_A1934_v1.md#removing-the-extra-group).
By translation covariance
\[
           Y_i^0=Y_i^{(1)}-R_i(Y_i^{(1)})
                         =Y_i^{(2)}-R_i(Y_i^{(2)})\in U_G .
\]
The inclusion follows by Fourier restriction on the two copies using bounded right cutoffs.
Since the representatives of \(R'_i\) lie in \(H_i\), (9) of C1934 with subgroup \(p^{-1}H_i\) gives
\[
         R_i(Y_i^{(1)})\in
            \sum_{D\in\mathcal S_i} f_D U_{p^{-1}(H_i\cap K)}
                 \subseteq \widetilde V(C_i)\cap\mathcal B .          \tag{7}
\]
Thus \(Y_i^0\in U_G\cap\widetilde V(C_i)=V(C_i)\), again by bounded cutoff and Fourier restriction.

It remains to split
\[
       Z=X-\sum_{i<m}Y_i^0
                 =Y_m^{(1)}+\sum_{i<m}R_i(Y_i^{(1)})\in U_G\cap\mathcal B .
\]
By [C1931 (2)](Yin_C_A1931_v1.md#commensurate-directions) with the extra singleton list \(G\) in \(\Gamma'\), the components \(Z_D\) in the distinct cosets of \(\mathcal S\) all lie in \(V(D)\).
Indeed the actual intersections are the \(D\) and the lifted expansion is unique.
Take \(Z_C\in V(C)\) as the last component.
By (7) and the same uniqueness, \(Z-Z_C\) is a sum on the earlier lifted spaces alone.
Its product of the earlier independent differences vanishes, and those differences can be realized using the cosets of the lifted subgroups in \(\Gamma'\).
On \(U_G\) they are precisely the original differences under the inclusion using the same coordinate sets.
The earlier product therefore vanishes already in the original extension of \(G\).
The induction hypothesis on \(G\) puts \(Z-Z_C\) in \(\sum_{i<m}V(C_i)\), completing (2).

### Intersections and exact relations

The measure closure follows from (2) by continuity.
For (3) use the [argument for any number of auxiliary differences in C1934](Yin_C_A1934_v1.md#any-number-of-left-cosets-of-one-subgroup-and-one-further-coset).
It uses [C1928](Yin_C_A1928_v1.md#one-independent-coordinate-per-tuple-and-list) for the tuple differences, removes all covered tuples using the independent auxiliary lamps, and recovers the finite exceptional coefficients.
Only the kernel assertion for the auxiliary cosets is needed after that recovery, supplied here by (2).
For the case of no infinite intersections apply the finite common part theorem of C1928 directly.
The reverse inclusion for the actual intersections holds since \(V(F_I)\) is contained in the sum on each list.
Every exceptional point belongs to some \(F_I\).

In [C1934 (12)](Yin_C_A1934_v1.md#exact-relations-with-more-than-two-directions) it now suffices at each eliminated position that the infinite intersections with the remaining positions admit an order as in this statement.
Indeed (3) splits the eliminated term into terms on the actual pairwise intersections.
Adding these to the remaining terms leaves a relation on the shorter list, giving the same antisymmetric decomposition by induction.
The order of intersections can be chosen anew at each elimination.
For example (2) allows arbitrarily many distinct coordinate axes in a free abelian group, or the subgroups generated by a common set of free generators and one further distinct generator each in a free group.
In the latter case the reduced words show that all pairwise intersections are the same subgroup, which can be infinite.
For the three coordinate planes in \(\mathbb Z^3\) the three directions are pairwise noncommensurate and every pair intersects in a line with infinite image modulo the remaining plane.
Neither orientation satisfies (1) in any order.
Thus the argument does not give the unrestricted three-direction theorem.

## Current assessment

[Selected decision](#decision-reviewed-ordered-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:07 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed kernel for the stated orders in either orientation, closure, auxiliary covers and exact elimination. |
| argument | [Argument](#argument) | Initial segment, uniform splittings, correction of errors by projections, integration with the positive center and descent of the components. |
| dependency | [C1934](Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Two-direction kernel, one-subgroup cover, retraction, swap, finite exceptions and the exact elimination rule. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Kernel in one direction, uniqueness of the components, intersection with the original subgroup. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Finite common part and the independent tuple differences for the auxiliary cover. |
| dependency | [C872](Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Positive center for an arbitrary mean on a two-sided tight family and its congruence covariance. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness in measure and continuity of the affiliated operations. |

### Decision reviewed-ordered-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:10 |
| status | proved |
| reason | I accept the mixed kernel, closure, auxiliary covers and exact elimination rule for the specified orders. The rank estimate on the correction uses the finite number of last-subgroup cosets covering all earlier pair intersections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed kernel for the stated orders in either orientation, closure, auxiliary covers and exact elimination. |
| argument | [Argument](#argument) | Initial segment, uniform splittings, correction of errors by projections, integration with the positive center and descent of the components. |
| dependency | [C1934](Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Two-direction kernel, one-subgroup cover, retraction, swap, finite exceptions and the exact elimination rule. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Kernel in one direction, uniqueness of the components, intersection with the original subgroup. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Finite common part and the independent tuple differences for the auxiliary cover. |
| dependency | [C872](Yin_C_A0872_v1.md#decision-reviewed-resolvent-center) | Positive center for an arbitrary mean on a two-sided tight family and its congruence covariance. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness in measure and continuity of the affiliated operations. |
| review | [R1903](../audits/reviews/Yin_R_A1903_v1.md#finding) | Independent verification of the full statement, both orientations, projection correction, positive center, descent, examples and direct inputs. |

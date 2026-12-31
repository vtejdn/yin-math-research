---
author: Yin
---

# Linear equations on cosets of amenable subgroups without any order

For A0006 v2 on S49, [C1421](Yin_C_A1421_v1.md#relations-among-the-cosets) transfers identities between fractions using compatible projections of ordered series.
Here we can use **all functions** on an amenable subgroup.
We first detect an obstruction to solving ordinary equations from a single coefficient of a polynomial.
We can then recover affiliated solutions by module maps into the rank closures of the regular rings.

## Statement

### Equations

For a discrete group \(G\) use left convolution, regular probability trace, its sum on matrix diagonals and the affiliated algebra \(U_G\).
Write \(R_G\) for the actual star-regular closure of \(\mathbb C G\) there and \(E_G\) for its closure in the rank metric \(d(x,y)=\operatorname{rk}(x-y)\).
Rank is trace of the range projection.
For a right coset \(C=L a\) write
\[
             U[C]=U_L a,\qquad E[C]=E_L a,\qquad
             U[\varnothing]=E[\varnothing]=0.
\]
These spaces are independent of representatives.
Use the actual inclusions under subgroups, preserving ranks and affiliated operations by decomposition on right cosets.

For each of \(n\) unknowns choose finitely many right cosets \(C_{ij}=L_{ij}a_{ij}\), with possibly different subgroups.
Set \(F_i=\bigcup_j C_{ij}\).
Use a finite matrix \(P\) of width \(m\) and height \(n\) and a row \(b\) of length \(m\), over \(\mathbb C G\).
Consider three versions of
\[
                                   xP=b .                              \tag{1}
\]

1. Each \(x_i\) is in \(\sum_j U[C_{ij}]\), using affiliated operations.
2. Each \(x_i\) is an arbitrary function \(G\to\mathbb C\) supported on \(F_i\), using ordinary right convolution by polynomials.
3. Each \(x_i\) is in \(\sum_j E[C_{ij}]\), using affiliated operations.

There are always implications \(3\Rightarrow1\Rightarrow2\).
If all \(L_{ij}\) are amenable, the three solvability conditions are equivalent.
There is no amenability or rank hypothesis on the ambient group.
The equivalence is about existence and does not identify a general affiliated operator with an ordinary function.
If the group-ring matrix ranks on a particular \(L_{ij}\) have a common finite denominator, then \(E_{L_{ij}}=R_{L_{ij}}\) in 3.

### The module criterion

For any group \(J\), the following are equivalent.

* \(J\) is amenable.
* \(E_J\) is injective as a right \(\mathbb C J\)-module.
* \(U_J\) is injective as a right \(\mathbb C J\)-module.
* There is a right \(\mathbb C J\)-linear map from **all functions** on \(J\) to \(U_J\) fixing \(\mathbb C J\).

Here injectivity means that module maps into the target extend from submodules.
For a finite family of amenable subgroups closed under intersections the maps may be chosen into the respective \(E_J\), compatibly under inclusions by extension of functions by zero.

### Intersection with one subgroup

If \(J\le G\) is amenable, there is also an identity for arbitrary right cosets \(C_i\) in \(G\),
\[
             \boxed{\quad
                 R_J\cap\sum_i U[C_i]
                      =R_J\cap\sum_i E[J\cap C_i].
                     \quad}                                         \tag{2}
\]
As throughout this is a finite list.
Here even the groups defining the \(C_i\) need not be amenable.
The nonempty intersection \(J\cap L a\) is a right coset of \(J\cap L\).
In particular, when \(J\) has a common finite denominator for complex group-ring ranks, one has
\[
                        D_J\cap\sum_i U[C_i]
                            =\sum_i D[J\cap C_i],                    \tag{3}
\]
with \(D_J\) the actual division closure of \(\mathbb C J\) and \(D[C]\) defined like \(U[C]\).
This conclusion allows torsion.
It complements [C2746](Yin_C_A2746_v1.md#intersection-with-a-sum) by a different mechanism.

## Argument

### Testing for an ordinary function solution

Condition 3 immediately gives 1.
For 1 to imply 2 take a solution in the affiliated algebra.
For each column \(w\in(\mathbb C G)^m\), keep the restrictions of the polynomials \((P w)_i\) to \(F_i^{-1}\).
We claim that the identity coefficient of \(b w\) is a well-defined linear functional of this list.

Indeed, suppose every restriction vanishes.
In \(b w=x(Pw)\), each term in the expansion using the given cosets on the left and polynomial labels on the right belongs to some \(U[L_{ij} a_{ij} h]\) with \(h\) in the support of \((P w)_i\).
None of these cosets contains the identity by the vanishing assumption.
Since \(b w\) is a polynomial, its support must be contained in their union.
To see this use [C1928 (2)](Yin_C_A1928_v1.md#statement) for two lists, the cosets just obtained and the singleton cosets in the support of the polynomial.
Their common part is finite.
Use adjoints to pass from right to left cosets and then back.
The empty list or zero polynomial is immediate.
This proves the claim without evaluating any unbounded coefficient on the identity vector.

Extend the functional by a vector space basis to the direct sum of the spaces of finite polynomials supported on \(F_i^{-1}\).
For \(g\in F_i\) take as \(y_i(g)\) its value at the single label \(g^{-1}\) in slot \(i\), and set \(y_i=0\) elsewhere.
Then the identity coefficient of \(y P w\) equals that of \(b w\) for every \(w\), as only finite convolutions on the right are used.
Taking one inverse group label in one entry of \(w\) gives each coefficient of the desired equation.
This proves 2.
In particular when \(P,b\) are over \(\mathbb C J\) we may restrict \(y\) to \(J\), obtaining a solution there with supports in \(J\cap F_i\), since right multiplication never mixes distinct left \(J\)-cosets.

### Injectivity

Let \(J\) be amenable and \(V=U_J\) or \(E_J\).
Both are complete for the rank metric by [C714](Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations) and closedness of the latter space.
Both are right modules over \(\mathbb C J\) and admit right multiplication by \(R_J\), using \(\operatorname{rk}(x y)\le\operatorname{rk}(x)\).

Given a right \(\mathbb C J\)-linear map \(f\) from a right ideal into \(V\), take a finite subset of this ideal as a row \(a=[a_1,\dots,a_l]\) and let \(b_a=[f(a_1),\dots,f(a_l)]\).
We solve \(z a=b_a\).
Every group-ring kernel column of \(a\) is killed by \(b_a\) by linearity.
By [C1 v2 (3)](Yin_C_A0001_v2.md#rational-kernel-localization), such columns as vectors are dense in the Hilbert kernel, with the same conclusion for arbitrary amenable groups by [restriction to the finite labels](Yin_C_A0001_v2.md#passage-beyond-finite-generation).
Indeed the projection onto the kernel of \(b_a\) fixes each such column by the affiliated relative inverse identities, so its closed range contains the Hilbert kernel of \(a\).
It follows that \(b_a=b_a a^\dagger a\), where \(a^\dagger\) denotes the relative inverse.
Thus \(z_a=b_a a^\dagger\in V\) solves the system and satisfies \(z_a=z_a p_a\), with \(p_a=a a^\dagger\) the range projection.
For the empty set take both \(z_a,p_a\) zero.

For a larger finite subset \(a'\) the solution \(z_{a'}\) satisfies \(z_{a'}p_a=z_a\), so
\[
           \operatorname{rk}(z_{a'}-z_a)\le\tau(p_{a'})-\tau(p_a).
\]
Choose an increasing sequence of finite subsets approaching the supremum of these traces, by taking successive finite unions.
Its solutions converge in rank to \(z\in V\).
Adjoining any chosen ideal element to every subset in the sequence gives the same limit by the displayed estimate.
Continuity of multiplication in rank by the chosen element then gives \(z a_0=f(a_0)\) for every \(a_0\) in the ideal.

Thus right ideal maps extend by left multiplication.
For clarity, the right-handed [ideal criterion for injectivity](../audits/literature/Hun74/Yin_U003.md#proof-audit) now follows by maximal extension.
For a map from a submodule take a maximal partial extension \(h\) to a submodule \(M\) by unions of chains and Zorn's lemma.
If a vector \(v\) remains outside, use the ideal \(\{a:v a\in M\}\) and extend \(a\mapsto h(v a)\) by a left multiplier \(z\) as above.
The formula \(h(u)+z a\) for \(u+v a\) with \(u\in M\) is then independent of the representation by the ideal condition.
This contradicts maximality and proves injectivity.

Either injectivity statement gives the map on all functions by extending the inclusion of \(\mathbb C J\) and taking values in \(U_J\).
For a nonamenable group take the \((n-1)\)-by-\(n\) group-ring matrix \(A\) injective on group-ring columns from [C418](Yin_C_A0418_v1.md#finite-columns-and-the-obstruction-for-nonamenable-groups), using the Bartholdi construction over \(\mathbb C\).
Every polynomial row \(b\) of width \(n\) has a function solution to \(y A=b\), since the prescription \(A w\mapsto(b w)_1\), where the subscript denotes the identity coefficient, is now automatically well defined on finite columns.
Extend and evaluate as above with no support restrictions.
A right module map fixing polynomials would send solutions for the identity rows to an affiliated left inverse of \(A\), contradicting the rank bound \(n-1\).
This proves all module equivalences.

### Compatibility on finite families

Use the partition argument of C1421, now on full function spaces.
Take the finite family closed under intersections, including the trivial subgroup.
In increasing order of inclusion choose maps
\[
               P_L:\mathbb C^L\longrightarrow E_L
\]
linear on the right over \(\mathbb C L\), fixing the polynomials, with \(P_{\{1\}}\) the identity.
Suppose the earlier maps agree under all inclusions between their groups.
For a new \(L\) prescribe on finite sums of translates of functions from earlier \(K<L\) in the family
\[
                              y a\longmapsto P_K(y)a
                 \qquad(y\in\mathbb C^K,\ a\in L).                 \tag{4}
\]

For a zero sum partition the union of the finitely many cosets by the list of cosets containing each position.
Choose a point \(t\) in each nonempty part and let \(B\) be the intersection of its listed subgroups.
The part lies in \(Bt\).
The restriction of each contributing term to this part has form \(b t\) with \(b\in\mathbb C^B\).
Inside \(K a\) it was \((b t a^{-1})a\), with \(t a^{-1}\in K\).
By compatibility and right linearity its prescribed image is \(P_B(b)t\).
These images sum to zero on the part by linearity of \(P_B\).
Adding over the parts proves consistency.
The prescription is right \(\mathbb C L\)-linear by translating the representatives and fixes all polynomials by the trivial subgroup.
Injectivity extends it to all functions on \(L\), proving the simultaneous assertion.

If condition 2 holds and all its subgroups are amenable, close their family under intersections, adding the trivial group.
These are again amenable.
Split each solution function into a sum of functions on the prescribed cosets by assigning each position to one coset containing it.
Replace each piece \(y a\) by (4) for its subgroup, now with representatives in \(G\).
In the equations, right multiplication by group elements just changes the representatives.
The same partition argument respects every resulting zero sum, including the polynomial right sides as terms on singleton cosets.
It does not require any map on all functions on \(G\).
This gives condition 3.

### Graph outputs

For \(x\in R_J\cap\sum_i U[C_i]\) take the finite graph equations of [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) for \(x^*\) over \(J\).
Take adjoints of the equations and fix the input at the identity.
This gives a system (1) over \(\mathbb C J\) with output \(x\) in every affiliated solution over \(J\).
Use its actual solution in \(U_J\) as one over \(G\), prescribing the listed cosets at the output and \(J\) elsewhere.
By the implication from 1 to 2 and restriction to \(J\), it has an ordinary function solution with the output supported in \(\bigcup_i(J\cap C_i)\).
In \(J\) the intersected cosets have amenable subgroups.
Condition 3 over \(J\) now gives a solution with the output in \(\sum_i E[J\cap C_i]\).
This output still equals \(x\).
The reverse inclusion in (2) follows from the actual subgroup inclusions.

When group-ring matrix ranks have a common finite denominator, the same denominator works for ranks over the regular closure by the graph equations of C516.
Indeed the rank of an output map on the kernel is the nullity of the equations minus the nullity with that output set to zero.
Thus the rank metric on the regular closure is discrete, giving \(E=R\) as claimed.
The denominator passes to subgroups by right cosets, and on an amenable group with this denominator [C418](Yin_C_A0418_v1.md#group-ring-columns-and-fractions) gives \(D=R\).
Here the nilpotence bound follows also by counting strict kernel increases of powers of a nilpotent with this rank denominator.
Applying this inside \(J\) and its subgroups in (2) gives (3), since each rational term over an intersection already belongs to \(D_J\).

## Current assessment

[Selected decision](#decision-reviewed-amenable-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:23 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coset-supported linear equations over arbitrary groups, the module characterization and intersections on amenable groups with the stated rank qualifications. |
| argument | [Argument](#argument) | Polynomial obstruction by a finite support, finite kernel columns and rank completeness, compatible extensions and fixed graph outputs. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Removing polynomial positions outside a finite union of cosets, using two lists and adjoints. |
| dependency | [C714](Yin_C_A0714_v1.md#decision-reviewed-scalar-parameters) | Completeness of the tracial rank metric on the affiliated algebra. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Density of polynomial kernel columns on amenable groups. |
| support | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | Ideal criterion IV.3.8, used on the right with its argument recalled. |
| dependency | [C418](Yin_C_A0418_v1.md#decision-reviewed-exact-windows) | Nonamenable column injection of Bartholdi and equality of regular and division closures for the indicated amenable groups. |
| support | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Partition and compatibility for translates, here adapted to arbitrary function spaces. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed graph systems and ranks from output constraints. |
| support | [C2746](Yin_C_A2746_v1.md#decision-reviewed-free-coset-sums) | Free subgroup comparison. |

### Decision reviewed-amenable-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-31T13:28 |
| status | proved |
| reason | The independent review verifies the finite polynomial obstruction, the right module criterion in both directions and the compatible maps for finite families. In the intersection formula the ambient cosets may have nonamenable subgroups. The division closure conclusion uses the additional rank denominator hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coset-supported linear equations over arbitrary groups, the module characterization and intersections on amenable groups with the stated rank qualifications. |
| argument | [Argument](#argument) | Polynomial obstruction by a finite support, finite kernel columns and rank completeness, compatible extensions and fixed graph outputs. |
| dependency | [C1928](Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Removing polynomial positions outside a finite union of cosets, using two lists and adjoints. |
| dependency | [C714](Yin_C_A0714_v1.md#decision-reviewed-scalar-parameters) | Completeness of the tracial rank metric on the affiliated algebra. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Density of polynomial kernel columns on amenable groups. |
| support | [Hun74](../audits/literature/Hun74/Yin_U003.md#proof-audit) | Ideal criterion IV.3.8, used on the right with its argument recalled. |
| dependency | [C418](Yin_C_A0418_v1.md#decision-reviewed-exact-windows) | Nonamenable column injection of Bartholdi and equality of regular and division closures for the indicated amenable groups. |
| support | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Partition and compatibility for translates, here adapted to arbitrary function spaces. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Fixed graph systems and ranks from output constraints. |
| support | [C2746](Yin_C_A2746_v1.md#decision-reviewed-free-coset-sums) | Free subgroup comparison. |
| review | [R2732](../audits/reviews/Yin_R_A2732_v1.md#finding) | Full independent verification of the equations, module criterion and intersection formulas. |

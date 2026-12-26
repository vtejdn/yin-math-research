---
author: Yin
---

# A common algebra determined by the off-diagonal kernels, with simultaneous inversion

A long list of intertwining systems with a fixed gap admits a reduction to a common finite-dimensional algebra by [C1996](Yin_C_A1996_v1.md#consequences-for-kernels-and-lists).
Here the algebra can be taken to consist of **all** families of actions compatible with specified parts of the off-diagonal kernels.
On a shorter list every compatible family extends uniquely.
This has a consequence for a matrix over the common algebra, even between distinct projective modules.
Surjectivity at the sources and injectivity at the targets on a prescribed small fraction of the list force a single inverse in the algebra.
The fraction can be arbitrarily small and the bound on the algebra dimension does not depend on it.

I obtained the estimates for Yin on 26 December 2026 UTC on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) for the [ordinary tensor comparison of C541](Yin_C_A0541_v1.md#scope-of-the-comparison) in [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract).
The question is whether such lists can have unbounded length.
The result gives constraints on both the action and the multiplicities without bounding the latter.

## Statement

### Systems and the selected kernels

Use the notation of [C1996](Yin_C_A1996_v1.md#statement) for \(n\) sources \(X_j\) and \(n\) targets \(Y_i\) of a complex unital algebra \(\mathcal A\), with matrix sizes \(d_j,e_i\) and possibly different finite tracial von Neumann algebras \(\mathcal M_j,\mathcal N_i\).
The coefficients may be affiliated.
For finite matrices alone one can take every coefficient algebra to be \(\mathbb C\).
Use the product tracial state on the two coefficient algebras with one opposite and sum on the matrix diagonals.
For each pair \(i,j\), \(h_{ij}\) is the dimension of the simultaneous kernel of
\[
                      Y_i(a) Z=Z X_j(a)\qquad(a\in\mathcal A).
\]
Here \(Z\) denotes an \(e_i\)-by-\(d_j\) array of affiliated entries over \(\mathcal N_i\bar\otimes\mathcal M_j^{\rm op}\), with the right coefficients acting by the transposed opposite convention.
Write \(h_{ij}/(d_j e_i)\) for the normalized dimension.

Assume \(h_{ii}=0\) and \(h_{ij}/(d_j e_i)\ge\delta>0\) for \(i\ne j\).
Fix integers
\[
               m>2/\delta,\qquad K\ge2,\qquad L\ge 2m .
\]
For \(n\) sufficiently large depending only on \(m,K,L\), one can select a list \(I\) of \(s\) indices with
\[
                        KL\le s\le L K^{2m^2+1}.                     \tag{1}
\]
For each ordered pair \(i\ne j\) in \(I\) one can select a subprojection \(q_{ij}\) of its intertwining kernel, of normalized dimension at least
\[
                         h_{ij}/(d_j e_i)-2/m .
\]
Let \(P_{ij}\) in \(M_{d_j}(\mathcal M_j)^{\rm op}\) and \(S_{ij}\) in \(M_{e_i}(\mathcal N_i)\) be its least supports on the individual factors.
Thus \(q_{ij}\le S_{ij}\otimes P_{ij}\), with \(P_{ij}\) on the opposite side.
For every \(J\subseteq I\) of size at least two take
\[
        P_j^J=\bigvee_{i\in J\setminus\{j\}}P_{ij},\qquad
        S_i^J=\bigvee_{j\in J\setminus\{i\}}S_{ij}.                 \tag{2}
\]
These define quotients of the source modules and submodules of the target modules as in C1996.
Use the ambient traces on the projected modules without renormalizing.

### The algebra and its restrictions

Define \(B_J\) to consist of all families of affiliated endomorphisms \(X_j',Y_i'\) of the respective modules in (2), \(i,j\in J\), satisfying
\[
                Y_i' Z=Z X_j'\qquad
       \text{on the image of }q_{ij},\quad i,j\in J,\ i\ne j .      \tag{3}
\]
Use ordinary multiplication, including at the sources, before taking the transposed opposite to impose (3).
Endomorphisms here refer to the ambient right affiliated column modules, with no initial commutation requirement.
The original actions descend to a unital map \(\mathcal A\to B_J\).
For these representations of \(B_J\) the diagonal kernels stay zero.
Each off-diagonal kernel contains \(q_{ij}\) and embeds into the original kernel by the quotient and inclusion.
This preserves the ranks of individual maps in the finite matrix case.

For \(|J|\ge2m\),
\[
                       \dim_\mathbb C B_J\le 2m^2.                 \tag{4}
\]
At each individual source or target the image has dimension at most \(m\), and every nonzero action there has rank at least \(d_j/m\) or \(e_i/m\), respectively.
For \(J'\subseteq J\), \(|J'|\ge2\), the maps onto the further source quotients and the inclusions of the smaller target submodules induce a restriction homomorphism \(B_J\to B_{J'}\).
It is injective when \(|J'|\ge2m\).
We can arrange that
\[
                B_I\ \longrightarrow\ B_J
               \quad\text{is an isomorphism whenever }|J|\ge s/K . \tag{5}
\]
Here \(s/K\) is an integer.

### A consequence for all matrices

Put \(B=B_I\).
Let \(p\in M_a(B), r\in M_b(B)\) be any idempotents, and let \(T=rTp\in M_{b,a}(B)\).
Test it between the indicated images of the idempotents in each source and target of (2) for \(I\).
All tests are on affiliated columns, so surjectivity requires no lower Hilbert norm bound.
If there are at least \(s/K\) indices \(j\) for which **both**
\[
        T\text{ is onto at source }j,\qquad
        T\text{ is one-to-one at target }j,                           \tag{6}
\]
then there is \(U=pUr\in M_{a,b}(B)\) such that
\[
                              TU=r,\qquad UT=p .                    \tag{7}
\]
The same list and algebra work simultaneously for all sizes and all such tests.
In particular, for a fixed choice of \(p,r\) and **any finite-dimensional linear family** of \(T\)'s, allow different members of the family in (6) at the qualifying indices.
One can still obtain (7) for a single member of the family, including for tracial coefficients.

For example, two inequivalent idempotents cannot have such a family passing the two respective one-sided tests at this many indices, even if the choices for the two tests are made separately at a given index.
No assumption of a bound on the sizes of the idempotents is needed.

## Argument

### What is retained at a pair

Apply [the two-sided optimization of C1996](Yin_C_A1996_v1.md#enlarging-the-test-projections-while-keeping-the-maximizers) to each ordered off-diagonal pair of the entire initial list, with both penalties \(1/m\).
Take the projections after passage to the two least supports there.
They give the asserted dimensions, and we keep these same \(q_{ij}\) throughout.
An action satisfying (3) preserves the least supports on the two sides, taking the opposite action on the source.
For example if \(x=(X'_j)^{\rm op}\) and \(y=Y_i'\), extending both by zero on the complementary modules, then
\[
       (1\otimes (1-P_{ij})x) q_{ij}
                      =(y\otimes(1-P_{ij})) q_{ij}=0.
\]
Thus the kernel of \((1-P_{ij})x\) dominates \(P_{ij}\).
The analogous assertion holds on the first leg.
Vanishing on the selected support on one side implies vanishing on the other by the same least support argument.
All joins of the corresponding invariant projections stay invariant by the kernel argument of C1996.
These facts give the stated homomorphisms and the compatibility of successive restrictions.
The product rule for (3) uses commutation of the two legs and the reversed product on the source leg.
In particular \(B_J\) is a unital algebra.

For the original actions the same calculations give the map from \(\mathcal A\).
Extending a solution on the cut by the quotient and inclusion gives an original solution by invariance.
This proves the kernel assertions, including the zero diagonal.

Consider the image of \(B_J\) on the two selected supports of just one edge \(i,j\).
Every nonzero action has normalized rank at least \(1/m\) there, using the original matrix sizes.
Indeed the lower estimates [C1996 (6)](Yin_C_A1996_v1.md#enlarging-the-test-projections-while-keeping-the-maximizers) concern **all** cuts of the two least supports in the enlarged factors.
They depend on \(q_{ij}\), with no restriction on the algebra of the new actions.
Applying them to the initial supports of any two corresponding nonzero actions in (3) bounds the common rank on \(q_{ij}\) below by \(r_x/m,r_y/m\), where \(r_x,r_y\) are the respective normalized ranks.
The product of final supports gives the upper bound \(r_x r_y\).
This gives the claim.

The image dimension bound of \(m\) holds even at a vertex with all its incident edges together.
To see this, fix \(J\) and a target \(i\).
For any invariant subprojection \(D\le S_{ij}\) for the actions of \(B_J\), use \(b(S)\) for the dimension of the algebra image on \(S\).
One has
\[
                 b(S_{ij})-b(D)
                     \le m\tau_{\rm side}(S_{ij}-D),                \tag{8}
\]
with \(\tau_{\rm side}\) normalized on the original target.
In fact [C1996 (8)–(9)](Yin_C_A1996_v1.md#from-the-tests-to-the-separate-choices) need just (3), the least supports and the lower cut estimates for these same kernel projections.
For any finite independent list vanishing on \(D\), their restrictions on the opposite source support are independent by equality of the two annihilators.
The small free projection test in that proof for \(k\) independent restrictions gives \(kt/m\le t\tau_{\rm side}(S_{ij}-D)\) for some \(t>0\).
First take \(D=0\) to get finiteness and then apply this to a basis of the kernel of restriction to \(D\).
This proves (8).
If \(S\) is a previous join, the increase in image dimension upon adjoining \(S_{ij}\) is at most \(b(S_{ij})-b(S\wedge S_{ij})\), since a family vanishing on \(S\) kills the meet.
This also gives finiteness by induction.
The right side of (8) for the meet is \(m\) times the increase in normalized trace.
Sum from zero to get the bound \(m\).
Interchange legs for each source.
Any action nonzero on a join is nonzero on at least one incident support, proving the rank assertions on joins.

### Determination by any \(2m\) indices

Use the order of the original indices.
Call an ordered pair zero for an element of \(B_J\) if the action on its two individual supports is zero, equivalently if either one is zero.
We arrange a property at each source and each target for the edges to its left, and separately for the edges to its right.
Within one such set any \(m\) zero edges force every edge in that set to be zero.

For this use [the finite coloring argument of C1918](Yin_C_A1918_v1.md#counting-at-one-point), with [Ramsey's finite theorem](../audits/literature/Ram30/readme.md#yin) for attribution.
Color an \((m+1)\)-subset by four rounded numbers.
For the first and last index separately as distinguished index take the normalized trace of the join of the \(m\) supports at that source, and likewise at that target.
Use a partition of \([0,1]\) into intervals of diameter less than \(1/(m(m+1))\).
Pass to a homogeneous set, of any required finite length given sufficiently many original indices.
In particular at a fixed vertex all \(m\)-fold joins on one side in the order have traces differing by less than \(1/(m(m+1))\).

For any \(m+1\) neighbors on that side, the decrease in normalized trace on removing one of their supports is at most \(1/(m+1)\) for at least one choice of removal.
Indeed each decrease is at most the gain when that support was added in any fixed ordering, by submodularity of trace of joins.
Those gains sum to at most one.
Hence the decrease for **every** removal is strictly less than \(1/m\).
If \(m\) edges are zero, the action kills the corresponding join.
Its restriction to the extra support has rank bounded by this trace difference, by intersecting with the join and using the dimension formula.
The individual rank lower bound forces that edge to be zero too.
This proves the property uniformly for elements of all the algebras on sublists.

Suppose an element of \(B_J\) restricts to zero on \(J'\) with at least \(2m\) indices.
All edges between these indices are zero.
For each of the largest \(m\) indices of \(J'\), all edges to lower indices in \(J\) are zero since there were at least \(m\) lower indices in \(J'\).
This applies in both directions.
Likewise the smallest \(m\) indices have zero edges to all higher indices.
Take any \(i<j\) in \(J\).
If at least \(m\) indices of \(J'\) exceed \(i\), then the largest \(m\) give zero edges at \(i\) to higher indices, forcing both edges between \(i,j\) to be zero.
Otherwise at least \(m\) indices of \(J'\) are at or below \(i\), so use the smallest \(m\) at \(j\) in the other direction.
All the actions vanish by (2).
This proves injectivity.
On \(2m\) indices the actions on the sources alone determine those on the targets by (3) and (2).
Each of the \(2m\) source images has dimension at most \(m\), proving (4) by restriction.

### Extension from sublists

Now color subsets by their algebra dimensions, simultaneously for sizes \(2m\) through \(L K^{2m^2+1}\).
All these sets of colors are finite by (4).
Pass to a homogeneous list of the largest indicated length by the same finite coloring result.
Write \(b_j\) for the common dimension on its \(j\)-subsets.
These dimensions are nonincreasing by injectivity of restriction.
Between the \(2m^2+2\) sizes
\[
                        L,\ LK,\ \ldots,\ L K^{2m^2+1}
\]
there must be a consecutive pair with the same dimension, since there are at most \(2m^2+1\) possible values.
Use the larger size for \(s\) and select any \(s\) indices as \(I\).
All dimensions from \(s/K\) to \(s\) agree, proving (5) by injectivity.

### Inversion in the common algebra

Retain \(J\) of size \(s/K\) satisfying (6).
Use (5) to work in \(B_J\).
Source surjectivity passes to the further quotients in (2), and target injectivity passes to the smaller submodules.
This holds on the images of the idempotents too.
Indeed a vector under a quotient in the image of an idempotent can be lifted by applying that idempotent to any lift.
For a submodule the idempotent image is the intersection with the old image, since the idempotent fixes its image.

Write \(\pi_j\) for the projection on the usual source side corresponding to \(P_j^J\).
For a column \(\xi\) in \(\pi_j L^0(\mathcal M_j)^{d_j}\), if \(Z\xi=0\) for every \(Z\) from the selected \(q_{ij}\) and all \(i\ne j\) in \(J\), then \(\xi=0\).
Indeed the transposed opposite row of \(\xi\) kills each \(q_{ij}\) on the source leg.
Its kernel therefore contains \(P_{ij}\) by least support, hence \(P_j^J\).
Returning from the opposite gives \(\pi_j\xi=0\).
Dually a row \(\eta=\eta S_i^J\) at a target with \(\eta Z=0\) for all incoming selections is zero.
Both observations apply one component at a time to repeated columns and rows.

If \(\xi\) is in the source kernel of \(T\) on the image of \(p\), apply each \(Z\) to all its components.
The resulting array lies on the target image of \(p\) and is killed by the target action of \(T\), by (3).
Here a component \(Z\xi_l\) has entries in the product affiliated algebra, with the source entries acting on the right in the stated convention.
Injectivity on the target image persists on these entries since a left inverse there exists by the relative inverse on the supports.
It follows that \(Z\xi_l=0\) for each component, hence \(\xi=0\).
For the other direction consider any target row \(\eta=\eta r\) killing \(T\).
For every incoming \(Z\), applying \(Z\) on the right to its components gives a row fixed on the right by the source \(r\) and killing the source \(T\).
A right inverse onto that image exists by surjectivity and regularity, so this row is zero.
Thus \(\eta=0\).
This gives target surjectivity, since any proper image inside the \(r\)-image has a nonzero annihilating row there by taking a complement and composing a coordinate with the projection onto that complement and with \(r\).
All the relative inverse arguments use the [affiliated column identities of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
They work for idempotent images by using their range projections first.

We now have actual inverse matrices on all the indicated images at \(J\).
Extend them to the entire columns by first applying \(r\), obtaining \(U=pUr\) at each vertex.
These matrices respect (3) entrywise.
Indeed for \(Z\) on any selected edge let \(Z_c\) mean \(c\) copies on the diagonal.
Using the source and target subscripts for evaluations gives
\[
 U_i Z_b=U_i r_i Z_b=U_i Z_b r_j
      =U_i Z_b T_j U_j=U_i T_i Z_a U_j
      =p_i Z_a U_j=Z_a U_j .
\]
Thus every entry gives a family in \(B_J\), proving (7) there and hence in \(B\) by (5).

Finally, a finite collection of one-sided tests feasible separately on a linear family is feasible simultaneously.
Along a line starting at a successful member, all but countably many parameters still pass that particular test.
For injectivity compose on the left with a left inverse at the starting point to obtain the identity plus a scalar multiple of a fixed endomorphism of the domain.
Distinct eigenvalues with positive-dimensional kernels give independent submodules on each finite sublist by polynomial interpolation, so there are at most countably many.
Outside those parameters the endomorphism of this finite corner is an affiliated unit.
The surjective case uses a right inverse and the endomorphism of the codomain.
For a new test take the line through an old common choice and a successful choice for the new test, using both endpoints for this countable exclusion.
Induction gives (6) on the necessary set for a single matrix, as claimed.

## Current assessment

[Selected decision](#decision-reviewed-compatible-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:43 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Selections with a prescribed fraction, the full algebra of compatible actions, restriction isomorphisms, all projective matrix tests and the common member of a linear family. |
| argument | [Argument](#argument) | Whole proof of (1)–(8), rank and dimension estimates for new actions, simultaneous thinning, inversion, and one-sided feasibility. |
| dependency | [C1996](Yin_C_A1996_v1.md#decision-reviewed-tracial-actions) | Two-sided variational selection, least supports, all lower cut inequalities in the free enlargements, separation by a small free projection and its application in (8)–(9). |
| dependency | [C1918](Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | The finite coloring argument on prescribed subset sizes. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated column conventions and relative inverse identities for projective tests. |
| support | [Ram30](../audits/literature/Ram30/readme.md#yin) | Attribution of the finite homogeneous set principle proved in C1918. |

### Decision reviewed-compatible-actions

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:51 |
| status | proved |
| reason | I accept the proof. The restrictions use the fixed selected kernels on every retained edge. A common inverse in the family algebra follows even for maps of idempotent images and separately feasible tests in a fixed linear family. The conclusion does not bound the original list length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Selections with a prescribed fraction, the full algebra of compatible actions, restriction isomorphisms, all projective matrix tests and the common member of a linear family. |
| argument | [Argument](#argument) | Whole proof of (1)–(8), rank and dimension estimates for new actions, simultaneous thinning, inversion, and one-sided feasibility. |
| dependency | [C1996](Yin_C_A1996_v1.md#decision-reviewed-tracial-actions) | Two-sided variational selection, least supports, all lower cut inequalities in the free enlargements, separation by a small free projection and its application in (8)–(9). |
| dependency | [C1918](Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | The finite coloring argument on prescribed subset sizes. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated column conventions and relative inverse identities for projective tests. |
| support | [Ram30](../audits/literature/Ram30/readme.md#yin) | Attribution of the finite homogeneous set principle proved in C1918. |
| review | [R1965](../audits/reviews/Yin_R_A1965_v1.md#finding) | Independent verification of the full statement and argument, all choices for the retained supports, both homogeneous selections and the rectangular inverse on projective modules. |

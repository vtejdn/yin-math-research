---
author: Yin
---

# Repetitions on an infinite orbit forced by a large fourth moment

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I tested on 1 January 2027 UTC which points actually require the hypothesis of [C2947](Yin_C_A2947_v1.md#counting-products).
The counting argument can allow arbitrary finite orbits, even when the subgroup of those points is not normal.
The additional point at which many repetitions are necessary lies in a specific kind of nilpotent subgroup.

## Statement

### Counting one orbit

Use \(F,\Sigma,\mathcal W_r,N=e^r\) as in [C2975](Yin_C_A2975_v1.md#left-cosets-of-varying-subgroups), in particular with \(F\) of finite abelianization.
Let \(F\) act by automorphisms of a torsion-free group \(G\).
Call a point periodic if its \(F\)-orbit is finite and write \(K\) for the subgroup of periodic points.
Fix \(x\in G\) and put
\[
  D_x=\langle v(x)^{-1}v'(x):
                  m(v)=m(v')\rangle ,
\]
where \(v,v'\) are positive words and \(m\) records the vector of their letter counts.
Thus \(D_x\) is carried into itself by the positive letters.

Suppose along a sequence \(r\to\infty\) there are subsets \(U_r\subseteq\mathcal W_r\) on which every image of \(x\) occurs at most a fixed number of times.
Suppose at least \(cN^3\) quadruples of words in \(U_r\), for some fixed \(c>0\), satisfy
\[
            w_1(x)^{-1}w_2(x)=w_3(x)^{-1}w_4(x).                    \tag{1}
\]
Then there exist

* a finitely generated nilpotent subgroup \(J\le D_x\) whose commensurability class has finite \(F\)-orbit,
* a point \(z\in J\) with **infinite** \(F\)-orbit,
* costs \(s\to\infty\) on a sequence, sets \(V_s\subseteq\mathcal W_s\) of size at least \(\eta e^s\) for a fixed \(\eta>0\), and finitely generated nilpotent groups \(L_s\) commensurable with \(J\),

such that
\[
             \{w(z): w\in V_s\}\subseteq L_s,\qquad
             |\{w(z): w\in V_s\}|=o(e^s).                            \tag{2}
\]
Here commensurable means that the intersection has finite index in both subgroups.
The points in (2) need not belong to the initial orbit of \(x\).

### Consequences for products

In particular, suppose for each nonperiodic \(z\) in a forward invariant subgroup \(D\) the [large-subset image bound of C2947 (2)](Yin_C_A2947_v1.md#words-and-probabilities) holds.
For \(x\in D\) the count (1) is then \(o(N^3)\) on all sets with any fixed multiplicity bound on \(x\).
On any prescribed subsets of at least \(\eta N\) words, for a fixed finite nonempty list \(S\) of **nonperiodic** elements of \(D\), one can retain at least \(\eta N/2\) words \(U\) with
\[
    \max_{x,y\in S}\|Z_x Z_y^*\|_2=o(N^{-1/2}),\qquad
               Z_x=|U|^{-1}\sum_{w\in U} w(x)                        \tag{3}
\]
for the regular probability trace on \(G\).
For (3) it suffices to have the large-subset bound at each \(x\in S\) and to exclude (2) in the indicated subgroups of each \(D_x\).
No assumption is made on multiplicities at periodic points.

## Argument

### Choosing the coset and the suffixes

Apply the extraction in [C2947, proof of (8)](Yin_C_A2947_v1.md#suffixes-with-a-common-count-vector).
It uses just bounded multiplicities of \(x\), (1), the bound \(|\mathcal W_r|=O(N)\) and torsion-freeness at this stage.
It gives subsets of at least a constant times \(N\) words, with sets of images \(A_r\) contained in left cosets of nilpotent groups \(B_r\) of bounded cyclic series length, and
\[
                      |(A_r^{-1}A_r)^i|=O_i(N)\quad(i\ge1).          \tag{4}
\]
Use that step with the same small product and nilpotent covering inputs as there.
The cardinality of \(A_r\) is bounded below by a positive multiple of \(N\), by the multiplicity bound.
Among all such choices on subsequences take one of least constant height of \(B_r\), as in [C2942](Yin_C_A2942_v1.md#choosing-cosets-on-a-dense-family-of-words).
Height here counts the maximum number of successive infinite indices in a chain of subgroups.
It is bounded by the cyclic series length and strictly decreases on a subgroup of infinite index by [C2774](Yin_C_A2774_v1.md#counting-the-possible-prefixes).
Thus no cosets of such lower height can still contain a positive fraction along a subsequence.

Use the frequent lists \(v_0,\ldots,v_l\) of C2947, with equal counts, and choose one maximizing the height of
\[
                  J=\langle v_0(x)^{-1}v_i(x):1\le i\le l\rangle .
\]
This choice is now within the selected sets giving (4).
There are at least \(c_0 N\) successful prefixes \(u\) on a subsequence, for fixed \(c_0>0\), with all \(uv_i\) in these sets.
Hence \(uJ\le B_r\) and, for every fixed \(z\in J\), the points \(u(z)\) lie in \((A_r^{-1}A_r)^i\) for some fixed \(i\).
The prefixes lie in \(\mathcal W_{r-\ell(v_0)}\).

The class of \(J\) has finite \(F\)-orbit.
For \(J\ne\{e\}\) use the proof through (6) and the successful-prefix estimate of C2947, before the use of its point assumption.
Explicitly, for two further suffixes \(v,v'\) of identical counts that are both successful with a common prefix on a positive proportion of the words, the combined list \(v v_i,v'v_i\) is frequent.
Its difference group contains \(vJ,v'J\) with finite index by maximal height, making the two classes equal.
At each fixed suffix length all remaining exceptions cost \(o(N)\) prefixes, since there are finitely many pairs.
The [conditional atom argument of C2947](Yin_C_A2947_v1.md#an-atom-after-conditioning-on-the-counts) then gives the assertion.
For trivial \(J\) the assertion is automatic.

### Testing auxiliary points in the selected subgroup

Suppose no data in (2) exist with any of the stated subgroups and nonperiodic points.
We describe a consequence for **any** frequent list whose difference group \(J'\) has finite orbit of its commensurability class.
If \(z\in J'\) is nonperiodic, then on every set of at least a constant times \(N\) successful prefixes for this list its images number at least a constant times \(N\), for all large indices along the sequence.

Indeed, if not, pass to a subsequence with \(o(N)\) images.
Retain a positive fraction of prefixes in a single coset of a finite-index normal subgroup stabilizing \([J']\), fixing the coset on a subsequence.
Prepend the same positive word to all of them so that the resulting prefixes lie in the subgroup, possible since the quotient is finite.
This changes the cost parameter by a fixed additive constant and transforms the containing \(B_r\) by a common automorphism.
Write \(w\) for the resulting prefixes.
All \(wJ'\) are now commensurable with \(J'\) and are contained in the transformed nilpotent group.
Their generated subgroup is commensurable with \(J'\).
To see this take the intersection of \(J'\) with all \(wJ'\) at this one index.
It has finite index in each, since the list at each index is finite.
The join can be generated by taking the union of generating sets of the individual subgroups.
Each such generator has a positive power in the intersection, so the image of the intersection spans the rationalized abelianization of the join.
By the finite-index criterion in C2774 the intersection has finite index in the join.
The join is finitely generated and nilpotent.
It supplies \(L_s\) in (2), a contradiction.

We must have \(J\not\le K\).
Suppose instead \(J\le K\).
In the combined list above, the difference group \(J'\) is commensurable with \(vJ\), hence has a finite orbit of classes.
Every \(h\in J'\) has a power in \(vJ\), therefore a periodic power.
If \(h\) were nonperiodic, the previous paragraph would require at least a constant times \(N\) distinct images of \(h\) inside \(B_r\) at successful prefixes for that combined list.
These have distinct powers there by uniqueness of roots, contradicting periodicity of the power.
Thus each such \(J'\) lies in \(K\).
In particular the two suffixes \(v,v'\) now agree on the left coset \(v_0(x)K\).
The same conditional atom proof as for the class of \(J\) gives a finite orbit of this coset.
By [C2975 (2)](Yin_C_A2975_v1.md#cosets-of-the-finite-orbit-subgroup), the images of \(v_0(x)\) under successful prefixes in the coset containing \(A_r\) number \(o(N)\).
This contradicts the multiplicity bound on \(uv_0(x)\).
This argument includes the trivial group \(J\), since a nilpotent subgroup here of height zero is trivial.

Also
\[
                               [J,J]\le K.                          \tag{5}
\]
Otherwise a nonperiodic element there gives at least a constant times \(N\) distinct images in \([B_r,B_r]\), all in \((A_r^{-1}A_r)^i\) for fixed \(i\).
The number of left cosets of \([B_r,B_r]\) meeting \(A_r\) is bounded.
Indeed multiply one point of \(A_r\) per coset on the right by all those images.
These products are distinct and lie in a translate of \((A_r^{-1}A_r)^{i+1}\) by any fixed member of \(A_r\), so use (4).
But \([B_r,B_r]\) has infinite index in the nontrivial torsion-free nilpotent \(B_r\).
If the abelianization were finite, the trivial subgroup would have finite index by the same criterion of C2774.
A densest coset now contradicts minimality of the height, proving (5).

### Rational coordinates for the nonperiodic points

For a finitely generated nilpotent group \(L\) write
\[
                        V(L)=(L/[L,L])\otimes_{\mathbb Z}\mathbb Q .
\]
Finite-index inclusions induce isomorphisms on \(V\).
Here is a verification for the groups used here.
For \(B\le L\) of finite index surjectivity follows by taking powers.
For injectivity, pass to a finite-index normal subgroup \(B_0\le B\) by using the permutation action on \(L/B\).
In \(L/[B_0,B_0]\) the image of \(B_0\) is abelian of finite index.
The derived subgroup of this quotient is finite.
Indeed, going down the lower central series starting with the trivial term, suppose the term of index \(i+1\) is finite for \(i\ge2\).
A commutator of an element of term \(i-1\) and an arbitrary element has a power in term \(i+1\), by taking powers of both entries in the abelian subgroup and computing their commutator modulo term \(i+1\), where the original commutator is central.
Thus term \(i\) modulo term \(i+1\) is a finitely generated torsion abelian group, hence finite.
Finite generation here follows by the cyclic series argument of C2774.
This proves the assertion down to index two, so each element of \([L,L]\) has a power in \([B,B]\).
Any element of \(B\) mapping to zero in \(V(L)\) therefore maps to zero in \(V(B)\).

These inclusion maps identify rational coordinates of commensurable groups by using their intersection.
The identifications compose by using triple intersections.
In particular the stabilizer of \([J]\) acts linearly on \(V(J)\) by the automorphisms followed by these identifications.
For any finite-index subgroup of this stabilizer retain a positive fraction of the successful prefixes in one coset of its normal core, and prepend a common positive word as before.
For the resulting \(w\), the points \(w(z)\) lie in a common nilpotent join commensurable with \(J\).
Their images in \(V\) of that join are precisely the transforms of the coordinates of \(z\) under \(w\), after identification.
Products and inverses within the join give sums and negatives in these coordinates.

Write \(\pi:J\to V(J)\).
The elements of \(\ker\pi\) are periodic by (5), taking powers and using the successful prefixes as above.
Choose a rational subspace \(E\le V(J)\) of smallest dimension invariant under a subgroup of finite index in the stabilizer, with \(\pi^{-1}E\not\le K\).
Such a subspace exists since \(J\not\le K\), and it has positive dimension.
On \(E\otimes\mathbb R\) divide by an invariant proper real subspace of largest dimension, allowing passage to any further subgroup of finite index.
Pass to a normal finite-index subgroup \(F_0\) of \(F\) preserving the chosen spaces.
The representation \(\rho\) on this nonzero quotient is irreducible on every subgroup of finite index in \(F_0\) by maximality.

If the image of \(\rho\) is finite, a subgroup of finite index fixes a nonzero real linear functional on \(E\otimes\mathbb R\) by pullback.
It therefore fixes a nonzero rational functional on \(E\), since the equations have rational coefficients and their span has a finite basis.
Every element of \(J\) whose coordinate lies in the kernel of this rational functional in \(E\) is periodic by minimality.
Choose any nonperiodic \(z\in\pi^{-1}E\).
For a finite symmetric generating set of this last subgroup of finite index, choose a common positive integer \(a\) so that \(g(z)^a\in J\) for each generator \(g\), by commensurability.
The coordinate of \(g(z)^a z^{-a}\) in \(E\) is killed by the functional, by the intersection identification.
Hence \(g(z)^a z^{-a}\in K\).
Moreover \(z^{-a}g(z)^a\) has the same coordinate, so this latter element also belongs to \(K\).
Therefore the coset \(z^aK\) has finite orbit.
The last assertion of C2975 now contradicts the required number of distinct images of \(z\) inside \(B_r\).

### Controlling the projections even with repeated values

It remains to consider infinite image.
Choose \(z\in\pi^{-1}E\) with nonzero projected vector \(v\), possible since \(\pi(J)\cap E\) spans \(E\).
Its vector orbit under \(F_0\) is infinite.
Indeed a finite orbit would make a finite-index subgroup fix \(v\), hence act trivially by irreducibility on that subgroup, contradicting infinite image.
Consequently \(z\) is nonperiodic, since even a finite orbit of \(z\) under \(F_0\) would make its stabilizer fix \(v\).

Use the successful prefixes normalized into \(F_0\) as above, and let \(B\) denote the set of their distinct images of \(z\).
Then
\[
                            |B|\gtrsim N,\qquad |B^{-1}B|=O(N).
\]
The first bound is the large image property already proved under the assumption excluding (2), and the second follows from (4) and the common change of prefix.
In the real quotient these points map to nonzero vectors \(\rho(w)v\).
On the subgroup they generate the projection is additive by the rational coordinate construction, since the coordinates all lie in \(E\).
We do not assume one-to-one projection.

No single projected vector accounts for a positive fraction of \(B\) on a subsequence.
The elements of \(F_0\) producing that vector lie in a coset of the stabilizer of \(v\) in \(F_0\), of infinite index even in \(F\).
Use [C2975 (1)](Yin_C_A2975_v1.md#left-cosets-of-varying-subgroups) at the shifted cost parameter.
On the other hand [C2947 (9)](Yin_C_A2947_v1.md#norms-in-an-interval-of-costs) gives either vanishing probability in all annuli of norm ratio three, uniformly in their location, or a Euclidean norm making the action isometric.
We apply the two counting arguments of [C2941](Yin_C_A2941_v1.md#two-elementary-bounds-for-a-finite-set) before identifying equal projected vectors.

In the first case choose a median \(R>0\) of the projected norms counted on \(B\).
Above \(2R\), successively take a point of smallest remaining norm \(t\) and delete through \(3t\).
Each chosen point \(b\) gives the differences \(a^{-1}b\) for the at least \(|B|/2\) elements \(a\) of norm at most \(R\).
These sets are disjoint between choices because the projected norms lie in disjoint intervals \([t-R,t+R]\).
Thus there are only boundedly many choices.
Together with \([R,2R]\) the removed annuli contain at least half the points.
One annulus therefore receives at least a constant times \(N\) words, contradicting (9) since each such word has probability at least a constant times \(1/N\).

In the second case the projected points lie on one Euclidean sphere.
Some nonzero projected difference is realized by a single group difference on at least a constant times \(N\) ordered pairs.
Indeed the pairs with equal projections number \(o(N^2)\) by the fiber bound and there are only \(O(N)\) group differences.
For a fixed difference the first points are distinct, and project to the intersection of the sphere with its translate by that nonzero vector.
This is a sphere of lower affine dimension or a single point by subtraction of the squared distance equations.
Here one may work inside the current affine span since the difference belongs to its direction space.
Iterating on the retained first points preserves the lower bound by a positive constant times \(N\) at every one of the boundedly many steps, and the difference set remains of size \(O(N)\).
A single projected value would then carry a positive fraction, again impossible.
This proves the assertion (2).

### Applying the count

The large-subset hypothesis prevents (2) since \(D_x\le D\) when \(x\in D\).
For (3) use the thinning by multiplicities in [C2947](Yin_C_A2947_v1.md#summing-the-probabilities) just for the finite list \(S\).
No periodic point occurs on that list.
The count (1) is \(o(N^3)\) for each element on the remaining words.
Cauchy–Schwarz on the two difference counts as in [C2942 (12)](Yin_C_A2942_v1.md#a-length-difference-avoiding-all-matches) gives (3).
This last argument only needs the indicated bounds on \(S\) and the exclusion of (2) for the specified auxiliary points.

## Current assessment

[Selected decision](#decision-reviewed-nonperiodic-points)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A nonperiodic point with many repetitions in a nilpotent subgroup is necessary for a large fourth moment, with a consequence for product norms allowing arbitrary periodic points. |
| argument | [Argument](#argument) | The maximal family of suffix differences, detection of a periodic coset, rationalization on a common subgroup and two Euclidean estimates with multiplicities. |
| dependency | [C2975](Yin_C_A2975_v1.md#statement) | Uniform escape from cosets of infinite-index subgroups and the nilpotent coset estimate for a periodic coset or power. |
| dependency | [C2947](Yin_C_A2947_v1.md#decision-reviewed-comparable-probabilities) | Extraction at bounded multiplicity, equal-count suffixes, conditional atoms, the norm alternatives for real representations and thinning. |
| dependency | [C2942](Yin_C_A2942_v1.md#decision-reviewed-two-lengths) | Minimal height, count of mixed products and the finite set reduction. |
| dependency | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Height, cyclic series, unique roots and the finite-index criterion by rational abelianization. |
| support | [C2941](Yin_C_A2941_v1.md#decision-reviewed-moving-classes) | Euclidean annulus and sphere counts adapted here to noninjective projection. |

### Decision reviewed-nonperiodic-points

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:56 |
| status | proved |
| reason | The maximal list first forces a finite orbit of classes. A periodic coset would give too few distinct images by C2975. Rationalization on the common nilpotent join then lets the annulus and sphere counts take place before projection, allowing repeated projected values. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A nonperiodic point with many repetitions in a nilpotent subgroup is necessary for a large fourth moment, with a consequence for product norms allowing arbitrary periodic points. |
| argument | [Argument](#argument) | The maximal family of suffix differences, detection of a periodic coset, rationalization on a common subgroup and two Euclidean estimates with multiplicities. |
| dependency | [C2975](Yin_C_A2975_v1.md#decision-reviewed-varying-cosets) | Uniform escape from cosets of infinite-index subgroups and the nilpotent coset estimate for a periodic coset or power. |
| dependency | [C2947](Yin_C_A2947_v1.md#decision-reviewed-comparable-probabilities) | Extraction at bounded multiplicity, equal-count suffixes, conditional atoms, the norm alternatives for real representations and thinning. |
| dependency | [C2942](Yin_C_A2942_v1.md#decision-reviewed-two-lengths) | Minimal height, count of mixed products and the finite set reduction. |
| dependency | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Height, cyclic series, unique roots and the finite-index criterion by rational abelianization. |
| support | [C2941](Yin_C_A2941_v1.md#decision-reviewed-moving-classes) | Euclidean annulus and sphere counts adapted here to noninjective projection. |
| review | [R2967](../audits/reviews/Yin_R_A2967_v1.md#finding) | Independent review of the counting assertion and product bounds, including the localized quantifiers, finite-index comparisons, periodic-power case and projected multiplicities. |

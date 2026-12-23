---
author: Yin
---
# A common cyclic coefficient field for hyperbolic groups with torsion

Fix a dimension bound for proper actions and a common multiple of the finite subgroup orders.
On every word-hyperbolic group within those bounds we can enlarge the group ring to a regular ring with one common rank denominator.
At every maximal infinite virtually cyclic subgroup the intersection of this ring with the affiliated algebra is described by the same field of measurable functions.
This includes the case where a generator is conjugate to its inverse or its centralizer contains a nontrivial finite subgroup.

I developed this argument for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract) along [S2](../strategies/Yin_S_A0002.md#route).
It combines the [linear bound of C1409](Yin_C_A1409_v1.md#statement) with the [concave rank function of C1367](Yin_C_A1367_v1.md#a-concave-rank-function).
The new issue is to extract individual coefficients on cyclic subgroups of arbitrarily large index without accumulating these indices in the denominator.

## Statement

Let \(n\ge2,\ h\ge1\) be integers, \(m=\lfloor n/2\rfloor\), and set
\[
             N=(h!)^2,\qquad K=2hN,\qquad
             L=2h K!\, B(h,m)                                     \tag{1}
\]
with \(B\) from [C1409, (1)](Yin_C_A1409_v1.md#statement).
Let \(\mathcal A\) consist of word-hyperbolic groups \(A\) admitting a model of dimension at most \(n\) for proper actions, with all finite subgroup orders dividing \(h\).
Write \(M_A=\mathcal N(A)\) and \(U_A=L^0(M_A)\).
Use the regular trace summed on matrix diagonals.
A regular closure below is the actual star-regular closure inside the indicated affiliated algebra, equivalently closure under the ring operations, adjoints and relative inverses.

There is a conjugation-stable subfield \(\mathscr F\) of the measurable complex functions on the circle, modulo equality almost everywhere for Haar measure, containing the complex rational functions, with the following properties.

* It is stable under \(f(z)\mapsto f(\omega z^b)\) for every nonzero integer \(b\) and every root of unity \(\omega\).
  For \(a\ge1\) one has the direct decomposition
  \[
                 \mathscr F=\bigoplus_{j=0}^{a-1}
                           z^j\{f(z^a):f\in\mathscr F\}.             \tag{2}
  \]
* For each \(A\in\mathcal A\) there is a unital rank-closed regular star-subring \(B_A\subset U_A\) containing \(\mathbb CA\) with all its finite matrix ranks in \(L^{-1}\mathbb Z\).
  For each maximal infinite virtually cyclic subgroup \(E\le A\), and **any** infinite cyclic subgroup \(C=\langle c\rangle\le E\) of finite index,
  \[
                 B_A\cap U_E=\bigoplus_{g\in C\backslash E}
                                \mathscr F(c)\,g .                  \tag{3}
  \]
  Here one representative is used per coset, and functions of \(c\) use measurable functional calculus.
  The unitary of an infinite-order element has Haar distribution.

The uniform denominator in (1) is intended for finiteness.
In the torsion-free setting there is the sharper construction of [C1367](Yin_C_A1367_v1.md#the-rank-assertion).

## Argument

### The elementary subgroups

For any infinite-order \(a\in A\), the subgroup \(C=\langle a\rangle\) is quasiconvex and the integer orbit is a quasi-geodesic by [Bridson and Haefliger, III.Γ.3.6 and III.Γ.3.10](../audits/literature/BH99/readme.md#yin).
The commensurator \(E\) of \(C\) contains \(C\) with finite index.
Indeed, for \(g\) in the commensurator there are nonzero \(l,r\) with \(a^l g=g a^r\).
Consider the quadrilateral with opposite sides joining the powers \(a^{-lj},a^{lj}\) and their right multiples by \(g\), respectively.
The second geodesic stays near \(gC\) uniformly and passes uniformly close to \(g\).
For the latter assertion, at successive vertices choose nearest points of \(gC\), taking the actual endpoints there.
The successive exponents differ by a bounded amount by quasiconvexity and the quasi-isometric embedding, and they go from \(-rj\) to \(rj\).
The two short sides have length equal to the word length of \(g\).
For fixed \(g\) and sufficiently large \(j\) the point near \(g\) is far from them.
Thin quadrilaterals and quasiconvexity now put \(g\) within a uniform distance of \(C\), proving the claim by finiteness of balls.

Commensurability of subgroups is transitive, and two infinite virtually cyclic subgroups with infinite intersection are commensurable.
Thus \(E\) is the unique maximal virtually cyclic subgroup containing \(a\), is almost malnormal and is quasiconvex by its finite distance from \(C\).
Two different maximal such groups intersect in a finite group.
All assertions include the case \(E=A\).

For each \(A\) choose one \(E_i\) per conjugacy class of these groups.
In each \(E_i\) use [C1409, (4)](Yin_C_A1409_v1.md#a-line-for-a-virtually-cyclic-group) to choose a homomorphism
\[
              \phi_i:E_i\to D_\infty,\qquad
              C_i=\langle c_i\rangle\triangleleft E_i,\qquad
              \phi_i(c_i)=t^N,\qquad [E_i:C_i]\le K .
\]
The kernel of \(\phi_i\) is finite.
Embed \(E_i/C_i\) by its regular permutations with fixed extra letters in \(D=S_K\), and write \(\alpha_i:E_i\to D\) for this map.
In the family include \(\mathbb Z\) with its one incidence \(E_i=\mathbb Z\).
For this particular group we also specify how to use the ordinary generator below.

### Extracting coefficients

If \(C\) is cyclic normal of finite index in \(E\), every affiliated element of \(U_E\) has a unique sum \(\sum_g f_g(c)g\) for \(g\in C\backslash E\).
Indeed the finite coset matrix representation of [C399 v4](Yin_C_A0399_v4.md#coset-matrices-and-finite-index) identifies bounded operators by their coefficient column over \(M_C\), with the corresponding conjugations when changing sides.
The same is true for affiliated operators by the extended representation, or by clearing a common bounded left multiplier in \(M_C\) for the finitely many entries.
Such a multiplier can be taken strictly positive almost everywhere and may be made invariant under the finite conjugation action by multiplying its translates after taking it at most one.
The bounded expansion follows by grouping Fourier coefficients with the subgroup expectation.
The common multiplier gives the asserted expansion in \(U_E\).
Coefficients other than the identity one reduce to it by right multiplying the element by \(g^{-1}\).

Simultaneously for all the groups, let \(B_0(A)\) be the regular closure of \(\mathbb CA\).
Use one representative per isomorphism class with its choices, transporting the construction to isomorphic copies.
For \(j\ge1\) take as functions of level \(j\) all \(f\) obtained in the following way.
Choose \(A,i\), any positive integer \(q\), and
\[
             a\in B_{j-1}(A)\cap U_{E_i}.
\]
Take \(f(c_i^q)\) to be its identity coefficient for \(C_i^q=\langle c_i^q\rangle\).
Set \(B_j(A)\) equal to the regular closure of \(B_{j-1}(A)\) with all
\[
               f(\omega c_i^b),\qquad i\text{ in }A,\quad
              \omega\text{ a root of unity},\quad b\ne0             \tag{4}
\]
for the functions of level \(j\) from **all** groups.
The integer \(b\) may have either sign.
We must control rank denominators as \(j\) increases.

For each choice producing \(f\), retain a finite expression for \(a\) over its source group using regular operations and finitely many earlier insertions (4), with their own choices.
This is possible since the regular closure uses finitary operations.
Assign a positive integer \(M_f\) to this description, which can vary for the same function.
Denote by \(M\) the least common multiple of the corresponding integers of the earlier insertions in this expression, taking one if there are none.
Use
\[
                                M_f=q N M .                         \tag{5}
\]
These integers will restrict only the powers used in auxiliary virtually cyclic groups.
They will not enter the final rank denominator.

### The auxiliary trees

Use finite bipartite trees with ordinary vertices \(A\in\mathcal A\), and auxiliary vertices
\[
      W=F_W\rtimes D_\infty,\qquad F_W\text{ finite}.
\]
Equip each \(W\) with a specified split projection to \(D\times D_\infty\), preserving its projection to \(D_\infty\) and its chosen dihedral subgroup.
Thus the section contains a copy of \(D\) commuting with the specified translations and reflection.
We can always use \(D\times D_\infty\) itself.
Each edge has group \(E_i\), included in its ordinary vertex, with distinct incidences there using different \(i\).
The auxiliary embedding is arbitrary and injective.
A single vertex is permitted.
Write \(P\) for the tree group with this data and put
\[
       D_P=\operatorname{lcm}\big(2h K!,\ \{2|F_W|: W\text{ auxiliary}\}\big),
       \qquad L_P=B(h,m)D_P .                                      \tag{6}
\]

All edge images are quasiconvex, by the elementary subgroup calculation at an ordinary vertex and finite index at an auxiliary vertex.
Every turn of two distinct edges through an ordinary vertex in the Bass–Serre tree has finite stabilizer, by the choice of incidences and almost malnormality.
Each segment of length three contains such a turn.
Each \(W\) is word-hyperbolic by the finite kernel projection to \(D_\infty\), with finite subgroup orders dividing \(2|F_W|\).
Thus [C1409, part 3](Yin_C_A1409_v1.md#statement) bounds all matrix ranks over the regular closure of \(\mathbb CP\) by the denominator \(L_P\).

Starting with this closure \(S_0(P)\), let \(S_j(P)\) be the regular closure of \(S_{j-1}(P)\) with the following elements at all auxiliary vertices, using each specified translation \(t\).
\[
                    f(\omega t^b),\quad f\text{ of level }j,\quad
                         M_f\mid b,\quad b\ne0.                    \tag{7}
\]
Here and throughout the rotations in (7) are by roots of unity.
We claim that \(L_P\) clears all ranks over \(S_j(P)\).
In enlarging a tree we will preserve the old auxiliary translations.
Then \(S_j(P)\) maps into the new ring at that level by induction and preservation of the affiliated operations under subgroup inclusion.

### Reducing one insertion to a rank function

Induct on \(j\), with the base just proved.
At step \(j\) use [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) to work before the last regular closure, since it preserves a common denominator by integer combinations of nullities.
Induct again, simultaneously over all auxiliary trees, on the number of specified level \(j\) generators in the matrix, counting adjoints with the generator.
The case with none follows from level \(j-1\).
Select \(f(\omega t^b)\) at \(W\) with the source \(A,i,a,q\) and expression in (5).
Linearize the matrix to
\[
                               [\,X,\ Y\,]
\]
up to an integral rank shift, where \(X\) uses only the other generators and \(S_{j-1}(P)\), and \(Y\) has entries among scalars, the chosen generator, its adjoint and their negatives.
Indeed introduce a new coordinate and a defining equation for each intermediate addition or multiplication by an entry.
For each occurrence of the chosen generator or its adjoint, copy the input by a new identity equation first and take just these copied input columns in \(Y\).
Projection to the original input coordinates identifies the enlarged and original kernels over the affiliated ring, giving exactly the number of added coordinates as the rank shift.

For \(W'\) containing \(W\) and a projection \(Q\in M_{W'}\) commuting with \(M_W\) and with subgroup expectation \(s1\) on \(W\), write
\[
                r(s)=\operatorname{rk}_{P*_W W'}
                       [\,X,\ Y(Q I_k)\,],
                   \qquad k=\text{number of columns of }Y .
\]
By [C1367, (4)](Yin_C_A1367_v1.md#a-concave-rank-function), this is well defined on the unit interval, increasing, concave and \(k\)-Lipschitz.
The result holds for arbitrary affiliated coefficients on the two indicated groups, by freeness over \(M_W\).
It still computes the same rank inside any further group containing this amalgam.
Replacing \(W\) in the tree by \(W'\), keeping its old incidences, gives exactly this amalgam by the presentations.
We will attach new ordinary leaves there, sometimes extending these leaves by auxiliary vertices.
These attachments preserve the amalgam as a subgroup by normal forms.

Write \(\phi_i^{(l)}\) for the composite of \(\phi_i\) with \(t\mapsto t^l,\ r\mapsto r\) on \(D_\infty\), where \(l=b/(qN)\) is a nonzero integer.
Use the embedding
\[
               \iota=(\alpha_i,\phi_i^{(l)}):E_i\to D\times D_\infty
                                      \ \le W .
\]
Its kernel is trivial since \(\ker\alpha_i=C_i\) and the translation is injective there.
We have \(\iota(c_i)=t^{b/q}\), with \(\iota(c_i^q)=t^b\).
We also allow embeddings \(g\mapsto(\iota(g),\alpha(g))\) into an extension with a further finite direct factor \(J\), for any homomorphism \(\alpha:E_i\to J\).
The \(W'\) used below always has a section containing \(W\).

In either case attaching a fresh ordinary vertex \(A\) using this embedding puts its copy of \(a\) in level \(j-1\), after the following additional attachments.
For the earlier insertions at the same incidence \(i\), powers of \(c_i\) become powers of \(t^{b/q}\) times a commuting finite-order element.
The spectral projections of the finite-order element are in the group algebra.
On each such projection an earlier insertion thus becomes one of (7) of lower level, since \(M\mid b/q\), with the finite-order factor absorbed in the rotation.
For each other incidence \(i'\) used in the expression, attach a new leaf \(D\times D_\infty\) using \((\alpha_{i'},\phi_{i'}^{(M)})\).
This sends \(c_{i'}\) to \(t^{NM}\) there.
These earlier insertions again belong to level \(j-1\).
All remaining operations giving \(a\) preserve that ring.
The additional leaves just described have finite subgroup orders dividing \(2K!\), so cost no extra factor in (6).

### Extracting a coefficient on many character spaces

For \(a_0\ge1\) write \(\Delta(a_0)=D_\infty/\langle t^{a_0}\rangle\), retaining the reflection even at \(a_0=1\).
Let \(u\) be the order of \(\omega\).
Use the following two finite quotients of \(W\) via the given split projection.
\[
                       H_1=D\times\Delta(|b|),\qquad
                       H_2=\Delta(u|b|).
\]
In the first quotient the kernel on \(\iota(E_i)\) is precisely \(\iota(C_i^q)\).
Indeed its \(D\)-coordinate first forces membership in \(C_i\), and the translation \(t^{b/q}\) has order \(q\) in \(\Delta(|b|)\).
In the second quotient \(t^b\) has order \(u\).

Take any prime \(p\).
For \(a'=1,2\), let \(V_{a'}\) be the additive group of \(l'\) copies of the regular permutation module of \(H_{a'}\) over \(\mathbb F_p\).
Let \(l'\) tend to infinity and put
\[
               V=V_1\oplus V_2,\qquad v=|V|,\qquad W'=V\rtimes W .
\]
This is an allowed auxiliary vertex.
Its finite kernel has order \(v|F_W|\) and it retains the split projection.
Call a character of \(V_{a'}\) good if its stabilizer in \(H_{a'}\) is trivial.
The fraction of good characters tends to one.
Indeed each nonidentity group element fixes a proper subspace of the dual of the permutation module, giving fraction at most \(p^{-l'}\) on the copies.
Thus good pairs of characters occupy a fraction tending to one.
The \(W\)-orbits of these pairs have size at most \(|H_1||H_2|\), independently of \(l'\).

Attach \(A\) using \(\iota\) and make the indicated additional attachments for \(a\).
For a good character \(\chi\) of \(V_1\) let \(e_\chi\) be its minimal character projection.
For the copy of the affiliated element \(a\) we have
\[
                         e_\chi a e_\chi=f(t^b)e_\chi .              \tag{8}
\]
Indeed \(t^b\) acts trivially on \(V_1\), so its measurable functions commute with \(e_\chi\).
Each nonidentity coset in the expansion over \(C_i^q\) sends this projection to an orthogonal one.
This proves (8) even with unbounded coefficients.

Conjugation by \(t^b\) on the good characters of \(V_2\) has cycles of length \(u\).
Take a unitary in \(\mathbb C V_2\) with successive eigenvalues \(1,\omega,\ldots,\omega^{u-1}\) on each such cycle, one elsewhere.
Conjugating \(t^b\) by this unitary multiplies it by \(\omega\) on the sum of the good projections.
This follows by taking the ratio of successive values, and holds for \(u=1\) too.
It therefore implements rotation of its measurable functions on the same reducing space.

Let \(Q\) be the sum of the character projections for any union of \(W\)-orbits of good pairs.
It commutes with \(M_W\) and its expectation on \(W\) is \(s1\), where \(s\) is the fraction of all pairs chosen.
Summing (8) over good \(\chi\), conjugating by the unitary and multiplying by \(Q\) shows that \(f(\omega t^b)Q\) belongs to level \(j-1\) in the enlarged tree.
This also gives its adjoint, since \(Q\) commutes with the translation.
The inner induction and (6) give
\[
                              L_P v\, r(s)\in\mathbb Z.             \tag{9}
\]
Indeed the new denominator divides \(L_P v\) and \(X\) has lost one specified generator.

### An increment disjoint from the chosen characters

Set \(H=E_i/C_i^{qu}\).
This is a finite group and the image \(C_i^q/C_i^{qu}\) has order \(u\).
Use either \(s_0=|H|+1\) or \(s_0=|H|+2\), and \(J=S_{s_0}\).
Let \(\alpha:E_i\to J\) be the regular permutations of \(H\) on the first \(|H|\) letters with the extra letters fixed.
The standard representation of \(J\), the coordinate sum-zero subspace, is irreducible of dimension \(a_0=s_0-1\).
Indeed the difference between a nonconstant vector and a suitable transposition of it gives a nonzero multiple of a coordinate difference, and the translates of this difference span.
On restriction to \(H\) this representation contains the regular representation, as the trivial line removed can be taken from the additional trivial multiplicity.

In that regular representation take a unit vector supported on \(C_i^q/C_i^{qu}\) on which \(c_i^q\) acts by \(\omega\).
For \(u=1\) use the identity vector there.
The translates by elements outside \(C_i^q\) are orthogonal to it.
Thus a rank-one projection \(p_0\in\mathbb CJ\) in the standard block, zero on all other blocks, satisfies
\[
           \alpha(c_i^q)p_0=\omega p_0,\qquad
           p_0\alpha(g)p_0=0\quad(g\notin C_i^q),\qquad
           \tau_J(p_0)=a_0/|J| .                                    \tag{10}
\]

Replace \(W'\) by \(W'\times J\), preserving its projection and section.
Retain the first copy of \(A\) and add a second using \((\iota,\alpha)\), with the corresponding lower-level attachments.
Write \(a'\) for the element from that second copy.
The trivial character projection \(e\) of \(V\) commutes with \(W\) and is orthogonal to \(Q\).
Indeed the first quotient \(H_1\) has at least the reflection, so the first trivial character is not good.
By (10),
\[
                       e p_0 a' p_0 e=f(\omega t^b)e p_0.
\]
To see this directly, \(e\) commutes with the image of \(E_i\), and \(p_0\) reduces the image of \(c_i^q\), namely \(t^b\alpha(c_i^q)\).
Restrict its coefficient functions to this reducing summand and use the vanishing compressions in (10) for every other coset.

Consequently \(Q+e p_0\) gives another allowed restriction with the chosen entry at level \(j-1\).
The \(W\)-expectation is the scalar \(s+a_0/(v|J|)\).
Once again the inner induction applies, giving
\[
                    L_P v|J|\,r\left(s+\frac{a_0}{v|J|}\right)
                                      \in\mathbb Z .                \tag{11}
\]

### Quantizing the slopes

For each \(0<x\le1\) and sufficiently large \(l'\), choose the \(W\)-orbits in (9) so that \(s\le x-1/v\) and \(s\to x\).
This is possible since the good fraction tends to one and each orbit contributes at most \(|H_1||H_2|/v\).
For instance take consecutive orbits in any order until the next would exceed the threshold or the list is exhausted.
The interval with endpoints in (9) and (11) then lies on the left of \(x\) and tends to \(x\).
By concavity its secant slope tends to the left derivative \(r'_-(x)\), by squeezing between left secants and the limiting left slope.
Subtracting the two integrality statements after clearing their common denominator gives
\[
                            L_P a_0 r'_-(x)\in\mathbb Z .
\]
The two consecutive choices of \(a_0\) give \(L_P r'_-(x)\in\mathbb Z\).

This holds at **every** \(x\) in that range.
The left slopes are nonincreasing and lie in \([0,k]\), hence take finitely many values.
In particular \(r\) is affine on a final interval ending at one by continuity and the secant bounds.
Its slope there belongs to \(L_P^{-1}\mathbb Z\).
Take all good pairs in (9).
For sufficiently large \(l'\) the resulting \(s\) lies on this interval, with \(vs\) integral.
It follows that \(L_P v r(1)\) is integral.
Now \(v\) is a power of the freely chosen prime \(p\).
Two distinct primes give \(L_P r(1)\in\mathbb Z\).
This proves both inductions, including the passage to the last regular closure.

### The field and the intersections

For a fixed matrix over \(B_j(A)\) take all finitely many insertions in its expression, including their descriptions.
Embed \(A\) in an auxiliary tree by adding leaves \(D\times D_\infty\) for the finitely many relevant \(i\), using \((\alpha_i,\phi_i^{(M')})\) where \(M'\) is a common multiple of the corresponding \(M_f\).
Then (4) becomes (7), at the respective levels.
These auxiliary leaves cost no increase over \(L\) in (1).
Thus every matrix over \(B_A=\bigcup_j B_j(A)\) has rank in \(L^{-1}\mathbb Z\).
In particular \(B_A\) is rank closed since each rank Cauchy sequence is eventually constant.

Let \(\mathscr F\) be the union of the extracted functions at all levels.
For the ordinary vertex \(\mathbb Z\) with generator \(x\), use \(c_i=x^N\) and \(E_i=\mathbb Z\).
Then
\[
                  \mathscr F=\{f:f(x^N)\in B_{\mathbb Z}\}.
\]
Indeed (4) inserts every extracted function there.
Conversely apply the identity coefficient rule with \(q=1\) to \(f(x^N)\).
Hence \(\mathscr F\) is a regular star-ring containing all rational functions, with the asserted substitution rule.
Its projections form a finite Boolean algebra because each nonzero one has measure at least \(1/L\).
Indeed repeated splitting into nonzero pieces must terminate.
The group of roots of unity acts by rotations on this algebra and therefore acts trivially, since it is divisible and the permutation group is finite.
Invariance under every such rotation forces all nonconstant Fourier coefficients of each indicator to vanish.
Only zero and one remain.
Every nonzero member of the regular ring therefore has full support and has its inverse in the ring.
This proves the field assertion.

Taking all coefficients of \(f(x^N)\) on powers of \(x^{Na}\) gives (2).
For the coefficients at the cosets \(x^{Nj}\) one first multiplies by \(x^{-Nj}\) and uses the identity coefficient rule with \(q=a\).
The other cosets vanish by support, and uniqueness follows by the coset representation.
Similarly the extraction rule at \(E_i\) gives (3) for \(C_i\) and (4) gives the reverse inclusion.
Conjugation transports it to every maximal \(E\).
Changing the cyclic generator to its inverse preserves the field.
By (2) passage to a finite-index subgroup of a cyclic group does not change the coset sum in (3).
Passing to the intersection of two finite-index cyclic groups proves (3) for any such subgroup, with directness again by the finite coset representation.

## Current assessment

[Selected decision](#decision-reviewed-common-field)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:26 |
| status | open |
| reason | The recursive scale, the two types of finite extensions and the field and intersection conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniformly discrete enlarged coefficient rings on hyperbolic groups and one field for every cyclic subgroup in each elementary intersection. |
| argument | [Argument](#argument) | Auxiliary trees, finite coset extraction, simultaneous rotation, quantization of all slopes and descent to the common field. |
| dependency | [BH99](../audits/literature/BH99/readme.md#yin) | III.Γ.3.6 and III.Γ.3.10 for powers and quasiconvexity. |
| dependency | [C1409](Yin_C_A1409_v1.md#decision-reviewed-even-cell-bound) | Linear rank bound on the auxiliary trees and the homomorphism to a line group in (4) there. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Finite coset representation, matrix regularity and integer combinations of nullities under regular closure. |
| dependency | [C1367](Yin_C_A1367_v1.md#decision-reviewed-cyclic-rotations) | Concavity and Lipschitz continuity of the rank after a free restriction in (4) there. |

### Decision reviewed-common-field

| Field | Value |
| --- | --- |
| date | 2026-12-23T12:32 |
| status | proved |
| reason | I accept the proof after R1366 checked the inductive scales, extraction of each coset, the two consecutive multiplicities and the field identities at all indices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniformly discrete enlarged coefficient rings on hyperbolic groups and one field for every cyclic subgroup in each elementary intersection. |
| argument | [Argument](#argument) | Auxiliary trees, finite coset extraction, simultaneous rotation, quantization of all slopes and descent to the common field. |
| dependency | [BH99](../audits/literature/BH99/readme.md#yin) | III.Γ.3.6 and III.Γ.3.10 for powers and quasiconvexity. |
| dependency | [C1409](Yin_C_A1409_v1.md#decision-reviewed-even-cell-bound) | Linear rank bound on the auxiliary trees and the homomorphism to a line group in (4) there. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Finite coset representation, matrix regularity and integer combinations of nullities under regular closure. |
| dependency | [C1367](Yin_C_A1367_v1.md#decision-reviewed-cyclic-rotations) | Concavity and Lipschitz continuity of the rank after a free restriction in (4) there. |
| review | [R1366](../audits/reviews/Yin_R_A1366_v1.md#finding) | Independent inspection of the full statement and argument and the uses of BH99, C1409, C399 v4 and C1367. |

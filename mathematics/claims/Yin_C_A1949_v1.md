---
author: Yin
---

# Interchanging parities while commuting with translations at infinity

A delegated researcher for Yin proposed comparing the symmetric and antisymmetric parts of two copies of a full group-ring kernel.
A possible first step would be to interchange the ambient parities by an operator which becomes isometric and commutes with the individual translations far from pairs at the same site.
The researcher ruled this out for finite propagation and for uniformly summable columns in the presence of infinitely many square roots of one group element.
I give an exact criterion for these columns and for the weaker uniform control of square sums.
The distinction is necessary even for the Klein bottle group.
There is also an obstruction from a sufficiently large free abelian subgroup which applies with unique square roots.

I obtained the results on 26 December 2026 UTC for Yin's [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S72](../strategies/Yin_S_A0072.md#route).
They concern an ambient operator before any compression.
They do not give a comparison of kernels with controlled transport.

## Statement

### Two tail conditions

Let \(G\) be an infinite finitely generated torsion-free group, \(n\ge1\),
\[
 K=\mathbb C^n\otimes\mathbb C^n,\qquad
 f(u\otimes v)=v\otimes u,\qquad
 F(\delta_{(x,y)}\xi)=\delta_{(y,x)} f\xi
\]
on the fiber and on \(\ell^2(G\times G;K)\), respectively.
Use \(r=xy^{-1}\), with \(r\to\infty\) meaning that \(r\) leaves every finite subset.
Seek a bounded \(J\) commuting with simultaneous right translations, with \(FJ=-JF\), and such that
\[
  \|[J,L](\delta_{(x,y)}\xi)\|
    +\|(J^*J-I)(\delta_{(x,y)}\xi)\|
        \longrightarrow 0\qquad (r\to\infty)                       \tag{1}
\]
for each unit vector \(\xi\in K\) and each left translation \(L\) by a member of a fixed finite generating set in either factor separately.
Write
\[
           k_r(s,t)=J_{(s x,t y),(x,y)}\in\operatorname{End}(K).
\]
The right invariance makes this independent of the chosen pair with relative position \(r\).
For \(p=1,2\), impose
\[
  \text{for all }\epsilon>0\text{ there is a finite }B\subset G^2
  \text{ with }\sup_{r\in G}\sum_{(s,t)\notin B}
                              \|k_r(s,t)\|^p<\epsilon .              \tag{2}
\]
Use any fixed matrix norm.

Define a condition on only the relative positions.
There are unitary matrices \(D_r\) on \(K\), \(r\ne e\), with
\[
      D_{r^{-1}}=-fD_r f,\qquad
            \|D_{a r b^{-1}}-D_r\|\longrightarrow0
                     \quad(r\to\infty,\ a,b\in G\text{ fixed}).      \tag{3}
\]
At the identity set \(D_e=0\).

* Existence with \(p=1\) is equivalent to (3), and also to existence with \(k_r(s,t)=0\) for \((s,t)\ne(e,e)\).
* Existence with \(p=2\) is equivalent to **either** (3) **or** the presence of a nonidentity element with finite conjugacy class.
  In the latter case \(J\) can even be an exact unitary commuting with all the left translations.
  If \(G\) is ICC, meaning every nonidentity conjugacy class is infinite, each solution for \(p=2\) differs from a diagonal solution given by (3) by an operator whose column norms tend to zero in (1)'s limit.

### Obstructions and their scope

Each of the following precludes (3).

1. Some group element has infinitely many square roots.
2. The group contains \(\mathbb Z^{d+1}\) with \(d=2[n(n+1)/2]^2\).
   For odd \(n\) one may instead take \(d=2\).

The first obstruction applies to every overgroup of the Klein bottle group.
For that group itself \(p=2\) is possible and \(p=1\) is impossible.
The second obstruction for \(p=2\) applies even on some torsion-free ICC groups where roots of all positive orders are unique when they exist.

For every nontrivial finitely generated torsion-free \(Q\), the two-generator \(V(Q)\) of [C561](Yin_C_A0561_v1.md#statement) and the six-generator \(P(Q)\) of [C1359 v2](Yin_C_A1359_v2.md#one-presentation-and-its-quotients) are ICC.
So with the Klein bottle group inside \(Q\), both groups fail the test for \(p=2\) at every \(n\).
This includes the fixed \(P_{\rm fp}\) of C1359 v2 and applies to groups on which any least-size failure of A0001 could be tested with the translations in (1) actually occurring.

## Argument

### Limiting columns

Telescope (1) first along inverses using \([J,L^{-1}]=-L^{-1}[J,L]L^{-1}\), then along any fixed word.
This is valid because left translations of pairs by a fixed \((a,b)\) take \(r\) to \(a r b^{-1}\), which still escapes.
For the norm on the space of columns use the square sum of Hilbert–Schmidt norms of the entries.
Applying (1) to a basis of \(K\) gives
\[
 \|k_{a r b^{-1}}-\pi_{a,b}k_r\|_2\longrightarrow0,\qquad
 (\pi_{a,b}k)(s,t)=k(a^{-1}s a,b^{-1}t b).
                                                                    \tag{4}
\]
Indeed an output at \((s x,t y)\) is translated to \((a s x,b t y)\), with the two displacements conjugated.
Also
\[
                         k_{r^{-1}}(s,t)=-f k_r(t,s) f
\]
by anticommutation.

Condition (2) and boundedness make the set of columns relatively compact in the indicated \(\ell^p\) norm.
Fix any sequence \(r_i\to\infty\) along which \(k_{r_i}\to k\) in that norm, hence also in the square sum.
The limit defines an isometry by right convolution
\[
                   T(\delta_{(u,v)}\xi)
                     =\sum_{s,t}\delta_{(us,vt)} k(s,t)\xi .        \tag{5}
\]
In fact let \(W_i\) take each site \((u,v)\) to \((u r_i,v)\).
It commutes with all the left translations.
The column at \((e,e)\) of \(W_i^*J W_i\) converges to \(k\), and the extended commutator condition gives convergence on every input site to (5).
The second condition in (1) implies preservation of the norm on finite sums by testing the inner product with the same sum.
This proves the isometry assertion.

### Summable columns and square-summable columns

For \(p=1\), put \(A_r=\sum_{s,t}k_r(s,t)\).
The augmentation \(\sum_c k(c)\) of any limit in (5), \(c\in G^2\), is unitary.
Indeed inner products between translates of the identity column yield
\[
                 \sum_c k(hc)^*k(c)=\mathbf1_{\{h=e\}}I_K .
\]
Summing over \(h\) is legitimate by absolute convergence, giving the isometry of the augmentation in finite dimension.
Thus \(A_r^*A_r\to I\) as \(r\to\infty\), by sequential compactness.
Equation (4) also holds in the absolute sum for fixed \(a,b\), since both terms are in relatively compact sets there and a square sum limit determines every entry.
Consequently \(A_{a r b^{-1}}-A_r\to0\).

For \(p=2\) and \(G\) ICC, every limiting \(k\) as above is supported at \((e,e)\).
In fact (4) puts its entire independent conjugation orbit \(\{\pi_{a,b}k:a,b\in G\}\) inside the same compact closure.
A nonzero matrix at any other coordinate can be moved outside each finite set, contrary to (2), which persists on this closure.
Now put \(A_r=k_r(e,e)\).
The isometry in (5) again gives \(A_r^*A_r\to I\), and (4) gives slow variation as above.
The square sums outside the identity coordinate tend to zero, since otherwise a convergent subsequence would have a different kind of limit.

In either case \(A_{r^{-1}}=-fA_r f\).
Take the unitary polar factors for \(r\) outside a finite inversion-invariant set.
They differ from \(A_r\) by quantities tending to zero, and retain the displayed equality by unitary covariance.
Complete the definition on the remaining nonidentity pairs by choosing opposite matrices with this same rule.
Torsion-freeness makes these genuine pairs.
This gives (3), with the asserted convergence of columns in the ICC case.
Conversely multiplication by the matrices \(D_{xy^{-1}}\) from (3) meets every requirement for both \(p\)'s.

If a nonidentity conjugacy class is finite, sum its elements and their inverses to obtain a selfadjoint central element \(Z\).
Its spectral distribution is atomless.
Indeed the subgroup generated by that finite class is free abelian of finite rank by the [finite-index center argument of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) and torsion-freeness.
The argument only uses the finite conjugacy classes of the generators to put their commutators in the torsion subgroup.
Each scalar level of the resulting nonconstant Laurent polynomial has torus measure zero by successive one-variable evaluation, and subgroup inclusion preserves this law by decomposition into right cosets.
Hence \(Z\otimes I-I\otimes Z\) has zero kernel by the product law.
Its sign, acting trivially on the fiber, is an odd unitary under \(F\) and commutes with the left translations as well as the right translations.
It has fixed square-summable displacement coefficients by right invariance separately, proving (2) for \(p=2\).
This proves both equivalences.

### Inversion and large lattices

If \(r_i^2=z\) for distinct \(r_i\), we have \(r_i^{-1}=z^{-1}r_i\).
Thus (3) gives a limiting unitary anticommuting with \(f\) along a subsequence.
Conjugating \(f\) to \(-f\) is impossible because its ordinary trace is \(n\).

For the second obstruction let \(K_+=\ker(I-f)\) of dimension \(l=n(n+1)/2\).
The compression of a unitary on \(K\) to \(K_+\) has operator norm one.
Indeed the image of \(K_+\) must intersect \(K_+\) nontrivially by dimension.
The compression of \(D_r\), considered as a real vector in \(\mathbb R^{2l^2}\) with Euclidean norm from the Hilbert–Schmidt norm, is therefore bounded away from zero.
It is odd under inversion.
If \(n\) is odd, one can instead use \(\det D_r\in\mathbb C\), since \((-1)^{n^2}=-1\).
In both cases (3) gives a function \(\phi\) on \(\mathbb Z^{d+1}\setminus\{0\}\) with
\[
  \phi(-x)=-\phi(x),\qquad \|\phi(x)\|\ge1,\qquad
         \max_{\|v\|_\infty\le1}\|\phi(x+v)-\phi(x)\|
                         \longrightarrow0\quad(\|x\|_\infty\to\infty).
\]
Here the maximum uses lattice vectors, a finite set of fixed group translations.

This contradicts the antipodal obstruction of [Borsuk–Ulam](../audits/literature/Mun00/readme.md#antipodal-maps).
I give a direct parity proof for these lattice functions.
Take the boundary of \([-R,R]^{d+1}\) at large integer \(R\).
Subdivide its unit cubes into simplices by ordering the fractional coordinates.
Equivalently each maximal simplex in a cube follows a chain of vertices from its least corner to its greatest, increasing one coordinate by one at each step.
This agrees on all faces and is preserved by negation, which reverses the chains in the opposite cube.
Label each vertex by the index of the largest absolute coordinate of \(\phi\), with its sign, breaking ties by the least index.
Labels on opposite vertices are opposite.
No edge has opposite labels for large \(R\), since those endpoints would differ by at least \(2/\sqrt d\) in one coordinate.
So the labeling maps simplicially and equivariantly to the boundary of the \(d\)-dimensional cross-polytope, with vertices \(\pm e_i\).
Its simplices are exactly the subsets containing no inverse pair.

Use simplicial chains modulo two, with antipodal map \(\iota\) and \(N=I+\iota\).
Inside the source boundary take the \(j\)-sphere which is the boundary of the cube on the first \(j+1\) axes, with later coordinates zero.
Let \(c_j\) be the sum of its top simplices on the half with coordinate \(j+1\) nonnegative, for \(0\le j\le d\).
In particular \(c_0\) is one vertex.
All these sections and halves are subcomplexes because zero is a grid coordinate.
We have \(\partial c_j=N c_{j-1}\) for \(j>0\) by cancellation on the interior faces of the half.
The images \(y_j\) satisfy the same relation, sending collapsed simplices to zero.
Indeed the only possibly nonzero boundary images of a collapsed simplex occur for a single repeated vertex, and those two faces cancel.

In the target \(y_d=0\) by dimension and \(\ker N=\operatorname{im}N\) on each chain group by the free pairing of its simplices.
Descending from \(z_d=0\) gives \(y_j=\partial z_{j+1}+N z_j\) for \(j=d-1,\ldots,0\).
At each step \(N(y_j+\partial z_{j+1})=0\) by the boundary relation and the preceding equation, starting with \(\partial y_d=0\).
But \(y_0\) has odd augmentation, whereas the right side has even augmentation.
This proves the obstruction.

### Examples and the two groups used for testing A0001

In the Klein bottle group \(H=\mathbb Z\rtimes\mathbb Z\), with \(c b c^{-1}=b^{-1}\), the elements \(b^i c\) have common square \(c^2\).
The group is torsion-free by projection to the acting copy of \(\mathbb Z\) and then restriction to the other copy.
Its central element \(c^2\ne e\) allows \(p=2\), while the common square excludes \(p=1\).

For a different example take
\[
           \mathbb Z[t,t^{-1}]\rtimes\mathbb Z,\qquad
          (u,k)(v,l)=(u+t^k v,k+l)
\]
using the additive Laurent polynomial group.
The generators are \((1,0),(0,1)\).
If \(k\ne0\), conjugating by \((m,0)\) adds \((1-t^k)m\) to \(u\) for all integers \(m\), giving infinitely many values.
If \(k=0\) and \(u\ne0\), conjugating by powers of \((0,1)\) gives infinitely many shifts.
Positive powers determine \(k\) and then determine \(u\) by multiplication by the nonzero polynomial \(\sum_{j=0}^{m-1}t^{jk}\) for the \(m\)-th power.
This gives torsion-freeness and uniqueness of roots.
The additive subgroup contains free abelian groups of every finite rank.
Thus neither tail condition permits (1) with the required parity.

For \(V(Q)\), an element with finite conjugacy class is central, since the permutation action on the class is trivial by [C561](Yin_C_A0561_v1.md#statement).
In the [amalgam of C561](Yin_C_A0561_v1.md#the-two-lists) take any \(q\ne e\) in \(Q\), contained in the first vertex group \(A=(Q*P)*\langle a\rangle\) of that construction.
The incident edge groups at \(A\) in the [amalgam tree](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) are conjugates inside \(A\) of the first free list subgroup.
The projection killing \(Q\) is injective on each, by the free list check there.
Thus \(q\) fixes this vertex and no incident edge.
It fixes no other vertex by uniqueness of paths in a tree.
Any central element must preserve this fixed vertex and so belongs to \(A\).
By free product normal form the centralizer of \(q\) in \(A\) is contained in \(Q\), and only the identity there commutes with \(a\).
This proves ICC.

For \(P(Q)\), [C1359 v2](Yin_C_A1359_v2.md#one-presentation-and-its-quotients) likewise makes every action on a finite set trivial, since finite groups are in its target class.
Use its [CAT(0) triangle complex](Yin_C_A1359_v2.md#finite-subgroups-of-the-triangle) and [corner links](Yin_C_A1359_v2.md#local-development).
The stabilizer of an original vertex fixes no direction in its link.
Indeed in the local coordinates the group \(W_i\) permutes the cosets of each of the two proper subgroups transitively and acts freely on their incident chambers, indexed in the link by \(W_i\) itself.
The two subgroups are nontrivial and have trivial intersection there by (6) of C1359 v2, so each coset set has more than one element.
No link vertex or interior point of a link edge is fixed by the whole group.
If another point of the complex were fixed, the unique geodesic to it would be fixed and yield a fixed initial direction by the [small conical neighborhoods and uniqueness of geodesics](../audits/literature/BH99/readme.md#yin).
Thus a central element preserves each original vertex, as its image must be fixed by its stabilizer.
It fixes the chamber centers too, by uniqueness of the edges and of the straight segments from vertices to opposite midpoints as geodesics.
These segments are locally minimizing in the Euclidean faces and hence globally minimizing by the same CAT(0) result.
The chamber centers have trivial stabilizers.
This proves ICC also for \(P(Q)\).
In particular \(P_{\rm fp}=P(U)\) of C1359 v2 has this property and contains \(H\), since \(U\) contains every finitely presented torsion-free group.

Finally take any putative least-size failure over a finitely generated torsion-free \(Q_0\).
Use \(Q=Q_0\times H\) and either larger group above.
The embeddings preserve torsion-freeness by C561 and C1359 v2, and preserve the kernel trace by decomposition into right cosets.
Translate the matrix on the left so one chosen entry has nonzero identity coefficient.
Multiply it on the left by the scalar operator \(I+\sum_{s\in S}\delta_s\lambda_s\) acting in every row, with \(\sum_s|\delta_s|<1\) for a finite generating set \(S\) of the larger group.
This is invertible by the geometric series.
In the chosen entry the coefficient at \(s\) has nonzero derivative in \(\delta_s\) equal to the identity coefficient before this multiplication, so avoiding finitely many proper hyperplanes suffices.
The full kernel and both matrix sizes are preserved.
No preservation of a minimum on the number of occurrences is asserted.

Thus a construction imposing (1) and uniform square tails on the ambient parity interchange cannot work for all such matrices.
Even when such an interchange exists, (1) alone makes no assertion about its compression to a joint kernel or about net transport there.

## Current assessment

[Selected decision](#decision-reviewed-ambient-parity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:48 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence with (3), the exact change for square sums, both obstructions, examples with and without unique roots and the two ICC test groups. |
| argument | [Argument](#argument) | Compact column limits, augmentation or independent conjugation, the central sign, parity on subdivided cube boundaries, the two group actions and transfer of the support. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The finite-index center argument on a finite subset of the subgroup of finite conjugacy classes, using only torsion-freeness here. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite images, torsion control, the two lists and the amalgam presentation for the two-generator embedding. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) | The Bass–Serre tree of the amalgam and its stabilizers and the free product normal form. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | The group P(Q), its finite actions, torsion control and the CAT(0) development with explicit links and trivial chamber stabilizers, including the universal finitely presented example. |
| dependency | [BH99](../audits/literature/BH99/readme.md#yin) | The small conical neighborhoods and the uniqueness and local-to-global properties of geodesics on the indicated CAT(0) complex. |
| support | [Mun00](../audits/literature/Mun00/readme.md#antipodal-maps) | Attribution of the antipodal obstruction in the general formulation of Exercise 4. The cubical argument is self-contained. |

### Decision reviewed-ambient-parity

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:52 |
| status | proved |
| reason | I accept the proof. Column limits at infinity are isometric, and in an ICC group their independent conjugation orbits force them to be supported at the identity. Both obstructions concern the ambient operator with the specified tails, without an implication after compression. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence with (3), the exact change for square sums, both obstructions, examples with and without unique roots and the two ICC test groups. |
| argument | [Argument](#argument) | Compact column limits, augmentation or independent conjugation, the central sign, parity on subdivided cube boundaries, the two group actions and transfer of the support. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | The finite-index center argument on a finite subset of the subgroup of finite conjugacy classes, using only torsion-freeness here. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finite images, torsion control, the two lists and the amalgam presentation for the two-generator embedding. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) | The Bass–Serre tree of the amalgam and its stabilizers and the free product normal form. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | The group P(Q), its finite actions, torsion control and the CAT(0) development with explicit links and trivial chamber stabilizers, including the universal finitely presented example. |
| dependency | [BH99](../audits/literature/BH99/readme.md#yin) | The small conical neighborhoods and the uniqueness and local-to-global properties of geodesics on the indicated CAT(0) complex. |
| support | [Mun00](../audits/literature/Mun00/readme.md#antipodal-maps) | Attribution of the antipodal obstruction in the general formulation of Exercise 4. The cubical argument is self-contained. |
| review | [R1916](../audits/reviews/Yin_R_A1916_v1.md#finding) | Independent review of both equivalences, both obstructions including the parity argument, the examples and transfer of the marked matrices. |

---
author: Yin
---

# Scaling with arbitrary disjoint cyclic directions

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2285](Yin_C_A2285_v1.md#statement) would turn infinitely many exact scaling factors of bounded format into a failure of a uniform determinant bound.
For cyclic left differences [C2286](Yin_C_A2286_v1.md#statement) bounds the number of factors under restrictions on conjugate intersections and on the common product.
Here I remove both restrictions for disjoint cyclic subgroups in a torsion-free group.

## Statement

Fix positive integers \(n,B\).
Use the affiliated algebra \(U\) of the left group von Neumann algebra of a countable discrete group \(G\).
Take infinite order \(g,h\in G\) and matrices \(b,d\in M_n(\mathbb C G)\), each with at most \(B\) nonzero scalar coefficients in total, counting each entry separately.
Suppose
\[
  P=(1-g)^{-1}b,\qquad Q=(1-h)^{-1}d
\]
are units of \(M_n(U)\), with the differences acting diagonally.
Allow the group and all labels to vary.

One finite set of algebraic numbers depending only on \(n,B\) contains all \(\lambda\ne0\) with
\[
                         P Q=\lambda Q P                            \tag{1}
\]
in any of the following cases, writing \(L=\langle g,h\rangle\).

1. The labels \(g,h\) commute.
2. \(\langle g\rangle\cap\langle h\rangle=\{1\}\) and \(L\) is torsion-free.
3. \(\langle g\rangle\cap\langle h\rangle=\{1\}\) and each entry of \(P Q\) is a finite sum of ordinary group-ring elements and scalar multiples of \(x(1-k)^{-1}\) with \(x,k\in G\) and \(k\) of infinite order.
   This last expansion is automatic for nonamenable \(L\).

The two arguments below also give a closure criterion.
For a finitely generated torsion-free noncyclic amenable group \(L\le G\), let \(Z\in U\) have every \((1-s)Z\), for \(s\) in a finite generating set of \(L\), of the form in case 3.
Then \(Z\) has such a finite expansion unless \(L\) admits an epimorphism onto \(\mathbb Z\) with kernel an increasing union of cyclic subgroups as in (4) below.

## Argument

### A bound for two differences

Use two infinite order elements \(a,c\) whose cyclic subgroups have trivial intersection.
Let \(F:G\to\mathbb C\) have at least one zero on every left \(a\)-orbit and every left \(c\)-orbit.
For \(s=a,c\) suppose
\[
             F(y)-F(s^{-1}y)=\sum_{j=1}^{m_s} z_{sj}\mathbf1_{E_{sj}}(y),
       \qquad m_s\le M,\qquad E_{sj}\subseteq \langle k_{sj}\rangle x_{sj},
                                                                    \tag{2}
\]
where the \(k_{sj}\) have infinite order.
The sets inside the indicated lines are arbitrary.
Let \(\ell(u)\) be the least number of signed terms \(z_{sj}\), with repetitions allowed, summing to \(u\), or infinity if none exist.
Then
\[
                         \ell(F(y))\le M+2M^2(M+1).                  \tag{3}
\]

On the \(a\)-side call a line \(\langle k\rangle x\) periodic if \(\langle k\rangle\cap\langle a\rangle\ne\{1\}\).
Its period is \(p=[\langle a\rangle:\langle k\rangle\cap\langle a\rangle]\).
Its hits along any \(a\)-orbit are absent or lie in a single residue class modulo \(p\).
The union of all its \(a\)-translates consists of \(p\) lines, each with left cyclic subgroup commensurate with \(\langle a\rangle\).
Each meets any \(c\)-orbit at most once by trivial intersection.
A nonperiodic line meets any \(a\)-orbit at most once.
The analogous facts hold on the other side.

Begin with the two lists of periodic lines.
With \(T=M\), every point where \(\ell(F)>T\) belongs on each side to the union of translates just described for some line still on that list.
Indeed on an orbit missing all periodic lines, summing from a zero costs at most \(M\).

Given this assertion, remove a line of largest period \(p\) over both remaining lists, say on the \(a\)-side.
Take an \(a\)-orbit missing all translates of every other remaining line on that side.
By the \(c\)-side assertion this orbit has at most \(Mp\) points with \(\ell(F)>T\).
Any such point is at most \(Mp\) forward steps from a preceding point with \(\ell(F)\le T\).
In these steps every line removed so far on the \(a\)-side, including the one just removed, contributes at most \(M+1\) times since its period is at least \(p\).
Each nonperiodic line contributes at most once.
Thus the assertion persists after increasing \(T\) by \(M(M+1)\), since the opposite list did not change.
At most \(2M\) removals suffice for (3).

### When a finite expansion may fail

Suppose \(L\) is as in the closure criterion.
It has one end by [C2259](Yin_C_A2259_v1.md#ends-of-the-ambient-group).
Write \(R=\mathbb C G\).
Pass to common powers of the finitely many right cyclic directions appearing in the differences of \(Z\), one infinite cyclic subgroup \(J\) per commensurability class.
Let \(V\) be the space spanned by \(R\) and all \(x(1-k)^{-1}\) on these chosen generators \(k\) of the \(J\).
It is a left \(R\)-module.
By [C2251 (8)](Yin_C_A2251_v1.md#finite-coordinates-for-rational-cyclic-fractions), \(V/R\) is the direct sum of the permutation modules \(\mathbb C[G/J]\).
Indeed at a simple pole at one, translating by an element of the stabilizer acts as the identity on the principal coefficient.

If \(Z\notin V\), the cocycle \(s\mapsto(1-s)Z\) in \(V\) must give a nonprincipal cocycle on at least one orbit in \(V/R\).
Otherwise subtract the coboundary of a lift of the finitely supported primitive.
Only finitely many orbits occur on a finite generating set.
The remaining cocycle in \(R\) is principal by [C2259 (1)](Yin_C_A2259_v1.md#cocycles-on-a-coset-space) on the free orbits.
This would leave \(Z\) equal to an element of \(V\) up to an \(L\)-fixed affiliated operator, necessarily zero since \(1-s\) is invertible in \(U\) for any nonidentity \(s\in L\).

Thus there is a nonprincipal cocycle \(u(st)=u(s)+s u(t)\) in \(\mathbb C[L/D]\) with \(D=L\cap xJx^{-1}\) infinite cyclic, since trivial \(D\) is excluded by the same result.
Write \(K=\operatorname{Comm}_L(D)\).
If \(D\) has finite index in \(K\), then \(K\) is cyclic by torsion-freeness and [C2259](Yin_C_A2259_v1.md#ends-of-the-ambient-group).
It is malnormal since any nontrivial intersection with a conjugate makes the corresponding conjugate of \(D\) commensurate with \(D\).
Grouping the coordinates over \(L/K\) and applying C2259 (1) to the resulting fibers contradicts nonprincipality.

Suppose then \([K:D]=\infty\), and put \(D=\langle r\rangle\).
The function \(f(x)=u(x^{-1})_D\) on \(L\) satisfies
\[
          f(sx)-f(x)=u(s^{-1})_{xD},\qquad f(xr)-f(x)=u(r^{-1})_D .
\]
All \(r\)-orbits in \(K/D\) are finite by commensurability.
Choose one missing the finite support of \(u(r^{-1})\) and take a representative \(x\) on it.
For some \(p>0\) and \(q\ne0\) we have \(r^p x=x r^q\).
The first identity gives \(f(r^p x)=f(x)\), so the second gives \(u(r^{-1})_D=0\).
Thus \(f\) descends to \(L/D\) and has just finitely many edges of nonzero difference.
If constant off a finite set there, subtracting \(f\) from that constant yields a finitely supported primitive for \(u\), by the first identity.
Removing the finitely many edges leaves finitely many components, so at least two must be infinite.
Hence \(e(L,D)\ge2\) by [SS03, Yin U001](../audits/literature/SS03/Yin_U001.md#ends-of-a-pair).

Now [Theorem 8.3 of Scott and Swarup](../audits/literature/SS03/Yin_U001.md#the-splitting) applies with Hirsch length one.
There is no splitting over a finite subgroup since \(L\) is torsion-free and one-ended, and \(D\) has infinite index in its commensurator.
The splitting provided by the theorem is over a subgroup commensurable with \(D\), necessarily infinite cyclic.

### An integer height

In the Bass–Serre tree of the splitting \(L\) preserves a line or fixes an end by [the tree argument of C2259](Yin_C_A2259_v1.md#the-two-alternatives-give-a-normal-abelian-subgroup).
I claim that there is an epimorphism \(\chi:L\to\mathbb Z\), an element \(t\) of height \(\chi(t)=1\) and an infinite cyclic \(E=\langle e\rangle\) with
\[
          E\subseteq tEt^{-1},\qquad
          A=\ker\chi=\bigcup_{j\ge0} t^j E t^{-j}.                  \tag{4}
\]

If an end is fixed, use the eventual shift on a ray towards that end.
The shift is nonzero for a hyperbolic element, which exists by the same tree argument.
Divide by the positive generator of the image and take a lift \(t\) of one.
The stabilizers of successive edges increase since fixing the edge fixes the forward tail pointwise.
Their union is the kernel and \(t\) moves sufficiently late edges forward by a fixed positive number of steps.
This proves (4) with one such late edge stabilizer.

For an invariant line with a reflection in the image, the action maps onto an infinite dihedral group.
Its kernel is the stabilizer of an edge on the line, infinite cyclic with generator \(z\), since there are no inversions.
Lift two generating reflections to \(u,v\).
Their squares \(z^i,z^j\) are nontrivial by torsion-freeness, so they centralize \(z\).
The presentation on \(u,v,z\) with \(z\) central and these two square relations suffices, since modulo \(z\) it gives precisely the infinite dihedral group and \(z\) has infinite order in \(L\).
The integer heights \(i,j,2\) of \(u,v,z\), divided by their common positive gcd, define an epimorphism.
Its kernel embeds into the infinite dihedral group and is torsion-free, hence cyclic.
It is infinite since it contains \((uv)^2 z^{-i-j}\).
This gives (4) with \(E=A\).
An action by translations alone fixes an end.
This proves the closure criterion.

### Representing the differences

Given a solution of (1), put
\[
         S=P Q,\qquad (1-g)S=X=bQ,\qquad (1-h)S=Y=\lambda dP .       \tag{5}
\]
For \(X,Y\) use the oriented ray functions of [C2286](Yin_C_A2286_v1.md#oriented-coefficients).
Each entry is a sum of at most \(B^2\) signed terms on rays.
Each weight is a product of two coefficient slots, with the factor \(\lambda\) on the \(Y\)-side.
For commuting \(g,h\), (1) is equivalent to
\[
                             (1-h)X=(1-g)Y
\]
since the differences commute and are invertible.
This can be tested at each label with at most \(2B^2\) terms per side.

In case 3 include the directions of the expansion of \(S\) and orient consistently as in C2286.
Then its entries are functions with a zero on every \(g\)-orbit and every \(h\)-orbit by that argument.
Apply (3) directly to (5).
For nonamenable \(L\) the expansion follows from [C2251 (3)](Yin_C_A2251_v1.md#closure-under-solving-a-system-of-cyclic-differences).

It remains to consider case 2 for amenable \(L\) when the expansion fails for some entry.
The group is noncyclic by trivial intersection.
Use (4), obtained by applying the closure criterion to that entry.
Choose one representative \(y\) on each orbit \(Ly\) and give \(l y\) height \(\chi(l)\).
Orient the right rays in the expressions for \(X,Y\) as follows.
On a line \(x\langle k\rangle\), if \(x k^p x^{-1}\in L\) for some \(p>0\) with nonzero height, take the direction in which these heights increase.
Otherwise use a fixed orientation for the right commensurability class as in C2286.

This convention gives a faithful linear representation of the required finite sums as functions, equivariant under left \(L\).
Indeed the height test is unchanged by a change of starting point on the line or by left translation by \(L\), the latter by conjugation invariance of \(\chi\).
It gives compatible signs on passing to a common cyclic subgroup, including every subline in the geometric sum, since the test can use any positive multiple of \(p\).
On each coset of a common generator use that sign for all terms.
The ordinary part and principal coefficients are then recovered exactly as in C2286, by reading far out on each of the finitely many rays and subtracting them.
The sign may now depend on the coset.
In each \(Ly\) the support of both differences is bounded below in height.
Indeed each ray meets this orbit in at most one point or at exponents in one arithmetic progression cut by a half-line, with constant or increasing heights in the chosen direction.

### A primitive bounded below in support

On \(Ly\) integrate the functions for \(X,Y\), entrywise, to get \(F\) with
\[
                   F-g F=X,\qquad F-h F=Y,                         \tag{6}
\]
where \((s F)(w)=F(s^{-1}w)\).
Along an edge from \(w\) to \(g w\) take increment \(X(gw)\), with the corresponding convention for \(h\) and negative increments on reversed edges.
These increments sum to zero on any closed path.
Indeed before representing the differences, the corresponding sum of left translates telescopes by (5).
More explicitly, for steps with successive vertices \(w_i=l_i w_0\) take the operator increments \(l_i^{-1}S-l_{i-1}^{-1}S\).
Each is the indicated translate of \(X\) or \(Y\) with sign, and the total vanishes since \(l_0=l_{\rm last}=1\).
Represent this sum and evaluate at \(w_0\).
No representation of \(S\) is used.

Normalize \(F\) to vanish sufficiently far down on each orbit.
To justify this, the vertices of height at most \(N\) are connected within that sublevel in the left Cayley graph for \(t,e\).
Move a vertex to height \(N\) by \(t\)-steps.
Any two vertices there differ on the left by \(t^j e^m t^{-j}\) with \(j\ge0\), by (4), which gives a path never going higher.
Replacing the four possible letters by fixed words in \(g,h\) and their inverses costs a bounded excess in height, independent of \(N\).
For \(N\) sufficiently negative on this orbit, every increment on these paths is zero.
Thus \(F\) is constant there and this constant can be subtracted.

If both generators have nonzero height, (3) now applies to \(F\).
Otherwise name the generator of nonzero height \(a\), and the other \(b_0\).
Take \(c=b_0 a^2\), also of nonzero height.
The group \(A\) in (4) embeds in the additive rationals by identifying \(e\) with one and extending to each larger cyclic subgroup by division.
An automorphism of \(A\) acts by a nonzero rational multiplier, by applying it to the integer relations with \(e\).
Thus conjugation by \(a^2\) acts by a positive multiplier.
If \(c^r=a^s\) with \(r>0\), then \(s=2r\) by heights.
But \(c^r a^{-2r}\) is the product of the \(r\) conjugates of \(b_0\) by the successive even powers of \(a\) starting at zero.
Their rational coordinates are nonzero with the same sign.
This proves trivial intersection.
Use (3) with \(a,c\), expanding
\[
            1-c=(1-b_0)+b_0(1-a)+b_0a(1-a).
\]
On each of these orbits a zero exists by the height normalization, and \(M=3B^2\) suffices.

### Returning from functions to operators

In the amenable case just treated, suppose the represented \(X,Y\) for any slot values have any common primitive in (6).
Then \(uX=vY\) for every \(u,v\in\mathbb C L\) with \(D_0=u(1-g)=v(1-h)\), by applying \(D_0\) to the primitive and using faithfulness for the differences and their translates.
Thus every such \(D_0\) kills \(P Q-\lambda Q P\) on the left.

For a finite right Følner set \(H\subset L\), consider the span of \(l(1-g)\) with \(l,l g\in H\).
These vectors are independent by infinite order, so its dimension is \((1-o(1))|H|\) along a Følner sequence.
The analogous span for \(h\) has the same estimate, hence so does the intersection within \(\mathbb C H\), here meaning the vector space on the finite set.
If an entry of the operator difference were nonzero, its range projection \(p\) would have positive group trace.
Every \(D_0\) in the intersection would satisfy \(D_0 p=0\) by boundedness of \(D_0\).
On \(L^2\) of the group von Neumann algebra the compression of right multiplication by \(p\) to the span of \(H\) is a positive contraction of ordinary trace \(|H|\tau(p)\), by its diagonal.
It annihilates the intersection, a contradiction.
This proves (1).

### Uniformity

Use the finite-system argument of [C2286](Yin_C_A2286_v1.md#finitely-many-coefficient-systems).
For clarity, fix a full solution and use variables for its slots and for \(\lambda,\mu\) with \(\lambda\mu=1\).
In the commuting case impose the direct comparison at all labels.
In the other cases, for each entry and label choose an expression from (3) for the value of the represented \(S\) or the primitive \(F\) at this solution.
Use this polynomial as the candidate value and impose (6) at every label.
For the finite expansion impose also the piece equations of C2286, requiring the candidate to be constant on each of the disjoint late rays and individual residual points describing the original entry and zero off their union.
This makes it a genuine finite expansion, so (5) gives (1) at every new point by faithfulness and invertibility of the differences.
For the height construction the preceding Følner argument suffices without piece equations.

All equations thus belong to a finite list over \(\mathbb Q\) depending only on \(n,B\), since every term used in (3) is a signed slot product, possibly times \(\lambda\), and \(M\le3B^2\).
There are only finitely many systems after deleting repetitions.
On an irreducible component through the original point both numerators are full on a Zariski dense subset by [C128](Yin_C_A0128_v1.md#statement) and the countable-exception argument of [C2222](Yin_C_A2222_v1.md#why-the-multiplier-cannot-vary).
For the fixed labels the Schur systems in C2286 give only finitely many multipliers there by C2222.
Hence \(\lambda\) is constant on the component.
All constant values on all components of the finitely many systems form a finite set invariant under automorphisms of \(\mathbb C\), hence algebraic by [C2222](Yin_C_A2222_v1.md#uniformity-for-ordinary-products).

## Current assessment

[Selected decision](#decision-reviewed-disjoint-directions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:16 |
| status | open |
| reason | Independent verification is pending for the period bound, the splitting criterion, the construction on low sublevels and the return to operators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform algebraic finiteness in all three cases and the closure criterion. |
| argument | [Argument](#argument) | Period removal, coset cocycles, the integer height, faithful functions, integration, recovery by amenability and finite systems. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Generic fullness of the numerators. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed Schur systems, density and algebraicity. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Principal coordinates and nonamenable closure. |
| dependency | [C2259](Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | One end, virtual cyclicity, coset cocycles and the action on the splitting tree. |
| dependency | [C2286](Yin_C_A2286_v1.md#decision-reviewed-moving-denominators) | Oriented rays, finite pieces and the use of fixed Schur systems. |
| dependency | [SS03 U1](../audits/literature/SS03/Yin_U001.md#ss03-u001) | Ends of a pair and Theorem 8.3 with an infinite cyclic subgroup. |

### Decision reviewed-disjoint-directions

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:24 |
| status | proved |
| reason | Independent review verified the orbit estimate and both recovery arguments, including the use of the splitting theorem and the exceptional height case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform algebraic finiteness in all three cases and the closure criterion. |
| argument | [Argument](#argument) | Period removal, coset cocycles, the integer height, faithful functions, integration, recovery by amenability and finite systems. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Generic fullness of the numerators. |
| dependency | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed Schur systems, density and algebraicity. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Principal coordinates and nonamenable closure. |
| dependency | [C2259](Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | One end, virtual cyclicity, coset cocycles and the action on the splitting tree. |
| dependency | [C2286](Yin_C_A2286_v1.md#decision-reviewed-moving-denominators) | Oriented rays, finite pieces and the use of fixed Schur systems. |
| dependency | [SS03 U1](../audits/literature/SS03/Yin_U001.md#ss03-u001) | Ends of a pair and Theorem 8.3 with an infinite cyclic subgroup. |
| review | [R2257](../audits/reviews/Yin_R_A2257_v1.md#finding) | All three cases, the closure criterion and all declared inputs at their uses. |

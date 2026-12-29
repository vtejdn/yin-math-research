---
author: Yin
---

# Three observations recover addition as well as multiplication

In [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) the envelope of the spectrum is a compact group.
On 29 December 2026 UTC I asked in [S116](../strategies/Yin_S_A0116.md#route) how to dispense with its group law in the [base part of A0009 v6](../tasks/Yin_T_A0009_v6.md#completion-criteria).
The price is one extra observation in a simultaneous comparison.
Even additivity of arrows follows from this comparison.

## Statement

### A compact space with one function and one preorder

Start with a **nonempty compact Hausdorff space** \(X\), a continuous function \(e:X\to\mathbb T=\mathbb R/\mathbb Z\) and a preorder on \(X^3\).
Write \(P(v)\) for the principal lower set of a triple \(v\).
Use the following two definitions, where \(T\) acts componentwise and \(+\) on the right takes place in the circle.
\[
 \begin{split}
 \mathscr T&=\{T:X\to X\text{ continuous}\mid T v\in P(v)
                                     \text{ for every triple }v\},\\
 x+y=z &\quad\Longleftrightarrow\quad
          e(u)+e(v)=e(w)\quad\text{whenever }(u,v,w)\in P(x,y,z).
 \end{split}
 \tag{1}
\]
Impose three axioms.

1. The functions \(eT\) separate the points of \(X\), and distinct \(T\in\mathscr T\) give distinct functions \(eT\).
2. For every \(x,y\) a sum exists.
   Each \(P(v)\) is closed under coordinatewise sums.
3. For each triple \(v\), \(P(v)=\overline{\{T v:T\in\mathscr T\}}\).

There is no joint closedness requirement.
In the second axiom the sum is already single-valued by the first axiom.
An arrow from \(Y\) to \(X\) is a continuous map \(f:Y\to X\) with
\[
             e_X f=e_Y,\qquad P_X(fv)\subseteq f^{\times3}P_Y(v)
                        \quad(v\in Y^3).
 \tag{2}
\]
The points of the spectrum are \(X_\bullet=\{x:e(x)\ne0\}\).
The compact space is their envelope.
As in C2346, an arrow is determined even by its restriction to these points.

These data with (2) are contravariantly equivalent to **all unital associative rings with all unital ring maps**.
The addition in (1) makes \(X\) a compact abelian group.
Admissible sections are the restrictions of the functions \(eT\), with pointwise addition and
\[
                         1=e,\qquad (eS)(eT)=eST .
 \tag{3}
\]
In particular a section is a circle-valued function.
The transformations in this formula are inferred from the preorder.

Explicitly a ring \(A\) gives the compact dual \(X=\widehat{A_{\rm add}}\) of its discrete additive group, \(e(x)=x(1)\) and
\[
          P(x,y,z)=\overline{\{(T_ax,T_ay,T_az):a\in A\}},
                  \qquad (T_ax)(b)=x(ba).
 \tag{4}
\]
Only the topology, the function and the comparison are kept.
The empty point set corresponds exactly to the zero ring.
The binary comparison of C2346 is recovered by projecting \(P(x,y,z)\) to the first two slots for **any** \(z\).
Conversely that binary comparison with the group law recovers (4).
The two presentations agree on arrows, and equality throughout (2) characterizes surjective ring maps.

Three is the least positive arity for this construction **with no group law supplied**, even if one asks only for functorial recovery up to isomorphism on finite commutative local rings.
The function cannot in general be discarded.
Continuity of arrows cannot in general be dropped, even if one keeps the comparisons in every finite arity.

## Argument

### The two additions

For (4) the starting triple belongs to its lower set and that closed set is invariant under every simultaneous \(T_b\), since \(T_bT_a=T_{ba}\).
This gives a preorder.
The test for \(x+y=z\) says precisely \(x(a)+y(a)=z(a)\) for every \(a\in A\), by continuity of circle addition.
Each orbit is an additive subgroup, giving the closure under sums.
To see that the lower maps are exactly the indicated ones, project to the first two slots.
The projection of a compact set is compact and continuous images of closures lie in closures of images.
Thus the binary comparisons of C2346 hold for every such map.
Carrying a sum triple to a lower triple preserves the sum, by transitivity.
Every lower map is therefore additive.
The [graph argument](Yin_C_A2346_v1.md#from-a-ring-to-a-space) now identifies it with \(T_a\) for the unique \(a\) representing \(eT\).
In particular both separations and the density axiom hold.

Conversely, for each triple in (1) giving \(x+y=z\) we have
\[
                          eT(x)+eT(y)=eT(z)\qquad(T\in\mathscr T).
\]
Evaluation in the product of circles indexed by the **derived** family \(e\mathscr T\) embeds the compact space homeomorphically as a nonempty closed subset.
The first two axioms identify its sums with ordinary sums in this product and ensure it is closed under them.
Any nonempty closed subset of a compact abelian group closed under sums is a subgroup.
Indeed for each member \(a\), every neighborhood of zero contains some \(na\) with \(n\ge2\).
Use a finite cover by translates of a neighborhood with differences inside the given neighborhood and compare two positive even multiples.
Then \((n-1)a\) approaches \(-a\) along the neighborhoods.
This proves the assertion and applies also to the closed sets \(P(v)\) in the third power.
The identity transformation belongs to \(\mathscr T\), so \(e\) is itself a character.

As on the forward construction every \(T\in\mathscr T\) preserves the sums by transitivity.
Thus \(\mathscr T\) consists of continuous additive maps.
Transitivity gives closure under composition.
The subgroup property of each \(P(v)\) gives closure under pointwise differences.
Consequently \(\mathscr T\) is a unital ring, and \(T\mapsto eT\) is an additive bijection onto the entire character group.
Indeed the image is a separating subgroup, so we can use [character separation in C2346](Yin_C_A2346_v1.md#character-separation-used-in-both-directions).
Transporting composition now gives (3), including distributivity and associativity.
Evaluation identifies \(X\) with the compact dual of this ring of sections.
Under this identification \(T\) acts by (4) with \(a=eT\), by (3) evaluated against every section.
The third axiom therefore recovers the original preorder exactly.
The functions are determined by their restrictions to \(X_\bullet\), since for \(e\ne0\) each point in its kernel is a difference of two visible points.
For \(e=0\) the first separation forces a singleton and the sections form the zero ring.

### Arrows

For an arrow as in (2), given \(x+y=z\) in \(Y\), every triple in the right side of the inclusion satisfies the circle equality because \(f\) preserves the unit function.
Thus \(fx+fy=fz\) in \(X\).
The projected binary inclusion is the one in [C2346 (1)](Yin_C_A2346_v1.md#spaces-sections-and-arrows).
It gives exactly a unital ring homomorphism in the other direction.
Conversely a unital homomorphism \(h:A\to B\) has dual \(f\) satisfying \(T_a f=f T_{h(a)}\).
Applying this to triples and using compactness proves (2), with equality for surjections.
Equality implies surjectivity by the binary projection and C2346.
These constructions use ordinary pullback, so the two evaluation identifications are natural.
The detection of arrows by visible points follows by the same differences as for sections.

### Why three entries matter

Use the commutative local ring \(A=\mathbb F_2\oplus V\) with \(V^2=0\) and its ordinary scalar action.
The elements with first entry one are units, and the others form the square-zero ideal \(V\).
Identify the two-element subgroup of the circle with \(\mathbb F_2\).
Then
\[
 X=\mathbb F_2\times V^*,\qquad e(c,w)=c,\qquad
 T_{(a,v)}(c,w)=(ac+w(v),aw).
 \tag{5}
\]
Here \(V^*\) is the entire algebraic dual with pointwise topology.
For a list \((c_i,w_i)\) of finite length, the possible vectors \((w_i(v))_i\) are precisely those obeying all the linear relations of the \(w_i\).
This follows by taking the annihilator of the finite dimensional image and then its annihilator.
The simultaneous orbits are finite, so no closure changes them.

For \(\dim V=3\), every permutation \(\pi\) of the seven nonzero forms, extended by fixing zero, gives a homeomorphism
\[
                             (c,w)\longmapsto(c,\pi(w)).
\]
It preserves \(e\) and carries the orbit of each pair onto the orbit of its image, since two forms over \(\mathbb F_2\) are tested only by equality and vanishing.
The same is true of singleton orbits.
Choose a basis \(w_1,w_2,w_3\) and interchange \(w_1+w_2,w_3\) only.
This map does not preserve addition, even on triples tested in the envelope of this single finite ring.
All ring automorphisms already act faithfully, by dual separation.
The extra automorphism therefore gives a strictly larger automorphism group in either smaller arity.
Keeping the group law in the binary presentation prevents precisely this loss of functorial recovery.

If the unit function is omitted, use the field \(\mathbb F_5\) and identify its compact dual with \(\mathbb F_5\) by evaluation at one.
Inversion off zero, fixing zero, carries scalar orbits onto scalar orbits in every arity but fails additivity at \(1+1\).

Finally take \(V\) with a countably infinite basis in (5).
Then \(V^*\) is a product of copies of \(\mathbb F_2\).
Choose a linear functional \(\lambda\) on the product vanishing on the finite sequences and taking value one on the constant one sequence, by linear extension.
For a nonzero finite sequence \(w_0\) put \(Lw=w+\lambda(w)w_0\).
This is a linear involution.
It is discontinuous since it fixes the dense subspace of finite sequences pointwise but moves the constant one sequence.
Then \((c,w)\mapsto(c,Lw)\) preserves the unit function and acts bijectively on the orbit comparisons in every finite arity by the finite list observation.
It cannot be dual to a ring map.

## Current assessment

[Selected decision](#decision-reviewed-ternary-reconstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:38 |
| status | open |
| reason | The compact presentation without a specified group law and its arity bound await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recognition from triples, total arrows and necessity of the arity, unit function and continuity. |
| argument | [Argument](#argument) | Reconstruction of the two additions, composition, duality and boundary examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character separation, binary graph test, arrows and surjectivity. |

### Decision reviewed-ternary-reconstruction

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:44 |
| status | proved |
| reason | I accept the recovery of addition and all ring operations and arrows from the three observations. The minimality statement is for these simultaneous orbit closures. The reference requested in review is supplied below for the compact case proved directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recognition from triples, total arrows and necessity of the arity, unit function and continuity. |
| argument | [Argument](#argument) | Reconstruction of the two additions, composition, duality and boundary examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character separation, binary graph test, arrows and surjectivity. |
| support | [HH21b](../audits/literature/HH21b/readme.md#yin) | Corollary 8 on p. 3 of arXiv v3 for attribution of the compact subsemigroup step. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Theorem 37.3 on compact products. |
| review | [R2419](../audits/reviews/Yin_R_A2419_v1.md#finding) | Independent verification of the full statement and argument including the three loss examples. |

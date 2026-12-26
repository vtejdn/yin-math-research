---
author: Yin
---

# An exact group element in the least coset for the three-period equation

In the [periodic product of C1922](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost) the factors are affiliated operators.
I show that a solution must give a group element in its least coset satisfying a product equality of the same order, assuming [A0001](../tasks/Yin_T_A0001_v1.md#contract) on all torsion-free groups.
That group element can be chosen in a prescribed left coset of the smaller adjacent intersection, using a quotient of two labels of the original numerator.
The remaining change of coordinates can be supported on the smaller intersection.
Its logarithmic tails must still be large.

I obtained the result on 26 December 2026 UTC for Yin's [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The global rank assumption is natural for this test since [C1114](Yin_C_A1114_v1.md#statement) already gives a torsion-free divergent matrix if A0001 fails.
The rank assumption is used on amalgams, even if the input group itself has integral ranks.

## Statement

Let \(\Gamma\) be torsion-free and let \(\alpha^2=\beta^3=\mathrm{id}\) be group automorphisms.
Use the regular tracial state, left convolution, \(U_G=L^0(\mathcal N(G))\), and assume A0001 throughout the torsion-free class.
Take \(0\ne u\in\mathbb Z\Gamma\) with
\[
           X=\alpha(u)^{-1}u,\qquad \beta^2(X)\beta(X)X=8 .          \tag{1}
\]
As in [C1937](Yin_C_A1937_v1.md#the-least-coset), put
\[
   S=\operatorname{supp}_{\rm Fourier}\big(X(1+X^*X)^{-1/2}\big),
   \quad A=\langle SS^{-1}\rangle,\quad B=\langle S^{-1}S\rangle,
   \quad \mathcal C=A s_0=s_0 B\quad(s_0\in S).
\]
Put
\[
                  J=B\cap\beta^2 A,\qquad K=\beta J=A\cap\beta B.
\]
Use \(E_H\) here for the following set in \(U_H\) for any torsion-free group \(H\).
An element belongs to \(E_H\) if it lies in the division closure of \(\mathbb Q\Lambda\) in \(U_\Lambda\) for some embedding \(H\hookrightarrow\Lambda\) in a torsion-free group, using the induced inclusion on affiliated algebras.
We do not assume that it belongs to the division closure over \(H\) itself.

There exist
\[
     t\in(\operatorname{supp}\alpha(u))^{-1}\operatorname{supp}u
                  \ \cap\ \mathcal C,\qquad
     r\in tJ,\qquad W\in E_J^\times
\]
such that
\[
 \boxed{\quad \beta^2(r)\beta(r)r=e,\qquad
                  X=2\beta(W)r W^{-1}.\quad}                          \tag{2}
\]
In particular \(uW=2\alpha(u)\beta(W)r\).
Conversely (2) gives the product identity in (1) by cancellation when \(X\) is the stated ratio.

The double coset \(KrJ=KtJ\) is unique among representations (2) with the fixed \(J,K\), even allowing \(W\in U_J^\times\).
For this representative put
\[
                  \sigma(x)=r^{-1}\beta(x)r,\qquad
                   D=J\cap r^{-1}Kr .
\]
Then
\[
        B=\langle J,r^{-1}Kr\rangle,\qquad
        \sigma^3=\mathrm{id},\qquad \sigma(D)=D .
\]
For \(r'\in tJ\), the equality \(\beta^2(r')\beta(r')r'=e\) holds exactly for
\[
       r'=r z,\qquad z\in D,\qquad \sigma^2(z)\sigma(z)z=e.            \tag{3}
\]
In particular \(r\) is unique within this coset if \(D\) is trivial.

For every \(s\ge0\), with strict tails,
\[
   \tau\mathbf1_{(e^s,\infty)}(|W|)
       +\tau\mathbf1_{(0,e^{-s})}(|W|)
                 \ \ge\ \frac{\log 2}{12(s+\log 2)} .               \tag{4}
\]
No logarithmic moments are assumed in recovering \(r,W\).
If \(J\) is the whole supporting group and \(tJ\) contains the identity, the group test alone need not exclude anything.

## Argument

### Coefficients in larger groups

The [division criterion in L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) gives a division ring for the actual complex division closure on each torsion-free group.
Its rational-coefficient division closure is therefore also a division ring.
Indeed each nonzero member has an affiliated inverse, which the definition of division closure includes.
For any two embeddings of \(H\) as above, form the free product of the two larger groups with \(H\) amalgamated.
This group is torsion-free by the [tree argument of C1939](Yin_C_A1939_v1.md#necessity-of-a-representative-and-of-shared-coefficients).
Both inclusions on \(U_H\) agree there.
They preserve and reflect units and preserve rational expressions by [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Thus \(E_H\) is a division ring, since all finite choices can be realized together.
It is preserved by group isomorphisms by composing the embeddings.
For \(H\le G\) torsion-free we have \(E_G\cap U_H=E_H\).
One direction uses the restricted embedding of \(H\), and the other uses the amalgam of the larger group for \(H\) with \(G\) over \(H\).

The involution of the underlying Hilbert space given by complex conjugation of coefficients in the group basis induces a conjugate-linear multiplicative map on affiliated operators.
It respects the subgroup inclusions and fixes rational group-ring elements and their inverses when defined.
Thus it fixes all elements of \(E_H\).
There is no \(z\in E_H\) with \(1+z+z^2=0\).
Indeed factor this polynomial inside the actual **complex** division ring of a realizing group.
A zero would be a nonreal scalar, contrary to the conjugation property.

### Starting from the two intersections

Use the [three-letter extension of C1937](Yin_C_A1937_v1.md#exact-intersections), writing the letters \(a_0,b_0,c_0\) and the new ratio \(b_0^{-1} X a_0\).
The corresponding adjacent groups for its least supporting subgroup are \(a_0^{-1}Ja_0,b_0^{-1}Kb_0\).
By [the periodic application of C1939](Yin_C_A1939_v1.md#periodic-products-and-the-least-coset) and A0001 on the amalgam there, we have the factorization (4) of that claim, with the representative chosen by (2) there.
The representative for the translated numerator \(u a_0\) is \(b_0^{-1}t a_0\) with \(t\in(\operatorname{supp}\alpha(u))^{-1}\operatorname{supp}u\).
The two unit factors in that calculation are rational over the amalgam with rational scalars, by the inverse entries and pivot proof in C1939.
Moving its left factor past the representative conjugates the second vertex subgroup back to \(b_0^{-1}Kb_0\).
Undoing the translations therefore gives
\[
                   Y=X/2=k\, t\, c^{-1},\qquad
                         k\in E_K^\times,\ c\in E_J^\times .         \tag{5}
\]
All statements of affiliation here concern the actual two subgroups.
The larger groups are needed for rationality only.

Since \(K\le A,\ J\le B\), we have \(t=k^{-1}Y c\in U_A s_0=s_0 U_B\).
Thus \(t\in\mathcal C\), by restriction of Fourier support.
For any factorization \(Y=k' r (c')^{-1}\) with \(k'\in U_K^\times,\ c'\in U_J^\times\), the same argument gives \(r\in\mathcal C\).
Moreover \((k')^{-1}kt=r(c')^{-1}c\) has nonzero bounded transform supported both on \(Kt\) and on \(rJ\), giving \(KrJ=KtJ\) as in [C1938](Yin_C_A1938_v1.md#uniqueness-and-logarithms).
In this case \(X\) is carried on \(r\langle J,r^{-1}Kr\rangle\) by the factorization.
The displayed subgroup is contained in \(B\), since \(A=rBr^{-1}\).
Minimality of \(\mathcal C\) gives equality of the two subgroups.

### Locating a residual factor on an invariant subgroup

Write \(V=\beta^2 k\in E_J^\times\), \(Z=c^{-1} V\in E_J^\times\).
Then \(Y=\beta(V)t Z V^{-1}\).
Telescoping the three translates in (1) gives
\[
                        \beta^2(t Z)\beta(t Z)t Z=1.                 \tag{6}
\]
For the calculation use the auxiliary semidirect product \(\Gamma\rtimes C_3\) with generator \(b\) of the cyclic factor acting by \(b x b^{-1}=\beta(x)\).
This auxiliary group has torsion.
No rank assumption is applied to it.
Put
\[
       f=b^{-1}t,\quad \gamma(x)=f^{-1}x f=t^{-1}\beta(x)t,\quad
                       p=f^3=\beta^2(t)\beta(t)t .
\]
Then \(\gamma(p)=p\), \(\gamma^3(x)=p^{-1}x p\).
Equation (6) is \((f Z)^3=1\), or
\[
         1=p\,\gamma^2(Z)\gamma(Z)Z
            =\gamma^{-1}(Z)p\,\gamma(Z)Z .
\]
Put \(B_i=\gamma^i(B)\), now for every integer \(i\).
Since \(t B t^{-1}=A\), we have \(B_{-1}=\beta^2 A\) and
\[
       J=B_{-1}\cap B_0,\qquad
       \gamma J=B_0\cap B_1,\qquad
       D_0=J\cap\gamma J=B_{-1}\cap B_0\cap B_1 .
\]
Thus \(\gamma^{-1}(Z)p=(\gamma(Z)Z)^{-1}\) belongs to \(U_B\).

Choose one label \(z\) in the nonempty Fourier support of the bounded transform of \(Z\).
Then \(z\in J\) and \(\gamma^{-1}(z)p\in B\), by covariance of the transform under group translations and automorphisms.
It follows that \(z p\in B_1\).
All labels \(z'\) in the same support have \(z'z^{-1}\in J\cap B_1=D_0\).
Consequently \(Z\in U_{D_0} z\).
In addition
\[
             z^{-1}D_0 z=J\cap p B_1 p^{-1}
                  =J\cap B_{-2}=\gamma^{-1}D_0 ,
\]
using \(z\in J,\ z p\in B_1\) and the formula for \(\gamma^3\).
Write \(D_*=\gamma^{-1}D_0,\ F=f z,\ Z_*=z^{-1}Z\).
We obtain
\[
           Z_*\in E_{D_*}^\times,\qquad F^{-1}D_*F=D_*,
                          \qquad (F Z_*)^3=1.                         \tag{7}
\]
Indeed \(Z_*\) belongs both to \(U_{D_*}\) and \(E_J\).
The formula for conjugation by \(F^{-1}\) follows from \(z^{-1}\gamma(D_*)z=D_*\).
It now follows from (7) that \(F^3\in D_*\), since the three corresponding translates of \(Z_*\) are units of \(U_{D_*}\), and a group element in this algebra lies in \(D_*\).

### A torsion element in the same coset

In the auxiliary group put \(P=\langle D_*,F\rangle\).
The subgroup \(D_*\) is normal and has index three since \(F^3\in D_*\) and \(F\) maps to a generator of \(C_3\).
Suppose \(P\) is torsion-free.
Choose a torsion-free group \(\Lambda\) realizing the membership \(Z_*\in E_{D_*}\).
Then \(P*_{D_*}\Lambda\) is torsion-free.
Equation (7) holds in \(U_P\), since the inclusion into the auxiliary group is faithful and all its entries are from \(U_P\).
It therefore holds in the amalgam as well.
There \(F Z_*\) belongs to the actual complex division closure, a division ring by A0001.
Factoring the polynomial \(x^3-1\) over the central scalars forces \(F Z_*\) to be a scalar.
But \(F\notin D_*\), whereas \(Z_*\) is an affiliated unit over \(D_*\), a contradiction.

Thus \(P\) has a nonidentity torsion element.
Any finite cyclic subgroup injects into the quotient by \(D_*\) because \(D_*\) is torsion-free.
Inverting the element if needed, we have some \(l\in D_*\) with \(F_1=F l\) of order three.
Set \(r=t z l\), which lies in \(tJ\).
Then \(F_1=b^{-1}r\) and
\[
             \beta^2(r)\beta(r)r=e,\qquad
                (F_1 Z_1)^3=1,\qquad Z_1=l^{-1}Z_*\in E_{D_*}^\times .
\]
The automorphism \(\sigma\) in the statement is conjugation by \(F_1^{-1}\), hence has cube the identity.
It preserves \(D_*\), and \(J\cap\sigma J=J\cap l^{-1}z^{-1}\gamma(J)z l=l^{-1}z^{-1}D_0 z l=D_*\).
Thus \(D_*=D\) since \(\sigma J=r^{-1}Kr\).

### Removing the remaining coefficient

From (7) with \(F_1,Z_1\) and \(F_1^3=e\) we have
\(\sigma^2(Z_1)\sigma(Z_1)Z_1=1\).
On \(E_D\) use the additive map
\[
                            T(y)=Z_1^{-1}\sigma(y).
\]
Its cube is the identity by the order of factors in this last equation.
I claim \(I+T+T^2\ne0\).
If \(\sigma\) acts trivially on \(E_D\), the contrary would give \(1+Z_1^{-1}+Z_1^{-2}=0\) on evaluating at one, already excluded.
Otherwise choose \(a\in E_D\) with \(\sigma(a)\ne\sigma^2(a)\).
If the three-term sum were zero, subtract its value at \(y\) times \(\sigma^2(a)\) from its value at \(ya\).
Using \(T(ya)=T(y)\sigma(a)\) gives
\[
           y(a-\sigma^2(a))+T(y)(\sigma(a)-\sigma^2(a))=0 .
\]
Thus \(T(y)=y c_0\) for the fixed element
\(c_0=(\sigma^2(a)-a)(\sigma(a)-\sigma^2(a))^{-1}\) of the division ring.
Again \(1+c_0+c_0^2=0\) would follow by evaluation at one, a contradiction.

Take \(h\ne0\) in the image of this three-term sum.
It is fixed by \(T\), so \(Z_1=\sigma(h)h^{-1}\).
We obtain
\[
           tZ=r Z_1=\beta(h) r h^{-1},\qquad
                   Y=\beta(Vh) r (Vh)^{-1}.
\]
Thus \(W=Vh\) belongs to \(E_J^\times\), proving (2).
Conversely in the three translates of \(X/2\) in (2) the adjacent changes cancel and the remaining product is \(W\beta^2(r)\beta(r)rW^{-1}=1\).

### Other representatives and logarithmic tails

If \(r'=r z'\in tJ\), we have \(z'\in J\) and
\[
           \beta^2(r')\beta(r')r'=(F_1 z')^3
                                    =\sigma^2(z')\sigma(z')z'.
\]
When this equals \(e\), \(\sigma^{-1}(z')=\sigma^2(z')\) lies in \(B\) since \(J,\sigma J\le B\).
Consequently \(z'\in J\cap\sigma B=J\cap\sigma J=D\), using \(J=B\cap\sigma^{-1}B\) since \(r B r^{-1}=A\).
This gives (3) in both directions.

Finally the product inequality in [C1939](Yin_C_A1939_v1.md#comparing-the-tails) bounds the high trace of \(X/2\) above \(e^{2s}\) by the sum of those of \(\beta(W)\) and \(W^{-1}\) above \(e^s\).
The latter sum is the left side of (4), by the trace-preserving action and polar decomposition.
The high trace of \(X/2\) is at least the right side by [C1922 (3)](Yin_C_A1922_v1.md#two-equations-and-their-spectral-cost) at \(2s+\log 2\).
In particular at least one of the two logarithmic parts for \(W\) has infinite trace.
This conclusion is in \(U_J\), but the rational formula for \(W\) may still need a larger group.
The argument does not assert determinant failure for a group-ring matrix over \(J\) alone or existence of a solution of (1).

## Current assessment

[Selected decision](#decision-reviewed-coset-period)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:03 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Least coset, exact group representative, adjacent change of coordinates, other representatives and logarithmic tails under the global rank premise. |
| argument | [Argument](#argument) | Real coefficients in larger groups, transfer by amalgamation, support calculations with three conjugates, index-three subgroup, removal of the residual coefficient and tail comparison. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Division criterion for the actual complex group algebra under the stated A0001 premise. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions and rational expressions over subgroups. |
| dependency | [C1937](Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Least coset, three letters and exact intersections. |
| dependency | [C1939](Yin_C_A1939_v1.md#decision-reviewed-amalgam-tests) | Rank alternative for the translated numerator, rational inverse entries over the amalgam, amalgamation and tail comparison. |
| dependency | [C1938](Yin_C_A1938_v1.md#decision-reviewed-middle-fraction) | Double coset comparison by a bounded transform. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic equations and high tail at the scaled threshold. |
| support | [C1114](Yin_C_A1114_v1.md#statement) | Motivation for the global rank premise in the torsion-free question. |

### Decision reviewed-coset-period

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:07 |
| status | proved |
| reason | I accept the group representative in the specified coset, the change in the smaller intersection, the other representatives and the strict tails. The rational expressions may require a torsion-free overgroup and the integer rank premise is global. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Least coset, exact group representative, adjacent change of coordinates, other representatives and logarithmic tails under the global rank premise. |
| argument | [Argument](#argument) | Real coefficients in larger groups, transfer by amalgamation, support calculations with three conjugates, index-three subgroup, removal of the residual coefficient and tail comparison. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Division criterion for the actual complex group algebra under the stated A0001 premise. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions and rational expressions over subgroups. |
| dependency | [C1937](Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Least coset, three letters and exact intersections. |
| dependency | [C1939](Yin_C_A1939_v1.md#decision-reviewed-amalgam-tests) | Rank alternative for the translated numerator, rational inverse entries over the amalgam, amalgamation and tail comparison. |
| dependency | [C1938](Yin_C_A1938_v1.md#decision-reviewed-middle-fraction) | Double coset comparison by a bounded transform. |
| dependency | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Periodic equations and high tail at the scaled threshold. |
| support | [C1114](Yin_C_A1114_v1.md#statement) | Motivation for the global rank premise in the torsion-free question. |
| review | [R1910](../audits/reviews/Yin_R_A1910_v1.md#finding) | Independent check of both support transfers, the index-three subgroup, the coefficient calculation and the quantitative bound. |

---
author: Yin
---
# Descending extensions to torsion-free elementary amenable quotients

A unitary multiplier on a compact special group comes from a torsion-free elementary amenable quotient.
The quotient can be chosen to remember a prescribed homomorphism to an elementary amenable group.
The same construction works for a nonabelian kernel with elementary amenable outer action.
The kernel need not be finitely generated or torsion-free.

I obtained the argument for Yin on 21 December 2026 UTC while extending the [finite-support calculation on surfaces](Yin_C_A1172_v1.md#statement) for [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The starting point is [Schreve's factorization argument](../literature/pdf/Sch14b--arxiv-v2.pdf#page=5).
Here the extension itself must descend.
In particular, preserving a finite quotient of the kernel alone would not preserve a prescribed irrational multiplier.

## Statement

Let \(S\) be a retract of a subgroup of finite index in a right-angled Artin group on a finite graph.
This includes the fundamental group of any compact special cube complex.
Suppose
\[
               1\longrightarrow M\longrightarrow E
                    \xrightarrow{p} S\longrightarrow 1
\]
is an extension of discrete groups.
Assume the image of \(S\) in \(\operatorname{Out}(M)\) is elementary amenable.
Fix a homomorphism \(f:E\rightarrow P\) such that \(f(E)/f(M)\) is elementary amenable.
There is a normal subgroup \(D\) of \(E\) satisfying
\[
     D\subseteq\ker f,\qquad D\cap M=1,\qquad
              S/p(D)\ \text{is torsion-free elementary amenable}.       \tag{1}
\]
Equivalently the bottom row in the diagram
\[
\begin{array}{ccccccccc}
 1&\longrightarrow&M&\longrightarrow&E&\longrightarrow&S&\longrightarrow&1\\
 &&\Vert&&\downarrow&&\downarrow\\
 1&\longrightarrow&M&\longrightarrow&E/D&\longrightarrow&S/p(D)&\longrightarrow&1
\end{array}
\]
is an extension over such a quotient, the top row is its pullback along the indicated quotient, and \(f\) factors through \(E/D\).
One can impose any finite list of maps \(f_i\) at once, requiring \(D\subseteq\bigcap_i\ker f_i\), provided \(f_i(E)/f_i(M)\) is elementary amenable for each \(i\).

In particular, a central extension by any abelian group descends, including one defined by an arbitrary normalized \(\mathbb T\)-valued two-cocycle for the trivial action.
Here the circle carries the discrete group structure.
Descent means the cocycle is cohomologous to an inflation, so a change of phases of basis elements suffices for the twisted group algebra.
For \(M=1\) every elementary amenable quotient of \(S\) factors through a torsion-free elementary amenable quotient.
If \(M\) itself is torsion-free elementary amenable then \(E/D\) in (1) is also torsion-free elementary amenable.

One can also replace \(S\) as base by a group \(\Gamma\) containing such an \(S\) as a **normal** subgroup of finite index.
Use the same assumptions about the outer image and the prescribed maps on the full extension.
In this version we get \(p(D)\subseteq S\), \(S/p(D)\) torsion-free elementary amenable and \(\Gamma/p(D)\) elementary amenable.
No assertion about the orders of finite subgroups of \(\Gamma/p(D)\) beyond the index bound is needed here.

## Argument

In (1) the map \(E\rightarrow S\times_{S/p(D)} E/D\) is injective by the intersection condition.
It is surjective because one can adjust the projection to \(S\) by multiplying a representative by an element of \(D\).
For a central extension choose a section of the bottom row and pull it back.
Any other section differs by an \(M\)-valued function, giving the coboundary assertion.
We give the proof for a finite list, writing \(f\) for each member when discussing conditions imposed separately on every member.
We take intersections of kernels on the quotient for this list, so no hypothesis about the diagonal image of \(M\) in a product of targets is needed.

### Removing one Artin generator

First take \(S=A\), a right-angled Artin group.
Its generators are the vertices of a finite simplicial graph and the relations are commutation for adjacent vertices.
We argue by induction on the number of vertices, for all \(M,E,f\) at once.
The empty graph allows \(D=1\).
Remove a vertex \(t\), and let \(B\) be the group on the remaining induced graph and \(C\le B\) the group on the neighbors of \(t\).
These groups are retracts by killing the omitted generators.
In particular we have a retraction \(r:B\rightarrow C\).
The presentation of \(A\) adjoins \(t\) to \(B\) with \(tct^{-1}=c\) for \(c\in C\).

Write \(E_B,E_C\) for the corresponding inverse images.
Choose a lift \(T\) of \(t\).
Conjugation by \(T\) gives an automorphism \(\alpha\) of \(E_C\) inducing the identity on \(C\).
The presentation of \(E\) adjoins \(T\) to \(E_B\) with
\[
                  T u T^{-1}=\alpha(u) \qquad(u\in E_C).                \tag{2}
\]
Indeed the presented group maps onto \(E\) and its copy of \(M\) is normal.
After dividing by that copy it gives precisely the presentation of \(A\).
The map on \(M\) is injective since its composite into \(E\) is the original inclusion.

Apply induction over \(B\) with \(f|_{E_B}\), and call the resulting subgroup \(D_B\).
Write \(L=p(D_B)\lhd B\).
Then \(B/L\) is torsion-free elementary amenable and \(p\) identifies \(D_B\) with \(L\).
Write \(n(l)\) for the unique lift of \(l\in L\) in \(D_B\).
It centralizes \(M\) since the two normal subgroups have trivial intersection.
Conjugation by \(e\in E_B\) takes it to \(n(p(e)l p(e)^{-1})\).

On \(L\cap C\) measure the failure of (2) to pass to the quotient by \(D_B\) by
\[
                       \psi(l)=\alpha(n(l))\,n(l)^{-1}.                \tag{3}
\]
This is in \(M\), and both factors centralize \(M\), so \(\psi(l)\in Z(M)\).
It is a homomorphism since the lifts in \(D_B\) commute with its values.
For \(e\in E_C\) the elements \(\alpha(e)\) and \(e\) differ by an element of \(M\).
Consequently
\[
                 \psi(p(e)l p(e)^{-1})=e\psi(l)e^{-1},
\]
using also that \(e n(l)e^{-1}\) centralizes \(M\).
In particular \(J=\ker\psi\) is normal in \(C\).
The group \(C/J\) is elementary amenable since \(C/(L\cap C)\) embeds in \(B/L\) and \((L\cap C)/J\) is abelian.

Apply induction to the strictly smaller graph of \(C\) with **trivial** kernel and prescribed map \(C\rightarrow C/J\).
We obtain a quotient \(v:C\rightarrow V\) with torsion-free elementary amenable target and \(\ker v\subseteq J\).
This use of induction avoids any condition on torsion in \(Z(M)\).
Replace \(D_B\) by
\[
                    D'_B=D_B\cap\ker(v r p|_{E_B}).
\]
Its projection \(L'\) has \(B'=B/L'\) embedded in \((B/L)\times V\).
Hence \(B'\) is torsion-free elementary amenable.
The group \(D'_B\cap E_C\) is fixed pointwise by \(\alpha\) by (3), because \(r|_C\) is the identity.

### A free subgroup and a centralizer

Put \(E'_B=E_B/D'_B\), let \(E'_C\) be the image of \(E_C\), and let \(C'\) be the image of \(C\) in \(B'\).
Use (2) with the induced automorphism of \(E'_C\) to adjoin \(T\) to \(E'_B\), obtaining \(E'\).
This is a quotient of \(E\) through which \(f\) factors, since \(D'_B\subseteq\ker f\).
The base \(E'_B\) embeds.
For example act on \(E'_B\) by left translations and realize \(T\) as the permutation \(u b\mapsto\alpha'(u)b\) for \(u\in E'_C\), choosing one representative \(b\) for each right coset of \(E'_C\).
This gives (2) faithfully on the base.
In particular \(M\) is still embedded, and it is normal.

Write \(A'=E'/M\).
It is obtained from \(B'\) by adjoining \(t\) commuting with \(C'\).
The kernel \(F\) of its retraction to \(B'\) killing \(t\) is free.
In fact \(A'\) is the semidirect product of the free group on \(B'/C'\) by \(B'\) acting by left translation on these letters.
The letter \(bC'\) maps to \(btb^{-1}\).
The inverse sends \(t\) to the letter \(C'\) and fixes \(B'\).
Both maps respect the relations.

Let \(N\) be the intersection of \(F\) with the kernels of the outer action and all the indicated quotient maps in the list
\[
             A'\longrightarrow\operatorname{Out}(M),\qquad
             A'\longrightarrow f(E)/f(M).
\]
It is normal in \(A'\) and \(F/N\) is elementary amenable.
The group \(F/[N,N]\) is torsion-free by [Schreve, Lemma 3.3](../literature/pdf/Sch14b--arxiv-v2.pdf#page=5).
It is elementary amenable by its normal abelian subgroup \(N/[N,N]\).
Thus \(A'/[N,N]\), an extension of this group by \(B'\), is torsion-free elementary amenable.

In the preimage of \(N\) in \(E'\) take the centralizer \(W\) of \(M\).
It is normal in \(E'\) and maps onto \(N\).
Indeed the action of any lift is inner, so correcting by an element of \(M\) gives a lift that centralizes \(M\).
Its kernel \(Z(M)\) is central in \(W\).
The group \(N\) is free as a subgroup of \(F\), by [the subgroup theorem for free groups](../literature/pdf/Loh17--author.pdf#page=104).
Lifting a free basis splits this central extension.
Thus \(W\cong Z(M)\times N\) over \(N\), so
\[
             [W,W]\cap M=1,\qquad [W,W]\longmapsto[N,N]
                              \ \text{is an isomorphism}.             \tag{4}
\]
Moreover \(f(W)\subseteq f(M)\) and \(f(W)\) centralizes \(f(M)\).
It follows that \([W,W]\subseteq\ker f\), using the factored map on \(E'\).
The inverse image of \([W,W]\) in \(E\) now satisfies (1).
This finishes the induction.

### Finite index and retracts

We show that the full assertion for a group \(A\) passes to a finite-index subgroup \(S\).
Let \(X=A/S\), choose representatives \(g_x\) with \(g_o=1\) at the identity coset, and put
\[
            h(a,x)=g_{ax}^{-1}a g_x\in S .
\]
Then \(h(ab,x)=h(a,bx)h(b,x)\).
Given the specified extension \(E\) of \(S\), form
\[
 \widetilde E=
     \{(a,(e_x)_{x\in X}):a\in A,\ e_x\in E,\ p(e_x)=h(a,x)\}
\]
with product
\[
        (a,(e_x))(b,(u_x))=(ab,(e_{bx}u_x)).
\]
The identity for \(h\) verifies the law, with inverse coordinates \(e_{a^{-1}x}^{-1}\).
This is an extension of \(A\) by \(M^X\).

The outer action has elementary amenable image.
In fact conjugation permutes the factors and acts on each through the corresponding lift \(e_x\).
Modulo inner automorphisms this comes from the finite wreath product construction on the original outer image, namely its \(X\)-fold product extended by the permutation group on \(X\).
This assertion uses the homomorphism to \(\operatorname{Out}(M^X)\) induced by permuting coordinates and applying automorphisms separately, since inner automorphisms in each coordinate give an inner automorphism of the product.

For each \(f\) use the map recording the permutation of \(X\) and the entries \(f(e_x)\), with the same multiplication law as above.
The image of \(M^X\) is \(f(M)^X\).
After dividing it out the image embeds into the corresponding product with permutations on \(f(E)/f(M)\), hence is elementary amenable.
Include also the permutation of \(X\) by itself.
Apply (1) on \(A\) with this list and write \(\widetilde D\) for the resulting subgroup.
Its projection \(L\) to \(A\) is contained in the kernel of the permutation action and hence in \(S\).

On the preimage of \(S\) in \(\widetilde E\), evaluation at \(o\) is a homomorphism onto \(E\) over \(S\), since \(h(a,o)=a\) there and all other coordinates can be lifted arbitrarily.
The image \(D\) of \(\widetilde D\) is therefore normal in \(E\), is killed by each \(f\), and projects to \(L\).
An element of \(\widetilde D\) evaluating into \(M\) lies in \(M^X\), so is trivial.
Thus \(D\cap M=1\), and \(S/L\) is a subgroup of the torsion-free elementary amenable group \(A/L\).
This proves (1) for \(S\).

Finally if \(r:A\rightarrow S\) is a retraction, pull the extension of \(S\) back to \(A\) along \(r\).
Compose each \(f\) with the map from the pullback to \(E\).
The outer image and all the quotient images are unchanged.
Intersect the resulting normal subgroup with the preimage of \(S\), which identifies with \(E\).
Its projection is the intersection with \(S\) of the original projection, so the resulting quotient of \(S\) embeds into the torsion-free elementary amenable quotient of \(A\).

The compact special case follows from [the virtual retraction theorem in Schreve, Theorem 6.2](../literature/pdf/Sch14b--arxiv-v2.pdf#page=12).
The Artin group can be taken on a finite graph.
Even if the ambient graph is larger, the image of the finitely generated group uses only finitely many vertices.
Intersecting the finite-index subgroup with that full subgraph group retains the retraction.

### Finite extensions of the base

Now take \(E\rightarrow\Gamma\) as in the last assertion and apply (1) over \(S\) to the inverse image of \(S\) with all the prescribed maps restricted.
Let \(D_1,\ldots,D_m\) be the distinct conjugates in \(E\) of the resulting subgroup, including that subgroup.
There are finitely many by normality in the inverse image of \(S\).
All are killed by the prescribed maps and normal in that inverse image.
Their projections \(L_i\) are normal in \(S\), each with torsion-free elementary amenable quotient.
Put \(J=\bigcap_i L_i\).
The quotient \(S/J\) embeds in the finite product of these quotients.

Over \(J\) compare the lifts \(n_i:J\rightarrow D_i\).
Each centralizes \(M\), and hence \(n_i(l)n_1(l)^{-1}\in Z(M)\) defines a homomorphism on \(J\).
Its kernel is normal in \(S\), since each lift is equivariant for conjugation by the preimage of \(S\).
The common kernel \(J'\) is precisely the projection of \(\bigcap_i D_i\).
Thus \(J'\) is normal in \(\Gamma\) and \(J/J'\) abelian.
In particular \(S/J'\) is elementary amenable.

Use (1) with trivial kernel on \(S\) for the map \(S\rightarrow S/J'\).
Taking the intersection of the finitely many \(\Gamma\)-conjugates of the resulting subgroup gives \(L\lhd\Gamma\) contained in \(J'\), with \(S/L\) torsion-free elementary amenable by the same product argument.
Finally set
\[
                        D=p^{-1}(L)\cap\bigcap_i D_i .
\]
This is normal in \(E\), is killed by all the given maps, meets \(M\) trivially and projects onto \(L\).
The natural projection of \(\Gamma/L\) to \(\Gamma/S\) is injective on every finite subgroup.

Throughout we use the elementary amenable closure properties in [Schreve, §3](../literature/pdf/Sch14b--arxiv-v2.pdf#page=4), including passage to subgroups, quotients and extensions.
No residual finiteness of the elementary amenable groups has been used.

## Current assessment

[Selected decision](#decision-reviewed-extension-descent)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:45 |
| status | open |
| reason | The compatibility homomorphism takes values in the center and can be killed by induction, including when that center has torsion. I submit the full descent and the passage to finite extensions for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Descent, finite lists, compact special groups, central multipliers and the finite extension version. |
| argument | [Argument](#argument) | Correction on a vertex link, commutator quotient of a centralizer, finite induction, retractions and common lifts. |
| dependency | [Sch14b](../literature/pdf/Sch14b--arxiv-v2.pdf#page=5) | Lemma 3.3, the elementary amenable closure properties on p. 4 and the virtual retraction theorem on p. 12 of arXiv v2. |
| dependency | [Loh17](../literature/pdf/Loh17--author.pdf#page=104) | Corollary 4.2.8 for an arbitrary subgroup of a free group. |

### Decision reviewed-extension-descent

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:49 |
| status | proved |
| reason | I accept the proof and R1124. The refinement over the link kills the central correction even with torsion, and the centralizer removes the commutator subgroup without identifying kernel elements. Separate quotient maps accommodate a finite list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Descent, finite lists, compact special groups, central multipliers and the finite extension version. |
| argument | [Argument](#argument) | Correction on a vertex link, commutator quotient of a centralizer, finite induction, retractions and common lifts. |
| dependency | [Sch14b](../literature/pdf/Sch14b--arxiv-v2.pdf#page=5) | Lemma 3.3, the elementary amenable closure properties on p. 4 and the virtual retraction theorem on p. 12 of arXiv v2. |
| dependency | [Loh17](../literature/pdf/Loh17--author.pdf#page=104) | Corollary 4.2.8 for an arbitrary subgroup of a free group. |
| review | [R1124](../audits/reviews/Yin_R_A1124_v1.md#finding) | Descent with outer action, common lifts, finite lists, the pullback, both finite-index operations and the two cited inputs. |

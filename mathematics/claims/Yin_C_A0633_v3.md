---
author: Yin
---

# Which central relations remain after adding integer characters

The main researcher and a strategy delegate for Yin extended the argument of [v1](Yin_C_A0633_v1.md#scope-of-the-partial-argument) on 15 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#finite-matrices-over-the-right-group).
We retain the equivalence and determinant question of v1 and its proof of necessity.
The delegate supplied the commutator calculation in (4) and the application through the ordered jumps.
The calculation explains which relations must survive even after the choice of a separate auxiliary cover for each finite table.

Following a question raised in the independent inspection of [v2](Yin_C_A0633_v2.md#application-to-the-determinant), the main researcher for Yin on 15 December 2026 UTC limits the determinant application explicitly to sufficiency.
In v2 the final sentence could be read as claiming nonnecessity of the entire hypothesis with its existential choice of ordered image.
The argument proves the equivalence for a prescribed normal subgroup and gives a sufficient criterion for (3).
It needs no converse or counterexample to a converse.

## Statement

Let \(Z\) be a central convex subgroup in a bi-ordered group \(B\), with quotient \(Q=B/Z\).
Use \(Z\) additively.
For every convex jump \(J<H\le Z\) fix the map \(\chi_H:H\to H/J\subseteq\mathbb R\) and a set \(\mathcal S_H\) of positive integers containing one.
For a subgroup \(E\le Z\) impose the following condition at every such jump.
The homomorphisms \(\rho:\chi_H(E\cap H)\to\mathbb Q\) satisfying
\[
           \sup_{u\in\chi_H(E\cap H),\ s\in\mathcal S_H}
                       \gcd(\operatorname{den}(\rho(u)),s)<\infty    \tag{1}
\]
must separate points.
We say that \(E\) satisfies (1) when this holds at all the indicated jumps.
The denominator is positive and reduced, with \(\operatorname{den}(0)=1\).

Fix a normal subgroup \(N\trianglelefteq Q\).
Choose a free presentation \(p:F\to Q\) with kernel \(R\) and lift \(p\) to \(h:F\to B\) using the free generators.
Write
\[
 \begin{split}
   L&=R/[F,R],\qquad
   I=\bigcap_{\xi\in\operatorname{Hom}(L,\mathbb Z)}\ker\xi,\\
   L_D&=\operatorname{image}\bigl(R\cap[p^{-1}D,p^{-1}D]\to L\bigr),\\
   E_D&=\kappa(I\cap L_D)\le Z ,
 \end{split}                                                         \tag{2}
\]
where \(\kappa:L\to Z\) is induced by \(h|_R\), since \(Z\) is central.
These are definitions from the chosen presentation, without any finiteness assumption on \(L\).
The following three conditions are equivalent.

1. For every finitely generated subgroup \(D\le N\), the subgroup \(E_D\) satisfies (1).
2. There exists a central extension \(A\to U\to Q\), with kernel \(A\) separated by integer characters, such that in
   \[
                         B^+=B\times_Q U
   \]
   every finitely generated subgroup \(\Delta\) mapping into \(N\) has \(\Delta\cap Z\) satisfying (1).
   Here \(Z\) is included by \(z\mapsto(z,1)\).
3. The second assertion holds with the extra requirement that any one prescribed finite table in \(B\) can be lifted to \(B^+\) keeping all its specified word identities and making the \(U\)-coordinate of every listed word over the identity of \(Q\) trivial.
   The auxiliary central extension is allowed to depend on the table.

In particular the first condition is independent of the free presentation and the choices of lifts.
Full lifting of the central cocycle as in [C631 (1)](Yin_C_A0631_v1.md#statement) for some section is equivalent to \(\kappa(I)=0\).
For (1) on the \(E_D\) one only tests the indicated intersections and need not obtain zero.

### Application to the determinant

Take any extension \(1\to K\to G\xrightarrow{\pi}B\to1\) with \(K\) torsion-free abelian.
Let \(\mathcal S_H\) be the actual least finite periods of elements of \(K\) under single elements of \(H\).
For each finite list of positive elements of \(Q\), suppose there is a surjective homomorphism \(f:Q\to T\) into an ordered group of the class \(\mathcal C\) of [C627](Yin_C_A0627_v1.md#statement), nonnegative on the list, such that the following hold.

* The convex jump quotients of \(N=\ker f\) with its induced order are separated by integer characters.
* The equivalent conditions above hold for this \(N\).

Then
\[
       \ell_G(D_0)\ge\ell_K(c(D_0)),\qquad
       \mathcal P_G(X)\ge\ell_K(c(D_0))
                 \ge\sum_{p\ \mathrm{prime}}(r-r_p(X))\log p\ge0.     \tag{3}
\]
Use the conventions of [C568](Yin_C_A0568_v1.md#statement), including left convolution, regular trace summed on matrix diagonals, ordinary and omitted-zero logarithms and the first coefficient in the given order.
The first bound uses every full square \(D_0\) over the finite crossed sums \(\mathbb C(K)*B\).
The second uses any integral rectangular group-ring matrix \(X\) of positive rank \(r\), any full submatrix \(D_0\) of size \(r\) and the [residue ranks of C567](Yin_C_A0567_v1.md#statement).
Nonnegativity includes rank zero and holds on every finite extension of \(G\).
The equivalence concerns the specified auxiliary central extensions for a given \(N\).
We leave necessity of the determinant criterion open.

## Argument

We use the [complete argument of v2](Yin_C_A0633_v2.md#argument) for the asserted equivalence and determinant estimates.
In particular its [commutator equality (4)](Yin_C_A0633_v2.md#a-cover-retaining-each-finite-table) is for each fixed \(N\).
The [application](Yin_C_A0633_v2.md#a-cover-for-the-determinant-comparison) chooses \(N=\ker f\) separately for each list.
No step infers the existence of such an \(f\) from a logarithmic determinant inequality.

## Current assessment

[Selected decision](#decision-reviewed-central-relations)

## Assessment history

### Decision sufficient-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:16 |
| status | open |
| reason | The statement is confined to the implications proved by the selected argument. The new scope awaits independent reinspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the three conditions, independence, full lifting and the determinant comparison (3). |
| argument | [Argument of v2](Yin_C_A0633_v2.md#argument) | Necessity, construction with finite tables, equality (4), stability under the two finitely generated quotients, ordered pullback and determinant estimates. |
| support | [Scope of the application](#argument) | Explanation of the distinction between the two quantifiers. |
| dependency | [C631](Yin_C_A0631_v1.md#imposing-finitely-many-central-relations) | Saturation of the auxiliary coordinates, coordinate order, pullback and the presentation construction. |
| dependency | [C632](Yin_C_A0632_v1.md#a-cover-for-one-finite-table) | Finite generation in the central subgroup and passage to the quotient. |
| dependency | [C630](Yin_C_A0630_v1.md#statement) | Finite table transfer, arithmetic inequality and finite extensions. |
| dependency | [C629](Yin_C_A0629_v1.md#statement) | Kernel test at each jump of the central subgroup. |
| dependency | [C627](Yin_C_A0627_v1.md#consequence-for-group-rings) | Class of ordered images and alternative (4) at the jumps above the kernel. |
| dependency | [C568](Yin_C_A0568_v1.md#statement) | Integer character alternative and conventions for logarithms. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Definition of the first coefficient and the residue ranks. |
| support | [Hun74, p. 73](../literature/pdf/Hun74.pdf#page=99) | Theorems II.1.4 and II.1.6 on finitely generated abelian groups, checked in [R583](../audits/reviews/Yin_R_A0583_v1.md#sources-and-limits). |

### Decision reviewed-central-relations

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:19 |
| status | proved |
| reason | The commutator calculation gives the exact intersection up to two finitely generated quotients. The order used for each finite list preserves both the original signs and the periods at jumps in the center. The independent reinspection covers this sufficient criterion and the full fixed-kernel equivalence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the three conditions, independence, full lifting and the determinant comparison (3). |
| argument | [Argument of v2](Yin_C_A0633_v2.md#argument) | Necessity, construction with finite tables, equality (4), stability under the two finitely generated quotients, ordered pullback and determinant estimates. |
| support | [Scope of the application](#argument) | Explanation of the distinction between the two quantifiers. |
| dependency | [C631](Yin_C_A0631_v1.md#imposing-finitely-many-central-relations) | Saturation of the auxiliary coordinates, coordinate order, pullback and the presentation construction. |
| dependency | [C632](Yin_C_A0632_v1.md#a-cover-for-one-finite-table) | Finite generation in the central subgroup and passage to the quotient. |
| dependency | [C630](Yin_C_A0630_v1.md#statement) | Finite table transfer, arithmetic inequality and finite extensions. |
| dependency | [C629](Yin_C_A0629_v1.md#statement) | Kernel test at each jump of the central subgroup. |
| dependency | [C627](Yin_C_A0627_v1.md#consequence-for-group-rings) | Class of ordered images and alternative (4) at the jumps above the kernel. |
| dependency | [C568](Yin_C_A0568_v1.md#statement) | Integer character alternative and conventions for logarithms. |
| dependency | [C567](Yin_C_A0567_v1.md#statement) | Definition of the first coefficient and the residue ranks. |
| support | [Hun74, p. 73](../literature/pdf/Hun74.pdf#page=99) | Theorems II.1.4 and II.1.6 on finitely generated abelian groups, checked in [R583](../audits/reviews/Yin_R_A0583_v1.md#sources-and-limits). |
| review | [R588, independent reinspection](../audits/reviews/Yin_R_A0588_v1.md#reinspection-of-the-sufficient-criterion) | Full statement of v3 using the argument of v2, including the limited scope of the application clarified in v3. |

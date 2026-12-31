---
author: Yin
---

# Quotient tests on single columns in the scalar divisibility construction

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), [C2006](Yin_C_A2006_v1.md#statement) would disprove uniformity from a growing sequence of scalar divisibility identities with specified arithmetic inputs.
We ask which cancellations one such identity already forces in torsion-free quotients.
The question remains relevant to dispersed outputs after [C2583](Yin_C_A2583_v1.md#statement), since it makes no reference to their diameter or number.
A failure of a forced cancellation below gives a torsion-free scalar zero divisor, hence a counterexample to **individual** finiteness.

## Statement

### Two tests

Let \(G\) be a discrete group, \(\Lambda\le G\) a subgroup and
\[
             Y=\sum_{s\in S} c_s s\ne0,\qquad
             Y X=E h,\qquad
             X,E,Y\in\mathbb Q G,\quad h\in\mathbb Q\Lambda,\quad
                       \varepsilon(h)=0 .                            \tag{1}
\]
Here \(\varepsilon\) is the sum of coefficients and \(S\) is the collected support.
For a group \(B\) and a subset \(K\), let \(N_B(K)\) be the intersection of kernels of all homomorphisms from \(B\) to torsion-free groups killing \(K\).
The quotient by this subgroup is torsion-free, since any positive power in the intersection forces the element itself to be in the intersection.

The following alternatives are necessary unless a pair of nonzero rational group polynomials has product zero in a torsion-free group.

1. Choose \(s_0\in S\), put \(B=\langle S^{-1}S\rangle\) and fix any \(x\in G\).
   With \(K_x=B\cap x\Lambda x^{-1}\), \(N_x=N_B(K_x)\), either \(s_0^{-1}Y\) becomes zero in \(\mathbb Q[B/N_x]\), or
   \[
                    \sum_{v\in N_x b x\Lambda} X(v)=0
                                      \qquad(b\in B),                 \tag{2}
   \]
   where \(X(v)\) is the coefficient at \(v\).
   This uses only a quotient of \(B\).
2. For each left coset \(u=x\Lambda\) put \(p_u=\sum_{v\in u}X(v)\).
   Use just the finitely many inputs \(u\) with \(p_u\ne0\).
   Draw every directed edge \(u\to s u\) of color \(s\in S\) into a separate output layer.
   Split each output into any parts with
   \[
                              \sum_{(s,u)\text{ in the part}}c_s p_u=0
   \]
   separately on each part.
   Take any connected component \(C\) after splitting.
   In the free group on symbols \(t_s\) impose the products of colors around all closed paths of \(C\), using inverse symbols backwards and the last edge acting on the left.
   Let \(P_C\) be the universal torsion-free quotient with these relations.
   Write \(d_v\in P_C\) for the path product from one chosen root to \(v\).
   Then
   \[
       \sum_s c_s t_s=0\text{ in }\mathbb Q P_C
                \quad\text{or}\quad
       \sum_{u\in C\ {\rm input}}p_u d_u=0\text{ in }\mathbb Q P_C .     \tag{3}
   \]
   Only finitely many relators before taking the torsion-free quotient are needed.
   For a given finite colored graph with the rational weights, satisfaction of (3) for all these splittings and components is semidecidable.

There is no assertion of injectivity for \(Y\) in these two tests.

### Independent coordinates

Use the setting of [C2575](Yin_C_A2575_v1.md#the-full-section) with scalar coefficients.
Explicitly let \(P,H\) be torsion-free and put
\[
 G=H^P\rtimes P,\qquad (p f p^{-1})(u)=f(p^{-1}u).
\]
Write \(H_e\) for the copy at the identity.
Use labels \(t_i=s_i a_i\), \(s_i\in P\), \(a_i\in H^P\), and a finite patch \(F\subset P\) with \(|F|\ge2\).
Every input \(x\) has all edges \(x\to s_i x\) labeled by \(a_i(x)\) in \(H\).
Assume identity transport on all closed walks of the bipartite graph on every nonidentity right translate \(F u\).
Use \(Y\ne0\) supported on the \(t_i\), after collection, with rational coefficients.
Use representatives \(w_x\) projecting to \(x\), and
\[
                 X=\sum_{x\in F} w_x V_x,\qquad
                      V_x\in\mathbb Q H_e,\quad \Lambda\le H_e
\]
in (1).

In the absence of the indicated zero divisors, the second alternative is forced in both tests.
In particular \(\varepsilon(V_x)=0\) for every \(x\).
Suppose for one \(x\) that
\[
                   V_x=a-1,\qquad a\in H_e\setminus\Lambda .
\]
Then the inputs \(w_x\Lambda,w_x a\Lambda\) lie in the same component of **every** scalar splitting above, and their path products there are equal in \(P_C\).
Also
\[
                 w_x a\in N_{w_x} w_x\Lambda .                        \tag{4}
\]
If \(a\) centralizes \(\Lambda\) and \(d=[\Lambda:\Lambda\cap w_x^{-1}B w_x]<\infty\), then
\[
                 w_x a^j w_x^{-1}\in N_{w_x}
                         \quad\text{for some }1\le j\le d .          \tag{5}
\]
In particular a homomorphism on \(H\) into a torsion-free group killing \(\Lambda\) and retaining \(a\) suffices to obtain a scalar zero divisor from (1).
Here we identify \(H\) with \(H_e\) for the prescribed labels.
For the actual scalar divisibility of C2006, take \(h=(2-\zeta_1-\zeta_2)^m\), \(m\ge1\), one column at a time.
The distinguished coordinate has the stated difference with \(a\) centralizing \(\Lambda=\langle\zeta_1,\zeta_2\rangle\), and the finite index in (5) follows from that claim in its setting with injective \(Y\).

In every case where the two nonzero factors have been obtained, both bounds of A0006 v2 fail on torsion-free groups, possibly on a different group.
This is a conditional consequence.
We have not exhibited such a zero product.

## Argument

### Double cosets and closed paths

Define a linear map \(\pi_x:\mathbb QG\to\mathbb Q[B/N_x]\) by sending \(b x\lambda\) to \(bN_x\) for \(b\in B,\lambda\in\Lambda\), and sending all other group elements to zero.
It is well defined since two such choices of \(b\) differ on the right by an element of \(K_x\).
It respects the left \(B\)-action through the quotient and is unchanged by the right \(\Lambda\)-action.
Hence
\[
                (s_0^{-1}Y)_{B/N_x}\,\pi_x(X)=\pi_x(s_0^{-1}E h)=0.
\]
The coefficient of \(\pi_x(X)\) at \(bN_x\) is exactly the sum in (2), proving the alternative.

Summing the coefficients of (1) on each left coset of \(\Lambda\) gives the zero sums needed before splitting.
For a component choose a spanning tree and use the products from its root.
For each nontree edge \(u\to v\) impose \(d_v^{-1} t_s d_u=1\), first using the chosen tree words.
These finitely many conditions suffice since \(d_v=t_s d_u\) holds on every edge and telescopes along paths.
Thus in the specified quotient
\[
       \Big(\sum_s c_s t_s\Big)
            \Big(\sum_{u\in C\ {\rm input}}p_u d_u\Big)
            =\sum_{v\in C\ {\rm output}}
                  \Big(\sum_{(s,u)\text{ ending at }v}c_s p_u\Big)d_v=0 .
\]
All outgoing edges of an input remain in that component.
This proves (3).
The quotient construction of [C45](Yin_C_A0045_v1.md#the-universal-torsion-free-quotient-for-one-pairing-alternative) enumerates equalities by successive normal closure and extraction of roots.
A finite rational sum is zero exactly when its terms can be partitioned into equal-label classes of zero total coefficient, allowing separate classes to have the same label.
Dovetail those equality searches for the finitely many partitions, alternatives, splittings and components.
No decidability of inequality in the quotient is used.

### Separation of the labels and sites

If \(s_i=s_j\), for each \(y\in P\) choose \(x\in F\) different from \(y\).
The translate by \(x^{-1}y\ne1\) contains \(y\).
The closed walk traversing the two parallel edges there forces \(a_i(y)=a_j(y)\).
Thus \(t_i=t_j\), and different collected labels of \(Y\) project to distinct elements in \(P\).
The projection kills \(K_v\) for every \(v\in G\) since it kills \(\Lambda\).
As \(P\) is torsion-free it factors on \(B\) through \(B/N_v\).
This separates the normalized support of \(s_0^{-1}Y\).
For (3) every closed path after splitting fixes the projected vertex in \(P\) by left multiplication.
Its product is therefore trivial in \(P\), so the assignment of colors to their projections factors through \(P_C\) and also separates the labels.

Consequently the weighted input sum in (3) vanishes in each component and after projection to \(P\).
The projection of a path product is the projected vertex times the inverse projected root.
Only inputs over the same \(x\) can cancel.
Summing over components gives \(\varepsilon(V_x)=0\).
At a retained difference the two nonzero weights over \(x\) are opposite ones, so they must occur in the same component and have the same transport in \(P_C\).
In (2) with \(w_x\) as double coset representative and \(b=1\), every term summed has projection \(x\).
Thus the negative coefficient at \(w_x\) must cancel with the one at \(w_x a\), proving (4).

Write \(w_x a=n w_x\lambda\), \(n\in N_{w_x}\), \(\lambda\in\Lambda\).
Some \(1\le j\le d\) has \(\lambda^j\in\Lambda\cap w_x^{-1}B w_x\), by the action of \(\lambda\) on the \(d\) cosets.
Then \(w_x\lambda^j w_x^{-1}\in K_{w_x}\).
Since \(a\) commutes with \(\lambda\),
\[
                     w_x a^j w_x^{-1}=n^j w_x\lambda^j w_x^{-1}
                                              \in N_{w_x}.
\]
This proves (5).
A map of \(H\) as stated extends coordinatewise to a map of \(G\) into the corresponding product with \(P\), a torsion-free group by the projection and its torsion-free kernel.
This map kills \(N_{w_x}\) on \(B\) and kills \(\Lambda\), so (4) is impossible if it retains \(a\).
Equivalently the first projected zero product then has both factors nonzero.

The [input construction](Yin_C_A2006_v1.md#the-finite-input-columns) gives the indicated row, and [C2006 (4)](Yin_C_A2006_v1.md#statement) applies at \(w_x\).
Its coset survives because its coefficient sum there is \(-1\), whereas every \(zh\) with \(z\in\mathbb QG\) has zero sum there.
For the determinant consequence take a zero product of nonzero rational scalar polynomials on the indicated torsion-free quotient.
The left factor has a nonzero kernel since the right factor has nonzero range, and positive rank since it is nonzero.
The faithful regular trace thus gives a nullity strictly between zero and one.
The failure of complex strong Atiyah on a torsion-free group gives the divergent injective integral matrix by [C1114](Yin_C_A1114_v1.md#statement), proving the asserted implication.

## Current assessment

[Selected decision](#decision-reviewed-orbit-cancellation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:39 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Double coset and finite graph cancellation tests, consequences on independently translated patches and promotion of a single failure to individual divergence. |
| argument | [Argument](#argument) | Equivariant linear map, universal torsion-free quotient, exact separation of support labels and the two terms in a retained difference. |
| dependency | [C45](Yin_C_A0045_v1.md#decision-pairing-colors) | Iterated normal closure and enumeration of the universal torsion-free quotient on finite relators. |
| dependency | [C2575](Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) | Conventions for the independent coordinate construction. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Scalar divisibility and the retained row and finite index for the application. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence from failure of complex strong Atiyah. |
| support | [C2583](Yin_C_A2583_v1.md#decision-reviewed-successive-translates) | Comparison with output counts for successive divisions. |

### Decision reviewed-orbit-cancellation

| Field | Value |
| --- | --- |
| date | 2026-12-31T05:44 |
| status | proved |
| reason | The linear map only needs the subgroup of support differences, while the finite graph test needs just the chosen component. Under the translated patch hypothesis projection separates the colors and the two terms have to coincide after both quotient tests. The notation zh states the side of multiplication explicitly as checked in R2663. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Double coset and finite graph cancellation tests, consequences on independently translated patches and promotion of a single failure to individual divergence. |
| argument | [Argument](#argument) | Equivariant linear map, universal torsion-free quotient, exact separation of support labels and the two terms in a retained difference. |
| dependency | [C45](Yin_C_A0045_v1.md#decision-pairing-colors) | Iterated normal closure and enumeration of the universal torsion-free quotient on finite relators. |
| dependency | [C2575](Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) | Conventions for the independent coordinate construction. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Scalar divisibility and the retained row and finite index for the application. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual divergence from failure of complex strong Atiyah. |
| support | [C2583](Yin_C_A2583_v1.md#decision-reviewed-successive-translates) | Comparison with output counts for successive divisions. |
| review | [R2663](../audits/reviews/Yin_R_A2663_v1.md#finding) | Independent review of the two tests, the additional hypotheses at distinct sites, the use of the finite index and the conditional individual counterexample. |

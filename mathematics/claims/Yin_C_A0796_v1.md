---
author: Yin
---

# An exponential test on odd cycles for one probability measure on two letters

In [C784](Yin_C_A0784_v1.md#statement) a single probability measure detects failure of three torsion-free assertions on powers with a finite group of permutations.
The order of that finite group is a polynomial of high degree in the length of a cycle.
Here one dihedral group acts simultaneously on all the copies.
This makes the order linear and allows tests with the **same entries at the same integer positions** for all odd lengths.
The same measure handles prescribed finite central subgroups and retains the separate test for [A0005](../tasks/Yin_T_A0005_v1.md#contract).

## Statement

There is an explicit symmetric finitely supported rational probability measure \(\sigma\) on the free group \(F(x,y)\), supported in its commutator subgroup, positive as an operator in every unitary representation, with the following properties.
Write \(v_W(a,b)\) for the dimension of the kernel of \(\sigma(a,b)\) under left convolution on a discrete group \(W\), using the trace at the identity.
Use the sum of traces on matrix diagonals.
Let \(\ell(W)\) be the least common multiple of finite subgroup orders.

### Tests with a fixed periodic pattern

Let \(C\) be finite abelian of order \(l\), and use groups \(H\) with a central copy of \(C\) and torsion-free quotient.
Write \(H^{[s]}\) for the central product of \(s\) copies identifying their copies of \(C\) by multiplication, as in [C793](Yin_C_A0793_v1.md#statement).
For \(C=1\) this is \(H^s\).

There is an absolute power of two \(d\).
Use any finite symmetric group \(S\), and for odd \(m\ge3\) put
\[
   W_m=(H^{[md]}\times S^d)\rtimes(D_{2m}\times\mathfrak S_d),
       \qquad L_m=\ell(W_m)=2lm\,d!\,|S|^d.                        \tag{1}
\]
The sites of \(H\) are indexed by \((a,j)\in\mathbb Z/m\times\mathbb Z/d\) and the copies of \(S\) by \(j\).
The dihedral group of order \(2m\) acts by rotations and reflections of the first index alone.
The full symmetric group \(\mathfrak S_d\) permutes the second indices and the copies of \(S\) together.

Use the [pair below](#the-fixed-pair-of-patterns) with four elements of \(H\) and a fixed finite list of elements of \(S\).
All choices, including \(H,S\) and these two lists, are fixed as \(m\) varies.
For \(v_m=v_{W_m}(X_m,Y_m)\), set
\[
       b_m=\begin{cases}
             0 & v_m=0,\\
             m^{-1}\log(1/v_m)&v_m>0 .
            \end{cases}
\]
For each row of the table the assertion in the first column is equivalent to
\[
            \liminf_{\substack{m\to\infty\\m\ {\rm odd}}} b_m=0
            \quad\text{for every such fixed choice}.              \tag{2}
\]

| Assertion | \(C\) | Allowed \(H\) |
| --- | --- | --- |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | trivial | Finitely generated torsion-free groups |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract) | trivial | Finitely generated torsion-free amenable groups |
| [A0004](../tasks/Yin_T_A0004_v1.md#contract) | trivial | Finitely presented torsion-free groups |
| Complex rank lattice for the fixed central subgroup \(C\) with torsion-free quotient | prescribed \(C\) | Finitely generated groups as above |
| The preceding assertion restricted to finitely presented groups | prescribed \(C\) | Finitely presented groups as above |

More precisely, a positive answer gives \(v_m=0\) or \(v_m\ge 1/L_m\) for **all pairs** in (1).
A negative answer gives a fixed choice in (2) with constants \(c>0,\ 0<\beta<1\) such that
\[
                        v_m=c\beta^m/m
                  \quad\text{for every odd }m\ge3 .                \tag{3}
\]
Thus one can also replace the limit inferior by the limit.
In the last two rows with \(C\) cyclic one may allow arbitrary normal subgroups of order \(l\) in the assertion being tested, keeping the central cyclic subgroup in the test groups, by [C794](Yin_C_A0794_v1.md#statement).

### The general bounded torsion test

For the same \(\sigma\), A0005 is equivalent to the following assertion.
For every \(\varepsilon>0\) and all sufficiently large finite \(L\), on every \(W=\langle x,y\rangle\) of \(\ell(W)=L\) one has
\[
                 v_W(x,y)>0\ \Longrightarrow\
                               v_W(x,y)\ge L^{-1-\varepsilon}.      \tag{4}
\]
This part uses generating pairs.
In (1)–(3) we do not require generation of \(W_m\).

## The words and the finite matrix calculation

Use the fixed probability measure \(\mu_0\) on \(r=26\) letters in [C784 (9)](Yin_C_A0784_v1.md#one-fixed-positive-element) with the variable order of [its system (7)](Yin_C_A0784_v1.md#a-system-reading-a-finite-list-of-operations), followed by the two matrix unit letters and the last sign.
Here is the exact consequence of C784 (6)–(10) we will use.

Let \(A\) be a square integral word matrix of size \(k\) in three variables.
There is a finite group
\[
            F_0=K_k\times B_n\times K_2\times C_2,\qquad
            K_k=C_2^k\rtimes C_k,\quad B_n=C_2^n\rtimes\mathfrak S_n
\]
and a list \(f_4,\ldots,f_r\) generating it, depending only on the word matrix, with the following property.
For any three elements \(g_1,g_2,g_3\) of a group \(V\), in \(V\times F_0\) one has
\[
   \nu\big(\mu_0(g_1,g_2,g_3,f_4,\ldots,f_r)\big)
          =\frac{n}{8|B_n|2^k}\,\nu_V\big(A(g_1,g_2,g_3)\big).        \tag{5}
\]
Indeed the two generators of \(K_k\) occupy slots four and five in the scalar realization of \(A\).
The resulting scalar word has a list of \(n\) operations, with idle operations allowed.
The signed permutations in the system include the full cycle, a transposition of neighboring positions and a change of one sign, generating \(B_n\).
The last three variables generate \(K_2\times C_2\).
Neither the list nor \(n\) depends on the evaluated elements of \(V\).
Regular nullities are unchanged under subgroup inclusion by right coset decomposition.

Set \(N=4r\) and
\[
 p_j=(2N^2+1)j+j^2\quad(1\le j\le N),\qquad
 d=\min\{2^a:a\in\mathbb N,\ 2^a>4p_N\},\qquad M=3d/2 .
\]
Put \(P=\{p_1,\ldots,p_N\}\) in \(\mathbb Z/d\).
The nonzero ordered differences in \(P\) are distinct.
Indeed for a positive difference the quotient and remainder on division by \(2N^2+1\) recover the difference of indices and the difference of their squares, hence both indices.
All absolute differences are less than \(d/4\), so reduction modulo \(d\) introduces no collision.
The spacing exceeds \(r\).

In the free group set \(y_j=x^{-j}yx^j\), \([a,b]=aba^{-1}b^{-1}\).
Use
\[
 \begin{aligned}
       u_i&=y_0 y_i^2 y_0^{-1},\\
       R_i&=[y_{p_{2i-1}}^2,y_{p_{2i}}^2] &&(1\le i\le r,\ i\ne3),\\
       R_3&=y_1 y_{d+1}^{-1},\\
       w_i&=[y_M^2,u_i]\,R_i,\qquad
       \sigma=\mu_0(w_1,\ldots,w_r).
 \end{aligned}                                                     \tag{6}
\]
All the \(w_i\) have zero abelianization, including \(w_3\).
Substitution preserves symmetry, total mass, rational nonnegative coefficients and the positive operator property of C784 (9).

## The fixed pair of patterns

Let \(t\) be the forward step on \(\mathbb Z/m\), \(s:a\mapsto-a\) the reflection and \(z\) the forward step on \(\mathbb Z/d\).
Let \(f\in\mathfrak S_d\) interchange \(p_j\) with \(p_{j+2r}\) for \(1\le j\le2r\) and fix all remaining positions.
Use entries \(a_1,\ldots,a_4\in H\) and \(a_5,\ldots,a_{2r}\in S\), setting \(a_5=a_6=1\).
Let \(B\) have \(a_j\) at the following positions and identity elsewhere.

* For \(1\le j\le4\) put it at site \((p_j\bmod m,p_j\bmod d)\) of the central product.
* For \(5\le j\le2r\) put it in the copy of \(S\) numbered \(p_j\bmod d\).

These placements specify a product of commuting site elements, even when an entry belongs to the common central subgroup.
Put
\[
                       X_m=t z,\qquad Y_m=B s f .                  \tag{7}
\]
No choice in the lists or positions depends on \(m\).
For the support verifications one can first use a direct product of the \(H\) sites and then pass to the indicated central product, since the kernel of multiplication on \(C^{md}\) is invariant under all site permutations.

### Reading the entries

As \(s f\) is an involution, \(Y_m^2=B(sf)B(sf)^{-1}\) is supported in the layers \(P\), with the original entries at the first \(2r\) positions and reflected copies at the others.
Write \(y_j\) also for the evaluation of the indexed word in (6).
Then \(y_j^2\) has layers contained in \(P-j\).
For \(i\ne3\), the two sets of layers in \(R_i\) can meet only at zero by the difference calculation.
There the entries are the two chosen \(a_{2i-1},a_{2i}\), at site \((0,0)\) when they belong to \(H\).
Hence \(R_i\) is exactly their commutator in that one site or in the copy of \(S\) at zero.

For \(1\le i\le r\) the layers \(P-i\) avoid \(P\) by the spacing.
Conjugation by \(Y_m\) therefore leaves this set of layers fixed, since \(f\) fixes it pointwise.
Thus \(u_i\) has layers in \(P-i\).
They are disjoint from \(P-M\), since \(M\equiv d/2\bmod d\) and every difference of positions has absolute value less than \(d/4\).
It follows that the first commutator in every \(w_i\) is trivial on (7).

### The order of the recovered shift

Let \(T=X_m^d=t^d\) and \(B'=X_m^{-1}BX_m\).
By (6)–(7), the third label is
\[
                  w_3=y_1 T^{-1} y_1^{-1} T
                      =B' T (B')^{-1} T .                          \tag{8}
\]
Indeed the permutation part of \(y_1\) inverts \(T\).
This element acts on layer zero by the step \(2d\), since \(B'\) has no entries there.
It commutes with the copy of \(S\) at zero.

The order of (8) is exactly \(m\).
Its image \(T^2\) has order \(m\) since \(m\) is odd and \(d\) is a power of two.
To see that the \(m\)-th power is trivial, write (8) as
\[
                 \big(B'\,T(B')^{-1}T^{-1}\big)T^2 .
\]
The \(S\) entries cancel in the parenthesis.
In each occupied \(H\) layer there was only one entry in \(B'\), so the parenthesis puts an element and its inverse at two positions of that layer.
Multiplying its \(m\) translates under \(T^2\) puts both at every position, and their product there is identity in either order.
This proves the assertion before taking the central quotient.

In particular for any subgroup \(G\le H\) containing \(C\), the copies of \(G\) in layer zero together with \(w_3\) generate a copy of \(G^{[m]}\rtimes C_m\), with sites numbered in steps of \(2d\).
Indeed the central product on that layer embeds, and the projection of \(w_3\) has its full order.
The copy of \(S\) at zero forms a direct product with this subgroup by the same projection and disjoint factors.
This is why arbitrary labels at the other layers in (8) introduce no extra kernel equations in (5).

## The witnesses on the cycles

### Two generators with the prescribed central subgroup

We need the following variant of [the first substitution of C784](Yin_C_A0784_v1.md#preserving-the-finite-subgroup-orders).
For a finitely generated \(J\) with \(C\) central and \(J/C\) torsion-free, there is a two-generator overgroup \(G\) with the same properties and with each member of a fixed generating list \(g_1,\ldots,g_e\) of \(J\) a commutator in \(G\).
Finite presentability is preserved when present.

Use a vertex group generated by \(J\) and free letters \(z_0,\ldots,z_e\) commuting with \(C\), namely \(J*_{C}(C\times F_{e+1})\).
The quotient by \(C\) is the free product of \(J/C\) and this free group.
In that quotient put \(v_i=z_0 z_i z_0^{-1}\) for \(1\le i\le e\).
The subgroup generated by \(J/C,z_1,\ldots,z_e\) together with the \(v_i\) is the free product of the former subgroup and the free group on the \(v_i\), by reduced words.
Consequently each of the lists \((v_i)\), \((g_i v_i)\) is free modulo \(C\), and its subgroup there has trivial intersection with the former subgroup, by projection onto the \(v_i\).

Adjoin \(z_{e+1}\) by the HNN relations
\[
              z_{e+1} v_i z_{e+1}^{-1}=g_i v_i
\]
and require it to centralize \(C\).
The two edge groups before taking the quotient are direct products of \(C\) with the free groups on the two lists, by freeness modulo \(C\).
Thus this is an HNN extension with embedded vertex, and its quotient by \(C\) is the corresponding HNN extension on the quotient.
The group generated by \(z_1,\ldots,z_{e+1}\) is free modulo \(C\), since a nonempty reduced word in \(z_1,\ldots,z_e\) cannot give a pinch between opposite stable letters.
The list \(z_0,\ldots,z_e\) also remains free modulo \(C\).
Adjoin \(x\) with \(x^{-1}z_i x=z_{i+1}\) for \(0\le i\le e\) and \(x\) centralizing \(C\).
The edge groups and quotient are justified in the same way.
The quotient by \(C\) is torsion-free throughout by the [normal form and tree action](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel).
The generators \(x,z_0\) recover all \(z_i\), hence the \(g_i=[z_{e+1},v_i]\) and all of \(J\).
Only finitely many generators and relations have been added.

### A fixed matrix using the shift

Suppose a row in the table fails.
In the two rows with prescribed \(C\), as well as for A0001 and A0004 with \(C=1\), take the group \(K\), the integral equations \(A,Y\), the orbit \(O\) and the number \(\beta\) of [C793 (2)](Yin_C_A0793_v1.md#statement).
Apply the preceding construction first to \(K\) to obtain a two-generator group \(G\) and then to \(G\) with those two generators, to obtain \(H\).
Write \(g_1,g_2\) for the generators of \(G\), each now a single commutator in \(H\).
The embeddings \(K\le G\le H\) identify \(C\) and preserve the normalized summand dimensions by coset decomposition.
Indeed even the products \(K^{[m]}\le G^{[m]}\le H^{[m]}\) embed since the kernel used in the central product is the same in all three direct products.

For the amenable row use instead [the input and tail constructions of C784](Yin_C_A0784_v1.md#preparing-the-torsion-free-inputs).
They give a two-generator \(G\) containing the input group and a finitely generated torsion-free amenable \(H\) in which each generator of \(G\) is a single commutator, by the [last tail extension](Yin_C_A0784_v1.md#the-amenable-row).
Here \(C=1\), \(|O|=1\) and an integral matrix \(A\) has nullity \(\beta\in(0,1)\) with a first coordinate row \(Y\) injective on its kernel.
This use of the amenable input avoids free products in that row.

In each case write \(A,Y\) as words with integral coefficients in \(g_1,g_2\).
Use the fixed square word matrix
\[
                    D=\binom{A}{(1-g_3)Y}^{\!*}
                         \binom{A}{(1-g_3)Y}.
\]
Put \(a_1,\ldots,a_4\) equal to commutator factors for \(g_1,g_2\), in order.
By (6)–(8) the labels \(w_1,w_2,w_3\) are the two generators at site zero and the generator of the cyclic action on \(G^{[m]}\).
Thus in their subgroup
\[
                        \nu(D)=\frac{|O|\beta^m}{lm}                \tag{9}
\]
by [C793 (4)](Yin_C_A0793_v1.md#products-and-the-cyclic-extension), also for the untwisted system in the amenable row by the same common output proof.
The Gram operation preserves the kernel.

Use the finite group \(F_0\) of (5) for this \(D\).
Take \(S=\operatorname{Sym}(2|F_0|)\) and embed \(F_0\) by two copies of its regular permutation action.
Each image is a commutator in \(S\), as in [C784](Yin_C_A0784_v1.md#a-finite-extension-of-polynomial-index).
For a permutation \(g\), the commutator of \((g,1)\) with exchange of the copies is \((g,g^{-1})\), and conjugating in the second copy by reversal of the cycles gives \((g,g)\).
Choose \(a_{2i-1},a_{2i}\) to give \(f_i\) for \(4\le i\le r\).
They now occur in the independent copy of \(S\) at zero.
Formulas (5) and (9) give (3) with
\[
                       c=\frac{n|O|}{8|B_n|2^k l},
\]
where \(k\) is the size of \(D\).

### The lower bound for a positive answer

The index of \(H^{[md]}\) in \(W_m\) is \(2m\,d!\,|S|^d\).
Every finite subgroup intersects \(H^{[md]}\) inside \(C\), and the finite group of the displayed index in (1) centralizes \(C\).
Together they attain the indicated \(L_m\).
The groups \(H^{[md]}\) are in the same respective class as \(H\), by the direct power and finite central quotient construction.
For A0002 we use the [amenable rank equivalence](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) as in C784.
Given the asserted rank lattice on \(H^{[md]}\), view any scalar convolution by a finitely supported group-ring element on \(W_m\) as a matrix over this subgroup using the cosets of the subgroup.
As in [C784](Yin_C_A0784_v1.md#statement), left translation acts by permutation matrices with subgroup entries, and the summed subgroup trace on the kernel projection multiplies the original trace by the index.
A positive nullity in this representation is at least \(1/l\), proving \(v_m\ge1/L_m\) whenever \(v_m>0\).
For fixed data, \(\log L_m/m\to0\).
In the failure case (3) gives \(b_m\to-\log\beta>0\).
This proves the equivalences in (2).

## Preserving the general bounded torsion test

Here we need (6) to recover an arbitrary generating list \(g_1,\ldots,g_r\) of a group \(V\), with repetitions and identities allowed.
We construct a group \(W\) generated by \(x,y\) with \(V\) embedded, \(w_i=g_i\), and every finite subgroup conjugate into \(V\).
The square on \(y_M\) calls for one more amalgam than in C784.

Start with
\[
        B_0=V*F(y_1,\ldots,y_{M-1}),\qquad B_0*\langle y_0\rangle .
\]
Here the indexed letters are independent.
All \(R_i\) of (6) lie in \(B_0\) since \(d+1<M\).
The subgroup generated by \(B_0\) and \(u_i=y_0 y_i^2 y_0^{-1}\) is their free product, with the \(u_i\) a free basis of the second factor.
Projection onto that factor takes both lists
\[
                       u_i,\qquad g_i R_i^{-1}u_i
\]
to its free basis, so each list is free and its subgroup intersects \(B_0\) trivially.
Adjoin a stable letter \(z_*\) conjugating the first list to the second.
The subgroup generated by \(B_0,z_*\) is \(B_0*\langle z_*\rangle\) since no nonidentity member of \(B_0\) can produce a pinch.
Amalgamate an infinite cyclic group on \(y_M\) by \(y_M^2=z_*\).
The subgroup generated by \(B_0,y_M\) is \(B_0*\langle y_M\rangle\).
Indeed by the amalgam normal form it contains the indicated smaller amalgam
\[
          (B_0*\langle z_*\rangle)*_{\langle z_*\rangle}\langle y_M\rangle
                      \simeq B_0*\langle y_M\rangle
\]
as an embedded subgroup, and those generators already lie in it.

We can now adjoin \(x\) conjugating \(y_j\) to \(y_{j+1}\) by \(x^{-1}y_j x=y_{j+1}\) for \(0\le j<M\), since both lists are free.
By construction \(w_i=g_i\) and \(x,y=y_0\) generate the whole group.
The [normal form and tree argument](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) preserves the vertex embeddings and conjugates every finite subgroup into a vertex group at each step.
The additional cyclic vertex is torsion-free.
This proves the required property.

If A0005 fails, take the groups \(V_m\) of [C784, failure with bounded torsion](Yin_C_A0784_v1.md#failure-with-bounded-torsion).
For fixed \(l_0\ge2\) and \(0<\alpha<1\) these have \(\ell(V_m)=m l_0^m\) and a fixed square integral word matrix on generating pairs of nullity \(\alpha^m/(m l_0^m)\).
Use (5) with an idle third variable and apply the construction just proved to the resulting generating list of \(V_m\times F_0\).
For the resulting pair,
\[
           L=m l_0^m |F_0|,\qquad
           L v_W(x,y)=\frac{n |F_0|}{8|B_n|2^k}\,\alpha^m .
\]
Here finite subgroups of a product with \(F_0\) have orders dividing \(\ell(V_m)|F_0|\), and products of finite subgroups with \(F_0\) give that least common multiple.
Take \(\varepsilon>0\) with \(\alpha l_0^\varepsilon<1\).
Then \(L^{1+\varepsilon}v_W(x,y)\to0\), contradicting (4).
Conversely A0005 implies the lower bound \(1/L\) for every positive value.
This concludes the separate equivalence.

## Current assessment

[Selected decision](#decision-reviewed-periodic)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:39 |
| status | open |
| reason | The simultaneous permutations, fixed positions, exact order of the third word, the two embeddings and both tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rows, (1)–(4), the fixed choices and the generating pair condition. |
| argument | [Words](#the-words-and-the-finite-matrix-calculation) | The input slots in (5), distinct differences and the definition of the measure. |
| argument | [Patterns](#the-fixed-pair-of-patterns) | Recovery of the labels, the order and action of the shift and the embedded direct product. |
| argument | [Witnesses](#the-witnesses-on-the-cycles) | The central overgroups, the amenable case, (9), the trace, index and both implications for (2). |
| argument | [Bounded torsion](#preserving-the-general-bounded-torsion-test) | Adjoining the square root, the HNN lists, generation, finite subgroups and the proof of (4). |
| dependency | [C784](Yin_C_A0784_v1.md#decision-reviewed-single-measure) | The matrix units, fixed operation list, probability measure in 26 variables, the amenable input, the finite permutation commutators and the initial sequence in the bounded torsion case. |
| dependency | [C793](Yin_C_A0793_v1.md#decision-reviewed-central-integral) | The two integral equations, control at every character, the cyclic extension and the two presentation classes. |
| dependency | [C794](Yin_C_A0794_v1.md#statement) | Transfer between the normal and central cyclic classes of the same order. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) | The rank equivalence for torsion-free amenable groups. |
| dependency | [C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Normal form, embeddings and finite subgroups under HNN extensions and amalgams. |
| dependency | [DW13](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Propositions 3.3 and 3.7 and Corollary 3.9 and the tree action on pp. 22–27 as used in C746. |

### Decision reviewed-periodic

| Field | Value |
| --- | --- |
| date | 2026-12-16T14:47 |
| status | proved |
| reason | The shared dihedral action keeps the finite index linear. The extra site entries cancel after one circuit, so all odd cycles use the same marked data and give the exact exponential sequence under failure. The additional cyclic amalgam recovers the full bounded torsion test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rows, (1)–(4), the fixed choices and the generating pair condition. |
| argument | [Words](#the-words-and-the-finite-matrix-calculation) | The input slots in (5), distinct differences and the definition of the measure. |
| argument | [Patterns](#the-fixed-pair-of-patterns) | Recovery of the labels, the order and action of the shift and the embedded direct product. |
| argument | [Witnesses](#the-witnesses-on-the-cycles) | The central overgroups, the amenable case, (9), the trace, index and both implications for (2). |
| argument | [Bounded torsion](#preserving-the-general-bounded-torsion-test) | Adjoining the square root, the HNN lists, generation, finite subgroups and the proof of (4). |
| dependency | [C784](Yin_C_A0784_v1.md#decision-reviewed-single-measure) | The matrix units, fixed operation list, probability measure in 26 variables, the amenable input, the finite permutation commutators and the initial sequence in the bounded torsion case. |
| dependency | [C793](Yin_C_A0793_v1.md#decision-reviewed-central-integral) | The two integral equations, control at every character, the cyclic extension and the two presentation classes. |
| dependency | [C794](Yin_C_A0794_v1.md#statement) | Transfer between the normal and central cyclic classes of the same order. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness) | The rank equivalence for torsion-free amenable groups. |
| dependency | [C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Normal form, embeddings and finite subgroups under HNN extensions and amalgams. |
| dependency | [DW13](../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Propositions 3.3 and 3.7 and Corollary 3.9 and the tree action on pp. 22–27 as used in C746. |
| review | [R748](../audits/reviews/Yin_R_A0748_v1.md#finding) | The entire proof including the five rows, the cyclic and normal classes, the limits and the separate generating pair assertion. |

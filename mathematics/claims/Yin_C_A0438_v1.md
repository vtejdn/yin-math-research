---
author: Yin
---

# Finite generation inside a module obtained by allowing vertex fractions in the other direction

The [exchange reduction](Yin_C_A0436_v1.md#statement) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) leads to a submodule of \(P\otimes_R (B/R)\).
Here \(P\) is induced from a first-tree stabilizer and \(B\) uses denominators from the second tree.
We prove finite generation by applying a strict expansion estimate separately on each layer of \(B/R\).

## Statement

Let \(K\) act componentwise without inversions on locally finite trees \(\mathcal X,\mathcal Y\) each with at least one edge, with trivial stabilizers of all vertex pairs.
Use \(R=\mathbb CK\), \(D=D_K\), and the two subrings \(A,B\) of [C436](Yin_C_A0436_v1.md#the-two-rings-as-modules).
Let \(H\) be a stabilizer of a vertex of \(\mathcal X\) and \(V\) a stabilizer of a vertex of \(\mathcal Y\).
Let \(P_0\) be any finitely presented right \(\mathbb CH\)-module embedded in a \(D_H\)-vector space.
Set \(P=P_0\otimes_{\mathbb CH}R\).

Take a right \(R\)-submodule
\[
                Z\subseteq P\otimes_R(B/R).
\]
Assume
\[
       Z\otimes_{\mathbb CV}D_V=0,\qquad
       \operatorname{Tor}^{\mathbb CV}_1(Z,D_V)=0,\qquad
       Z\otimes_R A\ \text{is finitely presented over }A.            \tag{1}
\]
Then \(Z\) is finitely generated over \(R\).
Neither cocompactness nor an exchange of factors is assumed.

## Argument

### A finite scalar presentation

Let \(\mathcal T\) be the barycentric subdivision of \(\mathcal Y\) with the new vertices black.
The action of \(H\) on \(\mathcal Y\) is free, including on edges by absence of inversions.
Thus \(H\) acts freely on \(\mathcal T\).
Write \(V_z=K_z\) for its vertex stabilizers **in \(K\)**.
Subdividing adds only stabilizers commensurable with \(V\), so (2) of C436 identifies the same \(B\) using any of these stabilizers.
Conditions on the tensor and first Tor in (1) are likewise independent of this choice.
For any such stabilizer or subgroup of finite index in one, use \(\mathcal E_J\) for the finitely presented category defined by those two conditions with \(J\) in place of \(V\).

Choose black representatives \(y\) and white representatives \(x\) for the \(H\)-action on \(\mathcal T\).
Below \(b,w\) denote arbitrary actual black and white vertices.
Write each \(H\)-orbit of edges uniquely using an edge \((y,h_a^{-1}x)\), indexed by \(a\), with \(h_a\in H\).
This is possible because \(H\) acts freely on the vertices.
Use [C435, (4)](Yin_C_A0435_v1.md#finding-strict-presentations) to choose a presentation of \(P_0\) supported on these incidences.
Thus take finite dimensional complex spaces \(D_y,G_x\) and a map \(C_a:D_y\rightarrow G_x\) for each such edge.
The present \(D_y\) is just a complex coefficient space, with the subscript a vertex.
Only finitely many of the chosen spaces are nonzero.
The matrix over \(\mathbb CH\) has entries \(\sum_{a:y\rightarrow x} C_a h_a\), since the actual neighbor is \(h_a^{-1}x\) for the left action and hence the right translate by \(h_a\).
For all families \(U_y\subseteq D_y\) we have
\[
  \sum_x \dim_{\mathbb C}\left(\sum_{a:y\rightarrow x} C_a U_y\right)
             \ \ge\ (1+\varepsilon)\sum_y\dim_{\mathbb C} U_y        \tag{2}
\]
for a fixed \(\varepsilon>0\).
Here the inner sum at \(x\) includes every source \(y\) of an edge ending at \(x\).
We will transfer this estimate to the same matrix acting by left multiplication on each layer defined below.

### The filtration of the fraction module

For a right module over \(\mathbb CV_z\), take the sum of its submodules isomorphic to simple objects in \(\mathcal E_{V_z}\), and call this sum its socle relative to that category.
Take successive socles of the quotients, starting with the zero submodule in degree zero.
Write \(M_i(V_z)\) for the \(i\)-th successive quotient, \(i\ge1\), for \(D_{V_z}/\mathbb CV_z\).
Write \(M_i\) for the analogous layer of \(B/R\) restricted to \(V_z\).
One can use any vertex \(z\) or a subgroup of finite index in its stabilizer, with the same filtration on \(B/R\).

Write \(N_i\subseteq B/R\) for the submodule through layer \(i\), with \(N_0=0\) and \(M_i=N_i/N_{i-1}\).
Here are the details of this assertion.
On modules satisfying the first two conditions of (1), the socle operation commutes with finite-index restriction.
For a normal subgroup of finite index, one inclusion follows from semisimplicity on restriction.
For the reverse, take a simple subobject after restriction and form the sum of its finitely many translates.
This is a finite semisimple object on restriction since all finite sums and their images in the given module are taken inside an ambient module satisfying the two vanishing conditions in (1).
For the modules used here, the ambient module and the successive quotients satisfy those two conditions on restriction.
Indeed \(D_{V_z}/\mathbb CV_z\) satisfies both by the localization tensor and Tor identities, and the initial module \(B/R\) is a direct sum of such modules after restriction, as displayed below.
For the successive quotients use closure under cokernels following each socle step.
For an ambient module satisfying these two conditions, intersections and sums of subobjects satisfying them again have both properties by the kernel and image argument of [C436](Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module).
Arbitrary sums follow by filtered unions since tensor and first Tor commute with filtered unions, as can be seen on a fixed free resolution of the left module in the second tensor position.
Thus the finite sum of translates has finite presentation on restriction and hence before restriction, and is semisimple before restriction by averaging.
Use the normal core for a nonnormal subgroup and repeat on the successive quotients.
The socle also commutes with arbitrary direct sums in this class, by projecting a simple subobject onto each summand.
In particular each successive quotient is a direct sum of simple objects, using maximal independent families as in the proof of C436.

For every subgroup \(J\) of finite index in a vertex stabilizer, the right \(\mathbb CJ\)-module decomposition
\[
               B/R=\bigoplus_{kJ\in K/J} k(D_J/\mathbb CJ)
\]
follows from (2) of C436 and finite-index expansion.
Consequently the filtration is independent of \(z\) by commensurability.
It is stable under left and right group translation, since the former commutes with restriction on the right and the latter conjugates to a commensurable subgroup.
There is a decomposition of each layer
\[
                    M_i=\bigoplus_{kJ\in K/J} k M_i(J).              \tag{3}
\]
Each term in (3) is the image of the indicated translated module in the successive quotient.
Replacing a representative changes the coordinates by a left translation in \(J\), which preserves its socles.

This filtration exhausts \(B/R\).
Indeed for a vertex stabilizer \(J\) any finite list of elements of \(D_J/\mathbb CJ\) lies in a finitely presented subobject of \(\mathcal E_J\), by the construction of \(L_0\) following (5) in [C436](Yin_C_A0436_v1.md#the-module-preserved-by-the-exchange), on the right with one coordinate.
Such an object has finite length.
In a composition series its first simple subobject lies in the first socle, and in each successive quotient the image of the next factor is zero or simple.
Thus it is contained in a finite step.
Now use the direct sum decomposition of \(B/R\).

The modules \(N_i\), their successive quotients and all tails \((B/R)/N_i\) restrict to free left \(\mathbb CH\)-modules.
Indeed the left action of \(H\) on \(K/J\) in (3) and the corresponding decompositions of the steps and tails has trivial stabilizers.
Choose a complex basis at one summand in each orbit and transport by \(H\).
Consequently tensoring these sequences on the left by \(P\) over \(R\) preserves exactness, since it amounts to tensoring by \(P_0\) over \(\mathbb CH\).
In particular, with \(L=P\otimes_R(B/R)\) and \(L_i=P\otimes_R N_i\),
\[
          L=\bigcup_i L_i,\qquad L_i/L_{i-1}=P\otimes_R M_i.         \tag{4}
\]
Each of \(L,L_i,L/L_i\) satisfies the two vanishing conditions over \(V\).
Indeed tensor the finite presentation of \(P\) with the respective bimodule on the right.
Both terms have the two vanishings, which pass to the cokernel by C436.

### Decomposition indexed by vertices

We describe the neighboring map presenting \(P\otimes_R M_i\).
For one black representative \(y\), a vertex \(b\) in its \(K\)-orbit corresponds to a coset \(V_y k=k V_b\) with \(kb=y\).
There is a decomposition into these pieces even though \(V_b\) varies with \(b\).
Before taking quotients use the left expansion \(B=\bigoplus_{V_y k}D_{V_y}k\).
Its indicated term equals \(kD_{V_b}\) and its projection is the projection onto that same term in the right expansion for \(V_b\).
To see agreement of the projections, group both expansions over \(V_y\backslash K/V_b\).
On each double coset \(V_y l V_b\) the two subspaces agree,
\[
              D_{V_y}l\,\mathbb CV_b=\mathbb CV_y l\,D_{V_b}.
\]
For each inclusion expand the division coefficients over the subgroup \(V_y\cap l V_b l^{-1}\) or its conjugate, of finite index on both sides.
In particular the double coset of \(k\) consists of one coset on either side, proving the agreement.
On passing to \(B/R\) this projection therefore preserves the filtration by the right-hand decomposition for \(V_b\).
The piece of \(M_i\) over \(b\) is exactly \(k M_i(V_b)\), and restricting further to \(J\le V_b\) of finite index splits it into the corresponding \(k v M_i(J)\) by (3), with \(v\) running over \(V_b/J\).
The same description applies at the white vertices.

Use the source \(\bigoplus_y D_y\otimes_{\mathbb C} M_i\) and the target \(\bigoplus_x G_x\otimes_{\mathbb C} M_i\).
For the copy indexed by \(y\), group the summands according to the actual vertex \(b=k^{-1}y\).
The corresponding piece for each \(b\) with \(Kb=Ky\) is \(k M_i(V_b)\) for any \(k\) with \(kb=y\).
The same prescription gives the white pieces.
These are equivariant assignments of semisimple coefficients, possibly infinite.
Left multiplication by \(h_a\) gives a map supported on adjacent vertices because its output at the representative \(x\) has actual vertex \(k^{-1}h_a^{-1}x\).
These pieces transform correctly under right multiplication by \(l\in K\), since \(kM_i(V_b)l=klM_i(V_{l^{-1}b})\) by transport of the filtration.
On an actual edge \((b,w)\) take \(J=V_b\cap V_w\).
After using (3) the edge map permutes the labels
\[
      (y,kJ),\quad kb=y
       \qquad\longmapsto\qquad
      (x,h_a kJ),\quad h_a k w=x                                    \tag{5}
\]
and on each such label applies \(C_a\) tensored with the identity of \(M_i(J)\).
In fact for a given source label \(kw\) is a neighbor of \(y\), and there is a unique \(h_a\in H\) sending \(kw\) to a white representative \(x\).
Conversely for a target representative \(l\) with \(lw=x\), there is a unique \(h\in H\) sending \(lb\) to a black representative \(y\).
Use \(k=hl\) and \(h_a=h^{-1}\).
All these choices are independent of a change of \(k,l\) within the cosets in (5).
One may choose representatives separately on the two sides to have the literal identity on \(M_i(J)\).
Changing them only introduces invertible left translations on these factors.

### Transfer of the expansion estimate

Let \(S_b\) be any finite equivariant black coefficient subassignment and \(S_w\) its white image assignment, generated by the neighboring projections.
For a vertex \(b\) and any finite-index \(J\le V_b\), choose subspaces \(T_{y,kJ}\subseteq D_y\) and set
\[
 \begin{split}
 d_J(T)&=\sum_{y,kJ:\,kb=y}\dim_{\mathbb C}T_{y,kJ},\\
 f_J(T)&=\nu_J\left(
   S_b|_J\ \cap\
    \bigoplus_{y,kJ:\,kb=y} T_{y,kJ}\otimes_{\mathbb C} k M_i(J)
                                                        \right).
 \end{split}                                                        \tag{6}
\]
Here \(\nu_J\) is the edge weight on \(\mathcal X\) using \(J\)-orbits in place of \(V_b\)-orbits.
There are only finitely many labels with nonzero complex coefficient space.
One can keep the zero spaces in the indexing to retain the full bijection.
The intersection is a finite semisimple subobject of \(S_b|_J\), since the other subobject splits on restriction and projection to its complement computes the intersection as a kernel.
Use the same functions on the white side.
Since the weight adds on exact sequences of finite semisimple modules, \(f_J\) is supermodular by the same intersection argument as for [C437, (6)](Yin_C_A0437_v1.md#maximizing-an-intersection-function).
The values are bounded integers.
Thus there is a greatest maximizer of \(f_J(T)-s d_J(T)\) at each \(s\ge0\), and (6) of C437 applies with \(f_J(\mathrm{whole})=\nu_J(S_b|_J)\).

The greatest maximizer is obtained from the one for \(V_b\) simply by repeating its space for each \(kJ\) with fixed \(y\).
For a normal subgroup \(J\) this follows because right translation by \(V_b\) permutes those labels transitively, preserves \(S_b\) and transports the \(J\)-diagrams by isometries of the first tree.
It thus preserves \(f_J\) and \(d_J\), so fixes the greatest maximizing family.
On repeated families, both functions are multiplied by \([V_b:J]\) compared to \(V_b\), by the orbit count for a free action and finite-index compatibility of the diagrams.
For a nonnormal subgroup use its normal core in \(V_b\), normal also in \(J\).
The same argument compares the core with \(J\) on each of the \(J\)-coset labels, and the two comparisons give the assertion.
The transported families for the full stabilizers are \(K\)-equivariant by uniqueness.

On an edge use the common \(J\) in (5).
For its coefficient map the preimages and images of the families in (6) are again of the same form, because (5) is a bijection and the maps act by \(C_a\) on the finite dimensional factors.
The loss in \(d_J\) on taking the preimage intersection equals the gain on the white side.
For \(f_J\) use the induced injection of quotients of the intersections in (6), as for (6) of C437, and the additivity of the edge weight.
This proves that the maximizing subspaces on that edge are preserved.
The maximizers at full stabilizers have one component \(U_y(s)\) for each \(y\) in the corresponding \(K\)-orbit, and likewise \(U'_x(s)\) for \(x\).
By (5) and the repetition just proved, \(C_a U_y(s)\subseteq U'_x(s)\) for every edge of the \(H\)-quotient.
This also follows by taking \(b=y,\ w=h_a^{-1}x,\ k=1\) in (5).
Therefore (2) yields
\[
                 \sum_x\dim U'_x(s)
                         \ge (1+\varepsilon)\sum_y\dim U_y(s).
\]
Each \(H\)-representative occurs once when summing the full-stabilizer functions \(d_{V_z}\) over \(K\)-representatives.
Integrating by (6) of C437 thus proves the strict bound (4) of C437 for this presentation, for every layer \(M_i\).
Explicitly, the sum over white orbits of \(\nu_{V_w}(S_w)\) is at least \(1+\varepsilon\) times the corresponding sum over black orbits.
The same \(\varepsilon\) works for every \(i\).

### Passing from the layers to the given submodule

By [C437, (4)–(5)](Yin_C_A0437_v1.md#statement), each \(L_i/L_{i-1}\) embeds in its extension to \(A\) and has zero first Tor with \(A\).
Both properties pass to an extension of two modules having them.
Indeed first Tor vanishes by the exact sequence, and the sequence stays exact after tensoring because the quotient has zero first Tor.
Comparing the two short exact sequences proves injectivity of the middle vertical map.
Both properties also pass to filtered unions by exactness of filtered direct limits and computation of tensor and Tor on a fixed free resolution of the left \(R\)-module \(A\).
By (4) it follows that every tail \(L/L_i\) embeds in its extension to \(A\) and has zero first Tor with \(A\).

Set \(Z_i=Z\cap L_i\).
It satisfies the two vanishings of (1) as the kernel of \(Z\to L/L_i\).
So does \(Z_i/Z_{i-1}\), which embeds in \(L_i/L_{i-1}\).
Since \(Z/Z_i\subseteq L/L_i\), its first Tor with \(A\) vanishes by the Tor bound of (2) of C436, which gives vanishing in all degrees above one for any right module.
Thus \(Z_i\otimes_R A\subseteq Z\otimes_R A\).
This submodule has zero tensor over \(A\) with \(D\), since \(Z_i\otimes_R B=0\).
By the finiteness observation for hereditary rings in C436 and (1), \(Z_i\otimes_R A\) is finitely presented.
Hence \((Z_i/Z_{i-1})\otimes_R A\) is finitely presented by right exactness.
Apply the finite generation assertion of C437 on layer \(i\) to get that \(Z_i/Z_{i-1}\) is finitely generated over \(R\).

Finally \(Z\) is the union of the \(Z_i\), and some \(Z_i\otimes_R A\) already generates the whole \(Z\otimes_R A\) by (1).
Then \((Z/Z_i)\otimes_R A=0\).
The inclusion \(Z/Z_i\to L/L_i\) must vanish since the target embeds in its extension to \(A\).
Thus \(Z=Z_i\), and the finitely many successive quotients give the claimed finite generation.

### Scope and provenance

This argument was developed for Yin on 13 December 2026 UTC.
The delegated and main investigations obtained the coset comparison and maximization for the successive layers.
The main investigation supplied the finite-presentation input, the projection comparison for the two coset decompositions and the argument with the tails.
The common strict bound comes from the finite presentation of \(P_0\).
The chosen final height is allowed to depend on the submodule \(Z\).

## Assessment history

### Decision vertex-fractions

| Field | Value |
| --- | --- |
| date | 2026-12-13T05:20 |
| status | open |
| reason | The transfer of strict expansion and the argument for all successive quotients await independent review with their inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite generation of Z under (1) for an arbitrary finitely presented first-tree module embedded in a division ring vector space. |
| argument | [Proof](#argument) | All of (1)–(6), the presentation, exhaustion, projections, finite-index comparison, transfer of expansion and the tail argument. |
| dependency | [Intrinsic edge spaces](Yin_C_A0435_v1.md#decision-reviewed-intrinsic-edges) | Finite-index behavior and positivity of (2), strict presentation (4) on a barycentric subdivision. |
| dependency | [Two rings](Yin_C_A0436_v1.md#the-two-rings-as-modules) | Expansion and Tor identities, finite length, restriction, finite subobjects containing prescribed elements and finiteness over hereditary rings. |
| dependency | [Neighboring maps](Yin_C_A0437_v1.md#statement) | Comparison (6), strict bound (4), injectivity and Tor in (5), and finite generation on each layer of C437. |

### Decision reviewed-vertex-fractions

| Field | Value |
| --- | --- |
| date | 2026-12-13T05:26 |
| status | proved |
| reason | The independent review verifies the successive socles and their projections, transfer at each edge, the uniform estimate and passage to a finite step for each submodule. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite generation of Z under (1) for an arbitrary finitely presented first-tree module embedded in a division ring vector space. |
| argument | [Proof](#argument) | All of (1)–(6), the presentation, exhaustion, projections, finite-index comparison, transfer of expansion and the tail argument. |
| dependency | [Intrinsic edge spaces](Yin_C_A0435_v1.md#decision-reviewed-intrinsic-edges) | Finite-index behavior and positivity of (2), strict presentation (4) on a barycentric subdivision. |
| dependency | [Two rings](Yin_C_A0436_v1.md#the-two-rings-as-modules) | Expansion and Tor identities, finite length, restriction, finite subobjects containing prescribed elements and finiteness over hereditary rings. |
| dependency | [Neighboring maps](Yin_C_A0437_v1.md#statement) | Comparison (6), strict bound (4), injectivity and Tor in (5), and finite generation on each layer of C437. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0380_v1.md#vertex-fractions) | All hypotheses, all modules in (1), the complete proofs for arbitrary actions and the required inputs. |

## Current assessment

[Selected decision](#decision-reviewed-vertex-fractions)

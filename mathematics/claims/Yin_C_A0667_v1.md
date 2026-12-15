---
author: Yin
---

# Semisimplicity and detection of a free subgroup after vertex localization

On 15 December 2026 UTC a delegated researcher for Yin developed this comparison for the [finite-extension strategy](../strategies/Yin_S_A0001.md#localization-at-many-free-subgroups) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The proof uses the [minimal diagrams of C666](Yin_C_A0666_v1.md#maps-from-a-minimal-diagram), the [scaling argument of C655](Yin_C_A0655_v1.md#scaling-a-simple-presentation) and a Fourier comparison first explored in the parallel work on products of tree localizations.
It applies without any restriction on the valence of the ambient tree.

## Statement

Take \(K,T,R,P,D\) as in [C666](Yin_C_A0666_v1.md#statement).
Thus \(K\) acts componentwise and without inversions on a nonempty finite list of nonempty trees with uniformly bounded finite vertex tuple stabilizers.
Here \(T\) is one of the trees, \(R=\mathbb CK\), \(D=D_K\) is the actual division closure in the algebra of affiliated operators and \(P\subseteq D\) is obtained from \(R\) by adjoining the division closures of the vertex stabilizers on \(T\).
For \(H\le K\) put \(P_H=\mathbb CH\).
Use the group trace and unnormalized matrix trace, left modules, and the numbering of C666 for the accompanying presentation results.
Use \(\mathcal E_P\) for the finitely presented left \(P\)-modules killed by derived extension to \(D\) and \(\mathcal E_L\) for the [analogous category over a free subgroup \(L\)](Yin_C_A0655_v1.md#statement) with the actual division ring \(D_L\).

Suppose \(L\le K\) is nontrivial, finitely generated and acts freely on \(T\).
For any simple \(V\in\mathcal E_L\) we claim
\[
                 P\otimes_{P_L}V
                  \text{ is semisimple in }\mathcal E_P .            \tag{23}
\]

Now let \(L,L'\le K\) be nontrivial finitely generated subgroups acting freely on \(T\) and let \(V,V'\) be simple objects of \(\mathcal E_L,\mathcal E_{L'}\) satisfying [C665 (2)](Yin_C_A0665_v1.md#a-category-over-a-single-commensurator).
Put \(R:=P_K\), \(Y:=\operatorname{Ind}_L^K V\), \(Y':=\operatorname{Ind}_{L'}^K V'\) and \(M:=P\otimes_R Y,\ M':=P\otimes_R Y'\).
We claim that
\[
      \operatorname{Hom}_R(Y,Y')\longrightarrow
                            \operatorname{Hom}_P(M,M')               \tag{34}
\]
is injective and that the two groups vanish simultaneously.
In particular, a common simple summand of \(M,M'\) in \(\mathcal E_P\) requires \(L,L'\) to be commensurable up to conjugation in \(K\).
When \([\operatorname{Comm}_K(L):L]\) is finite, (34) is an isomorphism between finite-dimensional spaces.

## Argument

The graph ring \(P\) is hereditary on both sides and \(P\to D\) is a stably flat universal localization by [C664](Yin_C_A0664_v1.md#stable-flatness-on-subgroups).
Its stabilizer coefficients are semisimple Artinian rings with the actual matrix support projections by [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences).
The full subcategory \(\mathcal E_P\) is closed under extensions and kernels and cokernels of its maps, by the hereditary argument of [C640](Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer).
In particular its objects admit resolutions of length one by finitely generated projectives.
The free subgroup presentations have a square differential invertible over \(D_L\), by [C655](Yin_C_A0655_v1.md#the-free-group-inputs).
The presentation induced from \(P_L\) is still injective in its differential by \(P\subseteq D\) and its invertibility after extension to \(D\).
It follows that \(\mathcal E_P\) is abelian with exact inclusion, and it has finite length by [the category condition on p. 2](../literature/pdf/Sch07--arxiv-v1.pdf#page=2) and [Schofield, Sch07, Theorem 2.4](../literature/pdf/Sch07--arxiv-v1.pdf#page=4), as in [C655](Yin_C_A0655_v1.md#the-free-group-inputs).
Indeed a nonzero finitely generated projective survives extension to \(D\) by the inclusion of rings.
Take the representative vertices \(v\), geometric edges \(e\), letters \(t_e\), rings \(E_v=D_{K_v}, F_e=D_{K_e}\) and incidences of [C666 (24)–(26)](Yin_C_A0666_v1.md#presentations-for-the-graph-ring).
Each edge has a first endpoint \(v\) and a second endpoint \(t_e w\), and both incidences are used even for a loop.
The reduced scalar diagrams are those of [C435](Yin_C_A0435_v1.md#statement) with left modules as in C655.

### Induction from the freely acting subgroup

The axis hull of \(L\) in \(T\) is \(L\)-cocompact and locally finite by [C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer).
Use its reduced scalar diagram for \(V\) with the scaling of [C655, (6)](Yin_C_A0655_v1.md#scaling-a-simple-presentation), extending by zero to the rest of the tree.
Write \(V_y\) for the black edge spaces and \(W_x^{\rm sc}\) for the white vertex spaces at \(L\)-representatives.
Use \(C_{xy}\) for the scalar incidence matrices, absorbing the signs into the difference in (24).
On rows, the two identities sum \(C_{xy}C_{xy}^*\) at each black vertex to its identity, and \(C_{xy}^* C_{xy}\) at each white vertex to its identity.
Indeed use the transposes of the column matrices, which transposes the respective identities.

Group the scalar labels by their \(K\)-orbits.
At each \(v\) take the sum of the \(E_v\otimes_{\mathbb C} W_x^{\rm sc}\) for \(x\) in that orbit, and at \(e\) take the sum of the \(F_e\otimes_{\mathbb C} V_y\) for \(y\) in its orbit.
Choose \(u_x,r_y\in K\) carrying the chosen \(x,y\) to the representatives \(v,e\), respectively.
For the end of \(y\) corresponding to an incidence at \(v\), write that endpoint as \(\lambda x\), \(\lambda\in L\).
Let \(\eta=1\) at the first incidence of the representative edge and \(\eta=t_e\) at the second, so \(r_y\lambda x=\eta v\).
Put
\[
                    g_{y,v}:=\eta^{-1}r_y\lambda u_x^{-1}\in K_v .
\]
The incidence on this label is
\[
             b\otimes z\longmapsto
                  \iota_{e,v}(b)g_{y,v}\otimes z C_{xy},             \tag{27}
\]
where \(\iota_{e,v}\) is the indicated embedding of \(F_e\).
Indeed the \(\eta\) in (24) then gives \(r_y\lambda u_x^{-1}\), exactly the transport between the two chosen labels.
Thus (24) is the induction of the scalar presentation to \(P\) by transitivity and these changes of bases.

For a fixed white label \(x\) and fixed incidence type at \(v\), the cosets
\[
                   \iota_{e,v}(K_e)g_{y,v}
\]
from the incident black labels are distinct.
The inverse \(g_{y,v}^{-1}\) takes the edge at this incidence, translated by \(\eta^{-1}\), to \(u_x\lambda^{-1}y\).
These are the distinct actual edges at \(u_x x\) from this incidence type, by freeness of \(L\).
The resulting copies \(\iota_{e,v}(F_e)g_{y,v}\) inside \(E_v\) are independent.
Indeed clear finitely many coefficients on the left by a common affiliated unit making them bounded and use disjoint cosets as in [C655, (5)](Yin_C_A0655_v1.md#the-free-group-inputs).
This argument only uses the affiliated subgroup inclusions and [common multiplier](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators), so it applies to the present subgroups with torsion.
It proves also that the maps (27) are injective on the whole edge space.
By adjoints the opposite right \(F_e\)-copies \(g_{y,v}^{-1}\iota_{e,v}(F_e)\) are independent as well.

### Orthogonal complements

In the diagram for \(M:=P\otimes_{P_L}V\), take a subobject \(Z\) of \(M\) in \(\mathcal E_P\).
It has a minimal diagram embedded in that of \(M\) by [C666 (28)](Yin_C_A0666_v1.md#maps-from-a-minimal-diagram).
Let \(p_e,q_v\) be the orthogonal projections onto its edge and vertex spaces.
Use rows and the standard forms at each of the free fibers.
The projections belong to the stabilizer rings by matrix regularity and the actual support projections there.
Let \(C_{e,v}\) denote the row matrix (27) over \(E_v\) with the \(F_e\)-linear map extended to \(E_v\).
Then
\[
             \iota_{e,v}(p_e) C_{e,v}(1-q_v)=0 .
\]
Write \(\tau_v,\tau_e\) for the group traces with unnormalized matrix amplification.
The two scalar identities imply
\[
 \begin{aligned}
       \sum_{e\ni v} C_{e,v}^* C_{e,v}&=I_{W_v},\\
       \sum_{v\in e}\tau_v\bigl(\iota_{e,v}(p_e)
                                        C_{e,v}C_{e,v}^*\bigr)
                              &=\tau_e(p_e).
 \end{aligned}                                                      \tag{29}
\]
For the first equality, each black label maps to just one white label at a given end and the group shifts are unitary.
For the second, the off-diagonal blocks between distinct black labels hitting the same white label have group shift \(g_{y,v}g_{z,v}^{-1}\) outside \(\iota_{e,v}(K_e)\) by the coset calculation.
They have zero trace against coefficients of the projection from \(F_e\), by their disjoint Fourier supports.
The diagonal blocks give exactly the scalar identity at each black label.
All sums with nonzero terms are finite.

Subtracting the second total trace in (29) from the first traced against the \(q_v\) gives
\[
       \sum_v\tau_v(q_v)-\sum_e\tau_e(p_e)
       =\sum_{(e,v)}\|(1-\iota_{e,v}(p_e))C_{e,v}q_v\|_2^2\ge0 .
\]
By (26) for \(Z\) the left side vanishes.
Thus the complementary spaces form a subdiagram and the diagram of \(Z\) splits off.
Taking cokernels of this direct sum of diagrams gives a splitting of \(Z\subseteq M\).
This proves (23) by finite length.

### Coordinates on the actual tree

Use the scalar diagrams of (27) on the axis hulls of \(L,L'\), extended by zero to the rest of \(T\).
Let \(V_b\) denote the scalar space at any actual vertex or edge \(b\) for \(L\), and similarly \(V'_b\) for \(L'\).
Use \(C_{c,b}\) for the corresponding scalar map from an edge \(c\) to its endpoint \(b\).
The scalar bases are orthonormal in the scaled coordinates and transported equivariantly.
Every nonzero irreducible reducing family of the \(L\)-diagram has support the entire axis hull of \(L\), including its edge midpoints.
Here a reducing family consists of spaces respected by every incidence and its adjoint.
Indeed by [C655, the subtree decomposition](Yin_C_A0655_v1.md#subtrees-of-the-presentation) on this locally finite hull, a support \(U\) gives \(V\) as an induction from \(\operatorname{Stab}_L U\) of an object satisfying the two vanishings there.
The Hom condition in (2) forces this subgroup to have finite index in \(L\).
Its invariant subtree \(U\) then contains the axes of all translations of \(L\) by taking powers.
Thus \(U\) is the hull.
This holds also for the other diagram and for any nonzero reducing family, since each contains an irreducible one by the same construction at a nonzero fiber.

At \(b\), transport the initial space of the induced diagram for \(M\) to \(b\) and use the Hilbert space given by replacing each copy of \(D_{K_b}\) in its free basis by \(\ell^2(K_b)\).
The Fourier coordinates can be written
\[
          (g,y,z),\qquad gy=b,\quad z\in V_y,\qquad
          (g k,y,z)=(g,k y,kz)\quad(k\in L).
\]
In fact use \(L\)-representatives \(y\) to see the individual orthogonal copies of \(V_y\), indexed by the elements taking \(y\) to \(b\).
The vectors of finite Fourier support embed in the algebraic initial space of (27).
For left translation by \(h\in K\) the coordinate at \(hb\) has label \(hg\) with the other entries unchanged.
Use analogous conventions for \(M'\).

For an actual edge \(c\) at \(b\) the Hilbert operator of (27) takes the coordinate with label \(g\) at \(c\) to that with the same label at \(b\) by \(C_{g^{-1}c,g^{-1}b}\), using arbitrary vertices and edges as allowed above.
This is the formula of (27) after changing representatives.
The adjoint acts in reverse with the scalar adjoint on that label, using zero at a missing space.
To justify the adjoint description also for infinite valence, the label sets for a fixed incidence both lie in \(K/L\), one space at each label since the action is free.
The incidence is the orthogonal sum of its scalar blocks, uniformly bounded since there are only finitely many active scalar incidence orbits.
No sum over all neighbors is needed for this operator.

We can already verify injectivity in (34).
By the [double coset argument of C656](Yin_C_A0656_v1.md#which-double-cosets-can-contribute), any map over \(R\) on the copy \(1\otimes V\) has only finitely many nonzero double cosets \(L g L'\), each with \(B:=L\cap gL'g^{-1}\) of finite index in both groups.
Thus only finitely many cosets \(gL'\) occur.
At such a coset the coordinate from \(V\) into the transported \(V'\) is \(B\)-linear.
The two hulls agree after transport since each is the hull of \(B\).
By [C435, reduction and uniqueness](Yin_C_A0435_v1.md#reduction-and-uniqueness), that coordinate preserves all the scalar diagram spaces there.
In particular a vector at a vertex \(b\) has image in the sum of the above coordinates \((g,g^{-1}b,z')\), with distinct cosets giving independent coordinates.
These vertex spaces embed in \(M'\) by (24)–(25).
Thus vanishing after extension implies vanishing on all the vertex generators and hence on \(Y\).

### The bounded intertwining family

Let \(f:M\to M'\) be nonzero.
Use the graph of \(f\) as a subobject of \(M\oplus M'\) in \(\mathcal E_P\).
By (28) its minimal diagram embeds in the direct sum diagram.
Let \(p_c,q_b\) denote the orthogonal projections onto the resulting edge and vertex subspaces.
These are matrices over the corresponding division closures and are bounded in the group von Neumann algebras.
By (29) applied to the direct sum, the projections commute across each incidence, meaning
\[
                  \iota_{c,b}(p_c) C=C q_b
\]
in the row convention for its full matrix \(C\).
On the Hilbert spaces this identity intertwines the actual incidences and the corresponding projections.
Indeed the operator is first the inclusion from the edge group into the vertex group on Fourier coordinates, then right multiplication by \(C\).
This inclusion intertwines \(p_c\) with its image under the group inclusion, by right multiplication on the embedded copy of \(\ell^2(K_c)\).
Taking adjoints gives the opposite equation.

The off-diagonal blocks of these projections from the first spaces to the second give a bounded \(K\)-equivariant family \(T_b\) intertwining scalar-labeled incidence operators and their adjoints.
Here \(b\) runs through both vertices and edges.
Some block is nonzero.
Otherwise the projections would be block diagonal.
Every vertex space of their ranges then has zero second component since it lies in the module graph and a vector there with zero first component is zero.
These vertex spaces generate the graph as a module, contradicting \(f\ne0\).
This argument only requires containment of the minimal diagram of the graph in the two given diagrams.

### A square summable family for the intersection

For \(a\in K\) take the scalar matrix \(T_b^a:V_b\to V'_{ab}\) of \(T_b\) from the label \(1\) to the label \(a^{-1}\), using the arbitrary vertex or edge convention.
By the form of the Hilbert incidence and its adjoint, these matrices intertwine the original scalar incidences with those transported by \(a\), in both directions including the adjoints.
They are equivariant under
\[
                 H:=L\cap a^{-1}L'a
\]
with the target transported by \(a\).
Indeed a translation by \(k\in H\) takes the two labels to \(k\) and \(a^{-1}(aka^{-1})\), giving the two prescribed changes of bases.
Moreover
\[
                      \sum_{b\bmod H}\|T_b^a\|_{\rm HS}^2<\infty .    \tag{35}
\]
To see this write \(b=k y\), \(ab=l x\) for \(L,L'\)-representatives \(y,x\) and \(k\in L,\ l\in L'\).
After translation by \(k^{-1}\) this is a block of the column at \((1,y)\) with output \((k^{-1}a^{-1}l,x)\).
For fixed \(y\), equality of two output labels implies \(k'k^{-1}\in H\).
Thus different \(H\)-orbits give different output labels in that column.
Each column on the finite-dimensional source coordinate has finite total squared Hilbert–Schmidt norm by boundedness.
There are only finitely many active source representatives.
This proves (35).

Any nonzero block yields some \(a\) with a nonzero family, by translating its input label to \(1\).
For every such \(a\), take orthogonal spectral projections of \((T_b^a)^*T_b^a\) and \(T_b^a(T_b^a)^*\) above a common positive threshold below some positive eigenvalue.
The equations for incidences and adjoints imply that both families of projections are reducing on their respective scalar diagrams.
Indeed each positive operator intertwines the incidences on its own diagram, and so do its spectral projections by the finite-dimensional spectral decomposition at the two ends of each incidence.
Their supports agree after transport, since at each \(b\) the two operators have the same positive eigenvalues.
By (35) there are only finitely many \(H\)-orbits on this support.
By the hull assertion it is the entire hull of \(L\) and also the transported hull of \(L'\).
The orbit of any vertex there under \(L\) is a free \(L\)-set, so \([L:H]<\infty\), and likewise \([a^{-1}L'a:H]<\infty\).

The nonzero family \(T_b^a\) gives a nonzero module map on restriction to \(H\), from \(V\) to the transport of \(V'\) by \(a^{-1}\).
It induces a map on the scalar presentations since it respects both edge inclusions and is equivariant.
Some vertex map is nonzero by injectivity at the ends of the edges, and the vertex spaces embed in the presented modules.
For \(g=a^{-1}\) this produces a nonzero component of a map in the left hand side of (34).
Indeed if \(s\) is the \(H\)-map, use \(v\mapsto\sum_{kH\in L/H} k\otimes s(k^{-1}v)\) into \(\operatorname{Ind}_H^L({}^gV'|_H)\), and then induction adjunction for the double coset \(L g L'\).
The sum is finite and its identity coordinate recovers \(s\).
This proves simultaneous vanishing and the asserted necessity for a common simple summand.

### Finite index in the commensurator

If the commensurability test fails, both sides of (34) are zero.
Otherwise finite index for \(L\) in its commensurator is equivalent to the corresponding assertion for \(L'\).
Use the direct sum of the two induced diagrams.
Consider the algebra of all equivariant families of bounded maps on these Hilbert spaces intertwining the incidences and their adjoints.
It is a unital star algebra under fiberwise operations.
The proof of (35) applies to each of its four blocks.
For a fixed source label at a representative \(y\), the possible nonzero output labels are finite in number independently of the family.
Indeed after translating the input to \(1\), the output labels are cosets \(g L_j\) with \(g L_j g^{-1}\) commensurable with \(L_i\), for the corresponding groups \(L_i,L_j\) in the two summands.
For any one such \(g_0\) the set of possible \(g\) is \(g_0\operatorname{Comm}_K(L_j)\), giving only finitely many cosets by assumption.
There are finitely many active source representatives and these columns determine the family by equivariance.
Thus the algebra is finite dimensional and each of its elements at \(b\) is a matrix of right multiplications by group ring elements of \(K_b\).
For the latter assertion use the finitely supported columns at one group label of each coordinate copy of \(\ell^2(K_b)\), and translation by \(K_b\).

Every such family gives a map of the algebraic presentations over \(R\), and hence over \(P\).
In fact the initial spaces over \(R\) in the presentation obtained by inducing the scalar one are precisely the finite Fourier support vectors just described.
The equations on them are the incidence equations.
They extend by linearity over the stabilizer closures to the algebraic initial spaces over \(P\).
This representation of the algebra by module maps over \(P\) is faithful since vertex spaces embed and both maps at every edge are injective.

Apply the graph construction to an arbitrary endomorphism \(f\) of \(M\oplus M'\).
For its projection on the double copy, the block \(\alpha\) from the first copy to itself and the block \(\beta\) from the first to the second lie in this finite-dimensional algebra.
The graph gives \(f\alpha=\beta\) on the modules.
We show that \(\alpha\) is invertible there in the algebra.
If \(\alpha z=0\) for another element \(z\), with composition in operator order, then \((z,0)\) has image orthogonal to the projected graph spaces at every fiber.
Indeed the squared norm of the projection of \((w,0)\) is \(\langle\alpha w,w\rangle\).
Thus \(z^*\) kills the first components of those spaces, by the projection equation on the Hilbert spaces and the corresponding matrix equation in the division closures.
These components generate the first module since the minimal diagram presents the graph and its first projection is surjective.
Hence \(z^*=0\) by faithfulness.
Injectivity of left multiplication in the finite-dimensional algebra gives invertibility.
Consequently \(f=\beta\alpha^{-1}\) comes from an \(R\)-map and all these endomorphisms form a finite-dimensional algebra.
Passing to the indicated corner proves the last assertion of (34).

## Current assessment

[Selected decision](#decision-reviewed-free-supports)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:35 |
| status | open |
| reason | This proof would distinguish the induced supports after extending scalars to a graph ring even at infinite valence. Independent assessment of the whole comparison is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Semisimplicity (23), comparison (34), disjointness and the stronger finite-index assertion for any tree on the list. |
| argument | [Argument](#argument) | Induced scalar diagrams, orthogonal complements, extraction of an intertwining family and lifting in the finite-index case. |
| dependency | [C666](Yin_C_A0666_v1.md#presentations-for-the-graph-ring) | (24)–(26) and (28), including preservation of minimal diagrams, actual initial spaces and the equality of dimensions. |
| dependency | [C664](Yin_C_A0664_v1.md#stable-flatness-on-subgroups) | Heredity and the actual stably flat universal localizations for a single tree. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimplicity and the actual matrix support projections over every stabilizer. |
| dependency | [C640](Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) | The exact abelian subcategory of finitely presented modules with both vanishings over the hereditary ring. |
| dependency | [Schofield, p. 2](../literature/pdf/Sch07--arxiv-v1.pdf#page=2) | Category hypothesis for finite length. |
| dependency | [Schofield, Theorem 2.4](../literature/pdf/Sch07--arxiv-v1.pdf#page=4) | Finite length over the hereditary ring. |
| dependency | [C435](Yin_C_A0435_v1.md#reduction-and-uniqueness) | Reduced scalar diagrams and maps on restriction to finite-index subgroups. |
| dependency | [C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | Axis hull with finite quotient. |
| dependency | [C655](Yin_C_A0655_v1.md#scaling-a-simple-presentation) | Square free presentation, scaling and the proof by reducing families, including the inducing subgroup attached to one support. |
| dependency | [C656](Yin_C_A0656_v1.md#which-double-cosets-can-contribute) | Commensurability for maps before localization. |
| dependency | [C665](Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) | Both tests (2) for the selected simples. |
| dependency | [Lin00](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Common multiplier for the coset calculation. |

### Decision reviewed-free-supports

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:45 |
| status | proved |
| reason | The independent review verifies semisimplicity, simultaneous vanishing and the stronger finite-index comparison. The use of the supports and exact scaling of C655 was directly rechecked at the required scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Semisimplicity (23), comparison (34), disjointness and the stronger finite-index assertion for any tree on the list. |
| argument | [Argument](#argument) | Induced scalar diagrams, orthogonal complements, extraction of an intertwining family and lifting in the finite-index case. |
| dependency | [C666](Yin_C_A0666_v1.md#presentations-for-the-graph-ring) | (24)–(26) and (28), including preservation of minimal diagrams, actual initial spaces and the equality of dimensions. |
| dependency | [C664](Yin_C_A0664_v1.md#stable-flatness-on-subgroups) | Heredity and the actual stably flat universal localizations for a single tree. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#an-iteration-and-its-consequences) | Semisimplicity and the actual matrix support projections over every stabilizer. |
| dependency | [C640](Yin_C_A0640_v1.md#finiteness-for-a-commensurated-stabilizer) | The exact abelian subcategory of finitely presented modules with both vanishings over the hereditary ring. |
| dependency | [Schofield, p. 2](../literature/pdf/Sch07--arxiv-v1.pdf#page=2) | Category hypothesis for finite length. |
| dependency | [Schofield, Theorem 2.4](../literature/pdf/Sch07--arxiv-v1.pdf#page=4) | Finite length over the hereditary ring. |
| dependency | [C435](Yin_C_A0435_v1.md#reduction-and-uniqueness) | Reduced scalar diagrams and maps on restriction to finite-index subgroups. |
| dependency | [C441](Yin_C_A0441_v1.md#one-finitely-generated-stabilizer) | Axis hull with finite quotient. |
| dependency | [C655](Yin_C_A0655_v1.md#scaling-a-simple-presentation) | Square free presentation, scaling and the proof by reducing families, including the inducing subgroup attached to one support. |
| dependency | [C656](Yin_C_A0656_v1.md#which-double-cosets-can-contribute) | Commensurability for maps before localization. |
| dependency | [C665](Yin_C_A0665_v1.md#a-category-over-a-single-commensurator) | Both tests (2) for the selected simples. |
| dependency | [Lin00](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Common multiplier for the coset calculation. |
| support | [Webb, Lemma 4.3.7](../literature/pdf/Web16--author.pdf#page=65) | Induction adjunction and transitivity, with the finite coset sum compared on p. 67 and the finite-group orbit formula on p. 84. |
| support | [Nucinkis, Proposition 4.11](../literature/pdf/Nuc18.pdf#page=27) | Comparison of finite-index conventions, with the nearby direction correction recorded in the source audit. |
| support | [Nuc18 audit](../audits/literature/Nuc18/Yin_U001.md#nuc18-u001) | Left and right conventions in the comparison. |
| review | [R618](../audits/reviews/Yin_R_A0618_v1.md#finding) | Independent review of the entire comparison, including the Fourier sum at arbitrary valence, the reducing supports and the finite-dimensional lifting argument. |

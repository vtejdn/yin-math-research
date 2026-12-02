---
author: Yin
---

# Full finite-rank intersection in the actual free calibration

This statement removes the finite-coset target restriction in the actual free-group calibration of [C370 v3](Yin_C_A0370_v3.md).
It concerns the original [A0001 contract](../tasks/Yin_T_A0001_v1.md#contract), but supplies no new Atiyah group coverage.
Its provenance is mixed: the actual localization and ring-sequence inputs are established external results, and the argument below gives their full finite-rank operator consequence in the stated group.
All tensor products below are algebraic.

## Statement

Let
\[
 G=F(b,a,c),\qquad A=F(b,a),\qquad B=F(b,c),\qquad
 C=\langle b\rangle,\qquad G=A*_C B.
 \tag{1}
\]
Put \(H=\ell^2(G)\), \(U=U(G)\), and let \(\mathcal F=\mathcal F(H)\) be the space of all bounded finite-rank operators on \(H\).
Use the right action
\[
 T\cdot g=R_gTR_{g^{-1}},
 \tag{2}
\]
where \(R_g\) is right multiplication by \(g\).
For a subgroup \(J\), \(I_{\mathbb C[J]}\) denotes its augmentation ideal.
Then
\[
 \mathcal F I_{\mathbb C[A]}\cap
 \mathcal F I_{\mathbb C[B]}
       =\mathcal F I_{\mathbb C[C]}.
 \tag{3}
\]
There is no restriction on the cyclic-coset supports of the target or any vertex primitive.
Every operator in the left side has a unique finite-rank \(S\) satisfying
\[
                         T=S-R_bSR_{b^{-1}}.
 \tag{4}
\]

The proof uses the actual division closures \(D_J\subset U(J)\), for \(J=A,B,G\), and their independently known identification with universal matrix localizations of their group rings.
It does not replace these actual closures by abstract skew fields.
It neither proves that the analogous closures for the congruence vertices are division rings nor proves the unrestricted intersection for their double.

## Argument

### Exact source inputs

#### Actual free-group fields

The [retained Lin93 source inspection](../audits/literature/Lin93/Yin_U001.md#hughes-lewin-and-universality) separates the division-ring theorem from the universal-field assertion on printed p. 573.
Its checked Hughes and Lewin interfaces identify the actual \(D_F\subset U(F)\), for a free group \(F\), with the universal field over \(\mathbb CF\).
The matrix-localization use in Lin93, Lemma 5.2, is part of that retained interface.

For an explicit statement with exactly the matrix set used here, [Rei06, Addendum 6.4(U)](../audits/literature/Rei06/Yin_U001.md#actual-localization-theorem), in the complete published 2006 chapter, printed p. 126/collection PDF p. 136, states that the canonical map from the universal localization at matrices invertible in \(U(F)\) to the actual rational closure is an isomorphism for groups in Linnell's class with bounded finite-subgroup orders.
Free groups satisfy these hypotheses.
Section 5 defines the fixed ambient closures and matrix sets; Note 5.2 identifies rational and division closures when either is a skew field.
Theorem 6.3 on printed p. 126/PDF p. 136 and the free-group discussion on printed p. 127/PDF p. 137 supply that division assertion.
The [source-edition comparison](../audits/literature/Rei06/readme.md#localization-input) checks these published passages and the closure conventions against the earlier 2003 author preprint.
The needed statements and hypotheses agree; the published complete chapter is the preferred original.
This is a selected-passage inspection, not a full chapter or collection proof audit.

Consequently, if
\[
 \Sigma_J=\{M\text{ square over }\mathbb C[J]:
                         M\text{ is invertible over }U(J)\},
\]
then the canonical actual map gives
\[
                 \mathbb C[J]_{\Sigma_J}\cong D_J\subset U(J)
                 \qquad(J=A,B,G).
 \tag{5}
\]
In the free-group universal-field description these are the full square matrices, meaning matrices that do not factor through a smaller free rank.
For the proof below only the explicit ambient-invertibility version (5) is needed.
The distinction between division closure and universal localization in the [Lin06 source inspection](../audits/literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) remains essential.

#### Universal localization and one Tor group

Amnon Neeman and Andrew Ranicki, *Noncommutative Localization and Chain Complexes I. Algebraic K- and L-Theory*, [NR01, arXiv v1](../audits/literature/NR01/readme.md#arxiv-v1), September 18, 2001, is retained at the [scoped source unit](../audits/literature/NR01/Yin_U001.md#first-tor-vanishing).
The title, authors, version and date are on PDF p. 1.
Corollary 3.27, printed/PDF p. 25, states
\[
 S\otimes_Q S\xrightarrow{\mathrm{multiplication}}S
       \text{ is an isomorphism},\qquad
                  \operatorname{Tor}^{Q}_1(S,S)=0
 \tag{6}
\]
for any universal localization \(Q\to S=\sigma^{-1}Q\) at morphisms between finitely generated projective modules.
The inspected definition is on p. 2; Proposition 3.26 and the proof of Corollary 3.27 are on pp. 24--25.
Proposition 3.26 supplies the assertion for modules that invert every map in \(\sigma\), and the corollary substitutes \(S\).
Its derived-category prerequisites are retained external inputs, not independently audited here.
Remark 0.2 on p. 3 explicitly distinguishes (6) from higher Tor vanishing.
No higher Tor vanishing or flatness of a universal localization is assumed below.
No local PDF was acquired.

#### The coproduct sequence

Warren Dicks, *Mayer-Vietoris Presentations Over Colimits of Rings*, [Dic77, published article](../audits/literature/Dic77/readme.md#journal-scan), is the primary ring-sequence input, retained in the [scoped source unit](../audits/literature/Dic77/Yin_U001.md#dic77-u001).
Theorem 2, printed p. 561/PDF p. 5, and its application (8), printed p. 562/PDF p. 6, give the bimodule sequence for a coproduct over a common ring.
The graph has one edge here, so there is no cycle term.
These statements and the surrounding maps were inspected.
Theorem 6, printed p. 566/PDF p. 10, additionally gives the Tor sequence when the colimit is flat over each vertex and edge ring.
Here these rings are division rings, so that flatness hypothesis holds.
For clarity, the particular Tor calculation needed below is derived directly from (8), with its splitting and free modules spelled out.
The whole article and its auxiliary proof of universal derivations were not audited.
No local PDF was acquired.

The selected local [SP25 v2](../literature/pdf/SP25--arxiv-v2.pdf) passages are consistent with these inputs: Proposition 3.3 uses the coproduct Tor sequence; the proof on pp. 21--22 uses universal localization to obtain one Tor vanishing, citing Schofield, Theorems 4.7--4.8.
SP25, Theorem 2.17, requires Tor vanishing as an input and is not used to establish it here.
The Schofield book itself was not inspected in this unit.

### The actual ring maps

Set
\[
 \Lambda=\mathbb C[C]=\mathbb C[b^{\pm1}],\qquad K=\mathbb C(b),
 \qquad P=\mathbb CG,\qquad
 \mathcal R=D_A*_K D_B,\qquad D=D_G.
 \tag{7}
\]
All appearances of \(K\) use the actual rational functions of the same unitary \(b\).
Subgroup inclusions give compatible embeddings \(U(A),U(B)\subset U(G)\).
On bounded group operators these are the usual faithful subgroup inclusions; affiliated inverses are taken in those same inclusions.
A matrix over a subgroup that is invertible in its affiliated algebra remains invertible after this embedding.
Thus \(\Sigma_A,\Sigma_B\) map into \(\Sigma_G\), and the actual \(D_A,D_B\) embed in \(D\).
One may also see the last statement directly from finite expressions using inversion, since \(D\) is a division ring containing both vertex group rings.

The group amalgam universal property gives
\[
                  P=\mathbb C[A]*_{\Lambda}\mathbb C[B].
 \tag{8}
\]
This identity is in unital rings with the same complex scalars.
The images of the scalars remain central in the generated coproduct, so it also has the required universal property for ring maps out of \(P\).

Let \(\Sigma_{\mathrm v}\) be the union of the two vertex matrix sets, viewed over \(P\).
Then
\[
                    \mathcal R\cong P_{\Sigma_{\mathrm v}}.
 \tag{9}
\]
Indeed, a homomorphism \(P\to Q\) inverting \(\Sigma_{\mathrm v}\) extends uniquely on each vertex to \(D_A\to Q\) and \(D_B\to Q\), by (5).
These extensions agree on \(K\): they agree on \(\Lambda\), and the image of the inverse of each nonzero Laurent polynomial is its unique inverse in \(Q\).
The coproduct property gives a unique extension \(\mathcal R\to Q\).
Conversely the canonical map \(P\to\mathcal R\) inverts each vertex matrix because its inverse already belongs to that vertex division ring.
This proves (9).

There is a compatible homomorphism
\[
                         \rho:\mathcal R\longrightarrow D\subset U.
 \tag{10}
\]
Its restrictions to the vertices and \(K\) are the actual inclusions.
In particular those rings embed in \(\mathcal R\), and \(P\to\mathcal R\) is injective because its composite with \(\rho\) is the original group-ring inclusion.
The proof does not need injectivity of \(\rho\).
In particular \(\mathcal R\) is not silently identified with its image in \(U\).

Let \(\Delta\) be the images in \(\mathcal R\) of the matrices in \(\Sigma_G\).
Then
\[
                          D\cong\mathcal R_\Delta
 \tag{11}
\]
via the actual map (10).
To verify this without a transitivity assumption, let \(f:\mathcal R\to Q\) invert \(\Delta\).
The composite \(P\to Q\) inverts \(\Sigma_G\), and hence extends uniquely to \(\bar f:D\to Q\) by (5).
The maps \(\bar f\rho\) and \(f\) agree on \(P\); uniqueness in (9) makes them agree on \(\mathcal R\).
Conversely \(\rho\) inverts \(\Delta\).
Uniqueness of the extension from \(D\) follows again from (5).
This proves the universal property in (11).

### From localization to the affiliated diagonal

Applying (6) to (11) gives
\[
                       \operatorname{Tor}^{\mathcal R}_1(D,D)=0.
 \tag{12}
\]
The algebra \(U\) is a left and a right vector space over the actual division subring \(D\).
Choose a right \(D\)-basis for the first copy and a left \(D\)-basis for the second copy.
They give, on restriction along \(\rho\),
\[
 U_{\mathcal R}\cong\bigoplus_iD_{\mathcal R},
 \qquad {}_{\mathcal R}U\cong\bigoplus_j{}_{\mathcal R}D.
 \tag{13}
\]
Tor commutes with these direct sums: direct sums of free resolutions remain free resolutions, and both tensor product and homology commute with direct sums of modules.
Therefore
\[
 \operatorname{Tor}^{\mathcal R}_1(U,U)
       \cong\bigoplus_{i,j}\operatorname{Tor}^{\mathcal R}_1(D,D)=0.
 \tag{14}
\]
This step does not assert that \(D\) or \(U\) is flat over \(\mathcal R\).

The Dicks bimodule sequence specializes to
\[
 0\longrightarrow\mathcal R\otimes_K\mathcal R
  \xrightarrow{d}
   (\mathcal R\otimes_{D_A}\mathcal R)
       \oplus(\mathcal R\otimes_{D_B}\mathcal R)
  \xrightarrow{\varepsilon}\mathcal R\longrightarrow0,
 \tag{15}
\]
where \(d(r\otimes s)=(r\otimes s,-r\otimes s)\) and
\(\varepsilon(r\otimes s,r'\otimes s')=rs+r's'\).
The right \(\mathcal R\)-linear map \(r\mapsto(1\otimes r,0)\) splits \(\varepsilon\).
Consequently tensoring (15) on the right over \(\mathcal R\) with the left \(\mathcal R\)-module \(U\) preserves the whole short exact sequence:
\[
 0\longrightarrow\mathcal R\otimes_K U
  \longrightarrow
   (\mathcal R\otimes_{D_A}U)\oplus(\mathcal R\otimes_{D_B}U)
  \longrightarrow U\longrightarrow0.
 \tag{16}
\]
Since \(K,D_A,D_B\) are division rings, \(U\) is free as a left module over each of them.
Both left terms in (16) are therefore free left \(\mathcal R\)-modules.
Thus (16) is a length-one free resolution of the second \(U\).
Tensoring it with the first, right \(\mathcal R\)-module \(U\) identifies
\[
 \operatorname{Tor}^{\mathcal R}_1(U,U)
   =\ker\left[
       U\otimes_K U\longrightarrow
        (U\otimes_{D_A}U)\oplus(U\otimes_{D_B}U)\right].
 \tag{17}
\]
The displayed map has the same two signs as \(d\).
Equations (14)--(17) prove its injectivity.

We next check the balancing rings, without asking Hilbert vectors to be closed under affiliated inverses.
For any intermediate subring \(S\subset U\), define
\[
 E_S=\{z\in U:\ uz\otimes v=u\otimes zv
                  \text{ in }U\otimes_S U\text{ for every }u,v\in U\}.
 \tag{18}
\]
This set contains \(S\), is closed under addition and multiplication, and is closed under the inverse of each of its elements invertible in \(U\).
For the last assertion, apply the balancing identity for \(z\) to \(uz^{-1}\) and \(z^{-1}v\):
\[
                         u\otimes z^{-1}v=uz^{-1}\otimes v.
 \tag{19}
\]
For multiplication, first balance \(w\) and then \(z\) in
\(uzw\otimes v=uz\otimes wv=u\otimes zwv\).
Thus (18) contains the actual division closure of \(S\).
The tensor quotient maps consequently give canonical isomorphisms
\[
 U\otimes_\Lambda U\cong U\otimes_K U,\qquad
 U\otimes_{\mathbb C[A]}U\cong U\otimes_{D_A}U,\qquad
 U\otimes_{\mathbb C[B]}U\cong U\otimes_{D_B}U.
 \tag{20}
\]
For example, the inverse of each quotient map sends \(u\otimes v\) to the same tensor, well-defined by (18).
Hence (17) is precisely the affiliated version of the group-ring balanced diagonal.

### Reflecting injectivity to the whole Hilbert tensor

The finite trace realizes \(H=L^2(N(G),\tau_G)\) as a complex vector subspace of \(U(G)\), compatibly with left and right multiplication by bounded group operators.
This is the actual \(L^2\)-affiliated inclusion used in [the retained analytic source interface](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators).
No product of two \(L^2\) vectors is claimed to remain in \(L^2\).

Every nonzero Laurent polynomial in \(b\) acts injectively on \(H\) on either side.
For the left action, decompose \(H\) over the disjoint sets \(Cg\); for the right action, use the disjoint sets \(gC\).
On every such component the action is a bilateral shift, whose Fourier transform is multiplication by a nonzero Laurent polynomial on \(L^2(\mathbb T)\).
Its zero set has measure zero.
This argument works on the Hilbert direct sum of all the components, not only the algebraic direct sum.
Therefore \(H\) is torsion-free as a left and a right \(\Lambda\)-module.
The same is true of \(U\), since every nonzero Laurent polynomial has its actual inverse in \(K\subset U\).

The commutative ring \(\Lambda\) is a principal ideal domain.
Every finitely generated submodule of a torsion-free \(\Lambda\)-module is free.
The whole module is the directed union of these finitely generated submodules; directed limits and tensor products preserve the relevant exact sequences.
Thus both \(H\) and \(U\) are flat on either side over \(\Lambda\).
This repeats the cyclic flatness argument of [C370 v1](../claims/Yin_C_A0370_v1.md#flatness-uses-the-cyclic-edge) on the whole Hilbert space, where the preceding cosetwise injectivity verifies its premise.

In particular the two successive maps
\[
 H\otimes_\Lambda H
   \longrightarrow U\otimes_\Lambda H
   \longrightarrow U\otimes_\Lambda U
 \tag{21}
\]
are injective.
The first uses flatness of the second, left module \(H\) applied to \(H\hookrightarrow U\) as right modules.
The second uses flatness of the first, right module \(U\) applied to the left-module inclusion.
Neither comparison at a vertex is asserted to be injective.

Let \(z\in H\otimes_\Lambda H\) map to zero in both
\(H\otimes_{\mathbb C[A]}H\) and \(H\otimes_{\mathbb C[B]}H\).
Its image under (21) maps to zero in both corresponding affiliated tensors.
By (17) and (20) that image is zero in \(U\otimes_\Lambda U\).
Injectivity of (21) gives \(z=0\).
We have proved the full Hilbert diagonal injection
\[
 H\otimes_\Lambda H\longrightarrow
  (H\otimes_{\mathbb C[A]}H)\oplus
  (H\otimes_{\mathbb C[B]}H).
 \tag{22}
\]
The argument has not assumed flatness of \(H\) over either nonabelian vertex ring or over \(\mathbb CG\).
The known free-ideal and free-boundary nonflatness examples therefore do not conflict with it.

### Returning to the finite-rank operators

The complex-bilinear map
\[
 \Theta:H\otimes_{\mathbb C}H\longrightarrow\mathcal F,\qquad
       \Theta(x\otimes y)\xi=x\,\tau_G(y\xi)
 \tag{23}
\]
is an isomorphism of complex vector spaces.
Indeed every bounded complex-linear functional on \(H\) has this form for a unique \(y\in H\), by the Hilbert-space representation theorem and the involution of \(L^2\).
The usual algebraic tensor representation of finite-rank operators is injective, for example by first expressing their range vectors in a linearly independent finite list.

Traciality for an \(L^1\) product and a bounded group unitary gives
\[
 R_g\Theta(x\otimes y)R_{g^{-1}}
      =\Theta(xg\otimes g^{-1}y).
 \tag{24}
\]
For example
\(\tau_G(y\xi g^{-1})=\tau_G(g^{-1}y\xi)\), and the range vector becomes \(xg\).
The balancing relation \(xg\otimes z-x\otimes gz\) is the difference of (24) and the original tensor with \(y=gz\).
It follows that the kernel of
\[
 H\otimes_{\mathbb C}H\longrightarrow H\otimes_{\mathbb C[J]}H
\]
corresponds exactly to \(\mathcal F I_{\mathbb C[J]}\), for \(J=C,A,B\).
Consequently (22) is equivalent to (3).
All relation expressions are finite sums; no closure or density argument occurs.

Since \(\Lambda=\mathbb C[b^{\pm1}]\), its augmentation ideal is generated by \(1-b\).
Any element of \(\mathcal F I_\Lambda\) can therefore be written as \(S\cdot(1-b)\) with \(S\in\mathcal F\), giving (4).
If two such primitives exist, their difference commutes with \(R_b\).
Its finite-dimensional range is invariant under both \(R_b\) and \(R_b^{-1}\).
A nonzero such subspace would contain an eigenvector of this unitary.
The bilateral-shift decomposition over \(gC\) has no nonzero eigenvector, since coefficients of a putative eigenvector have constant magnitude on each infinite orbit.
The difference is therefore zero.

### Consequence for the research route

This calculation settles the complete finite-rank intersection for (1), including targets and primitives with infinite cyclic-coset dispersion.
The finite-coset comparison conditions from C370 v3 are not needed for this calibration.
The new interface is the reflection (21): over an infinite cyclic edge, an affiliated diagonal injection is strong enough to recover the full finite-rank operator statement.

More generally, the same argument applies conditionally to a cyclic amalgam when its actual vertex division closures are division rings and universal localizations, and its independently known actual global division closure is a division ring identified with the universal localization at all matrices invertible in the global affiliated algebra.
These hypotheses give (9)--(14); the cyclic reflection and the operator argument do not use freeness of \(A\) or \(B\).
This is a sufficient conditional statement, not an assertion that those hypotheses follow from torsion-freeness or from the vertex Atiyah conjectures.

For the free calibration, the decisive global input (5) is already established independently, so the proof is not circular.
For an unknown amalgam the first unsupported step of this route is identifying the abstract global universal localization with its actual division closure in \(U(G)\), together with the latter being a division ring.
Vertex universal localizations alone provide (9) and the map to \(U\); they do not supply (11) with a division target.
Declaring an abstract free field to be that target would not justify (13) for the actual \(U(G)\).
Likewise using SP25, Theorem 2.17, to obtain that localization by inserting the desired Tor vanishing would be circular.

For the original congruence double, [JZ19 already supplies the vertex division property](../ledger/Yin_L_A0001_v2.md#consequences-in-the-actual-regular-representation), with its actual complex-coefficient application checked in [R293](../audits/reviews/Yin_R_A0293_v1.md#congruence-vertex-source-applicability).
The required vertex universal-localization identifications and compatible actual global division/localization input are not supplied by that vertex result.
The later [analytic-double theorem](Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) separately establishes complex strong Atiyah for the entire actual double, hence its actual global division property by the standard torsion-free interface.
It does not establish injectivity of the abstract universal localization or the Tor equation required by the present localization argument.
The earlier centralizer certificate also fails there, as recorded in C370 v3.
Thus the present proof removes a real analytic comparison obstacle in the known free case but supplies no new all-matrix integrality coverage.
Further reuse of this localization chain on that double still requires the missing actual universal-localization input; enlarging the free calibration alone would not supply it.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:00 |
| status | open |
| reason | The complete unrestricted finite-rank intersection proof for the actual free calibration awaits independent inspection; no unknown-amalgam or new integrality coverage is adopted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full finite-rank vertex intersection and unique cyclic edge primitive for G=F(b,a,c), A=F(b,a), B=F(b,c), with no finite-coset restriction. |
| argument | [Argument](#argument) | Exact external inputs, actual localization maps, first-Tor vanishing, split coproduct resolution, full Hilbert reflection, operator translation, uniqueness, and explicit unknown-amalgam limitations. |

### Decision reviewed-unrestricted-intersection

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:18 |
| status | proved |
| reason | Independent full proof and source-applicability review verifies the unrestricted finite-rank intersection in the actual free calibration, including the first-Tor transfer and whole-Hilbert-space reflection; the explicit actual division-ring hypotheses remain indispensable for the conditional extension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full finite-rank vertex intersection and unique cyclic edge primitive in the specified actual free-group amalgam, without a finite-coset restriction. |
| argument | [Argument](#argument) | Whole actual localization chain, split coproduct resolution, first-Tor transfer, Hilbert reflection, operator translation, uniqueness, source limits and unknown-amalgam boundary. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0281_v1.md#full-finite-rank-intersection-in-the-actual-free-calibration) | Complete final statement and argument, including the explicit actual division-ring conditions, exact source interfaces and their retained proof-inspection limits. |

## Current assessment

[Selected decision](#decision-reviewed-unrestricted-intersection)

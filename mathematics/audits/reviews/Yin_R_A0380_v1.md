---
author: Yin
---

# Independent review of finite generation with vertex fractions in the other direction

## Vertex fractions

At 2026-12-13T05:25 UTC I independently reviewed for Yin the [working-tree candidate of 2026-12-13T05:20](../../claims/Yin_C_A0438_v1.md#decision-vertex-fractions).
I received the fixed candidate, review scope and human research objective as a separate agent outside proof development and repair.
I read no drafts, development discussion or proposer defenses.
I reconstructed the argument and reported my initial findings before reading the independent findings on its inputs.
I then checked the unchanged inputs and their applicability as described below.

The [argument](../../claims/Yin_C_A0438_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0438_v1.md#statement).
I found no unresolved mathematical dependency.

### Group actions and scalar presentation

An element of finite order fixes a vertex in each tree by taking the center of the finite subtree spanned by an orbit and using absence of inversions.
It therefore fixes a pair and is trivial.
A stabilizer of a new midpoint in the subdivision fixes both original endpoints.
Thus the pair stabilizers remain trivial, and \(H\) acts freely on the subdivided tree \(\mathcal T\), preserving its colors.
Local finiteness makes each stabilizer orbit of another vertex in the same tree finite.
This gives commensurability including the new stabilizers.

I checked the [graph ring argument of C407](../../claims/Yin_C_A0407_v1.md#the-graph-ring-before-adjoining-the-other-denominators) with [R349](Yin_R_A0349_v1.md#the-initial-graph-ring).
One can take the overgroup there equal to \(K\), using each coordinate in turn.
This gives the division ring \(D\), hereditary intermediate rings and the required vertex localizations without an exchanging element.
In [C436](../../claims/Yin_C_A0436_v1.md#the-two-rings-as-modules) I used [R378](Yin_R_A0378_v1.md#two-factors) for the ring and module assertions in this scope.
In particular [finite-index expansion](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) identifies \(B\) with \(R\otimes_{\mathbb CJ}D_J\) and with \(D_J\otimes_{\mathbb CJ}R\) for any finite-index subgroup of a second-tree vertex stabilizer.
The tensor and Tor tests in (1) are independent of this choice by restricting free resolutions and using the first identification.
The corresponding computation in the other direction gives \(\operatorname{Tor}_j^R(-,A)=0\) for \(j>1\) by heredity over \(\mathbb CH\).

I checked [C435](../../claims/Yin_C_A0435_v1.md#decision-reviewed-intrinsic-edges) with [R377](Yin_R_A0377_v1.md#intrinsic-edges).
Its converse uses precisely the finite presentation and embedding assumed here for \(P_0\).
At the lift at \(y\) the neighbor \(h_a^{-1}x\) is the right translate of \(x\) by \(h_a\).
Consequently the entry \(C_a h_a\) acts on the tensor factor by left multiplication by \(h_a\).
The freeness of \(H\) identifies arbitrary families of subspaces at its representatives with equivariant assignments.
Thus (2) uses one positive constant for this finite presentation, with any positive choice allowed for zero source.

### Successive socles

For \(Q=\mathbb CJ\), the map \(Q\otimes_Q D_J\to D_J\otimes_Q D_J\) is an isomorphism by multiplication and \(\operatorname{Tor}_1^Q(D_J,D_J)=0\).
The exact sequence for \(Q\subseteq D_J\) gives both vanishings for \(D_J/Q\).
The free action on \(\mathcal X\) gives heredity on both sides for these second-tree stabilizer group rings and their subgroup rings.
As in [C436](../../claims/Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module), the image of a map between objects satisfying both tests has zero tensor as a quotient and zero first Tor as a submodule.
The two exact sequences give both tests for its kernel and cokernel.
In particular a finite sum of simple subobjects inside such an ambient module is finitely presented.
The kernel of the sum map has zero tensor inside a finite direct sum and is finitely presented by the hereditary-ring finiteness observation.
Intersections with preceding finite sums likewise belong to the finite category, so adding a simple either changes nothing or gives a direct sum.

For a normal subgroup of finite index a simple object restricts to a semisimple object by C436.
Conversely a simple subobject after restriction has only finitely many translates.
Their sum is semisimple on restriction by the preceding calculation.
It descends as a finitely presented object by adding the coset action relations, and averaging a splitting over the cosets gives semisimplicity before restriction.
This proves equality of the socles after restriction, with the normal core giving the general case.
Arbitrary sums follow by exact filtered unions and a fixed free resolution for tensor and Tor.
The quotients still satisfy both tests, so the procedure iterates.
Projection of a simple into a summand has zero or simple image by the same kernel argument.
This proves compatibility with direct sums and gives (3) at every step.
A maximal independent family of simple subobjects spans each layer since a nonzero intersection with its sum already occurs with a finite subsum.

For exhaustion I checked the [construction following (5) in C436](../../claims/Yin_C_A0436_v1.md#the-module-preserved-by-the-exchange) on the right in one coordinate.
A finite list of representatives in \(D_J\) uses finitely many square inverse systems.
The columns from those systems modulo \(Q\) generate a subobject with zero tensor as a quotient of the finite sum of their cokernels and zero first Tor inside \(D_J/Q\).
The same kernel argument gives finite presentation.
Its finite length in \(\mathcal E_J\) places it in a finite step since each successive composition factor maps to zero or to a simple object modulo the preceding socle step.
Every element of \(B/R\) has finite coset support, so this exhausts even an infinite direct sum.

Left translation commutes with the right action of \(J\), and right translation transports the construction to a commensurable subgroup by conjugation.
Hence all steps are bimodules.
For each step, layer and tail the left \(H\)-action permutes the coset summands freely by \(H\cap kJk^{-1}=\{1\}\).
Transporting bases gives free left \(\mathbb CH\)-modules.
Thus tensoring by \(P_0\) over \(\mathbb CH\) preserves the required short exact sequences, proving (4).
The two tests for \(L,L_i,L/L_i\) follow by taking cokernels of the maps from a finite presentation of \(P\) tensored with the respective bimodules.

### Projections and the edge maps

For fixed \(y,b\) and arbitrary \(l\), expansion over \(V_y\cap lV_b l^{-1}\) gives
\[
 D_{V_y}l\,\mathbb CV_b\subseteq\mathbb CV_y l\,D_{V_b}.
\]
Expansion over the conjugate intersection gives the reverse inclusion.
The two direct sums for \(B\) therefore agree after grouping by double cosets.
When \(kb=y\), the double coset is \(V_y k=kV_b\).
The single projection in the left expansion then equals the corresponding projection in the right expansion, including its kernel.
Both preserve \(R\), and the right expansion preserves every filtration step by (3).
Thus the decomposition by the varying vertices \(b\) passes to the layer, with the indicated refinement over any finite-index \(J\le V_b\).

Fix an actual edge \((b,w)\) and take \(J=V_b\cap V_w\).
For \(kb=y\) the neighbor \(kw\) determines a unique \(h_a\) carrying it to a white representative.
For this source label only that incidence contributes at \(w\).
Conversely for \(lw=x\), the unique \(h\) carrying \(lb\) to a black representative gives \(k=hl\) and \(h_a=h^{-1}\).
Changing a representative on the right by \(J\) changes neither endpoint.
This proves the bijection (5) including labels with zero coefficient space.
Choosing the target lift \(h_a k\) gives \(C_a\) on the complex space and the identity on the common \(M_i(J)\).
Other choices act invertibly on the latter, leaving the family of subspaces in (6) unchanged.
Right translation by \(l\) sends each vertex to its translate by \(l^{-1}\) and conjugates the stabilizer, giving the equivariance required by [C437](../../claims/Yin_C_A0437_v1.md#statement).

### Transfer of strict expansion

For each finite black subassignment take the individual neighboring images and their sums on the white side, finite by C437.
Write \(I(T)\) for the intersection in (6) on either side.
The coefficient subspace in that intersection splits by choosing complex complements on the labels.
The kernel of projection to the complement within the finite assignment is therefore a finite semisimple subobject.
In particular \(f_J\) is increasing and bounded by the weight of the finite assignment.
The equalities for intersections and the inclusion \(I(T)+I(U)\subseteq I(T+U)\) give supermodularity by split additivity of the weight.
Only finitely many labels have nonzero complex factor because the presentation is finite and \(J\) has finite index in the relevant stabilizer.
Thus \(d_J\) is modular and strictly increasing under strict inclusions, and both functions have finite integer ranges.

For normal \(J\) right translation by the vertex stabilizer permutes the sublabels transitively within each full label.
It preserves the assignment and transports the intrinsic diagrams on \(\mathcal X\), preserving \(f_J\).
The greatest maximizer must therefore repeat one space on each such class.
On repeated families the intersection is exactly the restriction of the full intersection.
Both \(d_J\) and \(f_J\) scale by the index, the latter by (2) of C435.
This identifies the greatest maximizers in both directions.
For general \(J\) apply this twice to its normal core, once within the full stabilizer and once within \(J\).
Uniqueness gives equivariance at all full stabilizers.

At a fixed parameter let \(T,T'\) maximize on the two ends of the edge, with the greatest choice on each side.
Using the bijection (5), write \(a\) for the sum of the complex maps on paired labels.
Replacing \(T\) by \(T\cap a^{-1}T'\) and \(T'\) by \(T'+aT\) loses and gains the same complex dimension by the quotient isomorphism.
These operations commute with tensoring the paired labels by \(M_i(J)\), including when it is zero.
The edge map therefore induces an injection
\[
 \frac{I(T)}{I(T\cap a^{-1}T')}
       \ \longrightarrow\ \frac{I(T'+aT)}{I(T')},
\]
since it sends the given black subassignment into the white one.
The weight loss is at most the gain.
By [C437, (6)](../../claims/Yin_C_A0437_v1.md#maximizing-an-intersection-function) both replacements are maximizers, so \(aT\subseteq T'\).

At \(b=y,\ w=h_a^{-1}x,\ k=1\) this gives \(C_a U_y(s)\subseteq U'_x(s)\) for every incidence.
Each \(H\)-representative occurs at just one \(K\)-representative with one full label there.
Consequently (2) compares the sums of the full sizes with factor \(1+\varepsilon\) and no additional index factors.
Integrating the finitely many nonzero terms by (6) of C437 gives its strict weight bound (4).
The comparison is uniform across the layers because the scalar presentation is unchanged.

### Finite generation and the terminal step

I checked [C437](../../claims/Yin_C_A0437_v1.md#argument) with [R379](Yin_R_A0379_v1.md#neighboring-maps), including the clarified dual annihilator in the bound for single-vertex generators.
The coefficients on each layer are allowed to be infinite direct sums of simple objects, and all finite subassignments were tested above.
The cokernel of the neighboring map is \(L_i/L_{i-1}\) by right exactness.
Thus each such quotient has the injection and first Tor vanishing of (5) in C437.
For an extension the first Tor vanishes by the exact sequence and tensoring preserves the short exact sequence by the quotient's first Tor vanishing.
The two outer unit injections then force the middle one.
Filtered unions preserve these properties by exactness and a fixed free resolution of \(A\) on the left.
Apply this to \(L_j/L_i\) for \(j\ge i\) and then to their union \(L/L_i\).

The kernel of \(Z\to L/L_i\) is \(Z_i\), so the vanishing tests over \(V\) hold for \(Z_i\) and then for \(Z_i/Z_{i-1}\) by the cokernel property.
The embedding \(Z/Z_i\subseteq L/L_i\) gives zero first Tor with \(A\) by the tail calculation and the vanishing of second Tor for the cokernel.
Hence \(Z_i\otimes_R A\) embeds in the finitely presented \(Z\otimes_R A\).
Its tensor with \(D\) vanishes by associativity through \(B\) since \(Z_i\otimes_R B=0\).
The finiteness observation in C436 applies on the right over \(A\subseteq D\).
Thus \(Z_i\otimes_R A\) is finitely presented, and so is the cokernel giving \((Z_i/Z_{i-1})\otimes_R A\).
This supplies the last hypothesis of C437 for each submodule \(Z_i/Z_{i-1}\subseteq L_i/L_{i-1}\), giving finite generation over \(R\).

Finally the union exhausts \(Z\), so a finite generating set after extension lies in the image of one step.
Right exactness kills \((Z/Z_i)\otimes_R A\).
Naturality and the unit injection for \(L/L_i\) force \(Z/Z_i=0\).
Finitely many extensions now give finite generation of \(Z\) over \(R\).
This includes the zero module and the case \(B=R\).

### Sources and limits

I found the source coverage adequate.
For the external inputs I used the [recorded verification in R378](Yin_R_A0378_v1.md#finite-presentation-inside-induced-modules) of Schofield, arXiv:0708.0257v1, pp. 2 and 4, Theorem 2.4.
The category is full, exact abelian and extension closed over a two-sided hereditary ring, and its nonzero objects have projective dimension one because nonzero finite projectives survive extension.
The resulting length is in the indicated category.
I checked the source units for [Neeman and Ranicki, Corollary 3.27](../literature/NR01/Yin_U001.md#first-tor-vanishing) on multiplication and first self-Tor at square matrix localizations and for [bounded common multipliers](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) on the finite coset expansions.
I reused these inputs at their recorded scope without repeating the original external proofs.

No cocompactness, uniform bound on the height of \(Z\), or symmetry exchanging the factors is needed.
The conclusion is finite generation for the specified submodules under all of (1).
This review does not decide the [unrestricted Atiyah question](../../tasks/Yin_T_A0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Vertex fractions](#vertex-fractions) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Vertex fractions](#vertex-fractions) | [Statement](../../claims/Yin_C_A0438_v1.md#statement) | All stated actions, both stabilizers, every permitted induced module and every submodule satisfying (1). |
| [Vertex fractions](#vertex-fractions) | [Argument](../../claims/Yin_C_A0438_v1.md#argument) | Whole proof (1)–(6), successive socles, exhaustion, the two projections, both finite-index cases, strict expansion and stabilization using the tails. |
| [Vertex fractions](#vertex-fractions) | [Intrinsic edge spaces](../../claims/Yin_C_A0435_v1.md#decision-reviewed-intrinsic-edges) | The strict presentation on the subdivision and the positive additive weight under restriction and transport. |
| [Vertex fractions](#vertex-fractions) | [Two rings](../../claims/Yin_C_A0436_v1.md#the-two-rings-as-modules) | The two expansions, Tor bounds, hereditary rings, length categories, restriction, finite subobjects and finite presentation of submodules with zero tensor. |
| [Vertex fractions](#vertex-fractions) | [Neighboring maps](../../claims/Yin_C_A0437_v1.md#statement) | Comparison (6), the strict bound (4), its consequences (5) and finite generation for the successive quotients under the stated tests. |

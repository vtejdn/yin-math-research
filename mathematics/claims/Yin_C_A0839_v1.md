---
author: Yin
---

# Reduced graph laws, their cotangent maps and the scaling models

The use of graphs in [A0009](../tasks/Yin_T_A0009_v1.md#contract) requires a precise mixed trace rule.
The constituent laws on the vertices do not in general determine that rule.
A delegated researcher for Yin developed this verification on 20 December 2026 UTC.

We use the tracial version of the established fundamental von Neumann algebra construction of [Fima and Freslon, Section 6, Example 6.5 and Propositions 6.8–6.9](../literature/pdf/FF14--arxiv.pdf#page=34), and the matrix construction of [Ueda, Proposition 2.1](../audits/literature/Ued08/Yin_U001.md#ued08-u001).
We give the argument in the conventions needed here, including when the algebraic product itself is represented faithfully.

## Statement

Let a finite connected graph have finite von Neumann algebras with faithful normal tracial states at the vertices and edges.
Give each edge two normal unital trace-preserving embeddings, one at each endpoint.
After choosing a spanning tree identify the two copies along each tree edge.
For each remaining oriented edge adjoin a unitary carrying the terminal copy to the initial one by conjugation, using its inverse on the reverse orientation.
Use the algebraic presentation before von Neumann completion.

1. The specified vertex traces and zero trace on every positive-length reduced closed path determine a unique faithful tracial law on this presentation.
   Reduced means that at each immediate reversal in the path the intervening letter has conditional expectation zero onto the corresponding edge copy.
   The law has a bounded representation with the given normal vertex embeddings, is independent of the tree under the changes of coordinates below, and determines the singular laws, ranks, potentials and normal variations of matrices in the resulting algebra.
   It gives the canonical trace on a group graph with the usual edge inclusions and vertex group traces.
2. With trace-compatible bounded \(*\)-subalgebras, the construction gives the law on their actual image in the reduced graph, and derivations on an algebraic amalgam are given by the compatible vertex and stable-letter rules below.
   In general one must account for additional relations in that image.
   Neither faithfulness on every smaller algebraic amalgam nor determination of arbitrary joint laws from vertex traces holds.
3. In the regular group representations of \(\mathrm{BS}(1,2)\), \(\mathrm{BS}(m,2m)\) for \(m\ge1\), and
   \[
    G_{\rm sc}=\langle V,u\mid ubu^{-1}=b^2\rangle,\quad
    V=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),\quad b=I+3E_{12},
   \]
   all complex group-ring matrices have integral rank.
   Their omitted logarithms are finite and are limits of \(P(W_n)/n\) for all complex coefficients on the first two families and for algebraic coefficients on \(G_{\rm sc}\).
   Here \(W_n\) are the [full-output windows of C836](Yin_C_A0836_v1.md#the-ascending-algebra-and-the-two-windows) after unitary shifts in the height coordinate.
   The claims about complex integrality use existing group results as specified below.
   This calculation does not establish a general group permanence theorem.

## Argument

### Gluing the tracial data

For a common von Neumann subalgebra \(D\) of finite tracial von Neumann algebras \(N_1,N_2\), require agreement of the traces on \(D\).
The trace-preserving conditional expectation \(E_i:N_i\to D\) is uniquely characterized by
\(\tau_D(d^*E_i x)=\tau_i(d^*x)\) for every \(d\in D\).
Indeed the \(L^2\)-projection onto \(L^2(D)\) commutes with both \(D\) actions.
For \(0\le x\le K\) its image \(y\) has \(0\le \tau_D(d^*yd)\le K\tau_D(d^*d)\) for every \(d\).
Testing spectral projections of the selfadjoint \(L^2(D)\) element \(y\) gives \(0\le y\le K\).
The same argument on matrix levels gives complete positivity, and the trace pairing gives normality and faithfulness.

The canonical amalgamated law is specified by the vertex laws and zero expectation on nonempty alternating words with each letter in \(N_i^\circ=\ker E_i\).
This determines the joint law by repeatedly decomposing a letter into its expectation and centered part and multiplying neighboring letters in a common algebra.
Each decomposition that uses an expectation reduces the number of letters outside \(D\).
Consequently it determines all singular laws, ranks and potentials for bounded matrices over the product by taking moments of the Gram matrix.
The resulting GNS identification also transports the affiliated operations and the normal variations.

Here is a construction verifying positivity and faithfulness in the von Neumann coefficient case.
Use the algebraic direct sum of \(D\) and the spaces of alternating tensors
\[
           N_{i_1}^\circ\otimes_D\cdots\otimes_D N_{i_k}^\circ
                      \qquad(k\ge1,\ i_j\ne i_{j+1}).
\]
Distinct index sequences are orthogonal.
Starting from \(L^2(D)\) on the empty word, define the inner product recursively on each sequence by
\[
       \langle x\otimes\xi,y\otimes\eta\rangle
                 =\langle\xi,E_i(x^*y)\eta\rangle.
\]
We use the convention conjugate linear in the first entry.
The Gram matrix \(G=(E_i(x_j^*x_k))\) is positive, which gives positivity at the next length.
Left multiplication by \(d\in D\) has norm at most \(\|d\|\) by the same comparison with the Gram matrix having \(d^*d\) inserted.
The action is normal, first on elementary matrix coefficients by normality of \(E_i\) and the action on the shorter length, then by density on bounded increasing nets.

For definiteness, if \(\sum_j x_j\otimes\xi_j\) has norm zero, then \(G^{1/2}\xi=0\) on the column of shorter tensors.
The support \(e=s(G)\) belongs to the matrix algebra over \(D\) and \(e\xi=0\) by normality.
The row \(x=(x_j)\) satisfies \(x=xe\), since applying entrywise \(E_i\) to \((x(I-e))^*x(I-e)\) gives zero.
Balancing by the entries of \(e\) proves the algebraic tensor already zero, by induction on the shorter length.
Thus passage to the Hilbert completion loses no algebraic tensors.

For fixed \(i\), the entire space before completion is \(N_i\otimes_D\mathcal H_{\ne i}^{\rm alg}\), where the second factor consists of the empty word and words starting in the other vertex.
This follows by splitting \(N_i=D\oplus N_i^\circ\), with the same inner product.
Left multiplication by \(N_i\) is bounded by the preceding Gram argument, gives a \(*\)-representation and agrees on \(D\) for the two choices of \(i\).
The vector \(1\) realizes the prescribed moments.
Its state is tracial because moving one generator past a reduced centered word of length at least two leaves both traces zero, and lengths zero and one use the vertex traces and centering.
The algebraic free product is spanned by the reduced tensors and \(D\) by expansion, and applying to \(1\) reads these tensors back.
This proves faithfulness even on the algebraic free product of the von Neumann algebras.
The argument also works for vertex \(*\)-subalgebras containing all of \(D\), since the expectations take values there and the projections \(e\) used in balancing have entries in \(D\).
On the von Neumann closure faithfulness follows from cyclicity and the commuting right action given by the trace, and traciality extends by separate weak continuity on bounded sets.

### A loop and a graph

For two trace-preserving embeddings \(\theta_0,\theta_1:D\to N\), form
\[
      \mathcal L=M_2(N)*_{D\oplus D} M_2(D)
\]
with normalized matrix traces, using \(\operatorname{diag}(\theta_0(c),\theta_1(d))\) and \(\operatorname{diag}(c,d)\) on the two sides.
Write \(e_{ij},f_{ij}\) for the matrix units, with common diagonal \(p=e_{11}=f_{11}\) and \(1-p=e_{22}=f_{22}\).
In the \(p\) corner with twice the restricted trace, \(v=e_{12}f_{21}\) is unitary and
\[
                   v\theta_0(c)v^*=\theta_1(c)
\]
under the identification \(pM_2(N)p=N\).
The algebraic corner is exactly the presented HNN extension of \(N\).
Indeed \(f_{21}=e_{21}v\), \(f_{12}=v^*e_{12}\), and the matrix units and the first corner generate \(M_2(N)\), showing generation of the corner by \(N,v\).
Conversely in \(M_2\) of the presented algebra use the ordinary copy of \(M_2(N)\) and the entrywise \(\theta_0\) copy of \(M_2(D)\) conjugated by \(\operatorname{diag}(1,v)\), now writing \(v\) for the formal generator.
These maps agree on \(D\oplus D\) and give a left inverse on the corner.

For a word with signs \(+,-\) on consecutive stable letters, require that the intervening \(N\)-coefficient be centered over \(\theta_0(D)\).
For \(-,+\) use \(\theta_1(D)\).
Such words with at least one stable letter have expectation zero onto \(N\).
After substitution the letters \(f_{21},f_{12}\) are centered, and the intervening \(M_2(N)\) blocks are off diagonal for equal signs and centered in the indicated diagonal corner for opposite signs.
Decomposing the two outside \(M_2(N)\) blocks into centered and diagonal-expectation parts still leaves a nonempty alternating centered word after absorbing any end expectations.
Even multiplication at an endpoint by a further element of \(N\) preserves the vanishing, proving the expectation assertion.

For a finite connected graph of such algebras take a spanning tree, amalgamate along its edges and adjoin the remaining letters by this corner construction.
Use \(v_{\bar e}=v_e^*\) with \(v_e\) carrying the terminal copy of the edge algebra to the initial one by conjugation, and set tree letters to the identity.
A closed path word with positive length has expectation zero onto its initial vertex whenever every immediate return \(e,\bar e\) has intervening coefficient centered over the edge algebra at that vertex.
To prove this induct on the number of edges.
If there is a non-tree edge, remove the last such edge.
Between two opposite crossings of it there is a closed path in the smaller graph.
A nonempty such path has zero expectation onto its starting vertex by induction and hence onto the edge, while a length-zero path uses the given centering.
The HNN calculation applies, with arbitrary outside coefficients in the smaller graph.
If the graph is a tree, split at the last amalgamated edge.
The successive excursions between crossings are centered over that edge for the same reason.
The first and last outside coefficients are in the initial component.
Expanding these two coefficients into centered and edge parts gives alternating centered words still containing a centered excursion in the other component.
This proves vanishing even against an arbitrary element of the initial component.
Words avoiding the last edge use the smaller graph directly.

Every monomial is a closed path word after inserting tree paths, since the tree letters are identities.
The reduced rule determines the trace uniquely by expanding a coefficient at a return and shortening by two edges on its expectation part.
It also shows independence of the tree up to a change of generators.
In the first presentation let \(w_x\) be the product of letters from a fixed root to \(x\) along the second tree.
Send the second copy of vertex \(x\) to the first conjugated by \(w_x\), and its letter for \(e:x\to y\) to \(w_x v_e w_y^*\).
The tree relations and edge conjugations hold, and closed path products telescope up to conjugation, preserving the trace.
Faithfulness gives injectivity.
The letters on the first tree recover \(w_x w_y^*\) for neighboring vertices, hence all \(w_x\) starting from the root, proving surjectivity.
For group algebras the reduced rule recovers the group trace.
An edge expectation on a group element keeps precisely the elements in the corresponding subgroup by the trace pairing.
Any word therefore shortens by group relations to a vertex element or a positive-length reduced path.
The latter cannot be the identity since its trace in this representation is zero.

### Necessary qualifications and differential maps

For tracial \(*\)-subalgebras, pass to their von Neumann closures with the common closure of the edge algebra and take the actual image of the algebraic product in the reduced realization.
Faithfulness on the original algebraic product requires verification if the common algebra is smaller than its closure.
For instance let both vertices be \(\mathbb C[x]\) with Lebesgue law on \([0,1]\), amalgamating over \(\mathbb C[x^2,x^3]\).
The element \(x_1-x_2\) is nonzero algebraically, as seen by sending \(x_1\) to a nonzero square-zero matrix and \(x_2\) to zero in an algebra homomorphism forgetting the involution.
Every bounded \(*\)-representation identifies them by uniqueness of the selfadjoint real cube root.
In this example even a faithful bounded realization of the entire algebraic product is impossible.

Nor do the vertex traces force reduced moments.
On the free group algebra of \(a,b\), mix the group trace with weight \(1-t\) and the pullback of Haar trace under \(a,b\mapsto z\) with weight \(t\), \(0\le t<1\).
These are faithful traces by the first component and have identical Haar marginals.
The nullity of \(a-b\) is \(t\), since \(a^{-1}b\) has Haar distribution in the group trace.
The omitted logarithm of \(e(a-b)\), with \(e=\exp(1)\), is \(1-t\), by the integral of \(\log|1-z|\) on the circle.
The latter integral is zero by \(|1-e^{i\theta}|=2|\sin(\theta/2)|\) and the double-angle identity integrated over \([0,\pi/2]\), with finite endpoint logarithms.
The same example on the two-torus, mixing product Haar law with diagonal Haar law, has commuting \(a,b\), so even a Haar implementer of \(\alpha=\mathrm{id}\) does not force the canonical cyclic law.

The full family of regularized affine logarithms detects the missing trace condition, using the [coefficient calculation of C832](Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil).
Indeed with \(x_0=1\), expansion for large \(\epsilon\) recovers \(\mathrm t((L^*L)^k)\) for any affine pencil \(L\) and \(k\ge1\).
Use \(k\)-by-\(k\) cyclic indices and
\[
       L=\sum_{h=1}^k
              (\lambda_h E_{hh} x_{i_h}+\mu_h E_{h,h+1} x_{j_h}).
\]
The coefficient of \(\prod_h\overline{\lambda_h}\mu_h\) in this moment is
\(k\tau(x_{i_1}^*x_{j_1}\cdots x_{i_k}^*x_{j_k})\), since the cyclic matrix units force precisely the cyclic order and its rotations.
The parameters and their conjugates are independent polynomial coordinates after complexifying the real coordinates.
Inserting \(x_0\)'s gives every word.
Thus agreement with the canonical regularized laws is equivalent to agreement with all the mixed trace rules, and the graph construction also commutes with isomorphisms of the marked vertex and edge data.

Finally, on the algebraic amalgam, derivations into any given bimodule are exactly pairs of vertex derivations agreeing on the edge.
For the HNN presentation their data are a vertex derivation \(\partial\) and a value \(h=\partial v\) satisfying
\[
 h\theta_0(c)+v\partial\theta_0(c)
       =(\partial\theta_1(c))v+\theta_1(c)h\qquad(c\in D).
\]
Use \(\partial(v^{-1})=-v^{-1}hv^{-1}\).
The ascending case uses \(\theta_0=\mathrm{id},\theta_1=\alpha\).
Necessity follows by differentiation and sufficiency follows by extending on words with the Leibniz rule, which kills the generating relations and hence their ideal.
Equivalently these formulas represent the maps from the universal cotangent bimodule into the given bimodule.
On a further quotient one must also annihilate the kernel of the quotient map.
No automatic extension of all vertex derivations, or identification of all rational stalks by an unqualified free product, follows.

### Applying the comparison to the scaling groups

Write \(P\) for the integral of the logarithm on strictly positive singular values in summed matrix trace.
The formula numbers in this section refer to [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows).
On \(\mathrm{BS}(1,2)\) use \(B=\mathbb C[b^{\pm1}]\) and \(\alpha(b)=b^2\).
The group trace is canonical by the height homomorphism, and \(b\) has infinite order, for instance in the action by a translation and a dilation of the real line.
For a matrix over \(B\), its rank is the generic matrix rank on the circle, since a nonzero maximal minor vanishes only at finitely many points.
The product of its positive singular values almost everywhere dominates the modulus of that minor, by the exterior power norm.
The logarithm of this modulus is integrable by factorization of a Laurent polynomial and local integrability of the logarithm at a root.
The zero matrix has omitted logarithm zero.
Thus (2), (6) and (7) give integer ranks and finite omitted logarithms for all complex matrices over the group, with the direct unregularized limit \(P(W_n)/n\).
The conjugates \(u^{-j}bu^j\) in the ascending algebra square to their predecessors by the relation itself.
Formula (1) never requires a prior choice of measurable square roots.

For \(\mathrm{BS}(m,2m)=\langle a,u\mid ua^m u^{-1}=a^{2m}\rangle\), \(m\ge1\), one still has integer ranks and finite omitted logarithms for all complex group-ring matrices by [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms).
Here is a verification of local indicability for that use.
Act on the real line by \(a:x\mapsto x+1\) and \(u:x\mapsto 2x\).
On any nontrivial finitely generated subgroup the slope exponent gives a cyclic quotient if nonzero.
If all slopes are one, a nonzero translation image is a finitely generated subgroup of \(\mathbb Z[1/2]\), hence infinite cyclic.
The kernel of the affine action acts freely on the tree with vertices \(g\langle a\rangle\) and directed edges \(g\langle a^{2m}\rangle\) from \(g\langle a\rangle\) to \(gu\langle a\rangle\).
Indeed the incidence is well defined by the relation, the graph is connected by generation, and a nonbacktracking circuit would give a reduced HNN word of positive stable-letter length in the vertex group, excluded by the reduced moment rule above.
At a reversal, backtracking is exactly membership of the intervening vertex element in the indicated incident subgroup.
Vertex stabilizers are conjugate cyclic groups on which the affine action is injective.
A nontrivial subgroup of this kernel therefore has a nonzero homomorphism to \(\mathbb Z\).
In detail the oriented action has no inversions, the quotient graph has unique path lifting from a fixed vertex by freeness at vertices, and reduced loops at its image correspond to group elements by the endpoints of the lifts.
A nontrivial reduced loop implies an edge outside a spanning tree, and signed traversals of that edge define a surjection by using the tree paths to close the edge.
This proves the required local indicability.
The division-ring conclusion of C513 gives integer ranks by elimination over the actual division closure, preserving affiliated matrix rank.

For \(G_{\rm sc}=\langle V,u\mid ubu^{-1}=b^2\rangle\) with \(V=\Gamma(3)\le\mathrm{SL}_3(\mathbb Z)\) and \(b=I+3E_{12}\), use [C382 v9, Scaling](Yin_C_A0382_v9.md#scaling) and its [reviewed graph theorem](Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel) for integer complex ranks.
The stable letter of that source and of [L88 v2](../ledger/Yin_L_A0088_v2.md#soficity) is \(u^{-1}\).
The latter supplies soficity with [the stated independent check](../audits/reviews/Yin_R_A0313_v2.md#positive-comparison-finding).
For the additional equality \(D_V\cap L^0(\mathcal N(\langle b\rangle))=\mathbb C(b)\) for the affiliated division closure of \(\mathbb C V\), [C454](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) applies at \(V\) and \(\langle b\rangle\), since the latter is torsion-free abelian and the congruence reductions separate \(V\).
That equality is unnecessary for the present window limits.

For algebraic group-ring matrices on this sofic group, the \(j=1\) bound of [C347 v1](Yin_C_A0347_v1.md#logarithmic-tails-for-roots-of-all-powers) gives finite omitted logarithms, padding rectangles by zeros.
One can also see exactly the needed bound directly from the definition of soficity.
Approximate the finitely many group words by permutations on \(h\) points, multiplicative and separating on increasing finite sets up to proportions tending to zero.
Thus every fixed word trace converges to the group trace, and the Gram spectral laws converge weakly after division by \(h\), by the uniform operator norm bound.
After clearing a fixed common denominator the Gram matrices have algebraic integer entries in one fixed Galois number field.
The product of their positive eigenvalues, with empty product one, is up to sign the lowest nonzero coefficient of the characteristic polynomial.
In every field embedding each conjugate Gram matrix has uniformly bounded norm by the sums of the absolute values of its finitely many formal coefficients, with no need for the embedding to preserve adjoints.
Its characteristic coefficients are bounded by \(\exp(O(h))\) by the elementary symmetric polynomial formula.
The field norm of the chosen nonzero algebraic integer is a nonzero integer, giving the lower bound \(\exp(-O(h))\) before embedding.
Taking square roots and undoing the denominator therefore gives a uniform lower bound for the normalized omitted logarithms.
For \(0<c<1\), the continuous majorant of the omitted logarithm that equals \(\log s\) on \(s\ge c\) and \(s\log(c)/c\) on \(0\le s<c\) decreases to it as \(c\downarrow0\).
Pass the lower bound to the limit at fixed \(c\) and then decrease \(c\) to zero.

In the last two groups the law is the canonical cyclic one over the kernel of the height homomorphism taking \(u\) to one and the vertex to zero.
Every group element has a unique expression as a kernel element times a power of \(u\) by that homomorphism.
The matrices \(T_n,W_n\) have coefficients in this kernel, and their traces agree with the group traces by inclusion.
Hence the rank grid and the stated coefficient-field determinant bounds hold for the windows themselves, and (6) applies.
In \(G_{\rm sc}\) conjugation by \(u\) does not map all of \(V\) into \(V\).
For example \(x=I+3E_{13}\) lies outside \(\langle b\rangle\), so \(uxu^{-1}\) is reduced and has zero expectation onto the vertex.
At that vertex the separate HNN calculation above uses the two cyclic incidences.
The present comparison identifies the selected tracial law and the finite-section limits.
It gives no automatic integrality on arbitrary tracial amalgams or arbitrary torsion-free groups, and uses no assertion of determinant class for transcendental coefficients on \(G_{\rm sc}\).

## Current assessment

[Selected decision](#decision-reviewed-reduced-graph-law)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:55 |
| status | open |
| reason | The graph construction, the limits on algebraic subalgebras and the precise group applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduced tracial graph construction, faithfulness, derivations and the three scaling applications. |
| argument | [Argument](#argument) | Centered tensors, HNN corner and spanning tree changes, counterexamples and the group window comparisons. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Windows for ascending and cyclic groups, integer stabilization and finiteness of the upper sections. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division ring and logarithms on locally indicable groups. |
| dependency | [C382 v9](Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel) | Complex integral rank for the indicated scaling HNN extension. |
| dependency | [L88 v2](../ledger/Yin_L_A0088_v2.md#soficity) | Soficity of this congruence-vertex example with the [independent verification in R313 v2](../audits/reviews/Yin_R_A0313_v2.md#positive-comparison-finding). |
| dependency | [C454](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Intersection with the cyclic affiliated field at the congruence vertex. |
| support | [C347](Yin_C_A0347_v1.md#logarithmic-tails-for-roots-of-all-powers) | Algebraic determinant bound at the first power, proved here by permutations and norms in a number field. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Marked tracial law from affine data. |
| support | [Ued08](../audits/literature/Ued08/Yin_U001.md#ued08-u001) | HNN matrix realization of Proposition 2.1, checked here for the orientation of the two incidences. |
| support | [FF14](../literature/pdf/FF14--arxiv.pdf#page=35) | Propositions 6.8–6.9, the reduced graph law and construction by edge steps. |

### Decision reviewed-reduced-graph-law

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:02 |
| status | proved |
| reason | The reduced path calculation fixes the tracial law and transports the spectral operations. The two counterexamples delimit the algebraic claim. R793 checks the input hypotheses and the distinct coefficient fields in the scaling applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduced tracial graph construction, faithfulness, derivations and the three scaling applications. |
| argument | [Argument](#argument) | Centered tensors, HNN corner and spanning tree changes, counterexamples and the group window comparisons. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Windows for ascending and cyclic groups, integer stabilization and finiteness of the upper sections. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division ring and logarithms on locally indicable groups. |
| dependency | [C382 v9](Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel) | Complex integral rank for the indicated scaling HNN extension. |
| dependency | [L88 v2](../ledger/Yin_L_A0088_v2.md#soficity) | Soficity of this congruence-vertex example with the [independent verification in R313 v2](../audits/reviews/Yin_R_A0313_v2.md#positive-comparison-finding). |
| dependency | [C454](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Intersection with the cyclic affiliated field at the congruence vertex. |
| support | [C347](Yin_C_A0347_v1.md#logarithmic-tails-for-roots-of-all-powers) | Algebraic determinant bound at the first power, proved here by permutations and norms in a number field. |
| support | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Marked tracial law from affine data. |
| support | [Ued08](../audits/literature/Ued08/Yin_U001.md#ued08-u001) | HNN matrix realization of Proposition 2.1, checked here for the orientation of the two incidences. |
| support | [FF14](../literature/pdf/FF14--arxiv.pdf#page=35) | Propositions 6.8–6.9, the reduced graph law and construction by edge steps. |
| review | [R793](../audits/reviews/Yin_R_A0793_v1.md#finding) | Independent full check of the graph and cotangent assertions and the rank and determinant-class applications. |

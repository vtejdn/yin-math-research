---
author: Yin
---

# Diffuse hyperbolic groups with stable finiteness on every power and a negative integral logarithm

On 16 December 2026 UTC I tested the [line systems of C754](Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection) for the [diffuse case of A0008](../strategies/Yin_S_A0046.md#the-size-of-the-rank-loss).
Large girth is useful for the curvature and length argument of Mghirbi and Douglas.
The degree argument giving a free kernel requires just three coordinates of the points.
We keep them and use the higher coefficients of a polynomial matrix to prevent short cycles.
This also gives examples for all primes in one finite presentation by [S47](../strategies/Yin_S_A0047.md#the-two-kernels-and-the-common-presentation).

## Statement

For every prime \(p\) there is a finitely presented torsion-free **word-hyperbolic diffuse** group \(H_p\) with the following simultaneous properties.

1. \(H_p\) has a free normal subgroup with quotient isomorphic to a subgroup of \(\mathrm{GL}_4(\mathbb F_q[T])\) separated by finite \(p\)-group quotients, for a specified \(q=p^a\).
   For every associative unital stably finite ring \(R\), the ordinary group ring over \(R\) of **any finite mixed product** of these groups, with repetitions, is stably finite.
   Over every field such group rings are domains with only trivial units.
2. There are \(n>16m\) elements \(h_i\) of infinite order such that \(\operatorname{diag}(1-h_i)\) factors through \(m\) columns over \(\mathbb F_q H_p\).
   The ratio \(m/n\) can be taken arbitrarily small at the given prime by choosing the parameters before constructing \(H_p\).
   No group algebra of \(H_p\) over a field of characteristic \(p\) embeds in a division ring.
   There is an injective \(A\in M_{a(m+n)}(\mathbb Z H_p)\) with
   \[
                       \mathcal P_{H_p}(A)=-a(n-m)\log p.           \tag{1}
   \]
3. A finitely presented diffuse group \(W_p\) retracting onto \(H_p\) with left-orderable kernel has the same stable finiteness, domain and unit conclusions of part 1, including mixed products.
   It has an integral matrix \(S\) of size \(h=2an\) satisfying
   \[
                     S\equiv I_h\bmod p,\qquad
                     \operatorname{rk}_{W_p}S<3h/4.                 \tag{2}
   \]
   No hyperbolicity of this extension is asserted.

Furthermore there is a **single two-generated finitely presented diffuse** group \(P\) such that

* for every field \(k\) and every \(j\ge1\), the group ring \(k[P^j]\) is a stably finite domain with only trivial units, and for each field of positive characteristic it admits no embedding in a division ring,
* for every integer \(r>1\) and every \(\epsilon>0\) there are \(h\ge1\) and \(S\in M_h(\mathbb ZP)\) with
  \[
                   S\equiv I_h\bmod r,\qquad
                   0<\operatorname{rk}_P S<\epsilon h,              \tag{3}
  \]
* every rational noninteger occurs as an eigenvalue of integral selfadjoint matrices with spectral mass divided by matrix size arbitrarily close to one,
* \(P\) contains copies of all the \(W_p\), belongs to the [class of C747](Yin_C_A0747_v1.md#statement) and satisfies the low-degree \(K\)-group conclusion of [C750](Yin_C_A0750_v1.md#statement) for every subgroup of each of its finite powers.

In particular \(P\) satisfies \(\mathrm{SF}_+^\infty\), fails \(D\) and fails \(\mathrm{EF}_p\) for every prime.
Use the [conventions of A0008](../tasks/Yin_T_A0008_v2.md#original-question), including left convolution, canonical trace summed on matrix diagonals and zero omitted in \(\mathcal P\).
Diffuseness means that every finite subset of size at least two has at least two extremal points for left multiplication.
All groups claimed diffuse here are torsion-free.
The construction uses a different incidence system from that of the bases in C743.
This argument gives no decision on the stable finiteness of those earlier groups, on left orderability of the groups constructed here, on hyperlinearity, or on individual divergence in [A0006](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).

## A regular incidence system of large girth

Put \(b=50\), \(d=4b=200\) and use a field \(k=\mathbb F_q\) with
\[
              q=p^a\ge32(8d)^d,\qquad s=\lfloor q/(4d)\rfloor .
\]
The following choice is uniform in \(p\).
Use the least allowed exponent unless a larger one is specified and choose a field and its ordering as in [C753](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks).
Identify the point set \(Z=k^d\) with the matrices
\[
         z=I_2+U Z_1+\cdots+U^b Z_b,\qquad
                     Z_j\in M_2(k),\quad U^{b+1}=0 .
\]
These form a multiplicative group.
Use for the first three affine coordinates
\[
                 \pi(z)=((Z_1)_{12},-(Z_1)_{11},-(Z_1)_{21})
\]
and take the remaining entries in a fixed order.
With \(N_t=\binom{1}{t}(-t,1)\) as in C753, use as lines of color \(t\in k\) the left cosets
\[
                   \{z(I_2+cU N_t):c\in k\}.                      \tag{4}
\]
They partition \(Z\), since \(N_t^2=0\) and these right multipliers form an additive copy of \(k\).
The coordinates vary affinely with \(c\), and their first three increments are exactly \(c(1,t,t^2)\).
The indeterminate \(U\) is used only for the finite geometry.
The four-dimensional labels of C754 still use the **untruncated** variable \(T\).

The bipartite graph of all points and lines has girth greater than \(100\).
Otherwise a simple cycle of length \(2j\le100\) gives
\[
              \prod_{\nu=1}^j(I_2+c_\nu U N_{t_\nu})=I_2,
                          \qquad c_\nu\ne0 .
\]
Consecutive colors must differ, since the incident line of a given color is unique at each point.
The coefficient of \(U^j\) in the product equals
\[
      \left(\prod_{\nu=1}^j c_\nu\right)
      \left(\prod_{\nu=1}^{j-1}(t_{\nu+1}-t_\nu)\right)
                        \binom{1}{t_1}(-t_j,1).
\]
It is nonzero and \(j\le b\), a contradiction.
This proof includes characteristic two.

Use the grid of the first \(s\) elements in each coordinate and the omissions in [C754 (4)](Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection).
The punctured incidence graph still has girth greater than \(100\).
With \(m=q^d\), \(n=q s^d\), we have \(2d(s-1)<q-1\) and
\[
             \frac{n}{m}=q(s/q)^d\ge q/(8d)^d\ge32 .
\]
Here \(s\ge q/(8d)\) since \(q\ge8d\).
Apply the [finite complex construction](Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) and [the matrix calculation there](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines).
Write \(H_p\) for the resulting fundamental group and \(W_p\) for the extension in C754.
This already gives the free normal subgroup, stable finiteness on powers, the division obstruction, (1) and the upper bound \(a(n+8m)<3(2an)/4\) for (2).
It remains to check the metric and group properties.

## The metric argument for the new links

We spell out the change of incidence pattern in [Mghirbi and Douglas, arXiv v1, Section 5](../literature/pdf/MD26b.pdf#page=12).
The \(x\)-edges of a line now form a matching.
Each apex \(O_z\) gives one block.
There is no need to divide the incidences at a point into smaller blocks.
The argument below applies also when no faces at all are omitted in (4) of C754.

At an apex the link is a subgraph of a simple complete bipartite graph, since the two tips determine the color and hence the line at that point.
At \(V_u\) the vertices of the link are the \(l_{z,u}\) and \(x_{i,u}\), with edges exactly the retained incidences of \(z\) and \(i\).
At \(W_v\) the same holds with \(r_{z,v}\) and \(x_{i,v-t}\) for lines of color \(t\).
Give the faces hyperbolic right isosceles metrics of curvature \(-1\), legs of length three meeting at the apex.
Denote by \(a_*\) the hypotenuse length, by \(\theta\) the tip angle, and by \(h_*\) the altitude from the apex.
An unused hypotenuse would have length \(a_*\).
By [formula (5.1) there](../literature/pdf/MD26b.pdf#page=13), \(\theta>1/12\).
Thus the apex links have circuits of length at least \(4(\pi/2)\), and a circuit at a tip has length greater than \(100\theta>2\pi\).
Here and below circuits in the link condition can be taken to be simple.
Interior points of edges have links given by semicircles joining the two tangent directions, and face interiors have circular links.
The closures of the faces are embedded, so one can also subdivide by flags with straight geodesic sides, keeping the angular links up to subdivision.
The link condition, Cartan–Hadamard and the proper cocompact deck action apply as in the [proof of Lemma 5.1](../literature/pdf/MD26b.pdf#page=13).
There are finitely many shapes with locally finite lifts.
The universal cover is proper CAT\((-1)\) and the group is torsion-free and word-hyperbolic.

We give the length check in order to justify the use of diffuseness for these particular links.
Use the constants
\[
  \eta=\pi/4-\arctan\big(\tanh(3/2)/\sinh h_*\big),\qquad
  \epsilon_*=2\operatorname{arsinh}(\sinh h_*\sin\eta)
\]
of [formulas (5.5)–(5.6)](../literature/pdf/MD26b.pdf#page=14).
They concern just a single triangle and satisfy \(h_*>3/4\), \(\eta>0\), \(\epsilon_*>79/1000\), hence \(6/\epsilon_*<100\).
Suppose an essential loop has length less than three.
As in [Proposition 5.5](../literature/pdf/MD26b.pdf#page=15), we may use a finite concatenation of cell segments by joining a lift to its nontrivial translate in the polyhedral metric.
The open star of a tip contains its open ball of radius three.
Indeed, distance in each face to the tip agrees on shared sides, is 1-Lipschitz up to first exit and is at least three on the opposite side.
The same first-exit estimate holds along incident edges.
If our loop met a ball of radius \(3/2\) about a tip, the shorter arcs from that point would put the entire loop in the contractible star.
At a crossing of an \(x\)-edge the signed distance \(s_*\) from its midpoint therefore satisfies
\[
                |s_*|\le a_*/2-3/2\le3/2
\]
since the path via the apex has length six.

With the tips deleted each block, including its open hypotenuses, contracts radially to its apex.
Different blocks meet only on the open hypotenuses.
Combine consecutive passages in the same block.
If a passage returns to the same edge, replace it within the block by the segment on that edge and absorb the segment into a neighboring passage.
It stays within the stated midpoint interval and cannot be longer, since the edge segment lifts to a geodesic.
The replacement preserves the homotopy class by contractibility.
A loop in one block or one open edge contracts.
Consequently the finite cyclic list reduces to passages between distinct hypotenuses, with consecutive blocks distinct.

For one passage use a lift of the block.
The direction from the apex to a crossing has angular deviation from the midpoint direction with tangent \(\tanh|s_*|/\sinh h_*\).
It is therefore at least \(\eta\) from either endpoint of the corresponding edge in the link.
The directions for distinct hypotenuses are on distinct link edges and the angle between them is at least \(2\eta\).
Both radii are at least \(h_*\).
The CAT\((-1)\) hinge comparison gives distance with hyperbolic cosine at least
\(1+2\sinh^2 h_*\sin^2\eta\), hence length at least \(\epsilon_*\).

If both crossing edges have the **same line**, their two link edges have disjoint endpoints.
Indeed the row indices are different and adding the common color gives different column indices as well.
Such a passage has length at least \(2h_*\).
For angular distance at least \(\pi\) the radial segments concatenate to a geodesic.
For distance less than \(\pi\) a shortest link path uses exactly one intervening whole edge, since two cost \(\pi\).
Develop the three successive sectors in the hyperbolic plane.
The midpoint directions differ by \(\pi/4+\pi/2+\pi/4=\pi\), so the two supporting geodesics have a common perpendicular of length \(2h_*\).
The developed angle is the actual angle, giving the bound by hinge comparison.

With \(k_*\) passages, the cyclic list of blocks and intervening line labels is a closed incidence walk of length \(2k_*<6/\epsilon_*<100\).
Its image is a finite tree with an edge.
A line leaf would repeat a block consecutively.
At each of at least two block leaves the passage uses different edges of the same line.
Their combined length is at least \(4h_*>3\), impossible.
Thus every nontrivial translation length is at least three.
The action is free, so [the midpoint criterion, Lemma 5.4](../literature/pdf/MD26b.pdf#page=14), with threshold \(\operatorname{arcosh}3<3\), gives diffuseness.

## Simultaneous tests

For stably finite \(R\), [C754](Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) gives stability of \(R[H_p]\), and [C740](Yin_C_A0740_v1.md#statement) gives it for \(R[W_p]\).
An induction on a finite list takes the preceding group ring as the new coefficient ring.
This proves the assertion for arbitrary mixed products of both kinds of factors.
The retraction, left-orderable kernel, finite presentation and diffuseness of \(W_p\) follow from C740.
The diffuse property passes to direct products, by first finding extremal points in the projection and then in its fibers.
For a singleton projection one uses only the fiber.
The [two extremal points argument of C743](Yin_C_A0743_v1.md#the-base-matrix) gives the assertions about domains and units.

Each \(H_p\) belongs to \(\mathcal C\) by [C747, hyperbolic case](Yin_C_A0747_v1.md#extension-examples).
The kernel in [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) is a free product of groups \(B_* *F_2\), with \(B_*\) the full triangle lift treated in the [coefficient calculation of C750](Yin_C_A0750_v1.md#the-coefficient-calculation-for-the-triangle-lift).
Hence \(W_p\in\mathcal C\) by closure under free products and extensions.
Use \(G=\bigoplus_p W_p\), the restricted product, which is diffuse and in \(\mathcal C\) by finite products and directed unions.
It has a countably generated recursive presentation.
Indeed (4), the grid and the finite spanning tree are computed from finite data at the least allowed exponent, and the extra actions in C740 use a single prescribed generator and degree on each cyclic subgroup.
One can enumerate these finite presentations and the commutators between distinct factors.
All powers \(k[G^j]\) are stably finite over every field \(k\) by the mixed product conclusion applied to the finitely many factors meeting the supports of a proposed inverse pair.

Apply the **embedding assertion** in [C750](Yin_C_A0750_v1.md#statement) to this \(G\).
Its group \(P\) is two-generated, finitely presented, diffuse and in \(\mathcal C\).
The vanishing hypothesis there holds, so \(k[P^j]\) is stably finite for all \(j\ge1\) and every field of positive characteristic.
For characteristic zero a hypothetical failure would use finitely many coefficients and hence a finitely generated field over \(\mathbb Q\).
It embeds into \(\mathbb C\) by mapping a finite transcendence basis to algebraically independent complex numbers and extending over the remaining finite algebraic extension.
For such a choice at each step the algebraic closure of the previous countable field in \(\mathbb C\) is countable.
Complex left convolution is faithful and lies in a finite matrix von Neumann algebra.
There \(XY=I\) makes \(Y\) injective with closed range, and its polar partial isometry has initial projection \(I\) and final projection of the same trace, hence \(I\).
It follows that \(YX=I\).
Diffuseness gives the domain and unit assertions as above.
The subgroups of \(P^j\) belong to \(\mathcal C\), so [C747](Yin_C_A0747_v1.md#statement) gives the stated low-degree conclusions as in C750.
For each prime \(p\) the copy of \(H_p\) in \(P^j\) prevents a division ring embedding at that prime, and the copy in \(P\) gives (1) with the same logarithm by cosets.

Finally \(P\) contains \(G^{(\aleph_0)}\), so we can use independently commuting copies of each \(W_p\).
For \(p^e\) exactly dividing \(r\), multiply the matrix \(I+pT_p\) of (2) by the geometric sum through power \(e-1\) of \(-pT_p\).
The product is \(I-(-pT_p)^e\), congruent to the identity modulo \(p^e\) with rank fraction at most \(3/4\).
Take the external tensor product on \(j\) distinct copies to get rank fraction at most \((3/4)^j\), using the product of the range projections.
Pad by identities for the other primes, take Chinese remainder coefficients equal to one at the selected prime power and zero at all others, and add, as in [C745](Yin_C_A0745_v1.md#integral-lifts-on-the-resulting-groups).
Ranks are preserved on subgroups and subadditive.
The resulting rank fraction is bounded by the number of primes dividing \(r\) times \((3/4)^j\), which proves the strict upper bound in (3) for large \(j\).
Its positivity follows from faithfulness and the congruence.
For a noninteger \(a'/r\) the integral selfadjoint matrix \(a'(I-S^*S)/r\) has this eigenvalue on the kernel of \(S\).
Taking \(\epsilon\) arbitrarily small gives the asserted spectral mass.
At \(r=p\) the inverse required for \(\mathrm{EF}_p\) cannot exist because of this kernel.

## Source checks and limits

For the length and curvature argument I compared [MD26b v1, pp. 12–16](../literature/pdf/MD26b.pdf#page=12) with the new links, including the numerical margins and the hypotheses of Lemma 5.4.
I use the general geometric results invoked in the proof of Lemma 5.1 at exactly the finite polyhedral scope used there, and Lemma 5.4 at statement level, with the [existing source check](../audits/literature/MD26b/Yin_U002.md#free-line-entries-and-diffuseness).
This is not a new audit of the general link theorem or the four-point inequality.
The matching and the finite group of truncated matrices supply the incidence pattern here.
The omission and coefficient calculations use the project proofs cited above.
The conclusions concern examples built from these particular line systems.
In particular the test for the mixed products of the previous bases in the second part of C750 remains separate.

## Current assessment

[Selected decision](#decision-reviewed-hyperbolic-examples)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T06:03 |
| status | open |
| reason | Check the high-girth regular line system, the use of links and metric lengths for the matching, and the hypotheses of the embedding and coefficient results with the new input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts including mixed products, the single group with all primes, spectral mass, and scope limitations. |
| statement | [Full links](#the-metric-argument-for-the-new-links) | Hyperbolicity and diffuseness also when all faces are retained. |
| argument | [Lines](#a-regular-incidence-system-of-large-girth) | Affineness, projection, absence of short cycles, effective choices and the two size thresholds. |
| argument | [Geometry](#the-metric-argument-for-the-new-links) | The actual links, blocks, matching, lengths and criterion. |
| argument | [Tests](#simultaneous-tests) | Mixed products with arbitrary stably finite coefficients, assembly class, single embedding, all fields, and congruences. |
| dependency | [C753](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Effective field choice. |
| dependency | [C754 lines](Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection) | The line hypotheses and group presentation. |
| dependency | [C754 complex](Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Free kernel and stable finiteness by the labeling. |
| dependency | [C754 matrices](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Actual identity, logarithm, division obstruction, retraction, sizes and rank bounds. |
| dependency | [MD26b geometry](../literature/pdf/MD26b.pdf#page=12) | Section 5, metric and link argument in Lemma 5.1, Lemma 5.4 and Proposition 5.5 with their constants. |
| dependency | [C740](Yin_C_A0740_v1.md#statement) | Properties of the split extension including the coefficient test. |
| dependency | [C740 kernel](Yin_C_A0740_v1.md#the-extension-and-its-action) | Free product of the triangle lifts with free groups. |
| dependency | [C743](Yin_C_A0743_v1.md#the-base-matrix) | Extrema, domains and units. |
| dependency | [C745](Yin_C_A0745_v1.md#integral-lifts-on-the-resulting-groups) | Combining distinct powers and moduli. |
| dependency | [C747](Yin_C_A0747_v1.md#statement) | Class, closure and low algebraic K-groups after localization. |
| dependency | [C747 examples](Yin_C_A0747_v1.md#extension-examples) | Hyperbolic groups and free products. |
| dependency | [C750](Yin_C_A0750_v1.md#statement) | First embedding assertion for this new input, including stable finiteness on every power. |
| dependency | [C750 triangle](Yin_C_A0750_v1.md#the-coefficient-calculation-for-the-triangle-lift) | Membership for the kernel factors. |
| support | [Sources](#source-checks-and-limits) | Original passages and limited scope. |

### Decision reviewed-hyperbolic-examples

| Field | Value |
| --- | --- |
| date | 2026-12-16T06:15 |
| status | proved |
| reason | The matching preserves the required distance in each link, and the truncation preserves the leading term for all forbidden cycle lengths. The new family satisfies the coefficient and assembly hypotheses of the first embedding in C750. The full complex without the omissions also has the proved geometric properties. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts including mixed products, the single group with all primes, spectral mass, and scope limitations. |
| statement | [Full links](#the-metric-argument-for-the-new-links) | Hyperbolicity and diffuseness also when all faces are retained. |
| argument | [Lines](#a-regular-incidence-system-of-large-girth) | Affineness, projection, absence of short cycles, effective choices and the two size thresholds. |
| argument | [Geometry](#the-metric-argument-for-the-new-links) | The actual links, blocks, matching, lengths and criterion. |
| argument | [Tests](#simultaneous-tests) | Mixed products with arbitrary stably finite coefficients, assembly class, single embedding, all fields, and congruences. |
| dependency | [C753](Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Effective field choice. |
| dependency | [C754 lines](Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection) | The line hypotheses and group presentation. |
| dependency | [C754 complex](Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Free kernel and stable finiteness by the labeling. |
| dependency | [C754 matrices](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Actual identity, logarithm, division obstruction, retraction, sizes and rank bounds. |
| dependency | [MD26b geometry](../literature/pdf/MD26b.pdf#page=12) | Section 5, metric and link argument in Lemma 5.1, Lemma 5.4 and Proposition 5.5 with their constants. |
| dependency | [C740](Yin_C_A0740_v1.md#statement) | Properties of the split extension including the coefficient test. |
| dependency | [C740 kernel](Yin_C_A0740_v1.md#the-extension-and-its-action) | Free product of the triangle lifts with free groups. |
| dependency | [C743](Yin_C_A0743_v1.md#the-base-matrix) | Extrema, domains and units. |
| dependency | [C745](Yin_C_A0745_v1.md#integral-lifts-on-the-resulting-groups) | Combining distinct powers and moduli. |
| dependency | [C747](Yin_C_A0747_v1.md#statement) | Class, closure and low algebraic K-groups after localization. |
| dependency | [C747 examples](Yin_C_A0747_v1.md#extension-examples) | Hyperbolic groups and free products. |
| dependency | [C750](Yin_C_A0750_v1.md#statement) | First embedding assertion for this new input, including stable finiteness on every power. |
| dependency | [C750 triangle](Yin_C_A0750_v1.md#the-coefficient-calculation-for-the-triangle-lift) | Membership for the kernel factors. |
| support | [Sources](#source-checks-and-limits) | Original passages and limited scope. |
| support | [McC09](../literature/pdf/McC09--author.pdf#page=3) | Local and global curvature at minus one, Theorems 1.5 and 1.14 of the author manuscript. |
| support | [KW16](../literature/pdf/KW16--arxiv-v3.pdf#page=7) | Finite shapes and Lemma 3.9 for the geometric action, with the short triangle convention on spherical links. |
| support | [Loh17](../literature/pdf/Loh17--author.pdf#page=147) | Quasi-isometry of the orbit as detailed in R707. |
| support | [Ste26](../literature/pdf/Ste26.pdf#page=42) | Characteristic zero and Kaplansky's theorem, with the independent polar argument supplied here. |
| support | [MSY23](../literature/pdf/MSY23.pdf#page=28) | Tracial polar decomposition and regular ranks. |
| review | [R707](../audits/reviews/Yin_R_A0707_v1.md#finding) | All statements and applications including the curvature checks and the simultaneous field, power and prime quantifiers. |

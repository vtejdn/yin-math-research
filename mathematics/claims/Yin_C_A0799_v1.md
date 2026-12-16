---
author: Yin
---

# Patterns of measurable functions at integer linear forms and ranks on direct powers

For a nonconstant measurable binary function on a compact connected abelian group, how many different patterns occur with positive probability when we read it at all nonempty subset sums of \(n\) independent Haar points?
The entropy argument of [C455](Yin_C_A0455_v1.md#a-further-phase-estimate) gives a lower bound of \(2^{(5/8)n^2-O(n)}\).
Here the logarithm of the count has lower quadratic growth coefficient at least **one**, which is best possible.
In fact the count is at least the number of chambers of the real resonance arrangement.
The deduction uses a boundary point in the support of each color, with no regularity of the boundary assumed.

This gives a stronger test on **integral matrices** for the deletion problem in [A0003](../tasks/Yin_T_A0003_v3.md#contract).
For a group with a finite complex denominator it also gives finite tests on a single direct power.
The estimates concern the central and abelian obstructions in [C789](Yin_C_A0789_v1.md#statement).
A constant center-valued rank may still be nonintegral.

## Statement

Let \(K\) be a compact connected metrizable abelian group, written additively, with normalized Haar measure.
For each \(v\) in a finite set \(\mathcal V\subset\mathbb Z^n\setminus\{0\}\), take a Borel function \(f_v:K\to\{0,1\}\) which is not almost everywhere constant.
Use independent Haar inputs \(X=(X_1,\ldots,X_n)\) and set
\[
 \begin{aligned}
 N(\mathcal V,f)&=\#\{\text{positive-probability values of }
                               (f_v(v\cdot X))_{v\in\mathcal V}\},\\
 r(\mathcal V)&=\#\{\text{regions of }
            \mathbb R^n\setminus\bigcup_{v\in\mathcal V} v^\perp\}.
 \end{aligned}
\]
A region is a connected component.
The functions may differ and may include arbitrary translations of their arguments.
Then
\[
                            N(\mathcal V,f)\ge r(\mathcal V).        \tag{1}
\]
The inequality compares counts, without asserting that the two lists of patterns are nested.

For \(\mathcal V_n=\{0,1\}^n\setminus\{0\}\) write \(R_n=r(\mathcal V_n)\).
Use binary logarithms.
We give an elementary proof of the following bound of [Gutekunst, Mészáros and Petersen, Theorem 1](../literature/pdf/GMP21--arxiv-v2.pdf#page=5)
\[
                     \log R_n\ \ge\ n^2-O(n^2/\log n).              \tag{2}
\]
A more precise estimate follows from the restricted arrangements in [Xie, (18)](../literature/pdf/Xie26--arxiv-v2.pdf#page=7).
Explicitly, that estimate implies
\[
                 R_n\ \ge\
                 2\binom{2^n-2}{n-1}(1-O(n^{-99})).                 \tag{3}
\]
Neither (1) nor (2) uses the random matrix estimates of that preprint.
For the same indicator of a proper arc of positive length on the circle at every nonempty subset sum,
\[
          \log N(\mathcal V_n,f)\le n^2-\tfrac12 n\log n+O(n).       \tag{4}
\]
In particular the quadratic coefficient of the best universal lower bound for the logarithm is exactly one.

### Consequences for group rings

Use a countable torsion-free discrete group \(G\), the left regular group von Neumann algebra \(M_G\), its affiliated operators \(U_G\), and the group trace summed on matrix diagonals.
For a conjugation-stable field \(k\subseteq\mathbb C\) let \(R_k(G)\) be the actual \(*\)-regular closure of \(kG\) in \(U_G\), and \(E_k(G)\) its closure in rank distance.
Write \(d_k(G)\) for the least positive common denominator of all ranks of finite matrices over \(kG\), with value \(\infty\) if it does not exist.
Omit \(k\) for the complex field and use \(D(G)\) for the actual division closure over that field.

Suppose there is a projection other than zero and one in
\[
           E_k(G^m)\cap M_{A_1\times\cdots\times A_m},
           \qquad A_j\le G\text{ abelian},\quad m\ge1 .
\]
This includes every nontrivial central projection of \(E_k(G^m)\).
For every \(n\ge1\), \(E_k(G^{m+n-1})\) contains at least \(R_n\) pairwise orthogonal nonzero scalar projections in an abelian subgroup algebra.
If the starting projection belongs to \(R_k(G^m)\), the constructed projections belong to \(R_k(G^{m+n-1})\).
Consequently
\[
        d_k(G^{m+n-1})\ge R_n,\qquad
          \liminf_{j\to\infty}\frac{\log d_k(G^j)}{j^2}\ge1 .        \tag{5}
\]

In particular assume \(G\) finitely generated.
Write \(B=\iota(R(G))\) for the least uniform bound on the nilpotence indices of scalar elements, and \(\infty\) if unbounded.
Each of the following suffices for \(D(G)=R(G)\simeq M_B(L)\) with \(L\) a division ring and \(d(G)=B<\infty\).

* \(B<\infty\) and \(\liminf_{j\to\infty}j^{-2}\log d_{\mathbb Q}(G^j)<1\).
  The ranks for \(\mathbb Q\) can all be tested with integral matrices.
* \(d(G^n)<R_n\) for **one** \(n\ge1\) over the complex numbers.

Under either test, solvability of [equation (1) in A0003](../tasks/Yin_T_A0003_v3.md#contract) suffices for a lift with upper limiting contraction probability strictly above \(1/2\).
This does not assume \(B=1\).
There is no upper bound on these denominators asserted for arbitrary torsion-free groups.

## Counting patterns at a common boundary

For each nonzero integer \(a\), multiplication by \(a\) preserves Haar probability on \(K\).
Indeed its image is compact, and the annihilator of the image is trivial because a character on a connected group with finite image is trivial.
Equivalently, the pushforward gives the Haar integrals on all characters.
We use [abelian Fourier duality as in C455](Yin_C_A0455_v1.md#projections-on-direct-powers).
It follows also that each nonzero integer linear form of Haar variables is Haar.
Translation acts continuously on \(L^1(K)\), by approximation with continuous functions.

Induct on the number of forms, with one pattern and one region for the empty set.
We may discard all but one of any family of parallel normals, since this leaves the arrangement unchanged and cannot increase the count.
Choose one remaining normal \(v\), and apply a unimodular integer change of coordinates sending its form to \(aX_1\) for some nonzero integer \(a\).
The Euclidean algorithm supplies this change, and it acts by a Haar-preserving automorphism on the product as well as by a linear isomorphism in the real arrangement.
Write \(X=(t,y)\) and \(h(t)=f_v(at)\).
The two colors of \(h\) give nonzero measures by restricting Haar probability to their two inverse images.
Their closed supports cover \(K\), so by connectedness they have a common point \(t_0\).
Each neighborhood of \(t_0\) sees both colors with positive measure.

For each pattern \(\omega\) on the other forms, let
\[
 q_\omega(t)=\Pr_y\{ f_w(b_w t+w'\cdot y)=\omega_w
                                      \text{ for every }w\ne v\}
\]
in the new coordinates.
Every \(w'\ne0\) by nonparallelism.
For \(t,t'\) the change in this probability is at most the sum over \(w\ne v\) of the \(L^1(K)\) distances between the translations of \(f_w\) by \(b_w t\) and \(b_w t'\), by a union bound and the distribution of \(w'\cdot y\).
Thus \(q_\omega\) is continuous **at every point**, even though the defining functions need only be measurable.

Every pattern with positive integral of \(q_\omega\) has at least one extension of positive probability.
Every pattern with \(q_\omega(t_0)>0\) has **two**, since \(q_\omega\) is bounded below by a positive constant on a neighborhood seeing both colors.
Hence the count is at least the sum of the count for deletion and the count for the remaining forms at \(t_0\).
For the latter, retain a single representative of every parallel family of restricted forms, translating each function by \(b_w t_0\).
All these functions remain nonconstant in measure.
Induction applies to both counts, including an empty restriction in dimension zero.

The two arrangements on the right are exactly deletion of \(v^\perp\) and restriction to \(v^\perp\).
Their region counts sum to the original one by [Stanley, Lemma 2.1](../literature/pdf/Sta07--PCMI.pdf#page=16).
Indeed each region after deletion is open and convex.
It splits in two precisely when it meets the deleted hyperplane, and its intersection then gives exactly one region of the restriction.
Conversely every restricted region is obtained this way, as its points have the same strict signs on all the other forms.
This proves (1).

## Size of the count

### The elementary quadratic bound

The arrangement for \(\mathcal V_n\) is the resonance arrangement, as is also seen from its [description as a restriction](../literature/pdf/GMP21--arxiv-v2.pdf#page=3) below.
We give the details of an elementary cube argument to keep (2) independent of any recent estimate.
For the method of counting spans compare [Baldi and Vershynin, Theorem 4.2 and §§5–6](../literature/pdf/BV19--arxiv-v3.pdf#page=11), who discuss the linear case due to Odlyzko and apply the method to polynomial threshold functions.
Our matrices here have entries zero and one.
The [exponent issue in §6.1 of the 2019 preprint](../audits/literature/BV19/Yin_U001.md#bv19-u001) does not enter the count below.

For a real central arrangement the number of regions is at least the number of distinct intersection subspaces, including the entire space, as in [Xie, Lemma 2](../literature/pdf/Xie26--arxiv-v2.pdf#page=6).
Indeed each intersection belongs to the deletion or is an intersection inside the restriction, so the claim follows by the region recurrence and induction.
We count subspaces by their orthogonal complements, which are spans of normals.

For large \(n\) put
\[
          l=\lceil 6n/\log n\rceil,\qquad m=n-l .
\]
Choose \(m\) independent uniform rows in the binary \(n\)-cube.
With probability at least \(1/4\) their first \(m\) columns give a matrix invertible over the field of two elements and hence over the reals.
Indeed successive independence over that field gives probability \(\prod_{i=1}^m(1-2^{-i})\), and the product starting at \(i=2\) is at least \(1-\sum_{i\ge2}2^{-i}\).
Fix any such first block.

A real combination of the rows lying in the cube is determined by its first \(m\) entries.
There are at most \(2^m\) possible coefficient lists.
For a specified support of size \(s\), there are at most \(2^s\), by selecting \(s\) columns on which the corresponding \(s\) rows of the first block have full rank.
For \(s=0,1\) only zero and the original rows are possible.

For \(s\ge2\), each remaining column independently gives a value in \(\{0,1\}\) with probability at most
\[
                              \min(3/4,C/\sqrt s).
\]
Indeed fixing all but two bits with nonzero coefficients leaves at least three distinct real values on four choices.
For the other bound, complement bits to make all the nonzero coefficients positive, changing the target by a constant.
The subsets giving either one fixed value form an antichain.
As in [C455](Yin_C_A0455_v1.md#the-probability-that-all-nonempty-subset-sums-miss-a-set), a chain from a uniform permutation hits at most one member and visits each \(j\)-set with probability \(1/\binom sj\).
This gives at most \(\binom s{\lfloor s/2\rfloor}\) subsets for one value.
The central binomial ratio for \(s=2a\) is \(\prod_{j=1}^a(1-1/(2j))\le(a+1)^{-1/2}\) by taking natural logarithms, and the next odd ratio is no larger.

By the union bound the probability of an extra cube point in the row span, conditional on the first block, is at most
\[
 \left(\sum_{2\le s<\sqrt n}\binom ms 2^s\right)(3/4)^l
                  +2^m(Cn^{-1/4})^l=o(1).
\]
The binary logarithm of the sum in parentheses is \(O(\sqrt n\log n)\), and that of the second term is at most \(-n/2+o(n)\).
Thus at least \(2^{mn}/5\) ordered lists have independent rows and no other nonzero cube point in their span for all large \(n\).
At most \(m!\) such lists give any one span, proving (2).

### The sharper implication

Use \(E_n=\{(1,x):x\in\{-1,1\}^n\}\) and \(\mathcal A_n=\{e^\perp:e\in E_n\}\) in real dimension \(n+1\).
Each restriction to one of its hyperplanes has the same region count by sign changes.
On the hyperplane \(z_0+\cdots+z_n=0\), eliminate \(z_0\).
The other forms become \(-2\sum_{i:x_i=-1}z_i\), so the restricted count is \(R_n\), exactly the identification of [Gutekunst, Mészáros and Petersen](../literature/pdf/GMP21--arxiv-v2.pdf#page=3).
For \(e_0\in E_n\) the left side of [Xie, (18)](../literature/pdf/Xie26--arxiv-v2.pdf#page=7) is the sum of these counts over \(e\ne e_0\).
Consequently (18) gives
\[
               (2^n-1)R_n\ge
                    2n\binom{2^n-1}{n}(1-Cn^{-99}),
\]
which is (3).
This is stated as an implication from that estimate.
I checked the arrangement conventions in §2.1 and the count of restrictions in §2.3 of arXiv v2.
I did not review the proof of the random span estimate in Theorem 3.

### An arc on the circle

Represent the inputs by a point of an open box in \(\mathbb R^n\) of side lengths one, using the circle \(\mathbb R/\mathbb Z\).
Each nonempty binary form has two endpoint conditions modulo one.
Ignoring a null set, the patterns are constant in each cell cut out by their real hyperplane lifts and the sides of the box.
Pick a point off all these boundaries for each pattern of positive probability.
One can perturb each endpoint independently for each form and translate the box slightly so the selected points stay inside with unchanged patterns.
Choose the perturbations to make the arrangement simple in the closed box.
Indeed only finitely many lifts can meet a fixed small enlargement of the box.
Two distinct lifts of the same endpoint cannot meet, nor can two opposite sides in the same direction.
A coincidence of hyperplanes with dependent normals then requires a proper affine relation among independently variable offsets.
There are only finitely many such relations to avoid.

Each open cell in the box has a vertex in its closure since it is the interior of a bounded full-dimensional polytope.
At most \(2^n\) cells meet a vertex, by simplicity.
Modulo one there are at most
\[
                             M=2(2^n-1)+n
\]
endpoint and side equations.
A choice of \(n\) with independent normals gives an integer matrix \(D\) whose rows have length at most \(\sqrt n\).
There are \(|\det D|\le n^{n/2}\) solutions modulo one to that system with fixed offsets.
Indeed they are a translate of \(D^{-1}\mathbb Z^n/\mathbb Z^n\), of that size by the volume ratio of lattice cells, and orthogonalizing rows bounds the determinant by the product of the lengths.
Each solution has at most \(2^n\) lifts to the closed box.
This gives
\[
                 N(\mathcal V_n,f)\le4^n n^{n/2}\binom Mn .
\]
Using \(\binom Mn\le M^n/n!\) and summing \(\log j\) by comparison with its integral proves (4).

## Diagonal copies and the denominator

The Fourier representation in [C455](Yin_C_A0455_v1.md#projections-on-direct-powers) applies on the compact duals of the countable abelian \(A_i\).
These groups are metrizable by countability and connected by torsion-freeness.
For the latter, any clopen partition into two nonempty parts would be distinguished by finitely many coordinate characters, by compactness of the product of the two parts.
The image under those characters is a torus up to an isomorphism of compact groups.
Indeed the generated frequency group is finitely generated free abelian, and the image on a basis of it has Haar probability of the full torus by character integration.
The two closed disjoint images could not partition that torus.

The [section argument of C789](Yin_C_A0789_v1.md#the-finite-number-of-refinements) gives, after reordering coordinates, a measurable binary function \(f_y(x)\) on the first dual group with \(y\) running over the remaining duals.
It is nonconstant in \(x\) for a positive measure set of \(y\), since a nonzero Fourier coefficient involving the first factor can be chosen.
For each nonempty subset of \(n\) new positions take the group embedding diagonal on those positions in the first factor and keeping the other \(m-1\) factors separate.
These embeddings preserve regular operations and the trace, so preserve the stated rank closures as well.
The resulting commuting projections read precisely the values in (1) for \(\mathcal V_n\) and this same \(f_y\).
For almost every \(y\), every pattern of positive conditional probability has positive total probability, since the number of patterns is finite.
Apply (1) on such a nonconstant section.
Products of the projections and their complements give at least \(R_n\) orthogonal nonzero projections in the asserted ring.
For central projections one may start with \(A_i\) equal to the subgroup of elements with finite conjugacy class, by [C399 v4](Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) and the square summability and conjugation invariance of the Fourier coefficients.

At finite denominator \(d_k\), every nonzero projection of \(R_k\) has trace at least \(1/d_k\) by [the regular rank calculation](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
Taking the left support of a nonzero difference gives the same bound on the distance between distinct operators, so \(E_k=R_k\).
Thus the count and (2) imply (5), including infinite denominators.

Finally under the first test, a nontrivial central projection in \(R(G)\) would give one on some direct power over \(\mathbb Q\) by [C789, part 1](Yin_C_A0789_v1.md#decision-reviewed-integral-detection).
This contradicts (5).
Under the second test \(d(G)\le d(G^n)<\infty\) by subgroup inclusion, so \(B<\infty\), and (5) with \(m=1\) rules out a nontrivial central projection directly.
In both cases the [single block conclusion of C789](Yin_C_A0789_v1.md#rank-comparison-over-the-actual-scalar-span) gives the asserted rings and denominator.
The interpretations by [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) and [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) give the statement about the same affiliated input.
This last step uses equality of the two actual closures.

## Current assessment

[Selected decision](#decision-reviewed-resonance)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T15:29 |
| status | open |
| reason | The boundary argument, estimates, sharper conditional comparison and application on direct powers await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pattern count, quadratic coefficient, conditional refinement, examples and denominator tests. |
| argument | [Boundary](#counting-patterns-at-a-common-boundary) | Conditional probabilities and restriction for arbitrary measurable colors. |
| argument | [Counting](#size-of-the-count) | Independent cube spans, the restricted threshold estimate and perturbed lifts of the endpoints. |
| argument | [Powers](#diagonal-copies-and-the-denominator) | Conditional sections, rank closures and the two deletion tests. |
| dependency | [C455](Yin_C_A0455_v1.md#projections-on-direct-powers) | Abelian duals, translation and diagonal embeddings, including [the single-value antichain calculation](Yin_C_A0455_v1.md#the-probability-that-all-nonempty-subset-sums-miss-a-set). |
| dependency | [C789](Yin_C_A0789_v1.md#decision-reviewed-integral-detection) | Part 1 over the smaller field, sections on one coordinate, and the conclusion in the absence of complex central projections. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Abelian subgroup of elements with finite conjugacy class and the rank group of a regular closure. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Solvability of the finite-rank equation. |
| dependency | [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) | The strict probability threshold for lifts. |
| support | [Stanley](../literature/pdf/Sta07--PCMI.pdf#page=16) | Lemma 2.1 on p. 404, real region recurrence proved here. |
| support | [Baldi and Vershynin](../literature/pdf/BV19--arxiv-v3.pdf#page=11) | Theorem 4.2 and §§5–6 for the cube span method, here proved in the required binary range. |
| support | [Gutekunst, Mészáros and Petersen](../literature/pdf/GMP21--arxiv-v2.pdf#page=3) | The resonance arrangement as a restriction, checked by coordinates here. |
| support | [Xie](../literature/pdf/Xie26--arxiv-v2.pdf#page=7) | Lemma 2 on p. 6 and the explicit premise (18) of the sharper implication (3). |

### Decision reviewed-resonance

| Field | Value |
| --- | --- |
| date | 2026-12-16T15:37 |
| status | proved |
| reason | The support intersection gives continuous conditional probabilities for the remaining forms, so deletion and restriction give the chamber bound. I accept the elementary count, arc upper bound and rank consequences, as well as (3) only as an implication from the indicated external estimate. The proof of (2) is independent of the exponent issue in BV19. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Pattern count, quadratic coefficient, conditional refinement, examples and denominator tests. |
| argument | [Boundary](#counting-patterns-at-a-common-boundary) | Conditional probabilities and restriction for arbitrary measurable colors. |
| argument | [Counting](#size-of-the-count) | Independent cube spans, the restricted threshold estimate and perturbed lifts of the endpoints. |
| argument | [Powers](#diagonal-copies-and-the-denominator) | Conditional sections, rank closures and the two deletion tests. |
| dependency | [C455](Yin_C_A0455_v1.md#projections-on-direct-powers) | Abelian duals, translation and diagonal embeddings, including [the single-value antichain calculation](Yin_C_A0455_v1.md#the-probability-that-all-nonempty-subset-sums-miss-a-set). |
| dependency | [C789](Yin_C_A0789_v1.md#decision-reviewed-integral-detection) | Part 1 over the smaller field, sections on one coordinate, and the conclusion in the absence of complex central projections. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Abelian subgroup of elements with finite conjugacy class and the rank group of a regular closure. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Solvability of the finite-rank equation. |
| dependency | [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) | The strict probability threshold for lifts. |
| support | [Stanley](../literature/pdf/Sta07--PCMI.pdf#page=16) | Lemma 2.1 on p. 404, real region recurrence proved here. |
| support | [Baldi and Vershynin](../literature/pdf/BV19--arxiv-v3.pdf#page=11) | Theorem 4.2 and §§5–6 for the cube span method, here proved in the required binary range. |
| support | [Gutekunst, Mészáros and Petersen](../literature/pdf/GMP21--arxiv-v2.pdf#page=3) | The resonance arrangement as a restriction, checked by coordinates here. |
| support | [Xie](../literature/pdf/Xie26--arxiv-v2.pdf#page=7) | Lemma 2 on p. 6 and the explicit premise (18) of the sharper implication (3). |
| dependency | [Tao](../literature/pdf/Tao09/fourier-transform-20090406.html#planch) | Theorem 21 on the compact abelian quotient by the multiplication image. I accept the orthonormal basis assertion at statement level without reviewing its proof. |
| dependency | [Hungerford](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 on p. 76, for the finitely generated torsion-free subgroup of frequencies as in C789. |
| support | [Meckes](../literature/pdf/Mec19.pdf#page=58) | Hadamard's determinant inequality before Theorem 6.14 for the transpose, justified by orthogonalization here. |
| support | [Gutekunst, Mészáros and Petersen](../literature/pdf/GMP21--arxiv-v2.pdf#page=5) | Theorem 1 gives the lower bound (2), proved above without their threshold estimates. |
| review | [R751](../audits/reviews/Yin_R_A0751_v1.md#finding) | Independent review of all assertions including the empty restriction, the conditional refinement, the upper bound, source conventions and the application to rank closures. |

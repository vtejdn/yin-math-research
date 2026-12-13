---
author: Yin
---

# Subgroup descent with an exact coefficient group in finite permutation models

We study the subgroup test of [C417](Yin_C_A0417_v1.md#conclusions) for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
One can keep a possibly nonamenable group of coefficients when permuting the finite sites in [C454](Yin_C_A0454_v1.md#statement).
On blocks of bounded size the resulting projections now have entries in a fixed rank closure.
There need be no compact family of such projections.
We compare two model sizes inside one disjoint union and obtain an estimate in the rank metric before passing to a limit.

## Statement

For a discrete group \(J\), write \(M_J=\mathcal N(J)\), \(U_J=L^0(M_J)\), and let \(D_J,R_J,E_J\) be the actual division, regular and rank closures of the complex group ring, respectively, as in [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
Use the group trace and sum the diagonal matrix traces.
By equality of filtrations for \(H\le G\) we mean the following.
For every finite matrix projection \(p\) over \(M_H\) and almost every \(0<t<1\), the largest maximizers of
\[
                        \operatorname{tr}(p\wedge W)-t\operatorname{tr}W
\]
over projections of that size over \(E_H\) and \(E_G\) coincide.
In particular this gives
\[
    E_G\cap U_H=E_H,\qquad
    E_G\otimes_{E_H} U_H\longrightarrow U_G\ \text{injective},
    \qquad s(\mathbb E_H P)\text{ over }E_H
                       \quad(P\text{ a matrix projection over }E_G).       \tag{1}
\]
Use multiplication, entrywise subgroup expectation and support of a positive operator.

**Direct products.**
Let \(B,K\) be arbitrary discrete groups, with \(K\) sofic and \(B\) satisfying the [integral determinant bound](Yin_C_A0451_v1.md#the-determinant-identity) on every finite direct power.
In particular \(B\) may be any sofic group.
For every amenable subgroup \(A\le K\) the filtrations are equal for
\[
                              B\times A\ \le\ B\times K.             \tag{2}
\]
This includes the direct factor \(B\), with no amenability or finite denominator assumption on it.
More generally, for any subgroup \(H\le B\times K\) with amenable projection to \(K\),
\[
 \begin{split}
   &\text{equality of filtrations for }H\le B\times K\\
       &\hspace{20mm}\Longleftrightarrow\
               \text{equality of filtrations for }H\cap B\le B .
 \end{split}                                                         \tag{3}
\]
Here \(B\) is identified with \(B\times\{1\}\).
In particular both hold if \(H\) projects onto \(B\).

**Finite sites with group coefficients.**
Suppose now that \(G,B\) are countable, that \(B\) has the determinant property on powers just used, and that \(H\le G\).
Let \(\theta:H\to A\) be onto an amenable group and \(\psi:H\to B\) a homomorphism such that
\[
     h\longmapsto(\psi(h),\theta(h))\text{ is injective},
          \qquad \psi(\ker\theta)\le B\text{ has equality of filtrations}.
                                                                    \tag{4}
\]
Consider finite nonempty sets \(X_i\), of sizes \(N_i\to\infty\), and maps \(g\mapsto U_i(g)\) into the monomial unitary matrices with nonzero entries in \(B\).
Thus the column for \(x\) has its nonzero entry \(b_i(g,x)\) in row \(\pi_i(g)x\), where \(\pi_i(g)\) is a permutation of \(X_i\).
Compare two such maps at a group element by the fraction of columns that differ, including their coefficients.
Assume the following conditions.

* The matrices preserve the identity and \(U_i(gg')\) and \(U_i(g)U_i(g')\) differ on a fraction tending to zero for each fixed pair.
* There are sofic permutation models \(\sigma_i\) of \(A\) on these sites, preserving the identity, such that for each \(h\in H\),
  \[
               U_i(h)\ \text{agrees with }\
                   \sigma_i(\theta(h))\otimes\psi(h)
                                \text{ off }o(N_i)\text{ columns}.
                                                                    \tag{5}
  \]
* For each \(g\notin H\), \(\pi_i(g)\) has \(o(N_i)\) fixed sites.

Then the filtrations are equal for \(H\le G\).
In particular when \(A=1\) and \(H\le B\) already has equality, one can take the given copy of \(H\) acting identically on every coefficient space with trivial permutations.
The last condition concerns permutations alone even when coefficients are nontrivial.

**Graph groups.**
For a connected graph of groups with injective edge maps, suppose each incident edge inclusion has equality by the preceding criteria or by other means.
Then the [graph conclusions of C417, part 2](Yin_C_A0417_v1.md#conclusions) hold.
In particular if the edge regular closures are rank closed, the group of complex matrix nullities of the graph group is the sum of those of the vertices, and \(D=R\) passes from all vertices to the graph group.
A graph of torsion-free groups satisfying complex strong Atiyah inherits this assertion under the indicated incidence conditions.
This does not prove strong Atiyah for a direct product from the two individual factors.

## Argument

### Models of the group and its double

First work under (4)–(5) and the finite-site assumptions.
The distance comparing columns is invariant under left or right multiplication by a monomial unitary.
A word evaluation therefore agrees with the matrix for its product off a vanishing fraction of columns.
The ordinary normalized matrix trace with the trace on \(M_B\) counts the sites fixed with coefficient the identity.
This tends to zero for every nonidentity element by the last condition and (4)–(5).
Thus the models are [general approximations](Yin_C_A0458_v1.md#general-approximations) with coefficients \(B\) for any finite marking used in a computation.
Indeed on \(X_i\times B\) the action of a generator is \((x,b)\mapsto(\pi_i(g)x,b_i(g,x)b)\) and commutes with the free right action of \(B\).
Taking inverse actions gives the opposite side conventions.
Every finite word test holds outside \(o(N_i)\) of the \(B\)-orbits.
Consequently by [C458, part 2](Yin_C_A0458_v1.md#statement), ranks of all fixed complex group-ring matrices converge, with the normalization by \(N_i\).
Changing the chosen words for a group element has vanishing rank cost, since a difference supported on \(o(N_i)\) columns has this property.
Write \(d_i\) for rank of a difference in this normalization.

We will use the same hypotheses on the double \(G*_H G\) with the **same** \(H,B,A,\theta,\psi\).
In particular we need the last condition also for reduced words of odd syllable length.
Use the finite labelled partitions in [C454](Yin_C_A0454_v1.md#finite-partitions-along-the-subgroup) for the action of \(A\) through \(\sigma_i\).
We recall their precise features.
For each fixed nonempty left Følner set \(F_j\subseteq A\) in a sequence exhausting the translation tests, take labels from \(q_j\) symbols with \(|F_j|^2/q_j\to0\).
At \(x\) choose a least labelled anchor among \(\sigma_i(f)^{-1}x\), \(f\in F_j\), with fixed tie breaking.
Equal anchors define a block with positions constituting its shape \(T\subseteq F_j\).
Choose labels so every fixed finite pattern has the limiting independent uniform frequency on \(A\).
The number of blocks of shape \(T\) divided by \(N_i\) tends to a fixed number \(p_T\), and \(\sum_T|T|p_T=1\).
Write \(K_{i,j}\) for the product of symmetric groups permuting the blocks of each shape with \(p_T>0\), preserving positions and fixing all other points.
Such block permutations commute with each fixed \(\sigma_i(a)\) except on a fraction tending to zero in the order \(\lim_{j\to\infty}\limsup_{i\to\infty}\), uniformly in the block permutation.
Indeed the rule \(f\mapsto af\) inside a block commutes with all those permutations where defined, and [the minimum-label estimate there](Yin_C_A0454_v1.md#finite-partitions-along-the-subgroup) bounds the error.

For each fixed \(g\notin H\) and \(a\in A\), \(\pi_i(g)\) agrees with \(\sigma_i(a)\) on only \(o(N_i)\) sites.
Lift \(a\) to \(h\in H\) and apply the last hypothesis to \(h^{-1}g\).
For fixed \(j\), a step \(\pi_i(g)\) therefore stays in its own block on only \(o(N_i)\) sites, by the finite list of possible changes \(f\mapsto f'\) and comparison with \(\sigma_i(f'f^{-1})\).

Identify two copies of \(X_i\) by a uniformly random \(S\in K_{i,j}\).
The two vertex models on the same set are \(U_i\) and \(S U_i S^{-1}\), with permutations acting trivially on the coefficient space.
For fixed \(j\) and any fixed nonempty alternating list of syllables outside \(H\), the expected fraction of fixed sites of its permutation tends to zero as \(i\to\infty\).
Here are details including the endpoint.
Start from a uniform point on the side of the first step, and cross the matching after each step except the last, crossing also after the last if it ends on the opposite side.
For a fixed matching every point on the path is uniform.
Encountering a shape of zero limiting frequency or a group step remaining in its block costs probability \(o(1)\) by a union bound.
Mark the starting block and successively the visited blocks.
Expose each matching query only when made.
On a fresh query the target block is uniform among the unused blocks of the same shape with the indicated position, whose number tends to infinity.
The chance of a marked target is \(o(1)\).
If there is another step, forbid also the targets whose specified position is taken to a previously marked block by that step.
At most \(|F_j|\) times the number of marked blocks is forbidden since the step is a permutation.
Apart from the discarded events this makes the next query fresh.
For a last step ending on the starting side this exclusion avoids the starting block, and for a final crossing the marked target exclusion does so.
A single syllable is covered by the original hypothesis.
This proves the assertion, extending [the double calculation in C454](Yin_C_A0454_v1.md#two-copies-of-the-vertex-group).

Choose \(j\to\infty\) and then \(i\) sufficiently large at each \(j\), testing growing finite lists.
The two models agree on \(H\) up to vanishing column fractions by (5) and the approximate commutations.
The [amalgam normal form](Yin_C_A0377_v3.md#normal-form-source) gives maps on the double satisfying the required multiplication tests.
Indeed choose any fixed word for each element, retain the first copy on \(H\), and use the two vertex maps on the individual vertices off \(H\).
Each fixed product identity uses finitely many vertex and identifying relations.
Every element outside \(H\) has a nonempty reduced alternating expression with the elements of \(H\) absorbed at its ends.
The preceding estimate and averaging therefore give the last hypothesis for the double as well.
Moreover if \(S_0\in K_{i,j}\) is prescribed, we can achieve all these tests for both \(S\) and \(S_0 S\) simultaneously since each is uniform.
These arguments also apply to any sequences of models and labels meeting the same asymptotic tests, including amplified disjoint unions below.

### Model projections and permutations

Let \(P\) be an orthogonal matrix projection of size \(n\) over \(E_G\) which is also over \(M_H\).
There are projections \(P_i\) over \(M_{nN_i}(R_B)\) with the following two properties.

1. For a fixed complex group-ring matrix \(Z\) of the same size, with model evaluation \(Z_i\),
   \[
                   \|P_i-Z_i\|_{2,i}\longrightarrow\|P-Z\|_2 .       \tag{6}
   \]
2. In any sequence of the double models above formed on these sites, the distance \(d_i(P_i,S P_i S^{-1})\) tends to zero.
   This also holds if the models at each stage come as a disjoint union of copies at two indices both tending to infinity and \(P_i\) is copied accordingly.

To verify these statements use [the kernel and coordinate image construction of C454](Yin_C_A0454_v1.md#kernel-subspaces-in-a-sofic-approximation).
A projection over \(R_G\) is the projection onto a closed coordinate image of the kernel of a fixed group-ring matrix by [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
Take the corresponding projection in each model over \(B\).
These projections are over \(R_B\) by matrix regularity.
Their traces and their pairwise intersection traces converge by the ranks of the finite systems for the images and for equal outputs, using affiliated modules also in the models.
The rank distance of projections equals the sum of their traces minus twice the meet trace.
Traces with bounded word evaluations converge by [C458, (3)](Yin_C_A0458_v1.md#passing-to-fixed-copies) on the kernel projection and the same polynomial approximation to the support of its positive coordinate compression, since the image traces converge.
This proves (6) at the regular stage.

Now take regular projections \(P^{(a)}\) converging to \(P\) in rank and choose \(P_i\) by the diagonal procedure of [C454, (4)](Yin_C_A0454_v1.md#kernel-subspaces-in-a-sofic-approximation).
The distances from \(P_i\) to the model of each fixed \(P^{(a)}\) converge to \(d(P,P^{(a)})\).
This gives (6) since squared \(2\)-norm distance between projections is bounded by rank distance.
Both the fixed-system evaluations and the distances to each such system behave by direct sums and weighted averages on the disjoint unions.
In a double model the two copies of each fixed \(P^{(a)}\) have distance converging to their distance in the double, by the finite-system comparison.
There they are each at distance \(d(P,P^{(a)})\) from the same \(P\) by subgroup inclusion.
The triangle inequality followed by \(a\to\infty\) proves property 2, without requiring the same diagonal choices at two distinct indices.

Consequently
\[
           \lim_{j\to\infty}\limsup_{i\to\infty}
           \max_{S_0\in K_{i,j}} d_i(P_i,S_0P_iS_0^{-1})=0 .        \tag{7}
\]
Otherwise choose violating indices with a positive lower bound while meeting successively longer finite tests in the double construction.
Property 2 for both \(S\) and \(S_0 S\) contradicts this lower bound by the triangle inequality and invariance of rank under conjugation.
This reasoning applies also to the following two-index form.
Take \(N_l\) copies of the sites at \(i\) and \(N_i\) copies at \(l\) with all their labels, giving \(2N_iN_l\) sites in two equal halves.
Use the block permutation group of the union, allowing permutations between the halves.
For fixed \(j\) each finite pattern has the required frequency as \(\min(i,l)\to\infty\).
All hypotheses on the monomial maps still hold.
Thus (7) holds with the upper limit over \(\min(i,l)\to\infty\), by exactly the same contradiction using property 2.
In particular \(l=i\) is allowed.

### Repeating one choice at different sizes

In any such union minimize the average distance from the orbit of the copied projection over all projections of the same matrix size over \(E_B\).
The maximization argument in [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) applies to minus this average.
Indeed it is a finite sum of supermodular functions continuous under monotone limits.
The summable-loss construction there gives a largest minimizer since the projection lattice is complete.
It is invariant under the finite group, so its distance to the copied projection is the minimum average, bounded by the maximum in (7) for this union.
Here we use the original copied projection as a competitor.
This extends [the finite-dimensional minimization in C454](Yin_C_A0454_v1.md#replacing-a-subspace-by-equal-subspaces-on-the-blocks).

On the blocks of each positive shape, the invariant projection acts on the subspace of block sums zero by one repeated matrix projection \(V_T\) over \(E_B\) of size \(n|T|\).
The diagonal blocks for that shape are all equal and the off-diagonal blocks are all equal, so take their difference.
Cross terms to other shapes vanish on the sum-zero space.
There are at least two blocks of each positive shape for all sufficiently late indices at fixed \(j\).
Replace the projection by the same repeated \(V_T\) on the constant subspace as well and use zero on all other shapes.
The rank cost is bounded by \(\sum_{p_T>0} n|T|/(2N_iN_l)\) plus \(n\) times the fraction in the other shapes, tending to zero at fixed \(j\).

Write \(V[i]\) for the corresponding block projection on the original sites at \(i\) for any such list \(V=(V_T)\).
For every \(\epsilon>0\), (7) and the preceding estimates give a fixed \(j\) and a threshold \(I\) such that for every \(i,l\ge I\) there is one list \(V\) with
\[
                 d_i(P_i,V[i])+d_l(P_l,V[l])<\epsilon .            \tag{8}
\]
Indeed the distance on the union is half this sum, so start with an upper bound strictly below \(\epsilon/2\) for the final distance.
Enlarge \(I\) so the number of blocks of each positive shape divided by the number of sites is between \(p_T/2\) and \(2p_T\).
Fix \(i\ge I\) and choose \(V^0\) using (8) at \(i,i\).
For each \(l\ge I\) choose \(V\) at \(i,l\).
Then
\[
 \begin{split}
      d_l(V[l],V^0[l])
        &=\sum_{p_T>0}\frac{\#\{\text{blocks of shape }T\text{ at }l\}}{N_l}
                              \operatorname{rk}_B(V_T-V_T^0)\\
        &\le4\,d_i(V[i],V^0[i])\le8\epsilon .
 \end{split}
\]
It follows that
\[
                         d_l(P_l,V^0[l])\le9\epsilon
                                      \qquad(l\ge I).               \tag{9}
\]
The list \(V^0\) is now fixed independently of \(l\).
No compactness of the projections over \(B\) has been used.

### Passing to the subgroup

Let \(W=(\bigoplus_A C_{q_j})\rtimes A\) be the amenable wreath product of [C454](Yin_C_A0454_v1.md#reading-the-finite-blocks-in-a-wreath-product).
Identify \(H\) with its image under (4) in \(B\times A\le B\times W\).
The same finite pattern rule places \(V_T^0\) on each block of shape \(T\) on \(A\), with independent uniform labels from Fourier transform on the lamps.
It gives a projection \(V^0_\infty\) over \(E_{B\times W}\).
Indeed each entry carrying a position to another in the same block is a finite sum of products of entries in \(E_B\) with pattern indicators and translations from \(\mathbb CW\).
These factors commute, and orthogonality and idempotence hold on each block.
For shapes with \(p_T=0\) use zero.

For every fixed \(Z\) over \(\mathbb CH\), joint traces of words in \(Z_l,Z_l^*,V^0[l]\) converge to the corresponding traces for \(Z,Z^*,V^0_\infty\) over \(B\times W\).
Replace the model of each \(h\) by (5), which costs vanishing normalized rank with a common norm bound.
For a fixed word the site paths are given by finitely many translations in \(A\) and finite label tests, just as in [C454](Yin_C_A0454_v1.md#reading-the-finite-blocks-in-a-wreath-product).
For each return the coefficient is now the trace in \(M_B\) of a fixed ordered product of entries of \(V^0_T\) and \(\psi(h)\).
There are only finitely many such products and the required pattern frequencies converge.
This proves the assertion.

We can replace \(Z_l,Z\) by \(P_l,P\).
Approximate the selfadjoint \(P\) in \(2\)-norm in \(M_n(M_H)\) by a selfadjoint group-ring matrix, clamp to \([0,1]\), then approximate the clamp by a polynomial on the common norm interval of that matrix and its models.
As in [the argument before C454, (10)](Yin_C_A0454_v1.md#reading-the-finite-blocks-in-a-wreath-product), this gives arbitrarily small error with operator norm bounded by two in all models and in the limit.
Use literal adjoints in the word expression.
Equation (6) transfers the error, and telescoping and Cauchy–Schwarz give convergence for each word.
Polynomial approximation from below to the support trace of \((P_l-V^0[l])^2\) now gives
\[
          \operatorname{rk}_{B\times W}(P-V^0_\infty)
                         \le\liminf_l d_l(P_l,V^0[l])\le9\epsilon .
\]

For \(H\le B\times W\), the normal subgroup \(B\) has amenable quotient and the intersection with \(H\) is \(\psi(\ker\theta)\).
Thus (4) gives equality of filtrations by [C417, (6)](Yin_C_A0417_v1.md#conclusions).
In particular the best rank distance from \(P\) to a projection over \(E_H\) is the same as over \(E_{B\times W}\), by the value function comparison at \(t=1/2\) in [C417](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice).
This distance is at most \(9\epsilon\) for every \(\epsilon\), even though \(W\) may vary.
Hence \(P\) is over \(E_H\) by closedness.
By the [graph projection argument in C454](Yin_C_A0454_v1.md#returning-to-the-subgroup) this proves \(E_G\cap U_H=E_H\).

We proved above that the double satisfies the original finite-site hypotheses with the very same coefficient group and subgroup maps.
Iterated doubling therefore does so as well.
Take countably many copies of \(G\) amalgamated over \(H\).
Each finite subamalgam embeds into a sufficiently high iterated double by normal form.
Choosing models on these subamalgams for increasing finite lists of elements, translations, inequalities and multiplication tests gives the same hypotheses on the countable amalgam.
Maps outside the current subamalgam may be assigned the identity, since each fixed test eventually occurs.
The intersection assertion just proved therefore holds there and [C417, part 1](Yin_C_A0417_v1.md#conclusions) gives equality of filtrations for \(H\le G\) and (1).

### Direct products and graphs

For countable \(B,K\) apply the criterion with \(G=B\times K\), \(H=B\times A\), and \(\psi,\theta\) the coordinate maps.
Take sofic permutations of \(K\), restricted also to \(A\), and let \(B\) act without moving the sites.
The subgroup in (4) is \(B\) itself.
The permutation of any element outside \(H\) comes from a nonidentity element of \(K\).
This gives (2).

To include all cardinalities use the intersection test of [C417, (2)](Yin_C_A0417_v1.md#conclusions).
In the amalgam of countably many copies of \(B\times K\) over \(B\times A\), a graph projection witnessing the intersection involves only countably many labels in approximations by regular projections and in its own Fourier support over \(B\times A\).
As in [the countable reduction of C454](Yin_C_A0454_v1.md#returning-to-the-subgroup), take countable subgroups \(B_0,K_0\) generated by the needed coordinates and put \(A_0=A\cap K_0\).
The amalgam of the smaller products over \(B_0\times A_0\) embeds by normal form and contains all these labels.
The determinant bounds pass to \(B_0\) and its powers by restriction to cosets.
The group \(K_0\) is sofic and \(A_0\) is amenable.
Thus (2) in the countable case and the same intersection test put the graph projection over \(E_{B_0\times A_0}\).
This proves (2) in general.

For (3) take \(A\) equal to the projection of \(H\) in \(K\).
By (2) and the [comparison of value functions](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice), equality for \(H\le B\times K\) is equivalent to equality for \(H\le B\times A\).
Now use C417, (6) for the normal subgroup \(B\) of the latter product.
If \(H\) projects onto \(B\), then \(H\cap B\) is normal in \(B\) and \(B/(H\cap B)\) is a quotient of \(A\).
Indeed send \(a\in A\) to \(b(H\cap B)\) for any \((b,a)\in H\).
Conjugation by lifts from \(H\) gives normality and two choices of \(b\) differ by an element of \(H\cap B\).
The quotient is amenable, since a translation-invariant mean on \(A\) restricts to functions pulled back from the quotient.
C417, (6) again gives the required equality for \(H\cap B\le B\).

Finally apply [C417, part 2](Yin_C_A0417_v1.md#conclusions) at the incidences in the graph assertion.
Integer ranks at every vertex give integer ranks at every edge by restriction and hence rank closedness at each edge by discreteness of nonzero ranks.
The sum of the vertex rank groups is then \(\mathbb Z\).
The graph group is torsion-free since an element of finite order greater than one would yield a cyclic averaging projection of trace strictly between zero and one.
The [division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) also gives the complex domain assertion and the [unrestricted criterion](Yin_C_A0131_v1.md#which-rationality-is-detected) gives complete deletion on its finitely generated subgroups.

The finite-model hypothesis of this proof requires good permutation tests for elements outside \(H\) separately from the coefficient tests.
Ordinary soficity of \(G\) alone has not supplied such models for an arbitrary subgroup.
In the special case \(B=1\) the proof returns to descent at amenable subgroups.

## Assessment history

### Decision coefficient-descent

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:29 |
| status | open |
| reason | The general permutation criterion, comparison at two sizes and direct product application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All direct product, finite-site, filtration, intersection and graph conclusions, all group and matrix quantifiers. |
| argument | [Proof](#argument) | Whole argument including (1)–(9), matching for all reduced words, iterated doubles, monomial models, two different sizes and fixed coefficient projections. |
| dependency | [General approximation](Yin_C_A0458_v1.md#statement) | Part 2 for the coefficient group repeated at all indices and (3) for approximation to kernel projections. |
| dependency | [Rank closure and subgroup test](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Parts 1–3, projection approximation, maximizers, values, iterated copies, amenable quotients and graph assertions. |
| dependency | [Finite partitions](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Kernel and coordinate image models, diagonal selection, pattern frequencies, matchings, repeated finite blocks, lamp representation, norm truncation and countable reduction. |
| dependency | [Coordinate images](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Coordinate images in regular closures and the interpretation of the affiliated intersections. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support and rank in the overgroups. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions, embeddings and syllables in the countable reductions. |
| dependency | [Integral determinant bound](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic coefficient groups satisfy the bound on all finite powers. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | From all integer ranks to the actual division ring and the complex domain assertion. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Closure equality and deletion for all affiliated inputs of the indicated finitely generated groups. |
| support | [Finite orbit](../literature/pdf/PR26--arxiv-v1.pdf#page=6) | Polishchuk and Ryan, finite-dimensional subspace comparison in Theorem 3.1, pp. 6–7, with the needed estimate proved for the rank closure here. |

### Decision reviewed-coefficient-descent

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:36 |
| status | proved |
| reason | The independent review verifies the whole criterion, the two-size argument and the direct product and graph conclusions. In the block realization the entries from \(E_B\) commute with the \(W\) operators. Within the \(W\) factor the pattern indicator acts first and the translation second. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All direct product, finite-site, filtration, intersection and graph conclusions, all group and matrix quantifiers. |
| argument | [Proof](#argument) | Whole argument including (1)–(9), matching for all reduced words, iterated doubles, monomial models, two different sizes and fixed coefficient projections. |
| dependency | [General approximation](Yin_C_A0458_v1.md#statement) | Part 2 for the coefficient group repeated at all indices and (3) for approximation to kernel projections. |
| dependency | [Rank closure and subgroup test](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Parts 1–3, projection approximation, maximizers, values, iterated copies, amenable quotients and graph assertions. |
| dependency | [Finite partitions](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Kernel and coordinate image models, diagonal selection, pattern frequencies, matchings, repeated finite blocks, lamp representation, norm truncation and countable reduction. |
| dependency | [Coordinate images](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Coordinate images in regular closures and the interpretation of the affiliated intersections. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, support and rank in the overgroups. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions, embeddings and syllables in the countable reductions. |
| dependency | [Integral determinant bound](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic coefficient groups satisfy the bound on all finite powers. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | From all integer ranks to the actual division ring and the complex domain assertion. |
| dependency | [Unrestricted equation](Yin_C_A0131_v1.md#which-rationality-is-detected) | Closure equality and deletion for all affiliated inputs of the indicated finitely generated groups. |
| support | [Finite orbit](../literature/pdf/PR26--arxiv-v1.pdf#page=6) | Polishchuk and Ryan, finite-dimensional subspace comparison in Theorem 3.1, pp. 6–7, with the needed estimate proved for the rank closure here. |
| dependency | [Reviewed general approximation](Yin_C_A0458_v1.md#decision-reviewed-general-approximation) | The same rank conclusion and (3) for approximation to the kernel and closed coordinate image. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0401_v1.md#coefficient-descent) | All assertions, proofs, the use of general approximation and scope of each input. |

## Current assessment

[Selected decision](#decision-reviewed-coefficient-descent)

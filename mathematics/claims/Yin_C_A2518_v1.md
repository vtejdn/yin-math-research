---
author: Yin
---

# Repeated words with common endpoints and common group transport

On 30 December 2026 UTC the investigating agent for Yin tested graphical small cancellation in the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I include the consequence for orbits of graph automorphisms and common subgroups.

For [C2006 (14)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs), let the same small set of group elements transport the prescribed columns, allowing any number of extra output cosets.
One would only have to preserve the divisibility on those columns.
This avoids the need to match the full distribution in [C1999](Yin_C_A1999_v1.md#statement) or to have a projection of trace one half as in [C1108](Yin_C_A1108_v1.md#statement).
The test concerns the graph on which the equations are split.
The test below excludes ordinary graphical \(C(3)\) on that graph even when the equations are split and many inputs are deleted.

[C2397](Yin_C_A2397_v1.md#consequences-for-a-circuit-with-exact-divisibility) forces a relation and also long repeated words.
The repeated words there need not belong to the relation.
Here **many words giving the same actual translation must each have many readings**.
We obtain this by stopping the correlation equations of [C2394](Yin_C_A2394_v1.md#correlations-at-one-stage) individually at the first word with few readings, keeping the group Fourier coefficient as in [C2397](Yin_C_A2397_v1.md#endpoint-correlations-with-the-translation-retained).

## Statement

### An estimate for a finite set of inputs

Use the graph and fixed maps \(A_1,\ldots,A_l:V\to W\) of [C2394 (1)](Yin_C_A2394_v1.md#statement), writing \(k=\dim V\ge1\).
Thus \(\dim\sum_i A_i E\ge\dim E\) for every subspace \(E\subseteq V\).
There are \(n\ge1\) input vertices in a finite bipartite graph, each incident to exactly one edge of each color, with at most one edge of each color at an output.
Use \(A_i\otimes U_e\) from input to output on an edge of color \(i\), where \(U_e\) is left translation by an element of a discrete group \(J\).
Write \(Y\) for the resulting rectangular operator.
Use the regular trace summed over all matrix diagonals, without division by \(n\) or \(k\).

Count paths from inputs without immediate reversal, including the empty path at each input.
For a color word \(w\) let \(N_w\) be its number of readings, equivalently the number of possible starts.
For integers \(0\le h<n\) and \(R\ge1\), let \(B\) be the maximum number of paths with the following properties together.

* Their lengths are even and at most \(2R\).
* Each of their words satisfies \(N_w>h\).
* They have the same ordered pair of endpoints and the same transport in \(J\), using inverse translations on reverse edges.

Then \(B\ge1\) and for \(s\ge0\)
\[
 \mathrm t\,\mathbf1_{[0,s]}(|Y|)
 \ \le\ C B\left(h+\frac n{R+1}+Rn s^{2/k}\right),                 \tag{1}
\]
with \(C\) depending only on the fixed maps.
In particular there is no restriction on coincidences between two words which both have at most \(h\) readings.
At a given start a word determines the path, so the \(B\) paths give \(B\) different words.

### Consequences for one set of translations

Use [C2006](Yin_C_A2006_v1.md#statement) with just the exact divisibility and the other hypotheses of [C2397](Yin_C_A2397_v1.md#consequences-for-a-circuit-with-exact-divisibility).
In particular the scalar is injective on the torsion-free overgroup and has integral coefficients of total absolute sum at most \(K\).
The fraction \(0<\theta<3/4\) is fixed.
Take any of the simultaneous splittings (14) of C2006, with \(D\) distinguished inputs and original circuit size \(N\).
Give the edges independent formal labels for the colors, oriented from input to output.

For all sufficiently large depths \(L\) the following conclusions hold with positive constants depending only on \(K\).
After deleting any set of at most \(D/2\) inputs and their incident edges, for each integer \(1\le h\le cD\) there are at least \(cD/h\) distinct even words of length at most \(2\lceil N/h\rceil\) on paths with the same endpoints and the same group transport.
Each word is readable from more than \(h\) remaining inputs.
In particular the remaining graph fails ordinary graphical \(C(3)\).

For essential pieces, use automorphisms preserving the oriented formal labels on the full split graph before deletion.
If this graph satisfies graphical \(Gr(3)\), then for every integer \(h\ge1\)
\[
 \#\{\text{distinguished inputs in orbits of size at most }h\}
                    \le C_K h .                                      \tag{2}
\]
Moreover, for every fixed \(0<\epsilon<1\), all but at most \(\epsilon D+o(D)\) distinguished inputs then have the following property.
Their orbit contains at least \(c_K\epsilon D\) distinct input cosets \(w_i\Gamma\) whose conjugate subgroups \(w_i\Gamma w_i^{-1}\) all contain the same nonsofic subgroup.
The subgroup can depend on the orbit.
No bound on the number of extra outputs is required.

## Argument

### Stopping at the first even prefix with at most \(h\) readings

Use one stage of [C2394 (5)–(6)](Yin_C_A2394_v1.md#correlations-at-one-stage), with propagated space \(D'\) of dimension \(a\), operator \(X\) on the \(D'\)-inputs, forms \(Q_i\), \(H_i=I_{D'}-Q_i\), and row contractions \([M_{ib}]_{b\ne i}\).
Here \(\sum_i Q_i=I_{D'}\).
Take \(p=\mathrm t\,\mathbf1_{[0,u]}(|X|)>0\), \(P=\mathbf1_{[0,u]}(|X|)/p\) and \(Z=XP\).
For an even word \(w\) let \(f(w)\) be the sum over its paths from \(v\) to \(z\) of the matrix of group Fourier coefficients of \(P_{zv}\) at their respective transports.
For odd words use \(Z\) in place of \(P\), writing \(e(w)\) for the resulting matrix and \(e(w)_i\) for its output component \(i\).
The identity of C2394 reads
\[
 Q_i^{1/2}f(w)=
 \sum_{b\ne i} M_{ib} H_b^{1/2} f(wib)+e(wi)_i                       \tag{3}
\]
for every even word \(w\) and color \(i\) different from its last color, allowing all colors at the empty word.
This uses every input edge but allows missing output edges.

Call an even word active when it has more than \(h\) readings.
The empty word is active.
An even word is terminal when it is inactive and deleting its final two colors gives an active word.
The reading count cannot increase upon extension.
Use the weight \(\|H_b^{1/2}f(w)\|_2^2\) for a nonempty even word ending in \(b\), with Hilbert-Schmidt norm, and \(\|f(\varnothing)\|_2^2\) at the root.
Let \(F_j^2\) be the sum of weights of active words of length \(2j\) and all terminal words of length at most \(2j\).
In particular \(F_0\ge a^{-1/2}\) since \(f(\varnothing)\) is positive of trace one.

For level \(j<R\), sum (3) in squared norm over the active words and permitted \(i\), applying the triangle inequality to the direct sum.
The squared left norms at one word sum to its weight.
All two-color extensions enter once on the right, and their weights bound the squared norms of the sums by the row contractions.
Carry the earlier terminal summands through unchanged as extra coordinates on both sides.
We obtain
\[
 F_j\le F_{j+1}+
    \left(\sum_{\substack{|w|=2j,\ w\ \mathrm{active}\\ i\ \mathrm{permitted}}}
                      \|e(wi)\|_2^2\right)^{1/2}.                    \tag{4}
\]

For each ordered pair of endpoints, the squared norms of distinct Fourier coefficients of its block sum to at most the trace of the squared modulus of the block.
Within each word use Cauchy-Schwarz over its readings.
Over all levels through \(R\), the total active weight is at most \(nB\,\mathrm t P^2=nB/p\).
For terminal words, fixing the last two colors determines the last two edges backwards from the end, by proper coloring.
Removing them also determines the transport of the preceding path from the given total transport.
The preceding path is active.
Thus each Fourier coefficient occurs at most \(l(l-1)B\) times among terminal paths, and each terminal word costs at most \(h\) in Cauchy-Schwarz.
Their total weight counted once is at most \(hl(l-1)B/p\).
With one final color removed, the corresponding multiplicity in the errors of (4) is at most \(lB\).
Their squared norm sum over all levels is at most \(nlB\,\mathrm t Z^*Z\le nlB u^2/p\).

Choose \(j\) between zero and \(R\) with active weight at most \(nB/((R+1)p)\).
Using (4) up to this level gives
\[
 p\ \le\ a B
 \left(\sqrt{n/(R+1)+hl(l-1)}+u\sqrt{Rnl}\right)^2 .              \tag{5}
\]
This holds also for \(p=0\).

For the [combination of stages in C2394](Yin_C_A2394_v1.md#combining-the-stages), use the same threshold \(0<u\le1\) at each of the \(b\le k\) stages.
Requiring each transformed input to lie above \(u\) for its stage costs at most the sum of (5) in trace codimension.
On the remaining subspace \(\|x\|\le C_0 u^{-b}\|Yx\|\) with a fixed \(C_0\ge1\).
Take \(u=(2C_0s)^{1/k}\) for \(0<s\le(2C_0)^{-1}\).
Since \(b\le k\), the subspace has zero intersection with the spectral space of \(|Y|\) through \(s\).
Projection onto its orthogonal complement gives (1).
Use the total input trace \(kn\) for larger \(s\), and continuity from above at zero.

### The collision forced by simultaneous divisibility

Assume only the exact divisibility and other hypotheses in the [circuit application of C2397](Yin_C_A2397_v1.md#consequences-for-a-circuit-with-exact-divisibility).
In any simultaneous splitting of [C2006 (14)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs) take together all components having distinguished inputs.
Denote by \(D\) the total number of distinguished inputs and by \(N\) the original circuit size.
One has \(D\to\infty\), \(N\) polynomially bounded in the depth \(L\), and \(N/(DL)\to0\).
Delete any set of at most \(D/2\) inputs and their incident edges.
With \(s=e^{-\theta L/8}\), the remaining matrix normalized by the Euclidean norm of the scalar coefficient list satisfies
\[
               \mathrm t\,\mathbf1_{[0,s]}(|Y|)\ge D/2-o(1).
\]
Indeed [C2397 (8)](Yin_C_A2397_v1.md#how-many-input-directions-survive) applies separately whenever fewer inputs are deleted in a component than its distinguished count.
For the other components the count minus deletions is nonpositive.
The uniform exponentially small errors still tend to zero when summed over at most \(N\) components.
Each input retains all its colors, and there are only finitely many possible normalized lists at fixed integral coefficient sum bound \(K\).

Consequently for some \(c>0\) depending only on \(K\), every integer \(1\le h\le cD\) gives at least \(cD/h\) distinct words with common endpoints and common transport, each readable from more than \(h\) remaining inputs, of even lengths at most \(2\lceil N/h\rceil\).
Use \(k=1\), \(n\le N\) and \(R=\lceil N/h\rceil\) in (1), so the second summand is at most \(h\) and the third is \(o(1)\).
Decrease \(c\) so \(h<n\).
If the endpoints have representatives \(x,y\), the transport of a path of word \(w\) is \(y^{-1}s(w)x\), where \(s(w)\) multiplies the colors in order of action, inverting them backwards.
Thus all these words give one element of the actual overgroup.
The other starts for different words need not agree.

In particular \(h=\lfloor\sqrt D\rfloor\) forces both multiplicities to grow at least as a constant times \(\sqrt D\).
Taking \(h=\lfloor cD/3\rfloor\) forces at least two such paths of length \(O_K(N/D)\).
They give a nonempty reduced closed walk with identity transport after canceling their common terminal segment and cyclically reducing.
Indeed two distinct reduced paths between the same endpoints cannot cancel completely.
Each surviving arc is a subpath of one of the two paths or its reverse.
It still has more than \(h\) distinct readings since a fixed prefix acts injectively on its possible starts and the reversed suffix does as well.

Label the edges by independent formal letters for the colors, oriented from input to output.
The finite graph therefore has a simple circuit consisting of at most two ordinary pieces in the [graphical convention of Gru15](../audits/literature/Gru15/Yin_U001.md#closed-paths-and-the-two-small-cancellation-conditions).
To see this, take a shortest nonempty closed subwalk in the linear concatenation of the two surviving arcs, starting the concatenation at a junction.
This simple circuit need not have identity transport.
The original whole walk has that identity.
Thus ordinary graphical \(C(3)\) already fails on the equations, even after the indicated deletions.
The proper coloring gives a reduced labelling in the stated orientation.
We use the usual distinction between two different readings and two readings inequivalent under labelled graph automorphisms.

### The cost of passing to essential pieces

Assume \(Gr(3)\), which implies that no nontrivial simple circuit is a concatenation of fewer than three essential pieces in the sense of [Gru15](../audits/literature/Gru15/Yin_U001.md#closed-paths-and-the-two-small-cancellation-conditions).
For a connected component containing an input, all its vertices have orbits of equal size in the full graph.
Indeed, a labelled path between any two of them can be followed from every image of its start, and following its reverse gives the inverse bijection between the two orbits.
This also accounts for permutations of isomorphic components.

Take the union of the components with distinguished inputs and orbit size at most \(h\).
Write \(n\) for its input count and \(d_*\) for its distinguished count.
If \(n\le h\) the bound (2) follows immediately.
Otherwise every nonempty word with more than \(h\) readings on this union has two readings with inequivalent starts even in the full graph.
It is an essential piece, as are all its nonempty subpaths and their reversals.
Indeed an automorphism equating two corresponding subpaths would also equate the starts by unique continuation back along the same prefix.

Consequently \(B=1\) in (1) on this union at every radius.
Two distinct paths counted together, allowing one empty path, would give a nonempty reduced closed walk built from at most two such pieces by the cancellation argument above.
As above, a shortest simple circuit within it is also built from at most two such pieces.
This contradicts \(Gr(3)\).
Take \(R=\lceil N/h\rceil\) and \(s=e^{-\theta L/8}\).
By (1) the count is at most \(C_K(2h+o(1))\).
By C2397 (8) summed over these components it is at least \(d_*-o(1)\).
This proves (2) after increasing the constant, uniformly in \(h\).

Apply (2) with \(h=\lfloor\epsilon D/C_K\rfloor\).
By [C2006 (15)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs) all but \(o(D)\) distinguished inputs have nonsofic groups of closed paths.
At each such input \(v\), the actual products of the colors along closed walks, using inverses backwards, form a subgroup of the overgroup conjugate to that group of closed paths.
A labelled graph automorphism carries each walk to one with the same product at the image of \(v\).
The product fixes the corresponding input coset and hence belongs to its conjugate of \(\Gamma\).
This gives a common nonsofic subgroup on the whole orbit, proving the assertion.
It leaves open the case of large orbits with such common stabilizers.

### Remaining scope

The open issue is whether the many representations of one group element can respect [the right module injection of C2006 (3)](Yin_C_A2006_v1.md#the-right-module).
For an attempted construction, group the words with more than \(h\) readings by their endpoints and actual transports.
A uniform upper bound \(o(D/h)\) for the largest class at even one allowed choice of \(h\) excludes that construction.
The simultaneous tuple test of [C2023 (8)](Yin_C_A2023_v1.md#local-consequences) needs small output excess.
Here the output count is unrestricted, but without the hypothesis on essential pieces the different words may have disjoint additional starts.
This leaves the general realization and both torsion-free questions unresolved.

I used local references for all mathematical inputs.
A 30 December 2026 search on malnormal immersions, off-diagonal fiber products and graphical small cancellation returned graph criteria and [arXiv:1407.6850](https://arxiv.org/abs/1407.6850) at search-result level.
Those leads concern intersections or nonunique products and supplied no estimate for the actual transported Fourier coefficients.
The argument uses only the cited project calculations and the two definitions of a piece.

## Current assessment

[Selected decision](#decision-reviewed-common-transport)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:06 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix estimate (1), collisions on the circuit after any allowed deletion, failure of ordinary graphical C(3), orbit bound (2) under Gr(3) and common nonsofic subgroups. |
| argument | [Argument](#argument) | Stopping the correlation equations, counting transported coefficients, combining the stages, and the two uses of circuit pieces. |
| dependency | [C2394](Yin_C_A2394_v1.md#decision-reviewed-matrix-paths) | Subspace hypothesis, row contractions (5), correlation recurrence (6) and combination of stages. |
| dependency | [C2397](Yin_C_A2397_v1.md#decision-reviewed-transport-readings) | Reading a transported Fourier coefficient and the uniform exponential error in (8) after input deletion. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Divisibility and simultaneous splittings (14), size bounds, action of colors on input cosets and the nonsofic groups from (15). |
| support | [Gru15](../audits/literature/Gru15/Yin_U001.md#closed-paths-and-the-two-small-cancellation-conditions) | Ordinary and essential pieces for reduced labellings, Definitions 1.1–1.3. No group presentation embedding theorem is used. |

### Decision reviewed-common-transport

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:12 |
| status | proved |
| reason | Stopping at the first prefix with few readings limits the contribution of later collisions. The remaining large class has both common transport and high reading counts. For essential pieces the same test on components with small orbits forces large common stabilizers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix estimate (1), collisions on the circuit after any allowed deletion, failure of ordinary graphical C(3), orbit bound (2) under Gr(3) and common nonsofic subgroups. |
| argument | [Argument](#argument) | Stopping the correlation equations, counting transported coefficients, combining the stages, and the two uses of circuit pieces. |
| dependency | [C2394](Yin_C_A2394_v1.md#decision-reviewed-matrix-paths) | Subspace hypothesis, row contractions (5), correlation recurrence (6) and combination of stages. |
| dependency | [C2397](Yin_C_A2397_v1.md#decision-reviewed-transport-readings) | Reading a transported Fourier coefficient and the uniform exponential error in (8) after input deletion. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Divisibility and simultaneous splittings (14), size bounds, action of colors on input cosets and the nonsofic groups from (15). |
| support | [Gru15](../audits/literature/Gru15/Yin_U001.md#closed-paths-and-the-two-small-cancellation-conditions) | Ordinary and essential pieces for reduced labellings, Definitions 1.1–1.3. No group presentation embedding theorem is used. |
| review | [R2493](../audits/reviews/Yin_R_A2493_v1.md#finding) | Independent verification of the full statement and proof, including the transported coefficient counts, deletions, both notions of piece and the orbit conclusion. |

---
author: Yin
---

# Independent review of the enlargement of an incidence group

## Finding

At 2026-12-15T17:05 UTC I found the full [statement of C654 v1](../../claims/Yin_C_A0654_v1.md#statement) proved by its [argument](../../claims/Yin_C_A0654_v1.md#argument) in Git blob `4263979dbc6096637456af280277c10ba1649755`.
I reviewed the candidate in an isolated context as an independent agent for Yin with no role in its development.
I first checked the fixed mathematics, the relevant Task contracts, the necessary upstream arguments and the source passages.
I received no proposer discussion, defense or earlier review verdict on this candidate.
Only after forming initial findings did I compare the upstream independent reviews and their bindings.

### Keeping whole copies

Rank subadditivity gives \(T\ge m\ge1\), so \(\delta\) is available and \(4\delta s<1/2\).
There are at least four distinct labels at the chosen point.
Two distinct short cycles meeting or joined through a common label give a connected subgraph with at least two edges outside a spanning tree.
The joining path introduces no new block, so \(b\le g-2\) and \(e\ge b+l+1\) even for overlapping cycles.
Independence between blocks and sampling without replacement inside each block give the bound \(O(L^{b/(g+2)-1})=o(1)\) for each of finitely many types.

The label degree and the count of successes for fixed \(U,U'\) are binomial with the stated means.
The two exponential moment bounds follow by raising the one-block moments to the power \(J\).
The upper tail beats the factor \(L\) since \(sJ/L\ge s L^{e_0}\).
Conditioning on the third label in \(U'\) leaves \(L-u\) choices outside \(U\) for the first label and \(L-u-1\) for the second.
Thus \(\nu/u'\ge(\delta^2/2)L^{e_0}>2g\) eventually, and the total lower tail is bounded by the sum of \(((2L)\exp(-c L^\kappa))^u\) over \(u\ge1\) for some fixed \(c>0\).
This includes singletons.

All deleted neighbors of a label belong to one short cycle if any exist.
The loss is at most \(g/2\) there and at most \(gL/2=o(J)\) overall.
Counting lost successes by their third label leaves more than \(gu'/2\) successes for every tested pair.
In particular each label has several distinct neighbors after replacement, and equality of two neighbor sets would force a four-cycle.
Indeed, a simple cycle using several copies compresses to a closed walk without immediate reversals, since successive runs have different blocks and each run has distinct endpoint labels.
Its length cannot increase, so the two girth bounds suffice.
Every component has a label, and a component with at most half the labels contradicts the surviving test with \(U'=U\) at the distinguished point.
This works even for disconnected input.

### Injectivity of a whole copy

I checked [Jaikin-Zapirain, arXiv:2611.08268v1, Proposition 3.1, pp. 8–10](../../literature/pdf/JZ26.pdf#page=8) including the three link descriptions.
Distinct lines in \(C_\ell^2\) intersect trivially, and both graphs have finite local data and girth at least fourteen.
I accept the Euclidean developments, local embeddings and hyperbolic conclusion at the [recorded scope](../literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters), without reauditing the general developability theorem.
The local embeddings alone would not give injectivity of \(N\to G\).

Use the same Euclidean triangle in both developments.
The map on simplex cosets is well defined before knowing injectivity, since the maps of local groups respect every face inclusion.
At each point vertex its map on links preserves all the element and coset vertices and their edges.
At a line vertex the only new link vertices are on the side indexed by incident points, so an excursion returning to a different old direction costs at least \(\pi\).
At a cone vertex a shortest shortcut of length less than \(\pi\) would have an excursion between distinct old labels using fewer than six edges outside the old copy.
Compressing its runs and closing through the old block adds at most two edges and introduces no reversal, since both exterior end blocks differ from the old block.
The resulting walk would contain a cycle of length less than eight.
This also excludes a short connection between different components of the old link.
Whole link edges are retained, and extra arcs in the link at an interior edge point cost \(\pi\) between endpoints.
These checks preserve the threshold \(\pi\) for all directions, including interior points of link edges.

I checked [Osajda and Przytycki, Forum of Mathematics, Pi 10 (2022), e25, p. 1](../../literature/pdf/OP22.pdf#page=1) and [Theorem 2.2 and the angle comparison, pp. 3–4](../../literature/pdf/OP22.pdf#page=3).
The finitely many Euclidean shapes give completeness, also after subdivision, which preserves angular lengths.
I accept the stated criterion and the truncation of link distance at \(\pi\) without reauditing their cited proofs.
Straight segments in each closed simplex are locally geodesic, including along the common edge of Euclidean half-planes, hence geodesic by the criterion.
Uniqueness gives convexity, so local finiteness and compactness give a finite subdivision of a geodesic between cone translates into straight segments.
The image preserves their lengths and has Alexandrov angle \(\pi\) at every break, hence is geodesic.
Distinct elements of \(N\) translate the cone vertex to distinct vertices because its stabilizer is trivial.
Their images under \(N\to G\) must differ since equivariance and the geodesic calculation preserve that positive distance.

### Propagation and the three witnesses

As long as any labels remain unselected, the surviving test forces the next unselected count strictly below \(L^{-\kappa}\) times the current one.
Starting with at least \(\delta L\) selected makes every test admissible, and \((2g+4)\kappa=1\) forces the last count below one.
Two distinct local lines span \(K_v\), so each round at most doubles the word length for all elements on the selected lines.
The killed set is closed and cannot be all labels in a nontrivial image because the lines generate \(G\).

Any set of fewer than \(\delta L\) labels touches at most \(4\delta sJ_0\) blocks for large \(L\).
For the killed set, every untouched block retains all its local groups since each nonidentity local element lies on a line of prime order.
The deficit there is \(\gamma\), and a touched block loses at most \(T\) from this amount.
The total deficit is at least \(J_0(\gamma-4\delta sT)>J_0\gamma/2\), proving (1).
For arbitrary \(Z\) the corresponding sum is
\[
  \sum_{i,v} \frac{r_v(1+(\ell-1)c_{i,v})}{\ell^2}
     =\frac{J_0T+\lambda(Z)}{\ell^2}.
\]
In a touched block the contribution is at most \(T\) because \(1+(\ell-1)(\ell+1)=\ell^2\).
The same estimate therefore excludes \(\lambda(Z)\ge J_0(m\ell^2-T)\) for every small set, including sets that cannot occur as killed sets.

The separate coordinate summands preserve ranks and make the identity and every line sum hold blockwise.
I checked [C644 (1)–(5)](../../claims/Yin_C_A0644_v1.md#reduction-to-a-finite-family-of-cyclic-subgroups) with [R595](Yin_R_A0595_v1.md#finding) and [C464](../../claims/Yin_C_A0464_v1.md#integral-elimination) with [R406](Yin_R_A0406_v1.md#finding), including the reviewed [bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Summing the line equations gives \(\ell=-1\) in the coefficient field, so the line partition gives the identity through the diagonal of vertex averages, omitting zero ranks.
Choose the rank factorizations, restriction of scalars and integral lifts once over \(G\) for each admissible \(k\).
Every group map preserves the rational inverse, the congruence and the elimination identities, and equal fibres give trace \(1/|\psi(K_{i,v})|\) for each image average.
With the summed matrix trace the two pivots contribute \(kh\log p\) times the sum in (1) and \(-khJ_0m\log p\), respectively.
The shears contribute zero and the inverse excludes zero singular values.
The middle factor of the fixed \(S\) has range dimension \(h\) times that same sum, bounding the final rank by polar decomposition.
Subtracting from \(hJ_0m\) gives (2) for the same matrices in every indicated target, with sizes \(hJ_0(T+m)\) and \(hJ_0m\).

Local injectivity gives \(G\ne1\).
I checked [C652](../../claims/Yin_C_A0652_v1.md#statement) with [R603](Yin_R_A0603_v1.md#finding) for the unchanged split comparisons, prime-field descent and exact defect ideal.
Here \(d=L\), \(W=(\ell^2-1)J_0T\) and \(M=2^{2g+4}\), so \(r=4WL^2M\) and \(a=1+Lr(1+\lceil\log_2 L\rceil)\).
The inequality for every nontrivial image and the word bound just verified give the hypotheses for the identity quotient of the enlarged presentation.
Its augmentation ideal is nonzero, hence so is its tensor power over the field.
This gives failure of stable finiteness on \(G^a\) with the stated pair and persistence.

### Source and Task limits

I found the source identifications adequate for the steps used.
[Kun, arXiv:0706.1701v2, Section 4, Lemma 10, pp. 8–9](../../literature/pdf/Kun13--arxiv-v2.pdf#page=8) samples tuples independently and removes elements covered by short cycles or of high degree.
This is a method comparison only.
The uniform survival estimates after deleting whole blocks and the embedding of \(N\) are proved in C654.
The construction needs no affine realization and gives no conclusion about extension of hyperlinear images, existence of a nontrivial hyperlinear image of \(G\), or failure on \(N^a\).
This review covers neither Task completion nor stable finiteness on a single copy.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0654_v1.md#statement) | All input systems, sufficiently large label counts, girth, connectivity, embeddings, nontrivial images, uniform matrices and the direct power. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0654_v1.md#argument) | Whole argument including deletion losses, link distances, propagation, arbitrary weighted sets and all three witness constructions. |
| [Finding](#finding) | [JZ26](../literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters) | Proposition 3.1, locally finite developments, local maps, link descriptions and hyperbolicity. |
| [Finding](#finding) | [OP22](../../literature/pdf/OP22.pdf#page=3) | Completeness on p. 1, Theorem 2.2 and the angle rule on pp. 3–4. |
| [Finding](#finding) | [C464](../../claims/Yin_C_A0464_v1.md#integral-elimination) | Corner lifts, rational inverse, scalar restriction and invertible determinant calculation. |
| [Finding](#finding) | [C644](../../claims/Yin_C_A0644_v1.md#statement) | Finite data, line identity, trace, integral pivot and nullity in (1)–(5). |
| [Finding](#finding) | [C652](../../claims/Yin_C_A0652_v1.md#statement) | Hypotheses for every image and every heavy set, word bound, exponent, defect ideal and persistence. |
| [Finding](#finding) | [Kun](../../literature/pdf/Kun13--arxiv-v2.pdf#page=8) | Sampling and deletion comparison in Lemma 10 only. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Determinant convention and absence of a hyperlinearity conclusion. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Trace, omitted zero, evaluation obstruction and distinction between one group and its powers. |

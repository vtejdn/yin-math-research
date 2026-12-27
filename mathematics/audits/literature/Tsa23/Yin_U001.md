---
author: Yin
---

# The graph size and rank in the density-model comparison

<a id="tsa23-u001"></a>
## The rank clause in the preprint

I read [arXiv v2, Section 2.1, p. 6](../../../literature/pdf/Tsa23--arxiv-v2.pdf#page=6), [Theorem 5.1 on p. 20](../../../literature/pdf/Tsa23--arxiv-v2.pdf#page=20) and the [application of Lemma 5.3 on p. 22](../../../literature/pdf/Tsa23--arxiv-v2.pdf#page=22).
The theorem treats the density model on \(m\) generators.
For \(1\le r<m\) its threshold is \(d_r=\min(1/2,1-\log_{2m-1}(2r-1))\).
Below this threshold it states a simultaneous bi-Lipschitz conclusion for the universal covers of reduced labelled graphs with first Betti number at most \(r\) and at most \((d_r-d)\ell/5\) edges, where \(d\) is the density and \(\ell\) the length parameter.
The local argument controls which share of a short diagram boundary can be read on such a graph.
It then uses the hyperbolicity scale to control longer geodesics.

In the additional subgroup conclusion on p. 20 the text says rank \(r\) even under \(b_1(\Gamma)\le r\).
With the definition of generation by a graph on p. 6, the conclusion supplied by the embedding has rank **\(b_1(\Gamma)\)**.
Indeed its fundamental group injects because a nontrivial reduced loop lifts to a path with distinct endpoints, and the image is the indicated subgroup up to conjugacy.
For \(m=3,\ r=2,\ d=0\) the graph with one vertex and one loop labelled by one generator meets both bounds for all sufficiently large \(\ell\).
Its image is cyclic and cannot be free of rank two.
This issue leaves the embedding statement and the prescribed \(r\)-letter example distinct from the overstatement for smaller graphs.

The paper was located through a Crossref search on the Freiheitssatz in random groups and a DOI lookup in OpenAlex.
This comparison uses the [specified preprint](readme.md#yin) only.
I have not checked the journal wording, audited the diagram count or inferred a result for the matching model from the density model.

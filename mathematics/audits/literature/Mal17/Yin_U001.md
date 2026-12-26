---
author: Yin
---

# Male's colored tree count at maximal edge number

<a id="mal17-u001"></a>
## The endpoint in Definition 2.5

The inspected edition is [Mal17, arXiv:1209.2366v1](readme.md#yin), pp. 3 and 9–10.
On 2026-12-26 the independent reviewer of a [polynomial comparison](../../reviews/Yin_R_F0541_v1.md#finding) identified the endpoint problem.
The main agent checked the rendered p. 9 and the adjacent parameter and moment statements.

Definition 1.2 uses a Hermitian heavy Wigner matrix \(X_N\) with independent centered entries on one triangle.
For the common off-diagonal law \(\mu_N\) of \(\sqrt N X_N(i,l)\), the limiting parameter \(a_k\) is the limit of \(N^{1-k}\int |z|^{2k}\,d\mu_N(z)\).
For example take independent symmetric signs divided by \(\sqrt N\) off the diagonal and zero on the diagonal, with the Hermitian reflection.
This meets conjugation invariance, the moment assumptions and the diagonal bound in that definition.
It gives \(a_1=1\) and \(\mathbb E\operatorname{tr}_N X_N^2=(N-1)/N\).

In Definition 2.5 the rooted tree of a closed walk of length \(L\) is required to have strictly fewer than \(\lfloor L/2\rfloor\) edges.
The walk traverses edges of the tree and each edge has a single color.
The weight in Definition 2.6, (2.2), uses that color's parameter indexed by half the number of traversals.
At \(L=2\) take just one Wigner color and the intervening factors equal to the identity.
The strict bound allows zero edges only, hence no such two-step walk.
The sum in Proposition 2.8, (2.4), would give zero under this reading, contradicting both the preceding direct computation and Corollary 2.9(1).

Every used tree edge separates the vertices into two sets, so a closed walk crosses it equally often in each direction and at least twice.
This gives the nonstrict bound \(\#E\le\lfloor L/2\rfloor\), attained already by going out and back along one edge.
The one-edge example identifies a genuine endpoint omission in this preprint wording.
It provides no judgment on the rest of the traffic proof, the journal wording or any author correction.
The [heterogeneous trace comparison](../../../claims/Yin_C_F0538_v1.md#walks) counts all vertex partitions directly and includes equality.

---
author: Yin
---
<a id="blt26-u001"></a>
# The two covers and the determinant in the edge variables

I checked [BLT26 v1](readme.md#yin), pp. 1–6, 9, 12–15, 19–20 and selected proof passages on pp. 22–27, for [A0006 v2](../../../tasks/Yin_T_A0006_v2.md#contract).
The local question concerns the full integral of the logarithm at one energy, including its sign for integral group matrices.
The interval estimate in the paper does not by itself give that conclusion.

## Voltage assignments and the two traces

Use the [Schrödinger operator on p. 1](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=1) on a finite graph with vertex set \(V\), allowing loops and multiple edges.
Choose one orientation per edge.
For \(e\) from \(i\) to \(j\), put \(w_e\ne0\) in position \((i,j)\) and its complex conjugate in position \((j,i)\), adding both for a loop.
Add a real diagonal potential.
In [Definition 2.1, p. 5](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=5), a voltage assignment in a group \(\Gamma\) labels the oriented edges by \(g_e\), using \(g_e^{-1}\) on reversal.
The derived graph on \(V\times\Gamma\) lifts the edge from \((i,x)\) to \((j,xg_e)\).
Left translations act on the fiber.
The lifted operator takes the \(j\)-value at \(xg_e\) to the \(i\)-value at \(x\) with weight \(w_e\).
Inverting the group index turns \(f(xg_e)\) into left convolution by \(g_e\) in the new coordinates.
This preserves the identity diagonal and accounts for the convention in local calculations.

The spectral measure in [Definition 2.11, p. 9](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=9) uses the group trace summed over the vertex coordinates and divided by \(|V|\), as in (1) on p. 1.
For the local logarithm over a group ring I keep the sum without division.
[Page 6](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=6) explains the assignment from a spanning tree and a choice of lifts.
It also discusses the free abelian label group on the edges, with its independent basis labels and reversed signs on reverse edges.
The components of this derived graph give the maximal abelian cover.
Equivalently, on closed walks the abelian covering records the integer counts of the oriented edges minus the reverse counts.
The signs of the chosen basis labels do not affect the vanishing test.
Thus if a covering map factors through this cover, a closed walk upstairs projects to a walk with every such count zero.

## Magnetic Schrödinger operators

In [Definition 4.3, p. 13](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=13), the magnetic matrix \(H(z)\) uses \(w_e z_e\) in place of each oriented coefficient, with \(z_e\) an independent unit complex variable and conjugation on the reverse.
The real potential stays fixed.
Write \(\phi_G(x,z)=\det(xI-H(z))\).
The Fourier calculation on pp. 13–14 gives this family on the product torus from the independent abelian edge labels.
The proof of Theorem 4.1 on p. 14 calculates the atom by the generic nullity here, divided by \(|V|\).
In particular, nonzero Laurent minors have zero sets of Haar measure zero, by induction on the variables.
The determinant expansion (8) uses disjoint cycles with oriented monomials and a remaining matching polynomial.
A term traversing an edge in both directions contributes no phase.

## Comparison with the main result

[Theorem 1.1, p. 2](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=2) assumes a connected normal cover of a finite connected graph and factorization of its covering map through the maximal abelian cover.
It gives equality of the masses of atoms with the maximal abelian cover and a bound on the difference of masses of small closed intervals by an inverse positive power of the logarithm of the reciprocal length.
Its formulas for the atoms use Aomoto sets and roots of matching polynomials after cycle deletion.
[Section 6.1, pp. 19–25](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=19) distinguishes the case in which \(\phi_G(\theta,z)\) is a nonzero constant in \(z\).
Theorem 6.3 gives a spectral gap at the indicated energy in this case for graphs with cycles.
The argument seeks a subgraph at a bridge and uses inverse blocks on the vertex deletions in the subsequent elimination.
This motivates a direct calculation with the symbolic inverse and the logarithm.
[Proposition 6.11, p. 25](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=25) and the application on p. 27 refer to Lemma 1 and Theorem 4 of [Bor26](../Bor26/readme.md#yin).
They do not supply a proof of Bor26 Theorem 3.

The inspection on 30 December 2026 UTC covered these interfaces and selected arguments.
I did not check the full matching-theoretic induction, the full proof of Theorem 1.1, the cited proofs from earlier papers or the appendix.
The atom statement and the spectral gap are comparison points for the local argument.
No global regularity estimate or determinant sign is being attributed to that source beyond its stated scope.

## Connectedness in Proposition 7.1

On 31 December 2026 UTC I checked the first Betti number convention on [p. 3](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=3), the description of Proposition 7.1 on [p. 4](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=4), Remark 2.2 and the voltage conventions on [pp. 5–6](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=5), and the statement and full construction on [pp. 30–31](../../../literature/pdf/BLT26--arxiv-v1.pdf#page=30).
The [official history](https://arxiv.org/abs/2609.36341) listed only v1.
I also searched by title, arXiv number, proposition, generators, abelianization and correction.
I found no published clarification in that search.

Write \(b\) for the free rank of the abelianization of a finitely generated group \(\Gamma\).
For a finite connected graph \(G\) use \(b_1(G)=|E|-|V|+1\).
The proposition concerns a group with an infinite-order element in its commutator subgroup and asks for different point spectra for adjacency with labels in \(\Gamma\) and with their abelianizations, at \(b_1(G)=b+1\).
Here the cover from the abelianized labels need not be the maximal abelian cover of the base graph.

The statement on p. 30 specifies connectedness of the base.
Page 4 explicitly describes both lifts as connected.
That distinction matters, since p. 6 also admits disconnected derived graphs.
By Remark 2.2, connectedness requires the closed walk products based at one vertex to generate the voltage group.
A spanning tree leaves only \(b_1(G)\) generators for those products.

The proof on p. 30 uses \(r\) given generators and a further commutator-subgroup label, then subdivides the last loop to length four.
The equations on the preimages of this loop in the two covers give the stated spectral difference, since they are infinite paths on one side and four-cycles on the other.
The subdivision preserves the rank of the bouquet, which is \(r+1\).
This gives the announced numerical value only if \(r=b\).
The genus-two surface presentation on p. 31 does have four generators and free abelianization of rank four.
The issue with the general parameter does not affect that calculation or the maximal-rank hypothesis of Theorem 1.1.

[C2639](../../../claims/Yin_C_A2639_v1.md#statement) separates the two readings, gives a torsion-free obstruction to the connected assertion and calculates the sharp minimum in the nonabelian torsion-free case.

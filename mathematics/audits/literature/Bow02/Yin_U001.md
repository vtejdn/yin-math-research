---
author: Yin
---

# Coends and the splitting alternative for a two-ended subgroup

<a id="bow02-u001"></a>
## Bowditch's weak annulus theorem

On 29 December 2026 UTC I checked the following input for Yin in the [January 2001 revision](readme.md#yin).
I searched for a splitting criterion for a finitely generated group with a cyclic subgroup whose coset graph has more than one end, for the remaining amenable case of [A0006](../../../tasks/Yin_T_A0006_v2.md#contract).

### Coends

Use [Section 1, pp. 2–3](../../../literature/pdf/Bow02--author-2001.pdf#page=2).
Two subgroups are commensurate when their intersection has finite index in both.
The commensurator of \(J\le L\) consists of all \(x\in L\) such that \(xJx^{-1}\) and \(J\) are commensurate.
The subgroup \(J\) is self-commensurating if this commensurator equals \(J\).

Let \(L\) act properly discontinuously on a connected locally finite graph \(X\) with one end.
For the application take the Cayley graph for a finite generating set and use a two-ended subgroup \(J\).
Order the \(J\)-invariant subgraphs \(A\) with finite quotient by inclusion.
For each \(A\), keep the components of \(X\setminus A\) that are contained in no \(J\)-invariant subgraph with finite quotient.
An increase of \(A\) gives a map back to the earlier set of components by containment.
A coend is an element of the inverse limit, that is, a coherent choice of one such component at each stage.
The subgroup has codimension one in this sense when there are at least two coends.
For a finitely generated one-ended group the paper uses the action on a Cayley graph to measure this invariant.
In applying the result one must check this coend condition even if the argument starts with an ordinary end of a quotient graph.

### The alternative

Let \(L\) be finitely generated and one-ended and let \(J\) be a two-ended, self-commensurating subgroup of codimension one.
[Proposition 14.3, p. 30](../../../literature/pdf/Bow02--author-2001.pdf#page=30) states that either \(L\) has a subgroup of finite index isomorphic to the fundamental group of a closed surface, or \(L\) splits nontrivially over a two-ended subgroup.
The surface interpretation of the planar case is given on [p. 8](../../../literature/pdf/Bow02--author-2001.pdf#page=8) and just before [Theorem 13.1, p. 27](../../../literature/pdf/Bow02--author-2001.pdf#page=27).
The splitting conclusion does not identify its edge group with \(J\).

I accept Proposition 14.3 as an established external input with these hypotheses.
I read its statement and deduction from [Proposition 14.1, p. 29](../../../literature/pdf/Bow02--author-2001.pdf#page=29) for the single conjugacy class and checked the roles of the discrete cactus in Proposition 11.1 and of the single Fuchsian vertex in the discussion after Proposition 7.2.
The wording of Proposition 14.1 about conjugacy to a vertex group is stronger than the containment at the end of its proof.
I use only the explicit alternative of Proposition 14.3.
The case of a single crossing component gives the surface alternative, and the other conclusion needed here is just existence of a nontrivial splitting over some two-ended group.
I did not recheck the full constructions, the convergence group input or the proofs of Propositions 7.2 and 11.1.
A search under the title, author, theorem number and corrections found no objection to this use.
Consequences for amenable groups, coset graphs and cyclic fractions require separate arguments.

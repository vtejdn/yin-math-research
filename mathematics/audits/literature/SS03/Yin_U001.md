---
author: Yin
---

# Splitting over a subgroup commensurable with a given cyclic subgroup

<a id="ss03-u001"></a>
## Scott and Swarup, Theorem 8.3

On 29 December 2026 UTC I checked the following input for Yin in the [2003 edition](readme.md#yin).
For the two cyclic differences on [A0006](../../../tasks/Yin_T_A0006_v2.md#contract) one must allow cyclic stabilizers of infinite index in their commensurators.
The [self-commensurating case](../Bow02/Yin_U001.md#the-alternative) has a different hypothesis.

### Ends of a pair

By [pp. 17–18](../../../literature/pdf/SS03.pdf#page=24), for a finitely generated group \(L\) and a subgroup \(D\), the condition \(e(L,D)\ge2\) means that \(D\backslash L\) has a subset with infinite complement and infinite cardinality whose symmetric difference with every right translate is finite.
Equivalently it has such a subset with finite edge boundary in the quotient Cayley graph for a finite generating set.
Inversion gives the same test using left multiplication on \(L/D\).
The inverse image in \(L\) in the first convention is called a nontrivial \(D\)-almost invariant set.
As specified on [pp. 18–19](../../../literature/pdf/SS03.pdf#page=25), splitting over \(E\) means a free product with amalgamation over \(E\) with both inclusions proper, or an HNN extension with associated subgroup \(E\).

### The splitting

The [opening of Chapter 8](../../../literature/pdf/SS03.pdf#page=116) calls the commensuriser large if \([\operatorname{Comm}_L(D):D]\) is infinite.
Here the [commensurator](../Bow02/Yin_U001.md#coends) is taken in \(L\).
In [Theorem 8.3, p. 112](../../../literature/pdf/SS03.pdf#page=119), let \(L\) be one-ended and finitely generated, with no splitting over a virtually polycyclic group of Hirsch length less than \(n\).
If \(D\le L\) is virtually polycyclic of Hirsch length \(n\), has large commensuriser and satisfies \(e(L,D)\ge 2\), then \(L\) splits over a subgroup commensurable with \(D\).
For \(D\) infinite cyclic take \(n=1\).
The prohibited edge groups are then the finite groups.
No finite presentation is assumed in this statement.

I accept the stated theorem for this use.
I checked the hypotheses, the quotient and the meaning of splitting, including the direction of the index and the inequality in the scan.
The text immediately around the theorem attributes the combined result to Dunwoody–Roller and Dunwoody–Swenson, [references 13 and 15 on p. 230](../../../literature/pdf/SS03.pdf#page=237), and notes the dependence in their argument for Theorem 8.2.
I did not recheck those proofs.
A search for corrections affecting this splitting statement turned up no specific objection.
I could not inspect the separate errata at the old Michigan address.
The authors give a [correction to the proof of Theorem 8.2 on pp. 145–146 of SS25](../../../literature/pdf/SS25.pdf#page=145).
They require proper refinements for accessibility and weaken the assertion about conjugacy of an edge splitting.
They explain why the next step of that proof still follows.
I found no change to the statement of Theorem 8.3 there.
The same appendix on pp. 143–145 identifies false statements elsewhere, including Theorems 10.8, 12.6, 13.15 and 14.11.
For a splitting alternative with no commensuriser hypothesis see [SS25, Yin U001](../SS25/Yin_U001.md#ss25-u001).
The passage from a cocycle to the coset cut and the implications of amenability for the splitting require separate arguments.

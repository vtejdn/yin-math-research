---
author: Yin
---

# Removing the cyclic restriction on nilpotent subgroups

For A0006 v2 along S49, the extraction after C2549 (7) gives a coset of a finitely generated nilpotent subgroup with a central series of **cyclic factors** of length at most \(R=u^{11560000}\).
This uses the triangular ordering on pp. 1–2 and 33 of Gupta v2, also recorded in Gup26 U001, where \(u=\max(2^{32},\lceil\log_2 K\rceil)\).

Assume stabilizers of commensurability classes of nontrivial finitely generated abelian subgroups are cyclic in the abstract free group acting by the two automorphisms.
Then this holds also for the nilpotent subgroups above by taking centers.
The center of any finite-index subgroup is the intersection with the center by unique roots in torsion-free nilpotent groups, using the order in C2549.
Use the maximum length \(h\) of an ascending chain of subgroups with every index infinite.
This is at most the length of a series of cyclic factors by passing to each factor.
Such groups have the ascending chain condition on subgroups, and infinite index reduces \(h\).

For a starting nonidentity label let \(b_n(h)\) bound the probability of landing in any coset of such a group of length parameter at most \(h\) after \(n\) random positive letters.
Use \(b_n(0)\le2^{1-n}\) by the cyclic stabilizer of the class of a cyclic group.
Split the word with \(i\) letters applied last.
For each prefix \(u\) of that length, write \(p_u\) for the probability of the suffix image landing in \(u^{-1}(xL)\).
If \(p_u>2 b_{n-i}(h-1)\) then \(h+1\) independent suffix images all land there and their differences from the first generate a finite-index subgroup of \(u^{-1}L\) with probability at least \((p_u/2)^{h+1}\).
At each step where the generated subgroup still has infinite index take a maximal overgroup containing it with finite index.
This choice exists by the ascending chain condition and still has infinite index in the target.
Avoid its translate by the first label.
Each such choice gives a new infinite-index step for the generated subgroup.
For any resulting tuple the commensurability class of \(u^{-1}L\) is determined, so at most two prefixes can work.
This gives
\[
 b_n(h)\le 2b_{n-i}(h-1)+2(2^{1-i})^{1/(h+1)}
             \le 2^{h+4-n/(h+1)^2}
\]
where the displayed final estimate uses iteration with the same \(i=\lfloor n/(h+1)\rfloor\).
Together with Gupta this gives a summable logarithmic tail since \(h\le u^{r/2}\), \(r=23120000\), and the loss in the lower coset count is only \(2^{O(u^r)}\).
More generally one can impose exponential decay of the probability of transport between two abelian commensurability classes and a separate bound on the point multiplicity of the support labels.

Use the rationalized abelianization for the selection in the preceding paragraph.
A maximal finite-index enlargement by itself does not justify the assertion about an element outside it without a further argument excluding incomparable enlargements.
Instead avoid the preimage of the span of the differences so far until this span is full, which takes at most \(h\) steps and has the claimed probabilities.
Full span implies finite index by induction on the nilpotence class, passing to the quotient by the last lower central term and taking powers in commutators generating that term.
That argument is included in the fixed proof.

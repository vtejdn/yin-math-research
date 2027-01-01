---
author: Yin
---

# Extending the unit comparison by nearly invariant cosets and by marked covers

For A0006 v2 along S49, try to enlarge the class in C1580 at the limit of marked quotients.
The preceding tests treat two spans of subgroup cosets and the columns for which they suffice.
A new input is to keep the entire division ring as a left vector space over one of its subgroup division rings.

## Nearly invariant sets

Let \(R=F*L\subseteq D\) have the hypotheses of [C2823](../claims/Yin_C_A2823_v1.md#statement), including the calculation rule for \(R\to B\).
If \(D_H\) already embeds by this evaluation then \(P_H=D_H R\) has a right \(R\)-linear map to \(B\) taking every nonzero element to a unit.
It does not have to be a ring.
Use a nonempty finite set \(S\) of right cosets of \(H\) and its span \(V\) of dimension \(|S|\) over \(D_H\).
For \(a\in D\) write
\[
           b(a)=\dim_{D_H}(V+V a)-\dim_{D_H}V .
\]
This boundary is subadditive under addition and multiplication by the triangle inequality for directed differences of subspaces.
For a nonzero \(a\) it is unchanged by inversion, since right multiplication is an automorphism and the two spaces have the same dimension.
Thus a fixed finite list of \(a\)'s with prescribed expressions has total boundary at most the sum of the boundaries for the leaf occurrences.
If \(S\) is sufficiently invariant for these labels, there is one nonzero \(v\in V\) with all \(v a\in V\).

Apply this to a written rational expression successful in \(D\) and all the prefixes required to telescope it.
For a product use the first input followed by the second with the preceding product as prefix.
For an inverse of a value \(b\), use \(b^{-1}\) as a prefix for the operand.
Evaluation on \(v\) and all these shifted vectors proves the entire expression succeeds in \(B\) and preserves zeros.
A nonzero expression gives a unit in \(B\) since both \(v\) and its nonzero final multiple do.
Only subgroups with almost invariant coset sets for finite data are needed, possibly varying with the expression.
This extends the comparison through arbitrary coamenable subgroups even without commensuration, unlike a ring of finite coset sums.
Compare the analytic compression problem in [C134](../claims/Yin_C_A0134_v1.md#statement) and [C1968](../claims/Yin_C_A1968_v1.md#the-radical).

## Marked covers

Another way to use information about the images of subgroups is to take a sequence of marked covers \(P_i\to L\) tending to \(L\) by finite word tests.
Suppose each \(P_i\) acts without inversions on a tree with vertex stabilizers mapping into subgroups already satisfying the comparison in \(L\).
Use the graph ring of their image division rings with a stable unit for each remaining edge as in C1580.
The fundamental ring is a semifir.
The pullback \(F*P_i\) maps to that ring with both evaluations induced by the projections of the labels to \(L\).
No injectivity on the original stabilizers is actually needed.
An ultralimit of the inner ranks gives a Sylvester matrix rank on \(R\) dominating that of \(D\).
Maximality forces equality and the ranks are integral, so a fixed bordered rank over \(R\) gives the same factorization width over all sufficiently good covers.
This transfers zeros in the original comparison.
I checked the local graph construction, the tree and coamenable tests, and the literature notes on graphs and Hughes freeness.
A search on approximations by graphs of groups pointed back to the known permanence results but supplied no additional input for this passage.

## The combined class

Close the trivial group under directed unions, almost invariant coset sets for varying earlier subgroups, and marked covers of finitely generated groups with tree actions whose vertex images are earlier subgroups.
Require local indicability at each resulting group.
The class contains the locally indicable part of C1580 and is closed under subgroups by decomposing coset sets into orbits and by restricting a cover to fixed lifts of generators.
C2831 and C2832 then give the full extension for this class, and the argument of C1587 works on its compact families.
For the remaining test the limit in C2833 escapes the combined class.
The two pairs of commuting generating lists persist in sufficiently accurate marked covers.
For the coset rule use the uniform spectral gap of C2834 on the copy of the wreath product.
A common finite set of labels and a fixed accuracy prevent using any subgroup containing no copy of that limit.

---
author: Yin
---

# Cutting a recognizable series into cosets before transferring its coefficients

On 31 December 2026 UTC I continued A0006 v2 on S49.
The rectangle argument of D311 led to a general finite-state cutting argument.
This does not need free directions for the first cut.

## A finite cover

Let \(f(w)=u M_w v\) be recognizable with finite complex matrices on a finite alphabet.
There is a homomorphism from words to an arbitrary group \(G\).
Assume every nonzero word belongs by its label to the union of finitely many left cosets \(g_i H_i\).
Then there are finite lists of right cosets \(H_i h\), one list per \(i\), such that every nonzero word has at least one covering \(i\) for which all prefix positions \(H_i g_i^{-1}\rho(p)\) stay in the list.

If false take a sequence of nonzero words on which each relevant list must grow.
Use finite exhaustions on the countable set of reachable positions.
Pass to a subsequence with the same set of covering indices.
For each such index in each word choose a cut escaping the growing lists.
Sort the cuts in a fixed order after subselection, obtaining a fixed number of chunks.
Color strictly increasing tuples of word indices, using the first chunk from the first word and so on, by a covering index of the product if its coefficient is nonzero, or zero otherwise.
On an infinite homogeneous subsequence the color cannot be zero.
Indeed the span of each chunk's matrix values on a tail stabilizes in finite dimension.
A multilinear form vanishing on all strictly increasing tuples must then vanish on late diagonal tuples by successively extending from the last slot.

If the color is \(i\), all strictly increasing products end in \(H_i\) starting from the right coset \(H_i g_i^{-1}\).
All partial products of the same length along such tuples therefore reach a single right coset.
Any two can be followed by the same later suffix and right multiplication is bijective.
Hence at every slot all late matrices of group labels send the prescribed preceding coset to the prescribed following one.
This includes each late diagonal product.
It puts the color in the fixed set of relevant indices and forces a fixed position at its escaping cut, a contradiction.

## Elimination between free groups

Assign each nonzero word to the first successful list by disjoint regular languages.
Along a successful run the group label belongs to \(g_i K_i\) for a finitely generated \(K_i\le H_i\), by tracking representatives and multiplying finitely many transition labels in \(H_i\).
The weighted series on that piece can also be represented on these transition labels, up to a constant initial or final correction.
If it was injectively labeled on its nonzero words, this remains so, and square summability is retained.

For a finite sum of translates of square summable recognizable series on free groups, suppose the surviving subgroup is \(H\).
Every nonzero word of the first series lies either in \(H\) or in another branch coset.
A piece assigned to \(H\) uses only a finitely generated part of \(H\).
Assign each other piece to the corresponding branch.
The new series is rational over the target free group by C2138.
It is still square summable.
To return to reduced words, either prove boundedness using the crossing cut of C406 v2, or retain the finite crossing ranks on finite blocks of an unbounded square summable rational operator.
Thus elimination can continue until the last branch.
A single arbitrary first branch with injective labels would be allowed.
The missing bridge here is the precise reduced-word assertion for square summable transfers.

## First visit to a prescribed vertex

There is a direct proof of the free group bridge, even without a norm hypothesis.
Allow a representation on words with finitely many nonzero words per label in a finitely generated free group.
Expand each letter into a fixed path of individual steps and stays by a finite-state expansion, tagging its steps to retain a unique reading.
For any reduced product \(u v\) without cancellation, every path with that endpoint must visit \(u\) in the free tree.
Split at the first visit there.
The left words are exactly first hits of \(u\), and the right words have product \(v\).
On any finite rectangle with no cancellation take just enough of each list to include all nonzero full words for that rectangle.
Every included pair still concatenates with the prescribed first hit, so no additional nonzero contributions or repetitions arise.
The finite matrix of resulting coefficients has rank bounded by the dimension of the word representation.
Separate the rectangles by last and first letters, including the empty word, and use zero on nonreduced words.
Finite rank of the full Hankel matrix gives a recognizable series on reduced words by the span of its residuals.
This allows elimination with an arbitrary first group, provided its series already has one nonzero word per element, and arbitrary free groups thereafter.
No ambient rank hypothesis is needed.

## A cover only of the zero fibers

Let \(H\) be generated by surviving positions of a square summable recognizable word series with a uniform finite bound on the number of nonzero words per group element.
It suffices that the labels of cancelling fibers outside \(H\) lie in a finite union of left cosets of free groups and groups all of whose subgroups are finitely generated.
Indeed all nonzero *words* are then covered by those cosets and \(H\).
Split by C2742, assigning each word to one coset.
The part assigned to \(H\) is carried on a finitely generated part of \(H\), even after collecting its words.
Regard the others as series over the listed groups by the transition labels.
The part collected on the first free group has a recognizable reduced-word series by the first visit calculation.
If a nonzero coefficient there is outside \(H\) it has to be in another remaining coset, since the total outside \(H\) vanishes.
Apply C2742 to this unambiguous series with that smaller list, translating the cosets by the inverse of the current representative.
Transfer each part on a remaining coset and continue.
At the end the remainder is in \(H\) intersected with a finite union of cosets of groups with all subgroups finitely generated.
This is contained in a finitely generated subgroup of \(H\) by choosing one representative from each nonempty intersection.
Thus \(H\) itself is finitely generated.
If there are no such last groups this also gives rationality over \(H\) by C2138.
One need not know which zero fibers had nonzero individual words in order to draw a structural conclusion from such a cover.

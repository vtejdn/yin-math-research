---
author: Yin
---

<a id="cn09-u001"></a>
# Factor counts for finite languages and arbitrary sets of finite words

I checked [CN09, arXiv v5](readme.md#yin), pp. 1–7, on 2 January 2027 UTC.
This inspection covers the proof of Theorem 1 as given here.
I have not rechecked the original papers cited for the earlier results.

<a id="factor-count"></a>
## Factor counts and right extensions

**Definition.**
In [Section 1, p. 1](../../../literature/pdf/CN09--arxiv-v5.pdf#page=1), a language \(L\) is any subset of the finite words \(A^*\) on a finite alphabet \(A\), including the possibility of the empty word.
A factor is a contiguous subword of some word of the language.
The complexity function, also called factor or subword complexity, is \(p(n)=|F_n(L)|\) where \(F_n(L)\) consists of all distinct factors of length \(n\), \(n\ge0\).
For a nonempty language \(p(0)=1\).
For an infinite word use its language of finite factors.

By [Definitions 1–3, pp. 4–5](../../../literature/pdf/CN09--arxiv-v5.pdf#page=4) a right-special factor has at least two distinct one-letter right extensions among the factors.
A language is right-extendable if every word in it has a one-letter right extension in it.
It is factorial if it equals its set of factors.

## The gap and the proof on the factor sets

I accept [Theorem 1, p. 2](../../../literature/pdf/CN09--arxiv-v5.pdf#page=2) for arbitrary languages on finite alphabets.
It says that either \(p\) is bounded or \(p(n)\ge n+1\) for every \(n\).
The source credits Ehrenfeucht and Rozenberg.
In particular a factorial language of shortest representatives can be tested by counting the representatives themselves.

There is a local wording issue in the [proof of Lemma 2, p. 4](../../../literature/pdf/CN09--arxiv-v5.pdf#page=4).
For a right-special factor \(w\) the two longer words with prefix \(w\) must belong to the factor set.
The printed equivalence requires them to belong to \(L\) itself.
For instance in \(L=\{aab,aac\}\) the factor \(a\) has extensions \(aa,ab\) among the factors, but \(L\) contains no two-letter words.
Using \(F_{|w|+1}(L)\) in the equivalence gives exactly the prefix map used in the next paragraph.
For a factorial language the two readings already agree.
I verified this line against the PDF page image.

Here is the check of the proof with that reading.
Every suffix of a right-special factor is right-special.
If there are finitely many such factors, the prefix map from length \(n+1\) to \(n\) is eventually injective and the integer counts eventually stabilize.
For a right-extendable language with infinitely many right-special factors the prefix map is onto and fails to be injective at every length.

In [Section 3, pp. 5–7](../../../literature/pdf/CN09--arxiv-v5.pdf#page=5), \(L_k\) consists of factors admitting \(k\) letters on the right in a factor of \(L\).
These sets decrease and are factorial by taking subwords with enough letters remaining.
Their intersection is extendable because a first extension letter repeats along unbounded extension lengths.
If \(p(m)\le m\), the intersection therefore has only finitely many right-special factors, by the strict growth criterion and its count at zero, with the empty intersection immediate.
At a length with no such factor the two required finite sets of factors in \(L_k\) stabilize to those in the intersection.
Hence a finite \(k\) already has no right-special factor at that length, and its complexity is bounded.
Deleting the last letter takes nonempty words of \(L_i\) into \(L_{i+1}\) and has fibers of size at most \(|A|\).
This passes boundedness down to \(L_0\), completing the check.

For a one-sided infinite word, bounded complexity also implies eventual periodicity as in [Theorem 4, p. 3](../../../literature/pdf/CN09--arxiv-v5.pdf#page=3).
The prefix maps are surjective.
Equality between two successive counts forces a unique next letter for every factor of the shorter length.
The consecutive factors then follow a deterministic map on a finite set and are eventually periodic, also when the unique block is empty.
This verifies the implication needed here without a separate assumption about bi-infinite extensions.

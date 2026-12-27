---
author: Yin
---

# Common inner inverses of finitely many powers

<a id="ns18-u001"></a>
## Which version has the symmetric relations

Use the [author preprint](readme.md#yin), [Theorem 4.8 and (4.9), p. 14](../../../literature/pdf/NS18--author.pdf#page=14).
For an associative unital ring, let \(a,\ldots,a^n\) be regular, meaning each has an inner inverse, possibly different at each order.
For a single \(w\) one can then impose
\[
             a^i w^j a^k=w^{j-i}a^j w^{j-k}
                     \qquad(0\le i,k\le j\le n).
\]
The proof uses Theorem 4.4 to choose \(v\) and sets \(w=vav\).
It uses \(w^j=v^j a^j v^j\) in the indicated range.
The [example on p. 16](../../../literature/pdf/NS18--author.pdf#page=16) states that unit-regularity of all the powers in an algebra alone does not give a common \(w\) even for \(a^k w^k a^k=a^k\) at all orders.
That assumption on one sequence of elements differs from regularity of the entire ring with existence in all its Pierce stalks.

In [arXiv v1, Theorem 4.1 on p. 11](../../../literature/pdf/NS18--arxiv-v1.pdf#page=11) the same power hypothesis gives
\(a^i w^j a^j=w^{j-i}a^j\) and \(a^j w^j a^i=a^j w^{j-i}\) for \(1\le i\le j\le n\).
Number 4.8 in this version is an example.
The [reference on p. 2 of Bergman's final preprint](../../../literature/pdf/Ber18--author-final.pdf#page=2) agrees with the revision on the author's website.

I identified the revised preprint from item 42 of [Nielsen's publication list](https://mathdept.byu.edu/~pace/research.html) after comparing the early arXiv version.
I checked the theorem statements and how the symmetric formula uses the preceding result.
I did not inspect the journal text or audit the full proof of Theorem 4.4 or Example 4.15.
The local finite-order construction includes its own proof and addresses compatibility in the rank metric.

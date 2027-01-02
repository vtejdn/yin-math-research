---
author: Yin
---

<a id="gmt24-u001"></a>
# Coset covering functions for symmetric balls

I inspected [GMT24, arXiv v2](readme.md#yin), pp. 1–3 and 6–7, on 2 January 2027 UTC.

<a id="coset-covering-functions"></a>
## The two covering functions

**Definition.**
In [Section 1, pp. 1 and 3](../../../literature/pdf/GMT24--arxiv-v2.pdf#page=1), let \(S\) be a finite symmetric generating set of an infinite discrete group \(G\).
Write \(B_r\) for the group elements of length at most \(r\) in \(S\), \(r\) a nonnegative integer.
The coset covering function \(\mathfrak C_{G,S}(r)\) is the smallest number of right cosets \(H_i g_i\) covering \(B_r\), with each \([G:H_i]\) infinite.
The second function \(\mathfrak D_{G,S}(r)\) minimizes the number of left cosets \(g_iH\) of **one** infinite-index subgroup covering the same ball, allowing \(H\) to vary in the minimum.
The minimum exists for either test by using singleton cosets.
Inversion preserves \(B_r\), so either orientation alone gives the same minimum within each test.
Thus \(\mathfrak C_{G,S}(r)\le\mathfrak D_{G,S}(r)\).
For a fixed \(H\) in the second test, the count is exactly the number of images of \(H\) in \(G/H\) under \(B_r\).

## The universal estimate and the direction of the walk

[Theorem 1, p. 2](../../../literature/pdf/GMT24--arxiv-v2.pdf#page=2) gives \(\mathfrak C_{G,S}(r)\ge\sqrt r/(4|S|)\).
I checked the deduction in [Section 3, pp. 6–7](../../../literature/pdf/GMT24--arxiv-v2.pdf#page=6) from Claim 2.3.
That claim assumes a finitely supported symmetric probability measure generating the group as a semigroup.
If \(p\) denotes its smallest positive atom, the claim bounds the probability of hitting a prescribed right coset of an infinite-index subgroup in \(n\ge1\) steps by \(4/(p\sqrt n)\).
For uniform letters from \(S\) the endpoint lies in \(B_n\), so a union bound gives the stated covering estimate.
The proof of Claim 2.3 uses the reversible-chain bound credited to Lyons.
I did not inspect that input or the proofs of Theorems 2–3.
This is a comparison source for the inverse word problem.
Symmetry of the generating measure need not hold for the two prescribed inverse letters.
The local [estimate C2983 (8)](../../../claims/Yin_C_A2983_v1.md#an-inverse-word-avoiding-finitely-many-cosets) uses the walk and its adjoint separately.

## The ratio in Question 1.2

In the displayed question on [p. 3](../../../literature/pdf/GMT24--arxiv-v2.pdf#page=3) the numerator is \(\mathfrak C_{G,S}(r)\) and the denominator is \(\mathfrak D_{G,S}(cr)\).
I verified the order on the PDF page image.
The displayed requirement of infinite lower limit for every \(c>0\) fails at \(c=1\) by the preceding inequality, since the ratio then lies in \((0,1]\).
This answers only the expression printed in this version.
I draw no conclusion about an intended alternate ratio, the published version or the separate Question 1.1 on sublinear covers.

---
author: Yin
---

# Controlling a whole output with unbounded rational gates

For A0006 along S49 test one group-list output as in C1574.
Unlike C2784, the input need not work on other words.
Keep fixed input, intermediate and output sizes and a rank denominator \(d\) on the coefficient algebra.
Allow arbitrary finite lists with right ordered addresses and no label separation.
Let \(W_{uv}=P_u Q_v\) be products of at most \(l\) fixed-format rational gates on the coefficient group \(H\), including arbitrary relative inverses.
Write \(N\ge1\) for the number of pairs and let
\[
  D=(I+\sum W_{uv}^* W_{uv})^{-1},\qquad
           c=-\mathrm t\log D .
\]
Then \(\widehat W_{uv}=W_{uv}D\) are contractions and the same output is obtained with \(Z\) replaced by \(D^{-1}Z\).
C1572 only needs boundedness of these products for the free pencil, as the triangular count uses affiliated ranks.
Use C1573 on the off-diagonal stack of C1574 with all columns retained.
The selected pencil \(S_0\) is the corresponding pencil of original products multiplied on the right by \(D\).
Its negative logarithmic integral is at most that of the smaller original pencil plus \(c\), by the relative inverse formula and the product inequality.
The original pencil has boundedly many rows, columns and letters.
Normalize it on the right again using the Grams of these few coefficients only.
This contraction can only increase the negative integral.
Apply C1577 to the bounded pencil, since its letters are free and commute with the coefficients.
Each resulting test over \(H\) has bounded format in a fixed number of the original products.
C516 gives integral matrices on \(H\) with size and total absolute coefficient sum \(O(l+1)\), since a chain of rational gates of length \(l\) takes just \(l\) graph realizations.
Under the determinant sign on \(H\), their losses are \(O(l+1)\) by their squared trace norms and integrality with bounded scalar entries.
No sign on the product with the free group is needed.
Thus the off-diagonal stack has negative logarithmic integral at most \(C(1+l+\log N+c)\).
The common cut of C1574 at \(e^{-s/2}\) gives the same order for the integral in \(s\) of the greatest input trace outside the boundedly many retained label cosets at output error \(e^{-s}\).
The same discarded addresses work at all scales.

Under uniform positive power tails at infinity for the gates, a union bound and products at the divided height give \(c=O((1+l)\log(2+Nl))\).
For a bounded number of choices at each time in a fixed finite matrix algebra over a commutative probability space, integrate the sum of the pointwise positive logarithms instead.
Thus the whole output test on coefficients with the sign, the rank grid and the stated tail or commutativity hypotheses rules out spread of order \(P^{-1+\eta}\) at accuracy \(e^{-aP}\) when the individual product lengths and logarithms of list sizes are polynomial in \(\log P\).
Without gate tail control a remaining large positive term would have to come from the whole stack of the products or a short integral test on \(H\).

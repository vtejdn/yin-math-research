---
author: Yin
---
# The tail in a cyclic determinant example

## Example 13.69

The [independent reader of C1149](../../reviews/Yin_R_A1102_v1.md#evidence-and-limits) noted a summation error in [Example 13.69, printed pp. 485–486](../../../literature/pdf/Luc02--book-manuscript.pdf#page=498) of the [retained 2002 manuscript](readme.md#yin-edition).
I checked the displayed sums visually on 21 December 2026 UTC and checked the estimate needed on the next page.
This finding concerns this version only.

Write \(a_l=m_l/n_l\).
The left side in the first estimate after (13.71) sums \(a_{l+1}-a_l\) from \(l=k\), but the upper bound begins at \(k+1\).
In fact the first increment is at least \(1/(n_k n_{k+1})\) by strict positivity.
The printed upper sum is at most \(2^{-k}e^{-n_{k+1}}/n_{k+1}\), which is smaller.
The first inequality therefore fails.

Begin both upper sums at \(k\).
By (13.70) and (13.71) this gives
\[
  0<\sum_{l\ge k}(a_{l+1}-a_l)
        \le \frac{e^{-n_k}}{n_k}\sum_{l\ge k}2^{-l}
        \le \frac{e^{-n_k}}{n_k}\qquad(k\ge1).
\]
Thus (13.72) still holds and the use of this example in the [determinant comparison](../../../ledger/Yin_L_F0062_v1.md#reduced-determinants) is unaffected.
I did not inspect the rest of the chapter for this note.

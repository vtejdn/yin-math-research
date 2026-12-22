---
author: Yin
---
# The power of a cyclic block for the Heisenberg difference

<a id="bos24-u001"></a>
## Scalar and vanishing criterion

The independent inspection of [C1205](../../../claims/Yin_C_A1205_v1.md#statement) for Yin flagged the scalar in [Bos24, arXiv v3](readme.md#yin).
I checked the rendered [matrices (4.1) and Proposition 4.1, p. 11](../../../literature/pdf/Bos24--arxiv.pdf#page=11), the [calculation on p. 12](../../../literature/pdf/Bos24--arxiv.pdf#page=12) and [(4.5) and the start of Theorem 4.2, p. 13](../../../literature/pdf/Bos24--arxiv.pdf#page=13) on 22 December 2026 UTC.

Write \(\omega\) for the primitive \(n\)-th root, \(d_1=\gcd(n,k)\) and \(m=d_2=n/d_1\).
In the displayed representation \(\bar a\) is the cyclic shift with wrap coefficient \(\omega^{rm}\) and \(\bar b\) has entries \(\omega^s(\omega^k)^j\), \(0\le j<m\).
The claimed scalar for \((\bar a-\bar b)^n\) in (4.5) is \((-1)^{m+1}\omega^{(s-r)m}-1\).
This is incorrect.
For example take \(n=9,\ k=3,\ r=0,\ s=1\).
The cube is \((1-\omega^3)I\), so the ninth power has scalar modulus \(3\sqrt3\), whereas the displayed scalar has modulus \(\sqrt3\).

For all the displayed matrices the corrected identity is
\[
  (\bar a-\bar b)^n
       =(\omega^{rm}+(-1)^m\omega^{sm})^{d_1}I
       =(1+(-1)^m\omega^{(s-r)m})^{d_1}I.
\]
Indeed the characteristic polynomial of \(\bar a-\bar b\) is
\[
        \prod_{j=0}^{m-1}(x+\omega^s(\omega^k)^j)-\omega^{rm}
                       =x^m-(-1)^m\omega^{sm}-\omega^{rm}
\]
by the diagonal and cyclic terms, also valid directly at \(m=1\).
Apply Cayley–Hamilton and then take the \(d_1\)-th power.
In particular the exponent \(d_1\) matters in passing from the end of p. 12 to (4.5).
For odd \(m\) the vanishing criterion is still \(s=r\) in the indicated parameter range.
Thus the arithmetic count at odd prime powers on [pp. 13–14](../../../literature/pdf/Bos24--arxiv.pdf#page=13) is unaffected by this correction.
This checks the scalar and its use for vanishing, without auditing the classification of the representations or the rest of the paper.
C1205 obtains its own blocks from the action of the center.

The [journal access notice](https://jot.theta.ro/jot/archive/2024-092-002/2024-092-002-006.pdf) supplied no article text.
A search under the title, journal, proposition and formula number found no accessible correction or matching journal text for comparison.
This finding concerns only arXiv v3.

---
author: Yin
---

# Rank drops at augmentation for nonidentical and triangular outputs

For A0006 v2 on S49, C506 bounds the augmented nullity at a pivot.
The arithmetic matrix has the additional feature that the whole augmented Schur complement vanishes over the rationals.
We can therefore bound the drop from the rational to the modular rank even after counting that original nullity, independently of the inverse coinvariants in D381.

For \(p\mid Q\) eliminate every other table at augmentation over \(\mathbb Z_{(p)}\).
The remaining block before the common integer factor is
\[
            \begin{pmatrix}Q_g I&V\\ U& U V/Q_g\end{pmatrix}.
\]
It has rational rank \(m_g\) and rank \(\operatorname{rk}_p U+\operatorname{rk}_p V\) modulo \(p\).
Indeed the first components have image that of \(V\), and on inputs with first component zero the second components have exactly the image of \(U\).
For \(Vx\) divisible by \(p\), \(Vx/Q_g\) is integral at \(p\).
At the main entries each map has rank at most \(S s^{d+1}\) plus at most the deleted line corrections.
After augmentation the maps on each block use the same grid matrices, and the sheet permutations only shift which one of \(S\) rows or columns of this common map is seen.
Thus the rank loss per copy is at least \(m_0-2S s^{d+1}-O(SP^9)=(1-o(1))m_0\).
The common multiplier can only increase the drop.

For \(u\) full copies with arbitrary embeddings, and stable changes invertible over \(\mathbb Z_{(p)}G\), the rank drop survives.
For any upper triangular arrangement of integral output blocks write \(\sigma\) for the rational excess rank over the sum of the diagonal ranks at augmentation.
The drop is at most \(\sigma\) plus the sum of the diagonal drops since over any field a block upper triangular matrix has at least the sum of the diagonal ranks.
This applies to different output groups and matrices.
A block with total absolute coefficient sum \(B\) has every nonzero maximal minor at augmentation bounded by \(\exp(B/e)\) by the column sums.
Each prime with a rank drop of size \(l\) divides every such minor to order at least \(l\) by integer elimination localized at that prime.
Hence the total absolute sum of coefficients on the diagonal must be at least \(e\) times the remaining drop multiplied by the sum of \(\log p\) over all allowed primes.
Blocks with invertible augmentation at those primes can be free.
This does not charge a large auxiliary block with arbitrary denominators as in D381.
For uniformly bounded diagonal blocks and large primes their individual drops all vanish, so the entire unavoidable loss goes to the rational excess rank of the couplings or to a separate auxiliary block.

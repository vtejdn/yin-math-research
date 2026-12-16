---
author: Yin
---

# Principal submatrix interlacing in increasing order

<a id="mec19-u001"></a>
## The dimension in the second extremum

On 16 December 2026 UTC we checked [Theorem 3.11, p. 24](../../../literature/pdf/Mec19.pdf#page=24) of the author notes dated 27 April 2019 for [C731 (9)](../../../claims/Yin_C_A0731_v1.md#a-small-polynomial-in-the-ideal-generated-by-two-powers).
In increasing order the eigenvalues of an \(n\)-square Hermitian matrix \(A\) and its \(m\)-square leading principal block \(B\) satisfy
\[
                       \lambda_k(A)\le\lambda_k(B)\le
                       \lambda_{k+n-m}(A)\qquad(1\le k\le m).
\]
The first inequality follows by restricting the minimum over \(k\)-planes to those on the first \(m\) coordinates.
A permutation of coordinates permits any principal compression.
This is the inequality used with the index \(b_--i+1\) in C731, which also gives an intersection argument.

The proof of the second inequality ends with a maximum over subspaces in the smaller space whose dimension is printed as \(n-k+1\).
The preceding expression on the first \(m\) coordinates uses \(m-k+1\) and that dimension must be retained for the last equality.
For instance at \(k=1\) and \(n>m\) the printed collection would be empty.
The statement and its first inequality are unaffected.
No independent examination of the underlying Courant–Fischer theorem or of the rest of the notes was made in this check.

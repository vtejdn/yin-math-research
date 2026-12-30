---
author: Yin
---

<a id="ver08-u001"></a>
# The fourth moment in Veraar's Lemma 3.1

## Scope and notation

On 30 December 2026 UTC I read the statement, proof and sharpness argument of Lemma 3.1 in the [two editions](readme.md#yin), including [p. 237 of the journal article](../../../literature/pdf/Ver08.pdf#page=7) and [p. 6 of arXiv v2](../../../literature/pdf/Ver08--arxiv-v2.pdf#page=6).
Both pages contain the incorrect equalities considered below.
I also checked the statements of Proposition 3.2 and Corollary 3.4 and searched for a correction without locating one.
This is a local check for the signed specialization in A0006.

In the finite setting here a Rademacher sequence consists of independent signs taking \(1,-1\) each with probability \(1/2\).
A homogeneous Rademacher chaos of order two is a real random variable of the form
\[
                        Y=\sum_{1\le i<j\le n}a_{ij}\xi_i\xi_j
\]
for such signs and real coefficients.
Use \(\|Y\|_p=(\mathbb E|Y|^p)^{1/p}\) for \(p\ge1\).
In [Lemma 3.1, p. 236](../../../literature/pdf/Ver08.pdf#page=6), the variables \(\xi_i\) may more generally be independent identically distributed symmetric real variables of second moment one and fourth moment at most three.
The claim is \(\|Y\|_4^4\le15\|Y\|_2^4\), sharp for both the Rademacher and standard Gaussian laws.

## Correction to the displayed moments

The comparison with independent standard normals in (3.3) is valid.
Replace one input at a time, keeping all others fixed.
Writing \(Y=c+d\xi_i\) conditionally, the fourth moment is \(c^4+6c^2d^2+d^4\mathbb E\xi_i^4\).
The second moment does not change.

Let \(A\) have upper entries \(a_{ij}\), their transposes below and zero diagonal.
For standard normals \(Y\) has the law of \(\frac12\sum_i\lambda_i(\gamma_i^2-1)\) with independent standard normals \(\gamma_i\) and eigenvalues \(\lambda_i\) of \(A\), by orthogonal invariance and trace zero.
Write \(S_j=\sum_i\lambda_i^j\).
In the normalization \(S_2=1\) following (3.3), the first fourth moment for the **doubled** variable is printed as \(36S_4+24S_2\).
The later expansion for sharpness uses \(60S_4+24\sum_{i\ne j}\lambda_i^2\lambda_j^2\).
The cross term with ordered distinct indices should have coefficient \(12\).
Indeed the centered squares have second moment \(2\) and fourth moment \(60\), from the even normal moments \(1,3,15,105\) of orders two through eight.
The six orders for two pairs give
\[
      \mathbb E\Big(\sum_i\lambda_i(\gamma_i^2-1)\Big)^4
          =60S_4+24\sum_{i<j}\lambda_i^2\lambda_j^2
          =48S_4+12 S_2^2 .
\]
For \(n=2,\ a_{12}=1/\sqrt2\) this gives \(36\), while the first printed equality gives \(42\).
Since \(S_4\le S_2^2\) and \(\|Y\|_2^2=S_2/2\), division by \(16\) still gives the stated bound.

For \(a_{ij}=1\) at every \(i<j\), one has \(S_4=(n-1)^4+n-1\) and \(S_2=(n-1)^2+n-1\).
In both places the expansion on these pages uses \(n\) for the multiplicity contribution instead of \(n-1\).
The corrected quotient \(\|Y\|_4^4/\|Y\|_2^4=12 S_4/S_2^2+3\) tends to \(15\) for the Gaussian inputs.
For signs the same limiting quotient follows directly from \(2Y=(\sum_i\xi_i)^2-n\).
In every fixed even moment of order \(2j\le8\) of \(n^{-1/2}\sum_i\xi_i\), the pair partitions contribute \((2j)!/(2^j j!)\) in the limit.
All other surviving lists use at most \(j-1\) distinct indices and contribute \(O(1/n)\).
Thus the first four moments of \(2Y/n\) tend to those of one centered normal square, giving the same limiting quotient.

## Application limit

[Proposition 3.2, p. 238](../../../literature/pdf/Ver08.pdf#page=8) states the stronger probability bound \((2\sqrt3-3)/15\) for the nonnegative sign event.
[Corollary 3.4 (3.7), p. 239](../../../literature/pdf/Ver08.pdf#page=9) applies it with either sign of the off-diagonal coefficients \(2\operatorname{Re}\langle a_i,a_j\rangle\) to compare the norm of the signed sum of Hilbert space vectors with \((\sum_i\|a_i\|^2)^{1/2}\).
This is the event for the Hilbert space of matrices with Hilbert-Schmidt norm in [C2540](../../../claims/Yin_C_A2540_v1.md#one-signed-specialization-controls-every-pair).
I did not check the optimization via Proposition 2.3 or use that probability estimate.
The group-ring calculation proves the Rademacher fourth moment bound directly and uses only probability at least \(1/60\).
The local errors above do not refute Lemma 3.1.

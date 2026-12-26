---
author: Yin
---

# Strict comparison and the dimension function of the group trace

<a id="agkp25-u001"></a>
## Cuntz subequivalence and the unique trace convention

On 26 December 2026 UTC I checked the definition in [AGKP25, arXiv v4](readme.md#yin), [§1.1, pp. 1–2](../../../literature/pdf/AGKP25--arxiv-v4.pdf#page=1).
Let \(A\) be a \(C^*\)-algebra and \(\mathcal K\) the compact operators on \(\ell^2\).
For \(a,b\) positive in \(A\otimes\mathcal K\), **Cuntz subequivalence** \(a\precsim b\) means that there exist \(v_n\in A\otimes\mathcal K\) with \(v_n^*b v_n\to a\) in norm.
For a tracial state \(\tau\) on \(A\), use the extension to positive elements given by summing the traces on the matrix diagonal.
The dimension function is \(d_\tau(a)=\lim_{n\to\infty}\tau(a^{1/n})\).
In a finite matrix corner of the group trace representation it is the summed trace of the support, by bounded convergence applied to scalar spectral measures.
If \(a,b\) lie in finite corners, one may take rectangular \(v_n\) in those sizes by compressing on the left to the corner of \(b\) and on the right to that of \(a\).

For unital simple exact \(A\) with unique trace \(\tau\), **strict comparison** in this passage means that \(d_\tau(a)<d_\tau(b)\) implies \(a\precsim b\) for all these positive \(a,b\).
The authors distinguish the general definition involving quasitraces.
A test just on finite matrices with the group trace can be formulated without assuming exactness or uniqueness.
Here only the finite matrix implication is used as a comparison property.

I also checked [Theorems A and B, p. 3](../../../literature/pdf/AGKP25--arxiv-v4.pdf#page=3).
Theorem B requires finite generation, acylindrical hyperbolicity, trivial finite radical and rapid decay together.
It does not give a result on arbitrary permutation extensions of direct sums by applying the theorem to a single factor.
This inspection covers the convention and scope of the statements.
I did not audit the proof of selflessness or rely on either theorem to prove any comparison.

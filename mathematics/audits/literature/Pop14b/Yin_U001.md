---
author: Yin
---

# Popa’s alternating tests in an abelian subalgebra

<a id="pop14b-u001"></a>
## A power alone and a word with a centered coefficient

On 20 December 2026 UTC I read [arXiv v3](readme.md#yin), including [§2, p. 11](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=11) for tracial ultraproducts, [the terminology on p. 20](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=20), [the singularity convention on p. 29](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=29) and the passages below.
A maximal abelian von Neumann subalgebra \(A\subseteq M\) is singular when every unitary of \(M\) conjugating \(A\) onto itself belongs to \(A\).
All finite algebras carry faithful normal tracial states.

In [Notation 4.4 and Lemma 4.5, p. 31](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=31), take such a singular inclusion, a nonzero projection \(f\in A\), a finite adjoint-closed set \(F\subseteq M\ominus A\), finite \(Y\subseteq A\), \(\varepsilon>0\) and an integer \(n\ge1\).
The proposed partial isometry \(v\in Af\) has support of trace greater than \(\tau(f)/2\).
The conditional expectation onto \(A\) must have trace norm at most \(\varepsilon\) on each word
\[
             x_0 v^{j_1}x_1\cdots v^{j_k}x_k,\qquad
             1\le k\le n,\qquad 1\le |j_l|\le n ,
\]
where the interior \(x_i\) belong to \(F\) and **both** endpoints may be the identity.
Negative powers use the adjoint.
There are separate small scalar trace requirements against \(Y\).

With these literal endpoint choices the expectation estimate is false.
Use \(k=1,\ j_1=1,\ x_0=x_1=I\).
Then
\[
                 \|E_A(v)\|_1=\tau(vv^*)>\tau(f)/2,
\]
contradicting any \(\varepsilon<\tau(f)/2\), independently of the scalar tests.
The same word contradicts [Lemma 4.7, p. 37](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=37) with exact zero expectation and support of trace at least \(\tau(f)/2\) in the ultraproduct.
This issue persists for diffuse singular inclusions.
In the single replacement estimate [on p. 36, (9)](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=36) the two outside products are both the identity for this word.
Neither product has a shorter positive number of letters or a centered coefficient.

[Theorem 4.1(a), p. 30](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=30) uses a different explicit family.
For a tracial ultraproduct of singular maximal abelian inclusions with countable \(X\subseteq M\ominus A\) and \(Y\subseteq A\), it asks for a diffuse algebra in \(A\) independent in scalar trace of \(Y\), with zero expectation onto \(A\) on alternating products using centered elements of that diffuse algebra and members of \(X\).
The last factor in the displayed test is in \(X\), even when the first is the identity.
The single power objection therefore does not apply to that test.
The comparison here concerns diffuse singular maximal abelian subalgebras in each coordinate.

I checked the rendered preprint pages 31 and 37 as well as the text and inspected the setup of [Lemma 4.6, p. 33](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=33) and the use of (9).
I have not re-audited the whole argument, the characterization in [Theorem 5.2.1, pp. 40–41](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=40), or the paving conclusions.
A search on 20 December 2026 UTC by title, lemma number and correction terms did not locate an author correction.
This is a reading of the stated preprint notation only.
No finding on the journal text or confirmation by the author is implied.

[C1011](../../../claims/Yin_C_A1011_v1.md#decision-reviewed-abelian-words) proves the alternating tests directly, including the conclusion of Theorem 4.1(a) for sequences of diffuse singular maximal abelian inclusions.
In this special case the single occurrence estimate with powers overlaps [Lemma 4.6, p. 33](../../../literature/pdf/Pop14b--arxiv-v3.pdf#page=33).
[R969](../../reviews/Yin_R_A0969_v1.md#countable-tests-and-source-comparison) independently checks the indicated preprint passages and the local argument.

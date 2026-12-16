---
author: Yin
---

# The incidence operator of the Wenger graph

<a id="cll14-u001"></a>
## Directions and Fourier coefficients

On 16 December 2026 UTC I checked the [definition on p. 1](../../../literature/pdf/CLL14--arxiv-v1.pdf#page=1), [Theorem 2.1 and (2)–(5) on p. 4](../../../literature/pdf/CLL14--arxiv-v1.pdf#page=4), and the [character calculation (6)–(7) on pp. 5–6](../../../literature/pdf/CLL14--arxiv-v1.pdf#page=5) in [the retained arXiv edition](readme.md#yin).
For \(q\) a prime power and \(1\le m\le q-1\), let \(N\) be the incidence block mapping the line side to the point side.
On the line side \(N^{\mathsf T}N\) is \(qI\) plus the adjacency of the Cayley graph of the additive group of \(\mathbb F_q^{m+1}\) with differences
\[
           a(1,t,\ldots,t^m),\qquad a\in\mathbb F_q^\times,\quad t\in\mathbb F_q .
\]
For a character indexed by a polynomial \(f\) of degree at most \(m\), summing first over \(a\ne0\) gives \(q-1\) if \(f(t)=0\), and \(-1\) otherwise.
Use a primitive \(p\)-th root of unity for the nontrivial additive character in characteristic \(p\).
Thus the eigenvalue of the square block is \(q\) times the number of roots.
The constant eigenvector gives \(q^2\), while every other character gives at most \(qm\).

For [C760](../../../claims/Yin_C_A0760_v1.md#the-estimate-on-the-edge-space), the coordinates \((x,y,w)\) are the line coordinates in the article.
At the other vertex use \((t,tx-y,ty-w)\), since the last two entries stay fixed along a line of direction \((1,t,t^2)\).
Conversely these two entries and \(t\) determine the line by letting \(x\) vary.
The normalized incidence operator on the nonconstant part has norm at most \(\sqrt{2/q}\), with equality from a quadratic with two distinct roots.
Only this bound is needed.
The case with omissions is handled in C760 by estimating the removed quadratic forms separately.

## Counting the zero value

When \(i=0\) in (3) the two signed eigenvalue labels give the same number.
The expression in (3) counts the contribution for one sign or, equivalently at zero, the nullity of one square block.
For the adjacency matrix itself, the two contributions must be **added**.
Indeed (4) gives the orthogonal direct sum of \(\ker N\) and \(\ker N^{\mathsf T}\) at zero, and these have equal dimensions since \(N\) is square.
For \(m=1\) the nonzero constant polynomials give \(q-1\) vectors in the first kernel and the total zero multiplicity is \(2(q-1)\).
This reading concerns the interpretation of the signed list in the preprint.
I did not compare the publisher's formulation or check every multiplicity formula beyond the character argument above.

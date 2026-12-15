---
author: Yin
---

# A common physical space and a real diagonal shift for small-rank transpose defects

<a id="statement"></a>
## Defects of the active colors

Fix signs \(\sigma_j=\pm1\) for \(1\le j\le g\), with \(g\) fixed.
For the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) write \(W_j\) at size \(n\), \(X_j\) for the zero-diagonal parts, and
\[
            E_j=W_j-\sigma_j W_j^{\mathsf T}.
\]
Suppose (D-trunc) holds and
\[
                \sum_j\mathbb E\|X_j-\sigma_j X_j^{\mathsf T}\|_{\rm HS}^2
                                                           =o(n).       \tag{1}
\]
Let \(K_j\) be complex matrices of fixed size \(q\)-by-\(q\), jointly independent of the inputs, satisfying \(c\le\|K_j\|\le C\) for constants \(0<c<C\).
For \(t>0\) write \(\nu_t(A)=\#\{s_i(A)>t\}\), equivalently the least rank needed to approximate \(A\) to operator norm error at most \(t\).

Fix \(b>0\) and integers \(r_n=o(n)\).
Assume, along the sizes considered, a positive lower bound for the probability that for some complex \(q\)-square \(H\)
\[
       \nu_{\exp(-bn)}
               \left(H\otimes I_n+\sum_j K_j\otimes E_j\right)\le r_n .    \tag{2}
\]
No norm bound on \(H\) is imposed.
The conclusion gives data independent of the coefficients and of this choice of \(H\).

* There are deterministic sets \(I\) of \(o(n)\) sites and deterministic Hermitian zero-diagonal matrices \(A_j\) with \(A_j^{\mathsf T}=-\sigma_j A_j\), \(\sum_j\|A_j\|_{\rm HS}^2=o(n)\).
  On the complement \(O=I^c\), put
\[
        F_j=(A_j)_{O,O}+(1-\sigma_j)\operatorname{diag}_{i\in O} W_{j,ii}.
\]
  Include both endpoints in \(P\subset O\) of every strict upper edge in \(O\) where any
  \(|(E_j-A_j)_{il}|>e^{-bn/2}\).
  Then \(\mathbb E|P|=o(n)\).
* Using only the diagonals and the deterministic specifications one can choose real \(d_j\to0\) in probability and a physical space \(\mathcal L\subset\mathbb C^O\) of dimension \(o(n)\), closed under conjugation.
  With probability tending to one, **whenever** (2) holds, the following estimates hold for all its witnesses:
\[
 \begin{split}
          \left\|H+\sum_j(1-\sigma_j)d_j K_j\right\|
                                              &\le e^{-bn/5},\\
      \left\|(I_q\otimes\pi_{\mathcal L^\perp})
          \sum_j K_j\otimes\big(F_j-(1-\sigma_j)d_j I_O\big)\right\|
                                              &\le e^{-bn/5}.          \tag{3}
 \end{split}
\]
  Here \(\pi_{\mathcal L^\perp}\) denotes orthogonal projection.
  The high probability event can be taken independent of the coefficient choice once \(I,A_j\) are fixed, and (3) then applies simultaneously for all \(K_j\) satisfying the fixed bounds and all \(H\) in (2).

In particular the discrepancy on \(O\) between \(E_j\) and \(F_j\) is a matrix supported on \(P\times P\) plus a matrix of norm at most \(n e^{-bn/2}\).
The definition by endpoints is useful when some ordinary sites are reserved.
Deleting any sites that miss \(P\) before computing this set by the same edge test leaves it unchanged.

<a id="matching"></a>
## Switching a matching after sampling two copies

Fix a color \(j\).
For each strict upper edge sample two independent copies of that entry and use the corresponding defect values \(e_{il},e'_{il}\).
Mark the edge when \(|e_{il}-e'_{il}|> e^{-bn/2}\).
Use a deterministic ordering of edges to choose a greedy matching of marked edges, accepting a marked edge if both endpoints are still free.
Let \(m\) be its size.

We claim \(\mathbb E m=o(n)\).
Otherwise along a subsequence \(\mathbb E m\ge\alpha n\) for some \(\alpha>0\).
Then \(m\ge\alpha n/2\) with probability tending to one.
Indeed expose the independent groups of pair samples with common smaller endpoint.
Changing one group changes \(m\) by at most two.
To see this, first remove the vertex common to its edges.
Removing any one vertex changes the greedy count by at most one.
Compare the two processes in the same edge order, marking the removed vertex unavailable from the beginning in one process.
The free-status sets initially differ at one vertex.
Whenever a decision differs, the discrepancy passes to the other endpoint because the accepting process used two free vertices and the other endpoint had identical status before the decision.
Thus the final free counts differ by at most one, which gives the asserted count difference accounting for the initial size.
Both group choices compare to the same process with the vertex removed.
The variance of the count is therefore at most \(4n\) by the martingale differences of the group exposure, giving the claim about concentration.

Keep the two samples, the other colors, diagonals and coefficients fixed, and choose one member of each pair by independent fair bits.
The resulting inputs have the required law with the same independent coefficients.
Make a second array by keeping the choices outside the matching and drawing fresh independent bits on it.
Conditional on all data except both sets of matching bits, the two trials of (2) are independent with identical probability.
Thus the chance of two successes is at least the square of the original probability by Jensen.
On the indicated subsequence the bits differ on at least \(\alpha n/8\) matching edges with probability tending to one, by the conditional binomial law.

Subtract the successful matrices and restrict the row sites to the smaller endpoints and the column sites to the larger endpoints of those differing edges.
These sets are disjoint.
This removes the whole difference of the terms involving \(H\), and the only remaining blocks form a matching with each nonzero block equal to a sign times \(K_j(e_{il}-e'_{il})\).
There is at least one singular value greater than \(c e^{-bn/2}\) per such block, counting the singular values of the block diagonal matrix.
But the difference has a rank \(2r_n\) or smaller approximation at error \(2e^{-bn}\), preserved under restriction.
This contradiction proves \(\mathbb E m=o(n)\).

Discard deterministically every vertex whose probability of being matched is at least \(1/4\).
There are at most \(8\mathbb E m\) such vertices.
For each edge between remaining vertices the probability of both endpoints still being free just before testing it is at least \(1/2\).
It is independent of the mark on this edge.
Thus the sum of the marking probabilities over these edges is at most \(2\mathbb E m=o(n)\).
Take \(I\) to be the union of the discarded sets for all colors.

For \(\sigma_j=-1\) use the median of the real defect as the upper entry of \(A_j\).
For \(\sigma_j=1\) use \(i\) times the median of the imaginary part of the purely imaginary defect.
Complete by Hermitian reflection and set the diagonal to zero.
For a real scalar \(Z\) with median \(m_Z\) and independent copy \(Z'\),
\[
      \mathbb P\{|Z-m_Z|>t\}\le2\mathbb P\{|Z-Z'|>t\},\qquad
                         |m_Z|^2\le2\mathbb E|Z|^2 .
\]
For the first inequality pair each tail with the copy on the other side of the median including equality.
The first inequality and the sum of marking probabilities prove the assertion for \(P\), and the second with (1) proves the squared norm bound.

<a id="space"></a>
## A common range without inspecting the level

Fix deterministic integers \(m_n=o(n)\) with \(\mathbb P\{|P|>m_n\}\to0\).
On \(|P|\le m_n\) restrict (2) to \(O\) and replace the defect matrices by \(F_j\).
The terms supported on \(P\times P\) cost at most \(qm_n\) in rank, and the remaining errors have norm at most \(Cgn e^{-bn/2}\).
In particular each individual channel entry of
\[
                        H\otimes I_O+\sum_j K_j\otimes F_j
\]
as a matrix on \(O\) has at most \(r'_n=r_n+qm_n\) singular values above \(e^{-2bn/5}\) for large \(n\).

Given the diagonals, consider the scalar combinations
\[
          M(h,z)=h I_O+\sum_j z_j F_j,\qquad
           |z_j|\le C+1,\qquad \nu_{\exp(-bn/3)}(M(h,z))\le r'_n .
\]
Since \(r'_n<|O|\) for large \(n\), necessarily
\(|h|\le1+(C+1)\sum_j\|F_j\|\).
Use the countable set of rational complex parameters satisfying these tests.
Its closure contains the parameters from every channel entry above, by the spare thresholds and continuity.
In the span of this set, of dimension \(p\le g+1\), choose \(p\) members whose complex Euclidean volume is at least half the supremum.
Use the empty choice at dimension zero.
The supremum is finite, and positive in positive dimension.
Each member of the closure is a linear combination with coefficients bounded by two, by replacing one column in the volume test.
All choices can be made measurably by counting the maximal number of independent members and taking the first qualifying tuple in an enumeration.

Take \(\mathcal L\) to contain the leading \(r'_n\) left singular directions of each of the \(p\) chosen matrices and their complex conjugates, using precisely the span of these directions and their conjugates.
Choose the singular directions measurably, resolving ties by successive projections of coordinate vectors.
Thus \(\dim\mathcal L\le2(g+1)r'_n\).
For each channel entry \(M(h,z)\) under consideration,
\[
                 \|\pi_{\mathcal L^\perp} M(h,z)\|\le 2p e^{-bn/3}.       \tag{4}
\]
The argument uses only the input diagonals after fixing the deterministic matrices and the size bounds, regardless of how \(H\) varies.

<a id="shift"></a>
## Evaluation on a common real vector

For each \(F_j\), the number of singular values above any fixed positive cutoff is \(o(n)\) in probability.
For the deterministic part use the squared norm bound, and for the diagonal part use (D-trunc) and Markov, combining by rank approximation.
Choose a deterministic \(\lambda_n\downarrow0\) sufficiently slowly so that the sum of these counts at \(\lambda_n\) is still \(o(n)\) in probability.
Take a real unit vector \(v\) perpendicular to \(\mathcal L\) and to the right singular directions of the \(F_j\) above \(\lambda_n\), including their conjugates.
This is possible with probability tending to one, since the excluded space has dimension \(o(n)\) in probability and is invariant under conjugation.
Use a normalized nonzero projection of the first available coordinate vector.
On failure set the shifts to zero.
Otherwise set \(d_j=0\) for \(\sigma_j=1\) and \(d_j=v^{\mathsf T}F_j v/2\) for \(\sigma_j=-1\).
These are real, bounded by \(\lambda_n\) in modulus, and \(v^{\mathsf T}F_j v=(1-\sigma_j)d_j\) in both cases, since \(F_j\) is skew for the first sign.

Test (4) with \(v\) on both sides to obtain the first estimate in (3) with bound \(2qp e^{-bn/3}\).
Subtract that scalar matrix contribution in (4) for all channel entries to get the second estimate with bound \(4qp e^{-bn/3}\).
This proves (3) for all large sizes.
The event in (2) is measurable, since the existential quantifier on \(H\) can be taken over a countable union of compact balls with a continuous singular value test.
All high probability tests in the last two sections are common to the indicated coefficient choices.

## Current assessment

[Selected decision](#decision-defects-reviewed)

## Assessment history

### Decision defects-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:06 |
| status | open |
| reason | Switching independent copies on a matching and selecting a common physical range could remove dependence on the channel parameters. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Defects](#statement) | Positive probability of small rank up to exponential error, with an unrestricted scalar-site shift. |
| argument | [Matching](#matching) | Two conditional successes, a disjoint cut, discarded vertices and median matrices. |
| support | [Common range](#space) | Restricted rank approximation and bounded coordinates in a common finite basis. |
| support | [Real vector](#shift) | A real simultaneous shift tending to zero and projected operator norm estimates. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence across edges and colors, Hermitian symmetry and (D-trunc). |

### Decision defects-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:10 |
| status | proved |
| reason | Switching a matching bounds dispersed edge errors. A common basis and a real test vector yield simultaneous projected estimates and level-independent diagonal shifts, as confirmed by independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Defects](#statement) | Positive probability of small rank up to exponential error, with an unrestricted scalar-site shift. |
| argument | [Matching](#matching) | Two conditional successes, a disjoint cut, discarded vertices and median matrices. |
| support | [Common range](#space) | Restricted rank approximation and bounded coordinates in a common finite basis. |
| support | [Real vector](#shift) | A real simultaneous shift tending to zero and projected operator norm estimates. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence across edges and colors, Hermitian symmetry and (D-trunc). |
| review | [Independent review](../audits/reviews/Yin_R_F0416_v1.md#finding) | All probability, measurability, rank and uniformity assertions in (1)–(4). |

---
author: Yin
---

# Polynomial control of a change of representation

## Finding

At 2026-12-20T10:54 UTC a separate agent for Yin independently reviewed the full [statement](../../claims/Yin_C_A0928_v1.md#statement) and [argument](../../claims/Yin_C_A0928_v1.md#argument) of C928 v1 as registered in its [initial decision](../../claims/Yin_C_A0928_v1.md#decision-initial) at 2026-12-20T10:50 UTC.
The reviewer took no part in development and received the fixed claim, the applicable rules and scope, and access to its mathematical dependencies and sources.
This initial review used no prior verdict on C928, development discussion or author defense.
The argument establishes the stated conclusions.
The source normalization issue below affects only a comparison.

### Common projections and the smooth extension

Every entry of \(f(H)\) belongs to \(D_{an}\) for \(\deg f\le n\), including constants at \(n=0\).
The normalized squared matrix norm sums the squared entry norms with factor \(1/m\) on both sides of (5).
For \(Z=\Phi(f(H))\), the difference \(Z-PZQ=(I-P)Z+PZ(I-Q)\) has normalized rank below \(\epsilon\) by the left and right supports respectively.
Thus the [rank cuts](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) bound the strict singular tail at \(t>0\) by \(\epsilon+t^{-2}\|PZQ\|_2^2\).
They also give lower semicontinuity of rank in measure by applying the tail bound to a limit minus its approximants and then decreasing the threshold to zero.

For a polynomial the cosine expansion is finite, and the same \(P,Q\) work for every term.
Periodic integration by parts \(r+2\) times gives a summable majorant proportional to \((1+j)^{-2}\|f\|_{C^{r+2}}\) after applying (5) at degree \(j\).
The constant mode costs only a uniform norm.
This proves continuity by first fixing the loss and then decreasing the polynomial norm.
The [finite trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) is complete and Hausdorff with continuous products.
Approximating the highest derivative and integrating with fixed initial data gives density in each finite order norm and, by increasing the order, in the smooth topology.
These facts justify extension, multiplicativity and uniqueness.

### Brown probability and the first moment

The normalized matrix trace gives a normalized Sylvester rank on the interval algebra.
Smooth cutoffs exist also at the endpoints and local reciprocals are obtained by cutting off inside the nonzero set.
Thus [C924](../../claims/Yin_C_A0924_v1.md#central-functions) supplies the base probability.
Powers of a strict uniform contraction tend to zero in each derivative norm by exponential decay against fixed polynomial factors.
Hence [C927](../../claims/Yin_C_A0927_v1.md#statement) applies at scalar size with target \(M_m(N)\).
The [compact invariant projections](../../claims/Yin_C_A0926_v1.md#a-compact-set-as-an-invariant-projection) used there require only the algebra map and cutoffs.
In the [reciprocal argument](../../claims/Yin_C_A0927_v1.md#reciprocal-functions-away-from-a-compact-set), the logarithmic condition is available for the given polynomial image by entrywise \(L^1\) and for the corner inverses at almost every shift by finiteness of the potential there.
No integrability of arbitrary smooth images is required.
The resulting Brown probability \(f_*\mu\) is compactly supported before any identification with the source law.

For \(T=\Pi_H(f)\), the [full potential](../literature/HS07/Yin_U002.md#hs07-u002) at \(1/v\) and scalar scaling give the stated expansion of \(\log\Delta(I-vT)\) uniformly near zero.
Jensen uses the singular probability including its entire mass.
For a bounded truncation \(T_j\) the trace norm expansion has remainder \(O_j(|v|^2)\).
Replacing \(T_j\) by \(T\) costs at most \(2|v|\|T-T_j\|_1\) in the norm and its linear term together.
The norms tend to one, so taking the logarithm preserves the linear term.
First sending \(v\) to zero and then \(j\) to infinity gives the claimed remainder, and the opposite real and imaginary directions force equality of both components of the first moment.
Entrywise trace preservation now identifies the two probabilities on the compact real interval by polynomial density.

### The endpoint and separate ranks

[C925](../../claims/Yin_C_A0925_v1.md#realization) excludes infinite Taylor length by measure continuity.
Its [localized polynomials](../../claims/Yin_C_A0925_v1.md#an-order-bound-from-polynomial-growth) use the [odd multiple-angle identity](../../claims/Yin_C_A0920_v1.md#polynomial-differentiation-and-the-uniform-bound) at scale larger than the interval length.
They have degree at most \((2j+1)r+2j\) and leading coefficient one at order \(r\).
The scaled functions \(j^r f_j\) vanish at the chosen atom and tend to zero elsewhere by the decaying factor, with a uniform bound.
Bounded convergence in \(L^2(\nu_H)\) therefore pays the full degree factor at the endpoint in (5) for each fixed pair of cuts.
Taking arbitrary losses gives convergence in measure.
The rank inequality for the difference with \((z-x)^r\) gives \(a_r=a_{r+1}\) since the atom has positive mass.
By the [atomic formula](../../claims/Yin_C_A0925_v1.md#a-single-atom) the drop equals \(\sum_{h>r}w_{x,h}/h\) over finite lengths.
This proves the bound, including \(r=1\).
For a coordinate power of any positive degree the contribution off zero is the whole mass there, and at degree at least \(r\) the zero contribution vanishes.
Multiplication by \(m\) recovers the summed ranks, also for zero matrices, absent atoms and real shifts.

Polar decomposition gives rank \(s\) for each of \(BB^*\) and \(B^*B\).
Their images have rank at least \(s\) at every positive power by the off-zero contribution.
Right multiplication of each odd product by the other rectangular factor gives an even product of the next degree, so both odd products separately have the same lower bound even at \(j=0\).
The block power has rank equal to the sum in either parity by the disjoint coordinate inputs and outputs.
Once the exponent reaches \(r\) this sum is \(2s\), forcing equality separately even for unequal block sizes.
At \(r=1\) this supplies every original rectangular rank required by [C922](../../claims/Yin_C_A0922_v1.md#decision-reviewed-graph-transport).
Its graph argument transfers dimensions and intersections of [systems over the original algebra](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), preserving uniqueness of outputs with the transported source adjoint.
It does not require \(Y=X^*\).

### Group application and source scope

For a fixed matrix, [trace-preserving inclusion](../../claims/Yin_C_A0836_v1.md#inclusions) from its finitely generated subgroup, also tensored with \(N\), preserves the affiliated operations and singular laws, hence ranks and Brown potentials.
Only the identity coefficient contributes to the trace of the twist.
The cut coefficients are square integrable by (4), and orthogonality in the group factor removes all cross terms.
This supplies (1) with common projections for that subgroup.
The linear case gives the full group-ring rank hypothesis of C922 without requiring uniform constants over subgroups.
Summing the internal diagonal in dimension \(d\) multiplies the normalized rank by \(d\).
This matches [BJZ24, Conjecture 2 and Theorem 1.1, pp. 1–2](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=1).
The sofic theorem serves only for comparison.
The restriction on the representation remains in force, and no integrality or denominator conclusion for the original group ranks follows here.

I checked the cited applications of [FK86, pp. 271–272](../../literature/pdf/FK86.pdf#page=4) and [HS07, Theorem 2.7](../../literature/pdf/HS07--author.pdf#page=8), including the probability convention and the [invariant corner weights](../../literature/pdf/HS07--author.pdf#page=22), against the source statements and the recorded source inspections.
I accept these inputs at statement and applicability depth without a new full audit of their proofs.
[HK19, arXiv v1, p. 8](../../literature/pdf/HK19--arxiv-v1.pdf#page=8) records the bounded comparison in Proposition 2.4 (3).
The unnumbered definition after (2.9) prints \(1/(4\pi)\) multiplying the Laplacian of \(\log\Delta\), which would give only half the unit mass for the zero operator.
Equations (2.9) and (2.10) together give \(1/(2\pi)\) on \(\log\Delta\), consistent with Proposition 2.4 and HS07.
C928 uses this probability normalization and proves its integrable moment identity locally.
This review covers C928 alone and makes no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0928_v1.md#statement) | All specified filtrations and common cuts, normalized Brown probabilities, Taylor lengths, shifted and rectangular ranks, linear extension and discrete group twists under (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0928_v1.md#argument) | Whole proof including (5), smooth completion, individual integrable polynomial images, endpoint localization, both block products, transport through relative inverses and the subgroup and trace conventions. |

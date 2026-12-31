---
author: Yin
---

# Independent review of the transfer to four signed entries per row

## Finding

At 2026-12-31T02:56 UTC an isolated agent outside proof development reviewed the complete [statement](../../claims/Yin_C_A2656_v1.md#statement) and [argument](../../claims/Yin_C_A2656_v1.md#argument) of Yin_C_A2656_v1 for Yin.
The initial inputs were the mathematical text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for comparison, the four originals identified below and the applicable rules.
The reviewer saw no earlier findings, local source assessments or development discussion.
The proof establishes both constructions and the stated equivalences, including the extended logarithm case.

### Construction and logarithms

Counting multiplicities, each set of rows of a positive regular bipartite graph sends all its edges to at least as many columns.
In the alternating search without augmentation every reached column is matched to a reached row, while an initial row is unmatched, contradicting that count.
Removing a perfect matching preserves regularity at one lower degree.
Doubling each matching cancels exactly the fillers, and the even remainder \(M-2d\) accommodates opposite pairs, also when \(B=0\).
The first \(2d\) unitaries give \(\|B\|\le d\), so the compression \(J^*D_0J=2B/M\) has norm strictly below one.
The law of its squared modulus \(C\) has mass \(\nu\) at zero and mass \(r\) on \((0,1)\).

For \(z=-1\), the two summands of \((I-U)/2\) have orthogonal initial and final spaces.
On the \(Q\) corner the Gram operator of \((I-P)Q\) has the law of \(I_k-C\), since \(QPQ\) and \(PQP\) have equal positive laws and equal corner dimensions.
The opposite Gram operator on \(I-P\) adds \(m-2k\) zeros.
Taking its complement gives the second copy of the law of \(C\) and \(m-2k\) ones.
After taking square roots the two copies together contribute \(\mathcal P(C)=2\mathcal P(B)+2r\log(2/M)\).
Scaling by two on the positive part of mass \(m-2\nu\) gives (2).
For \(B=0\) and \(M=2\) this gives \(h=m\) and \(L=0\), as required by \(U=I\).

For the independent phase all degrees are nonnegative, so \(U^j\) has constant coefficient \((P(I-2Q))^j\) for \(j\ge1\).
Cyclicity compresses its trace to the \(k\)-corner in (7).
The Poisson moments and the missing mass \(m-k\) filled with Haar probability therefore determine (4), including the atom of normalized mass \(\nu/m\).
For each fixed \(-1<u<1\) the Poisson density is bounded, so the square-summable logarithm coefficients justify the radial limit in the integral.
The resulting mean is \(\log(2c)\) for \(c>0\), and the omitted value at \(c=0\) contributes zero.
The positive part is bounded by \(\log 2\), allowing integration of the negative part by Tonelli even without a uniform bound on the densities.
Thus \(h=\nu\) and \(L=\mathcal P(C)+r\log 2\), giving (3).

### Cycle and consequences

Conjugating the two diagonal phase or sign factors by the tensor Hadamard matrix costs \(4s\) pair layers in total.
Monomial multiplication preserves both support counts and entry moduli, and only boundedly many such factors enter a label, including inverses on reverse edges.
Inverse pairs fill the even difference \(N-4s\).
Even at \(N=4\) the adjacent layers are distinct, giving four different neighbors, opposite parity, integral entries after scaling and the asserted norm bound by unitarity.

Each \(N\)-step product is conjugate to \(U\), while every power of \(V\) with exponent outside \(N\mathbb Z\) has zero trace.
The normalized moments give uniform root selection and, through degree \(N-1\), the Haar cosine moments.
Root selection preserves Haar probability and absolute continuity relative to it.
The Haar component of weight \(1-1/M\) both bounds the total variation distance by \(1/M\) and ensures equivalence of the continuous part to Lebesgue measure after the cosine map.
The other continuous components remain absolutely continuous, and the atom at one yields a finite atomic part of the stated mass.

With summed traces the uniform root average becomes a sum over all \(N\) roots per unit of the unnormalized law of \(U\).
Since \(4\mid N\), evaluating at \(i,-i\) gives \(|1-\lambda|^2\) off one.
At one each derivative contributes \(N\) divided by the distance \(2\) to the other omitted root.
The two lost roots give nullity \(2h\), leaving \(D-2h\) copies of \(\log\sqrt2\) and the correction \(2h\log(N/2)\).
All positive parts are bounded, so (1) also transfers divergence.
Faithfulness of the trace gives the injectivity equivalence.

Over the original group the coefficient of \(\mathcal P(B)\) is four.
The remaining terms are bounded above by \((D/2+2m)\log 2+4k\log(N/2)\) because \(r\log(2/M)\le0\) and \(\nu\le k\).
The specified choice of \(M,N\) depends only on the two complexity parameters, and the converse uses exactly \(4D\) signed entries.
This proves both reductions for every fixed group and uniformly over any class, including torsion-free groups.
An injective input gives a diffuse output over the direct product even if its omitted logarithm diverges.
The reduction supplies neither an example of divergence nor a resolution of the contract's lower-bound questions.

### Source use

The four comparisons are supported at the cited passages.
[ABHJ21, Theorem 2.5](../../literature/pdf/ABHJ21--arxiv-v3.pdf#page=4) gives the neighborhood criterion by taking the free matroid on columns.
[LC19, (9)–(10) and Lemma 5](../../literature/pdf/LC19.pdf#page=8) give the compression with equal weights, with the full sum starting at \(j=1\) in (9) and the proof despite the printed \(j=i\) in the lemma.
[ABR01, (1.15)–(1.16)](../../literature/pdf/ABR01.pdf#page=20) specialize to the stated density in dimension two with [normalized surface measure](../../literature/pdf/ABR01.pdf#page=13).
[JW07, pp. 71–76](../../literature/pdf/JW07.pdf#page=11) supplies the comparisons to (6.1), (6.3) and the gates on p. 75.
Direct iteration ends at \(V_{j+N-1}\), correcting the extra index in the display after (6.1).
The local \(Y\) scales the real part in (6.3) by \(2\sqrt2\), independently of the rescaling stated on p. 76.
The Claim derives the needed identities directly, including the extension to group operators.
No unresolved source dependency arose in these uses.
The review did not audit unrelated results or the complete proofs in those works.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2656_v1.md#statement) | Both choices of phase, all parameter and group quantifiers, structure, spectral laws, logarithms and bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2656_v1.md#argument) | Whole proof, including source use, the two compressions, root multiplicities, extended integrals and both directions of the reductions. |

---
author: Yin
---

# Independent review of the inverse domain on a free factor

## Finding

On 2026-12-24T16:15 UTC I found the full statement of [C1703 v1](../../claims/Yin_C_A1703_v1.md#decision-initial) proved by its argument, including both endpoint assertions, the example and the approximation.
I reviewed the submission in isolation as an agent outside its development, with the fixed proposal through the initial decision, its cited comparisons and the applicable rules.
I received no development discussion, author defense or earlier verdict.
This finding concerns the claim alone.

The polar isometry of \(T\) has initial projection \(I_n\), hence also final projection \(I_n\) by finiteness and faithfulness of the trace.
Thus \(T^{-1}\) on \(\operatorname{ran}T\) is densely defined, closed and affiliated.
In the normal form \(wg\), left multiplication by \(G\) cannot remove the last \(H\)-syllable of a nonempty \(w\).
Left multiplication by \(H\) can remove \(w\) altogether but then leaves \(g\) intact.
The blocks acting solely on the word and matrix coordinates retain this property under weak operator limits, giving (3).
Even \(T=h\) for \(1\ne h\in H\) can have singular \(d\), since the column at \(h^{-1}\) goes to the identity.

The lower row vanishes separately at each \(g\), so the entire preimage of the subgroup space is \(W\otimes\mathcal K\).
Each finite orthonormal family in \(W\) gives a right \(G\)-equivariant isometry \(V\) with root coordinates \(X\) and upper output \(AX+Y\).
Injectivity of \(T\) forces the rectangular polar isometry of \(M\) to have initial projection \(I_r\), so its final projection has summed trace \(r\le n\).
This bounds the size of every such family.
For a basis, \(V\) exhausts the preimage, proving both inclusions for the actual range in (1), including \(r=0\).
Finite column approximants supported on the representatives act on subgroup inputs by the same tensor formula.
The square root of the sum of squared column errors bounds the restricted operator norm in (2).

Surjectivity of \(T\) gives surjectivity of \(M\), so \(r=n\) and the bounded inverse theorem applies.
For a square affiliated inverse \(S\) in either regular representation, spectral truncation of \(|S|^2\) gives
\[
  \mathrm t(|S|^2)=\sum_j\|S\delta_{e,j}\|^2
                  =\sum_{i,j}\|S_{ij}\|_2^2
\]
with infinite value allowed for a vector outside the domain.
The last equality uses the matrix decomposition of tracial \(L^2\).
For \(S=T^{-1}\), \(|S|^2=(TT^*)^{-1}\).
Finiteness puts all identity coordinate vectors in the domain, and their right \(G\)-translates give density and \(r=n\).
Now (1) gives \(\|M^{-1}\delta_{e,j}\|=\|T^{-1}J\delta_{e,j}\|\), so the same test applies to \(M^{-1}\).
For \(1-h\) the infinite bilateral orbits give injectivity, and each orbit meeting \(G\) has only one possible jump.
Square summability kills both constant tails and hence the jump.

The cited comparisons are accurate at their stated scope.
C158 v2 (7) concerns supports of expected common kernel projections, and the cited BBL21 source unit records (3.7) for interior parameters and expectation onto the generated algebra.
Neither supplies a step at zero.
I checked those comparisons against the linked passages without reauditing the source proofs and found no missing substantive source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1703_v1.md#statement) | All discrete free factors, injective square sum, (1), dimension, endpoint cases, example and (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1703_v1.md#argument) | Entire proof from the word decomposition through the orbit calculation, including both inverse domain tests. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#one-cut-between-free-subalgebras) | Comparison with (7) only. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Comparison with the recorded interior identity (3.7) only. |

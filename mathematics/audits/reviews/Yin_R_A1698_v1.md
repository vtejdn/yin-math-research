---
author: Yin
---

# Matrix coefficients and repeated color sequences

## Finding

At 2026-12-24T18:34 UTC I independently checked the full statement and argument of [C1738](../../claims/Yin_C_A1738_v1.md#decision-initial) as submitted at 18:32 UTC.
I had no role in developing the proof.
I read the submission and then the cited mathematical interfaces in isolation, without proposer discussions, defenses or prior findings on the submission.
The estimates and free comparison pass, conditional on the stated results of C1737.
My check covers their application here and leaves their proof to separate review.

The hypothesis on dimensions gives the terminating case of C1737, with at most \(r\) nonempty input blocks.
Ordering the nested restrictions first gives upper triangular form, and the strict square hypotheses give a single block by part 2.
In each block congruence by \(B=S^{-1/2}\) takes \(S\) to \(I\) and \(H_b\) to \(B^*H_bB\), preserving the weight inequality by substitution.
For \(G=Y^*Y\), the identity \(G^{-1}=B(B^*GB)^{-1}B^*\) with the input change repeated on every column gives the asserted trace comparison.
The inverse image under \(B\) of the spectral subspace through \(s\) has unchanged tracial dimension and satisfies \(\|YBx\|\le s\|B\|\|x\|\), which gives the counting comparison by projection.

Two different reduced paths with identical endpoints would give a cycle of length at most \(4L\) after cancellation.
Thus the girth example works, with the last \(2r\) even lengths alone supplying (2).
The unique continuation at a column and the available backward edges at a row give exactly (6), including the empty word.
In (7) each ordered pair of vertices and matrix indices occurs at most once in the relevant path sum.
The ordinary trace estimate uses rank at most one for each block of \(P\) and \(YP\), while the tracial estimate uses a state at each vertex.
For the weighted sum the products of the two diagonal masses are bounded in total by \((\mathrm t P)^2=1\).

For each odd prefix the inequality in C1737 applies separately to every input column of the child matrices.
Each even child has exactly one such prefix, so the resulting square sum is bounded by \(F_{j+1}^2\).
This also covers missing paths and the single color case.
Summing the errors in (6) costs at most \(\sqrt{Mjn\,\mathrm t Z^*Z}\).
The weighted mean gives some positive \(j\le L\) with \(F_j^2\le 1/(2r)\), yielding (9) with the stated \(c\).
The rank-one test gives invertibility of the Gram matrix before the inverse test gives \(\mathrm t G^{-1}\le nL/c\).
For the projection test, \(a=c\delta/s^2\le L\) and \((\lfloor a\rfloor+1)/(2r)\le 1/\delta\), including when \(a<1\).
The linear count follows.

Every diagonal input dimension is at most \(r\), so (2) suffices for all blocks.
Backward substitution costs one factor of order \((nL)^{1/2}\) per block, or \(t^{-1}\) on the restricted subspace.
The diagonal counts bound the discarded dimension by \(O(nt)\).
Projection onto the discarded part is injective on the small spectral subspace, whose dimension therefore satisfies the same bound by polar decomposition.
Rescaling \(t\) gives the exponent \(1/h\), and the negative logarithmic integral is bounded since \(\int_0^1 s^{1/h-1}\,ds=h\).
All constants are uniform in the graph and edge unitaries.

In the free comparison a reduced alternating word determines a distinct endpoint within its parity.
Left multiplication by an inverse generator either cancels the last step or extends the word, giving (6).
Parseval bounds both square sums at all depths, so the same projection test needs no finite cutoff.
Faithfulness and the count exclude a kernel.
Conversely the polar isometry of an injective restriction to \(W\) would require at least \(\dim W\) units of regular dimension in the joint image.

### Source scope

The graph and weight references supply the stated interfaces.
For attribution of the qualitative free injectivity equivalence, two leads warrant checking.
These are the work of Mai, Speicher and Yin on the free field and the characterization of noncommutative rank by shrunk subspaces.
The submission gives no external locator for this comparison.
Verification of those sources for rectangular pencils in free Haar unitaries lies outside the supplied inputs and remains open.
The proof here establishes the comparison directly without relying on that identification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1738_v1.md#statement) | All graph hypotheses, girth example, estimates (3)–(5), strict square case and free comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1738_v1.md#argument) | Whole argument from normalization through the tracial tests, triangular estimates and free Fourier calculation. |
| [Finding](#finding) | [C1737](../../claims/Yin_C_A1737_v1.md#decision-initial) | Statement only, covering (1), the strict square case and the existence and size of the triangular decomposition. |
| [Finding](#finding) | [C1735](../../claims/Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Graph conventions and endpoint correlations (5)–(7) as used in the matrix argument. |

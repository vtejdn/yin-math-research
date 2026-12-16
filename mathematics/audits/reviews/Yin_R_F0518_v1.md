---
author: Yin
---

# Exterior derivatives and successive directed changes

## Finding

At 2026-12-16T02:49 UTC I independently checked the full [F0514 v1 candidate of 2026-12-16T02:47 UTC](../../claims/Yin_C_F0514_v1.md#decision-directed-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, its input and Task scope under the applicable rules before reading the input review.
I received no strategy notes, development dialogue or proposer defenses.
I checked the final wording repeating the frame bound \(k\le h\) in the invertible case after flagging the possible tie at the cutoff.

Both deterministic tests and the description of their exceptional pairs hold.
The choices in (2) may depend on the preceding steps.
The directed changes need not respect the Hermitian input law, so the finding gives no probability estimate for the unperturbed determinant and no Task completion verdict.

### Exceptional pairs

In singular coordinates \(LY=Z\operatorname{diag}(s_1,\ldots,s_k)\) and \(L^{\mathsf T}\bar Z=\bar Y\operatorname{diag}(s_1,\ldots,s_k)\), including on zero columns of the diagonal.
Both frames therefore satisfy the required residual bounds.
The coefficient between coordinates \((\mu,\alpha)\) and \((\nu,\beta)\) of the flattened site blocks is \(A_{\mu\nu}\varphi(e_{\alpha\beta})\).
The coefficient matrix has Hilbert–Schmidt norm \(\|A\|_{\rm HS}\in[c,\sqrt q C]\).
Each flattened frame has norm at most \(\sqrt q\) since fixing a channel gives a row restriction of an isometry.
Thus \(G\) has rank at most \(qk\) and norm at most \(q^{3/2}C\).

One coefficient column has norm at least \(c/\sqrt{qk}\).
Contracting it with \(\bar Z_i\) bounds the remaining functional's norm below by \(ce^{-b^3}/\sqrt{qk}\) for all but fewer than \(\eta n\) first sites.
For each \(i\) satisfying this bound, normalization and visibility on \(Y_l\) give modulus above \(ce^{-2b^3}/\sqrt{qk}>e^{-3b^3}\) except at fewer than \(\eta n\) second sites.
This counts at most \(2\eta n^2\) excluded pairs even when the second test depends on \(i\).

### Exterior derivative

For nullity \(r>0\), \(r\le h\) and the exterior degree \(N-r+1\) exceeds the rank by one.
In fixed singular coordinates the minor on \(r,\ldots,N\) has only one nonzero cofactor, equal to \(\prod_{a>r}s_a\).
Its derivative is an entry of the exterior derivative between unit wedge vectors, so the last diagonal functional gives (1).

For invertible \(L\) the smallness of \(s_1\) permits at least one index in the frame.
After division by \(\prod_{a>1}s_a\), the diagonal cofactors have weights \(s_1/s_a\) up to a common phase.
The retained functional has norm at least one by its first weight.
Even if \(s_{h+1}=e^{-b^4}\), all omitted \(s_a\) are at least this large.
Hence the remaining modulus is bounded by \(NCe^{-2b^4}\), and subtracting it from \(e^{-3b^3}\) leaves at least \(e^{-4b^3}\) eventually.

### Sequential choice and determinant

The \(h+1\) disjoint closed intervals start above \(b^4\), so at most \(h\) finite values \(-\log s_i\) can meet them.
The empty interval yields the claimed separation and scale, with every zero included among the first \(k\le h\) singular values.
For \(k=0\) the unchanged determinant already has the full product modulus.

At step \(a<k\), freeze the two leading singular bases of \(S_a\) before testing changes.
In the compression, changing just the last diagonal entry comes from a unit Hilbert–Schmidt direction and has derivative \(\|\wedge^a S_a\|\), including \(1\) at \(a=0\).
Thus the normalized derivative test gives the stated lower bound on the linear coefficient.
Outside \(O^2\), on loops or at the \(2a\) previously used endpoints one loses at most \(2n(n-|O|)+n+4an=o(n^2)\) additional pairs.
For the compressed determinant polynomial \(p\) of degree at most \(a+1\le k\), averaging \(\bar\lambda p(\lambda)\) over the \((k+1)\)-st roots gives exactly that coefficient.
The maximum of \(|p|\) on these roots therefore bounds the coefficient modulus from above, and the new exterior norm at a maximizing root dominates this maximum.

The final inverse estimate follows by bounding the largest \(k-1\) singular values by \(kC\) and using the determinant lower bound.
The complementary diagonal has inverse norm at most \(e^{-b^5}/t\), so the relative error there is at most \(kCe^{-b^5}\) and the relative determinant loss tends to zero since \(NkCe^{-b^5}\to0\).
Its perturbed inverse has norm at most \(2e^{-b^5}/t\).
After dividing the Schur complement by \(t\), the original small diagonal costs \(e^{-b^5}\) and the two off-diagonal blocks cost at most \(2k^2 C^2 e^{-b^5}\) together.
Since \(\log^+\|S_k^{-1}\|=O(b^4)\), the relative error is \(o(1/k)\).
The two lower determinant factors thus tend to one, and \(3kb^3\le1200q^2 b^4+3b^3\) gives (2) independently of \(\|L\|\).

### Inputs and sources

I checked the application against F0502 v1 and then consulted its [independent finding](Yin_R_F0506_v1.md#finding).
Taking \(J=\varnothing\) gives exactly the two visibility tests with complex linear functionals.
The estimate \(\log^-s_{h+1}=O(b^2)\) supplies the cutoff on the remaining chart or at a fixed permitted point, subject to the specified measurable correction and information conditions.
The simultaneous visibility for arbitrary corrections alone supplies no such tail estimate.
I used the existing review for this probabilistic input without re-auditing its underlying sources.
The new argument uses direct finite-dimensional calculations and I found no outstanding source issue.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Tests](../../claims/Yin_C_F0514_v1.md#statement) | All hypotheses, (1)–(3), scale, budgets and sequential quantifiers. |
| [Finding](#finding) | [Bilinear test](../../claims/Yin_C_F0514_v1.md#tensor) | Full argument from the two orientations, tensor norm and site count through both tests. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0514_v1.md#derivative) | Nullity, cofactor, cutoff ties and invertible remainder. |
| [Finding](#finding) | [Directed changes](../../claims/Yin_C_F0514_v1.md#changes) | Scale separation, disjoint endpoints, compression, phases and both determinant factors. |
| [Finding](#finding) | [Visibility and tail](../../claims/Yin_C_F0502_v1.md#statement) | Ordinary sites, both frames and applicability of the cutoff with the specified exceptions. |
| [Finding](#finding) | [Determinant problem](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scope of the application to small singular values only. |

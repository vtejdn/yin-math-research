---
author: Yin
---

# Independent review of the omitted-zero logarithm in a cyclic extension

## Finding

At 2026-12-13T22:54 UTC I independently reviewed for Yin the entire [candidate of 2026-12-13T22:50 UTC](../../claims/Yin_C_A0509_v1.md#decision-initial), with unfiltered Git blob hash `20b56d2d8c7be7c13d9859532ad4cf64bf15c979`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator, the review scope and instructions without the proposer's dialogue, defenses or prior findings on the candidate.
I formed my findings from the statement, argument, [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) and mathematical inputs before consulting the earlier reviews of supporting claims.
I checked the interfaces directly and relied on no earlier proof verdict.

**Verdict.** The proof establishes (1)–(4) and the stated transfers, including the singular rectangular case.
This gives sufficient conditions for individual finiteness and necessary conditions for failure in a cyclic extension.
The general finiteness and complexity questions remain outside this finding.

### Height coordinates and rank

For \(b=i+j\), moving \(t^b\) to the left of \(a_jt^{j+i}\) gives \(\alpha^{-b}(a_j)\) in the \(K\)-coordinate.
Increasing both negative indices by one leaves \(b-i\) unchanged and changes the exponent to \(-b-1\), so the upper left block of \(A_n\) is \(\alpha(A_{n-1})\).
The remaining column of \(D_n\) vanishes by nonnegative propagation.
Thus the kernel difference \(Q_n\) is exactly the initial projection of \(B_n\pi_{\ker D_n}\), including \(D_1\) with empty output.
Extension by zero at the left endpoint introduces a zero output there and preserves the last row action.
This gives \(H_n\le H_{n+1}\le M^2 I_m\), and the kernel of the strong limit is the intersection of the kernels.

On a central cut \(e\), right translation gives equal diagonal traces for the global projection multiplied by \(e\), and \(\alpha(e)=e\) identifies the cut in every block.
For \(N\) input heights the restricted kernel has dimension at most \(N(k\operatorname{tr}(e)-r(e))\) by compression.
The closed range fits into \(N+w\) heights and has dimension at most \((N+w)r(e)\) by the same calculation.
Keeping the first \(n-w\) inputs when \(n>w\) loses no output, so \(\rho_n(e)/n\) tends to \(r(e)\).
The increments are increasing by support inclusion, hence converge to this same limit and are bounded above by it.
Their first \(n\) deficits sum to \(nr(e)-\rho_n(e)\le wr(e)\), including \(n\le w\).
This proves (5) and (1) by normality.
For \(T=t^w\) the first \(w\) increments vanish and every later increment is one, attaining the bound.

### Logarithmic inequalities

The negative coefficients of \(TC_n\) are the rows of \(D_nQ_n\) in height coordinates, and \(B_nQ_n=Y_n\) since \(B_n\) kills \(\ker A_n\).
In \(C_nC_n^*\) the off-diagonal blocks of \(Q_n\) contribute only nonzero heights, so (7) uses the sum trace with no factor of \(n\).
For \(F=P/\sqrt\epsilon\) the mixed derivative of \(\operatorname{tr}\log(I+FF^*)\) is the trace of \(WW^*\) with
\[
 W=(I+FF^*)^{-1/2}F'(I+F^*F)^{-1/2}.
\]
This checks the rectangular calculation of C468 for the present finite output trace.
The character action preserves that trace, so the disk mean gives the first comparison in (8).
For the second, the segment stays above \(\epsilon I\), and the second derivative is nonpositive by cyclicity.
Writing \(D=T^*(\epsilon I+TT^*)^{-1}T\), the tangent bound is \(\operatorname{tr}(C_n^*DC_n)-\operatorname{tr}D\le r_n-s_\epsilon(T)\) since \(0\le D\le I\).

Adding the rank times \(\log\epsilon\) cancels the term \(-\log\epsilon\) on the positive spectrum and leaves zero contribution from the kernel.
For \(s>0\), the integrand \(\log(s^2+\epsilon)\) decreases from a finite upper bound for \(0<\epsilon\le1\), allowing the integral to tend to \(-\infty\) in (6).
At fixed \(\epsilon\), bounded strong convergence gives convergence of the traces of \(\log(I+H_n/\epsilon)\).
Taking this limit first makes the two rank corrections equal and leaves \(r-s_\epsilon(T)\rightarrow0\).
The upper bound in (6) at fixed \(\epsilon\) also passes to the upper limit for \(Y_n\), giving the first line of (2).
For \(r_n=r\) the corrections agree at that single stage.

On the spectral space of \(|Y_n|\) for \((0,x)\) every nonzero vector lies in the range of \(Q_n\) and its \(A_n\)-image has norm strictly below \(x\) times its norm.
The complementary comparison with \([x,\infty)\) takes place inside the initial space of \(A_n\), excluding its kernel.
Integrating the dimension bound gives the loss \((\rho_n-r_n)\log M=\rho_{n-1}\log M\), proving the rest of (2) and (3).
The argument includes \(M=1\), \(T=0\) and width zero.

### Transfer and limits

Integral coefficients remain integral under conjugation, and square padding adds only zero singular values.
Thus every \(Y_n\) has finite logarithm under the base hypothesis by (2).
On the scalar grid any positive deficit at \(n\) costs at least \(n/d\) in (1).
For \(Z\), testing against all central projections identifies the rank differences and their limit by faithfulness.
The commuting differences have spectra in the same finite grid in \([0,\min(m,k)]\), which persists under bounded strong convergence by polynomial calculus.
On the support \(e\) of a positive deficit each earlier deficit is at least \(e/d\), so \(n\operatorname{tr}(e)/d\le wr(e)\le w\min(m,k)\operatorname{tr}(e)\).
This verifies both thresholds.
In the direct sum of copies of \(C_2\), each finite support lies in a finite subgroup, where character blocks have integer ranks and subgroup averaging has scalar trace the reciprocal of its order.

An extension with infinite cyclic quotient splits by lifting a generator.
Finite subsets of a torsion-free abelian quotient generate free abelian subgroups of finite rank, and the preimages retain the same central \(Z\).
Right cosets preserve the spectral law and its pairing with every cut at a directed union.
Restriction to all \(h\) cosets at finite index multiplies both the scalar rank and logarithm by \(h\), giving denominator \(hd\).
The three factors \(B,E,\langle s\rangle\) of Chen's group meet the stated hypotheses.

Under the two hypotheses of L98, the polar part of an affiliated module isomorphism identifies the support traces as in C453.
Elimination over the division ring therefore gives the actual rank \(q\).
For \(q>0\), restricting the first pivot elimination to the selected rows and columns leaves the selected Schur complement, proving invertibility of the original \(q\)-square submatrix over the division ring by induction.
Its \([x,\infty)\) dimension is bounded by the corresponding full dimension since retaining all rows can only increase the output norm.
Subtracting from the common rank \(q\) bounds the full positive small mass by the submatrix mass, giving finiteness.
Rank zero contributes zero, and finite \(K\) gives the separate denominator \(|K|\) by ordinary matrix rank.
Finally failure upstairs forces both logarithmic divergences in (4) by (2) and precludes any equality of ranks by (3).
Replacing \(t\) by \(t^{-1}\) and shifting the interval by right unitary multiplication preserves the singular law.

### Source coverage

I found no missing substantive source input.
I used the recorded source inspections for Lück's corrected positive-spectrum convention and finite-index formula, Chen's group definition and the affiliated algebra operations underlying C453.
The coset and module calculations above check their applicability to left convolution and sum traces.
I did not re-audit the original source proofs or the other conclusions of those works.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate decision](../../claims/Yin_C_A0509_v1.md#decision-initial) | The inspected open candidate and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0509_v1.md#statement) | All of (1)–(4), both orientations, scalar and central hypotheses, iteration and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0509_v1.md#argument) | Whole proof including (5)–(8), limits, singular matrices, both thresholds and transfers. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Mixed derivative for the regularized rectangular polynomial. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Trace dimension under invertible affiliated changes of coordinates. |
| [Finding](#finding) | [Affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004) | Anantharaman and Popa, Theorem 7.2.8, for the finite tracial algebra of the base. |
| [Finding](#finding) | [Che26](../literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group) | The explicit semidirect products and their three torsion-free abelian factors. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) | Compression trace and projection domination on finite sets of heights. |
| [Finding](#finding) | [Luc22 convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omission of the kernel and finite group normalization. |
| [Finding](#finding) | [Luc22 restriction](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Subgroup induction and the factor of the index on restriction. |
| [Finding](#finding) | [L98](../../ledger/Yin_L_A0098_v1.md#cyclic-extensions) | The division ring and injective determinant hypotheses used for comparison. |

---
author: Yin
---

# Short prefixes under negative logarithmic drift

## Finding

At 2026-12-29T23:25 UTC, as an isolated reviewing agent for Yin, I independently checked the entire statement and argument in the [initial decision of C2480 v1](../../claims/Yin_C_A2480_v1.md#decision-initial) dated 2026-12-29T23:23 UTC.
I had no role in the proof's development and received the fixed proposal and its mathematical inputs without development discussion, author defenses or prior findings on the proposal.
The proof establishes (2), (5) and (7) with the stated uniformity and qualifications.

### A common subspace for the later rows

C565 (8) applies at \(k-\delta\) to each successive bounded product for the summed matrix trace.
No integrability at the lower end of the spectrum is needed here.
The leading integral tends to the full logarithm even for a limit of \(-\infty\), by separate convergence of the two parts.
A finite set therefore admits common parameters, preserved on each right coset under group inclusion, with the original trace read on the identity coset.

If the spectral projection through \(e^{-\beta d}\) had trace below \(\delta\), more than \(k-\delta\) units of trace would be above that threshold, contradicting (4) since \((k-\delta)\beta<b\).
The range of \((I-p)X_i\) has closure of trace at most \(k-\mathrm t(p)\), so the kernel projection \(q\) has trace at least \(\delta\).
The estimate \((u-j)\log M\le\beta d/2\) gives (8) on this same kernel for every later row in (9), including when \(M=1\).

A nonempty selection in (3) forces \(h\ge k\) by injectivity into the \(h\)-coordinate space, so \(0<\eta<1\) whenever the thinning is used.
The ratio \(g_{c,u}^{-1}g_{e,u}=g\) puts \(g\) on the left of \(B_e\) in the merged block.
Each merge preserves (3) on the retained indices, and skipping indices only enlarges the available gap and decreases the remaining span in (9).
At least \(a\eta^{K-1}\ge2\) indices survive.
After deleting one index each frequency is at most twice its previous value.
The sum of squared frequencies per off-diagonal entry is bounded by the largest frequency, giving (10) with the factor \(h\) and no torsion restriction.
This argument also covers one block, when \(Q=I\).

For \(r\) the range projection of \(Bq\), polar decomposition gives \(\mathrm t(r)=\mathrm t(q)\) by injectivity of \(B\).
The estimate on the image extends to its closure and gives \(rQr\le r/2\) since \(mL^4e^{-\beta d}\le1/2\).
Thus
\[
 \mathrm t((Q-I)^2)\ge \mathrm t\big((r(Q-I)r)^2\big)
          \ge \mathrm t(r)/4\ge\delta/4.
\]
The first inequality is contractivity of two-sided compression in trace two-norm and requires no invariance of \(r\).
This contradicts (10).

### Counting and variable signs

Put \(N=R(1+\lfloor\log_2 n\rfloor)\).
The base case \(a=2\) allows at most \(d_0\) integer points.
Each of at most \(N\) smaller intervals has diameter at most the first gap divided by \(R\), so prepending the first point rules out length \(a-1\) there.
The induction bound follows from \(1+N(1+N)^{a-3}\le(1+N)^{a-2}\) for \(a\ge3\).
Signed matrix units with repetitions realize every short integral prefix with at most \(K\) terms and at most \((K+1)^{2k^2}\) fixed columns.
No restart at the identity is required for subintervals, and a singleton contributes at most one.

Monotonicity of the negative logarithmic part and (6) bound its integral uniformly, while \(M\) bounds the positive part.
The injective square factors have full final support by finiteness.
C2452 (6) therefore gives additivity inductively, with finite logarithmic parts at every stage.
Each increase of the running maximum is bounded by the corresponding positive increment of \(z\), at most \(H+c\).
The claimed linear number of records follows, and any two records still satisfy the drift inequality after exceptional indices are dropped.
Trimming costs at most \(c/4\) per factor uniformly, so C565 (8) gives (4) with \(b=c/4\).
For fixed \(c\) the bound (5) summed over the columns is \(o(n)\), contradicting that count.
The upper estimate uses \(\|X_n\|\le K\) for a short endpoint or the stated sublinear bound on \(\log^+\|X_n\|\).

### Inputs and limits

For the product inequality and logarithmic additivity the recorded source checks of Fack and Kosaki, Theorem 4.2(ii), in C565 and [Haagerup and Schultz, Propositions 2.5–2.6](../literature/HS07/Yin_U001.md#affiliated-logarithms) cover the trace conventions and hypotheses used here.
I found no missing source for a substantive step at these interfaces.
In C1222 (4) a positive integral of \(f\) supplies a negative logarithm for a single sufficiently large pencil of (2).
The example is incidental to the estimates.
C2035 concerns support of powers of one matrix, and the Gram relation of C2074 imposes no successive left product of the required form.
This review accepts the stated inputs at their uses and does not re-audit their complete proofs, the original literature or a Task completion chain.
The count alone does not exclude a single short final product.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2480_v1.md#statement) | All hypotheses and conclusions, including embeddings, intervals, finite columns and exceptional indices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2480_v1.md#argument) | Whole proof, constants, compression, selection, counting and record times. |
| [Finding](#finding) | [C565](../../claims/Yin_C_A0565_v1.md#singular-values-and-brown-projections) | Product inequality (8) at a common leading length. |
| [Finding](#finding) | [C2452](../../claims/Yin_C_A2452_v1.md#changing-a-logarithm-by-composition) | Additivity in (6) on full supports with finite logarithmic tails. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#consequences) | Negative boundedly invertible integral example from (2)–(4). |
| [Finding](#finding) | [C2236](../../claims/Yin_C_A2236_v1.md#selecting-the-single-group-elements) | Finite adaptation of ratio merging and the Fourier coefficient calculation in (12). |
| [Finding](#finding) | [C2035](../../claims/Yin_C_A2035_v1.md#statement) | Comparison with bounded support of powers. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) | Scope of the comparison with the signed square root iteration. |

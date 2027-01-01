---
author: Yin
---
# Relative lattice indices and the limiting volume difference in C2951

## Finding

At 2027-01-01T20:22 UTC an isolated agent for Yin independently checked the entire [statement](../../claims/Yin_C_A2951_v1.md#statement) and [argument](../../claims/Yin_C_A2951_v1.md#argument) of C2951 v1 against the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
The reviewer took no part in development and received the fixed mathematical inputs without proposer discussion, defenses or prior findings.
I find the proof valid, including the equality construction and both cases of (8).
I checked the cited upstream mathematics for applicability, taking the fixed results as inputs without a new full review of their proofs.
The reduction alone leaves the lower bounds for arbitrary torsion-free inputs undecided.

### Index and finite products

In lattice coordinates the finite-index overgroup has a basis matrix whose inverse \(L\) is integral of determinant modulus \(I\).
Both \(L\) and \(LM\) have integral columns.
Thus multiplication by \(I\) clears the coefficients of the characteristic polynomial used in the proof.
For \(h=rD>0\), normality in the original metric makes the coefficient of degree \(D-h\) nonzero with modulus the product of the \(h\) positive singular values.
Their squares sum to \(D\eta^2\), giving \(I^{-1}\le(\eta/\sqrt r)^h\) independently of the lattice coordinates.
Infinite index is harmless, and zero defects need no logarithm.
For the planar rotation the numerator's first column is primitive for even \(N\).
Integral row operations reduce it to the first coordinate vector and column elimination leaves the other pivot \((N^2+1)^2\).
Division by \(N^2+1\) thus costs index \(N^2+1\), while both singular values of the difference are \(2/\sqrt{N^2+1}\).

In the sign recursion the off-diagonal blocks cancel in both \(H_DH_D^*\) and \(H_D+H_D^*\).
Consequently \(B^*B=B+B^*=I_D/k\) and \(B^{-1}=H_D^*/2\).
The two blocks of \(W\) have combined Gram matrix \(I_D\), and integrality propagates a single parity around the cycle.
The inverse sends each \(2e_i\) to a sign vector and sends \(\mathbf1\) to an integral vector whose pairwise differences are even, since distinct columns disagree at \(2k\) positions.
Hence \(B\Lambda\supseteq\Lambda\), and \((I_D-B)\Lambda+\Lambda=B\Lambda\) has relative index \(k^{D/2}\).
This attains (1) at \(r=1\) and \(\eta=k^{-1/2}\) as \(k\) runs through powers of two.

Summing (1) uses the maximum positive defect and \(r\log r\ge-1/e\).
The quotient map \((A+B)/B\to(A+B+C)/(B+C)\) induced by inclusion is onto, proving the triangle bound by index multiplication when both charges are finite.
The intermediate lattices after applying the first common change of coordinates are \(\phi(u)\Lambda_1,\Lambda_2\), so the last charge points toward \(V\Lambda_0\).
The [fixed supports and ratio](../../claims/Yin_C_A2484_v1.md#statement) permit \(81q^4/\lfloor q/20\rfloor^5\le1/16\) before choosing any table.
The assignments are invertible over a characteristic-zero field with the required single value at each label and identity at \(e\).
Thus [C2485 (1)](../../claims/Yin_C_A2485_v1.md#a-finite-rank-inequality) bounds the normalized rank of \(I_D-\phi(\zeta)\) by \(6\Delta\).
The operator norm is at most two for this difference, giving (3) and its stated convergence consequences, including zero errors.

### Compression and the two limits

On the scalar spectrum \(0\le x\le c^2\) the added polynomial decreases to \(\mathbf1_{\{0\}}(x)\).
Each finite regularization has strictly positive minimum on that compact interval.
Subtracting the logarithm from \(\log R\) gives monotone convergence with kernel contribution zero in the limit.
The factor \(1/(2m)\) cancels the square of the positive singular values and divides the contract logarithm by \(m\).

With \(b\) right translates per type, \(D=bmd\).
By [C2919](../../claims/Yin_C_A2919_v1.md#finite-selections) and [C2933 (7)](../../claims/Yin_C_A2933_v1.md#what-the-full-translation-equations-supply), each type contributes \(b\) copies of its diagonal expectation and the sum over types removes the orthogonal word by traciality.
The resulting trace is \(bd\,\mathrm t(C)\), separately for both words and also for shifted inverses.
The stacks have dyadic entries, and a common scaling of their adjoints adds the same logarithm to the joined and initial volumes.

For \(A\), the logarithm of each eigenvector expectation dominates the expected logarithm.
The reciprocal inequality goes the other way, so the excess over the regular trace decreases under a positive shift, proving (9).
For \(B\) conjugation by \(s\) preserves the trace.
For \(C_D=(A+B)/2\), Jensen on each eigenvector bounds its shifted reciprocal by the mean of the corresponding expectations of the two shifted inverses.
After integration all three volume increments lie in \([0,\delta_n(t)]\), so any difference of two increments costs at most one \(\delta_n(t)\).

Put \(q_0=\xi+2\sqrt{6\Delta}\).
The isometries \(sW_s,W\) are within \(q_0\) in normalized Hilbert–Schmidt norm, whence \(\|B-A\|_{2,D}\le2Rq_0\).
On the segment from \(A+tI\) to \(C_D+tI\) the inverse norm is at most \(1/t\), and normalized trace differentiation gives a volume change at most \(Rq_0/(2t)\).
This proves (10).
Using \(v_D(A+B)\le(\log2)/2+v_D(C_D+tI)\), (9) and the nonnegative regular volume of the sum gives the first bound of (7).
The coarse lower bound follows from \(v_D(A)\ge v(K_n)\) and \(A+B\le2RI\), and the upper bound uses \(g_n\ge0\).
With the strict margin \(2a\) in the example, the remaining margin exceeds \(a\) for large \(n\).
The term \(R\xi/(2t)\) costs at most \(a/2\), forcing \(\Delta\ge a^2t^2/(24R^2)\) and the stated lattice cost.

The regular sums decrease strongly even though their two terms need not commute.
At a fixed positive shift the bounded logarithms converge in trace, and the two infima over shifts and over \(n\) commute.
Condition (5) keeps the sum's limiting logarithm finite, so replacing the sum by its average subtracts exactly \((\log 2)/2\).
Take any sequence with \(n\to\infty\), \(\xi\to0\) and \(\Delta\to0\) for the fixed input.
For finite \(\mathcal P(Y)\), first taking the upper limit in (10) at fixed \(t\), then sending \(t\) to zero, gives \(g_n\to(\log2)/2\).
For \(\mathcal P(Y)=-\infty\), the first bound in (7) instead forces \(d_n\to+\infty\) in that order of limits.
Neither case requires control of \(n\) relative to the transport or rank errors.

### Shear, quantifiers and examples

The selected rows are \((-u,I_k)\) and \((-us,s)\) in block notation.
After elimination and a block column swap the second pivot is \(su(1-u^{-1}s^{-1}us)\) on each coordinate.
The commutator is cyclically reduced of positive length, so its regular law is Haar on the circle by the cyclic subgroup decomposition.
The [circle integral](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) is zero, with no atom at the root.
[Multiplicativity and the shear identity in C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) apply to the full logarithm, including this injective pivot with no bounded inverse required.
The selected Gram matrix is dominated by the full stack Gram matrix, proving (5).

On the output side the two-sided factor-four comparison gives a common kernel and changes the logarithm on its complement by at most \(2k\log2\) after taking the square root.
This also preserves divergence and covers \(B_0=0\).
For injective \(B_0\) full multiplicativity gives equality.
Thus an upper bound \(E\) in (8) gives the claimed \(-2k(E+\tfrac32\log2)\) lower bound.
Conversely (7) uses only the input logarithm and \(R\le1+\|Y\|_{\ell^1}^2\).
The trivial table and \(W_s=s^{-1}W\) are admissible by coordinate shifts, so the existential test is nonempty.
The extension is fixed for fixed \(G\), preserves torsion-freeness and changes the budgets to \(2k,\|B_0\|_{\ell^1}+2k\).
For a fixed template the same block formula adds a fixed letter \(u\) and one may use a fixed marking of \(H\).
Uniform bounds are taken across inputs after the separate limits.

The [C1222 examples](../../claims/Yin_C_A1222_v1.md#consequences) are boundedly invertible with norm at most three by both sparsity bounds.
Adding the off-diagonal block costs at most one in norm, hence \(R\le17\), and dividing the logarithmic loss by \(2k\) gives the claimed growing lower bound at varying sizes.
The [C1114 tail](../../claims/Yin_C_A1114_v1.md#statement) has divergent integral in the logarithmic variable.
Its [scalar construction](../../claims/Yin_C_A1114_v1.md#from-a-matrix-to-one-element) includes involutions, so this fixed divergent example does not settle the torsion-free case.

### Source scope

I checked [Ope26k, B1–B2, pp. 27–31](../../literature/pdf/Ope26k.pdf#page=27) in the specified local PDF.
The matrix formula on p. 28 gives \(\lambda d^{-1}\sum_i\log\sigma_i\), hence half the normalized row Gram logarithm at \(\lambda=1\).
The switch on p. 29 and Proposition B.4 on p. 30 give the cited orientation when the first array is the retained summand.
These passages support the comparison only.
I used the edition label supplied in C2951 and did not independently verify the cover date or audit the preprint's limiting valuation.
No external valuation theorem is needed for the argument.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2951 v1 statement](../../claims/Yin_C_A2951_v1.md#statement) | All hypotheses and conclusions, including the lattice variants, directed gaps and determinant-bound quantifiers. |
| [Finding](#finding) | [C2951 v1 argument](../../claims/Yin_C_A2951_v1.md#argument) | Whole proof, constants, equality examples, regularizations, limiting cases, shear and cited interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, group classes and scope of the reduction only. |

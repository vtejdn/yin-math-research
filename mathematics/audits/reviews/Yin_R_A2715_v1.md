---
author: Yin
---

# Integral kernel columns for independent weights along a shift

## Finding

At 2026-12-31T11:16 UTC an isolated agent for Yin independently checked the full statement and argument of C2730 v1 against the inputs below.
The reviewer had no role in developing the proof and received the mathematical text, the specified dependency passages and the Task contract without prior findings or development discussions.
The argument establishes the integer ranks, uniform integral spanning bound, unrestricted row estimate and subgroup comparison as stated.
There is a separate limitation on verification of the example's provenance below.

### Weights and coefficients

Projection to the infinite cyclic quotient and then to each site excludes torsion when the base is torsion-free.
Moving the shifts to the left in \(W^l\) gives the sites \(1-l,\ldots,0\) once each.
The absolute values multiply because different sites commute with each other and their adjoints, and the product trace gives independence.
Injectivity excludes mass at zero.
As the lower cutoff tends to \(-\infty\), the truncated mean decreases to the omitted-zero logarithmic integral since the logarithm is bounded above.
At each depth \(a\), choose the truncated mean below \(-2a\) and denote the truncated one-site variance by \(s_a^2\).
The untruncated sample mean is bounded above by the truncated sample mean pointwise.
The probability that the former exceeds \(-a\) is therefore at most \(s_a^2/(la^2)\), which can be made arbitrarily small by choosing \(l\) after the cutoff.
The weight \(x^*x\) doubles the logarithmic integral.
Under the stated complex strong Atiyah assumption a positive atom gives a nonzero integer kernel dimension at most one, forcing scalarity by faithfulness.

The polar part of \(x\) is unitary by equality of the traces of its initial and final projections.
Thus the prescribed lamps on either side of zero have the same law, and \(x(x^*x)=(xx^*)x\) gives precisely the transition from site zero to site one.
For positive \(x\), taking the positive square root preserves diffuseness or scalarity.
Induction on distinct sites excludes zeros of a nonzero polynomial almost surely by conditioning on the coefficients in the last variable.
Scalar integral lamps are integers.
In both cases the shift is a ring automorphism and the fraction field embeds in the affiliated ring since all nonzero denominators are injective.
The identity \(WW^*=Y_1\) justifies the order \(T^{-1}Y_1\).
Clearing negative powers by left multiplication by \(T^d\) preserves the kernel, and each original lamp or converted adjoint costs at most \(M^2\) in coefficient sum after any index shift.
In the second list each monomial contributes just one displacement irrespective of its length.

### Finite heights and rank

In the compression of C411 (8) the cosets are \(z^fH\), each diagonal block has the original summed trace, and the output set is \(F+S\).
The finite kernel sits in the global kernel and the finite range sits in the global range, giving the two directions of (3) without any rank assumption on \(H\).
Applying \(T^s A'_s\) to \(T^f c_f\) gives \(T^{s+f}\sigma^{-f}(A'_s)c_f\), verifying (4) with the indicated order of the diagonal factors.
These factors are affiliated units over \(H\), with nonnegative exponents sufficient in the weighted case.
Pivot elimination takes place in the commutative field before extending to right affiliated columns.
The free coordinates of the resulting columns form the pivot determinant times the identity, so they span even after extension.
The empty pivot gives the identity and full column rank gives the zero kernel.
For any bounded matrix \(C\), \(CC^\dagger\) projects onto its closed range and generates exactly its affiliated image.
Thus the lifted columns restricted to inputs over \(H\) have joint range dense in the finite kernel.
Compressing their global range projection gives
\[
 n|F|-|F+S|\operatorname{rk}_\Gamma A'
 \le \dim_H\ker A'_F
 \le |F|\operatorname{rk}_\Gamma V_F,
\]
which proves (5) since \(A'V_F=0\).

The scalar argument uses the unique first output from the first occupied height and the least nonzero coefficient.
Arbitrarily long intervals in (3) give rank one and hence dense range for every nonzero scalar of the allowed form.
For a positive rank increment, (5) first gives a column outside the smaller kernel with no integrality assumption on the increment.
Its row image is a nonzero scalar of the same form by the shift relation, proving that the increment is one.
This proves integer rank also for \(V_F\) before rounding the loss in (5).
The weighted interval has excess at most \(2d\), including \(d=0\).
In the other case the count of multiplicity vectors bounds \(|jS|\) independently of the displacements, so exponential growth cannot persist up to the computable \(q\).
With \(r\le N\), at most \(N^2\) entries cost at most \(r!L^r\) each before lifting, and \(f\le 2dn\) in the weighted case.
This verifies the total bound \(K\), including the optional single zero column.

### Affiliated graphs and outputs

In C516 (3) the equation \(y=a^*w\) imposes initial support and \(a^*(ay-u)=0\) imposes \(ay=aa^\dagger u\).
Together they specify \(a^\dagger u\) even for a rectangular or singular matrix.
Adjoints reverse compositions and commute with relative inversion, so the fixed expression gives a bounded number of equations in the same alphabet after clearing rational scalars.
Selecting outputs of the spanning columns gives the projection's affiliated image, hence its closed Hilbert range, without increasing the coefficient sum.

Right cosets preserve the range identity in every overgroup.
Some \(Jv\) is nonzero whenever \(J\pi\ne0\), so its squared coefficient norm is at least one while \(vv^*\le VV^*\le K^2\pi\).
No bound on the integral row is needed.
Subgroup expectation contracts the coefficient sum and gives \(Q\le K^2B\).
For \(F=\pi_{\ker Q}\), bimodularity and trace faithfulness force \(FJV=0\), hence \(FJ\pi=0\) and \(FBF=0\), giving the reverse kernel inclusion.
Inside the common support the two spectral spaces in the argument have zero intersection by the strict upper threshold for \(Q\).
The dimension inequality gives the count comparison, and integrating from \(1\) to \(K^2\) after rescaling costs at most \(2\operatorname{rk}(Q)\log K\).
The norm bound controls the positive logarithm with the summed trace.
For the trivial subgroup the nonzero integer characteristic coefficient bounds the product of the positive eigenvalues below by one, leaving at most \(l-1\) other factors.
The common support then transfers the least eigenvalue estimate to \(B\).

### Source scope and Task boundary

The two invoked arguments from C411 and C516 apply at the passages checked above.
C1604 supplies the coordinate motivation on its specified group.
C1114 gives injectivity and a diffuse law for \(x^*x\), with divergent negative logarithm, so the example applies to \(x\) by halving that logarithm.
Its statement restricts the form of finite subgroups but does not itself assert the existence of a nontrivial one.
Verifying the descriptive sentence about torsion in that particular construction requires checking the construction beyond the supplied statement.
No step of the estimates depends on this description.
The review uses the two background statements at their indicated scopes and does not audit their proofs.
The row estimate alone yields no control of the full negative logarithm, and the subgroup comparison still requires a lower bound on the subgroup.
This review covers the restricted obstruction for A0006 v2 and does not assess Task completion or the full set of lower bounds for general and torsion-free groups.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2730 v1 statement](../../claims/Yin_C_A2730_v1.md#statement) | All hypotheses and conclusions for both alphabets, projection choices, rows and subgroups. |
| [Finding](#finding) | [C2730 v1 argument](../../claims/Yin_C_A2730_v1.md#argument) | Entire proof and scope discussion, with the stated limit on the torsion description. |
| [Finding](#finding) | [C411 v1 finite windows](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | Compression at (8) for the height quotient. |
| [Finding](#finding) | [C516 v1 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Affiliated graph at (3) and output selection. |
| [Finding](#finding) | [C1114 v1 statement](../../claims/Yin_C_A1114_v1.md#statement) | Spectral assumptions and limits of the example. |
| [Finding](#finding) | [C1604 v1 coordinate tests](../../claims/Yin_C_A1604_v1.md#all-coordinates-and-all-actions) | Background gap criterion on the specified group. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace and logarithm conventions and comparison of scope only. |

---
author: Yin
---

# Independent review of the fixed root value recursion in C2763

## Finding

At 2026-12-31T15:20 UTC I independently checked the full statement and argument of C2763 v1 for Yin.
I had no part in developing the proof.
I received the fixed mathematical text, the A0006 v2 contract and the relevant C2761 and C2212 passages under the isolated review rules, with no development discussion, assessments or prior findings.
The conclusions follow, with the range in the residual argument understood as the closure of the range.
This review covers the reduction and the sufficient refutation test, leaving the determinant questions in the contract open.

### Branches and minimization

In C2761 with \(k=q=1\) the signs are \(+,+,-\).
Contracting type-zero stars leaves a graph in which a closed trail would force two inverse free letters separated by the identity of \(H\), retracing an edge.
Thus each outgoing coset has precisely the child list in C2761 (5), with only the parent removed.
There are two children at its incoming point and three at each other point.
Every child has two further outgoing cosets.
Right translation identifies each coset summand with the same \(H\)-space for \(C\).
Once the parent value is fixed, disjoint descendants allow independent choices and energies add across cosets.
In particular three root branches each contribute \(\tau C\) at depth zero, accounting for the factor \(1/3\).

For a signed sum \(s\) of \(m\) complex entries the least squared norm is \(|s|^2/m\), attained by equal signed shares.
After factoring out the signed parent value, the two costs per child therefore give \(u_n|z(1)-1|^2\) and \((2u_n/3)|z(v)|^2\) for \(v\ne1\).
A zero parent permits the zero subtree.
Finite \(z\) requires only finitely many nonzero shares, so approximation of each of their descendant costs preserves both the prescribed values and the depth.
Boundedness of \(C\) then justifies the infimum over \(\ell^2(H)\) in (6), including for infinite \(H\).

For fixed \(z(1)=x\), the squared norm of evaluation in the \(C+tI\) inner product is \(r(t)/t\).
Subtracting \(t|x|^2\) gives the weight \(t(1-r)/r\) on \(|x|^2\).
Minimizing against the weight \(u_n\) on \(|x-1|^2\) gives (2).
Faithfulness and \(C\ne0\) give \(u_0>0\) and \(0<r(t)<1\) even if \(C\) has kernel.
Continuity excludes a positive limit of \(u_n\), and monotonicity of \(r\) makes the positive increments nonincreasing.

### Logarithmic estimates

With \(\gamma=\frac23(1-e^{-1})\), inversion of (2) gives \(\gamma\min(1,\Delta_n)\le r_n\le\min(1,\Delta_n)\).
The logarithmic interval lengths are exactly \(\Delta_n\).
The error between endpoint sums through \(N\) is at most \(\Delta_0(r_0-r_{N+1})\), so
\[
 I\le J(C)-a_0\le \gamma^{-1}(I+\Delta_0).
\]
The bound \(1-r_0\ge u_0/(1+t_0)\) gives \(\Delta_0\le a_0+\log(5/2)\).
Nonnegative spectral integration includes the atom at zero, and \(\tau\log(C+t_0I)+a_0\) lies between \(\log(2/3)\) and \(\log(5/3)\).
These bounds prove (3) also for infinite logarithmic loss.
For each fixed input \(\Delta_n^2\le\max(1,\Delta_0)\Delta_n\min(1,\Delta_n)\), and the reverse comparison has constant one.
For a finite square sum, Cauchy–Schwarz bounds the upper limit of \(a_n/\sqrt n\) by the square root of every tail sum, hence by zero.

### Projection and integer tests

C2212 uses exactly these \(L_i\) and \(d_i=C_i\).
By C2212 the limit of \(\tau((1-C_i)^{2n})\) is zero, so spectral calculus and faithfulness give \(\ker C_i=0\).
In the coordinate argument, \(F=A^*A+\pi_{\ker A}\) is injective and adding the coordinate columns leaves the row rank full.
The regularized logarithms telescope before taking limits, with \(F\) equal to the identity on the kernel.
Thus the kernel contributes \(\nu(A)\log 2\) to the final positive logarithm and zero to the initial one.
The latter gives \(2\mathcal P_H(A)\) on the complement, with the required summed trace and no subtraction of infinities.
For \(A=0\) each \(C_i=I/2\), consistent with this correction.

The precise identity used in (4) is \((\ker L_i)^\perp=\overline{\operatorname{ran}L_i^*}\).
The phrase “closed range” should be read as this closure.
Actual closedness need not hold.
For \(k=i=1\), \(H=\langle h\rangle\cong\mathbb Z\) and \(A=1-h\), the map \(L_1^*(s,t)=(As,s+A^*t,-s)\) is injective but sends \((0,t)\) to vectors of arbitrarily small norm for normalized indicators \(t\) of long intervals.
Only the infimum of residuals is used, so this wording does not affect (4).

On each right coset the squared projected norm uses the same final diagonal \(C_i\), and removing \(w\) on unused cosets cannot increase the residual.
Finite approximation, taking real parts with root value one, and rational approximation keeping that coordinate exact preserve the infimum.
Clearing a common denominator recovers the ratio in (4), and dividing any integer test by its nonzero root value gives the converse.
Positivity at finite depth excludes a zero numerator.

### Quantitative conclusions and scope

Weighted Cauchy–Schwarz and the tail bound for \((n+1)^{-3/2}\) give the factor \(2\cdot3=6\) in the squared average estimate.
The squared large increments together with \(a_0^2\) cost at most \(J(C)^2\), and the small increments cost at most \(J(C)\).
Conversely \(a_n\ge n\Delta_n\) controls all \(n\ge1\) with factor four.
Using \(2a_0\le 1+a_0^2\) in the initial bound gives \(K_1=5\) in (5).
With \(S=\sum_i J(C_i)\) we have \(k+B(A)\le k+6S+6S^2\le6(k+S)^2\), giving \(K_2=6\).
The remaining positive logarithm is bounded by \(k\log(1+\|A\|_{\ell^1}^2)\), and \(\nu(A)\le k\).
This preserves individual and uniform finiteness for the original matrices, including on restricted families of base groups.

For each index the supremum of the positive part of the negative log of the normalized residual ratio is exactly \(a_n(C_i)\), since \(0<u_n\le1\).
Independent approximation for any finite list followed by the supremum over finite lists recovers \(B(A)\).
The proposed witnesses on one fixed input would give \(a_n(C_i)\ge c\sqrt n+\log 3\) along an unbounded sequence, contradicting the finite-loss conclusion.

I checked the two project inputs at the uses below.
The squared average bound is a nonsharp form of the discrete Hardy inequality, proved directly in C2763.
I did not verify an external attribution for that inequality within the restricted inputs.
No external sharp constant or unproved version of the inequality is needed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2763 statement](../../claims/Yin_C_A2763_v1.md#statement) | All scalar and matrix hypotheses, estimates and finite tests. |
| [Finding](#finding) | [C2763 argument](../../claims/Yin_C_A2763_v1.md#argument) | Entire proof, including both directions of the comparisons and the sufficient refutation test. |
| [Finding](#finding) | [C2761 construction](../../claims/Yin_C_A2761_v1.md#a-matrix-of-free-translations) | Formula (1), graph and depth at scalar size and unit weight. |
| [Finding](#finding) | [C2761 tree](../../claims/Yin_C_A2761_v1.md#the-tree-and-its-weights) | Tree proof and disjoint children in (5). |
| [Finding](#finding) | [C2212 scalar tests](../../claims/Yin_C_A2212_v1.md#recovering-a-matrix-by-scalar-tests) | Final projection diagonal, vanishing power limit and first equality of (3). |
| [Finding](#finding) | [C2212 coordinate argument](../../claims/Yin_C_A2212_v1.md#adding-one-coordinate) | Kernel, rank, regularization and logarithmic telescoping at the stated matrix input. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, matrix trace and individual and uniform quantifiers for comparison only. |

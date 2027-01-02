---
author: Yin
---

# Independent review of the complex dyadic example on the Klein bottle group

## Finding

At 2027-01-02T10:17 UTC an isolated agent for Yin reviewed the complete statement and argument of C3068 v1.
The reviewer had no part in developing the proof and received the fixed mathematical text, the A0006 v2 contract and the upstream inputs listed below.
No prior review, assessment, development discussion or author defense was used.
The argument establishes the stated example for each admissible summable reciprocal ratio sequence and the real coefficient obstruction at the specified regularity.

### Coset matrix and positivity

In the decomposition into \(L\) and \(sL\), the relations \(Hs=sH^\sigma\) and \(sGs=uG^\sigma\) give the two columns in C3067 (4) over complex coefficients.
The two diagonal trace contributions for a spectral projection agree because right translation by \(s\) commutes with left convolution and carries \(\delta_e\) to \(\delta_s\).
Thus the Haar integral of the summed matrix trace is twice the regular trace.
Multiplication by the displayed unitary gives C3068 (3), with the odd term \(r\) cancelling in both off-diagonal entries.
The constant endpoint data make \(p+q,r\) periodic and \(p-q\) antiperiodic to all orders, so \(w^{-1}(p-q)\) glues periodically.
The step in C3064 (3) fits each interval by affine rescaling, and \(M_iM_j\le M_{i+j}\) absorbs all products under C3065 (1).

The coefficient \(A\) stays at one during the first transition, \(B\) during the next two, \(D\) during the fourth and fifth, and \(C_0\) during the last.
The order also keeps \(AC_0,AD,BC_0\) zero.
Writing \(z=\cos x\), the determinant is
\[
 AC_0+AD(1-z)+BC_0(1+z)+(BD-E^2)(1-z^2).
\]
In the third gap \(B=1\) and \(A=C_0=0\), so squaring the adjusted \(E\) to obtain \(D\) preserves the zero determinant.
In the first gap \(D=C_0=E=0\), leaving \(A,B\) free to change by less than \(1/4\) each.
The functions \(A,B,C_0,D\) remain nonnegative and \(A+B+C_0+D\ge1/2\).
The compact supports leave the second gap and both endpoint neighborhoods unchanged.

### Rounding and the coefficient bound

For frequency \(n/2\), the cosine and sine integrals give \(\Re m_{n/2}\) and \(-\Im m_{n/2}\), respectively.
The initial function may depend on the parity of \(n\), since a common correction changes these integrals by the same linear map for either parity.
Opposite frequencies follow by conjugation and zero needs just one real coordinate.
At step \(n\) the vector of prescribed changes vanishes at old coordinates and has size \(O(2^{-C_1 n})\) at new ones, including zero at the first step.
The inverse Gram estimate and strip bound in the proof of C3067 (5) therefore give the same summable \(e^{O(n)}2^{-C_1 n}\) bound for the polynomials.
The cutoff, regularity and smallness conclusions apply, and uniform convergence preserves every fixed moment.

Rounding \(E\) before changing \(B\) accounts for the change in \(D\).
The two cosine coefficients \(B-D,B+D\) then receive the same increment, and the final change of \(A\) affects only the two constant coefficients.
Taking a common maximum of the mesh exponents is valid since the dyadic grids are nested.
For \(G\) the shifted frequency is \(k+1/2\), with \(1+|2k+1|\le2(1+|k|)\).
Thus \(C=2C_1+2\) suffices even after expansion of the trigonometric factors, which introduce only \(j=0,\pm1\).
At \(x=0\) the function \(F\) equals \(1/2\) near the first endpoint and one in the second gap, ruling out finite Fourier support.

### Spectrum and the real coefficient restriction

The positive eigenvalue is \(p+q\) wherever the trace is nonzero.
Its lower bound \((1-|\cos x|)/2\) confines zeros to a Haar null set and confines the positive sublevel set at \(y\) to arcs of total length \(O(\sqrt y)\) in the second angle.
On the second gap the exact value \(1+\cos x\) gives length comparable to \(\sqrt y\) near \(\pi\) even after omitting the zero.
With the trace factor above this proves (2), and \(q\int_0^\infty t^{q-1}b_X(e^{-t})\,dt\) converges for every \(q>0\).
The count is bounded near \(t=0\) and decays as \(O(e^{-t/2})\) at infinity.
In \(K_h\) the right cosets carry copies of the same operator, with the identity vector in the original copy.
The extra dual coordinates leave the matrix and derivative bounds unchanged.

For \(\mu_n=n\ell(n)\ell(\ell(n))^2\) the reciprocals are summable by the integral test.
The maximal frequency integration by parts of C3066 gives its rate (7) for both \(F,G\) with one choice of functions, hence every \(\beta>1\) with constants allowed to depend on \(\beta\).
Only the decay rate is transferred from C3066, with no reciprocal function assertion.
For real group coefficients that rate implies the exponent two estimate of C1393, whose derivative bound costs at most \((n^n/n!)^2\le e^{2n}\) to pass to ratios \(j\ell(j)^2\).
For either choice of ratios and each \(q>0\), \(j^q/\mu_j\ge j^{-1+q/2}\) eventually.
C3067 (2) then forces integer rank under the finite moment supplied by (2) of C3068.
This exclusion concerns the specified regularity and uses reality of the group coefficients.

### Source and scope limits

The fixed project inputs supply the cited steps at the indicated scopes.
The weight convention is explicit in C3064, and I found no further external theorem needed for the new deductions.
I checked applicability of the upstream inputs, including the use of the moment argument with two lists, without independently certifying their complete proofs or the underlying literature.
The example has infinite support in a smooth enlargement, so it leaves the integral group-ring bounds of A0006 v2 undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3068 statement](../../claims/Yin_C_A3068_v1.md#statement) | All hypotheses, coefficients, rank, counts, moments, decay, real restriction and subgroup extension. |
| [Finding](#finding) | [C3068 argument](../../claims/Yin_C_A3068_v1.md#argument) | Whole construction, joint rounding, spectral estimates and all cited interfaces. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Regular trace and distinction from the integral finite support questions only. |
| [Finding](#finding) | [C3064 statement](../../claims/Yin_C_A3064_v1.md#statement) | Weight hypotheses and rescalable smooth step (3). |
| [Finding](#finding) | [C3065 statement](../../claims/Yin_C_A3065_v1.md#statement) | Derivative condition (1) and positive singular count and moment conventions. |
| [Finding](#finding) | [C3065 argument](../../claims/Yin_C_A3065_v1.md#argument) | Product bound and integration over levels. |
| [Finding](#finding) | [C3066 statement](../../claims/Yin_C_A3066_v1.md#statement) | Fourier rate (7) and its logarithmic consequences. |
| [Finding](#finding) | [C3066 argument](../../claims/Yin_C_A3066_v1.md#argument) | Choice of ratios and integration by parts for (7). |
| [Finding](#finding) | [C3067 statement](../../claims/Yin_C_A3067_v1.md#statement) | Group and coefficient conventions and the divergent series implication of (2). |
| [Finding](#finding) | [C3067 argument](../../claims/Yin_C_A3067_v1.md#argument) | Coset and trace formula (4), localized moment corrections (5) and the Gram argument used for two lists. |
| [Finding](#finding) | [C1393 statement](../../claims/Yin_C_A1393_v1.md#statement) | Logarithmic derivative and Fourier conventions at exponent two. |
| [Finding](#finding) | [C1393 argument](../../claims/Yin_C_A1393_v1.md#derivatives-and-fourier-coefficients) | Fourier decay to derivative bounds on a finite-dimensional torus. |

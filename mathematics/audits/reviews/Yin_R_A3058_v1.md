---
author: Yin
---

# Prescribed determinant factor and uniform commuting tests

## Finding

On 2027-01-02T09:39 UTC an isolated agent for Yin independently checked the full statement and argument of C3063 v1 and found no gap.
The reviewer had no part in developing the proof and received the fixed claim, the A0006 v2 contract and the four mathematical inputs below, without development discussions or earlier review conclusions.
The finding takes the upstream results at their stated scopes and checks their applicability here.

### Real bounds and continuation

On the real torus \(1\le\rho\le 3^\alpha\), so \(h\ge 1-\eta\) and \(g,g^{-1}\le e^{3^\alpha}\).
The term \(gh^\iota+g^{-1}h\) is uniformly positive and \(b h h^\iota\) is nonnegative and bounded.
This proves both comparisons, including equality \(ff^\iota=1\) at every zero of \(b\).
Simultaneous negation preserves the formula, and a sufficiently narrow strip keeps \(2-\cos\xi\) in the right half-plane.
For the longer continuation, \((2+\cosh 3)^\alpha<20\) bounds the modulus of every determination in the strip.
The zero at \(i\operatorname{arcosh}2\) is simple, so each turn multiplies the parameter by \(\omega\) while leaving the angle arguments of \(H\) single-valued.

On the chosen rectangle the minimum of \(e^{\rho A}-e^{\rho A\operatorname{Re}\omega}\) is positive.
Choosing \(2\lambda\eta\) below half that minimum separates the moduli of the two values of \(F_*\), hence also bounds the modulus of the difference of their squares away from zero.
This suffices for inversion even though the second row can be complex.
For a unit coefficient vector the real first derivative bound \(M=e^{O(n)}\) gives \(a^2\ge c s^4/M^2\) at an inner point with modulus \(s\), by integration on a disk of radius \(c' s/M\).
The [disk estimate in C2621](../../claims/Yin_C_A2621_v1.md#an-exponential-lower-bound-for-a-moment-matrix) applies in the second angle with uniform radii because the path stays away from the zeros and the strip boundary.
On the lifted disks the bound is \(e^{O(n)}\), independently of derivatives of \(b\), since the germ uses the constant \(\lambda\).
After inversion the two polynomials alone propagate around both real circles with the same type of bound and a fixed positive power of \(a\).
The cosine norms squared are one at zero and \(1/2\) otherwise, so the resulting lower bound (6) holds also when one polynomial vanishes.

### Moment map

Differentiating the reciprocal contributes \(-f^{-2}\) in (8).
Inside the arc the product is the stated weighted square, while outside it the ratio of the absolute error bound to the lower bound is at most
\[
 c_1^{-1} e^{(C_7+C_1)n}\big(W(d)/W(d/2)\big)^{Ln}.
\]
The base of the last power lies strictly between zero and one for every allowed \(d\).
Thus one choice of \(L\) gives coercivity for every \(n\ge1\), and the square derivative has the asserted inverse bound without symmetry.
The old \(F_*\) in (7) makes the variation affine, with norm \(e^{O(n)}\|v\|\) even on the full complex domain.
On the chosen real ball the reciprocal has bounded inverse-cube factor and the number of moments costs at most a polynomial in \(n\).
The [contraction in C2621](../../claims/Yin_C_A2621_v1.md#simultaneous-rounding) therefore applies with Lipschitz bound \(e^{(C_8+C_{11})n}r_n\) and initial displacement at most \(r_n/2\).
The Euclidean rounding error is \(O((1+n)2^{-C_{13}n})\), small enough with one integer \(C_{13}\).
The summable perturbations preserve (5), and uniform positivity passes both fixed moment lists to the limit.
Each frequency is first fixed at \(n=\max(1,\|m\|_\infty)\), so a single enlarged integer \(C\) gives (3) for both signs.
All constants so far can be chosen from \(d,\lambda\) alone.

### Flat points and commuting estimates

At a flat point every first-variable jet of the test vanishes identically in the second real variable by analyticity there.
Each coefficient of the formal identity uses only finitely many fixed jets of \(b\), so it continues around every repetition of the loop.
The distinct values \(\omega^k\rho(\phi)\) accumulate inside the parameter disk.
The identity theorem therefore gives the same polynomial relation for every \(z\), with coefficients independent of \(z\).
A nonzero analytic coefficient jet stays nonzero somewhere in the required open half-circle.
At this choice of \(\phi\), the constant term varies with \(z\) whenever \(\sin\theta_0\) or \(b(\theta_0)\) is nonzero, since \(|H_z(0)|<1\) at the fixed angles.
When both vanish, nonnegativity forces \(b'(\theta_0)=0\), and \(\cos\theta_0\sin\phi\ne0\) gives variation in the linear term.
In either case there are infinitely many distinct roots in \(\mathbb C((u))\) of one nonzero polynomial, a contradiction.
This also excludes finite Fourier support by testing the first power against its proposed finite expansion.

The [compactness argument of C3061](../../claims/Yin_C_A3061_v1.md#no-flat-point-including-in-the-closure) uses equicontinuity at each derivative order for the circle functions and Cauchy bounds on compact subsets for \(H\).
The limiting pair still satisfies (1) and (5), and evaluation at \(\rho\) takes place on a compact subset of the complex domain.
Thus each subsequential limit of \(f\) admits the same jet argument, even without continuity of the selection of \(H\).
For a fixed family with the stated common derivative bounds this verifies the uniform list hypothesis with two coordinates and powers through the prescribed degree.
In C2708 the normalized jets of each bounded frequency group are controlled independently of the list, so passing to a convergent subsequence of lists preserves the contradiction from a nonzero limiting jet vector.
The subsequent frequency estimates require only the resulting uniform derivative estimate, common bounds on finitely many derivatives and the list-independent character bound, as detailed in C3062.
Grouping by distinct elements of the extension gives a maximum vector norm at least the largest coefficient modulus, the correct direction for the scalar sublevel bound.
The same estimate applies to every formally nonzero collected minor, with bounded dimensions, degrees and term counts.
It preserves generic rank almost everywhere and controls the lower tail of the product of the leading \(j\) singular values divided by \(h_j\).
The common supremum bound controls the upper tail.
Taking successive log differences and integrating the logarithm of the product of the first \(r\) singular values gives (3) of C3062 with the summed matrix trace, including the zero matrix by \(h_0=1\).
This use entails no frequency bound.

### Sources and limits

The cited local arguments supply the required estimates and conventions.
I found no missing substantive external input in the new proof.
The review does not certify the full upstream proofs or decide either integral group-ring lower-bound question in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3063 v1 statement](../../claims/Yin_C_A3063_v1.md#statement) | All prescribed factors, bounds, dyadic moments, flatness exclusions and uniform commuting conclusions. |
| [Finding](#finding) | [C3063 v1 argument](../../claims/Yin_C_A3063_v1.md#argument) | Whole proof, including both continuations, the nonsymmetric derivative, simultaneous rounding and all limiting and commuting interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope and trace convention only. |
| [Finding](#finding) | [C2621 v1 argument](../../claims/Yin_C_A2621_v1.md#argument) | Disk propagation and contraction around (5) and (6). |
| [Finding](#finding) | [C3061 v1 argument](../../claims/Yin_C_A3061_v1.md#argument) | Compactness by finite nets and Cauchy estimates. |
| [Finding](#finding) | [C2708 v1 statement](../../claims/Yin_C_A2708_v1.md#statement) | Exponential polynomials, list hypothesis, normalization and arbitrary torsion-free abelian extensions. |
| [Finding](#finding) | [C2708 v1 argument](../../claims/Yin_C_A2708_v1.md#argument) | Dependence on the list in the jet argument and removal of frequency costs. |
| [Finding](#finding) | [C3062 v1 statement](../../claims/Yin_C_A3062_v1.md#statement) | Scalar and matrix conclusions (2) and (3) only. |
| [Finding](#finding) | [C3062 v1 argument](../../claims/Yin_C_A3062_v1.md#the-uniformity-over-the-functions) | Uniform form of C2708, character grouping and exterior powers for the two-coordinate list. |

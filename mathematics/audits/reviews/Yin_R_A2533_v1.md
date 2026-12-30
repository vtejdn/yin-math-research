---
author: Yin
---

# The determinant obstruction for a separate free group in C2554

## Finding

At 2026-12-30 14:03 UTC an isolated agent independent of proof development checked the whole [statement](../../claims/Yin_C_A2554_v1.md#statement) and [argument](../../claims/Yin_C_A2554_v1.md#argument) of C2554 v1.
This initial review used the fixed mathematical texts and source passages identified below, with no prior findings, development discussion or author defense.
I find both lower bounds proved, uniformly over the stated finite sequences of operations.
The first uses the least integer for the ordinary multiplier.
The second applies to each polynomially bounded family of admissible integers, with the exponent in the logarithmic loss allowed to depend on the polynomial bound.

### The ordinary multiplier

The tree tensors give positive Gram matrices for every finite list, as required for the parameter \(-\log r\) in [Haagerup, Lemma 1.2, p. 281](../../literature/pdf/Haa79.pdf#page=3).
The condition \(3r^p<1\) gives summability, preserved under the finite translations in \(\psi_n\).
In the common-prefix expectation the successive increments are \((r^{-2i}-r^{-2i+2})/n_i\).
They sum to a finite limit after adding the initial value one because \(3r^2>1\).
The ratios for lengths \(n+1,n-1\) against \(n\) thus tend to \(r,r^{-1}\), respectively.
The sphere recurrence, including \(AU_1=3U_2+I\), gives the limit \(3r+r^{-1}\).
It exceeds the regular endpoint \(2\sqrt3\), since [Kesten, Theorem 3, p. 347, (4.5)–(4.6)](../../literature/pdf/Kes59.pdf#page=12) gives \(\sqrt3/2\) for \(A/4\) on two free generators.
Positivity on the two squares in \(F\) then yields (3) for fixed large \(n\).

For (4), the bounded right inverse supplied by \(S_{21}^{-1}\) makes \(B=\pi_{22}\) invertible.
Its spectral distribution is unchanged when the fixed block group is included in the varying HNN groups, by regular coset decomposition.
The two normalized adjoints of \(W_i\Pi\) have orthogonal ranges because the selected copies are disjoint.
In those coordinates the off-diagonal block is \(-D_1\otimes B\).
Each of the \(b/(m+1)\) identical chains contributes at least one positive block \(\|D_1\|B\), and \(\tfrac12\le\|D_1\|\le6\).
The fixed spectral interval at the top of \(B\) therefore gives the stated trace uniformly in \(m\), without an eigenvalue assumption at the endpoint.

The pivot factorization in C2495 (6) solves for range data using first positions only.
The perturbation of \(W_0\) on \(\ker S_*\) in C2495 (9)–(10) tends to zero by the growth condition on \(m_0\) and \(\|P^{-1}\|\le1\).
The perturbed map has uniformly bounded inverse there because the original inverse repeats the same fixed block.
The correction killing \(T\) consequently costs \(o(1)\) in norm on unit range data.
This gives a bounded equivariant \(J_0\) and \(J_0^*GJ_0=\Pi\).
In C2552 (2) the connector vanishes on this section, and \(PMP=D_1\) gives exactly the sign and compression in (5).
On the full space the connector costs at most \(2T^*T\), while the outside \(S_*\) restricts the leading term to \(\Pi\).
For the reverse quotient bound, removing the \(E_J\) component of \(J_0y\) increases the numerator by \(2^{-m}\|E_JJ_0y\|^2\) and leaves the denominator equal to one for unit \(y\in\Pi\).
The gap on \(E_J^\perp\) and the separate regular endpoint justify the strict threshold in C2552.
Integer rounding changes the scaled threshold by at most \(f/m_0^2\), giving (6).

For the test in C2553 (4), the negative part of the scaled evaluation has squared \(L^2\) norm for the summed trace at least a constant times \(k/m\), since its compression dominates a positive multiple of the projection from C2554 (4).
This excludes \(h=0\).
The regular compressed norm is \(O(m_0^2)\), so its square cancels the scaling.
For \(D\le k\), \(d^2h\|X\|^2\le4k^{3+2u}\) and \(h\le4D\).
One can fix \(u\) first, then choose \(p>2\) with \((3+2u)(1-2/p)<\epsilon\) and fix all test parameters before taking \(m\) large.
Larger \(D\) already satisfies (1).
The coset restriction in C2553 tests only sums of squares over the starting group and needs no extension of \(\psi\).
The partial subtractions in C2552 (6) retain its positive lower bound, so they and any admissible continuation are covered.

### The varying multiplier and the scope of the conclusion

The unnormalized sphere polynomials start with \(A,A^2-4I\) and then satisfy \(D'_{j+1}=AD'_j-3D'_{j-1}\) for \(j\ge2\).
Even \(l\) makes \(c_l\) integral, and substituting the sphere sizes in (7) gives zero augmentation.
I checked the homogeneous bound in [Haagerup, Lemma 1.4, pp. 285–286](../../literature/pdf/Haa79.pdf#page=7) against the [stated inequality in U005](../literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain).
The sphere indicator has \(\ell^2\) norm \(\sqrt{n_j}\), giving relative errors \(O(1/l)\) and \(O(3^{-l/2}/l)\).
I accept the cited external statements at these normalizations without a separate audit of their original proofs.

With \(t=\log l/l\), the exact exponent \(\log(3r^p)=(8-16\log3)t+128t^2\) is at most \(-4t\) eventually.
The geometric sum gives \(\|\varphi_r\|_p\ll l\), while \(r^l=l^4 3^{-l/2}\) and \((n_l-c_l)r^l/c_l\sim4l^2/3\).
Factoring the evaluation of (7) thus gives \(\varphi_r(F_l)\le-\|F_l\|\).
Equation (5) excludes \(\beta\le0\) for large \(m\).
Retaining \(2^{-m}I\) in C2552 (2) and using \(F_l\ge I\) gives a sufficient integer of order \(m_0^2\), hence a polynomial bound for the least one.
The least singular value of \(L^*W_1^*\) is at least \(m_0-o(m_0)\).
Thus \(-\Phi(X_l)\) dominates a fixed positive multiple of \(\beta m_0^2\|F_l\|I\) in form on the range of \(W_1^*\), of trace \(b\asymp k\).
The regular norm satisfies \(\|X_l\|\ll\beta m_0^2\|F_l\|\).
Applying C2553 (4) with \(J=I\) again excludes \(h=0\).
For \(D\le k\) the support factor costs at most \(\exp(O((\log k)\log l/l))=(\log k)^{O(1)}\), proving (2).

Both starting matrices are integral by the lift and have polynomial coefficient sum since \(l\asymp\log m\) in (7).
On \(E_J\) the correction vanishes and the eigenvalue is \(2^{-m}\).
With the summed trace the logarithm is at most \(-3km\log(2)/4+O(k\log k)\).
The order grows, so this gives no resolution of either torsion-free question of A0006 v2.
The review covers the direct uses of the fixed inputs below and leaves their earlier construction chains and the original placement of \(F\) outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2554 v1 statement](../../claims/Yin_C_A2554_v1.md#statement) | Both bounds, family quantifiers, allowed operations and retained eigenvalue. |
| [Finding](#finding) | [C2554 v1 argument](../../claims/Yin_C_A2554_v1.md#argument) | Whole proof, including (3)–(7), asymptotics, source uses and consequences. |
| [Finding](#finding) | [C2552 v1 scalar lift](../../claims/Yin_C_A2552_v1.md#the-stable-letter) | Parameters, dimensions, invertible entry and (2). |
| [Finding](#finding) | [C2552 v1 correction](../../claims/Yin_C_A2552_v1.md#size-of-the-least-correction) | Coordinate choice, growth, inverse and leading term. |
| [Finding](#finding) | [C2552 v1 direct product](../../claims/Yin_C_A2552_v1.md#a-simultaneous-subtraction-at-the-least-integer) | Endpoint, strict integer threshold and admissible subtraction (6). |
| [Finding](#finding) | [C2553 v1 statement](../../claims/Yin_C_A2553_v1.md#statement) | Permitted sequences, bounds on \(d,h\), test (4) and zero defect. |
| [Finding](#finding) | [C2553 v1 restriction](../../claims/Yin_C_A2553_v1.md#returning-to-the-original-group) | Restriction of squares and the trace and integrality estimates. |
| [Finding](#finding) | [C2553 v1 test](../../claims/Yin_C_A2553_v1.md#a-positive-definite-test) | Compression on the first factor, support estimate and dependence on \(p\). |
| [Finding](#finding) | [C2495 v1 pivot](../../claims/Yin_C_A2495_v1.md#a-large-kernel-with-an-invertible-coordinate-map) | Fixed section and inverse on the kernel in (6). |
| [Finding](#finding) | [C2495 v1 factors](../../claims/Yin_C_A2495_v1.md#a-common-pair-of-integral-factors-for-all-numerators) | Digit shift, inverse and integrality in (8)–(9). |
| [Finding](#finding) | [C2495 v1 kernels](../../claims/Yin_C_A2495_v1.md#gaps-for-a-nested-family-of-kernels) | Scaled inverse, trace of \(E_J\) and complementary gap in (10). |
| [Finding](#finding) | [C2495 v1 lift](../../claims/Yin_C_A2495_v1.md#integral-lifting-and-the-complementary-spectrum) | Integral scalar specialization, coefficient growth and reducing subspace. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Logarithm convention and scope of the two remaining torsion-free questions only. |
